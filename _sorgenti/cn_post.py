# Numerazione unica: span .cn riempiti dal JS secondo l'interruttore Legends
import re
P='/home/claude/cronache/index.html'
s=open(P).read()
def fix_section(m):
    sec=m.group(0); slug=m.group(1)
    # kline
    sec=re.sub(r'(<div class="k">[^<]*?Capitolo )(L?[\d.]+)(?=[^<]*</div>)',lambda k:k.group(1)+f'<data class="cn" data-s="{slug}">{k.group(2)}</data>',sec,count=1)
    # pager links
    sec=re.sub(r'(<a[^>]*href="#([a-z0-9-]+)"[^>]*>[^<]*?Capitolo )(L?[\d.]+)',lambda k:k.group(1)+f'<data class="cn" data-s="{k.group(2)}">{k.group(3)}</data>',sec)
    return sec
s=re.sub(r'<section class="view" id="v-([a-z0-9-]+)".*?</section>',fix_section,s,flags=re.S)
s=s.replace('raccontato nel capitolo 19.','raccontato nel capitolo <a href="#sacco-tempio">Il sacco del Tempio</a>.')
def rep(a,b):
    global s
    if b in s or b.replace('<span class=\\"cn','<data class=\\"cn') in s or s.count(a)==0: return
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# sidebar
rep("v.parts.map(p=>`<details class=\"part\">","v.parts.map((p,pi)=>`<details class=\"part\">")
rep("p.ch.map(c=>`<li${c[3]?' class=\"lgonly\"':''}>`+(c[2]?`<a href=\"#${c[2]}\">${c[0]}. ${esc(c[1])}</a>`:`<span>${c[0]}. ${esc(c[1])}</span>`)",
    "p.ch.map((c,ci)=>`<li${c[3]?' class=\"lgonly\"':''}>`+(c[2]?`<a href=\"#${c[2]}\"><span class=\"cn\" data-k=\"${v.id}|${pi}|${ci}\">${c[0]}</span>. ${esc(c[1])}</a>`:`<span><span class=\"cn\" data-k=\"${v.id}|${pi}|${ci}\">${c[0]}</span>. ${esc(c[1])}</span>`)")
# volume page
rep("v.parts.map(p=>`<section class=\"pt cut\">","v.parts.map((p,pi)=>`<section class=\"pt cut\">")
rep("p.ch.map(c=>`<li${c[3]?' class=\"lgonly\"':''}><i>${c[0]}</i>","p.ch.map((c,ci)=>`<li${c[3]?' class=\"lgonly\"':''}><i class=\"cn\" data-k=\"${v.id}|${pi}|${ci}\">${c[0]}</i>")
# indices
rep("cap. ${c.n} · ${esc(c.t)}","cap. <span class=\"cn\" data-s=\"${ch}\">${c.n}</span> · ${esc(c.t)}")
# breadcrumb
rep("Cap. ${x.n} · ${esc(x.t)}","Cap. <span class=\"cn\" data-s=\"${h}\">${x.n}</span> · ${esc(x.t)}")
# numFill
rep("const setLG=on=>{","const NUM={};const numFill=()=>{const lg=LG();VOLS.forEach(v=>{let i=0;(v.parts||[]).forEach((p,pi)=>p.ch.forEach((c,ci)=>{let t='';if(!(c[3]&&!lg)){i++;t=(c[3]?'L':'')+i}NUM[v.id+'|'+pi+'|'+ci]=t;if(c[2])NUM[c[2]]=t}))});document.querySelectorAll('.cn').forEach(e=>{const t=NUM[e.dataset.s||e.dataset.k];if(t)e.textContent=t})};\nconst setLG=on=>{")
rep("catch(e){}drawMaps()};","catch(e){}drawMaps();numFill()};")
rep("crumb(h);document.body.classList.remove('open')","crumb(h);numFill();document.body.classList.remove('open')")
open(P,'w').write(s); print('ok',s.count('class="cn"'))
