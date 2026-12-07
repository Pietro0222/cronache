# per ogni fotogramma del video: quali sistemi di HOLOMAP cadono nel rosso dell'Impero (fonti/swtor fuori dal repo) -> seg/swtor_sys.json
import json,numpy as np
from swtor_seg import masks
import tps
inv=tps.inv('swtor',sm=150,size=(2700,1300))
core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
ids=[x['id'] for x in core['systems']]; Q=np.array([[x['x'],x['y']] for x in core['systems']],float)
px=inv(Q); res={}
for y in ['3667','3652','3640','3630']:
    m=masks(y); red=m['red']; H,W=red.shape; disk=m['red']|m['blue']|m['gold']
    xi=np.round(px[:,0]).astype(int); yi=np.round(px[:,1]).astype(int); ok=(xi>=0)&(yi>=0)&(xi<W)&(yi<H)&(px[:,0]!=0)
    r=[ids[i] for i in np.where(ok)[0] if red[yi[i],xi[i]]]
    res[y]=r; print(y,len(r))
json.dump(res,open('seg/swtor_sys.json','w'))
