#!/usr/bin/env python3
"""Construit l'onglet « Nœuds » de aide.html à partir du moteur Yop2D.

Sources :
  - le moteur (dépôt zinzin66/yop2d-moteur) : app/src/main/assets/catalogue_noeuds.json
    et lang_<langue>.json → noms des nœuds, catégories, réglages, sorties ;
  - aide/source/descriptions/<langue>.json (ce dépôt) → rôle et exemple de chaque nœud.

Résultat : aide/noeuds/<langue>/NN-<categorie>.json (les anciens fichiers sont remplacés).

Utilisation :
  python3 outils/generer_aide_noeuds.py /chemin/vers/yop2d
"""
import json
import os
import re
import sys

LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOMS_NEXT = {}   # noms des événements propres à Yop2D Next : {langue: {clé: nom}}

# Événements écrits en Java : même ordre que RegistreNoeuds.java (clé de nom, classe).
EVENEMENTS = [
    ("noeud_au_demarrage", "NoeudEventStart"),
    ("noeud_chaque_image", "NoeudEventChaqueImage"),
    ("noeud_fin_de_clic", "NoeudEventFinClic"),
    ("noeud_au_clic_sur_objet", "NoeudEventClicObjet"),
    ("noeud_fin_clic_sur_objet", "NoeudEventFinClicObjet"),
    ("noeud_event_maintenu_objet", "NoeudEventMaintenuObjet"),
    ("noeud_event_doigt_appuye", "NoeudEventDoigtAppuye"),
    ("noeud_event_bouton_retour", "NoeudEventBoutonRetour"),
    ("noeud_event_secousse", "NoeudEventSecousse"),
    ("noeud_event_nouvelle_scene", "NoeudEventNouvelleScene"),
    ("noeud_debut_de_glisser", "NoeudEventDebutGlisser"),
    ("noeud_fin_de_glisser", "NoeudEventFinGlisser"),
    ("noeud_collision_ab", "NoeudEventCollisionAB"),
    ("noeud_sortie_de_zone", "NoeudEventSortieZone"),
    ("noeud_au_survol", "NoeudEventSurvolObjet"),
    ("noeud_fin_de_survol", "NoeudEventFinSurvol"),
    ("noeud_au_choc_physique", "NoeudEventChoc"),
    ("noeud_quand_variable_change", "NoeudEventVariableChange"),
    ("noeud_evenement_local", "NoeudEventPersonnalise"),
    ("noeud_event_bouton_action", "NoeudEventBoutonAction"),
    ("noeud_si_objet_touche_tag", "NoeudEventCollisionTag"),
    # Propres à Yop2D Next (noms dans aide/source/noeuds_next.json, fabriqué par importer_noeuds_next.py)
    ("noeud_event_plus_de_vie", "NoeudEventPlusDeVie"),
    ("noeud_event_heros_tombe", "NoeudEventHerosTombe"),
    ("noeud_event_attaque_ennemi", "NoeudEventAttaqueEnnemi"),
    ("noeud_event_video_finie", "NoeudEventVideoFinie"),
    ("noeud_event_valeur_ui", "NoeudEventValeurUI"),
    ("noeud_event_champ_valide", "NoeudEventChampValide"),
    ("noeud_event_corde_coupee", "NoeudEventCordeCoupee"),
    ("noeud_event_dessin_fini", "NoeudEventDessinFini"),
]
# Cibles et réglages des événements (lus dans les classes Java).
CIBLES_EVENEMENTS = {
    "NoeudEventClicObjet": ["objet"], "NoeudEventFinClicObjet": ["objet"],
    "NoeudEventMaintenuObjet": ["objet"], "NoeudEventDebutGlisser": ["objet"],
    "NoeudEventFinGlisser": ["objet"], "NoeudEventCollisionAB": ["objet", "objetB"],
    "NoeudEventSortieZone": ["objet", "objetB"], "NoeudEventSurvolObjet": ["objet"],
    "NoeudEventFinSurvol": ["objet"], "NoeudEventChoc": ["objet"],
    "NoeudEventVariableChange": ["variable"], "NoeudEventCollisionTag": ["objet"],
    "NoeudEventPlusDeVie": ["objet"], "NoeudEventAttaqueEnnemi": ["objet"], "NoeudEventVideoFinie": ["objet"],
    "NoeudEventValeurUI": ["objet"], "NoeudEventChampValide": ["objet"], "NoeudEventCordeCoupee": ["objet"], "NoeudEventDessinFini": ["objet"],
}
REGLAGES_EVENEMENTS = {"NoeudEventPersonnalise": ["Nom de l'événement"], "NoeudEventCollisionTag": ["Tag"]}

# Étiquettes du schéma (propres à l'aide).
ETIQUETTES = {
    "fr": ("Entrée :", "Entrées :", "Sortie :", "Sorties :", "aucune (fin du script)"),
    "en": ("Input:", "Inputs:", "Output:", "Outputs:", "none (end of script)"),
    "es": ("Entrada:", "Entradas:", "Salida:", "Salidas:", "ninguna (fin del script)"),
    "de": ("Eingang:", "Eingänge:", "Ausgang:", "Ausgänge:", "keiner (Ende des Skripts)"),
    "it": ("Ingresso:", "Ingressi:", "Uscita:", "Uscite:", "nessuna (fine dello script)"),
    "pt": ("Entrada:", "Entradas:", "Saída:", "Saídas:", "nenhuma (fim do script)"),
    "ru": ("Вход:", "Входы:", "Выход:", "Выходы:", "нет (конец скрипта)"),
    "zh": ("输入：", "输入：", "输出：", "输出：", "无（脚本结束）"),
    "ja": ("入力：", "入力：", "出力：", "出力：", "なし（スクリプト終了）"),
    "ar": ("المدخل:", "المدخلات:", "المخرج:", "المخرجات:", "لا شيء (نهاية السكريبت)"),
}
ARRIVEE = " &nbsp;→&nbsp; "
# Guillemets de chaque langue (les descriptions sont écrites avec « »).
GUILLEMETS = {"fr": ("« ", " »"), "en": ("“", "”"), "es": ("«", "»"), "de": ("„", "“"), "it": ("«", "»"),
              "pt": ("“", "”"), "ru": ("«", "»"), "zh": ("“", "”"), "ja": ("「", "」"),
              "ar": ("«", "»")}


def lire_json(chemin):
    """Lit un JSON du moteur, en ignorant les lignes de repère // haut / // bas."""
    with open(chemin, encoding="utf-8") as f:
        lignes = [l for l in f.read().split("\n") if not l.strip().startswith("//")]
    return json.loads("\n".join(lignes))


def echapper(texte):
    return texte.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Traductions:
    def __init__(self, assets, catalogue):
        self.lang = {l: lire_json(os.path.join(assets, f"lang_{l}.json")) for l in LANGUES}
        for l, noms in NOMS_NEXT.items():
            for cle, v in noms.items():
                self.lang[l].setdefault(cle, v)
        self.secours = {}
        # Traductions déclarées dans le catalogue (même logique que CatalogueNoeuds.java).
        for valeur, noms in catalogue.get("libelles", {}).items():
            self._secours("option." + valeur, noms)
        for cle, noms in catalogue.get("categories", {}).items():
            self._secours(cle, noms)
        # Comme Yop2D Next (noeuds_yop2d.gd) : un nœud sans « nomCle » montre le nom du CATALOGUE (pas celui de lang_*.json,
        # parfois vieux : « Cooldown ») ; une sortie décrite dans le catalogue montre SON nom (deux nœuds peuvent avoir
        # une sortie de même clé avec des noms différents : « Aucune cible » / « Aucune carte »).
        self.force = {}
        for n in catalogue["noeuds"]:
            if not n.get("nomCle"):
                self._secours("noeud_" + n["cle"], n.get("nom"))
                self._force("noeud_" + n["cle"], n.get("nom"))
            for s in n.get("sorties", []):
                if isinstance(s, dict):
                    self._secours("port_" + s["cle"], s.get("nom"))
                    self._force(n["cle"] + ">port_" + s["cle"], s.get("nom"))
            for c in n.get("champs", []):
                self._secours(n["cle"] + "." + c["cle"], c.get("nom"))

    def _secours(self, cle, noms):
        if isinstance(noms, str):
            noms = {"fr": noms}
        if isinstance(noms, dict) and noms:
            self.secours[cle] = noms

    def _force(self, cle, noms):
        if isinstance(noms, str):
            noms = {"fr": noms}
        if isinstance(noms, dict) and noms:
            self.force[cle] = noms

    def get(self, cle, langue):
        """Même ordre que Traducteur.get : fichier de langue, puis catalogue (langue, en, fr)."""
        f = self.force.get(cle)
        if f:
            return f.get(langue) or f.get("en") or f.get("fr")
        if cle in self.lang[langue]:
            return self.lang[langue][cle]
        s = self.secours.get(cle)
        if s:
            return s.get(langue) or s.get("en") or s.get("fr")
        return None


def remplir(texte, langue, tr, noms_noeuds):
    """Remplace [[id_du_noeud]] et [[lang:cle]] par le nom affiché dans le moteur, entre guillemets,
    et met les guillemets « » de la description aux normes de la langue."""
    ouvre, ferme = GUILLEMETS[langue]

    def nom(m):
        cle = m.group(1)
        if cle.startswith("lang:"):
            valeur = tr.get(cle[5:], langue)
        else:
            valeur = noms_noeuds.get(cle, {}).get(langue)
        if not valeur:
            raise SystemExit(f"Repère inconnu [[{cle}]] ({langue})")
        return ouvre + valeur.strip().strip("[] ") + ferme

    texte = re.sub(r"\[\[([^\]]+)\]\]", nom, texte)
    return re.sub(r"«\s*([^»]+?)\s*»", lambda m: ouvre + m.group(1) + ferme, texte)


def schema(langue, cibles, reglages, sorties, tr):
    e1, e2, s1, s2, aucune = ETIQUETTES[langue]
    entrees = []
    for c in cibles:
        cle = {"objet": "noeud_cible_objet_a" if "objetB" in cibles else "noeud_cible_objet",
               "objetB": "noeud_cible_objet_b", "variable": "noeud_cible_variable",
               "scene": "noeud_cible_scene"}[c]
        entrees.append(tr.get(cle, langue))
    entrees += reglages
    morceaux = []
    if entrees:
        morceaux.append(f"<b>{e2 if len(entrees) > 1 else e1}</b> " + ", ".join(echapper(x) for x in entrees))
    if sorties is not None:
        if sorties:
            morceaux.append(f"<b>{s2 if len(sorties) > 1 else s1}</b> " + " / ".join(echapper(x) for x in sorties))
        else:
            morceaux.append(f"<b>{s1}</b> {aucune}")
    # En arabe (lu de droite à gauche), la flèche pointe vers la gauche.
    return (ARRIVEE.replace("→", "←") if langue == "ar" else ARRIVEE).join(morceaux)


# « Version minimale » (08/11/2026, idée de l'utilisateur) : on publie la documentation d'une fonction dès qu'elle existe, avec le
# numéro du PREMIER build qui la contient. Rien à modifier à la sortie : un utilisateur dont la version est plus récente voit
# que la sienne est supérieure. {v} = dernier nombre de la version (1.0.1262 -> 1262).
NOTICE = {
    "fr": "Demande la version {v} de Yop2D ou plus récente (le dernier nombre du numéro de version, par exemple 1.0.{v}). Si ta version est plus ancienne, mets Yop2D à jour.",
    "en": "Needs Yop2D version {v} or newer (the last number of the version, for example 1.0.{v}). If your version is older, update Yop2D.",
    "es": "Requiere la versión {v} de Yop2D o una más reciente (el último número de la versión, por ejemplo 1.0.{v}). Si tu versión es anterior, actualiza Yop2D.",
    "de": "Benötigt Yop2D ab Version {v} (die letzte Zahl der Versionsnummer, zum Beispiel 1.0.{v}). Ist deine Version älter, aktualisiere Yop2D.",
    "it": "Richiede la versione {v} di Yop2D o successiva (l'ultimo numero della versione, per esempio 1.0.{v}). Se la tua versione è più vecchia, aggiorna Yop2D.",
    "pt": "Exige a versão {v} do Yop2D ou mais recente (o último número da versão, por exemplo 1.0.{v}). Se a sua versão for mais antiga, atualize o Yop2D.",
    "ru": "Требуется Yop2D версии {v} или новее (последнее число номера версии, например 1.0.{v}). Если у тебя версия старее, обнови Yop2D.",
    "zh": "需要 Yop2D {v} 或更新的版本（版本号的最后一个数字，例如 1.0.{v}）。如果你的版本更旧，请更新 Yop2D。",
    "ja": "Yop2D のバージョン {v} 以降が必要です（バージョン番号の最後の数字。例：1.0.{v}）。お使いのバージョンが古い場合は、Yop2D を更新してください。",
    "ar": "يتطلب Yop2D بالإصدار {v} أو أحدث (الرقم الأخير من رقم الإصدار، مثلاً 1.0.{v}). إن كان إصدارك أقدم فحدّث Yop2D.",
}


# Nœuds qui n'existent que dans Yop2D Next, pas encore public (liste "next_seulement" de nouveautes.json, à vider à la sortie).
NOTICE_NEXT = {
    "fr": "Version Next : seulement dans Yop2D Next, la nouvelle version 2D + 3D de Yop2D (bientôt disponible) : ce nœud n'existe pas encore dans la version actuelle.",
    "en": "Next version: only in Yop2D Next, the new 2D + 3D version of Yop2D (coming soon): this node does not exist yet in the current version.",
    "es": "Versión Next: solo en Yop2D Next, la nueva versión 2D + 3D de Yop2D (disponible pronto): este nodo todavía no existe en la versión actual.",
    "de": "Version Next: nur in Yop2D Next, der neuen 2D- + 3D-Version von Yop2D (bald verfügbar): Diesen Knoten gibt es in der aktuellen Version noch nicht.",
    "it": "Versione Next: solo in Yop2D Next, la nuova versione 2D + 3D di Yop2D (presto disponibile): questo nodo non esiste ancora nella versione attuale.",
    "pt": "Versão Next: só no Yop2D Next, a nova versão 2D + 3D do Yop2D (em breve): este nó ainda não existe na versão atual.",
    "ru": "Версия Next: только в Yop2D Next, новой 2D + 3D версии Yop2D (скоро): этого узла ещё нет в текущей версии.",
    "zh": "Next 版本：仅在 Yop2D Next 中提供，这是 Yop2D 新的 2D + 3D 版本（即将推出）：当前版本中还没有这个节点。",
    "ja": "Next 版：Yop2D Next（Yop2D の新しい 2D + 3D 版、近日公開）のみ：このノードは現在のバージョンにはまだありません。",
    "ar": "إصدار Next: فقط في Yop2D Next، الإصدار الجديد ثنائي وثلاثي الأبعاد من Yop2D (قريبًا): هذه العقدة غير موجودة بعد في الإصدار الحالي.",
}


def lire_next_seulement():
    chemin = os.path.join(RACINE, "aide", "source", "nouveautes.json")
    if not os.path.exists(chemin):
        return set()
    return set(json.load(open(chemin, encoding="utf-8")).get("next_seulement", []))


def lire_nouveautes():
    """Renvoie (build par défaut, {nom anglais du nœud: build minimal}).
    nouveautes.json : "noms_en" = liste (tous au même build "depuis") ou dictionnaire {nom: build}."""
    chemin = os.path.join(RACINE, "aide", "source", "nouveautes.json")
    if not os.path.exists(chemin):
        return "", {}
    with open(chemin, encoding="utf-8") as f:
        d = json.load(f)
    depuis = str(d.get("depuis", ""))
    noms = d.get("noms_en", {})
    if isinstance(noms, list):
        noms = {n: depuis for n in noms}
    return depuis, {n: str(v) for n, v in noms.items()}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    assets = os.path.join(sys.argv[1], "app", "src", "main", "assets")
    if os.path.exists(os.path.join(sys.argv[1], "donnees", "yop2d", "catalogue_noeuds.json")):
        assets = os.path.join(sys.argv[1], "donnees", "yop2d")      # clone de Yop2D Next (mêmes fichiers)
    catalogue = lire_json(os.path.join(assets, "catalogue_noeuds.json"))
    # Nœuds propres à Yop2D Next (3D, vidéo, interface…) : ajoutés au catalogue, noms dans les 10 langues
    chemin_next = os.path.join(RACINE, "aide", "source", "noeuds_next.json")
    if os.path.exists(chemin_next):
        nxt = json.load(open(chemin_next, encoding="utf-8"))
        deja = {n["cle"] for n in catalogue["noeuds"]}
        for n in nxt["noeuds"]:
            if n["cle"] not in deja:
                catalogue["noeuds"].append(n)
        for cle, noms in nxt["noms"].items():
            for l in LANGUES:
                NOMS_NEXT.setdefault(l, {})[cle] = noms[l]
    tr = Traductions(assets, catalogue)
    descriptions = {}
    for l in LANGUES:
        chemin = os.path.join(RACINE, "aide", "source", "descriptions", f"{l}.json")
        descriptions[l] = json.load(open(chemin, encoding="utf-8")) if os.path.exists(chemin) else {}

    # Liste des nœuds dans l'ordre de l'éditeur : (clé de description, catégorie, nom, cibles, réglages, sorties)
    noeuds = []
    for cle_nom, classe in EVENEMENTS:
        noeuds.append(dict(id=classe, categorie="cat_evenements", cle_nom=cle_nom,
                           cibles=CIBLES_EVENEMENTS.get(classe, []),
                           reglages=REGLAGES_EVENEMENTS.get(classe, []), sorties=None, champs=[]))
    for n in catalogue["noeuds"]:
        cibles = [c for c in ("objet", "objetB", "variable", "scene") if n.get(c)]
        sorties = n.get("sorties", ["suivant"])
        noeuds.append(dict(id=n["cle"], categorie=n.get("categorie"), cache=n.get("cache", False),
                           cle_nom=n.get("nomCle") or "noeud_" + n["cle"], cibles=cibles,
                           reglages=[], champs=[n["cle"] + "." + c["cle"] for c in n.get("champs", [])],
                           sorties=[s["cle"] if isinstance(s, dict) else s for s in sorties]))

    noms_noeuds = {n["id"]: {l: tr.get(n["cle_nom"], l) for l in LANGUES} for n in noeuds}
    # anciens nœuds ("cache": true) : plus dans le menu de l'éditeur, donc plus dans l'aide (leur nom reste citable)
    noeuds = [n for n in noeuds if not n.get("cache")]

    ordre_categories = []
    for n in noeuds:
        if n["categorie"] not in ordre_categories:
            ordre_categories.append(n["categorie"])

    depuis, nouveaux_en = lire_nouveautes()
    next_seulement = lire_next_seulement()
    manques = []
    for l in LANGUES:
        dossier = os.path.join(RACINE, "aide", "noeuds", l)
        os.makedirs(dossier, exist_ok=True)
        for f in os.listdir(dossier):
            if f.endswith(".json"):
                os.remove(os.path.join(dossier, f))
        for i, cat in enumerate(ordre_categories, 1):
            liste = []
            for n in noeuds:
                if n["categorie"] != cat:
                    continue
                nom = tr.get(n["cle_nom"], l) or n["id"]
                reglages = [tr.get(r, l) or r for r in n["reglages"]]
                reglages += [tr.get(c, l) or c.split(".")[1] for c in n["champs"]]
                sorties = None
                # Sorties affichées seulement quand elles ne sont pas la simple « suite » habituelle.
                if n["sorties"] is not None and n["sorties"] != ["suivant"]:
                    sorties = [tr.get(n["id"] + ">port_" + s, l) or tr.get("port_" + s, l) or s for s in n["sorties"]]
                entree = {"nom": nom}
                s = schema(l, n["cibles"], reglages, sorties, tr)
                if s:
                    entree["schema"] = s
                d = descriptions[l].get(n["id"]) or descriptions["en"].get(n["id"]) or descriptions["fr"].get(n["id"])
                if not descriptions[l].get(n["id"]):
                    manques.append((l, n["id"]))
                if d:
                    langue_texte = l if descriptions[l].get(n["id"]) else ("en" if descriptions["en"].get(n["id"]) else "fr")
                    entree["role"] = remplir(d[0], langue_texte, tr, noms_noeuds)
                    if len(d) > 1 and d[1]:
                        entree["exemple"] = remplir(d[1], langue_texte, tr, noms_noeuds)
                if nouveaux_en and tr.get(n["cle_nom"], "en") in nouveaux_en:
                    version = nouveaux_en[tr.get(n["cle_nom"], "en")]
                    entree["nouveau"] = version
                    entree["role"] = NOTICE[l].format(v=version) + (" " + entree["role"] if entree.get("role") else "")
                if n["id"] in next_seulement:
                    entree["next"] = True
                    entree["role"] = NOTICE_NEXT[l] + (" " + entree["role"] if entree.get("role") else "")
                liste.append(entree)
            slug = re.sub(r"[^a-z0-9]+", "-", cat.replace("cat_", "")).strip("-")
            with open(os.path.join(dossier, f"{i:02d}-{slug}.json"), "w", encoding="utf-8") as f:
                json.dump({"categorie": tr.get(cat, l) or cat, "noeuds": liste}, f, ensure_ascii=False, indent=2)
                f.write("\n")
    print(f"{len(noeuds)} nœuds, {len(ordre_categories)} catégories, {len(LANGUES)} langues.")
    if manques:
        print(f"Descriptions manquantes : {len(manques)}")
        for l, i in manques[:40]:
            print("  ", l, i)


if __name__ == "__main__":
    main()
