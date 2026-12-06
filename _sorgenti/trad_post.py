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

FIX2=[("dell'Tecno Unione","della Tecno Unione"),("all'Tecno Unione","alla Tecno Unione"),("dall'Tecno Unione","dalla Tecno Unione"),("nell'Tecno Unione","nella Tecno Unione"),("sull'Tecno Unione","sulla Tecno Unione"),("L'Tecno Unione","La Tecno Unione"),("l'Tecno Unione","la Tecno Unione"),
("chiamate la Scettro delle Stagioni, dell'Alba e delle Ere","chiamate Scettro delle Stagioni, Verga dell'Alba e Scettro delle Ere"),
("<h2>La Scettro","<h2>Lo Scettro"),(". La Scettro",". Lo Scettro"),("alla Scettro","allo Scettro"),("la <b>Scettro","lo <b>Scettro"),("la Scettro","lo Scettro"),
("del Orlo Intermedio","dell'Orlo Intermedio"),("Dal Orlo Intermedio","Dall'Orlo Intermedio"),
("i <b>Guerre Alsakiane","le <b>Guerre Alsakiane"),("il primo dei Guerre Alsakiane","la prima delle Guerre Alsakiane"),("Il primo dei Guerre Alsakiane","La prima delle Guerre Alsakiane"),
("dai Confraternita","dalla Confraternita"),("dei Confraternita","della Confraternita"),
("Il più ambizioso dei Grandi Opere","La più ambiziosa delle Grandi Opere"),("il più grande dei Grandi Opere","la più grande delle Grandi Opere"),("quella dei Grandi Opere","quella delle Grandi Opere"),("Cancelliera dei Grandi Opere","Cancelliera delle Grandi Opere"),("Il nuovo Grande Opera","La nuova Grande Opera"),
(" Dalla Clan Vizsla nacque più tardi anche un gruppo minore, il Clan Vizsla.",""),("fondò una casata, la <b>Clan Vizsla</b>","fondò un clan, il <b>Clan Vizsla</b>"),("della Clan Vizsla","del Clan Vizsla"),("Dalla Clan Vizsla","Dal Clan Vizsla"),("la Clan Vizsla","il Clan Vizsla")]
for a,b in FIX2: s=s.replace(a,b)

# nomi dei luoghi sulle carte: nome del pianeta (alias HOLOMAP) invece del nome del sistema
import json as _j
_core=_j.load(open('/tmp/hm/core.json'))
_OV={'krownest':'Krownest','banchii':'Banchii','dalna':'Dalna','mon-cala':'Mon Cala','narkina':'Narkina 5','ilum':'Ilum','corellia':'Corellia','tatooine':'Tatooine','ord-mantell':'Ord Mantell','eronoh':"E'ronoh"}
_nm={}
for x in _core['systems']:
    n=_OV.get(x['id']) or x.get('alias') or x['name']
    _nm[x['id']]=n.split(' / ')[0]
_i=s.index('const PL={'); _j2=s.index('\n};',_i) if '\n};' in s[_i:_i+600000] else s.index('};',_i)
_blk=s[_i:_j2]
def _rp(m):
    k=m.group(1).strip("'\""); 
    return m.group(0) if k not in _nm else f"{m.group(1)}:[{_j.dumps(_nm[k],ensure_ascii=False)},"
_blk2=re.sub(r"('[^']+'|[a-z0-9_]+):\[(\"[^\"]*\"|'(?:[^'\\]|\\.)*'),",_rp,_blk)
s=s[:_i]+_blk2+s[_j2:]
open(P,'w').write(s)
print('traduzioni:',len(R))
