"""Classe chaque nœud Yop2D des exemples : E = même nœud dans YopD, A = nœud proche (à adapter), M = manque.
Usage (après releve.py) : python3 outils/conversion_yopd/classer.py
noeuds_yopd.txt = les 284 nœuds de YopD (tableau NOEUDS de Source/Samples/58_Yop2DMaquette/Yop2DMaquette.cpp, branche yopd).
Écrit correspondances.json et affiche le résultat exemple par exemple (voir CONVERSION_YOP2D_YOPD.md à la racine)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); os.chdir(ICI)
R = json.load(open('releve.json'))
# E = même nœud dans YopD ; A = existe mais avec moins d'options ou autrement (conversion partielle) ; M = manque dans YopD
T = {
'afficher_dialogue': ('A', 'Dire / Afficher (+ textes de dialogues.txt à recopier)'),
'modifier_variable': ('E', 'Modifier variable'), 'condition': ('E', 'Condition'),
'jouer_son': ('E', 'Jouer un son (sons du projet)'), 'effet_particules': ('A', 'Particules / Salve de particules (8 modèles dans YopD)'),
'modifier_propriete': ('A', 'à découper : Modifier le texte, Placer à, Opacité, Changer la taille, Modifier la progression'),
'NoeudEventClicObjet': ('E', 'Au clic sur un objet'), 'attendre': ('E', 'Attendre'), 'visibilite': ('E', 'Cacher / Montrer'),
'dire_phrase': ('E', 'Dire'), 'NoeudEventCollisionTag': ('E', 'Quand touche un tag'), 'ajouter_variable': ('E', 'Ajouter à variable'),
'appeler_evenement': ('E', 'Appeler un événement'), 'sautiller': ('A', 'Flotter / Grandir en douceur'),
'jouer_animation': ('A', "Jouer l'animation nommée"), 'changer_image': ('A', "Prendre l'image de (il faut un objet modèle)"),
'glisser_vers': ('E', 'Glisser vers un point / un objet'), 'detruire_objet': ('E', 'Détruire'), 'modifier_texte': ('E', 'Modifier le texte'),
'NoeudEventStart': ('E', 'Au démarrage'), 'tremblement_camera': ('E', 'Tremblement'),
'transition_ecran': ('A', "Transition de l'écran (4 formes dans YopD, 19 dans Yop2D)"),
'NoeudEventPersonnalise': ('E', 'Quand on appelle'), 'flash_ecran': ('E', 'Flash'), 'jouer_musique': ('E', 'Jouer une musique'),
'generer_clone': ('E', 'Créer une copie à / Faire apparaître'), 'filtre_ecran': ('A', "Filtre d'écran (4 filtres dans YopD, 32 dans Yop2D)"),
'recommencer_scene': ('E', 'Recommencer la scène'), 'changer_scene_transition': ('A', 'Aller à la scène en fondu (fondu seulement)'),
'definir_tag': ('E', 'Donner un tag'), 'repeter': ('E', 'Répéter'), 'ambiance': ('E', 'Ambiance'), 'NoeudEventChaqueImage': ('E', 'À chaque image'),
'detruire_apres': ('E', 'Détruire après'), 'jouer_mouvement': ('A', 'Suivre le parcours (fichiers .mouvement à transformer)'),
'pousser': ('E', 'Pousser (angle, force)'), 'changer_decor': ('E', 'Changer le décor'), 'terminer_histoire': ('M', ''),
'ouvrir_hud': ('E', 'Ouvrir le HUD'), 'fondu_ecran': ('E', "Fondu de l'écran"), 'arreter_musique': ('E', 'Arrêter la musique'),
'cacher_cases': ('E', 'Cacher les cases'), 'clignotement': ('E', 'Clignoter'), 'vibration': ('E', 'Vibration'),
'montrer_personnage': ('E', 'Montrer un personnage'), 'lumiere_source': ('E', 'Lumière'), 'modifier_taille': ('E', 'Changer la taille / Grandir en douceur'),
'NoeudEventDoigtAppuye': ('E', "Au toucher de l'écran"), 'physique_vitesse': ('E', 'Régler la vitesse'), 'bords_assombris': ('E', 'Bords assombris'),
'tirer': ('E', 'Tirer'), 'valeur_colonne_touchee': ('A', 'Case touchée'), 'valeur_ligne_touchee': ('A', 'Case touchée'),
'trainee_objet': ('A', 'Particules « Traînée »'), 'poser_choix': ('E', 'Poser un choix'), 'chemin_arreter': ('A', 'Arrêter'),
'attaquer': ('E', 'Attaquer'), 'limites_camera': ('E', 'Limites de la caméra'), 'cooldown': ('E', 'Pas plus souvent que'),
'surbrillance': ('E', 'Halo lumineux'), 'teinte_ecran': ('E', "Teinte de l'écran"), 'zoom_ecran': ('E', 'Zoom'),
'changer_amitie': ('M', ''), 'missile_guide': ('M', ''), 'fixer_camera': ('E', 'La caméra suit'), 'elasticite_camera': ('E', 'Douceur de la caméra'),
'tourner_continu': ('E', 'Tourner'), 'arret_sur_image': ('E', 'Arrêt sur image'), 'particules_marche': ('A', 'Particules (choix « Arrêter »)'),
'si_case_accessible': ('E', 'Si la case touchée est accessible'), 'chemin_vers_objet': ('A', "Poursuivre / S'approcher par les cases"),
'impulsion': ('A', 'Sauter / Pousser'), 'NoeudEventMaintenuObjet': ('A', 'Appui long sur un objet'), 'si_au_sol': ('E', 'Si au sol'),
'NoeudEventBoutonRetour': ('E', 'Bouton retour'), 'tour_suivant': ('E', 'Passer au tour suivant'), 'changer_comportement': ('E', 'Changer le comportement'),
'lumiere_cycle': ('E', 'Cycle jour et nuit'), 'definir_fiche': ('M', ''), 'montrer_cases': ('E', 'Montrer les cases accessibles'),
'modifier_stat': ('M', ''), 'garder_dans_ecran': ('E', "Garder dans l'écran"), 'electrocution': ('E', 'Électrocution'),
'deplacer': ('E', 'Déplacer de / Placer à'), 'sequence': ('E', 'Séquence'), 'physique_changer': ('A', 'Rebond et frottement / Figer / libérer'),
'physique_lier': ('E', 'Relier'), 'arreter_animation': ('A', "Vitesse de l'animation / Jouer l'animation nommée"), 'si_tour_de': ('E', "Si c'est le tour de"),
'infliger_degats': ('E', 'Enlever de la vie'), 'physique_monde': ('E', 'Gravité du monde'), 'detruire_par_tag': ('E', 'Détruire par tag'),
'ecran_titre_histoire': ('M', ''), 'tester_amitie': ('M', ''), 'limiter_valeur': ('E', 'Limiter variable'), 'mode_roman': ('E', 'Mode roman'),
'chemin_vers_case': ('E', 'Aller à la case'), 'marquer_joue': ('E', 'Marquer comme ayant joué'), 'placer_copie_scene': ('E', 'Placer une scène'),
'physique_test': ('A', 'Si en mouvement / Si au sol'), 'NoeudEventChoc': ('A', 'Quand se touchent'), 'passage_decor': ('E', 'Passage dans le décor'),
'NoeudEventVariableChange': ('E', 'Variable changée'), 'modifier_couleur': ('E', 'Changer la couleur'), 'journal': ('E', 'Noter dans le journal'),
'NoeudEventFinClicObjet': ('E', 'Fin de clic sur un objet'), 'mode_sms': ('E', 'Mode SMS'), 'si_a_joue': ('E', 'Si a déjà joué'),
'definir_vie': ('E', 'Donner de la vie'), 'suivre_parcours': ('E', 'Suivre le parcours'), 'si_stat': ('M', ''),
'grille_remplir': ('E', 'Remplir la grille'), 'grille_jouer': ('E', 'Grille à aligner 3'), 'demander_texte': ('E', 'Demander un texte'),
'lumiere_ambiance': ('E', 'Obscurité'), 'arreter_passages': ('E', 'Arrêter les passages'), 'compte_a_rebours': ('E', 'Compte à rebours'),
'selon_valeur': ('E', 'Selon la valeur'), 'chemin_vers_point': ('A', 'Glisser vers un point (sans chemin)'), 'melanger_places': ('E', 'Mélanger les places'),
'fondu': ('E', 'Fondu'), 'si_hors_ecran': ('E', "Si hors de l'écran"), 'arreter_filtre': ('A', "Filtre d'écran « Aucun »"),
'rotation': ('E', "Régler l'angle"), 'debloquer_succes': ('E', 'Débloquer un succès'), 'camera_doigt': ('E', 'Caméra au doigt'),
'arreter_minuteur': ('A', 'Arrêter le compte à rebours'), 'choisir_cible': ('A', 'Trouver le plus proche'), 'orienter_vers': ('E', 'Orienter vers'),
}
yopd = {l.split('|')[0].strip() for l in open('noeuds_yopd.txt')}
manque = [k for k in R['usage'] if k not in T]; assert not manque, manque
for k, (c, n) in T.items():
    for part in n.split(' (')[0].split(' / '):
        p = part.split(' «')[0].strip()
        if c != 'M' and p and p not in yopd and not p.startswith('à découper'): print('?? nom YopD inconnu :', k, '->', p)
json.dump(T, open('correspondances.json', 'w'), ensure_ascii=False, indent=1)
U = R['usage']; tot = sum(U.values())
for c in 'EAM':
    ks = [k for k in U if T[k][0] == c]
    print(c, len(ks), 'sortes', sum(U[k] for k in ks), 'nœuds', round(100 * sum(U[k] for k in ks) / tot, 1), '%')
print()
for ex, cnt in sorted(R['par_ex'].items()):
    t = sum(cnt.values()); e = sum(v for k, v in cnt.items() if T[k][0] == 'E'); a = sum(v for k, v in cnt.items() if T[k][0] == 'A')
    m = {R['nom'][k]: v for k, v in cnt.items() if T[k][0] == 'M'}
    print(f"{ex:20s} {t:4d} E{100*e/t:5.0f}% A{100*a/t:4.0f}% M {m}")
