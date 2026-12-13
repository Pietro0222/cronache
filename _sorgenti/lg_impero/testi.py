# Paragrafi Legends sulla conquista imperiale (Pietro, 12 dicembre 2026). Parole nostre, fonte Wookieepedia Legends.
P={
'caduta-nuovo-ordine':(0,'Secondo le fonti Legends, la fine della Confederazione non riportò subito l\'ordine dappertutto. Le forze separatiste sconfitte a Muunilinst e Mygeeto attraversarono il Vuoto di Chopani e trovarono rifugio nel settore di Ciutric, fra pirati e schiavisti thalassiani. Altre, dopo la caduta di Bomis Koori IV negli ultimi giorni di guerra, fuggirono lungo la Corellian Trade Spine fino alle Regioni Occidentali, una zona senza legge piena di basi pirata e covi di schiavisti. Sulla carta quei mondi appartenevano al nuovo Impero, ma per il momento nessuno li controllava.',
  [('Reconquest of the Rim','Reconquest_of_the_Rim')]),
'caduta-signore-oscuro':(None,'Mentre Vader cercava la sua spada, secondo le fonti Legends le forze imperiali avevano già cominciato quella che sarebbe stata ricordata come la Riconquista dell\'Orlo. Nel settore di Ciutric il generale Hurst Romodi sconfisse i resti confederati a Vinsoth, Bimmiel e Binquaros e chiuse la campagna con l\'assalto a Vardoss IV. Nella vecchia Fonderia della Confederazione l\'Impero assediò Sy Myrth e combatté a Metalorn, Diado e Trasemene, poi tolse agli Hutt i Kreetan Narrows, con Kessel, Honoghr e Vaathkree. Lungo la Rotta dei Cinque Veli Marath Vooro fu sconfitto a Farstine e catturato nella Nebulosa Hook.',
  [('Reconquest of the Rim','Reconquest_of_the_Rim'),('Annexation of the northern Hutt territories','Annexation_of_the_northern_Hutt_territories')]),
'impero-spazio-selvaggio':(None,'Secondo le fonti Legends, la Riconquista dell\'Orlo durò altri due anni. Nel 18 BBY le forze imperiali sconfissero i pirati sikurdiani a Sagma, pacificarono Sikurd e scesero lungo la Rotta di Listehol fino a isolare Zygerria. Nell\'Orlo Intermedio Aqualish e Harch avevano preso Nooli e Galboron e premevano sullo spazio bothan, finché Par Lankin non li sconfisse a Galboron. Nel 17 BBY venne l\'operazione più grande, quella delle Regioni Occidentali. Partendo da Eriadu, l\'Impero combatté a Kelrodo-Ai, Pendaxa, Ord Vaug, Halm, Ichtor, nella Nebulosa Feather, a Fanha, Tosste e Ogoth Tiir, e si riprese le terre che la Repubblica aveva perso alla fine della guerra. A Bryndar Holt fu ucciso e Romodi rimase ferito.',
  [('Reconquest of the Rim','Reconquest_of_the_Rim'),('Western Reaches Operation','Western_Reaches_Operation')]),
}
MARK='data-lgimp="1"'
import re
def lnk(t,u): return f'<a href="https://starwars.fandom.com/wiki/{u}" target="_blank" rel="noopener">{t}</a>'
def patch_index(s):
    for ch,(after,txt,src) in P.items():
        a=s.find(f'id="v-{ch}"'); b=s.find('<section class="view"',a+10)
        sec=s[a:b]
        if MARK in sec: continue
        para=f'<p class="lgonly lgp" {MARK}>{txt}</p>'
        body_end=sec.find('<p class="src">') if '<p class="src">' in sec else None
        ps=[m for m in re.finditer(r'<p(?: [^>]*)?>.*?</p>',sec,re.S) if 'class="src"' not in m.group(0) and m.start()<(sec.find('class="srcs"') if 'class="srcs"' in sec else len(sec))]
        ps=[m for m in ps if 'class="pres"' not in m.group(0)]
        # paragrafi del corpo: quelli dentro .body
        bs=sec.find('class="body"'); be=sec.find('</div>',bs) if False else None
        body=[m for m in ps if m.start()>bs]
        tgt=body[after] if after is not None else None
        if tgt is None:
            # ultimo paragrafo del corpo prima delle fonti
            lim=sec.find('<div class="srcs"') if '<div class="srcs"' in sec else sec.find('<h3>Fonti')
            body=[m for m in body if lim<0 or m.start()<lim]; tgt=body[-1]
        sec=sec[:tgt.end()]+'\n      '+para+sec[tgt.end():]
        # riquadro fonte Legends
        links=', '.join(lnk(t,u) for t,u in src)
        if 'lgsrc lgonly' in sec:
            sec=re.sub(r'(<div class="lgsrc lgonly">.*?Wookieepedia \(Legends\): )(.*?)( \(CC BY-SA 3\.0\))',lambda m:m.group(1)+m.group(2)+', '+links+m.group(3),sec,count=1,flags=re.S)
        else:
            k=sec.rfind('<div class="pager">'); k=sec.rfind('</div>',0,k)
            sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+links+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
        s=s[:a]+sec+s[b:]
    return s
