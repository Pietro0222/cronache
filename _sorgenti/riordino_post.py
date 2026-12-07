# Parte II della Vecchia Repubblica: capitoli con periodi in sequenza, senza accavallamenti, e una carta per periodo
import re
P='/home/claude/cronache/index.html'
s=open(P).read()
MISS=[]
def sec(k):
    i=s.index('id="v-%s"'%k); i=s.rindex('<section',0,i); j=s.index('</section>',i)+len('</section>'); return i,j
def getp(k,frag):
    a,b=sec(k); ps=[m for m in re.finditer(r'[ \t]*<p[^>]*>.*?</p>\n?',s[a:b],re.S) if frag in m.group(0)]
    if len(ps)!=1: MISS.append('p %s %s %d'%(k,frag,len(ps))); return None
    m=ps[0]; return a+m.start(),a+m.end(),m.group(0)
def geth(k,title):
    a,b=sec(k); m=re.search(r'[ \t]*<h2[^>]*>%s</h2>\n?'%re.escape(title),s[a:b])
    if not m: MISS.append('h %s %s'%(k,title)); return None
    return a+m.start(),a+m.end(),m.group(0)
def cut(k,frag):
    global s
    r=getp(k,frag)
    if not r: return ''
    s=s[:r[0]]+s[r[1]:]; return r[2]
def cuth(k,title):
    global s
    r=geth(k,title)
    if not r: return ''
    s=s[:r[0]]+s[r[1]:]; return r[2]
def ins_after(k,frag,html):
    global s
    r=getp(k,frag)
    if r: s=s[:r[1]]+html+s[r[1]:]
def ins_before(k,frag,html):
    global s
    r=getp(k,frag)
    if r: s=s[:r[0]]+html+s[r[0]:]
def sub(k,old,new):
    global s
    a,b=sec(k); t=s[a:b]
    if t.count(old)!=1: MISS.append('sub %s %s %d'%(k,old[:40],t.count(old))); return
    s=s[:a]+t.replace(old,new)+s[b:]
def nofirst(p): return re.sub(r'<p class="first">','<p>',p).replace(' class="first"','',1) if 'class="first"' in p else p
def wrap(p,cls):
    m=re.match(r'([ \t]*)<p( class="([^"]*)")?>',p)
    if not m: MISS.append('wrap'); return p
    c=((m.group(3) or '')+' '+cls).strip()
    return m.group(1)+'<p class="%s">'%c+p[m.end():]
def dd(k,html):
    global s
    a,b=sec(k); t=s[a:b]
    m=re.search(r'<dt>Data</dt><dd>.*?</dd>',t)
    if not m: MISS.append('dd '+k); return
    s=s[:a]+t[:m.start()]+'<dt>Data</dt><dd>'+html+'</dd>'+t[m.end():]+s[b:]
Y=lambda x:'<span class="yr">%s</span>'%x
YD=lambda c,l:'<span class="yr nolg">%s</span><span class="yr lgonly">%s</span>'%(c,l)

# --- date dei capitoli
dd('mondi-fondatori',Y('c. 25.000 BBY'))
dd('iperspazio',YD('c. 25.000 – 20.500 BBY','c. 23.900 – 20.500 BBY'))
dd('mondi-forza',Y('c. 20.500 BBY'))
dd('grande-manifesto',YD('c. 20.000 – 12.000 BBY','c. 20.000 – 17.000 BBY'))
dd('alsakan',Y('c. 17.000 – 15.000 BBY'))
dd('cataclismi-hutt',Y('c. 15.000 – 12.000 BBY'))
dd('pius-dea',Y('c. 12.000 – 10.966 BBY'))

# --- Le grandi rotte: con Legends acceso viene dopo lo Scisma e la guerra di Tion
sub('iperspazio','Intorno al <span class="dt">25.000 BBY</span>, nel <em>Periodo espansionista</em>, ne furono tracciate tre che avrebbero segnato la storia della galassia.',
 '<span class="nolg">Intorno al <span class="dt">25.000 BBY</span>, nel <em>Periodo espansionista</em>, ne furono tracciate tre che avrebbero segnato la storia della galassia.</span><span class="lgonly">Già nei primi secoli del <em>Periodo espansionista</em>, intorno al <span class="dt">25.000 BBY</span>, ne erano state tracciate tre che avrebbero segnato la storia della galassia.</span>')
# Neimoidia (22.000) e la Monarchia del Sangue di Thisspias (21.032) passano alle grandi rotte
p=cut('grande-manifesto','Neimoidia</a> entrò nella Repubblica')
p=nofirst(p).replace("Mentre le grandi rotte si aprivano, la Repubblica accoglieva nuovi mondi, e questo capitolo torna indietro per seguirne l'ingresso. Nel","Mentre le grandi rotte si aprivano, la Repubblica accoglieva nuovi mondi. Nel")
q=cut('grande-manifesto','Monarchia del Sangue')
q1='    <p>Intorno al <span class="dt">21.032 BBY</span> su <a class="pl" data-p="thisspias">Thisspias</a>, un mondo che non faceva ancora parte della Repubblica, si affermò la <b>Monarchia del Sangue</b>, e il pianeta fu teatro di molte battaglie.</p>\n'
ins_after('iperspazio','A differenza dei Duros',p+q1)
q2='    <p class="first">Intorno al <span class="dt">20.019 BBY</span> una delle sovrane di Thisspias portò il pianeta nella Repubblica, sperando di rafforzare il suo regno e la sua economia. Fu l\'inizio del <em>Periodo del Grande Manifesto</em>, una lunga stagione di espansione e di colonizzazione della Repubblica.</p>\n'
r=geth('grande-manifesto','Mondi che chiedono di entrare')
if r: s=s[:r[1]]+q2+s[r[1]:]
sub('grande-manifesto','La Repubblica cresce per adesioni e guerre: Neimoidia, Thisspias, Rodia, un impero rivale e un reggente leggendario.','La Repubblica cresce per adesioni e guerre: Thisspias, nuovi settori, un impero rivale e un reggente leggendario.')
# Ord Mantell (12.000): col canon alla fine del Grande Manifesto, col Legends fra le crociate di Pius Dea
h=cuth('iperspazio','Gli avamposti'); p=cut('iperspazio','un deposito militare')
r=geth('grande-manifesto','Il reggente immortale')
if r: s=s[:r[0]]+h.replace('<h2>','<h2 class="nolg">',1)+wrap(p,'nolg')+s[r[0]:]
sub('pius-dea','Molti pianeti ne portano ancora il prefisso.','Molti pianeti ne portano ancora il prefisso. Fra i più famosi c\'è <a class="pl" data-p="ord-mantell">Ord Mantell</a>, un deposito fondato dai coloni corelliani intorno al <span class="dt">12.000 BBY</span>, quando era ancora isolato nello Spazio Selvaggio.')
# Rodia (15.000): col Legends passa ai Cataclismi Hutt
r=geth('grande-manifesto','Rodia')
rod=''
if r:
    s=s[:r[0]]+r[2].replace('<h2>','<h2 class="nolg">',1)+s[r[1]:]
    for f in ['Rodia</a> entrò nella Repubblica','Il caso di Rodia']:
        x=getp('grande-manifesto',f)
        if x: rod+=nofirst(x[2]); s=s[:x[0]]+wrap(x[2],'nolg')+s[x[1]:]
# l'era Kymoodon (13.000-12.000) passa dalle crociate ai Cataclismi Hutt
ky=nofirst(cut('pius-dea','navi-mandria'))
cuth('pius-dea','La frontiera')
sub('pius-dea','<p>In quei secoli su Coruscant era sorta una setta umana','<p class="first">Nei secoli dell\'era Kymoodon su Coruscant era sorta una setta umana')
r=getp('cataclismi-hutt','Thornhedge')
if r: s=s[:r[1]]+'    <h2>La Repubblica dopo i Cataclismi</h2>\n'+rod+ky+s[r[1]:]
# Ossus centro dell'Ordine (c. 12.000): dai Mondi della Forza alle crociate, accanto alla Ricusazione
cuth('mondi-forza','Ossus'); o=cut('mondi-forza','divenne il centro culturale')
ins_before('pius-dea','si ritirarono su',o)
# Ordu Aspectu: ora segue i Mondi della Forza
sub('ordu-aspectu',"Negli stessi millenni anche l'Ordine Jedi conobbe","In quel tempo anche l'Ordine Jedi conobbe")

# --- carte: una per periodo, uguali con Legends acceso e spento
AR={'mondi-fondatori':['rge1','tion25','hutt1','zyg'],
 'scisma-tion':['lgr1','tion','hutt1','zyg'],
 'iperspazio':['rge2','hutt1','zyg'],'mondi-forza':['rge2','hutt1','zyg'],'ordu-aspectu':['rge2','hutt1','zyg'],'schiavisti':['rge2','hutt1','zyg'],
 'grande-manifesto':['rge3','hutt1'],
 'alsakan':['rge3a','corel','expl','hutt1'],
 'cataclismi-hutt':['rcxh','corel12','expl12','hutt15'],
 'pius-dea':['rge4p','hutt12w'],
 'tapani':['rge5','hutt12t'],
 'mandalore-grande':['rge5h','hutt2'],'crociate-mandaloriane':['rge5w','hutt2w'],
 'ascendenza':['rge6w','hutt2w','chiss'],'centanni-oscurita':['rge6w','sithemp','hutt2w','chiss']}
AR.update({'tempio-coruscant':['r16tempiocoruscant', 'sithemp', 'hutt2', 'chiss'],'qel-droma':['r16qeldroma', 'sithemp', 'hutt2', 'chiss'],'guerre-jedi-sith':['r16guerrejedisith', 'hutt2', 'sithemp', 'chiss'],'restaurazione':['r16restaurazione', 'hutt2', 'sithemp', 'chiss'],'guerre-mandaloriane':['r16guerremandaloriane', 'mandcon', 'hutt2', 'chiss'],'guerra-civile-jedi':['r16guerracivilejedi', 'revan', 'hutt2', 'chiss'],'purga-jedi':['r16purgajedi', 'h24', 'chiss'],'naboo':['r16naboo', 'h25', 'sithemp', 'chiss'],'hydian':['r16hydian', 'h26', 'chiss'],'grande-guerra':['r16grandeguerra', 'sw27', 'h27', 'chiss'],'pace-fredda':['r16pacefredda', 'sw28', 'h28', 'chiss'],'guerra-galattica':['r16guerragalattica', 'sw29', 'h29', 'chiss'],'impero-eterno':['r16imperoeterno', 'sw30', 'h30', 'chiss'],'terza-guerra':['r16terzaguerra', 'sw31', 'h31', 'chiss']})
# stati indipendenti: compaiono nei capitoli del loro periodo
ORDV=['tapani','mandalore-grande','crociate-mandaloriane','ascendenza','centanni-oscurita','tempio-coruscant','qel-droma','guerre-jedi-sith','restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','naboo','hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra','frontiera','nuove-guerre-sith','spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace']
IND={'tapemp':[c for c in ORDV[:ORDV.index('frontiera')+1] if c!='guerra-civile-jedi'],'argaz':['restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','naboo','hydian'],
}
LGX=ORDV[ORDV.index('frontiera'):]  # Hapes e Centralità: solo col Legends acceso
for k,chs in IND.items():
    for ch in chs:
        if ch in AR:
            if k not in AR[ch]: AR[ch]=AR[ch]+[k]
        else: AR.setdefault('+'+ch,[]).append(k)
PTS={'iperspazio':['thisspias'],'grande-manifesto':['ord-mantell','thisspias'],'cataclismi-hutt':['rodia','giju'],'pius-dea':['ord-mantell','ossus']}
a=s.index('const MAPS={'); e=s.index('\n};',a); mb=s[a:e]
for k0,extra in [(k,v) for k,v in AR.items() if k.startswith('+')]:
    k=k0[1:]; m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(k),mb)
    if not m: MISS.append('map+ '+k); continue
    l=m.group(0); h,t=(l.split('lgm:',1)+[None])[:2]
    h=re.sub(r"(?<![\w])ar:\[([^\]]*)\]",lambda mm:"ar:[%s]"%','.join([x for x in [mm.group(1)]+["'%s'"%e for e in extra] if x]),h,1)
    mb=mb[:m.start()]+h+('lgm:'+t if t is not None else '')+mb[m.end():]
for k in LGX:
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(k),mb)
    if not m: MISS.append('lgx '+k); continue
    l=m.group(0); h,t=(l.split('lgm:',1)+[None])[:2]
    har=re.search(r"(?<![\w])ar:\[([^\]]*)\]",h)
    tar=re.search(r"(?<![\w])ar:\[([^\]]*)\]",t.split('}')[0]) if t else None
    ks=re.findall(r"'([\w-]+)'",(har or tar).group(1)) if (har or tar) else []
    lk=[x.split('_')[0]+'L' if x.split('_')[0] in ('lgr3f','lgr3','lgr3p') else x for x in ks]+['hapes','centr']
    lar="ar:[%s]"%','.join("'%s'"%x for x in lk)
    if t is None: nl=h.rstrip('}')+',lgm:{'+lar+'}}' if h.endswith('}') else h
    else:
        t2=re.sub(r"(?<![\w])ar:\[[^\]]*\]",lar,t,1) if re.search(r"(?<![\w])ar:\[",t.split('}')[0]) else t.replace('{','{'+lar+',',1)
        nl=h+'lgm:'+t2
    mb=mb[:m.start()]+nl+mb[m.end():]
for k,ar in [(k,v) for k,v in AR.items() if not k.startswith('+')]:
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(k),mb)
    if not m: MISS.append('map '+k); continue
    l=m.group(0)
    if 'lgm:' in l:
        h,t=l.split('lgm:',1)
        t=re.sub(r",?ar:\[[^\]]*\]","",t,1).replace('{,','{')
    else: h,t=l,None
    arl="ar:[%s]"%','.join("'%s'"%x for x in ar)
    h=re.sub(r"(?<![\w])ar:\[[^\]]*\]",arl,h,1) if re.search(r"(?<![\w])ar:\[",h) else h.replace('lab:{}','lab:{},'+arl,1)
    h=re.sub(r"hu:\d","hu:0",h) if re.search(r"hu:\d",h) else h.replace('lab:{}','lab:{},hu:0',1)
    for x in PTS.get(k,[]):
        if "'%s'"%x not in h.split('lab:')[0]: h=re.sub(r"pts:\[([^\]]*)\]",lambda mm:"pts:[%s,'%s']"%(mm.group(1),x),h,1)
    if k=='iperspazio': h=h.replace(",'ord-mantell'",'',1); t=t.replace(",'ord-mantell'",'',1) if t else t
    nl=h+('lgm:'+t if t is not None else '')
    if 'lab:{},' not in nl and arl not in nl: MISS.append('ar '+k)
    mb=mb[:m.start()]+nl+mb[m.end():]
s=s[:a]+mb.replace(',lgm:{}','')+s[e:]
open(P,'w').write(s)
print('RIORDINO MISS',MISS)
# protezione: un'area mancante non deve bloccare la pagina
s=open(P).read()
s=s.replace("(M.ar||[]).map(k=>{const A=AREAS[","(M.ar||[]).filter(k=>AREAS[k]).map(k=>{const A=AREAS[",1).replace("(M.ar||[]).map(k=>`<li><i style=\"background:${AREAS[k].col}","(M.ar||[]).filter(k=>AREAS[k]).map(k=>`<li><i style=\"background:${AREAS[k].col}",1)
open(P,'w').write(s)

# niente «Mondi imperiali / Mondi della Repubblica» sulla carta della pace fredda (Pietro)
s=open(P).read()
s=re.sub(r"(\n 'pace-fredda':\{c:[^\n]*?)dots:\[\[.*?\]\],dl:'[^']*',dc:'[^']*',dots2:\[\[.*?\]\],dl2:'[^']*',dc2:'[^']*',",r'\1',s)
# L32: lo Spazio Hutt ha già la forma completa del cap. 37 (Pietro)
s=re.sub(r"\n 'frontiera':\{c:[^\n]*",lambda m:m.group(0).replace("'hutt2'","'hutt3'"),s,1)
open(P,'w').write(s)
