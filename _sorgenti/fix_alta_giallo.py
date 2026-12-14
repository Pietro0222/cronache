# Vol II: l'area «Repubblica e Frontiera» torna gialla (#ffd21f); la persero nell'esportazione del commit 72ccccb
import re,sys
f=sys.argv[1];s=open(f).read()
pat=re.compile(r'("ev3_(?:alta-[a-z\-]+|crisi-di-jedha)_\d+":\{"name":"Repubblica e Frontiera"(?:,"note":"[^"]*")?,"col":")#7fd6e0"')
s,n=pat.subn(r'\1#ffd21f"',s);open(f,'w').write(s);print('aree Vol II ricolorate:',n)
# Vol II: anche la zona mista con gli hutt passa dall'azzurro al giallo della Repubblica (righe giallo e verde)
s=open(f).read()
pat2=re.compile(r'("ev3_(?:alta-[a-z\-]+|crisi-di-jedha)_\d+":\{"name":"Zona mista Repubblica/Hutt","col":")#7fd6e0"')
s,n2=pat2.subn(r'\1#ffd21f"',s);open(f,'w').write(s);print('zone miste Vol II ricolorate:',n2)
# Etichetta delle zone miste: «Zona d'influenza hutt» (richiesta di Pietro, 13 dicembre)
s=open(f).read()
s=s.replace('"Zona mista Repubblica/Hutt"','"Zona d\'influenza hutt"').replace('"Zona mista Impero/Hutt"','"Zona d\'influenza hutt"')
open(f,'w').write(s);print('zone miste rinominate')
# Vol I cap. L33 «Le Nuove Guerre Sith»: rosso solo il blocco Sith di destra; gli altri due tornano alla Repubblica (viola);
# il frammento viola chiuso nel blocco di destra passa ai Sith (richiesta di Pietro, 13 dicembre)
import json as _j
from shapely.geometry import Polygon as _P,MultiPolygon as _MP
from shapely.ops import unary_union as _U
s=open(f).read()
def _get(k):
    key=f'"{k}":';i=s.index(key);o,e=_j.JSONDecoder().raw_decode(s,i+len(key));return o,i+len(key),e
def _eo(rings):
    g=None
    for r in rings:
        p=_P(r).buffer(0)
        g=p if g is None else g.symmetric_difference(p)
    return g
def _rings(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.area<5: continue
        out.append([[round(x,1),round(y,1)] for x,y in p.exterior.coords])
        for h in p.interiors:
            if _P(h).area>5: out.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return out
SK,RK='ev3_nuove-guerre-sith_0','ev3_nuove-guerre-sith_3'
S,_,_=_get(SK);R,_,_=_get(RK)
if len(S['poly'])==6:
    sp=[_P(r).buffer(0) for r in S['poly']]
    dx=[p for p in sp if p.bounds[0]>1030]                 # blocco di destra (S0, S1)
    sx=[p for p in sp if p.bounds[0]<=1030]                # blocchi centrale e sinistro
    rep=_eo(R['poly'])
    micro=[_P(r).buffer(0) for r in R["poly"] if _P(r).area<400 and _P(r).distance(_U(dx))<1]
    sith=_U(dx+micro).buffer(.8).buffer(-.8)
    rep=_U([rep]+[_P(p.exterior) for p in sx]).buffer(.8).buffer(-.8).difference(sith)
    S['poly']=_rings(sith);R['poly']=_rings(rep)
    for k,o in ((SK,S),(RK,R)):
        _,a,e=_get(k);s=s[:a]+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+s[e:]
    open(f,'w').write(s);print('L33: Sith solo a destra, micro frammenti:',len(micro))
# Legends in oro anche dove il verde era scritto direttamente (capitoli Legends, mappe, variabile --lg)
s=open(f).read();n=s.count('#7ee0b5');s=s.replace('#7ee0b5','#e6b84a');open(f,'w').write(s);print('verde Legends sostituito:',n)
# «Pace Fredda» si chiama ovunque «Guerra Fredda» (richiesta di Pietro, 13 dicembre)
s=open(f).read();n=s.count('La Pace Fredda');s=s.replace('La Pace Fredda','La Guerra Fredda');open(f,'w').write(s);print('Pace Fredda rinominata:',n)
# Vol VI: «Il figlio di Jabba» (circa 14 ABY) spostato dopo «Oltre la barriera»: prende la carta di quel momento,
# cioè le aree del capitolo precedente nell'ordine (niente più signore della guerra Harrsk), con i propri luoghi
s=open(f).read()
_m=re.search(r"(\n 'nuova-hutt':\{c:'[^']*',col:'[^']*',pts:\[[^\]]*\],lab:\{[^}]*\},lv:\d+,ar:\[)([^\]]*)(\])",s)
_a=re.search(r"\n 'nuova-at-attin':\{c:'[^']*',col:'[^']*',pts:\[[^\]]*\],lab:\{[^}]*\},lv:\d+,ar:\[([^\]]*)\]",s)
if _m and _a: s=s[:_m.start(2)]+_a.group(1)+s[_m.end(2):];open(f,'w').write(s);print('carta di nuova-hutt allineata a nuova-at-attin')
# Carte: i confini delle regioni sotto le aree sempre tutti attivi, anche l'Orlo Esterno (richiesta di Pietro, 13 dicembre)
s=open(f).read();_a="REGC.filter(x=>x[0]=='hutt'?false:x[1]<=lv)";n=s.count(_a);s=s.replace(_a,"REGC.filter(x=>x[0]!=='hutt')");open(f,'w').write(s);print('regioni sempre attive:',n)

# 13 dicembre, sera: richieste di Pietro
s=open(f).read()
# timeline: 0 al posto della P per il Prologo
a="${v.pro?'P':v.n}";print('timeline 0:',s.count(a));s=s.replace(a,"${v.pro?'0':v.n}")
# capitolo 1 (La Forza e i mondi): regioni non colorate
a="'forza-mondi':{c:'ilum',";print('cap1 regioni:',s.count(a));s=s.replace(a,"'forza-mondi':{rgl:1,c:'ilum',",1)
# capitolo 1: regioni colorate con le etichette colorate in legenda (solo qui)
a="const leg=[...DL.map(";print('legenda regioni:',s.count(a))
s=s.replace(a,"const RGN={deep:'Nucleo Profondo',core:'Mondi del Nucleo',col:'Colonie',inn:'Orlo Interno',exp:'Regione d\\'Espansione',mid:'Orlo Intermedio',outer:'Orlo Esterno'};const leg=[...(M.rgl?[...REGC].reverse().filter(x=>RGN[x[0]]).map(([k,,c])=>`<li style=\"color:${c}\"><i style=\"background:${c};opacity:.6;border:1px solid ${c}\"></i>${RGN[k]}</li>`):[]),...DL.map(",1)
for x in ["fill-opacity=\"${(M.ar||[]).length?0:.13}\"","stroke=\"${(M.ar||[]).length?'#9fb0c8':c}\"","stroke-opacity=\"${(M.ar||[]).length?.22:.55}\""]:
  y=x.replace('(M.ar||[]).length','((M.ar||[]).length||M.nc)');print('nc',s.count(x));s=s.replace(x,y)
# carta per La Madre e gli Antichi (Legends): Killik di Alderaan, Centerpoint nel sistema corelliano, il Maw; Gree e Kwa
a="\n architetti:{"
if "\n 'madre-antichi':{c:" not in s and a in s:
  s=s.replace(a,"\n 'madre-antichi':{c:'maw-cluster',col:'#e6b84a',pts:['maw-cluster','alderaan','corellia'],lab:{},lv:0,ar:['gree','kwa']},"+a,1);print('carta madre-antichi aggiunta')
open(f,'w').write(s)

# 13 dicembre, sera: aree continue Prologo/Vol I (solo aggiunte o tolte, forme invariate)
s=open(f).read()
def addar(cid,keys,extra=''):
    global s
    m=re.search(r"(\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,)?c:'[^\n]*?\bar:\[)([^\]]*)(\])",s)
    if not m: print('!! carta non trovata',cid);return
    cur=m.group(2);add=''.join(f",'{k}'" for k in keys if f"'{k}'" not in cur)
    s=s[:m.start(3)]+add+m.group(3)+(extra if extra and 'dots:' not in m.group(0) else '')+s[m.end(3):]
addar('tempesta-forza',['herglic'],",dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'")
addar('primi-voli',['huttemp'])
for c in ['primo-tempio','mondo-cristalli']: addar(c,['humancore','herglic','rakresti','ev3_mondi-fondatori_2'])
for c in ['mondi-fondatori','scisma-tion','iperspazio','mondi-forza','ordu-aspectu','schiavisti','grande-manifesto','alsakan','cataclismi-hutt']: addar(c,['herglic'])
open(f,'w').write(s);print('aree continue applicate')

# continuità Prologo → Vol I (13 dicembre, sera)
s=open(f).read()
# 25.800 BBY: gli Hutt sono ancora sudditi dei Rakata (cap. Xim), niente Impero Hutt
s=s.replace("'tempesta-forza':{c:'tython',col:\"#8D79C6\",pts:['tython'],lab:{'ahch-to':[18,8,'start']},lv:0,ar:['huttemp','herglic']","'tempesta-forza':{c:'tython',col:\"#8D79C6\",pts:['tython'],lab:{'ahch-to':[18,8,'start']},lv:0,ar:['herglic']")
# La via delle stelle (c. 30.000-27.000 BBY): Rakata al culmine, Herglic già in viaggio, Kwa ormai decaduti
a="'via-stelle':{c:'devaron',col:'#9fb7d6',pts:['devaron','felucia','empress-teta','castell','coruscant'],lab:{},rt:['Linea Principale di Koros'],lv:0,ar:['gree','kwa'],lgm:{dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'}}"
b="'via-stelle':{c:'devaron',col:'#9fb7d6',pts:['devaron','felucia','empress-teta','castell','coruscant'],lab:{},rt:['Linea Principale di Koros'],lv:0,ar:['gree','herglic'],dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'}"
print('via-stelle:',s.count(a));s=s.replace(a,b)
open(f,'w').write(s)

# La tempesta della Forza spostata nel Prologo dopo La via delle stelle: carta coerente con la sequenza
s=open(f).read()
_m=re.search(r"\n 'tempesta-forza':\{c:[^\n]*",s)
if _m:
  s=s[:_m.start()]+"\n 'tempesta-forza':{c:'tython',col:'#e6b84a',pts:['tython'],lab:{},lv:0,ar:['gree','herglic'],dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'},"+s[_m.end():];print('carta tempesta-forza riscritta')
open(f,'w').write(s)

# didascalia «Nella storia»: data del capitolo senza doppioni canon/Legends
s=open(f).read()
a="const dt=dd?dd.textContent.trim():''"
b="const dt=dd?(()=>{const c=dd.cloneNode(true);c.querySelectorAll(document.body.classList.contains('lg')?'.nolg':'.lgonly').forEach(x=>x.remove());return c.textContent.trim()})():''"
print('data didascalia:',s.count(a));s=s.replace(a,b);open(f,'w').write(s)

# nuova linea del tempo nell'intestazione dei capitoli (asse dei volumi + lente sul volume con i capitoli)
s=open(f).read()
_i=s.find("/* linea del tempo nell'intestazione dei capitoli */")
_j=s.find("/* pagina di volume */",_i)
if _i>0 and _j>_i:
  NEW=r"""/* linea del tempo nell'intestazione dei capitoli */
(()=>{const VS=VOLS.filter(v=>!v.lg);const N=VS.length;
 const VSTART={prologo:'origini',vecchia:'25.000',alta:'500',caduta:'100',impero:'19 BBY',ribellione:'0',nuova:'5 ABY',ordine:'34',jedi:'35'};
 const VEND={prologo:'25.000 BBY',vecchia:'501 BBY',alta:'100 BBY',caduta:'19 BBY',impero:'0 BBY',ribellione:'5 ABY',nuova:'34 ABY',ordine:'35 ABY',jedi:'oggi'};
 const VFROM={prologo:'Prima della storia',vecchia:'25.000 BBY',alta:'500 BBY',caduta:'100 BBY',impero:'19 BBY',ribellione:'0 BBY',nuova:'5 ABY',ordine:'34 ABY',jedi:'35 ABY'};
 const EV={prologo:[['via-stelle','27.000 BBY','Nasce l\'iperguida']],
  vecchia:[['primo-tempio','25.025 BBY','Nasce l\'Ordine Jedi'],['mondi-fondatori','25.000 BBY','Fondazione della Repubblica'],['ultimo-sith','1032 BBY','Battaglia di Ruusan: i Sith scompaiono']],
  alta:[['alta-disastro','232 BBY','Grande Disastro iperspaziale'],['alta-caduta-starlight','230 BBY','Caduta del Faro Starlight'],['alta-fine-nihil','228 BBY','Sconfitta dei Nihil']],
  caduta:[['caduta-battaglia-naboo','32 BBY','Battaglia di Naboo: tornano i Sith'],['caduta-geonosis','22 BBY','Inizio delle Guerre dei Cloni'],['ordine-66','19 BBY','Ordine 66 e nascita dell\'Impero']],
  impero:[['impero-ghorman','2 BBY','Massacro di Ghorman'],['impero-atollon','2 BBY','Nasce l\'Alleanza Ribelle'],['impero-scarif','1 BBY','Battaglia di Scarif']],
  ribellione:[['ribellione-yavin','0 BBY','Distruzione della Morte Nera'],['ribellione-hoth','3 ABY','Battaglia di Hoth'],['ribellione-endor','4 ABY','Endor: muore l\'Imperatore'],['ribellione-jakku','5 ABY','Battaglia di Jakku: fine dell\'Impero']],
  nuova:[['nuova-concordato','5 ABY','Concordato galattico'],['nuova-legami','28 ABY','Leia fonda la Resistenza'],['nuova-kylo-ren','28 ABY','Distruzione del tempio di Luke'],['nuova-guerra-fredda','29 ABY','Il Primo Ordine si riarma']],
  ordine:[['ordine-starkiller','34 ABY','Distruzione della Repubblica'],['ordine-crait','34 ABY','Battaglia di Crait'],['ordine-exegol','35 ABY','Battaglia di Exegol: fine dei Sith']],jedi:[]};
 const chs=(v,lg)=>{const a=[];(v.parts||[]).forEach(p=>(p.ch||[]).forEach(c=>{if(c[2]&&(lg||!c[3]))a.push(c)}));return a};
 const SPAN={prologo:[-13000000000,-25000],vecchia:[-25000,-501],alta:[-500,-100],caduta:[-100,-19],impero:[-19,0],ribellione:[0,5],nuova:[5,34],ordine:[34,35],jedi:[35,36]};
 const VLAB={prologo:['13 miliardi BBY','25.000 BBY'],vecchia:['25.000 BBY','501 BBY'],alta:['500 BBY','100 BBY'],caduta:['100 BBY','19 BBY'],impero:['19 BBY','0 BBY'],ribellione:['0 BBY','5 ABY'],nuova:['5 ABY','34 ABY'],ordine:['34 ABY','35 ABY'],jedi:['35 ABY','']};
 const yrs=t=>{t=(t||'').replace(/(\d)\.(\d{3})/g,'$1$2').replace(/(\d+)\s*miliard[io]/g,(m,a)=>String(a*1e9)).replace(/(\d+)\s*milion[ei]/g,(m,a)=>String(a*1e6));const out=[];const re=/(\d+)\s*(BBY|ABY)?/g;let m,pend=[];while((m=re.exec(t))){pend.push(+m[1]);if(m[2]){pend.forEach(n=>out.push(m[2]==='BBY'?-n:n));pend=[]}}
  if(pend.length){const era=/ABY/.test(t)?1:-1;pend.forEach(n=>out.push(era*n))}return out};
 const mid=t=>{const y=yrs(t);return y.length?(Math.min(...y)+Math.max(...y))/2:null};
 const dtxt=(id,lg)=>{const sc=document.getElementById('v-'+id);const d=sc&&sc.querySelector('.meta2 dd');if(!d)return '';const c=d.cloneNode(true);c.querySelectorAll(lg?'.nolg':'.lgonly').forEach(z=>z.remove());return c.textContent.trim()};
 const bar=(v,sl,lg,dd)=>{const a=chs(v,lg);const k=a.findIndex(c=>c[2]===sl);if(k<0)return '';const sp=SPAN[v.id]||[0,1];
  const fy=v.id==='prologo'?(y=>{const a=Math.max(25000,-y);if(a>=1e6)return Math.max(0,Math.min(1/3,(Math.log10(13e9)-Math.log10(a))/(Math.log10(13e9)-6)/3));if(a>=1e5)return 1/3+(6-Math.log10(a))/3;return 2/3+(1e5-a)/(1e5-25000)/3}):(y=>Math.max(0,Math.min(1,(y-sp[0])/(sp[1]-sp[0]))));const X=f=>(12+76*f).toFixed(2);
  const ys=a.map(c=>mid(dtxt(c[2],lg)));
  for(let i=0;i<ys.length;i++)if(ys[i]===null||ys[i]<sp[0]-1||ys[i]>sp[1]+1){let p=i-1;while(p>=0&&ys[p]===null)p--;let q=i+1;while(q<ys.length&&(ys[q]===null))q++;const yp=p>=0?ys[p]:sp[0],yq=q<ys.length?ys[q]:sp[1];ys[i]=ys[i]===null?(yp+yq)/2:Math.max(sp[0],Math.min(sp[1],ys[i]))}
  let fk=fy(ys[k]);const yk=yrs(dtxt(sl,lg));let fa=yk.length?fy(Math.min(...yk)):fk,fb=yk.length?fy(Math.max(...yk)):fk;
  let yr=dtxt(sl,lg);if(v.id==='prologo'&&!yk.length){fa=0;fb=1/3;fk=1/6;yr=''}
  const E=(EV[v.id]||[]).map(e=>({e,f:fy(mid(e[1])),on:e[0]===sl}));
  const build=(W,mw,vis)=>{const ev=E.filter(o=>!o.on).map(o=>({o,f:o.f,px:(.12+.76*o.f)*W,w:Math.max(o.e[1].length*7,Math.min(mw,o.e[2].length*6.4))})).sort((p,q)=>p.f-q.f);
    const cl=[];ev.forEach(z=>{const g=cl[cl.length-1];if(g){const p=g[g.length-1];if(z.px-z.w/2<p.px+p.w/2+10){g.push(z);return}}cl.push([z])});
    let h=46,out='';
    cl.forEach(g=>{if(g.length===1){const z=g[0];out+=`<i class="tl2-k ${vis}" style="left:${X(z.f)}%;height:9px"></i><span class="tl2-e1 ${vis}" style="left:${X(z.f)}%"><b>${esc(z.o.e[1])}</b><span class="tl2-et">${esc(z.o.e[2])}</span></span>`;return}
     const toLeft=g[0].f>.42;const rows=toLeft?g:[...g].reverse();const x0=X(g[0].f),x1=X(g[g.length-1].f);
     rows.forEach((z,r)=>{const y=16+r*21,x=X(z.f);
      out+=`<i class="tl2-k ${vis}" style="left:${x}%;height:${y}px"></i>`;
      out+=toLeft?`<i class="tl2-h ${vis}" style="left:calc(${x0}% - 8px);width:calc(${(x-x0).toFixed(2)}% + 8px);top:${y}px"></i><span class="tl2-e2 ${vis} l" style="left:calc(${x0}% - 12px);top:${y}px"><b>${esc(z.o.e[1])}</b> ${esc(z.o.e[2])}</span>`
                 :`<i class="tl2-h ${vis}" style="left:${x}%;width:calc(${(x1-x).toFixed(2)}% + 8px);top:${y}px"></i><span class="tl2-e2 ${vis} r" style="left:calc(${x1}% + 12px);top:${y}px"><b>${esc(z.o.e[1])}</b> ${esc(z.o.e[2])}</span>`});
     h=Math.max(h,16+(g.length-1)*21+16)});
    return {out,h}};
  const M=build(350,96,'vm'),D=build(640,150,'vd');
  const evs=M.out+D.out,tks='';const rm=[0],rd=[0];const mx=()=>1;
  const L=VLAB[v.id]||['',''];const BK=f=>v.id==='prologo'&&fb>fa+.01&&(Math.abs(f-1/3)<.004||Math.abs(f-2/3)<.004);
  return `<div class="tl2-z ${lg?'lgonly':'nolg'}"><div class="tl2-tr"><div class="tl2-ln"><i style="width:${X(fa)}%"></i></div><span class="tl2-end${fa<.01?' hid':''}" style="left:12%">${fk<.12?'':`<em>${esc(L[0])}</em>`}</span><span class="tl2-end${fb>.99?' hid':''}" style="left:88%">${fk>.88?'':`<em>${esc(L[1])}</em>`}</span>${v.id==='prologo'?[[1/3,'1 milione BBY'],[2/3,'100.000 BBY']].map(([f,t])=>`<span class="tl2-brk${f>fa+.004&&f<fb-.004?' on':''}" style="left:${X(f)}%"><b></b>${Math.abs(fk-f)<.08?'':`<em>${t}</em>`}</span>`).join(''):''}<span class="tl2-m" style="left:calc(${X(fa)}% + ${BK(fa)?8:0}px);width:calc(${(X(fb)-X(fa)).toFixed(2)}% + ${8-(BK(fa)?8:0)-(BK(fb)?8:0)}px)"></span>${yr?`<span class="tl2-yr${fk<.22?' al':fk>.78?' ar':''}" style="left:${X(fk)}%">${esc(yr)}</span>`:''}</div><div class="tl2-evs2" style="--hm:${M.h}px;--hd:${D.h}px">${evs}</div></div>`};
 document.querySelectorAll('article.chap .chead .cl').forEach(cl=>{const sec=cl.closest('section');if(!sec)return;const sl=sec.id.replace(/^v-/,'');const ch=CH[sl];if(!ch)return;
  const ci=VS.findIndex(v=>v.id===ch.v);if(ci<0)return;const cur=VS[ci];
  const segs=VS.map((v,i)=>`<span class="tl2-s${i===ci?' on':''}" style="--c:${v.c}" title="${esc((v.pro?'Prologo':'Volume '+v.n)+' · '+v.t+' · '+(VDATE[v.id]||v.a))}"><b>${v.pro?'0':v.n}</b><i></i></span>`).join('');
  const g=.6,x1=(ci/N*100+g).toFixed(2),x2=((ci+1)/N*100-g).toFixed(2);
  const nav=document.createElement('div');nav.className='tline tl2';nav.style.setProperty('--c',cur.c);nav.setAttribute('aria-label','Posizione nella storia');
  nav.innerHTML=`<div class="tl2-ax">${segs}</div><div class="tl2-cone" style="--i:${ci}" aria-hidden="true"></div>${bar(cur,sl,false,sec.querySelector('.meta2 dd'))}${bar(cur,sl,true,sec.querySelector('.meta2 dd'))}`;
  cl.appendChild(nav)});
 /* date centrate sul periodo: si spostano solo quel tanto che serve per non uscire dalla linea */
 const fitYr=()=>document.querySelectorAll('.tl2-yr').forEach(e=>{e.classList.remove('al','ar');e.style.setProperty('--dx','0px');const box=e.closest('.tl2');if(!box||!e.offsetWidth)return;const B=box.getBoundingClientRect(),R=e.getBoundingClientRect();let dx=0;if(R.left<B.left+2)dx=B.left+2-R.left;else if(R.right>B.right-2)dx=B.right-2-R.right;e.style.setProperty('--dx',dx.toFixed(1)+'px')});
 fitYr();addEventListener('resize',fitYr);addEventListener('hashchange',()=>{setTimeout(fitYr,80);setTimeout(fitYr,700)});addEventListener('scroll',()=>{clearTimeout(fitYr.t);fitYr.t=setTimeout(fitYr,120)},{passive:true});document.addEventListener('click',()=>setTimeout(fitYr,60));setTimeout(fitYr,400)})();

"""
  s=s[:_i]+NEW+s[_j:];print('linea del tempo nuova')
open(f,'w').write(s)

# Impero zygerriano: cresce a cerchi intorno a Zygerria dai Mondi fondatori all'Ordu Aspectu, apice negli Schiavisti, poi resta solo Zygerria nel Grande Manifesto
import json as _j
_ZS=_j.load(open('/home/claude/build/zyg_stadi.json'))
_ZN={'mondi-fondatori':'Impero Schiavista Zygerriano','scisma-tion':'Impero Schiavista Zygerriano','iperspazio':'Impero Schiavista Zygerriano in espansione','mondi-forza':'Impero Schiavista Zygerriano in espansione','ordu-aspectu':'Impero Schiavista Zygerriano al suo apice','schiavisti':'Impero Schiavista Zygerriano al suo apice'}
_ZNOTE="ricostruzione: le fonti dicono che l'impero si estendeva su innumerevoli settori senza indicarne i confini; crescita a cerchi intorno al settore Chorlian (Zygerria) e forma massima da una carta di fan, fuori dai confini della Repubblica"
_dec=_j.JSONDecoder()
for _cid,_poly in _ZS.items():
  if _cid=='grande-manifesto': continue
  for _m in list(re.finditer(r'"(ev3_'+re.escape(_cid)+r'_\d+)":\{"name":"Impero Schiavista Zygerriano[^"]*"',s)):
    _st=_m.start()+len(_m.group(1))+3;_o,_end=_dec.raw_decode(s[_st:])
    _o['name']=_ZN[_cid];_o['note']=_ZNOTE;_o['poly']=_poly
    s=s[:_st]+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+s[_st+_end:];print('zyg',_cid)
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+'"zygrif":'+_j.dumps({'name':'Zygerria dopo la sconfitta','note':"dopo la guerra con la Repubblica il governo zygerriano resta confinato sul suo mondo d'origine (settore Chorlian di HOLOMAP)",'col':'#e0607a','poly':_ZS['grande-manifesto']},ensure_ascii=False,separators=(',',':'))+','+s[_i:]
addar('grande-manifesto',['zygrif'])
open(f,'w').write(s)

# Thisspias: Monarchia del Sangue (settore Farstey) dalle Grandi rotte agli Schiavisti; dal Grande Manifesto (20.019 BBY, adesione) il settore è della Repubblica
from shapely.geometry import Polygon as _Pg
from shapely.ops import unary_union as _uu
_F=_j.load(open('/home/claude/build/farstey.json'))
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+'"thisblood":'+_j.dumps({'name':'Monarchia del Sangue di Thisspias','note':"settore Farstey di HOLOMAP, che contiene Thisspias; la monarchia governava il pianeta prima della sua adesione alla Repubblica",'col':'#d9973a','poly':_F},ensure_ascii=False,separators=(',',':'))+','+s[_i:]
for _c in ['iperspazio','mondi-forza','ordu-aspectu','schiavisti']:
  addar(_c,['thisblood'])
_FG=_uu([_Pg(r).buffer(0) for r in _j.load(open('/home/claude/build/farstey_rep.json'))])  # Farstey e Prackla: Thisspias si collega alla Repubblica dentro la Regione d'Espansione
for _c in ['grande-manifesto','alsakan','cataclismi-hutt','pius-dea','tapani']:
  for _m in list(re.finditer(r'"(ev3_'+re.escape(_c)+r'_\d+)":\{"name":"Repubblica Galattica[^"]*"',s)):
    _st=_m.start()+len(_m.group(1))+3;_o,_end=_dec.raw_decode(s[_st:])
    _P=_o['poly'];_P=_j.loads(_P) if isinstance(_P,str) else _P
    _rings=_P if _P and isinstance(_P[0][0],list) else [_P]
    _u=_uu([_Pg(r).buffer(0) for r in _rings if len(r)>2]+[_FG]);_u=_u.union(_u.buffer(3).buffer(-3).intersection(_FG.buffer(10)))
    _gs=_u.geoms if hasattr(_u,'geoms') else [_u]
    _o['poly']=[[[round(x,1),round(y,1)] for x,y in r.coords] for p in _gs if p.area>1 for r in [p.exterior,*p.interiors]]
    s=s[:_st]+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+s[_st+_end:];print('farstey rep',_c,_m.group(1))
open(f,'w').write(s)

# Batuu: crocevia commerciale prima dell'iperspazio (settore Trilon), solo nel capitolo che lo racconta
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+'"batuuspot":'+_j.dumps({'name':"Batuu, crocevia prima dell'iperspazio",'note':"settore Trilon di HOLOMAP, che contiene Batuu",'col':'#4fc3c9','poly':_j.load(open('/home/claude/build/trilon.json'))},ensure_ascii=False,separators=(',',':'))+','+s[_i:]
for _c in ['primi-viaggiatori','architetti','madre-antichi','via-stelle','tempesta-forza','primi-voli','xim','primo-tempio','mondo-cristalli','mondi-fondatori','scisma-tion','iperspazio']: addar(_c,['batuuspot'])  # Batuu crocevia fino all'apertura delle grandi rotte, che lo tagliano fuori
open(f,'w').write(s)

# (La Tribù Perduta ora usa la carta del capitolo 18: l'isola di Repubblica a Koba/Riflor/Toledian non c'è più)

# Dopo l'Ordine 66: niente più «zone senza legge» (diventano Impero); l'ex Confederazione in resa si riduce poco a poco
# (settori ancora separatisti nella carta di fan di riferimento, solo dentro gli ex territori separatisti) fino a sparire nello Spazio Selvaggio
_H=_j.load(open('/home/claude/build/separatisti_hold.json'))
_core=_j.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
_SG={x['id']:_uu([_Pg(p[0]).buffer(0) for p in x['parts'] if len(p[0])>2]) for x in _core['coreSectors'] if x['parts'] and x['parts'][0]}
def _get(k):
  _st=s.index('"'+k+'":{')+len(k)+3;_o,_end=_dec.raw_decode(s[_st:]);return _st,_end,_o
def _geo(o):
  P=o['poly'];P=_j.loads(P) if isinstance(P,str) else P;R=P if P and isinstance(P[0][0],list) else [P]
  from shapely.geometry import MultiPolygon as _MP
  g=None
  for r in R:
    if len(r)<3: continue
    q=_Pg(r).buffer(0);g=q if g is None else g.symmetric_difference(q)
  return g
def _rings(g):
  gs=g.geoms if hasattr(g,'geoms') else [g]
  return [[[round(x,1),round(y,1)] for x,y in r.coords] for p in gs if p.area>1 for r in [p.exterior,*p.interiors]]
def _put(k,o):
  global s
  _st,_end,_=_get(k);s=s[:_st]+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+s[_st+_end:]
_,_,_EXo=_get('ev3_caduta-nuovo-ordine_5');_EXG=_geo(_EXo).union(_geo(_get('ev3_ordine-66_0')[2])).buffer(0)
def _arkeys(cid):
  m=re.search(r"\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*",s);return re.findall(r"'([^']+)'",re.search(r"\bar:\[([^\]]*)\]",m.group(0)).group(1))
def _setar(cid,keys):
  global s
  m=re.search(r"(\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*?\bar:\[)([^\]]*)(\])",s)
  s=s[:m.start(2)]+','.join(f"'{k}'" for k in keys)+s[m.end(2):]
_taken={'jospro','phelleem'}
_ST={'H19':set(_H['H19']),'H19b':set(_H['H19'])-_taken,'H18':set(_H['H18'])-_taken,'H17':set(_H['H17'])}
_SEQ=[('caduta-nuovo-ordine',None),('caduta-cloni-difettosi','H19'),('caduta-signore-oscuro','H19'),('caduta-sopravvissuti','H19b'),('caduta-kamino-perduta','H19b'),('impero-maschera','H18'),('impero-mon-cala','H18'),('impero-mercenari','H18'),('impero-tantiss','H18'),('impero-raada','H18'),('impero-stardust','H17'),('impero-sottomondo','H17')]
_made=set();_fixedemp=set()
for _c,_st_ in _SEQ:
  ks=_arkeys(_c);names={k:_get(k)[2]['name'] for k in ks if '"'+k+'":{' in s}
  zone=[k for k in ks if names.get(k,'').startswith('Zone senza legge')]
  emp=[k for k in ks if names.get(k,'')=='Impero Galattico']
  if zone and emp and emp[0] not in _fixedemp:
    eo=_get(emp[0])[2];g=_geo(eo)
    for z in zone: g=g.union(_geo(_get(z)[2]))
    g=g.buffer(0.4).buffer(-0.4);eo['poly']=_rings(g);_put(emp[0],eo);_fixedemp.add(emp[0])
  ks=[k for k in ks if k not in zone]
  if _st_:
    key='excis_'+_st_
    if key not in _made:
      g=_uu([_SG[x] for x in _ST[_st_] if x in _SG]).buffer(0.6).buffer(-0.6).intersection(_EXG)
      o=dict(_EXo);o['poly']=_rings(g)
      _i=s.index('const AREAS={')+len('const AREAS={');s=s[:_i]+'"'+key+'":'+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+','+s[_i:];_made.add(key)
    ks=ks+[key]
  _setar(_c,ks);print('separatisti',_c,_st_,len(zone))
open(f,'w').write(s)

# Prologo: Batuu anche nell'Impero Infinito; luoghi citati nel testo aggiunti alle carte; in legenda, con Legends spento, le aree Legends in giallo
addar('impero-infinito',['batuuspot'])
_NP=_j.load(open('/home/claude/build/pl_prologo.json'));_NP.update(_j.load(open('/home/claude/build/pl_vol1.json')))
_i=s.index('const PL={')+len('const PL={')
_have=set(re.findall(r"'([a-z0-9\-]+)':\[\"",s[_i:s.index('};',_i)]))
s=s[:_i]+''.join(f"'{k}':[{_j.dumps(v[0])},{v[1]},{v[2]},'hr']," for k,v in _NP.items() if k not in _have)+s[_i:]
def _addpts(cid,ids,lgonly=()):
  global s
  m=re.search(r"\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*",s);l=m.group(0)
  base=re.findall(r"'([^']+)'",re.search(r"\bpts:\[([^\]]*)\]",l).group(1))
  nb=base+[x for x in ids if x not in base]
  l2=re.sub(r"\bpts:\[[^\]]*\]","pts:["+','.join(f"'{x}'" for x in nb)+"]",l,count=1)
  lm=re.search(r"lgm:\{[^\n]*?\bpts:\[([^\]]*)\]",l2)
  if lm:
    lp=re.findall(r"'([^']+)'",lm.group(1));lp=lp+[x for x in list(ids)+list(lgonly) if x not in lp]
    l2=l2[:lm.start(1)]+','.join(f"'{x}'" for x in lp)+l2[lm.end(1):]
  elif lgonly:
    lp=nb+[x for x in lgonly if x not in nb]
    if 'lgm:{' in l2: l2=l2.replace('lgm:{',"lgm:{pts:["+','.join(f"'{x}'" for x in lp)+"],",1)
    else: l2=re.sub(r"\}\s*,?\s*$","",l2.rstrip())+",lgm:{pts:["+','.join(f"'{x}'" for x in lp)+"]}},"
  s=s.replace(l,l2,1);print('luoghi',cid,len(nb)-len(base),len(lgonly))
_addpts('forza-mondi',['atollon','hoth','jedha','lothal','moraband','yavin'])
_addpts('origini',['iktotch','tython','aargau','coruscant','vinsoth'])
_addpts('notron',['mandalore','roon'])
_addpts('primi-viaggiatori',['ontotho'])
_addpts('architetti',['kessel','coruscant','ciratu','diatia-major','penegelen','ianane'])
_addpts('madre-antichi',['coruscant','dathomir','caulus-tertius','shatuun'])
_addpts('impero-infinito',['dantooine','malachor','ziost','corellia','duro','tund'])
_addpts('via-stelle',['jerrilek','corellia'],lgonly=['benetage','foerost','kaikielius','kuar'])
_addpts('primi-voli',['anaxes','malachor','balmorra','corellia','neimoidia','tion','tund','byblos','commenor','loronar','new-plympto','rendili','roche','kintan','ginn-jump'])
_addpts('xim',['tion','varl','coruscant','felucia','amarin','dellalt','galidraan','jaminere','jhantoria','kanaver','livien','nuswatta'])
_a="filter(k=>AREAS[k]).map(k=>`<li><i style="
print('legenda gialla',s.count(_a))
s=s.replace(_a,"filter(k=>AREAS[k]).map(k=>`<li${!LG()&&LGA.has(k)?' style=\"color:var(--lg)\"':''}><i style=",1)
_a="DL.map(x=>`<li><i style="
print('legenda gialla punti',s.count(_a))
s=s.replace(_a,"DL.map(x=>`<li${!LG()&&/Impero Infinito/.test(x[1])?' style=\"color:var(--lg)\"':''}><i style=",1)
s=s.replace("const RGN={","const LGA=new Set(['gree','kwa','herglic','rakresti','huttemp','xim','xim_f17180','sharu']);const RGN={",1)
open(f,'w').write(s)

# linea del tempo: date agli estremi un po' più in alto; tacche di interruzione sulla scala del Prologo
_css=""".tl2-end em{bottom:19px!important}
.tl2-brk{position:absolute;top:50%;transform:translate(-50%,-50%);z-index:7;pointer-events:none}
.tl2-brk b{display:block;width:5px;height:13px;background:var(--void);border:solid color-mix(in srgb,var(--c) 70%,#fff);border-width:0 1.5px;transform:skewX(-24deg)}
.tl2-brk.on b{border-color:#e8eef6;box-shadow:-3px 0 6px -2px var(--c),3px 0 6px -2px var(--c)}
.tl2-end.hid{background:transparent!important}
.tl2-yr,.tl2-yr.al,.tl2-yr.ar{transform:translateX(calc(-50% + var(--dx,0px)))!important}
.tl2-yr:after,.tl2-yr.al:after,.tl2-yr.ar:after{left:calc(50% - var(--dx,0px))!important;right:auto!important}
.tl2-brk em{position:absolute;bottom:19px;left:50%;transform:translateX(-50%);font:500 10px/1 var(--f-m);font-style:normal;letter-spacing:.08em;color:var(--ink-dim);white-space:nowrap}
@media (max-width:640px){.tl2-brk em{font-size:9px}}"""
s=s.replace('</head>','<style>'+_css+'</style></head>',1)
open(f,'w').write(s)

# Spazio Sith dai Cent'anni di Oscurità alla Restaurazione (Legends acceso): espansione col Tempio di Coruscant, poi ritiro fino al solo Korriban
_SQ=_j.load(open('/home/claude/build/sith_seq.json'))
_SIT={'tempio-coruscant':'S160','qel-droma':'S125','guerre-jedi-sith':'S21'}  # nella Restaurazione resta l'area originale dei mondi sith, come nelle Guerre mandaloriane
def _maplines(cid):
  m=re.search(r"\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*",s);return m
_kro=[k for k in _arkeys('qel-droma') if any(w in _get(k)[2]['name'] for w in ('Krath','Onderon'))]
for _c,_st in _SIT.items():
  ks=_arkeys(_c)
  sk=[k for k in ks if 'Sith' in _get(k)[2]['name'] and 'Onderon' not in _get(k)[2]['name']]
  base=_get(sk[0])[2] if sk else _get('sithemp_p7f99d')[2]
  key='sithseq_'+_c
  g=_uu([_SG[x] for x in _SQ[_st] if x in _SG]).buffer(3).buffer(-3)
  if _c=='tempio-coruscant':
    # conquista fino a Coruscant: corridoio continuo dal blocco nord alla capitale, vuoti riempiti dentro l'Orlo Esterno, Spazio Hutt escluso
    from shapely.geometry import Point as _Pt,LineString as _LS
    from shapely.ops import nearest_points as _np
    _ri=s.index('const REG=')+len('const REG=');_REG,_=_dec.raw_decode(s[_ri:]);_OR=_Pg(_REG['outer']).buffer(0)
    _cor=_Pt(771.84,826.62);_blk=max((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:q.area)
    _d=_blk.distance(_cor);_cor_g=_blk.intersection(_cor.buffer(_d+70)).union(_cor.buffer(16)).convex_hull
    g=g.union(_cor_g).buffer(30).buffer(-30).intersection(_OR)
    from shapely.geometry import box as _box
    _rep=_uu([_geo(_get(_k)[2]) for _k in _arkeys(_c) if _get(_k)[2]['name'].startswith('Repubblica')]);_fill=g.union(_rep).buffer(45).buffer(-45).intersection(_OR).difference(_rep)
    for _k in _arkeys(_c):
      if _k.startswith('sithseq') or 'Sith' in _get(_k)[2]['name']: continue
      _fill=_fill.difference(_geo(_get(_k)[2]).buffer(0.3))
    _fill=_uu([q for q in (_fill.geoms if hasattr(_fill,'geoms') else [_fill]) if q.area>30 and q.distance(g)<3])
    g=g.union(_fill).buffer(1).buffer(-1)
    for _k in _arkeys(_c):
      if 'utt' in _get(_k)[2]['name']: g=g.difference(_geo(_get(_k)[2]).buffer(0.5))
    g=g.buffer(0)
  from shapely.geometry import Polygon as _P2
  g=_uu([_P2(q.exterior,[r for r in q.interiors if _P2(r).area>400]) for q in (g.geoms if hasattr(g,'geoms') else [g])])
  o=dict(base);o['poly']=_rings(g);o['note']="ricostruzione: confini da una carta di fan (canon) adattati alla storia Legends del sito"
  _i=s.index('const AREAS={')+len('const AREAS={');s=s[:_i]+'"'+key+'":'+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+','+s[_i:]
  nk=[k for k in ks if k not in sk]+[key]
  if _c=='tribu-perduta': nk+= [k for k in _kro if k not in nk]
  _setar(_c,nk)
  m=_maplines(_c);l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
  if lg:
    lk=re.findall(r"'([^']+)'",lg.group(1));lk=[k for k in lk if k not in sk]+[key]+([k for k in _kro if k not in lk] if _c=='tribu-perduta' else [])
    l2=l[:lg.start(1)]+','.join(f"'{k}'" for k in lk)+l[lg.end(1):];s=s.replace(l,l2,1)
  print('sith',_c,_st,len(_SQ[_st]),sk)
open(f,'w').write(s)

# Capitolo 18 (Il Tempio di Coruscant): conquista Sith disegnata a mano da Pietro (editor, 14/12).
# Dentro la Regione di Espansione e le regioni interne prende solo spazio della Repubblica; mai oltre il bordo esterno dell'Orlo Esterno.
s=open(f).read()
_ri=s.index('const REG=')+len('const REG=');_REG,_=_dec.raw_decode(s[_ri:])
_OR=_Pg(_REG['outer']).buffer(0);_IN=_Pg(_REG['exp']).buffer(0)
_D=_uu([_Pg(p[0],p[1:]).buffer(0) for p in _j.load(open('/home/claude/build/sith18_disegno.json'))]).buffer(1.5).buffer(-1.5)
_c='tempio-coruscant';_key='sithseq_'+_c
_rep=_uu([_geo(_get(_k)[2]) for _k in _arkeys(_c) if _get(_k)[2]['name'].startswith('Repubblica')]).buffer(0)
_g=_D.intersection(_IN).intersection(_rep).union(_D.difference(_IN)).intersection(_OR).buffer(-2.5).buffer(2.5).intersection(_D).buffer(0.5).buffer(-0.5)  # via le punte sottili lasciate dal ritaglio
for _k in _arkeys(_c):
  if 'mandalorian' in _get(_k)[2]['name']: _g=_g.difference(_geo(_get(_k)[2]).buffer(0.3))  # i Mandaloriani non vengono conquistati
from shapely.geometry import Polygon as _P2
_g=_uu([_P2(q.exterior,[r for r in q.interiors if _P2(r).area>40]) for q in (_g.geoms if hasattr(_g,'geoms') else [_g]) if q.area>25])
from shapely.geometry import box as _bx
_g=_g.union(_rep.intersection(_bx(1175,680,1260,716))).buffer(0.3).buffer(-0.3)  # il pezzetto di Repubblica sopra lo Spazio Hutt passa ai Sith
_o=_get(_key)[2];_o['poly']=_rings(_g);_put(_key,_o)
for _k in _arkeys(_c):
  if _k==_key: continue
  _ok=_get(_k)[2];_gk=_geo(_ok)
  if _gk is None or not _gk.intersects(_g): continue
  if 'utt' in _ok['name']: print('ATTENZIONE: Sith su spazio Hutt',round(_gk.intersection(_g).area))
  _ok=dict(_ok);_ok['poly']=_rings(_gk.difference(_g).buffer(0));_put(_k,_ok)
print('sith18 disegnato',round(_g.area))
open(f,'w').write(s)

# Capitolo 19 (Qel-Droma): come il 18, ma la Repubblica si riprende i suoi territori fino alla Regione di Espansione compresa
s=open(f).read()
_ri=s.index('const REG=')+len('const REG=');_REG,_=_dec.raw_decode(s[_ri:]);_IN=_Pg(_REG['exp']).buffer(0)
_S18=_geo(_get('sithseq_tempio-coruscant')[2]);_R18=_geo(_get('ev3_tempio-coruscant_2')[2])
_c='qel-droma';_oth=_uu([_geo(_get(_k)[2]) for _k in _arkeys(_c) if any(w in _get(_k)[2]['name'] for w in ('Krath','Onderon'))]).buffer(0.3)
_s19=_S18.difference(_IN).buffer(0.3).buffer(-0.3);_s19=_uu([q for q in (_s19.geoms if hasattr(_s19,'geoms') else [_s19]) if q.area>25])
_r19=_R18.union(_S18.intersection(_IN)).buffer(0.3).buffer(-0.3).difference(_s19).difference(_oth)
for _k,_g in (('sithseq_qel-droma',_s19),('ev3_qel-droma_2',_r19)):
  _o=dict(_get(_k)[2]);_o['poly']=_rings(_g);_put(_k,_o)
print('qel-droma da cap 18',round(_s19.area),round(_r19.area))
open(f,'w').write(s)

# La Tribù Perduta (L, subito dopo il capitolo 18): la galassia non cambia, stessa carta del 18
s=open(f).read()
_k18=_arkeys('tempio-coruscant');_setar('tribu-perduta',_k18)
m=_maplines('tribu-perduta');l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
if lg: s=s.replace(l,l[:lg.start(1)]+','.join(f"'{k}'" for k in _k18)+l[lg.end(1):],1)
print('tribu-perduta = carta 18',_arkeys('tribu-perduta'))
open(f,'w').write(s)

# Capitolo 21 (Guerre dei Jedi e dei Sith): Krath e Onderon dentro lo Spazio Sith, con tutto il settore di Onderon (Japrael)
s=open(f).read()
_c='guerre-jedi-sith';_key='sithseq_'+_c;_ks=_arkeys(_c)
_kk=[k for k in _ks if any(w in _get(k)[2]['name'] for w in ('Krath','Onderon'))]
_g=_uu([_geo(_get(_key)[2])]+[_geo(_get(k)[2]) for k in _kk]+[_SG['japrael']]).buffer(0.5).buffer(-0.5)
# i pezzetti di Repubblica incastrati nel bordo nord dello Spazio Sith passano ai Sith
for _k in _ks:
  if _get(_k)[2]['name'].startswith('Repubblica'):
    _rg=_geo(_get(_k)[2]);_g=_uu([_g]+[q for q in (_rg.geoms if hasattr(_rg,'geoms') else [_rg]) if q.area<3000 and q.distance(_g)<0.5]).buffer(0.5).buffer(-0.5)
_o=dict(_get(_key)[2]);_o['poly']=_rings(_g);_put(_key,_o)
for _k in _ks:
  if _k==_key or _k in _kk: continue
  _ok=_get(_k)[2];_gk=_geo(_ok)
  if _gk is None or not _gk.intersects(_g): continue
  _ok=dict(_ok);_ok['poly']=_rings(_gk.difference(_g).buffer(0));_put(_k,_ok)
for _k in _ks:
  if _get(_k)[2]['name'].startswith('Repubblica'):
    _rg=_geo(_get(_k)[2]);_pz=[q for q in (_rg.geoms if hasattr(_rg,'geoms') else [_rg]) if q.area<3000 and q.distance(_g)<0.5]
    if _pz:
      _g=_uu([_g]+_pz).buffer(0.5).buffer(-0.5);_o=dict(_get(_key)[2]);_o['poly']=_rings(_g);_put(_key,_o)
      _ok=dict(_get(_k)[2]);_ok['poly']=_rings(_rg.difference(_g.buffer(0.3)).buffer(0));_put(_k,_ok);print('cap 21 pezzetti di Repubblica ai Sith',len(_pz))
_setar(_c,[k for k in _ks if k not in _kk])
m=_maplines(_c);l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
if lg: s=s.replace(l,l[:lg.start(1)]+','.join(f"'{k}'" for k in re.findall(r"'([^']+)'",lg.group(1)) if k not in _kk)+l[lg.end(1):],1)
print('cap 21 krath/onderon nello spazio sith',_kk)
open(f,'w').write(s)

# Dopo la Grande Guerra Sith non c'è più uno stato sith: via lo spazio Sith della Caldera Stigia in Restaurazione, Purga dei Jedi e Naboo;
# nelle Guerre Mandaloriane quella zona va alle conquiste mandaloriane (come nell'Essential Atlas)
s=open(f).read()
def _drop(c,keys):
  _setar(c,[k for k in _arkeys(c) if k not in keys])
  global s
  m=_maplines(c);l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
  if lg: s=s.replace(l,l[:lg.start(1)]+','.join(f"'{k}'" for k in re.findall(r"'([^']+)'",lg.group(1)) if k not in keys)+l[lg.end(1):],1)
for _c in ('restaurazione','purga-jedi','naboo'):
  _sk=[k for k in _arkeys(_c) if _get(k)[2]['name']=='Spazio Sith'];_drop(_c,_sk);print('via spazio sith',_c,_sk)
_c='guerre-mandaloriane';_sk=[k for k in _arkeys(_c) if _get(k)[2]['name']=='Spazio Sith']
_mk=[k for k in _arkeys(_c) if _get(k)[2]['name'].startswith('Conquiste mandaloriane')][0]
_g=_uu([_geo(_get(_mk)[2])]+[_geo(_get(k)[2]).buffer(0.3) for k in _sk]).buffer(0.5).buffer(-0.5)
_o=dict(_get(_mk)[2]);_o['poly']=_rings(_g);_put(_mk,_o);_drop(_c,_sk);print('sith ai mandaloriani',_sk)
open(f,'w').write(s)

# La Regola dei Due (L, dopo L'ultimo Sith): il testo non parla di annessioni, stessa carta del capitolo prima
s=open(f).read()
_k38=_arkeys('ultimo-sith');_setar('regola-due',_k38)
m=_maplines('regola-due');l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
if lg: s=s.replace(l,l[:lg.start(1)]+','.join(f"'{k}'" for k in _k38)+l[lg.end(1):],1)
print('regola-due = carta ultimo-sith')
open(f,'w').write(s)

# Rinascita: mancava lo Spazio neutrale (presente prima e dopo): stessa forma dell'Ultimo Sith, senza sovrapporsi alle altre aree
s=open(f).read()
_ks=_arkeys('rinascita');_n=_geo(_get('ev3_ultimo-sith_4')[2])
for _k in _ks:
  _ok=_get(_k)[2];_gk=_geo(_ok)
  if _gk is not None and _gk.intersects(_n):
    print('  neutrale tolto da',_ok['name'],round(_gk.intersection(_n).area));_ok=dict(_ok);_ok['poly']=_rings(_gk.difference(_n).buffer(0));_put(_k,_ok)
_o=dict(_get('ev3_ultimo-sith_4')[2]);_o['poly']=_rings(_n.buffer(0))
_i=s.index('const AREAS={')+len('const AREAS={');s=s[:_i]+'"ev3_rinascita_4":'+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+','+s[_i:]
_p=_ks.index('ev3_rinascita_3')+1 if 'ev3_rinascita_3' in _ks else len(_ks);_setar('rinascita',_ks[:_p]+['ev3_rinascita_4']+_ks[_p:])
print('rinascita spazio neutrale',round(_n.area))
open(f,'w').write(s)

# Volume I, punto A: ogni luogo collegato nel testo ha il suo punto sulla carta (Legends solo dove il testo è Legends)
s=open(f).read()
for _c,_v in _j.load(open('/home/claude/build/pts_vol1_A.json')).items(): _addpts(_c,_v['c'],_v['l'])
open(f,'w').write(s)

# Volume I, punto C: con Legends spento le voci di legenda solo Legends sono in giallo
s=open(f).read()
_LGN={'Stati tionesi','Impero Tapani','Krath (Empress Teta)','Onderon dei Sith','Ridotta Argazdana','Impero commerciale herglic','Monarchia del Sangue di Thisspias','Resti rakata','Settore Corporativo'}
_lk=sorted(set(re.findall(r'"([A-Za-z0-9_-]+)":\{"name":"(?:'+'|'.join(re.escape(n) for n in _LGN)+')"',s)))
s=s.replace("const LGA=new Set([","const LGA=new Set(["+','.join(f"'{k}'" for k in _lk)+",",1)
print('legenda gialla vol I',len(_lk))
open(f,'w').write(s)

# Volume II, cap. 11 «La guerra dei Drengir»: stessa carta del cap. 10 «Il faro e le piante» (punti propri)
s=open(f).read()
_setar('guerra-drengir',_arkeys('alta-starlight-drengir'));print('guerra-drengir = carta alta-starlight-drengir')
open(f,'w').write(s)

# Volume III, L10 «Il padawan prescelto»: stessa carta del cap. 9 «L'esercito dei Sith» (punti propri)
s=open(f).read()
_k9=_arkeys('caduta-tyranus');_setar('caduta-padawan-prescelto',_k9)
m=_maplines('caduta-padawan-prescelto');l=m.group(0);lg=re.search(r"lgm:\{[^\n]*?\bar:\[([^\]]*)\]",l)
if lg: s=s.replace(l,l[:lg.start(1)]+','.join(f"'{k}'" for k in _k9)+l[lg.end(1):],1)
print('padawan-prescelto = carta caduta-tyranus')
open(f,'w').write(s)
