# Editor con le carte delle fonti sotto le aree: file SOLO locale (le scansioni non vanno online né su GitHub)
import sys,json,base64,io,re,numpy as np,cv2
sys.path.insert(0,'/home/claude/build/atlas'); sys.path.insert(0,'/home/claude/build/atlas/seg')
from tps import fwd,inv
F='/home/claude/fonti/essential-atlas/'; SEG='/home/claude/build/atlas/seg/'
MAPS={ # nome: (titolo, scansione, registrazione, affine verso la carta della Grande Guerra Sith o None)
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
 'nsw':('Nuove Guerre Sith',F+'web/TEA_NewSithWars-TEA.jpg','nsw',None),
 'o66':('Guerre dei Cloni',F+'utente/cw_o66.png','o66',None),
}
DEF=[(r'^(xim|huttemp)$','xim'),(r'^(lgr1|lgr1t|tion|tion25|hutt1|scisma)','er'),(r'^(rge[124]|rge3$|crep|rep\d)','ge'),(r'^(rge3a|corel|expl|hutt15)$','alsakan'),(r'^(rcx|rcxh|hutt12)$','contispex'),
 (r'^sithemp$','sith'),(r'^(mandcon)$','mw'),(r'^(revan|lgr2j)$','jcw'),(r'^(lgr2|hutt2|lgr2gg|lgr2cw|sithgg|sithcw)$','gsw'),(r'^(nsw|lgr3|hutt3)','nsw'),(r'^(hr\d|cw\d|o66)','o66')]
OUT={}
for k,(tit,img,reg,aff) in MAPS.items():
    im=cv2.imread(img); h,w=im.shape[:2]
    f=fwd(reg)
    if aff:
        A=np.load(SEG+aff+'.npy'); A3=np.vstack([A,[0,0,1]]); Ai=np.linalg.inv(A3)
        ys,xs=np.mgrid[0:h:20,0:w:20]; c=np.c_[xs.ravel(),ys.ravel(),np.ones(xs.size)]@A3.T; q=f(c[:,:2])
    else:
        ys,xs=np.mgrid[0:h:20,0:w:20]; q=f(np.c_[xs.ravel(),ys.ravel()].astype(float))
    x0,y0=q.min(0); x1,y1=q.max(0)
    W=1400; s=W/(x1-x0); H=int((y1-y0)*s)
    gx,gy=np.meshgrid(x0+(np.arange(W)+.5)/s,y0+(np.arange(H)+.5)/s)
    g=inv(reg,size=(2400,2400))(np.c_[gx.ravel(),gy.ravel()])
    if aff: g=(np.c_[g,np.ones(len(g))]@Ai.T)[:,:2]
    mx=g[:,0].reshape(H,W).astype(np.float32); my=g[:,1].reshape(H,W).astype(np.float32)
    bad=(g[:,0]==0)&(g[:,1]==0)
    mx[bad.reshape(H,W)]=-1
    o=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0))
    ok,b=cv2.imencode('.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,72])
    OUT[k]={'t':tit,'x':round(x0,1),'y':round(y0,1),'w':round(x1-x0,1),'h':round(y1-y0,1),'d':'data:image/jpeg;base64,'+base64.b64encode(b).decode()}
    cv2.imwrite('/home/claude/fonti/editor/prev_%s.jpg'%k,cv2.resize(o,None,fx=.4,fy=.4)); print(k,len(b)//1024,'KB')
t=open('/home/claude/build/editor/editor.html').read()
t=t.replace('<title>Cronache della Galassia — editor delle carte</title>','<title>Editor delle carte, con le fonti (solo locale)</title>')
css='#bgsel{width:100%;padding:6px;border-radius:6px;background:#0a1019;color:var(--tx);border:1px solid var(--line)}'
t=t.replace('</style>',css+'</style>',1)
t=t.replace('<div class="row"><input id="pq"','<div class="row" style="align-items:center;gap:6px"><select id="bgsel"></select></div><div class="row" style="align-items:center;gap:6px">Opacità <input id="bgop" type="range" min="0" max="100" value="70" style="flex:1"></div><div class="row"><input id="pq"',1)
js=('const BG='+json.dumps(OUT,separators=(',',':'))+';const BGDEF='+json.dumps(DEF)+';let bgk="";'
 "const bgFor=k=>{for(const [r,m] of BGDEF)if(new RegExp(r).test(k))return m;return ''};"
 "$('#bgsel').innerHTML='<option value=\"\">Nessuna carta sotto</option>'+Object.keys(BG).map(k=>`<option value=\"${k}\">${BG[k].t}</option>`).join('');"
 "$('#bgsel').onchange=()=>{bgk=$('#bgsel').value;draw()};$('#bgop').oninput=()=>draw();")
t=t.replace("function draw(){\n let g='';","function draw(){\n let g='';if(bgk&&BG[bgk]){const b=BG[bgk];g+=`<image href=\"${b.d}\" x=\"${b.x}\" y=\"${b.y}\" width=\"${b.w}\" height=\"${b.h}\" preserveAspectRatio=\"none\" opacity=\"${$('#bgop').value/100}\"/>`}",1)
t=t.replace("function choose(k){sel=k;","function choose(k){sel=k;bgk=bgFor(k);$('#bgsel').value=bgk;",1)
t=t.replace("/*DATA*/","/*DATA*/",1)
t=t.replace("list();draw();\n</script>",js+"\nlist();draw();\n</script>",1)
assert 'BGDEF' in t and 'bgFor(k)' in t and '<image' in t
open('/home/claude/fonti/editor/editor-carte-con-fonti.html','w').write(t); print(len(t)//1024,'KB')
