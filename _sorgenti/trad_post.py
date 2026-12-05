# Traduzioni: applica al libro costruito le scelte di traduzione (traduzioni.tsv: italiano usato -> forma verificata o inglese)
import re
P='/home/claude/cronache/index.html'
s=open(P).read()
R=[l.split('\t') for l in open('/home/claude/build/traduzioni.tsv').read().strip().split('\n') if l and not l.startswith('#')]
R.sort(key=lambda x:-len(x[0]))
for a,b,k in R: s=s.replace(a,b)
# articoli davanti ai nomi inglesi
FIX=[("i Star Dragons","gli Star Dragons"),("I Star Dragons","Gli Star Dragons"),("L'Tapani Empire","Il Tapani Empire"),("l'Tapani Empire","il Tapani Empire"),
("l'Galactic Systems Accord","il Galactic Systems Accord"),("l'Rift Alliance","la Rift Alliance")]
for a,b in FIX: s=s.replace(a,b)
open(P,'w').write(s)
print('traduzioni:',len(R))
