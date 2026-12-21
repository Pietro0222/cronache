"""Avvio veloce delle Cronache. Idempotente; va eseguito dopo archivio_post.py.
1. schermata d'accesso statica in cima al <body> (compare mentre il browser legge il resto);
2. carte disegnate solo quando diventano visibili;
3. indici dei nomi e dei luoghi calcolati qui, una volta, e salvati nel file.
"""
import re, sys, json, os, random, asyncio, tempfile
p = sys.argv[1]
s = open(p).read()

# 1. schermata d'accesso statica
s = re.sub(r'<!--ACC>-->.*?<!--<ACC-->', '', s, flags=re.S)
rnd = random.Random(7)
tit = 'Archivio Galattico'
letters = ''.join(' ' if ch == ' ' else f'<i style="animation-delay:{0.15 + rnd.random() * 0.75:.2f}s">{ch}</i>' for ch in tit)
acc = ('<!--ACC>--><div id="acc" role="status" aria-label="Archivio Galattico: caricamento"><div class="bx">'
       '<div class="hd">Rete HoloNet · Nodo di consultazione pubblica</div>'
       f'<div class="tt"><span class="ta" aria-hidden="true">{tit}</span><span class="tl">{letters}</span></div>'
       f'<div class="au" aria-hidden="true">{tit}</div>'
       "<ol class=\"ln\"><li>Collegamento al nodo dell'archivio</li><li>Identificazione: lettore pubblico</li><li>Livello di accesso: consultazione</li></ol>"
       '<div class="wt">Caricamento dei fascicoli…</div><div class="ok">Accesso consentito</div><div class="sk">Tocca o premi un tasto per entrare</div></div></div>'
       "<script>(function(){var b=document.body,o=document.getElementById('acc'),v=false;try{v=localStorage.getItem('cronache-accesso')==='1'}catch(e){}"
       "if(v)o.classList.add('breve');else{try{localStorage.setItem('cronache-accesso','1')}catch(e){}}b.classList.add('acc-on')})()</script><!--<ACC-->")
i = s.index('<body>') + len('<body>')
s = s[:i] + acc + s[i:]

# 2. carte solo quando servono
o = "const drawMaps=()=>document.querySelectorAll('svg[data-map]').forEach(drawMap);"
if o in s:
    s = s.replace(o, "const MIO=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.target.dataset.st){delete e.target.dataset.st;drawMap(e.target)}}),{rootMargin:'400px'});"
                     "const drawMaps=()=>document.querySelectorAll('svg[data-map]').forEach(v=>{const w=v.closest('.view');if(w?w.classList.contains('on'):v.getClientRects().length>0){delete v.dataset.st;drawMap(v)}else{v.dataset.st=1;MIO.observe(v)}});", 1)
o = "const anim=(h,from)=>{if(RM)return;const sv=document.querySelector(`#v-${CSS.escape(h)} svg[data-map]`);"
if o in s:
    s = s.replace(o, o + "if(sv&&sv.dataset.st){delete sv.dataset.st;drawMap(sv)}", 1)

# 2b. l'aspetto delle carte (colori saturi, filo scuro) si applica anche a quelle disegnate dopo, e dopo il cambio Legends
o = "const run=()=>{document.querySelectorAll('svg').forEach(s=>{try{proc(s)}catch(e){}});leg()};"
if o in s and 'window.__cf=' not in s:
    s = s.replace(o, o + "window.__cf=v=>{if(v.querySelector('path[stroke=\"#020a12\"]'))return;delete v.dataset.cf;try{proc(v)}catch(e){}leg()};", 1)
s = s.replace("drawMap(e.target)}}),{rootMargin:'400px'});", "drawMap(e.target);window.__cf&&window.__cf(e.target)}}),{rootMargin:'400px'});", 1)
s = s.replace("{delete v.dataset.st;drawMap(v)}else{v.dataset.st=1;MIO.observe(v)}", "{delete v.dataset.st;drawMap(v);window.__cf&&window.__cf(v)}else{v.dataset.st=1;MIO.observe(v)}", 1)
s = s.replace("if(sv&&sv.dataset.st){delete sv.dataset.st;drawMap(sv)}", "if(sv&&sv.dataset.st){delete sv.dataset.st;drawMap(sv);window.__cf&&window.__cf(sv)}", 1)

# 3. indici precalcolati
N0 = "const nomi={};Object.entries(NOTE)"
if N0 in s:
    a = s.index(N0); a_end = s.index('\n', a)
    b = s.index("(()=>{const STOP=", a_end); b_end = s.index("$('#nomi').innerHTML=", b)
    L0 = "const luoghi={};document.querySelectorAll('.body[data-ch] a.pl')"
    c = s.index(L0, b_end); c_end = s.index('\n', c)
    d = s.index("(()=>{Object.keys(luoghi).forEach(k=>luoghi[k]=[]);", c_end); d_end = s.index("$('#luoghi').innerHTML=", d)
    hook = s[:d_end] + "window.__IX={nomi,luoghi};" + s[d_end:]
    tmp = os.path.join(os.path.dirname(os.path.abspath(p)), '.ix_tmp.html')
    open(tmp, 'w').write(hook)
    from playwright.async_api import async_playwright
    async def grab():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(); pg = await br.new_page()
            await pg.goto('file://' + tmp, wait_until='load', timeout=300000)
            r = await pg.evaluate("JSON.stringify(window.__IX)")
            await br.close(); return r
    IX = json.loads(asyncio.run(grab()))
    os.remove(tmp)
    J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s = (s[:a] + "/* indici calcolati in costruzione (avvio_post.py) */const nomi=" + J(IX['nomi']) + ";" + s[a_end:b] + s[b_end:c]
         + "const luoghi=" + J(IX['luoghi']) + ";" + s[c_end:d] + s[d_end:])
    print('indici', len(IX['nomi']), len(IX['luoghi']))
open(p, 'w').write(s)
print('avvio ok')
