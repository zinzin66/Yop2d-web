import os,re,sys,zlib
"""Liste (sans rien effacer) les fichiers de demonstration que YopD ne semble pas utiliser.
Usage : python3 -I outils/trier_fichiers_yopd.py <clone de yopd>. Voir PROJET_MODULES_YOPD.md.
Un fichier est juge utile si son chemin est cite dans le code, les outils ou un autre fichier utile :
un chemin fabrique par le programme n'est PAS vu, donc verifier chaque groupe avant d'effacer."""
R=os.path.abspath(sys.argv[1])+'/';S=R+'Source/Samples/58_Yop2DMaquette'
txt=''
for base in [S,R+'android/launcher-app/src/main/java',R+'android/launcher-app/src/main/AndroidManifest.xml',R+'script',R+'outils_essai',R+'Source/Samples/Sample.inl',R+'Source/Samples/Sample.h',R+'.github']:
    fs=[base] if os.path.isfile(base) else [os.path.join(a,f) for a,_,l in os.walk(base) for f in l]
    for f in fs:
        if re.search(r'\.(inl|cpp|h|kt|java|py|sh|js|html|yml|xml|txt|md)$',f): txt+=open(f,errors='ignore').read()
files={}
for d in ('bin/Autoload/LargeData','bin/Data','bin/CoreData'):
    for a,_,l in os.walk(R+d):
        for f in l: p=os.path.join(a,f); files[os.path.relpath(p,R+d)]=p
keepdirs=('Yop/','Ciels/','Personnages3D/','PolicesAsie/','GrandPrix/','Demarrage/','UI/')
used={f for f in files if f in txt or f.startswith(keepdirs) or files[f].startswith(R+'bin/CoreData')}
# suivre les références
todo=list(used)
while todo:
    b=open(files[todo.pop()],'rb').read().decode('latin1')
    for f in files:
        if f not in used and f in b: used.add(f); todo.append(f)
z=lambda p:(lambda b:min(len(b),len(zlib.compress(b,6))))(open(p,'rb').read())
from collections import Counter
r=Counter();c=Counter()
for f,p in files.items():
    if f not in used:
        k=('Autoload/' if 'Autoload' in p else 'Data/')+f.split('/')[0]; r[k]+=os.path.getsize(p); c[k]+=z(p)
for k,v in r.most_common(): print(f'{k:35}{v/1e6:6.1f} Mo{c[k]/1e6:6.1f} zip')
print('TOTAL',sum(r.values())/1e6,sum(c.values())/1e6)
print([f for f in used if 'Autoload' in files[f]])
