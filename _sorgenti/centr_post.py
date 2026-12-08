# dopo fill_gaps: col Legends acceso, dove c'è la Centralità lo Spazio Hutt è quello che le fa posto (hutt3L)
import re
P='/home/claude/cronache/index.html'; s=open(P).read()
s=re.sub(r"ar:\[[^\]]*'centr'[^\]]*\]",lambda m:re.sub(r"'hutt3(_[0-9a-f]+)?'","'hutt3L'",m.group(0)),s)
open(P,'w').write(s)
# L33 (Pietro): Sith, Repubblica in blu e spazio conteso dentro i confini del L32
s=open(P).read()
s=re.sub(r"(\n 'nuove-guerre-sith':\{c:[^\n]*?)ar:\[[^\]]*\]",lambda m:m.group(1)+"ar:['n33x','n33r','n33s','chiss','hapes']",s,count=1)
open(P,'w').write(s)
