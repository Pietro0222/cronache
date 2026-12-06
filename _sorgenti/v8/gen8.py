# Genera i capitoli del Volume VIII (Il Nuovo Ordine Jedi) in v8/cap
import json, os
D = '/home/claude/build/v8/cap/'
C = '#E7D9A6'
CH = []

EXTRA={}
def cap(slug, title, part, pres, data, luogo, datalink, src, notes, c, pts, body, lv=6, ar=""):
    notes=dict(notes); notes.update(EXTRA.get(slug,{}))
    m = "{c:'%s',col:'%s',pts:[%s],lab:{},lv:%d,ar:[%s]}" % (c, C, ','.join(repr(p) for p in pts), lv, ar)
    meta = dict(title=title, part=part, pres=pres, data=data, luogo=luogo, datalink=datalink, src=src, notes=notes, map=m)
    open(D + slug + '.html', 'w').write('<!--json\n' + json.dumps(meta, ensure_ascii=False) + '\n-->\n' + body.strip('\n') + '\n')
    CH.append((part, slug))

EXTRA={}

def pl(k, t=None): return f'<a class="pl" data-p="{k}">{t or k.capitalize()}</a>'
def nm(k, t): return f'<span class="nm" data-n="{k}">{t}</span>'
def dt(t): return f'<span class="dt">{t}</span>'




cap('jedi-dopo-exegol', 'Dopo Exegol', 'I',
 "La guerra è finita, ma non i suoi strascichi. I resti del Primo Ordine nascondono ancora bambini addestrati per combattere, e due ex assaltatori, Finn e Jannah, partono per scoprire chi li ha mandati. Rey, ultima erede dei Jedi, comincia il suo cammino da maestra.",
 '35 ABY', 'Ajan Kloss, Bespin, Epo', 'TL#un-elogio-per-snap-336',
 [['The Last Order', 'The_Last_Order'], ['Finn', 'Finn'], ['Jannah', 'Jannah'], ['Rey Skywalker', 'Rey_Skywalker'], ['Citizens\' Fleet', 'Citizens%27_Fleet']],
 {'flotta': ['Flotta dei Cittadini', 'Le migliaia di navi civili che risposero alla chiamata della Resistenza per la battaglia di Exegol.'],
  'finn': ['Finn', 'Ex assaltatore del Primo Ordine, generale della Resistenza.'],
  'jannah': ['Jannah', 'Ex assaltatrice della Compagnia 77, passata alla Resistenza.'],
  'ansett': ['isola di Ansett', 'Teatro di una battaglia in cui la Compagnia 77 si ammutinò al Primo Ordine.'],
  'gohl': ['Gohl', 'Maggiore del Primo Ordine.'],
  'chond': ['Gammit Chond', 'Artista e cartografo ithoriano.'],
  'graf': ['Archivio Graf', 'Una raccolta di documenti storici sulla galassia, curata e pubblicata molti anni dopo la guerra.']},
 'exegol', ['exegol', 'bespin', 'kijimi', 'epo', 'ajan-kloss'],
 body=f'''
    <h2>La galassia libera</h2>
    <p class="first">Le notizie delle rivolte arrivarono ad Ajan Kloss per giorni dopo la battaglia di Exegol, nel {dt('35 ABY')}. L'esempio della {nm('flotta','Flotta dei Cittadini')}, quattordicimila navi guidate da Lando Calrissian, aveva acceso la galassia: su molti mondi, come {pl('bespin')}, gli abitanti cacciarono le guarnigioni del Primo Ordine. Fra i combattenti di Exegol c'era stata anche Zorii Bliss, fuggita da {pl('kijimi')} prima della sua distruzione con un vecchio Ala-Y comprato per lasciare il pianeta.</p>
    <p>In quei giorni Finn e Poe si chiesero se Palpatine potesse tornare ancora una volta. Conclusero che, se mai fosse successo, non sarebbe stato presto.</p>

    <h2>L'ultimo ordine</h2>
    <p>Il Primo Ordine però non era sparito del tutto. Nei mesi successivi la Resistenza cercava sopravvissuti e profughi in tutta la galassia, e un giorno arrivò ad Ajan Kloss una navetta piena di bambini spaventati, vestiti con le uniformi del Primo Ordine. Erano reclute, rapite per diventare assaltatori, come lo erano stati {nm('finn','Finn')} e {nm('jannah','Jannah')}. I due decisero di scoprire da dove venisse la navetta e di trovare l'ufficiale del Primo Ordine che aveva fatto rapire i bambini, prima che potesse metterne in pericolo altri.</p>
    <p>Il viaggio li costrinse a fare i conti con il proprio passato. I dubbi di Finn erano cominciati prima di Jakku, quando faceva da guardia del corpo al maggiore {nm('gohl','Gohl')}; Jannah aveva deciso di disertare dopo quello che era successo sull'{nm('ansett','isola di Ansett')}, nel sistema di {pl('epo')}. Entrambi erano stati addestrati a credere che la Repubblica fosse corrotta e che solo il Primo Ordine potesse riportare la legge nella galassia; ora dovevano liberare altri ragazzi da quella stessa menzogna. Come si sia conclusa la loro caccia, gli archivi non lo dicono ancora.</p>

    <h2>L'erede dei Jedi</h2>
    <p>Rey, che aveva preso il nome di Skywalker, raccontò la sua versione della battaglia di Exegol per gli archivi della Resistenza e registrò un olocron in cui ripensava al suo cammino e a quello che sarebbe venuto. Con la fine dei Sith cominciava un'epoca nuova, i cui contorni nessuno sembrava ancora conoscere. Le fonti la ricordano come maestra Jedi: dopo Luke, era lei a portare l'eredità dell'Ordine.</p>

    <h2>Le fonti</h2>
    <p>La memoria di quegli anni non andò perduta. Un artista, forse l'ithoriano {nm('chond','Gammit Chond')}, ritrasse Rey, Finn e molti altri protagonisti della guerra in una serie di tavole illustrate dei pianeti, con il racconto delle loro imprese. Molto tempo dopo, quelle tavole furono restaurate e pubblicate dall'{nm('graf','Archivio Graf')}: una delle fonti con cui, ancora oggi, si ricostruisce la storia della galassia.</p>
''')
