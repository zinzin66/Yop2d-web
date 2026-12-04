"""glTF (+ .bin + textures PNG) -> .glb autonome et léger pour Yop2D Next.
Garde seulement la couleur (baseColor), réduite à TAILLE px ; JPEG si pas de transparence."""
import json, struct, io, os, sys
from PIL import Image
CACHE = {}
def image_reduite(chemin, taille):
    cle = (chemin, taille)
    if cle in CACHE: return CACHE[cle]
    im = Image.open(chemin)
    im.load()
    alpha = im.mode in ("RGBA", "LA", "P") and im.convert("RGBA").getextrema()[3][0] < 250
    im = im.convert("RGBA" if alpha else "RGB")
    if max(im.size) > taille:
        r = taille / max(im.size)
        im = im.resize((max(1, round(im.width * r)), max(1, round(im.height * r))), Image.LANCZOS)
    b = io.BytesIO()
    if alpha: im.save(b, "PNG", optimize=True); m = "image/png"
    else: im.save(b, "JPEG", quality=82, optimize=True); m = "image/jpeg"
    CACHE[cle] = (b.getvalue(), m)
    return CACHE[cle]

def convertir(src, dst, taille=512, dossier_tex=None):
    d = json.load(open(src))
    base = os.path.dirname(src)
    assert len(d.get("buffers", [])) == 1
    binaire = bytearray(open(os.path.join(base, d["buffers"][0]["uri"]), "rb").read())
    # matériaux : couleur seulement
    utilises = set()
    for m in d.get("materials", []):
        pbr = m.setdefault("pbrMetallicRoughness", {})
        for k in ("normalTexture", "occlusionTexture", "emissiveTexture"): m.pop(k, None)
        pbr.pop("metallicRoughnessTexture", None)
        # pas de métal : les reflets du ciel sont coupés dans Yop2D Next (vue_3d.gd), un objet métallique y paraît noir
        metal = "metal" in m.get("name", "").lower()
        pbr["metallicFactor"] = 0.0
        pbr["roughnessFactor"] = 0.55 if metal else 0.9
        if "baseColorTexture" in pbr: utilises.add(pbr["baseColorTexture"]["index"])
    # textures / images gardées, renumérotées
    tex_neuf, img_neuf, corr_t, corr_i = [], [], {}, {}
    for ti in sorted(utilises):
        t = d["textures"][ti]
        ii = t["source"]
        if ii not in corr_i:
            uri = d["images"][ii]["uri"]
            chemin = os.path.join(base, uri)
            if not os.path.exists(chemin) and dossier_tex: chemin = os.path.join(dossier_tex, os.path.basename(uri))
            octets, mime = image_reduite(chemin, taille)
            while len(binaire) % 4: binaire.append(0)
            d.setdefault("bufferViews", []).append({"buffer": 0, "byteOffset": len(binaire), "byteLength": len(octets)})
            binaire += octets
            corr_i[ii] = len(img_neuf)
            img_neuf.append({"bufferView": len(d["bufferViews"]) - 1, "mimeType": mime})
        t2 = dict(t); t2["source"] = corr_i[ii]
        corr_t[ti] = len(tex_neuf); tex_neuf.append(t2)
    for m in d.get("materials", []):
        bct = m["pbrMetallicRoughness"].get("baseColorTexture")
        if bct: bct["index"] = corr_t[bct["index"]]
    for k, v in (("textures", tex_neuf), ("images", img_neuf)):
        if v: d[k] = v
        else: d.pop(k, None)
    if not tex_neuf: d.pop("samplers", None)
    while len(binaire) % 4: binaire.append(0)
    d["buffers"] = [{"byteLength": len(binaire)}]
    js = json.dumps(d, separators=(",", ":")).encode()
    while len(js) % 4: js += b" "
    total = 12 + 8 + len(js) + 8 + len(binaire)
    with open(dst, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, total))
        f.write(struct.pack("<I4s", len(js), b"JSON")); f.write(js)
        f.write(struct.pack("<I4s", len(binaire), b"BIN\0")); f.write(binaire)

if __name__ == "__main__":
    convertir(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 512)
