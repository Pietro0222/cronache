# Pacchetto delle carte delle fonti per l'editor: SOLO locale (scansioni dei libri di Pietro: mai online né su GitHub)
import sys,json,base64,numpy as np,cv2
sys.path.insert(0,'/home/claude/build/atlas'); sys.path.insert(0,'/home/claude/build/atlas/seg')
from tps import fwd,inv
F='/home/claude/fonti/essential-atlas/'; SEG='/home/claude/build/atlas/seg/'
MAPS={
 'xim':('Conquiste di Xim',F+'utente/xim_full.png','xim',None),
 'er':('Repubblica antica (c. 22.000 BBY)',F+'web/Atlas_early_republic.jpg','er',None),
 'ge':('Galactic Explorations',F+'web/TEA_GalacticExplorations.jpg','gsw','A_GE'),
 'alsakan':('Guerre di Alsakan (Warfare)','/home/claude/fonti/warfare/alsakan.png','alsakan',None),
 'contispex':('Crociate di Contispex (Warfare)','/home/claude/fonti/warfare/contispex.png','contispex',None),
 'sith':('Spazio Sith',F+'web/TEA_SithSpace.jpg','sith',None),
 'ghw':('Grande Guerra Iperspaziale',F+'web/TEA_Great_Hyperspace_War_map.jpg','gsw','A_TEA_Great_Hyperspace_War_map'),
 'gsw':('Grande Guerra Sith',F+'web/TEA_GreatSithWar.jpg','gsw',None),
 'mw':('Guerre mandaloriane',F+'web/TEA_MandWars_Map.jpg','gsw','A_TEA_MandWars_Map'),
 'jcw':('Guerra civile Jedi',F+'web/TEA_JediCivilWar.jpg','gsw','A_TEA_JediCivilWar'),
 'nsw':('Nuove Guerre Sith (saturata)',F+'utente/nsw_sat.jpg','nsw',None),
 'o66':('Guerre dei Cloni',F+'utente/cw_o66.png','o66',None),
 'sw3667':('Video SWTOR, 3667 BBY','/home/claude/fonti/swtor/3667.png','swtor',None),
 'sw3652':('Video SWTOR, 3652 BBY','/home/claude/fonti/swtor/3652.png','swtor',None),
 'sw3640':('Video SWTOR, 3640 BBY','/home/claude/fonti/swtor/3640.png','swtor',None),
 'sw3630':('Video SWTOR, 3630 BBY','/home/claude/fonti/swtor/3630.png','swtor',None),
}
OUT={}
for k,(tit,img,reg,aff) in MAPS.items():
    im=cv2.imread(img); h,w=im.shape[:2]
    kw={'sm':150} if reg=='swtor' else {}
    f=fwd(reg,**kw)
    if aff:
        A=np.load(SEG+aff+'.npy'); A3=np.vstack([A,[0,0,1]]); Ai=np.linalg.inv(A3)
        ys,xs=np.mgrid[0:h:20,0:w:20]; c=np.c_[xs.ravel(),ys.ravel(),np.ones(xs.size)]@A3.T; q=f(c[:,:2])
    else:
        ys,xs=np.mgrid[0:h:20,0:w:20]; q=f(np.c_[xs.ravel(),ys.ravel()].astype(float))
    if reg=='swtor':  # solo il disco della galassia
        K=w/2576; cx,cy,R=1105*K,595*K,640*K; okm=((xs.ravel()-cx)**2+(ys.ravel()-cy)**2<R**2)&(xs.ravel()<1760*K); q=q[okm]
    x0,y0=np.percentile(q[:,0],0.5),np.percentile(q[:,1],0.5); x1,y1=np.percentile(q[:,0],99.5),np.percentile(q[:,1],99.5)
    x0,y0=max(x0,-100),max(y0,-100); x1,y1=min(x1,2100),min(y1,2100)
    W=1300; s=W/(x1-x0); H=int((y1-y0)*s)
    gx,gy=np.meshgrid(x0+(np.arange(W)+.5)/s,y0+(np.arange(H)+.5)/s)
    ikw={'sm':150,'size':(w+50,h+50)} if reg=='swtor' else {'size':(2400,2400)}
    g=inv(reg,**ikw)(np.c_[gx.ravel(),gy.ravel()])
    if aff: g=(np.c_[g,np.ones(len(g))]@Ai.T)[:,:2]
    mx=g[:,0].reshape(H,W).astype(np.float32); my=g[:,1].reshape(H,W).astype(np.float32)
    bad=((g[:,0]==0)&(g[:,1]==0)).reshape(H,W); mx[bad]=-1
    o=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0))
    ok,b=cv2.imencode('.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,70])
    OUT[k]={'t':tit,'x':round(x0,1),'y':round(y0,1),'w':round(x1-x0,1),'h':round(y1-y0,1),'d':'data:image/jpeg;base64,'+base64.b64encode(b).decode()}
    cv2.imwrite('/tmp/prev_%s.jpg'%k,cv2.resize(o,None,fx=.3,fy=.3)); print(k,len(b)//1024,'KB')
json.dump(OUT,open('/home/claude/fonti/editor/fonti-editor.json','w'),separators=(',',':'))
print('ok')
