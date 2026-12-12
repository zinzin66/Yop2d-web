"""Liste complète Yop2D -> YopD : les 237 nœuds de Yop2D, leur équivalent dans YopD, et les réglages de chaque côté.
Usage (après releve.py) :
  python3 outils/conversion_yopd/liste_complete.py <clone de zinzin66/yop2d-moteur (mise-a-jour-1-0)> <clone de zinzin66/yopd (branche yopd)>
Écrit dans ce dossier : noeuds_yopd.json, noeuds_yopd.txt, catalogue_yop2d.json, correspondances_completes.json, ANNEXE_NOEUDS.md,
et affiche le résumé + le tableau « exemple par exemple » de CONVERSION_YOP2D_YOPD.md (racine du site, texte écrit à la main).
Correspondances : celles de classer.py (nœuds des exemples) + T2 ci-dessous (nœuds absents des exemples).
E = même nœud, A = nœud proche (à faire autrement), M = manque. « E- » (calculé) = même nœud mais moins de réglages dans YopD."""
import json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, os.path.join(SITE, 'outils')); os.chdir(ICI)
MOTEUR, YOPD = sys.argv[1], sys.argv[2]
A = os.path.join(MOTEUR, 'app/src/main/assets')
def lj(p): return json.loads("\n".join(l for l in open(p, encoding='utf-8').read().split("\n") if not l.strip().startswith("//")))

# ---------- 1. Les nœuds de YopD (tableau NOEUDS de Yop2DMaquette.cpp)
src = open(os.path.join(YOPD, 'Source/Samples/58_Yop2DMaquette/Yop2DMaquette.cpp'), encoding='utf-8').read()
consts = dict(re.findall(r'static const char\* ([A-Z_]+) = "([^"]*)";', src))
deb = src.index('static const InfoNoeud NOEUDS[NB_TYPES] = {'); fin = src.index('\n};', deb)
bloc = re.sub(r'//[^\n]*', '', src[deb:fin])
def tok(s):
    parts = []; cur = ''; q = False
    for ch in s:
        if ch == '"': q = not q
        if ch == ',' and not q: parts.append(cur.strip()); cur = ''
        else: cur += ch
    parts.append(cur.strip()); return parts
Y = {}
for e in re.findall(r'\{("(?:[^"\\]|\\.)*"\s*,\s*F_[A-Z]+.*?)\}\s*,', bloc, re.S):
    p = tok(re.sub(r'"\s*\n\s*"', '', e))
    def val(i):
        if i >= len(p): return None
        v = p[i]
        if v.startswith('"'): return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', v))
        return consts.get(v, v)
    Y[p[0].strip('"')] = {'famille': p[1], 'cible': val(2), 'unite': val(3), 'defaut': val(4), 'mini': val(6), 'maxi': val(7),
        'choix': (val(8) or '').split('|') if val(8) not in (None, 'nullptr') else [], 'variable': val(9), 'champs': val(10),
        'aides': val(11) if val(11) != 'nullptr' else None}
json.dump(Y, open('noeuds_yopd.json', 'w'), ensure_ascii=False, indent=1)
open('noeuds_yopd.txt', 'w').write(''.join(f"{k} | {v['famille']}\n" for k, v in Y.items()))
print(len(Y), 'nœuds dans YopD')

# ---------- 2. Les nœuds de Yop2D (catalogue + événements)
c = lj(A + '/catalogue_noeuds.json'); fr = lj(A + '/lang_fr.json')
lib = {k: (v.get('fr') if isinstance(v, dict) else v) for k, v in c.get('libelles', {}).items()}
def lab(o): return fr.get('option.' + o) or lib.get(o) or fr.get(o) or o
R = json.load(open('releve.json'))
C = {}
for n in c['noeuds']:
    if n.get('cache'): continue
    nk = n.get('nomCle'); nom = (fr.get(nk) if nk else None) or (n['nom'].get('fr') if isinstance(n.get('nom'), dict) else n.get('nom'))
    champs = []
    for ch in n.get('champs', []):
        cn = ch.get('nom'); cn = cn.get('fr') if isinstance(cn, dict) else (cn or fr.get(n['cle'] + '.' + ch['cle']) or ch['cle'])
        champs.append({'cle': ch['cle'], 'nom': cn, 'type': ch.get('type'), 'options': [lab(o) for o in ch.get('options', [])]})
    C[n['cle']] = {'nom': nom, 'cat': n.get('categorie'), 'champs': champs, 'usage': R['usage'].get(n['cle'], 0)}
import generer_aide_noeuds as g
NEXT = {'NoeudEventPlusDeVie', 'NoeudEventHerosTombe', 'NoeudEventAttaqueEnnemi', 'NoeudEventVideoFinie', 'NoeudEventValeurUI',
        'NoeudEventChampValide', 'NoeudEventCordeCoupee', 'NoeudEventDessinFini'}  # propres à Yop2D Next : pas dans le Yop2D actuel
for cle, cl in g.EVENEMENTS:
    if cl not in NEXT: C[cl] = {'nom': fr.get(cle, cl), 'cat': 'evenement', 'champs': [], 'usage': R['usage'].get(cl, 0)}
json.dump(C, open('catalogue_yop2d.json', 'w'), ensure_ascii=False, indent=1)
print(len(C), 'nœuds dans Yop2D')

# ---------- 3. Les correspondances
T = json.load(open('correspondances.json'))
T2 = {
'changer_scene': ('E', 'Aller à la scène'), 'aller_scene_nom': ('A', 'Aller à la scène (choisie dans la liste, pas par son nom)'),
'scene_suivante': ('E', 'Scène suivante'), 'scene_precedente': ('E', 'Scène précédente'), 'fermer_hud': ('E', 'Fermer le HUD'),
'detruire_copies_scene': ('A', 'Retirer la scène placée'), 'quitter_jeu': ('E', 'Quitter le jeu'), 'vitesse_jeu': ('E', 'Vitesse du jeu'),
'pause_jeu': ('E', 'Pause du jeu'), 'reprendre_jeu': ('E', 'Pause du jeu (choix « Reprendre »)'), 'toast': ('E', 'Petit message'),
'opacite': ('E', 'Opacité'), 'changer_zorder': ('E', 'Devant / derrière'), 'filtre_couleur': ('A', 'Changer la couleur (teinte)'),
'mode_affichage': ('A', 'Effet lumineux (oui / non)'), 'flou_objet': ('M', ''), 'miroir': ('E', 'Miroir'),
'modifier_verrouillage': ('M', ''), 'parallaxe': ('E', 'Défilement du décor'), 'lier_objets': ('E', 'Accrocher à'),
'salve_particules': ('E', 'Salve de particules'), 'changer_modele_particules': ('A', 'Particules'), 'generer_clone_position': ('E', 'Créer une copie à'),
'arreter_mouvement': ('A', 'Arrêter'), 'arreter_parcours': ('A', 'Arrêter'), 'arreter': ('E', 'Arrêter'), 'stopper_mouvements': ('A', 'Arrêter'),
'avancer_continu': ('E', 'Avancer'), 'placer_case': ('E', 'Placer sur la case'), 'centrer_case': ('E', 'Centrer sur sa case'),
'selectionner_objet': ('E', 'Sélectionner'), 'deselectionner_objet': ('E', 'Désélectionner'), 'si_objet_selectionne': ('E', 'Si un objet est sélectionné'),
'si_est_selectionne': ('E', 'Si est sélectionné'), 'appliquer_donnees': ('A', 'Remplir depuis le tableau'), 'definir_hauteur': ('M', ''),
'valeur_hauteur_touchee': ('M', ''), 'valeur_hauteur_objet': ('M', ''), 'donner_etat': ('M', ''), 'retirer_etat': ('M', ''), 'si_etat': ('M', ''),
'effet_zone': ('A', 'Dégâts autour (dégâts seulement)'), 'gagner_xp': ('M', ''), 'memoriser_position': ('E', 'Mémoriser sa place'),
'annuler_deplacement': ('E', 'Revenir à sa place'), 'ia_jouer': ('M', ''), 'brouillard_maj': ('M', ''), 'brouillard_enlever': ('M', ''),
'couleur_equipe': ('M', ''), 'soigner': ('E', 'Soigner'), 'pion_une_case': ('E', "Avancer d'une case"), 'grille_melanger': ('M', ''),
'poursuivre': ('E', 'Poursuivre'), 'fuir': ('E', 'Fuir'), 'modifier_progression': ('E', 'Modifier la progression'), 'traverser_ecran': ('E', "Traverser l'écran"),
'si_joystick': ('E', 'Si joystick'), 'lumiere_eteindre': ('E', 'Lumière (rayon 0)'), 'ombre_objet': ('E', 'Ombre au sol'),
'force_angle': ('E', 'Pousser (angle, force)'), 'si_en_mouvement': ('E', 'Si en mouvement'), 'pause_animation': ('A', "Vitesse de l'animation (0)"),
'reprendre_animation': ('A', "Vitesse de l'animation"), 'vitesse_animation': ('E', "Vitesse de l'animation"), 'animer_personnage': ('M', ''),
'scene_rejouable': ('M', ''), 'appeler_fonction': ('E', 'Lancer mon nœud'), 'nombre_aleatoire': ('E', 'Tirer au hasard'), 'ajouter_au_texte': ('E', 'Ajouter au texte'),
'ajouter_inventaire': ('A', 'Ajouter à la liste'), 'retirer_inventaire': ('A', 'Retirer de la liste'), 'si_dans_inventaire': ('A', 'Si liste contient'),
'creer_objet': ('E', 'Faire apparaître'), 'combinaison': ('M', ''), 'sauvegarder_etat': ('A', 'Garder la partie'), 'restaurer_etat': ('A', 'Reprendre la partie'),
'sauvegarder_variables': ('A', 'Garder la partie'), 'charger_variables': ('A', 'Reprendre la partie'), 'si_sinon': ('E', 'Condition (sortie « sinon »)'),
'valeur_hasard': ('E', 'Nombre au hasard'), 'valeur_objet': ('E', "Valeur d'un objet"), 'valeur_variable': ('E', 'Valeur de variable'), 'valeur_calcul': ('E', 'Calcul'),
'valeur_colonne_objet': ('E', "Case d'un objet"), 'valeur_ligne_objet': ('E', "Case d'un objet"), 'valeur_numero_tour': ('E', 'Tour de jeu'),
'valeur_cout_case': ('A', 'Distance en cases'), 'valeur_terrain_touche': ('M', ''), 'valeur_cout_terrain_touche': ('M', ''), 'valeur_terrain_objet': ('M', ''),
'valeur_defense_objet': ('M', ''), 'valeur_distance': ('E', 'Distance entre'), 'physique_pousser': ('A', 'Pousser (angle, force) (toujours au centre)'),
'physique_lancer': ('E', 'Pousser (angle, force)'), 'physique_explosion': ('E', 'Explosion'), 'physique_regler_liaison': ('M', ''), 'physique_couper': ('E', 'Couper les liaisons'),
'physique_doigt': ('A', 'Suivre le doigt'), 'NoeudEventFinClic': ('E', 'Fin du toucher'), 'NoeudEventSecousse': ('E', 'Appareil secoué'),
'NoeudEventNouvelleScene': ('A', 'Au démarrage (de chaque scène)'), 'NoeudEventDebutGlisser': ('E', 'Quand on prend un objet'), 'NoeudEventFinGlisser': ('E', 'Quand on lâche un objet'),
'NoeudEventCollisionAB': ('E', 'Quand se touchent'), 'NoeudEventSortieZone': ('E', 'Ne se touchent plus'), 'NoeudEventSurvolObjet': ('A', "Tant qu'on touche l'écran + Si se touchent"),
'NoeudEventFinSurvol': ('M', ''), 'NoeudEventBoutonAction': ('E', 'Bouton appuyé (« Action »)'),
}
T.update(T2)
manque = [k for k in C if k not in T]
if manque: sys.exit('Nœuds Yop2D sans correspondance (à ajouter dans T2) : ' + ', '.join(manque))

# ---------- 4. Nombre de réglages de chaque côté
def cap(eq):
    tot = 0; trouve = False
    for part in re.split(r' / | \+ ', eq):
        p = re.sub(r' \(.*$', '', part).split(' «')[0].strip()
        if p not in Y: continue
        trouve = True; y = Y[p]; n = 0
        if y['choix']: n += 1
        nc = int(y['champs']) if (y['champs'] or '').isdigit() else 0
        n += max(nc, len(y['aides'].split('|')) if y['aides'] else 0)
        if (y['variable'] or '') == '1': n += 1
        if not y['aides'] and nc == 0 and (y['unite'] not in (None, 'nullptr') or y['maxi'] not in ('0', None, '0.0f')): n += 1
        tot = max(tot, n)
    return tot if trouve else None
RC = {k: (len(C[k]['champs']), cap(eq)) for k, (c_, eq) in T.items() if c_ != 'M' and k in C}
FAUX = {'visibilite', 'cacher_cases'}  # Comptés « en moins » à tort (Cacher / Montrer = 2 nœuds sans réglage)
def cat4(k):
    c_ = T[k][0]
    if c_ == 'E' and k not in FAUX and RC[k][1] is not None and RC[k][0] > RC[k][1]: return 'E-'
    return c_
K4 = {k: cat4(k) for k in C}
json.dump({k: {'categorie': K4[k], 'yopd': T[k][1], 'reglages': RC.get(k)} for k in C}, open('correspondances_completes.json', 'w'), ensure_ascii=False, indent=1)
U = {k: v['usage'] for k, v in C.items()}; tot = sum(U.values())
for c_ in ['E', 'E-', 'A', 'M']:
    ks = [k for k in C if K4[k] == c_]
    print(f"{c_:3s} {len(ks):4d} sortes / {len(C)} ; {sum(U[k] for k in ks):5d} utilisations = {round(100 * sum(U[k] for k in ks) / tot, 1)} %")

# ---------- 5. L'annexe
SYM={'E':'✅','E-':'✅⚠','A':'🟠','M':'❌'}
def yopd_reglages(nom_yopd):
    out=[]
    for part in re.split(r' / | \+ ', nom_yopd):
        p=re.sub(r' \(.*$','',part).split(' «')[0].strip()
        if p not in Y: continue
        y=Y[p]; r=[]
        if y['cible'] in ('1','2'): r.append('objet' if y['cible']=='1' else '2 objets')
        if y['choix'] and y['choix'][0] not in ('scenes','tableaux'): r.append('choix : '+', '.join(y['choix']))
        elif y['choix']: r.append('liste : '+y['choix'][0])
        if (y.get('variable') or '')=='1': r.append('une variable')
        if y['aides']: r.append('cases : '+', '.join(a.split('=')[0] for a in y['aides'].split('|')))
        elif (y['champs'] or '').isdigit() and int(y['champs'])>0: r.append(f"{y['champs']} case(s) à écrire")
        elif y['unite'] not in (None,'nullptr') or (y['maxi'] not in ('0',None)): r.append('une valeur'+(f" ({y['unite']})" if y['unite'] not in (None,'nullptr') else ''))
        out.append(f"**{p}** : "+('; '.join(r) or 'aucun réglage'))
    return ' — '.join(out)
lignes=['# Annexe : les 237 nœuds de Yop2D et leur équivalent dans YopD','',
'✅ même nœud · ✅⚠ même nœud mais moins de réglages · 🟠 nœud proche (à faire autrement) · ❌ manque.', '', '« Utilisé » = nombre de fois dans les 32 exemples. « Réglages » = nombre de réglages dans Yop2D → nombre de cases dans YopD (compté automatiquement, à vérifier au cas par cas).', '', 'Fabriquée par outils/conversion_yopd/liste_complete.py (texte du rapport : CONVERSION_YOP2D_YOPD.md).','',
'| Nœud Yop2D | Utilisé | | Équivalent YopD | Réglages | Réglages dans Yop2D | Réglages dans YopD |','|---|---|---|---|---|---|---|']
ordre=sorted(C, key=lambda k:(-C[k]['usage'], C[k]['nom']))
for k in ordre:
    c,eq=T[k]; v=C[k]; c4=K4[k]; rc=RC.get(k); nr=(f'{rc[0]} → {rc[1]}' if rc and rc[1] is not None else '')
    reg=[]
    for ch in v['champs']:
        s=ch['nom']
        if ch['options']: s+=' ('+', '.join(ch['options'])+')'
        reg.append(s)
    lignes.append(f"| {v['nom']} | {v['usage'] or ''} | {SYM[c4]} | {eq or '—'} | {nr} | {'; '.join(reg).replace('|','/') or '—'} | {yopd_reglages(eq).replace('|','/') if c!='M' else '—'} |")
open('ANNEXE_NOEUDS.md','w').write('\n'.join(lignes)+'\n')
print('ANNEXE_NOEUDS.md :', len(ordre), 'nœuds')

# ---------- 6. Le tableau « exemple par exemple »
src_ex = json.load(open(os.path.join(SITE, 'outils/exemples/source.json')))
noms = {}
for e in (src_ex['exemples'] if isinstance(src_ex, dict) else src_ex):
    n = e.get('nom'); noms[e['id']] = n.get('fr') if isinstance(n, dict) else n
print('\n| Exemple | Nœuds | ✅ | ✅⚠ | 🟠 | ❌ manquants |\n|---|---|---|---|---|---|')
for ex, cnt in sorted(R['par_ex'].items(), key=lambda x: (noms.get(x[0]) or x[0]).lower()):
    t = sum(cnt.values()); pc = lambda c_: round(100 * sum(v for k, v in cnt.items() if K4[k] == c_) / t)
    m = ', '.join(f"{R['nom'][k]} ×{v}" if v > 1 else R['nom'][k] for k, v in cnt.items() if K4[k] == 'M') or '—'
    print(f"| {noms.get(ex) or ex} | {t} | {pc('E')} % | {pc('E-')} % | {pc('A')} % | {m} |")
