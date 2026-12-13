# Eventi politici e territoriali (Legends che non contraddicono il canon, più un fatto canon sul Settore Corporativo). 13 dicembre 2026
# (capitolo, testo dopo cui inserire [None = fine], legends?, testo, fonti)
P3=[
('caduta-kamino-perduta',None,True,"Secondo le fonti Legends, Kamino non fu l'unico mondo che l'Impero colpì nei suoi primi mesi. I Caamasi, un popolo pacifico e fedele alla Repubblica, erano per Palpatine una minaccia. Agenti bothan disattivarono gli scudi del pianeta e gli incrociatori imperiali bombardarono Caamas finché i suoi incendi non bruciarono per anni. Ne sopravvissero solo poche centinaia, rifugiati su Alderaan e su altri mondi, mentre la propaganda dava la colpa a una vecchia bomba separatista.",
  [('Caamas Firestorm','Caamas_Firestorm')]),
('impero-maschera','dietro il volto di una politica accomodante',True,"Secondo le fonti Legends, in quel primo anno il nuovo regime si diede anche una struttura. Nacque una classe permanente di moff e governatori regionali che amministravano i settori per conto di Coruscant. Il ministro delle finanze Gahg confiscò i beni di molti mondi ex separatisti, mentre alcuni prigionieri della Confederazione furono graziati per riconciliare l'Orlo Esterno con il nuovo ordine. L'Ammasso di Tion, che in guerra era stato un centro del separatismo, fu diviso in tre settori: l'Egemonia di Tion, il Mandato Cronese e il nuovo Allied Tion.",
  [('Galactic Empire (Legends)','Galactic_Empire/Legends'),('Tion Cluster (Legends)','Tion_Cluster/Legends')]),
('impero-maschera','dietro il volto di una politica accomodante',True,"Non tutta la galassia fu governata allo stesso modo. Lo Spazio Bothan conservò lo status di regione alleata che aveva sotto la Repubblica e diventò uno stato cliente, sorvegliato da vicino. Nel settore di Tapani le casate nobiliari si accordarono con Palpatine per mantenere la loro autonomia, come ai tempi della Repubblica. All\'Egemonia di Tion, ridotta dopo che l\'Impero ne aveva staccato i settori di Allied Tion, Indrexu e Keldrath, fu concessa un\'indipendenza solo nominale, vissuta come un\'umiliazione. Nei settori di Senex e Juvex l\'Impero mantenne una presenza simbolica e lasciò il potere alle antiche casate nobiliari, che vivevano anche del commercio di schiavi. La Centralità si alleò con l'Impero restando di fatto indipendente: Palpatine la riteneva poco importante e ne lasciò il controllo allo stregone di Tund Rokur Gepta, limitandosi ad aprire un'ambasciata e a mandarvi una flotta di navi antiquate.",
  [('Bothan sector','Bothan_sector'),('Tapani sector (Legends)','Tapani_sector/Legends'),('Centrality (Legends)','Centrality/Legends')]),
('impero-stardust','Salient',False,"Il Settore Corporativo seguì una strada diversa. Durante la guerra aveva sostenuto la Confederazione, ma Palpatine scelse di non annetterlo: l'Autorità del Settore Corporativo mantenne il controllo del suo territorio, commerciava con l'Impero e poté allargarsi fino a decine di migliaia di sistemi. Quando i suoi mondi cominciarono a unirsi in un'entità sempre più compatta, l'Impero rispose occupando Salient, un sistema al suo confine.",
  [('Corporate Sector Authority','Corporate_Sector_Authority')]),
]
MARK3='data-imp3="1"'
import re
def lnk(t,u): return f'<a href="https://starwars.fandom.com/wiki/{u}" target="_blank" rel="noopener">{t}</a>'
def patch_index3(s):
    done=set()
    for idx,(ch,anchor,lg,txt,src) in enumerate(P3):
        a=s.find(f'id="v-{ch}"'); b=s.find('<section class="view"',a+10); sec=s[a:b]
        if txt[:60] in sec: continue
        lim=sec.find('<p class="src">'); bs=sec.find('class="body"')
        if anchor:
            k=sec.find(anchor,bs); assert 0<k<lim,(ch,anchor); e=sec.index('</p>',k)+4
            # dopo eventuali paragrafi già inseriti nello stesso punto
            while sec[e:].lstrip().startswith(f'<p class="lgonly lgp" {MARK3}') or sec[e:].lstrip().startswith(f'<p {MARK3}'):
                e=sec.index('</p>',e+5)+4
        else:
            body=[m for m in re.finditer(r'<p(?: [^>]*)?>.*?</p>',sec,re.S) if m.start()>bs and m.start()<lim]; e=body[-1].end()
        para=f'<p class="lgonly lgp" {MARK3}>{txt}</p>' if lg else f'<p {MARK3}>{txt}</p>'
        sec=sec[:e]+'\n      '+para+sec[e:]
        links=', '.join(lnk(t,u) for t,u in src)
        if lg:
            if 'lgsrc lgonly' in sec:
                sec=re.sub(r'(<div class="lgsrc lgonly">.*?Wookieepedia \(Legends\): )(.*?)( \(CC BY-SA 3\.0\))',lambda m:m.group(1)+m.group(2)+', '+links+m.group(3),sec,count=1,flags=re.S)
            else:
                k=sec.rfind('<div class="pager">'); k=sec.rfind('</div>',0,k)
                sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+links+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
        else:
            i=sec.find('<p class="src">'); j=sec.find('</p>',i); seg=sec[i:j]; c=seg.rfind(' (CC BY-SA')
            sec=sec[:i]+seg[:c]+', '+links+seg[c:]+sec[j:]
        s=s[:a]+sec+s[b:]
    return s
