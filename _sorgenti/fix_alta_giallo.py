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

# luoghi senza coordinate nel PL (0,0): posizione da HOLOMAP (Pietro, 17 dic)
_cid={x['id']:x for x in _core['systems']}
def _fixpl(m):
  key=m.group(1) or m.group(2);nm=m.group(3)
  sy=_cid.get(key) or next((x for x in _core['systems'] if x['name']==nm),None)
  if sy is None: return m.group(0)
  return m.group(0).replace(',0.0,0.0',',%s,%s'%(sy['x'],sy['y']),1).replace(',0,0',',%s,%s'%(sy['x'],sy['y']),1)
_ip=s.index('const PL=');_ie=s.index('\n',_ip)
_seg=re.sub(r"(?:'([a-z0-9-]+)'|\b([a-z][a-z0-9]*)):\[\"([^\"]+)\",(?:0\.0|0),(?:0\.0|0)",_fixpl,s[_ip:_ie])
s=s[:_ip]+_seg+s[_ie:]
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

# Volume III: Naboo occupato = tutto il settore Chommell (non più un cerchio), nei capitoli 7 e 8
s=open(f).read()
_ng=_SG['chommell'].buffer(0)
_o=dict(_get('naboo_occ')[2]);_o['name']='Naboo occupato';_o['poly']=_rings(_ng);_put('naboo_occ',_o)
for _c in ('caduta-blocco-naboo','caduta-battaglia-naboo'):
  for _k in _arkeys(_c):
    if _k=='naboo_occ': continue
    _ok=_get(_k)[2];_gk=_geo(_ok)
    if _gk is not None and _gk.intersects(_ng): _ok=dict(_ok);_ok['poly']=_rings(_gk.difference(_ng).buffer(0));_put(_k,_ok)
print('naboo occupato = settore chommell')
open(f,'w').write(s)

# Volume III, Guerre dei Cloni (capp. 13-35, dalla mille-fronti all'Ordine 66): carte disegnate da Pietro nell'editor (15/12),
# sistemate: spazi rimasti di nessuno a chi li tiene dopo, niente territori che cambiano e poi tornano indietro,
# e i cambiamenti raccontati nel testo hanno la precedenza (cw_pietro.json, fatto da /home/claude/cwedit/process.py)
s=open(f).read()
_CWP=_j.load(open('/home/claude/build/cw_pietro.json'))
# chiavi proprie per capitolo (cwa_ = Assedi dell'Orlo con la legenda del capitolo dopo; cwp_ = carte dopo la guerra):
# ogni chiave nuova copia l'area pubblica da cui nasce, e la carta del capitolo usa le sue chiavi nell'ordine dato
for _c,_ar in _CWP.items():
  _ks=list(_ar.keys())
  if not any(k.startswith(('cwa_','cwp_')) for k in _ks): continue
  for _nk in _ks:
    if '"'+_nk+'":{' in s: continue
    _src=_nk[4:] if _nk.startswith('cwa_') else _nk[len('cwp_'+_c+'_'):]
    _o=dict(_get(_src)[2])
    _i=s.index('const AREAS={')+len('const AREAS={');s=s[:_i]+'"'+_nk+'":'+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+','+s[_i:]
  _setar(_c,_ks)
_n=0
for _c,_ar in _CWP.items():
  for _k,_g in _ar.items():
    if '"'+_k+'":{' not in s: continue
    _gg=None
    for _p in _g:
      _q=_Pg(_p[0],_p[1:]).buffer(0);_gg=_q if _gg is None else _gg.union(_q)
    _o=dict(_get(_k)[2])
    _o['poly']=_rings(_gg) if _gg is not None and not _gg.is_empty else []
    if not _o['poly']:
      _setar(_c,[x for x in _arkeys(_c) if x!=_k]);continue
    if _o.get('name','').startswith('Ex Confederazione'):
      _o.pop('pat',None);_o['col']='#d97b2b'
    _put(_k,_o);_n+=1
# Volume V fino a Endor: stessa carta della fine del Volume IV (Scarif), con Hapes, Centralità, Settore Corporativo,
# Regioni autonome e Mandalore come lì (le fonti non dicono che passano all'Impero)
_ks=_arkeys('impero-scarif');_nv5=0
_v5c=[_m.group(1) for _m in re.finditer(r"\n '?(ribellione-[a-z0-9-]+)'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*?\bar:\[([^\]]*)\]",s) if ('gcw1e_ab8e3' in _m.group(2) or 'v4e_k_impero-scarif' in _m.group(2))]
for _c in _v5c: _setar(_c,_ks);_nv5+=1
print('volume V = fine volume IV:',_nv5)
# Lothal libera dalla liberazione (1 BBY) in poi (Pietro, 17 dic: la carta deve seguire il testo)
_vsL=s[s.find('VOLS=['):];_vsL=_vsL[:_vsL.find('\n];')]
_allL=[];[_allL.append(c) for c in re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vsL) if c not in _allL]
_LOT=_SG['lothal'].buffer(0);_doneL=set()
for _c in _allL[_allL.index('impero-liberazione'):_allL.index('ribellione-endor')+1]:
  try: _ks=_arkeys(_c)
  except Exception: continue
  for _k in _ks:
    if _get(_k)[2]['name']=='Impero Galattico' and _k not in _doneL:
      _o=dict(_get(_k)[2]);_o['poly']=_rings(_geo(_o).difference(_LOT.buffer(0.3)).buffer(0));_put(_k,_o);_doneL.add(_k)
  if 'lothal_lib' not in _ks: _setar(_c,_ks+['lothal_lib'])
_ol={'name':'Lothal libera','col':'#6fb6e8','note':'liberata dai ribelli nell\'1 BBY','poly':_rings(_LOT)}
if '"lothal_lib":{' not in s:
  _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"lothal_lib":'+_j.dumps(_ol,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
# Dopo Endor (Pietro, 15 dic): finché l'Impero esiste (fino a Jakku) i signori della guerra restano Impero; lo Spazio Bothan
# è Nuova Repubblica; Harrsk nel Nucleo Profondo non è più un cerchio ma i settori che toccava
_POST=['ribellione-dopo-endor','ribellione-cenere','ribellione-grande-purga','ribellione-alfabeto','ribellione-kashyyyk','ribellione-avanzata','ribellione-jakku']
for _c in _POST:
  _ks=_arkeys(_c);_emp=[k for k in _ks if _get(k)[2]['name']=='Impero Galattico'];_wl=[k for k in _ks if _get(k)[2]['name'].startswith('Signori della guerra')]
  if not _emp or not _wl: continue
  _o=dict(_get(_emp[0])[2]);_g=_geo(_o)
  for _k in _wl: _g=_g.union(_geo(_get(_k)[2]))
  _o['poly']=_rings(_g.buffer(0.3).buffer(-0.3));_put(_emp[0],_o)
  _setar(_c,[k for k in _ks if k not in _wl])
_BOT=_SG.get('bothan')
_vs=s[s.find('VOLS=['):];_vs=_vs[:_vs.find('\n];')]
_ids=re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vs);_ids=_ids[_ids.index('ribellione-dopo-endor'):]
_nb=0
for _c in _ids:
  try: _ks=_arkeys(_c)
  except Exception: continue
  _nr=[k for k in _ks if _get(k)[2]['name']=='Nuova Repubblica']
  if _nr and _BOT is not None:
    for _k in _ks:
      _o=dict(_get(_k)[2]);_g=_geo(_o)
      if _g is None: continue
      if _k==_nr[0]: _g=_g.union(_BOT).buffer(0)
      elif _g.intersects(_BOT): _g=_g.difference(_BOT).buffer(0)
      else: continue
      _o['poly']=_rings(_g);_put(_k,_o)
    _nb+=1
  for _k in [k for k in _ks if k.startswith('nrw_harrsk_')]:
    _o=dict(_get(_k)[2]);_g=_geo(_o);_cz=_g.centroid
    _sec=_HDC if '_HDC' in globals() else None
    if _sec is None:
      from shapely.ops import voronoi_diagram as _vor0
      from shapely.geometry import MultiPoint as _MP0, Point as _P0
      _R0=_Pg(_j.load(open('/home/claude/build/cw_nucleo.json'))).buffer(0)
      _dcs=[s_ for s_ in _core['systems'] if _R0.contains(_P0(s_['x'],s_['y']))]
      _cl=[c_.intersection(_R0) for c_ in _vor0(_MP0([(s_['x'],s_['y']) for s_ in _dcs]),envelope=_R0.buffer(30)).geoms]
      _own=[_P0(s_['x'],s_['y']) for s_ in _dcs if _P0(s_['x'],s_['y']).distance(_cz)<=32 and s_['name']!='Byss']
      _sec=_uu([c_ for c_ in _cl if any(c_.contains(p_) for p_ in _own)]).buffer(-1.5).buffer(1.5)
      _HDC=_sec
    if not _sec.is_empty:
      _o['poly']=_rings(_sec);_put(_k,_o)
      for _k2 in _ks:
        if _k2==_k: continue
        _o2=dict(_get(_k2)[2]);_g2=_geo(_o2)
        if _g2 is not None and _g2.intersects(_sec) and _o2['name']!='Ascendenza Chiss':
          _o2['poly']=_rings(_g2.difference(_sec).buffer(0));_put(_k2,_o2)
_setar('ribellione-bakura',_arkeys('ribellione-dopo-endor'))
print('dopo Endor: bothan nella Nuova Repubblica in',_nb,'capitoli')
# Resti imperiali nelle Regioni Ignote (canon: dopo Jakku, 5 ABY, Sloane e Hux si rifugiano nelle Regioni Ignote;
# Randd nella Nebulosa di Queluhan; dal 5 al 15 ABY i resti «domano» le Regioni Ignote; nel 21 ABY diventano il Primo Ordine).
# Celle attorno ai sistemi delle Regioni Ignote, aggiunte a poco a poco dalla Nebulosa di Queluhan e da Ilum verso l'esterno;
# fuori l'Ascendenza Chiss ed Exegol (Sith Eterni).
from shapely.ops import voronoi_diagram as _vor
from shapely.geometry import MultiPoint as _MPt, Point as _Pt
_UR=_Pg(_j.load(open('/home/claude/build/cw_regioni_ignote.json'))).buffer(0)
# Spazio noto alla fine dell'Impero (carta di Endor): Impero + Regioni autonome = territorio che passa alla Nuova Repubblica
_EU=_uu([_geo(_get(k)[2]) for k in _arkeys('ribellione-endor') if _get(k)[2]['name'] in ('Impero Galattico',"Regioni autonome dell'Impero",'Spazio mandaloriano','Lothal libera')]).buffer(0)
_KN=_uu([_geo(_get(k)[2]) for k in _arkeys('ribellione-endor') if _get(k)[2]['name']!='Ascendenza Chiss']).buffer(0)
_CH=_uu([_geo(_get(k)[2]) for k in _arkeys('ribellione-endor') if _get(k)[2]['name']=='Ascendenza Chiss']).buffer(3)
# Resti nelle Regioni Ignote: un fronte unico che avanza dal confine dello spazio noto verso l'interno (niente bolle);
# fuori l'Ascendenza Chiss ed Exegol (Sith Eterni). Dal capitolo sulla nascita del Primo Ordine prende nome e colore del Primo Ordine.
import math as _m
from shapely import segmentize as _segz
_NZ=[(0.031,0.7,1.3,3.1),(0.057,2.1,0.4,2.2),(0.11,4.0,2.7,1.3),(0.19,5.3,1.1,0.8),(0.023,1.7,3.3,2.4)]
def _nz(x,y,k):
  return sum(a*_m.sin(f*(x*_m.cos(t+k)+y*_m.sin(t+k))+ph+k) for f,t,ph,a in _NZ)
def _organic(g):
  """bordo irregolare, come tracciato a mano: deformazione continua dello spazio (non bolle, non righello)"""
  if g.is_empty: return g
  def w(r): 
    pts=[(x+_nz(x,y,0.0),y+_nz(x,y,1.7)) for x,y in r.coords];return pts
  gs=getattr(_segz(g,2.0),'geoms',[_segz(g,2.0)]);out=[]
  for q in gs:
    if q.geom_type!='Polygon': continue
    out.append(_Pg(w(q.exterior),[w(i) for i in q.interiors]).buffer(0))
  return _uu(out).buffer(0.8).buffer(-0.8)
_excl=_Pt(433,694).buffer(20)
from shapely.geometry import LineString as _LSz
from shapely.ops import voronoi_diagram as _vorU
_LNz=_LSz([(588,994),(560,840),(529,682)])
_ursys=[(s_['x'],s_['y']) for s_ in _core['systems'] if _UR.contains(_Pt(s_['x'],s_['y']))]
_ucell=[c_.intersection(_UR).difference(_KN.buffer(1)).difference(_CH).difference(_excl) for c_ in _vorU(_MPt(_ursys),envelope=_UR.buffer(50)).geoms]
import shapely as _shp
_uch=_shp.concave_hull(_MPt(_ursys),ratio=0.25).buffer(6,join_style=2)
_ucell=[c_.intersection(_uch).buffer(0) for c_ in _ucell if not c_.is_empty and c_.area>5 and c_.distance(_LNz)<140]
_ucell=[c_ for c_ in _ucell if not c_.is_empty and c_.area>5]
_st=min(range(len(_ucell)),key=lambda i:_ucell[i].distance(_Pt(588,994)))
from shapely.strtree import STRtree as _STR
_uhalo=_uu([_Pt(x,y).buffer(40) for x,y in _ursys])
_tr=_STR(_ucell);_adj=[set(int(j) for j in _tr.query(c_.buffer(0.8)) if j!=i) for i,c_ in enumerate(_ucell)]
_pri=[c_.centroid.distance(_LNz)+0.3*c_.centroid.distance(_Pt(588,994)) for c_ in _ucell]
_order=[_st];_in={_st};_fr=set(_adj[_st])
while _fr:
  i=min(_fr,key=lambda i:_pri[i]);_fr.discard(i);_order.append(i);_in.add(i);_fr|=(_adj[i]-_in)
_seq=[c for c in _ids if c.startswith('nuova-')]
_last=_seq.index('nuova-primo-ordine')
_nr=0
for _i,_c in enumerate(_seq):
  _n=max(3,int(len(_order)*(0.08+0.92*min(1.0,_i/_last))))
  _g=_uu([_ucell[i] for i in _order[:_n]]).buffer(0.6).buffer(-0.6)
  _g=max(getattr(_g,'geoms',[_g]),key=lambda q:q.area)
  _g=_Pg(list(_g.exterior.coords)).difference(_KN.buffer(1)).difference(_CH).buffer(0)
  _g=max(getattr(_g,'geoms',[_g]),key=lambda q:q.area)
  _g=_Pg(list(_g.exterior.coords)) if _g.geom_type=='Polygon' else _g
  _g=_organic(_g).difference(_KN.buffer(1)).difference(_CH).buffer(0)
  _g=max(getattr(_g,'geoms',[_g]),key=lambda q:q.area)
  if _g.is_empty: continue
  _fo=_i>=_last
  _key='urr_'+_c;_ks=_arkeys(_c)
  _o={'name':'Primo Ordine' if _fo else 'Resti imperiali nelle Regioni Ignote','col':'#d4213d' if _fo else '#8e2a36','note':"canon: dopo Jakku i resti dell'Impero si ritirano nelle Regioni Ignote (Sloane, Hux, Randd) e le colonizzano dal 5 al 15 ABY; nel 21 ABY diventano il Primo Ordine. I confini sono indicativi: le fonti nominano solo la Nebulosa di Vulpinus, la Nebulosa di Queluhan e, più tardi, Ilum",'poly':_rings(_g)}
  if '"'+_key+'":{' not in s:
    _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"'+_key+'":'+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
  else: _put(_key,_o)
  if _key not in _ks: _setar(_c,_ks+[_key])
  _nr+=1
print('resti imperiali nelle Regioni Ignote in',_nr,'capitoli')
# Fine dell'Impero: niente bolle imperiali sparse nell'Orlo Interno (la Repubblica le assorbe), niente cerchi;
# la Nuova Repubblica occupa tutto lo spazio che fu dell'Impero alla sua massima espansione tranne ciò che è di altri.
from shapely.geometry import MultiPoint as _MPz, Point as _Pz
from shapely.ops import voronoi_diagram as _vorz
_allsys=[(s_['x'],s_['y']) for s_ in _core['systems']]
_vcells=list(_vorz(_MPz(_allsys),envelope=_EU.buffer(80)).geoms)
def _decircle(q):
  if q.centroid.distance(_Pz(767,945))<25 and '_HDC' in globals(): return _HDC
  if not _EU.buffer(5).contains(q.centroid):
    try: return _geo(_get('urr_nuova-concordato')[2])
    except Exception: return q
  inn=[_Pz(x,y) for x,y in _allsys if q.buffer(2).contains(_Pz(x,y))]
  if not inn: return q
  r=_uu([c_ for c_ in _vcells if any(c_.contains(p_) for p_ in inn)]).intersection(q.buffer(12)).intersection(_EU)
  return r.buffer(-1.5).buffer(1.5) if not r.is_empty else q
# Avanzata della Repubblica verso Coruscant (Pietro, 15 dic): le zone dei signori della guerra restano Impero finché
# l'Impero non cade; il territorio imperiale si restringe a tappe verso Coruscant includendole, senza bolle.
_W=[]
for _k in _arkeys('nuova-concordato'):
  if _get(_k)[2]['name']=='Signori della guerra imperiali':
    _W.append(_HDC if _k.startswith('nrw_harrsk') and '_HDC' in globals() else _geo(_get(_k)[2]))
_W=_uu(_W).buffer(0)
_COR=_Pz(771.84,826.62)
_v5=[c for c in _ids if c.startswith('ribellione-')]
for _c in _v5[_v5.index('ribellione-dopo-endor'):_v5.index('ribellione-kashyyyk')]:
  for _k in [k for k in _arkeys(_c) if _get(k)[2]['name']=='Impero Galattico']:
    _o=dict(_get(_k)[2]);_g=_geo(_o).union(_W).buffer(1).buffer(-1);_o['poly']=_rings(_g);_put(_k,_o)
_E33=_uu([_geo(_get(k)[2]) for k in _arkeys('ribellione-alfabeto') if _get(k)[2]['name']=='Impero Galattico']).buffer(0)
_core33=max(getattr(_E33,'geoms',[_E33]),key=lambda q:q.distance(_COR)==0 and q.area or 0)
# unità di conquista: i settori (la parte non coperta da settori va al settore più vicino)
_secs=[(k_,g_) for k_,g_ in _SG.items() if g_ is not None and not g_.is_empty and g_.intersects(_E33)]
_cov=_uu([g_ for _,g_ in _secs])
_vs=_vorz(_MPz([g_.representative_point() for _,g_ in _secs]),envelope=_E33.buffer(80))
_units=[]
for k_,g_ in _secs:
  rp=g_.representative_point();cell=[c_ for c_ in _vs.geoms if c_.contains(rp)]
  u=g_.intersection(_E33)
  if cell: u=u.union(cell[0].intersection(_E33).difference(_cov))
  if not u.is_empty: _units.append((u.buffer(0),rp.distance(_COR)))
def _stage(frac):
  us=sorted(_units,key=lambda t:t[1]);acc=[];a=0
  for u,d in us:
    if a>=frac*_E33.area: break
    acc.append(u);a+=u.area
  g=_uu(acc+[_W]).intersection(_E33.union(_W)).buffer(1).buffer(-1)
  return _uu([q for q in getattr(g,'geoms',[g]) if q.area>150]).union(_W).buffer(0)
_prevS=_E33
for _c,_fr in (('ribellione-kashyyyk',0.62),('ribellione-avanzata',0.36)):
  _g=_stage(_fr).intersection(_prevS.buffer(0.5)).union(_W).buffer(0)
  _g=_uu([_Pg(list(q.exterior.coords)) for q in getattr(_g,'geoms',[_g])])
  _oth=[_geo(_get(k)[2]) for k in _arkeys(_c) if _get(k)[2]['name'] not in ('Impero Galattico','Nuova Repubblica')]
  _g=_g.difference(_uu([q.buffer(1) for q in _oth if q is not None])).buffer(0);_prevS=_g
  for _k in [k for k in _arkeys(_c) if _get(k)[2]['name']=='Impero Galattico']:
    _o=dict(_get(_k)[2]);_o['poly']=_rings(_g);_put(_k,_o)
  print('avanzata',_c,round(_g.area),'su',round(_E33.area))
_POST2=[c for c in _ids if c.startswith('ribellione-') or c.startswith('nuova-')]
_POST2=_POST2[_POST2.index('ribellione-kashyyyk'):]
_nn=0
for _c in _POST2:
  _ks=_arkeys(_c)
  _nrk=[k for k in _ks if _get(k)[2]['name']=='Nuova Repubblica']
  if not _nrk: continue
  for _k in [k for k in _ks if _get(k)[2]['name'] in ('Impero Galattico','Signori della guerra imperiali')]:
    _o=dict(_get(_k)[2]);_g=_geo(_o)
    if _g is None or _g.is_empty: continue
    _ps=sorted(getattr(_g,'geoms',[_g]),key=lambda q:-q.area)
    _out=[]
    for q in _ps:
      if q.area>150 and 4*3.14159*q.area/q.length**2>0.8: q=_decircle(q)
      _out.append(q)
    _g=_uu(_out).buffer(4).buffer(-4).buffer(0)

    _o['poly']=_rings(_g);_put(_k,_o)
  _oth=_uu([_geo(_get(k)[2]) for k in _ks if k!=_nrk[0] and _geo(_get(k)[2]) is not None]).buffer(0)
  _o=dict(_get(_nrk[0])[2]);_g=_EU.difference(_oth).buffer(-1).buffer(1)
  _g=_uu([q for q in getattr(_g,'geoms',[_g]) if q.area>40])
  _o['poly']=_rings(_g);_put(_nrk[0],_o);_nn+=1
print('Nuova Repubblica = Impero alla massima espansione in',_nn,'capitoli')
# Volume VII: la caccia a BB-8 parte dalla carta della fine del Volume VI (continuità); i resti si chiamano Primo Ordine
# ===== Volume VI dalle fonti Disney (Pietro, 16 dic) =====
def _sysxy(nm):
  for s_ in _core['systems']:
    if s_['name'].lower()==nm.lower(): return _Pz(s_['x'],s_['y'])
def _newarea(key,o):
  global s
  if '"'+key+'":{' not in s:
    _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"'+key+'":'+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
  else: _put(key,o)
def _nrkey(c):
  r=[k for k in _arkeys(c) if _get(k)[2]['name']=='Nuova Repubblica'];return r[0] if r else None
def _cut(k,g):
  o=dict(_get(k)[2]);_g=_geo(o).difference(g.buffer(0.3)).buffer(0);o['poly']=_rings(_g);_put(k,o)
def _secat(x,y):
  p_=_Pz(x,y);best=None
  for k_,g_ in _SG.items():
    if g_ is None or g_.is_empty: continue
    if g_.buffer(0.5).contains(p_): return g_
  return None
_vsV=s[s.find('VOLS=['):];_vsV=_vsV[:_vsV.find('\n];')]
_allV=[];[_allV.append(c) for c in re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vsV) if c not in _allV]
# 1. Resto Imperiale nel Nucleo, nelle Colonie e nell'Orlo Interno (Aftermath: Empire's End) fino a Thrawn (9 ABY):
#    il territorio imperiale della carta di «L'avanzata della Repubblica», senza Coruscant (ceduta con la Concordanza)
#    e senza le zone dei signori della guerra
_REM=_uu([_geo(_get(k)[2]) for k in _arkeys('ribellione-avanzata') if _get(k)[2]['name']=='Impero Galattico']).buffer(0)
_REM=_REM.difference(_W.buffer(2))
# niente buchi dentro il territorio imperiale; la Repubblica arriva a Coruscant da nord con un corridoio di settori
_REM=_uu([_Pg(list(q.exterior.coords)) for q in getattr(_REM.buffer(0),'geoms',[_REM.buffer(0)])])
_COR2=_Pz(771.84,826.62)
from shapely.geometry import LineString as _LSc
_lnc=_LSc([(771.84,826.62),(771.84,_REM.bounds[1]-10)])
# a Jakku la Repubblica ha già preso tutta la parte delle regioni interne a nord di Coruscant, Coruscant compresa (Pietro, 16 dic)
# a Jakku la Repubblica arriva a Coruscant con un cuneo lungo la Rotta Perlemiana (passa per Chandrila), preso per celle dei sistemi
_PERL=[r for r in _core['routes'] if r['name']=='Rotta Commerciale Perlemiana'][0]
from shapely.geometry import MultiLineString as _MLS
_PL=_MLS([l for l in _PERL['lines'] if len(l)>1])
def _inwedge(pt):
  d=pt.distance(_COR2)
  return pt.distance(_PL)<=4+0.55*d
_CORR=_uu([c_ for c_ in _vcells if _inwedge(c_.centroid) or c_.contains(_COR2)]).intersection(_REM.buffer(1)).difference(_W.buffer(1)).buffer(0.6).buffer(-0.6)
_REM=_REM.difference(_CORR.buffer(0.3)).buffer(0).buffer(-2).buffer(2)
_REM=_uu([q for q in getattr(_REM,'geoms',[_REM]) if q.area>300])
_REMC=_allV[_allV.index('nuova-concordato'):_allV.index('nuova-thrawn')]
# continuità V→VI: a Jakku l'Impero tiene già quello che diventerà il Resto Imperiale (più i signori della guerra)
for _k in [k for k in _arkeys('ribellione-jakku') if _get(k)[2]['name']=='Impero Galattico']:
  _o=dict(_get(_k)[2]);_gj=_uu([_geo(_o),_REM]).buffer(0.5).buffer(-0.5)
  _gj=_uu([_Pg(list(q.exterior.coords)) for q in getattr(_gj,'geoms',[_gj])]).difference(_CORR.buffer(0.3)).buffer(0)
  _gj=_uu([q for q in getattr(_gj,'geoms',[_gj]) if not q.intersects(_REM.buffer(1))]+[_gj.intersection(_REM.buffer(1)).buffer(-2).buffer(2)]).buffer(0)
  _o['poly']=_rings(_gj);_put(_k,_o)
  _nkj=_nrkey('ribellione-jakku')
  if _nkj: _cut(_nkj,_gj)
for _c in _REMC:
  _nk=_nrkey(_c)
  if not _nk: continue
  _g=_REM.intersection(_geo(_get(_nk)[2]).buffer(1)).buffer(0);_drop=set()
  for _wk in [k for k in _arkeys(_c) if _get(k)[2]['name']=='Signori della guerra imperiali']:
    _wo=dict(_get(_wk)[2]);_wg=_geo(_wo)
    _in=[q for q in getattr(_wg,'geoms',[_wg]) if q.buffer(4).intersects(_REM)]
    if _in:
      _g=_uu([_g]+[q.buffer(0.5) for q in _in]).buffer(1).buffer(-1)
      _g=_uu([_Pg(list(q.exterior.coords)) for q in getattr(_g,'geoms',[_g])])
      _rest=[q for q in getattr(_wg,'geoms',[_wg]) if q not in _in]
      if _rest: _wo['poly']=_rings(_uu(_rest));_put(_wk,_wo)
      else: _drop.add(_wk)
  _newarea('rem_'+_c,{'name':'Impero Galattico (dopo la resa)','col':'#a3343e','note':"dopo la Concordanza parte del Nucleo, delle Colonie e dell'Orlo Interno resta a un Resto Imperiale entro i confini del trattato; poi crolla e i suoi mondi entrano nella Repubblica",'poly':_rings(_g)})
  _cut(_nk,_g);_setar(_c,[k for k in _arkeys(_c) if k not in _drop]+['rem_'+_c])
# 2. basi dei resti imperiali dell'epoca del Mandaloriano (tondini)
_BASI={'Nevarro':['nuova-trovatello','nuova-nevarro'],'Morak':['nuova-trovatello','nuova-nevarro','nuova-ricerca-jedi','nuova-salvataggio'],
 'Corvus':['nuova-trovatello','nuova-nevarro','nuova-ricerca-jedi'],'Mandalore':['nuova-trovatello','nuova-nevarro','nuova-ricerca-jedi','nuova-salvataggio','nuova-daimyo'],
 'Dathomir':['nuova-thrawn','nuova-peridea']}
for _c in sorted(set(sum(_BASI.values(),[]))):
  _pts=[_sysxy(n) for n,cs in _BASI.items() if _c in cs]
  _g=_uu([p_.buffer(6,quad_segs=8) for p_ in _pts if p_ is not None])
  if _g.is_empty: continue
  _newarea('basi_'+_c,{'name':'Basi dei resti imperiali','col':'#c0392b','poly':_rings(_g)})
  _nk=_nrkey(_c)
  if _nk: _cut(_nk,_g)
  _setar(_c,_arkeys(_c)+['basi_'+_c])
# 3. guerra fredda: i settori dei mondi centristi passano al Primo Ordine; fascia neutrale delle Borderlands Trans-Hydiane
# Mandalore riconquistata dai Mandaloriani (9 ABY): spazio mandaloriano proprio da «La riconquista di Mandalore» in poi
_MANS=_SG['mandalore'].buffer(0)
for _c in _allV[_allV.index('nuova-mandalore'):_allV.index('nuova-vigilia')+1]:
  _nk=_nrkey(_c)
  if not _nk: continue
  _gm=_MANS.intersection(_geo(_get(_nk)[2]).buffer(0.5)).buffer(0)
  _newarea('mand6_'+_c,{'name':'Spazio mandaloriano','col':'#c9b458','poly':_rings(_gm)})
  _cut(_nk,_gm);_setar(_c,_arkeys(_c)+['mand6_'+_c])
_CEN=_uu([g_ for g_ in [_SG.get('prefsbelt'),_SG.get('irishi'),_SG.get('arkanis'),_SG.get('corellian'),_secat(686.81,760.62)] if g_ is not None]).buffer(0)
_GF=_allV[_allV.index('nuova-guerra-fredda'):_allV.index('nuova-vigilia')+1]
_nk0=_nrkey('nuova-guerra-fredda');_NRGF=_geo(_get(_nk0)[2]).buffer(0)
# Borderlands Trans-Hydiane come nell'Essential Atlas (Legends, a cui la Visual Dictionary si ispira): la fascia fra
# Listehol, Zygerria, Almania, Lianna, Columex, Centares, Roche, Lantillies, Contruum, Aquaris, Wayland, Bandomeer, Celanon, Serenno e Telos,
# presa per settori interi di HOLOMAP
_THpts=[(1084,481),(1184,506),(1189,539),(1182,610),(1164,636),(1142,673),(1078,737),(1025,756),(1004,745),(945,696),(936,679),(957,639),(971,622),(987,599),(1015,557),(1067,492)]
_THP=_Pg(_THpts).buffer(6)
_BOR=_uu([g_.buffer(1.5) for k_,g_ in _SG.items() if g_ is not None and not g_.is_empty and g_.intersection(_THP).area>0.5*g_.area]).buffer(-1.5).intersection(_NRGF).difference(_CEN.buffer(1)).buffer(-1.5).buffer(1.5)
_BOR=_uu([q for q in getattr(_BOR,'geoms',[_BOR]) if q.area>200])
for _c in _GF:
  _nk=_nrkey(_c);_ks=_arkeys(_c)
  _fk=[k for k in _ks if k.startswith('urr_')]
  if not _nk or not _fk: continue
  _gc=_CEN.intersection(_geo(_get(_nk)[2]).buffer(1)).buffer(0)
  _o=dict(_get(_fk[0])[2]);_o['poly']=_rings(_uu([_geo(_o),_gc]).buffer(0));_put(_fk[0],_o)
  _gb=_BOR.intersection(_geo(_get(_nk)[2]).buffer(1)).difference(_gc).buffer(-2).buffer(2)
  _gb=_uu([q for q in getattr(_gb,'geoms',[_gb]) if q.area>200])
  _newarea('bord_'+_c,{'name':'Borderlands Trans-Hydiane','col':'#c8bf9c','note':'fascia di sistemi neutrali tra il Primo Ordine e la Nuova Repubblica durante la guerra fredda','poly':_rings(_gb)})
  _cut(_nk,_uu([_gc,_gb]))
  # strisce sottili di Repubblica lungo il bordo delle Borderlands: passano alle Borderlands
  _on=dict(_get(_nk)[2]);_gn=_geo(_on);_corn=_gn.buffer(-2.5).buffer(2.5)
  _sl=_gn.difference(_corn).buffer(0);_sl=_uu([q for q in getattr(_sl,'geoms',[_sl]) if q.distance(_gb)<1.5])
  if not _sl.is_empty:
    _on['poly']=_rings(_gn.difference(_sl.buffer(0.2)).buffer(0));_put(_nk,_on)
    _ob=dict(_get('bord_'+_c)[2]);_ob['poly']=_rings(_uu([_gb,_sl.buffer(0.3)]).buffer(0.5).buffer(-0.5));_put('bord_'+_c,_ob)
  _setar(_c,_ks+['bord_'+_c])
print('volume VI fonti Disney: resto',len(_REMC),'capitoli, guerra fredda',len(_GF),'capitoli')
# Volume V dopo Endor: l'Impero si restringe sempre, senza buchi e senza zone che tornano rosse (Pietro, 16 dic)
_v5s=[c for c in _allV if c.startswith('ribellione-')];_v5s=_v5s[_v5s.index('ribellione-dopo-endor'):_v5s.index('ribellione-jakku')+1]
_prevE=None;_nm5=0
for _c in _v5s:
  try: _ks=_arkeys(_c)
  except Exception: continue
  _ek=[k for k in _ks if _get(k)[2]['name']=='Impero Galattico'];_nk=_nrkey(_c)
  if not _ek or not _nk: continue
  _oth=_uu([_geo(_get(k)[2]) for k in _ks if k not in _ek+[_nk] and _geo(_get(k)[2]) is not None]).buffer(0)
  _ge=_uu([_geo(_get(k)[2]) for k in _ek]).buffer(0)
  _ge=_uu([_Pg(list(q.exterior.coords)) for q in getattr(_ge,'geoms',[_ge])]).difference(_oth.buffer(0.3)).buffer(0)
  _lib=[_SG['bormea']]+([_SG['mytaranor']] if _v5s.index(_c)>=_v5s.index('ribellione-kashyyyk') else [])
  _ge=_ge.difference(_uu(_lib).buffer(0.3)).buffer(0)
  if _prevE is not None: _ge=_ge.intersection(_prevE.buffer(0.5)).buffer(0)
  _ge=_uu([q for q in getattr(_ge,'geoms',[_ge]) if q.area>30])
  _prevE=_ge
  _o=dict(_get(_ek[0])[2]);_o['poly']=_rings(_ge);_put(_ek[0],_o)
  _gn=_EU.difference(_uu([_oth,_ge]).buffer(0.3)).buffer(-0.5).buffer(0.5)
  _gn=_uu([q for q in getattr(_gn,'geoms',[_gn]) if q.area>40])
  _o=dict(_get(_nk)[2]);_o['poly']=_rings(_gn);_put(_nk,_o)
  _setar(_c,[k for k in _ks if k not in _ek[1:]]);_nm5+=1
print('volume V dopo Endor: impero monotono in',_nm5,'capitoli')
# Volume VI semplificato (Pietro, 16 dic): niente «Impero Galattico» né «basi»; un solo tipo di resti imperiali
_v6=_allV[_allV.index('nuova-concordato'):_allV.index('nuova-vigilia')+1];_n6=0
for _c in _v6:
  try: _ks=_arkeys(_c)
  except Exception: continue
  _nk=_nrkey(_c)
  if not _nk: continue
  _dk=[k for k in _ks if k.startswith('basi_') or _get(k)[2]['name']=='Impero Galattico']
  if _dk:
    _o=dict(_get(_nk)[2]);_g=_uu([_geo(_o)]+[_geo(_get(k)[2]).buffer(0.5) for k in _dk]).buffer(0.5).buffer(-0.5)
    _oth=_uu([_geo(_get(k)[2]) for k in _ks if k not in _dk+[_nk] and _geo(_get(k)[2]) is not None])
    _g=_g.difference(_oth.buffer(0.2)).buffer(0);_g=_uu([q for q in getattr(_g,'geoms',[_g]) if q.area>400])
    _o['poly']=_rings(_g);_put(_nk,_o)
  for _k in _ks:
    if _k.startswith('rem_') or (_k.startswith('urr_') and _get(_k)[2]['name']=='Resti imperiali nelle Regioni Ignote'):
      _o=dict(_get(_k)[2]);_o['name'],_o['col']='Resti imperiali','#8e2a36';_put(_k,_o)
  _setar(_c,[k for k in _ks if k not in _dk]);_n6+=1
print('volume VI semplificato in',_n6,'capitoli')
_setar('ordine-bb8',_arkeys('nuova-vigilia'))
# Volume VII (Pietro, 15 dic): espansione del Primo Ordine dentro la Repubblica, per settori, seguendo il testo:
# prima di Hosnian solo le Regioni Ignote; dopo Hosnian prende il controllo militare a partire dai confini occidentali;
# dopo Crait, con Kylo Ren, grandi conquiste (Corellia occupata, Batuu, Kijimi). Il resto della Repubblica: «Resti della Nuova Repubblica».
_K7=_arkeys('nuova-vigilia')
_NRk=[k for k in _K7 if _get(k)[2]['name']=='Nuova Repubblica'][0]
_FOk='urr_nuova-vigilia'
_BDk=[k for k in _K7 if k.startswith('bord_')]
_LAND7=_uu([_geo(_get(_NRk)[2])]+[_geo(_get(k)[2]) for k in _BDk]).buffer(0.3).buffer(-0.3);_FO0=_geo(_get(_FOk)[2]).buffer(0)
from shapely.geometry import shape as _shape
_MASK7=_shape(_j.load(open('/home/claude/build/fo34.json'))['fo']).buffer(0).intersection(_LAND7).buffer(0)
_sec7=[(k_,g_.intersection(_LAND7).buffer(0)) for k_,g_ in _SG.items() if g_ is not None and not g_.is_empty and g_.intersects(_LAND7)]
_sec7=[(k_,g_) for k_,g_ in _sec7 if g_.area>20]
_cov7=_uu([g_ for _,g_ in _sec7])
_rest7=_LAND7.difference(_cov7).buffer(0)
_v7=_vorz(_MPz([g_.representative_point() for _,g_ in _sec7]),envelope=_LAND7.buffer(80))
_U7=[]
for k_,g_ in _sec7:
  rp=g_.representative_point();cell=[c_ for c_ in _v7.geoms if c_.contains(rp)]
  u=g_.union(cell[0].intersection(_rest7)) if cell else g_
  u=u.buffer(0)
  _fp=[_sysxy(n) for n in ('Corellian','Bespin','Endor','Jakku','Kijimi','Castilon','Atterra')]
  if u.area>5 and (u.intersection(_MASK7).area>0.5*u.area or any(p_ is not None and u.buffer(1).contains(p_) for p_ in _fp)): _U7.append([k_,u,rp])
_MASK7=_uu([u for _,u,_ in _U7]).buffer(0.5).buffer(-0.5)
def _sysxy(nm):
  for s_ in _core['systems']:
    if s_['name'].lower()==nm.lower(): return _Pz(s_['x'],s_['y'])
_FORCE={'ordine-hosnian':['Castilon','Atterra'],'ordine-rinascita':['Corellian','Bespin','Endor','Jakku'],'ordine-batuu':['Batuu'],'ordine-palpatine':['Kijimi']}
_SCHED=[('ordine-hosnian',0.05),('ordine-starkiller',0.08),('ordine-evacuazione',0.15),('ordine-ahch-to',0.20),('ordine-supremacy',0.25),('ordine-crait',0.30),
        ('ordine-rinascita',0.55),('ordine-alleati',0.65),('ordine-batuu',0.72),('ordine-colossus',0.80),('ordine-palpatine',0.90),('ordine-kef-bir',0.95),('ordine-exegol',1.0)]
_taken7=set();_FOcur=_FO0;_TOND7=[]
_order7=sorted(range(len(_U7)),key=lambda i:_U7[i][2].distance(_FO0))
# Ajan Kloss, base nascosta della Resistenza: il suo settore non viene mai conquistato (Pietro, 17 dic)
_NOFO=[_Pz(811.9,587.0)]
_noi={i for i,(k_,u,rp) in enumerate(_U7) if any(u.buffer(1).contains(p_) for p_ in _NOFO)}
print('settori esclusi dal Primo Ordine',[_U7[i][0] for i in _noi])
_newk=[]
for _c,_fr in _SCHED:
  for nm in _FORCE.get(_c,[]):
    p_=_sysxy(nm)
    if p_ is None: continue
    if not _LAND7.buffer(1).contains(p_): _TOND7.append(p_)
    for i,(k_,u,rp) in enumerate(_U7):
      if u.buffer(1).contains(p_): _taken7.add(i)
  # sempre settori confinanti con ciò che il Primo Ordine ha già (crescita contigua), dal fronte occidentale
  while sum(_U7[i][1].area for i in _taken7)<_fr*_MASK7.area-1:
    cur=_uu([_FO0.buffer(45)]+[_U7[i][1].buffer(2) for i in _taken7])
    cand=[i for i in _order7 if i not in _taken7 and i not in _noi and _U7[i][1].intersects(cur)]
    if not cand: cand=[i for i in _order7 if i not in _taken7 and i not in _noi]
    if not cand: break
    _taken7.add(min(cand,key=lambda i:_U7[i][1].distance(_FO0)))
  _occ=_uu([_U7[i][1] for i in _taken7]).buffer(0.5).buffer(-0.5)
  if _fr>=1.0: _occ=_MASK7.difference(_uu([_U7[i][1] for i in _noi]).buffer(0.5)) if _noi else _MASK7
  _nr=_LAND7.difference(_occ).buffer(-1).buffer(1)
  _nr=_uu([q for q in getattr(_nr,'geoms',[_nr]) if q.area>400 or any(q.buffer(1).contains(p_) for p_ in _NOFO)]).buffer(0)
  _fo=_uu([_FO0,_LAND7.difference(_nr).buffer(-0.3).buffer(0.3)]+[p_.buffer(6,quad_segs=8) for p_ in _TOND7]).buffer(0)
  _ko='fo7_'+_c;_kn='nr7_'+_c
  for _key,_o in ((_ko,{'name':'Primo Ordine','col':'#d4213d','poly':_rings(_fo)}),(_kn,{'name':'Resti della Nuova Repubblica','col':'#8aa0b4','poly':_rings(_nr)})):
    if '"'+_key+'":{' not in s:
      _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"'+_key+'":'+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
    else: _put(_key,_o)
  _setar(_c,[_kn,_ko]+[k for k in _K7 if k not in [_NRk,_FOk]+_BDk])
  print('primo ordine',_c,round(_occ.area/_LAND7.area,2))
# Jedha distrutta in Rogue One (Pietro, 15 dic): dal capitolo successivo il suo settore non compare più su nessuna carta
_JP=_Pz(554,853)
_JS=[_SG['terrabe']] if _SG.get('terrabe') is not None and not _SG['terrabe'].is_empty else [g_ for g_ in _SG.values() if g_ is not None and not g_.is_empty and g_.buffer(0.5).contains(_JP)]
if _JS:
  _JS=_JS[0].buffer(0)
  _vsJ=s[s.find('VOLS=['):];_vsJ=_vsJ[:_vsJ.find('\n];')]
  _seen=[];[_seen.append(c) for c in re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vsJ) if c not in _seen]
  _i0=_seen.index('impero-scarif')
  _pre=set()
  for _c in _seen[:_i0]:
    try: _pre|=set(_arkeys(_c))
    except Exception: pass
  _done=set();_nj=0
  for _c in _seen[_i0:]:
    try: _ks=_arkeys(_c)
    except Exception: continue
    _new=[]
    for _k in _ks:
      _o=_get(_k)[2];_g=_geo(_o)
      _isl=[q for q in getattr(_g,'geoms',[_g]) if q.distance(_JP)<30 and q.area<3000] if _g is not None else []
      if _g is None or (not _g.intersects(_JS) and not _isl): _new.append(_k);continue
      _k2=('nj_'+_k) if _k in _pre else _k
      if _k2 not in _done:
        _gg=_uu([q for q in getattr(_g,'geoms',[_g]) if q not in _isl]) if _isl else _g
        _o2=dict(_o);_o2['poly']=_rings(_gg.difference(_JS).buffer(0))
        if '"'+_k2+'":{' not in s:
          _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"'+_k2+'":'+_j.dumps(_o2,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
        else: _put(_k2,_o2)
        _done.add(_k2)
      _new.append(_k2)
    if _new!=_ks: _setar(_c,_new);_nj+=1
  print('settore di Jedha tolto in',_nj,'capitoli')
# Allineamento Pentastar (Legends, Kaine): nel 12 ABY annesso dal Resto Imperiale di Pellaeon (Essential Atlas);
# dal 21 ABY, nascita del Primo Ordine, quei settori passano al Primo Ordine (riempitivo coerente col canon).
_vsP=s[s.find('VOLS=['):];_vsP=_vsP[:_vsP.find('\n];')]
_allP=[];[_allP.append(c) for c in re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vsP) if c not in _allP]
_iA=_allP.index('nuova-accademia');_iF=_allP.index('nuova-primo-ordine')
_np=0
for _i,_c in enumerate(_allP):
  if _i<_iA: continue
  try: _ks=_arkeys(_c)
  except Exception: continue
  for _k in _ks:
    if not _k.startswith('nrw_kainepentastar'): continue
    _o=dict(_get(_k)[2])
    if _i>=_iF: _o['name'],_o['col']='Primo Ordine','#d4213d'
    else: _o['name'],_o['col']='Resto Imperiale','#b0303c'
    _put(_k,_o);_np+=1
print('Pentastar rinominato in',_np,'capitoli')
# Volume VII: i settori ex Pentastar fanno parte del Primo Ordine; da «Il ritorno di Palpatine» il Primo Ordine diventa
# l'Ordine Finale (Pietro, 16 dic), in viola
_PAL=_allP.index('ordine-palpatine')
for _c in [c for c in _allP if c.startswith('ordine-') and c!='ordine-bb8']:
  _ks=_arkeys(_c);_pk=[k for k in _ks if k.startswith('nrw_kainepentastar')];_fk='fo7_'+_c
  if _fk not in _ks: continue
  _o=dict(_get(_fk)[2]);_g=_geo(_o)
  for _k in _pk: _g=_g.union(_geo(_get(_k)[2]).buffer(0.5))
  _o['poly']=_rings(_g.buffer(0.5).buffer(-0.5))
  if _allP.index(_c)>=_PAL: _o['name'],_o['col']='Ordine Finale','#8a4fc9'
  _put(_fk,_o);_setar(_c,[k for k in _ks if k not in _pk])
# Exegol: territorio dei Sith Eterni (viola), una cella irregolare attorno al sistema, tolta ai resti e al Primo Ordine
_EXP=_Pt(433.1,693.7)
_exc=[c_ for c_ in _vorU(_MPt(_ursys),envelope=_UR.buffer(50)).geoms if c_.contains(_EXP)]
if _exc:
  _CHr=_CH.buffer(-3)
  _EXC=_organic(_exc[0].intersection(_uch.buffer(15)).buffer(0))
  _EXC=_uu([_EXC,_EXC.buffer(14).intersection(_CHr.buffer(14))]).buffer(2).buffer(-2).difference(_CHr.buffer(0.4)).buffer(0)
  _EXC=max(getattr(_EXC,'geoms',[_EXC]),key=lambda q:q.area)
  # riempie il varco tra i resti/Primo Ordine (alla loro massima estensione) e l'Ascendenza Chiss; stessa forma in ogni capitolo
  _gapz=_uu([_FO0,_CHr]).buffer(28).buffer(-28).difference(_FO0.buffer(0.3)).difference(_CHr.buffer(0.4)).buffer(0)
  _gc=[q for q in getattr(_gapz,'geoms',[_gapz]) if q.intersects(_EXC.buffer(6)) or q.contains(_EXP)]
  _EXC=_uu([_EXC.difference(_FO0.buffer(0.3))]+_gc).buffer(1.5).buffer(-1.5).difference(_CHr.buffer(0.4)).difference(_FO0.buffer(0.3)).buffer(0)
  _EXC=_EXC.buffer(-4).buffer(4).difference(_CHr.buffer(0.4)).difference(_FO0.buffer(0.3)).buffer(0)
  _EXC=max(getattr(_EXC,'geoms',[_EXC]),key=lambda q:q.area)
  _o={'name':'Sith Eterni','col':'#6c3aa8','note':'Exegol, mondo nascosto dei Sith Eterni nelle Regioni Ignote','poly':_rings(_EXC)}
  if '"sith_exegol":{' not in s:
    _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"sith_exegol":'+_j.dumps(_o,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
  _done=set();_nx=0
  for _c in _allP[_allP.index('ordine-palpatine'):_allP.index('ordine-exegol')+1]:
    _fk='fo7_'+_c;_ks=_arkeys(_c)
    _o=dict(_get(_fk)[2]);_g=_uu([_geo(_o),_EXC.buffer(0.5)]);_g=_uu([_g,_g.buffer(7).intersection(_CHr.buffer(7))]).buffer(1).buffer(-1).difference(_CHr.buffer(0.4)).buffer(0)
    _o['poly']=_rings(_g);_put(_fk,_o);_done.add(_fk)
    _setar(_c,[k for k in _ks if k!='sith_exegol'])
  for _c in _allP[_allP.index('guerre-jedi-sith'):_allP.index('ordine-palpatine')]:
    try: _ks=_arkeys(_c)
    except Exception: continue
    for _k in _ks:
      if _k in _done or not (_k.startswith('urr_') or _k.startswith('fo7_')): continue
      _o=dict(_get(_k)[2]);_g=_geo(_o)
      if _g is not None and not _g.is_empty:
        _g=_uu([_g,_g.buffer(7).intersection(_CHr.buffer(7))]).buffer(1).buffer(-1).difference(_CHr.buffer(0.4)).difference(_EXC.buffer(0.3)).buffer(0)
        _o['poly']=_rings(_g);_put(_k,_o)
      _done.add(_k)
    if 'sith_exegol' not in _ks: _setar(_c,_ks+['sith_exegol'])
    _nx+=1
  print('Sith Eterni su Exegol in',_nx,'capitoli')
# Volume VIII, dopo Exegol (Pietro, 16 dic): i Sith Eterni sono distrutti; la zona del Primo Ordine nelle Regioni Ignote
# sparisce; i territori che aveva conquistato insorgono (Wookieepedia: rivolta contro il Primo Ordine, vuoto di potere)
_k8=_arkeys('ordine-exegol');_fk8='fo7_ordine-exegol'
_URP=_uu([_FO0.difference(_CEN.buffer(1)),_EXC]).buffer(0)
_g8=_geo(_get(_fk8)[2]).difference(_URP.buffer(0.3)).difference(_CHr.buffer(0.4)).buffer(-0.3).buffer(0.3)
_g8=_uu([q for q in getattr(_g8,'geoms',[_g8]) if q.intersects(_LAND7.buffer(1)) or q.intersects(_CEN) or any(q.buffer(1).contains(p_) for p_ in _TOND7)])

_o8={'name':'Sistemi insorti','col':'#d8c9a0','note':"dopo la battaglia di Exegol i mondi occupati dal Primo Ordine insorgono; nessuna fonte dice chi li governi dopo",'poly':_rings(_g8)}
if '"ins8_jedi":{' not in s:
  _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"ins8_jedi":'+_j.dumps(_o8,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
_setar('jedi-dopo-exegol',[('ins8_jedi' if k==_fk8 else k) for k in _k8 if k!='sith_exegol'])
print('volume VIII: sistemi insorti',round(_g8.area))

# Kamino sulla carta di ogni capitolo che lo nomina (Pietro, 15 dic)
for _c in ['caduta-blocco-naboo','caduta-separatisti','caduta-mille-fronti','caduta-malevolence','caduta-pace-mancata','ordine-66','impero-maschera','impero-mercenari','impero-tantiss','impero-macchina']:
  _addpts(_c,['kamino'])
print('guerre dei cloni di Pietro: aree',_n)
open(f,'w').write(s)

# Correzioni dal controllo carte ↔ testo (Pietro, 17 dic)
exec(open('/home/claude/build/fix_check2.py').read())
open(f,'w').write(s)

# Pulizia finale del file: via le aree che nessuna carta usa più, e contorni semplificati (le operazioni sulle aree
# moltiplicano i punti: tolleranza 0,2, invisibile sulla carta)
s=open(f).read()
import collections as _co2
from shapely.geometry import LinearRing as _LR
_C2=_co2.Counter(re.findall(r"['\"]([A-Za-z0-9_-]+)['\"]",s))
_keys=re.findall(r'"([A-Za-z0-9_-]+)":\{"name":',s);_rm=0;_sp=0
out=[];pos=0
for m in re.finditer(r'"([A-Za-z0-9_-]+)":\{"name":',s):
  k=m.group(1);st=m.start();i=m.end()-len('{"name":')
  if st<pos: continue
  try: o,e=_dec.raw_decode(s[i:])
  except Exception: continue
  end=i+e
  if _C2[k]<=1:
    out.append(s[pos:st]);pos=end+(1 if s[end:end+1]==',' else 0);_rm+=1;continue
  P=o.get('poly')
  if isinstance(P,list) and P and isinstance(P[0],list) and sum(len(r) for r in P)>200:
    nr=[]
    for r in P:
      try:
        rr=_Pg(r).exterior.simplify(0.2,preserve_topology=False).coords
        rr=[[round(x,1),round(y,1)] for x,y in rr]
        if len(rr)>=4: nr.append(rr)
      except Exception: nr.append(r)
    o=dict(o);o['poly']=nr;out.append(s[pos:i]+_j.dumps(o,ensure_ascii=False,separators=(',',':')));pos=end;_sp+=1
out.append(s[pos:]);s=''.join(out)
print('pulizia finale: aree tolte',_rm,'semplificate',_sp,'dimensione',len(s))
open(f,'w').write(s)
