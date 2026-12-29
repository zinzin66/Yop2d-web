#!/usr/bin/env python3
"""YopD s'appelle YopNext depuis l'essai 288 (28/12/2026, décision de l'utilisateur) : remplace le nom affiché dans les textes du site.

    python3 outils/renommer_yopnext.py        puis relancer generer_yopd.py, generer_accueil.py, generer_llms_full.py

Peut être relancé sans danger (par exemple après la fusion d'une demande écrite avant le changement de nom).
NE CHANGE PAS : les adresses (/yopd/), les noms de fichiers et de dossiers en minuscules, les notes d'histoire (GARDER) et le texte de
accueil_yopd.py / llms_yopd.py qui dit que YopNext s'appelait YopD (écrit « Yop\\u0044 » dans ces fichiers, ou entre les repères).
"""
import os, re, subprocess

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GARDER = re.compile(r'^(CLAUDE|DEMANDES|DEFAUTS|SORTIE|PROJET|PROPOSITION|FICHES)[^/]*\.md$|^outils/renommer_yopnext\.py$')
# Le turc accorde la fin du mot avec le son du nom : YopD'nin -> YopNext'in...
TURC = {"nin": "in", "deki": "teki", "den": "ten", "de": "te", "yi": "i", "ye": "e", "yle": "le", "si": "i"}


def changer(texte):
    texte = re.sub(r"YopD(['’]|&#x27;)(nin|deki|den|de|yi|ye|yle|si)(?![a-zçğıöşü])", lambda m: 'YopNext' + m.group(1) + TURC[m.group(2)], texte)
    return texte.replace('YopD', 'YopNext')


def main():
    n = 0
    for chemin in subprocess.run(['git', 'grep', '-lIz', 'YopD'], cwd=RACINE, capture_output=True, text=True).stdout.split('\0'):
        if not chemin or GARDER.search(chemin):
            continue
        plein = os.path.join(RACINE, chemin)
        avant = open(plein, encoding='utf-8', newline='').read()
        apres = changer(avant)
        if apres != avant:
            open(plein, 'w', encoding='utf-8', newline='').write(apres)
            n += 1
    print(n, 'fichiers changés')


if __name__ == '__main__':
    main()
