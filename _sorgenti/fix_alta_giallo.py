# Vol II: l'area «Repubblica e Frontiera» torna gialla (#ffd21f); la persero nell'esportazione del commit 72ccccb
import re,sys
f=sys.argv[1];s=open(f).read()
pat=re.compile(r'("ev3_(?:alta-[a-z\-]+|crisi-di-jedha)_\d+":\{"name":"Repubblica e Frontiera"(?:,"note":"[^"]*")?,"col":")#7fd6e0"')
s,n=pat.subn(r'\1#ffd21f"',s);open(f,'w').write(s);print('aree Vol II ricolorate:',n)
# Etichetta delle zone miste: «Zona d'influenza hutt» (richiesta di Pietro, 13 dicembre)
s=open(f).read()
s=s.replace('"Zona mista Repubblica/Hutt"','"Zona d\'influenza hutt"').replace('"Zona mista Impero/Hutt"','"Zona d\'influenza hutt"')
open(f,'w').write(s);print('zone miste rinominate')
