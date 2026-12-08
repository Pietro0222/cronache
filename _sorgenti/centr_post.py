# dopo fill_gaps: col Legends acceso, dove c'è la Centralità lo Spazio Hutt è quello che le fa posto (hutt3L)
import re
P='/home/claude/cronache/index.html'; s=open(P).read()
s=re.sub(r"ar:\[[^\]]*'centr'[^\]]*\]",lambda m:re.sub(r"'hutt3(_[0-9a-f]+)?'","'hutt3L'",m.group(0)),s)
open(P,'w').write(s)
