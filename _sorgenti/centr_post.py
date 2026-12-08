# dopo fill_gaps: col Legends acceso, dove c'è la Centralità lo Spazio Hutt è quello che le fa posto (hutt3L)
import re
P='/home/claude/cronache/index.html'; s=open(P).read()
s=re.sub(r"ar:\[[^\]]*'centr'[^\]]*\]",lambda m:re.sub(r"'hutt3(_[0-9a-f]+)?'","'hutt3L'",m.group(0)),s)
open(P,'w').write(s)
# L33 (Pietro): Sith, Repubblica in blu e spazio conteso dentro i confini del L32
s=open(P).read()
open(P,'w').write(s)
# L33 primi nuclei sith; L34-L36 la carta delle Nuove Guerre Sith; L37 i confini massimi del L32 (Pietro)
s=open(P).read()
def _set(ch,ar,lg=None):
    global s
    def f(m):
        t=m.group(0); arr=list(re.finditer(r"ar:\[[^\]]*\]",t))
        for j,a in reversed(list(enumerate(arr))):
            new=lg if (lg is not None and (len(arr)==1 or j>0)) else ar
            t=t[:a.start()]+"ar:["+",".join("'%s'"%x for x in new)+"]"+t[a.end():]
        return t
    s=re.sub(r"\n '%s':\{c:[^\n]*"%ch,f,s,count=1)
_set('nuove-guerre-sith',['n33b','n33a','hutt3','chiss'],['n33b','n33a','hutt3L','chiss','hapes','centr'])
for ch in ['spada-oscura','sacco-tempio','caduta-coruscant']: _set(ch,['n33x','n33r','n33s','chiss','hapes'])
_set('ultimo-sith',['lgr37','hutt3','chiss'],['lgr37','hutt3L','chiss','hapes','centr'])
open(P,'w').write(s)
