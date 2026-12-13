# Paragrafi sull'espansione dell'Impero (canon e Legends), 12 dicembre 2026. Parole nostre, fonti Wookieepedia.
P2=[
('caduta-cloni-difettosi',6,False,"Intanto l'Impero raccoglieva l'eredità della guerra. Con i capi morti su Mustafar e i droidi spenti, i mondi della Confederazione si arresero uno dopo l'altro e passarono sotto il nuovo regime. Mandalore, dove l'assedio aveva chiuso il conflitto, fu occupata e affidata a Gar Saxon, un mandaloriano fedele all'Impero. Restarono fuori dal controllo imperiale solo i gruppi di irriducibili separatisti fuggiti verso le regioni più remote dell'Orlo.",
  [('Separatist holdouts','Separatist_holdouts'),('Gar Saxon','Gar_Saxon')]),
('impero-corellia',None,True,"Secondo le fonti Legends, nello stesso anno cadde anche Tervissis. Era una roccaforte separatista che non aveva mai accettato il Nuovo Ordine: l'Impero la attaccava da cinque anni, dall'inizio della campagna di Listehol, e solo allora riuscì a conquistarla.",
  [('Tervissis','Tervissis')]),
('impero-kessel',1,False,"Quella guerra era la campagna di Mimban. L'Impero aveva invaso il pianeta paludoso per impadronirsi delle sue risorse e mettervi un governo fedele. La 224ª Divisione corazzata imperiale combatteva in trincea contro l'Esercito di liberazione mimbanese, cioè contro gli stessi Mimbanesi che durante le Guerre dei Cloni avevano combattuto al fianco della Repubblica.",
  [('Mimban campaign','Mimban_campaign')]),
('impero-anni-lunghi',5,True,"Secondo le fonti Legends, in quegli anni l'Impero crebbe anche senza combattere. Nell'Enclave Gree il pianeta Asation fu annesso con trattative condotte da un console generale imperiale. L'Impero aprì un consolato a Satikan, la città più grande del pianeta, ma non vi mandò né un governatore né una guarnigione.",
  [('Annexation of Asation','Annexation_of_Asation')]),
]
MARK2='data-imp="1"'
import re
def lnk(t,u): return f'<a href="https://starwars.fandom.com/wiki/{u}" target="_blank" rel="noopener">{t}</a>'
def patch_index2(s):
    for ch,after,lg,txt,src in P2:
        a=s.find(f'id="v-{ch}"'); b=s.find('<section class="view"',a+10); sec=s[a:b]
        if MARK2 in sec: continue
        bs=sec.find('class="body"')
        lim=sec.find('<p class="src">')
        body=[m for m in re.finditer(r'<p(?: [^>]*)?>.*?</p>',sec,re.S) if m.start()>bs and (lim<0 or m.start()<lim) and 'class="pres"' not in m.group(0)]
        tgt=body[after] if after is not None else body[-1]
        cls='lgonly lgp ' if lg else ''
        para=f'<p class="{cls.strip()}" {MARK2}>{txt}</p>' if lg else f'<p {MARK2}>{txt}</p>'
        sec=sec[:tgt.end()]+'\n      '+para+sec[tgt.end():]
        links=', '.join(lnk(t,u) for t,u in src)
        if lg:
            if 'lgsrc lgonly' in sec:
                sec=re.sub(r'(<div class="lgsrc lgonly">.*?Wookieepedia \(Legends\): )(.*?)( \(CC BY-SA 3\.0\))',lambda m:m.group(1)+m.group(2)+', '+links+m.group(3),sec,count=1,flags=re.S)
            else:
                k=sec.rfind('<div class="pager">'); k=sec.rfind('</div>',0,k)
                sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+links+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
        else:
            i=sec.find('<p class="src">'); j=sec.find('</p>',i); seg=sec[i:j]; c=seg.rfind(' (CC BY-SA')
            seg=seg[:c]+', '+links+seg[c:]; sec=sec[:i]+seg+sec[j:]
        s=s[:a]+sec+s[b:]
    return s
