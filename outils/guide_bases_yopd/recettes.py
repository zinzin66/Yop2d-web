"""Essaie chaque recette de la page « Les bases avec les nœuds » dans YopD et photographie ses nœuds."""
import json, os, sys
# YOPD = clone de YopD ; BIN = YopD compilé par outils_essai/controle/compiler.sh ; S = dossier de sortie
YOPD=os.environ['YOPD']; BIN=os.environ['YOPD_BIN']
S=os.environ['SORTIE']
sys.path.insert(0, YOPD+'/outils_essai/controle')
import robot
N=robot.noeud
def obj(nom, modele, x, y, **a):
    o=dict(nom=nom, modele=modele, x=float(x), y=float(y), z=0.0, angle=0.0, taille=1.0, comportement=0); o.update(a); return o
def projet(objets, noeuds, variables):
    return json.dumps({'version':2,'nom':'Bases','mode':'2d','ecran':'paysage','tableaux':[],'courante':0,'depart':0,'fonctions':[],
      'variables':[{'nom':v,'sorte':'entier','depart':'0','montree':False} for v in variables],
      'scenes':[{'nom':'Jeu','mode':'2d','objets':objets,'variables':[],'noeuds':noeuds,'cadre':{'x':0.0,'y':0.0,'hauteur':12.0}}]}, ensure_ascii=False)
btn=obj('btn1','ui_bouton',0,-3,texte='btn1',taille=1.5)
player=obj('player','Images2D/Box.png' if 0 else 'forme_carre',-4,1,teinte='#4DA6FF',taille=1.0)
score=obj('texte score','texte',0,4,texte='Score : {score}')
R={
 'bouton_deplacer': ([btn,player], [N(1,'Au clic sur un objet',2,objet=0),N(2,'Déplacer de',-1,objet=1,texte='1',texte2='0')], ['score'],
     ['gestes=0.5:0.75;0.5:0.75;0.5:0.75'], ['btn1'], {'x':'=player.x'}),
 'afficher_score': ([btn,score], [N(1,'Au clic sur un objet',2,objet=0),N(2,'Ajouter à variable',-1,variable='score',texte='1')], ['score'],
     ['gestes=0.5:0.75;0.5:0.75;0.5:0.75'], [], {}),
 'ramasser': ([dict(player,comportement=4),obj('piece','forme_rond',-1,1,teinte='#FFC83D',taille=0.8,tag='piece'),obj('piece 2','forme_rond',1,1,teinte='#FFC83D',taille=0.8,tag='piece'),score],
     [N(1,'Quand touche un tag',2,objet=0,texte='piece'),N(2,'Détruire',3,objet=-1),N(3,'Ajouter à variable',-1,variable='score',texte='1')], ['score'],
     ['manche=1,0'], [], {'reste':'=0'}),
}
for nom,(objets,noeuds,variables,mots,_,lire) in R.items():
    if len(sys.argv)>1 and sys.argv[1]!=nom: continue
    # 1. l'essai : une minuterie lit le résultat, à côté de la recette
    essai=list(noeuds); i=50; essai.append(N(i,'Au démarrage',i+1)); essai.append(N(i+1,'Attendre',i+2 if lire else -1,valeur=4.0))
    for k,(v,f) in enumerate(lire.items()): essai.append(N(i+2+k,'Modifier variable',-1,variable=v,texte=f))
    p=projet(objets,essai,variables+list(lire))
    e=('non relancé',[]) if 'photo' in sys.argv else robot.lancer(BIN,S,nom,['valeurs','photos','photo1=0.4']+mots,lambda b:robot.ecrire(b,p),ecran=90+2*list(R).index(nom))
    print('==',nom,e[0]); print('\n'.join(l for l in e[1] if 'valeur' in l or 'rouge' in l.lower() or 'erreur' in l.lower()))
    # 2. la photo : la recette seule
    q=projet(objets,[dict(n,x=n['x']+260,y=60) for n in noeuds],variables)
    e=robot.lancer(BIN,S,nom+'_photo',['photo_noeuds','photos','fenetre=1600x900','gestes=0'],lambda b:robot.ecrire(b,q),ecran=91+2*list(R).index(nom))
    print('photo',e[0],os.listdir(S+'/cas/'+nom+'_photo'))
