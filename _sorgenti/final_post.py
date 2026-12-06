# Revisione finale di tutto il sito (6/12/2026): correzioni applicate al libro costruito
import json,re
P='/home/claude/cronache/index.html'
s=open(P).read()
MISS=[]
def rep(a,b,n=1):
    global s
    if a not in s: MISS.append(a[:70]); return
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def wget():
    a=s.index('const WATCH={'); b=s.index('\n};',a); return a,b
def wedit(slug,add=(),drop=(),after=None):
    global s
    a,b=wget(); wb=s[a:b]
    m=re.search(r"\n '%s':(\[[^\n]*\]),?"%re.escape(slug),wb)
    cur=json.loads(m.group(1)) if m else []
    cur=[x for x in cur if x[1] not in drop and x[0] not in drop]
    for x in add:
        if not any(y[1]==x[1] for y in cur): cur.append(list(x))
    line=f"\n '{slug}':"+json.dumps(cur,ensure_ascii=False)+','
    if m: wb=wb[:m.start()]+line+wb[m.end():]
    else: wb=wb.replace('const WATCH={','const WATCH={'+line,1)
    s=s[:a]+wb+s[b:]
def wmove(src,dst,title):
    a,b=wget(); m=re.search(r"\n '%s':(\[[^\n]*\])"%re.escape(src),s[a:b]); cur=json.loads(m.group(1))
    it=[x for x in cur if x[1]==title]
    if it: wedit(src,drop=[title]); wedit(dst,add=it)
    else: MISS.append('watch '+src+' '+title)

# ---------------- Volume II
rep('''    <p>Nel <span class="dt">102 BBY</span>, sul pianeta <a class="pl" data-p="serenno">Serenno</a>, nacque il secondo figlio del conte Gora e della contessa Anya, che lo chiamarono <span class="nm" data-n="dooku">Dooku</span>. Il bambino mostrò subito una forte sensibilità alla Forza, e il padre, che detestava chi la possedeva, chiese ai Jedi di portarlo via; poi, senza aspettarli, lo abbandonò nudo e senza nome ai margini della foresta. Un cercatore dell'Ordine lo trovò prima che morisse di freddo o fosse divorato dai lupi e lo portò al Tempio di Coruscant.</p>
    <p>Nello stesso anno, sul mondo di <a class="pl" data-p="minashee">Minashee</a>, nei Mondi Cassandrani, nacque il figlio di un pescatore, <span class="nm" data-n="sifo">Sifo-Dyas</span>, che il maestro Cherff Maota portò anch'egli al Tempio. I due bambini crebbero nello stesso clan di giovanissimi, sotto la guida del maestro Tera Sinube, e divennero amici inseparabili. L'anno dopo, a Serenno, nacque la sorella di Dooku, Jenza, che il fratello avrebbe conosciuto soltanto da ragazzo.</p>
''','''    <p>Nel <span class="dt">102 BBY</span> nacquero, su <a class="pl" data-p="serenno">Serenno</a> e su <a class="pl" data-p="minashee">Minashee</a>, due bambini sensibili alla Forza che i Jedi portarono al Tempio di Coruscant: <span class="nm" data-n="dooku">Dooku</span> e <span class="nm" data-n="sifo">Sifo-Dyas</span>. La loro storia apre il volume seguente.</p>
''')
rep('Era invece diventato un Sith, allievo del Signore Oscuro <span class="nm" data-n="plagueis">Darth Plagueis</span>, che conosceva il pianeta dove l\'apostata si era fatto un rifugio e vi si aggirava nell\'ombra.','Si era invece votato al lato oscuro, e viveva come un Sith. Alcuni indizi fanno pensare che sul pianeta dove si era fatto un rifugio si aggirasse, nell\'ombra, anche il Signore Oscuro <span class="nm" data-n="plagueis">Darth Plagueis</span>, ma che fra i due ci fosse un legame nessuna fonte lo dice.')
rep("Reath Silas ritrovò Dez Rydan, che da tempo non dava più notizie di sé, e quando","Dez Rydan, che durante la prima esplorazione della stazione era scomparso e tutti credevano morto, fu ritrovato vivo da Reath Silas oltre il pozzo, sul mondo dei Drengir; quando")
rep("e i Jedi incontrarono per la prima volta i suoi abitanti, i Banchiiani, un popolo simile agli uccelli.","per la nuova colonia che i coloni avrebbero fondato fra i Banchiiani, un popolo simile agli uccelli.")
rep("mandò Dobbs a cercare le altre due verghe che, insieme a quella delle Stagioni, formavano un unico oggetto. Una di esse, la Verga dell'Alba,","mandò Dobbs a cercare la verga gemella dello Scettro delle Stagioni, la Verga dell'Alba, che unita a esso dava un controllo più forte sulla creatura. La Verga dell'Alba")
rep("Vernestra Rwoh, tormentata dagli incubi, scelse la via dei Wayseeker e lasciò che la Forza la guidasse fino a un mondo remoto","La Forza guidò Vernestra Rwoh, tormentata dagli incubi, fino a un mondo remoto")
rep(" Gli Hutt approfittarono della crisi per allargare il loro dominio nello spazio della Repubblica, e due giovani enami,"," Due giovani enami,")
rep('<p class="lgonly lgp">Non tutti i mondi, del resto, si erano trovati bene nella Repubblica.','<p class="lgonly lgp">Facendo un passo indietro di qualche secolo, si vede che non tutti i mondi si erano trovati bene nella Repubblica.')
rep("che aveva incontrato la Madre a Jedha e ne aveva riconosciuto la sorella,","che aveva incontrato la Madre a Jedha e aveva riconosciuto in lei la propria sorella,")
rep("Ma i Nihil, in un modo che i Jedi non riuscirono mai a spiegarsi, lo trovarono e lo invasero. I difensori, guidati da Gera e dal maestro del Consiglio Oppo Rancisis, resistettero a lungo, ma il Consiglio decise di abbandonare il pianeta e di distruggere gli strumenti che permettevano di raggiungerlo. Gera non lo perdonò mai: anni dopo avrebbe tradito l\'Ordine.","Ma i Nihil minacciavano Koboh e i suoi abitanti, e il Consiglio, per paura che arrivassero anche a Tanalorr, decise di tenere il pianeta nascosto e di distruggere gli strumenti che permettevano di raggiungerlo, invece di mandare aiuto. Gera non lo perdonò: si rivoltò contro l\'Ordine e scivolò nel lato oscuro.")
wedit('alta-frontiera',add=[["l-alta-repubblica-convergenza-29","L'Alta Repubblica – Convergenza","romanzo"],["l-alta-repubblica-fuori-dalle-ombre-14","L'Alta Repubblica – Fuori dalle ombre","romanzo"]])
wedit('alta-disastro',add=[["jedi-survivor-150","Jedi: Survivor","videogioco"]])
wmove('alta-disastro','alta-starlight-drengir',"L'Alta Repubblica – Nell'Oscurità")
wmove('alta-disastro','alta-starlight-drengir',"L'Alta Repubblica (2021) Vol. 1 - Non c'è paura")
wedit('alta-fiera',drop=["L'Alta Repubblica – Smuovi Tempesta","L'Alta Repubblica – Fuori dalle ombre"])
wedit('alta-frontiera-guerra',add=[["l-alta-repubblica-smuovi-tempesta-15","L'Alta Repubblica – Smuovi Tempesta","audiodramma"]])
wedit('alta-predoni',drop=["Tempest Runner"],add=[["l-alta-repubblica-smuovi-tempesta-15","L'Alta Repubblica – Smuovi Tempesta","audiodramma"]])
wedit('alta-piaga',add=[["l-alta-repubblica-le-prove-dei-jedi-62","L'Alta Repubblica – Le Prove dei Jedi","romanzo"]])

# ---------------- Volume III
rep(" Yoda stesso, pochi giorni dopo Geonosis, ammise che il lato oscuro aveva steso un'ombra sul futuro e che nessuno riusciva più a vedere chiaramente.</p>","</p>")
rep("<p>Anakin e Padmé, sposati in segreto sulle rive dei laghi di Naboo, si vedevano di rado. Lei combatteva la sua guerra nel Senato, lui sui campi di battaglia. Nessuno, tranne i due droidi presenti alle nozze e pochissime persone fidate, conosceva il loro segreto, e Anakin doveva nasconderlo anche a Obi-Wan.","<p>Da allora i due si videro di rado: lei combatteva la sua guerra nel Senato, lui sui campi di battaglia, e Anakin doveva nascondere il matrimonio anche a Obi-Wan.")
rep("I sopravvissuti, Yoda e Kenobi in testa, scelsero l'esilio: il primo su <a class=\"pl\" data-p=\"dagobah\">Dagobah</a>, il secondo su <a class=\"pl\" data-p=\"tatooine\">Tatooine</a>. Altri, come Caleb Dume, Cal Kestis e Ahsoka Tano, rinunciarono al proprio nome o al proprio passato per sopravvivere.","I pochi sopravvissuti dovettero nascondersi, e molti rinunciarono al proprio nome o al proprio passato per sopravvivere.")
rep('''<p>Nel sistema di <a class="pl" data-p="bracca">Bracca</a>, il maestro <span class="nm" data-n="jaro">Jaro Tapal</span> era stato ucciso dai cloni a bordo di un incrociatore Jedi, che aveva sabotato prima di morire. Il suo padawan, Cal Kestis, fuggì con una capsula di salvataggio e atterrò sul pianeta, un enorme cantiere di demolizione di navi. Lì trovò lavoro fra i rottamai, tenendo nascosta la spada laser e il proprio passato.</p>
    <p>Altri fuggirono più lontano. Yoda sparì su Dagobah, Obi-Wan su Tatooine. Il piccolo Grogu, portato via dal Tempio dal maestro Kelleran Beq, lasciò Coruscant a bordo di una nave fornita da alcune guardie di Naboo, che rimasero indietro a coprirne la fuga.</p>''','''<p>Cal Kestis, il padawan sopravvissuto su <a class="pl" data-p="bracca">Bracca</a>, rimase sul pianeta, un enorme cantiere di demolizione di navi, e trovò lavoro fra i rottamai, tenendo nascosta la spada laser e il proprio passato.</p>
    <p>Altri fuggirono più lontano. Yoda sparì su <a class="pl" data-p="dagobah">Dagobah</a>, Obi-Wan su <a class="pl" data-p="tatooine">Tatooine</a>. Il piccolo Grogu lasciò Coruscant con Kelleran Beq a bordo di una nave fornita da alcune guardie di Naboo, che rimasero indietro a coprirne la fuga.</p>''')
rep(" La Kuat Drive Yards si era schierata con il nuovo Cancelliere dopo la conferenza di Eriadu.</p>","</p>")
rep("il tradimento di qualche anno prima, quando aveva consegnato","il tradimento dell'anno prima, quando aveva consegnato")
rep(" Durante quella missione il Gran Maestro ebbe una visione oscura sul destino di uno dei tre cloni, di cui non poté capire il senso.</p>","</p>")
rep("ordinato dieci anni prima dal maestro Sifo-Dyas, morto da tempo, e gli presentò","ordinato dieci anni prima dal maestro Sifo-Dyas, che Obi-Wan sapeva morto da quasi altrettanto tempo, e gli presentò")
rep("Alla fine Sidious uccise il suo maestro: secondo la Regola dei Due solo due Sith potevano esistere insieme, e lui voleva un apprendista suo.</p>","Prima della crisi di Naboo Sidious uccise il suo maestro: secondo la Regola dei Due i Sith potevano essere soltanto due, un maestro e un apprendista, e Sidious si era intanto cercato un allievo suo.</p>")
rep("Poco dopo l'invasione di Naboo Dooku organizzò una gara fra cacciatori di taglie, e la vinse <span class=\"nm\" data-n=\"jango\">Jango Fett</span>,","Poco dopo l'invasione di Naboo Dooku scelse come modello <span class=\"nm\" data-n=\"jango\">Jango Fett</span>, un cacciatore di taglie,")
rep("Jango accettò in cambio di venti milioni di crediti e di un clone","Jango accettò in cambio di un ricco compenso e di un clone")
rep("<p>Intanto i Jedi localizzarono Grievous su <a class=\"pl\" data-p=\"utapau\">Utapau</a>, un mondo di voragini dell'Orlo Esterno, dove il Consiglio separatista si era rifugiato.","<p>Grievous e il Consiglio separatista si erano rifugiati su <a class=\"pl\" data-p=\"utapau\">Utapau</a>, un mondo di voragini dell'Orlo Esterno, ma i Jedi non sapevano ancora dove fossero.")
rep("Palpatine giocò sulla rabbia di Anakin e sui suoi dubbi verso i Jedi. Gli fece notare","Palpatine rivelò ad Anakin che l'intelligence dei cloni aveva localizzato Grievous su Utapau; poi giocò sulla sua rabbia e sui suoi dubbi verso i Jedi. Gli fece notare")
rep("fu portato via da Bail Organa. Poi Yoda mandò Obi-Wan ad affrontare il suo antico allievo.","fu portato via da Bail Organa. Obi-Wan era già partito per affrontare il suo antico allievo: Yoda glielo aveva chiesto al Tempio, prima di andare incontro a Sidious.")
rep("Due Jedi cercarono di fermarlo: il maestro <span class=\"nm\" data-n=\"roron\">Roron Corobb</span> fu ucciso e la maestra <span class=\"nm\" data-n=\"shaak\">Shaak Ti</span> fu tramortita.","Le guardie e i Jedi di scorta non riuscirono a fermarlo.")
rep("e la più anziana Mina Bonteri, che","e la più anziana <span class=\"nm\" data-n=\"bonteri\">Mina Bonteri</span>, che")
rep("Rush Clovis di Scipio,","<span class=\"nm\" data-n=\"clovis\">Rush Clovis</span> di Scipio,")
wedit('ordine-66',drop=["Tales of the Jedi – La Pratica Rende Perfetti"])
wedit('caduta-ritorno-maul',drop=["L'Apprendista del Lato Oscuro"])
wedit('caduta-onderon',drop=["L'Apprendista del Lato Oscuro"])
wedit('caduta-allieva',add=[["","The Clone Wars – Stagione 3","animazione"]])
wedit('caduta-maestro-apprendista',add=[["jedi-fallen-order-il-tempio-oscuro-143","Jedi: Fallen Order – Il Tempio Oscuro","fumetto"]])
def addmap(slug,entry):
    global s
    a=s.index('const MAPS={')
    if "\n '%s':{c:"%slug in s[a:a+3000000]: return
    s=s.replace('const MAPS={','const MAPS={\n '+repr(slug)+':'+entry+',',1)
addmap('ordine-66',"{c:'coruscant',col:'#3B6FE0',pts:['coruscant','utapau','kashyyyk','felucia','mygeeto','saleucami','cato-neimoidia','kaller','bracca','ilum'],lab:{},lv:6,ar:['cw2r_cb930','cw2n','cw2x','cw2c','cw2h_dbe6c']}")

# ---------------- Volume IV
rep("Nel 3 BBY la cellula ebbe altri alleati: la principessa Leia Organa aiutò gli Spettri a rubare navi su Lothal; Kanan e Sabine","Nel 3 BBY la cellula ebbe altri alleati: Kanan e Sabine")
rep(", e Sabine finse perfino di rapire la principessa Leia per recuperare in segreto dei dati.",".")
rep("fu proclamata principessa ereditaria. Tarkin, intanto,","fu proclamata principessa ereditaria. Da allora aiutò di persona le cellule: portò agli Spettri, su Lothal, le navi che dovevano rubare, e a Garel City si lasciò perfino «rapire» da Sabine per consegnarle in segreto dei dati. Tarkin, intanto,")
wedit('impero-alderaan',add=[["star-wars-rebels-271","Star Wars Rebels, stagione 2","serie animata"],["","Forces of Destiny – Hasty Departure","corto animato"]])
rep('<p class="first">Su <a class="pl" data-p="mustafar">Mustafar</a> la fortezza di Darth Vader cambiava forma di continuo.','<p class="first">Per raccontare come finì la fortezza bisogna tornare indietro di qualche anno, al <span class="dt">18 BBY</span>, quando era appena cominciata. Su <a class="pl" data-p="mustafar">Mustafar</a> la fortezza di Darth Vader cambiava forma di continuo.')
rep('<p class="first">Cassian lavorava ormai per Luthen.','<p class="first">Mentre gli Spettri si univano alla cellula Phoenix, la storia di Andor tornava indietro di un anno, al <span class="dt">4 BBY</span>. Cassian lavorava ormai per Luthen.')
rep("la giovane accettò di imparare da lui le vie del lato oscuro, per vendicarsi.</p>","la giovane accettò di imparare da lui le vie del lato oscuro, per vendicarsi. Come sia finito quell'apprendistato, le fonti pubblicate finora non lo dicono.</p>")
rep("<span class=\"nm\" data-n=\"cinta\">Cinta Kaz</span> lo fece salire su un veicolo, e Tay non tornò più.","<span class=\"nm\" data-n=\"cinta\">Cinta Kaz</span>, per ordine di Luthen, lo fece salire su un veicolo, e Tay non tornò più.")
wedit('impero-mon-cala',add=[["tarkin-139","Tarkin","romanzo"]])
wedit('impero-atollon',add=[["thrawn-136","Thrawn","romanzo"]])
wedit('impero-gorse',add=[["thrawn-136","Thrawn","romanzo"]])
wmove('impero-sottomondo','impero-maschera','Rogue One – Saw Gerrera')

# ---------------- Volume V
rep("la squadra lasciò Jeosyn. Il gruppo di Saw Gerrera non esisteva più.</p>","la squadra lasciò Jeosyn. I Sognatori non esistevano più.</p>")
rep("mise fuori uso le capsule di salvataggio e attivò l'autodistruzione. Lobot riuscì a riattivare le capsule in tempo, ma lo sforzo sovraccaricò il suo impianto. Prima di spegnersi lasciò","mise fuori uso le capsule di salvataggio e attivò l'autodistruzione. Lobot riuscì a riattivare le capsule in tempo e la nave esplose alle loro spalle, ma lo sforzo sovraccaricò il suo impianto, che prese il controllo della sua mente e lo rese quasi muto. Prima di perdere sé stesso lasciò")
rep("sull'<i>Imperialis</i>, lo yacht personale dell'Imperatore, che era ormai nelle mani di Rax.","su una copia dell'<i>Imperialis</i>, lo yacht personale dell'Imperatore, custodita nell'osservatorio di Jakku.")
rep('''Shara aveva recuperato con Luke da un deposito imperiale.</p>
    ''','''Shara aveva recuperato con Luke da un deposito imperiale.</p>

    <h2>Cerberon</h2>
    <p>Dell'Alphabet Squadron facevano parte, oltre a Quell e a Tensent, i giovani piloti Wyl Lark e Chass na Chadic e Kairos, una pilota silenziosa dal volto sempre coperto. Mesi dopo la squadriglia ritrovò lo Shadow Wing nel sistema di Cerberon, intorno a un buco nero. Nei combattimenti Adan e Quell precipitarono su un planetoide instabile; vagarono per giorni, e Adan morì per le ferite infette. Quell, sopravvissuta, passò allo Shadow Wing e al suo nuovo comandante, Soran Keize.</p>
    ''')
rep("<p class=\"first\">Quell, che dopo la morte di Caern Adan si era consegnata all'Impero ma continuava di nascosto a lavorare per la Nuova Repubblica,","<p class=\"first\">Quell, che fra gli uomini di Keize lavorava ormai di nascosto per la Nuova Repubblica,")
rep("e lei e Kairos, una pilota dell'Alphabet Squadron, lo fermarono.","e lei e Kairos lo fermarono.")
wedit('ribellione-dopo-endor',add=[["","Star Wars: Uprising","videogioco"]])
wedit('ribellione-yavin',add=[["stelle-perdute-158","Stelle Perdute","romanzo"]])
wedit('ribellione-hoth',add=[["stelle-perdute-158","Stelle Perdute","romanzo"]])
wedit('ribellione-dagobah',drop=["Stelle Perdute"])
wedit('ribellione-caccia',add=[["battlefront-compagnia-twilight-206","Battlefront: Compagnia Twilight","romanzo"]])
wedit('ribellione-alfabeto',add=[["l-impero-a-pezzi-260","L'Impero a Pezzi","fumetto"]])

# ---------------- Volumi VI-VIII
rep("Fennec, ferita e lasciata nel deserto, fu trovata da uno sconosciuto in armatura.","Fennec, ferita e lasciata nel deserto, fu trovata da uno sconosciuto avvolto in un mantello, che si avvicinava a passi lenti.")
rep("la nave fu attaccata dal pirata Crimson Jack e poi","la nave fu attaccata da un pirata che si faceva chiamare Crimson Jack, come il falso Jedi di At Attin un quarto di secolo prima, e poi")
rep("<p>Fra loro c'erano due assaltatori sopravvissuti a Jakku.","<p>Fra quei veterani c'erano due assaltatori sopravvissuti a Jakku.")
rep("Leia lo sapeva dalla vigilia della battaglia di Endor, ma non l'aveva detto a nessuno, nemmeno a suo figlio.","Leia lo sapeva dalla vigilia della battaglia di Endor, ma non lo aveva mai reso pubblico, e non lo aveva detto nemmeno a suo figlio.")
rep("intorno al <span class=\"dt\">12 ABY</span> la giovanissima Phasma organizzò l'uccisione del proprio clan, genitori compresi; lei e il fratello","intorno al <span class=\"dt\">12 ABY</span> la piccola Phasma ebbe una parte nella morte dei propri genitori; lei e il fratello")
rep("finì sul pianeta Pastona per errore a eliminare il principale rivale","finì sul pianeta Pastona, dove per errore eliminò il principale rivale")
wedit('jedi-dopo-exegol',drop=["Un Elogio per Snap"])
wedit('nuova-vigilia',drop=["Phasma"])
wedit('ordine-ahch-to',add=[["poe-dameron-vol-5-la-scintilla-e-la-fiamma-329","Poe Dameron Vol. 5 - La Scintilla e la Fiamma","fumetto"]])
wedit('nuova-concordato',add=[["star-wars-2025-nuova-repubblica-295","Star Wars (2025) – Nuova Repubblica","fumetto"]])
def addpts(slug,new):
    global s
    a=s.index('const MAPS={'); m=re.search(r"\n '%s':\{c:'[^']*',col:'[^']*',pts:\[([^\]]*)\]"%re.escape(slug),s[a:])
    if not m: MISS.append('map '+slug); return
    st=a+m.start(1); en=a+m.end(1); cur=s[st:en]
    for p in new:
        if "'%s'"%p not in cur: cur+=",'%s'"%p
    s=s[:st]+cur+s[en:]
addpts('nuova-kylo-ren',['merokia','dagobah'])
addpts('ordine-rinascita',['elphrona','crait'])

# ---------------- Prologo e Volume I
rep('<p class="first">Per lungo tempo i Jedi e quelli che sarebbero diventati i Sith','<p class="first">Per capire le guerre che seguono bisogna tornare indietro di millenni, molto prima dell\'Ascendenza. Per lungo tempo i Jedi e quelli che sarebbero diventati i Sith')
rep('<p>Fra il <span class="dt">25.000</span> e il <span class="dt">20.000 BBY</span> circa, secondo stime che fra gli storici non concordano, ventidue mondi','<p>Intorno al <span class="dt">25.000 BBY</span>, secondo stime che fra gli storici non sempre concordano, ventidue mondi')
rep("Più tardi, raccontano le Epopee, Naga Sadow fece esplodere le stelle dell'Ammasso di Cron, non lontano da Ossus: le supernove lasciarono Ossus bruciato e sterile.","Secoli dopo, durante la guerra di cui si dirà più avanti, l'esplosione delle stelle dell'Ammasso di Cron, non lontano da Ossus, avrebbe lasciato il pianeta bruciato e sterile.")
rep(' La sua nascita è raccontata nel Volume I."]','"]')
rep("Nella sua cittadella sul mondo di Garn Rur riuscì","Nella sua cittadella sul mondo di Garn, Rur riuscì")
rep("<h2>I Sharu</h2>","<h2>Gli Sharu</h2>")
rep("I <b>Sharu</b> erano","Gli <b>Sharu</b> erano")
rep("<p>I Sharu costruirono","<p>Gli Sharu costruirono")
rep("Dal sistema di Rafa i Sharu","Dal sistema di Rafa gli Sharu")
rep("BBY</span> i Sharu si sentirono","BBY</span> gli Sharu si sentirono")
rep("per i Sharu sarebbe stato","per gli Sharu sarebbe stato")
rep("storia scritta i Sharu furono","storia scritta gli Sharu furono")
rep("discendente dei Sharu.","discendente degli Sharu.",0)
rep('<blockquote class="pq">I Sharu','<blockquote class="pq">Gli Sharu')
rep("Lumpawarrump","Lumpawaroo",0)
wedit('frontiera',add=[["","The Clone Wars – Stagione 6","serie animata · Bardotta, i Maestri Dagoyan e i Frangawl"]])
wedit('qel-droma',add=[["episodio-iv-una-nuova-speranza-167","Episodio IV – Una nuova speranza","film · il Grande Tempio dei Massassi su Yavin 4"]])
wedit('grande-manifesto',add=[["aftermath-debito-di-vita-267","Aftermath – Debito di Vita","romanzo · l'Ashmead's Lock e i Predori"]])
wedit('mondo-cristalli',add=[["ahsoka-291","Ahsoka","serie · Huyang"]])


# ================= PUNTI BASSI
def addnote(slug,key,name,desc):
    global s
    a=s.index('const NOTE={'); m=re.search(r"\n '%s':\{"%re.escape(slug),s[a:])
    if not m: MISS.append('note '+slug); return
    i=a+m.end()
    s=s[:i]+json.dumps(key)+':'+json.dumps([name,desc],ensure_ascii=False)+', '+s[i:]
def nmwrap(slug,text,key,name,desc,ctx=None):
    global s
    a=s.index('data-ch="%s"'%slug); b=s.index('<div class="oob">',a)
    sub=s[a:b]; tgt=ctx or text
    if tgt not in sub: MISS.append('nm '+slug+' '+text); return
    new=tgt.replace(text,'<span class="nm" data-n="%s">%s</span>'%(key,text),1)
    s=s[:a]+sub.replace(tgt,new,1)+s[b:]
    addnote(slug,key,name,desc)
# --- Vol II
rep(" Pikka Adren, intanto, aspettava un figlio.</p>","</p>")
rep("e Rooper fu richiamata dalla sua maestra su Dalna, dove si stava preparando lo scontro con il culto.</p>","e Rooper fu richiamata dalla sua maestra.</p>")
rep(" Yana Ro, che pure aveva giurato di vendicarsi della Madre, l'aveva portata via da Jedha e aveva liberato l'Araldo dalla prigione.</p>"," Il furto, come si è visto, era opera di Yana Ro.</p>")
rep("<p>Nel Tempio di Coruscant si tenne una cerimonia per tutti i caduti della guerra.","<p>A guerra finita, nel Tempio di Coruscant si tenne una seconda cerimonia, per tutti i caduti.")
rep("altri, come la contrabbandiera Alys Ongwa, si opposero","altri, come Alys Ongwa, detta Crash, si opposero")
rep("per settimane i suoi compagni lo credettero morto.</p>","per due mesi i suoi compagni lo credettero morto.</p>")
rep("Bell Zettifar, sentendo che l'amico wookiee Burryaga era ancora vivo, lo cercò per un mese su Eiram.","Bell Zettifar, che sentiva l'amico wookiee Burryaga ancora vivo, lo aveva cercato per un mese su Eiram prima di ritrovarlo.")
rep('di sempre.<span class="lgonly lgi"> Intorno al <span class="dt">150 BBY</span>, su <a class="pl" data-p="corellia">Corellia</a>, una coalizione di compagnie rovesciò la monarchia costituzionale e istituì la carica di <b>Diktat</b>, un governatore che reggeva il settore secondo gli interessi degli affari.</span> Intorno al','di sempre.</p>\n    <p class="lgonly lgp">Intorno al <span class="dt">150 BBY</span>, su <a class="pl" data-p="corellia">Corellia</a>, una coalizione di compagnie rovesciò la monarchia costituzionale e istituì la carica di <b>Diktat</b>, un governatore che reggeva il settore secondo gli interessi degli affari.</p>\n    <p>Intorno al')
rep("lo Scettro delle Stagioni era legata alla Pietra","lo Scettro delle Stagioni era legato alla Pietra")
rep("lo affidò al suo vecchio maestro Arkoff e lasciò l'Ordine. Arkoff lo nascose su Banchii","lo affidò al suo vecchio maestro Arkoff e lasciò l'Ordine. Arkoff nascose il diario su Banchii")
rep("Era una <b>vergenza</b>, come quelle che per millenni Jedi e Sith si erano contese.</p>","Il potere a cui aveva attinto era una <b>vergenza</b> della Forza.</p>")
rep("Diseredato dalla sua famiglia dopo una serie di scandali e convinto","In rotta con la madre dopo una serie di scandali, e convinto")
rep("dalle giungle di Dantooine ai ghiacci","dalle praterie di Dantooine ai ghiacci")
rep('<p>Anche il maestro <span class="nm" data-n="yoda">Yoda</span> incontrò','<p>Anche il Gran Maestro <span class="nm" data-n="yoda">Yoda</span> incontrò')
rep('<p class="lgonly lgp">Il Consiglio difese con rigore anche la propria dottrina. Intorno al <span class="dt">130 BBY</span>','<p class="lgonly lgp">Il Consiglio difese con rigore anche la propria dottrina. Intorno al <span class="dt">132 BBY</span>')
rep("il Consiglio, guidato da Yoda, non li considerava","il Consiglio, di cui Yoda faceva parte, non li considerava")
# Cularin dopo Jeen
m=re.search(r'<p class="lgonly lgp">Anche il sistema di Cularin.*?</p>',s,re.S)
if m:
    cul=m.group(0); s=s.replace(cul,'',1)
    j=s.index('data-n="jeen">Kibh Jeen</span> a esplorare'); k=s.index('</p>',j)+4
    s=s[:k]+'\n    '+cul+s[k:]
else: MISS.append('cularin')
# Starlight: sezione «Sulla stazione» dentro «Le creature nella stiva», gancio in fondo
m=re.search(r'\n\s*<h2>Sulla stazione</h2>\s*(<p>Negli ultimi giorni del faro.*?</p>)',s,re.S)
if m:
    par=m.group(1); s=s.replace(m.group(0),'',1)
    a=s.index('data-ch="alta-caduta-starlight"'); j=s.index('<h2>Il canto e il sacrificio</h2>',a)
    s=s[:j]+par+'\n\n    '+s[j:]
    g='\n    <p>Per la prima volta i Jedi sapevano che cosa li aveva colpiti: creature capaci di uccidere chiunque usasse la Forza, contro cui nessuna spada poteva nulla. E per la prima volta il capo dei Nihil stava per mostrare il proprio volto.</p>'
    if g in s:
        s=s.replace(g,'',1); b=s.index('<div class="oob">',a); k=s.rfind('</p>',a,b)+4; s=s[:k]+g+s[k:]
    else: MISS.append('gancio starlight')
else: MISS.append('sulla stazione')
nmwrap('alta-sentiero','Azlin Rell','azlin','Azlin Rell','Cavaliere Jedi mandato a indagare su Dalna.',ctx='un altro Jedi, Azlin Rell,')
nmwrap('crisi-di-jedha','Matthea Cathley','cathley','Matthea Cathley','Padawan di Vildar Mac.')
nmwrap('alta-esploratori','Spence','spence','Spence','Cercatore di rotte, padre di Dass Leffbruk.',ctx='Spence e')
nmwrap('alta-notte-dolore','Ela Sutan','sutan','Ela Sutan','Maestra Jedi, membro del Consiglio.')
nmwrap('alta-notte-dolore','Gluth Andoi','andoi','Gluth Andoi','Maestro Jedi, membro del Consiglio.')
nmwrap('alta-grandi-lavori','Keiran Halcyon','halcyonk','Keiran Halcyon','Eroe corelliano, Jedi della famiglia Halcyon.')
nmwrap('alta-grandi-lavori','Federazione dei Mercanti','fedmerc','Federazione dei Mercanti','Grande compagnia commerciale con flotta e voti propri nel Senato.')
nmwrap('alta-grandi-lavori','Tecno Unione','tecnou','Tecno Unione','Consorzio di industrie tecnologiche.')
nmwrap('alta-dopo-tempesta','Qornah','qornah','Qornah','Maestro Jedi, maestro di Kibh Jeen.',ctx='il maestro Qornah')
nmwrap('alta-dopo-tempesta','Tarasin','tarasin','Tarasin','Popolo indigeno di Cularin.')
wedit('alta-frontiera-guerra',add=[["l-alta-repubblica-si-alza-la-tempesta-9","L'Alta Repubblica – Si Alza la Tempesta","romanzo"]])
wedit('alta-sentiero',drop=["L'Alta Repubblica – Missione nella Città Perduta","L'Alta Repubblica Avventure – La Missione dei Jedi","L'Alta Repubblica Avventure (2022) Vol. 1 – Padawan o Pirata?"])
wedit('crisi-di-jedha',add=[["l-alta-repubblica-avventure-la-missione-de-32","L'Alta Repubblica Avventure – La Missione dei Jedi","fumetto"],["l-alta-repubblica-avventure-2022-vol-1-pad-34","L'Alta Repubblica Avventure (2022) Vol. 1 – Padawan o Pirata?","fumetto"]])
wmove('alta-disastro','alta-grandi-lavori',"L'Alta Repubblica – L'Equilibrio in Bilico Vol. 1")
wedit('alta-dentro-zona',add=[["","The High Republic Adventures – Crash and Burn","fumetto, inedito in Italia"]])
# --- Vol III
def mapdrop(slug,drop=(),add=()):
    global s
    a=s.index('const MAPS={'); m=re.search(r"\n '%s':\{c:'[^']*',col:'[^']*',pts:\[([^\]]*)\]"%re.escape(slug),s[a:])
    if not m: MISS.append('map '+slug); return
    st=a+m.start(1); en=a+m.end(1); pts=[x.strip().strip("'") for x in s[st:en].split(',') if x.strip()]
    pts=[p for p in pts if p not in drop]+[p for p in add if p not in pts]
    s=s[:st]+','.join("'%s'"%p for p in pts)+s[en:]
rep("uccise Lom Pyke, combatté con Anakin e fuggì.","uccise Lom Pyke, combatté con Anakin e fuggì. Nelle prigioni dei Pyke i due Jedi ritrovarono vivo Silman, l'assistente di Valorum scomparso con Sifo-Dyas.")
rep("a respingere le forze di Wat Tambor.","a respingere le forze separatiste.")
rep("rovesciò uno dopo l'altro i signori della guerra del pianeta e ne prese il posto.","rovesciò diversi signori della guerra del pianeta e ne prese il posto; Kirske, il mandante, le sfuggì.")
rep("; più tardi, su Bursant, durante una visita dei giovani del Tempio a uno scavo archeologico interrotta da un attacco di Dooku, raccolse un altro antico oggetto della Forza e lo portò con sé.</p>",".</p>")
rep("<p>Su Mon Cala si raccontava la leggenda di un giovane esploratore che si era spinto fino alla Fossa di Ungeness e vi aveva risvegliato un leviatano gigantesco, nascosto nelle profondità. All'inizio","<p>All'inizio")
rep("il Sudario sparì fra i rottami.</p>","il Sudario sparì fra i rottami, e di lui non si seppe più nulla.</p>")
rep("Lo stesso anno Qui-Gon, durante le prove per diventare cavaliere su","Lo stesso anno Qui-Gon, durante una missione che faceva parte del suo percorso verso il cavalierato, su")
rep("L'unico capo rimasto a guidare la compagnia fu Gunray.</p>","</p>")
rep("Alla fine la Repubblica vinse, ma la crisi mostrò quanto fosse debole quando doveva difendersi.</p>","Alla fine la Repubblica vinse.</p>")
rep('<p class="lgonly lgp">Le fonti Legends descrivono le forze del Dipartimento Giudiziario come l\'unico corpo armato del governo centrale: poche e disperse, e per qualunque crisi seria dovevano appoggiarsi ai Jedi.</p>','')
rep("per sostituirla in Senato. Sabé, che la sostituiva, fu fra i pochi","per sostituirla in Senato. Sabé fu così fra i pochi")
rep("e rinchiusero la popolazione in campi di internamento. Il governatore <span class=\"nm\" data-n=\"bibble\">Sio Bibble</span> fu rinchiuso nei campi con la popolazione.","e rinchiusero la popolazione in campi di internamento, dove finì anche il governatore <span class=\"nm\" data-n=\"bibble\">Sio Bibble</span>.")
rep("scoprì che il ragazzo cresciuto da Niro era suo figlio.","scoprì che il ragazzo cresciuto da Niro era figlio suo.")
rep("si lasciò catturare dal sindacato rivale dei Morubas per entrare nella sua fortezza, che Savage e il Collettivo espugnarono dall'esterno, e lo distrusse;","si lasciò catturare dal sindacato rivale dei Morubas per entrare nella sua fortezza. Savage e il Collettivo la espugnarono dall'esterno, e i Morubas furono annientati. Poi Maul")
rep("Lei rispose di essere stanca di combattere e scomparve. Rex la aspettava accanto a un caccia.</p>","Lei rispose di essere stanca di combattere e scomparve.</p>")
rep("Sabé tornò poi su Tatooine, dove con l'aiuto di Beru Whitesun, imparò","Sabé tornò poi su Tatooine, dove, con l'aiuto di Beru Whitesun, imparò")
rep("nella battaglia degli Stretti di Malastare, presso <a class=\"pl\" data-p=\"malastare\">Malastare</a>, sembrò","nella battaglia degli Stretti di <a class=\"pl\" data-p=\"malastare\">Malastare</a> sembrò")
rep("Dooku batté Sifo-Dyas bendato e con una mano dietro la schiena,","Dooku, bendato e con una mano dietro la schiena, batté Sifo-Dyas,")
rep("quando aveva consegnato Padmé ai Separatisti.","quando aveva consegnato Padmé ai separatisti.")
rep("chiude i conti con i Kaminoani e rade","chiude i conti con i kaminoani e rade")
rep("annullò i contratti con i Kaminoani e portò","annullò i contratti con i kaminoani e portò")
rep(" Nel <span class=\"dt\">28 BBY</span> il suo secondo mandato terminò.","</p>\n    <p>Nel <span class=\"dt\">28 BBY</span> il suo secondo mandato terminò.")
rep(" A Coruscant la nuova senatrice trovò un Senato lento","</p>\n    <p>A Coruscant la nuova senatrice trovò un Senato lento")
rep(" La prima a essere scelta fu una ragazza della sua età","</p>\n    <p>La prima a essere scelta fu una ragazza della sua età")
nmwrap('caduta-maestro-apprendista','Trench','trench','Trench','Ammiraglio harch al servizio dei Separatisti.',ctx='ammiraglio harch Trench')
nmwrap('caduta-senatore','Ameé','amee','Ameé','Regina di Naboo dopo Ekay.',ctx='regnarono Ameé')
nmwrap('caduta-duchessa','Bossk','bossk','Bossk','Cacciatore di taglie trandoshano.',ctx='trandoshano Bossk')
nmwrap('caduta-duchessa','Sy Snootles','snootles','Sy Snootles','Cantante, vecchia compagna di Ziro.')
nmwrap('caduta-umbara','Jesse','jesse','Jesse','Soldato clone della 501ª Legione.',ctx='Hardcase e Jesse')
nmwrap('caduta-cloni-difettosi','Grey','grey','Grey','Comandante clone al fianco di Depa Billaba su Kaller.',ctx='comandante Grey aprire')
mapdrop('caduta-separatisti',drop=['dallenor'])
mapdrop('caduta-onderon',drop=['raxus-prime','dathomir'])
mapdrop('caduta-ragazzi-tempio',drop=['kashyyyk'])
mapdrop('caduta-tyranus',add=['ryloth'])
wedit('caduta-blocco-naboo',drop=["Storie dall'Iperspazio – Qui-Gon Jinn","L'Età della Repubblica – Nemici: Darth Maul"],add=[["","The Clone Wars – Stagione 6","serie animata"]])
wedit('caduta-ragazzi-tempio',add=[["maestro-e-apprendista-69","Maestro e Apprendista","romanzo"]])
wedit('caduta-voci',add=[["","Jar Jar","fumetto, inedito in Italia"]])
wedit('caduta-sopravvissuti',add=[["the-mandalorian-290","The Mandalorian – Stagione 3","serie"]])
# --- Vol IV
rep("Il progetto Stardust si fermò, ma solo per qualche anno.</p>","La ricerca sull'arma principale si arenò per qualche anno.</p>")
rep("Bail Organa, che dopo la caduta dell'Ordine aveva aiutato Ahsoka Tano a sfuggire agli Inquisitori, sapeva di poter contare su di lei.</p>","Bail Organa, che aveva messo in salvo i compagni di Ahsoka Tano dopo l'attacco dell'Inquisitore, sperava di poter contare su di lei.</p>")
rep('gli Inquisitori avrebbero lasciato la capitale per una nuova base, la <span class="nm" data-n="fortezza">Fortezza degli Inquisitori</span>.','gli Inquisitori avrebbero lasciato la capitale per stabilirsi nella <span class="nm" data-n="fortezza">Fortezza degli Inquisitori</span>, ormai completata su Nur.')
rep("Kamino e Ghorman furono i casi più noti di quegli anni,","Kamino e, come si vedrà, Ghorman furono i casi più noti di quegli anni,")
rep("<p>Luthen era un antiquario di Coruscant che in segreto organizzava la ribellione. Portò Cassian","<p>Luthen portò Cassian")
rep('la Bad Batch e il capitano Rex aiutarono la senatrice','la Bad Batch aiutò la senatrice')
rep('<p class="first">Lonni Jung, l\'informatore di Luthen nell\'ISB, fu trovato morto.','<p class="first">Luthen, temendo di essere scoperto, uccise con le sue mani Lonni Jung, il suo informatore nell\'ISB.')
rep('Su <a class="pl" data-p="koboh">Koboh</a>, nel saloon di Greez, Cal trovò una traccia','Su <a class="pl" data-p="koboh">Koboh</a>, partendo dal saloon di Greez, Cal trovò una traccia')
rep('"elsbeth": ["Morgan Elsbeth", "Magistrata di Calodan, su Corvus, ingegnera e fedele all\'Impero."]','"elsbeth": ["Morgan Elsbeth", "Ingegnera di Corvus, fedele all\'Impero; più tardi magistrata di Calodan."]')
rep("Jyn lo raggiunse e fece in tempo a dirgli di aver visto il suo messaggio.","Jyn lo raggiunse, e lui fece appena in tempo a riconoscerla.")
rep("Kanan si tagliò i capelli e la barba e guidò","Kanan si tagliò i capelli e guidò")
rep("Vader spense il proiettore prima di rispondere di sì.","Vader rispose di sì, e spense il proiettore.")
rep("un incarico preciso: Ahsoka avrebbe raccolto","un incarico preciso: avrebbe raccolto")
rep("un gruppo di Wookiee che ritrovò il figlio del loro capo, Wullffwarro, su un mondo","un gruppo di Wookiee che ritrovò Kitwarr, figlio del loro capo Wullffwarro, su un mondo")
rep('"savit": ["Savit", "grand\'ammiraglio imperiale, traditore."]','"savit": ["Savit", "Grand\'ammiraglio imperiale, traditore."]')
nmwrap('impero-maschera','Tonra','tonra','Tonra','Capitano della guardia di Naboo, fedele a Padmé.',ctx='capitano Tonra')
nmwrap('impero-liberazione','Calliope Drouth','drouth','Calliope Drouth','Giornalista della HoloNet.')
nmwrap('impero-luthen','Melshi','melshi','Ruescott Melshi','Soldato dell\'Alleanza Ribelle.',ctx='soldato Melshi')
mapdrop('impero-maschera',drop=['naboo','corellia','japrael'],add=['kashyyyk'])
mapdrop('impero-stardust',drop=['scarif','eriadu'],add=['ilum'])
wmove('impero-corellia','impero-kessel','Han Solo – Cadetto Imperiale')
wmove('impero-jedha','impero-ghorman','La Storia Segreta di Star Wars: Rogue One – Cassian & K-2SO Special')
wmove('impero-liberazione','impero-castello','Star Wars (2020) 25 – The Lesson')
wedit('impero-liberazione',drop=['Boba Fett: Black, White & Red'])
wedit('impero-scarif',add=[["l-eta-della-ribellione-nemici-grand-moff-t-166","L'Età della Ribellione – Nemici: Grand Moff Tarkin","fumetto"]])
# --- Vol V
rep("Per ricostruire la memoria di 0-0-0 rapì addirittura","Per ricostruire, almeno in parte, la memoria di 0-0-0 rapì addirittura")
rep("salvarono due piloti, Kes Dameron e Shara Bey,","salvarono due ribelli, Kes Dameron e la pilota Shara Bey,")
rep('guidati dal misterioso <span class="nm" data-n="thane">Thane</span>, che giurava','guidati dal misterioso <span class="nm" data-n="thane">Thane Markona</span>, che giurava')
rep("Thane si sacrificò per lasciarli fuggire","Thane Markona si sacrificò per lasciarli fuggire")
rep(" I piloti di Ala-B ricevettero la medaglia al valore.</p>","</p>")
rep('<p class="first">La flotta si radunò sopra <a class="pl" data-p="sullust">Sullust</a>. Mon Mothma,','<p class="first">Sopra <a class="pl" data-p="sullust">Sullust</a>, Mon Mothma,')
rep("e Leia ringraziò con un'antica onorificenza alderaaniana, le Onde di Calcedonio, il contrabbandiere sullustano <span class=\"nm\" data-n=\"nien\">Nien Nunb</span>, che li aveva aiutati.","e Leia ringraziò il contrabbandiere sullustano <span class=\"nm\" data-n=\"nien\">Nien Nunb</span>, che li aveva aiutati, con un'antica onorificenza alderaaniana, le Onde di Calcedonio.")
rep('"Pilota ammiraglio imperiale, campionessa della corsa."','"Pilota imperiale, campionessa della corsa."')
rep("Vader dovette correre davanti a lui per cancellare","Vader dovette precederlo di un passo per cancellare")
rep("distrusse un carro con il suo stesso colpo.","respinse con la spada il colpo di un carro e lo distrusse.")
rep("Interrogati da Lando sulla rotta per Naboo, accettarono di unirsi ai ribelli per abbattere i satelliti.","Interrogati dai ribelli, accettarono di unirsi a loro e partirono per Naboo ad abbattere i satelliti.")
rep("Brentin, ormai libero, si unì a lei. Scoprì che Rax","Brentin, ormai libero, si unì a lei. Sloane scoprì che Rax")
rep('"devastator": ["Devastator", "Lo Star Destroyer di Darth Vader."]','"devastator": ["Devastator", "Star Destroyer di classe Imperial, ammiraglia di Vader."]')
nmwrap('ribellione-dopo-endor','Pathfinder','pathf','Pathfinder','Reparto di commando dell\'Alleanza Ribelle.',ctx='guidò i Pathfinder')
wedit('ribellione-nar-shaddaa',add=[["","Star Wars Annual (2015) 1","fumetto"]])
wedit('ribellione-bespin',add=[["star-wars-2020-vol-1-la-strada-del-destino-211","Star Wars (2020) Vol. 1 – La Strada del Destino","fumetto"]])
wmove('ribellione-endor','ribellione-jabba',"L'Età della Ribellione – Eroi: Luke Skywalker")
wedit('ribellione-endor',drop=["Caccia TIE"],add=[["l-impero-a-pezzi-260","L'Impero a Pezzi","fumetto"]])
# --- Vol VI-VIII
rep("fece fuggire Oddy, e Oddy liberò Poe e Snap. Sopra Spalex rubò un caccia TIE","fece fuggire Oddy, e Oddy liberò Poe e Snap. Sopra Spalex Oddy rubò un caccia TIE")
rep(" Una delle sue guerriere, Frey, fu addestrata come assaltatrice con la matricola UV-8855.</p>","</p>")
rep("Su Parnassos incontrò Siv, che aveva conosciuto Phasma e le raccontò il suo passato; promise di tornare a prendere lei e la sua bambina.","Su Parnassos incontrò Siv, una guerriera del clan degli Scyre che aveva conosciuto Phasma da ragazza e le raccontò il suo passato.")
rep("che era rimasto sul pianeta da quando aveva cercato con Luke un segnavia sith,","che era rimasto sul pianeta da quando vi aveva inseguito con Luke il cacciatore Ochi,")
rep("un ambasciatore twi'lek chiese aiuto al Senato","l'ambasciatore twi'lek Yendor, veterano della ribellione, chiese aiuto al Senato")
rep('"Ex senatore centrista, arrestato ingiustamente anni prima e prigioniero del Primo Ordine."','"Ex senatore centrista, arrestato anni prima dalla Repubblica; dopo la sua caduta era finito nelle prigioni del Primo Ordine."')
rep(" Kylo Ren accusò Rey della morte di Snoke e si proclamò nuovo Leader Supremo.","")
rep('<p class="first">Nel <span class="dt">5 ABY</span> il <span class="nm" data-n="concordato">Concordato Galattico</span>, firmato su <a class="pl" data-p="chandrila">Chandrila</a> dopo la battaglia di <a class="pl" data-p="jakku">Jakku</a>, chiuse la guerra civile.','<p class="first">Come si è visto, la guerra civile si chiuse nel <span class="dt">5 ABY</span> con il <span class="nm" data-n="concordato">Concordato Galattico</span>, firmato su <a class="pl" data-p="chandrila">Chandrila</a>.')
rep("Thrawn era di nuovo nella galassia. Baylan,","Thrawn era di nuovo nella galassia; che cosa abbia fatto negli anni seguenti, e che cosa sia accaduto ad Ahsoka e Sabine, gli archivi finora non lo dicono. Baylan,")
rep("Kylo le disse che i suoi genitori l'avevano buttata via come spazzatura, e che Luke","Kylo le disse che Luke")
rep("Leia, che in Senato rappresentava i sopravvissuti di Alderaan, era","Leia, una delle voci più ascoltate della Repubblica, era")
rep("Dappertutto, arrivavano notizie, i cittadini della galassia si sollevavano","Da ogni parte arrivavano notizie: i cittadini della galassia si sollevavano")
rep('Sul <a class="pl" data-p="kashyyyk">Kashyyyk</a>, nella Foresta Nera','Su <a class="pl" data-p="kashyyyk">Kashyyyk</a>, nella Foresta Nera')
rep('data-p="mon-cala">Mon-cala<','data-p="mon-cala">Mon Cala<')
rep("Din voleva riportare in vita IG-11 e mettere al lavoro i suoi pezzi, ma","Din voleva riparare IG-11 perché lo accompagnasse su Mandalore, ma")
rep(" Intorno al <span class=\"dt\">27 ABY</span> C-3PO ricevette un aggiornamento: ormai conosceva quasi sette milioni di forme di comunicazione.</p>","</p>")
rep("Poi Kylo le chiese di regnare con lui sulla galassia; Rey rifiutò.","Poi Kylo le disse che i suoi genitori l'avevano buttata via come spazzatura, e le chiese di regnare con lui sulla galassia; Rey rifiutò.")
nmwrap('nuova-accademia','Scyre','scyre','Scyre','Clan di Parnassos che viveva lungo la costa, fra rocce e mare.',ctx='clan degli Scyre')
nmwrap('nuova-accademia','Keldo','keldo','Keldo','Fratello maggiore di Phasma.',ctx='fratello Keldo passarono')

# --- Raxus Secundus (capitale separatista) dentro il sistema Raxus di HOLOMAP
for _sl in ['caduta-pace-mancata','caduta-conti']:
    _a=s.index('data-ch="%s"'%_sl); _b=s.index('<div class="oob">',_a)
    s=s[:_a]+s[_a:_b].replace('data-p="raxus-prime">Raxus<','data-p="raxus-secundus">Raxus<')+s[_b:]
for _sl in ['caduta-separatisti','caduta-pace-mancata','caduta-kamino-perduta']:
    mapdrop(_sl,drop=['raxus-prime'],add=['raxus-secundus'])
mapdrop('caduta-conti',add=['raxus-secundus'])
# ===== ricerche del 6/12 sera
# verghe dei Tolemiti: tutte «Verga» (in inglese Rod)
for a,b in [("chiamate Scettro delle Stagioni, Verga dell'Alba e Scettro delle Ere","chiamate Verga delle Stagioni, Verga dell'Alba e Verga delle Ere"),
 ("un antico oggetto, lo <b>Scettro delle Stagioni</b>","un antico oggetto, la <b>Verga delle Stagioni</b>"),
 ("la verga gemella dello Scettro delle Stagioni, la Verga dell'Alba, che unita a esso","la verga gemella della Verga delle Stagioni, la Verga dell'Alba, che unita a essa"),
 ("trovarono lo Scettro delle Stagioni.","trovarono la Verga delle Stagioni."),
 ("Lo Scettro delle Stagioni, si scoprì, aveva il potere di controllarla, e Yana Ro lo nascose.","La Verga delle Stagioni, si scoprì, aveva il potere di controllarla, e Yana Ro la nascose."),
 ("che insieme allo Scettro delle Stagioni dava","che insieme alla Verga delle Stagioni dava"),
 ("allo Scettro delle Stagioni, eredità della sua famiglia,","alla Verga delle Stagioni, eredità della sua famiglia,"),
 ("la terza verga dei Tolemiti, lo Scettro delle Ere, perduto da secoli. La tradizione lo diceva capace","la terza verga dei Tolemiti, la Verga delle Ere, perduta da secoli. La tradizione la diceva capace"),
 ('"Maestra Jedi inviata a cercare lo Scettro delle Stagioni."','"Maestra Jedi inviata a cercare la Verga delle Stagioni."'),
 ("lo Scettro delle Stagioni era legato alla Pietra","la Verga delle Stagioni era legata alla Pietra")]:
    rep(a,b,0)
rep("e la galassia li ricordò come i <b>Nove Luminosi</b>.","e la galassia li ricordò come i <b>Nove Luminosi</b>. Con sé portavano la Verga delle Ere, che Reath aveva recuperato su Varovia: era l'unica cosa che potesse annullare il potere della Verga di Marchion Ro.")
rep("Reath Silas partì da solo su un caccia Vector a cercare Azlin Rell.</p>","Reath Silas partì da solo su un caccia Vector a cercare Azlin Rell.</p>\n    <p>Ghirra Starros, che appena caduto il Muro si era offerta di restituire alla Repubblica i mondi della Zona, riuscì a evitare il carcere e a riprendersi un seggio in Senato. Ma la figlia Avon si era fatta credere morta, e la madre non riuscì più a ritrovarla.</p>")
# Raxus: link nel testo
rep('Impadronitosi di una stazione di comunicazioni nel sistema di Raxus,','Impadronitosi di una stazione di comunicazioni nel sistema di <a class="pl" data-p="raxus-secundus">Raxus</a>,')
# Vol IV: Ventress e Lyco
rep("lo accompagnò attraverso mondi di frontiera alla ricerca del Sentiero Nascosto.","lo accompagnò attraverso mondi di frontiera alla ricerca del Sentiero Nascosto. Alla fine, in un canyon fuori dalle mappe, Lyco salì sulla nave che portava in salvo i Jedi; Ventress rifiutò di seguirlo e riprese da sola la sua strada.")
rep("nelle Western Reaches","nelle Regioni Occidentali")
nmwrap('impero-stardust','Regioni Occidentali','regocc','Regioni Occidentali','Vasta zona dell\'ovest della galassia, fra l\'Orlo Intermedio e l\'Orlo Esterno; in inglese Western Reaches.')
# Vol V
rep("Iden riuscì a sfuggire ai ribelli, rubò una loro nave e raggiunse <a class=\"pl\" data-p=\"hosnian\">Hosnian Prime</a>, dove fu curata in una vasca di bacta.","Iden riuscì a sfuggire ai ribelli, che festeggiavano la vittoria, rubò una loro nave e tornò fra le linee imperiali.")
rep('Anche l\'Impero si riorganizzava. Il contrammiraglio <span class="nm" data-n="sloane">Rae Sloane</span> creò uno squadrone, l\'Elica, per intercettare le navi dei profughi alderaaniani; i piloti di caccia di stanza su Axxila seppero della fine della stazione e furono mandati in nuovi reparti. Non tutti gli ufficiali accettarono la nuova guerra: il capitano Lindon Javes, che si rifiutava di uccidere innocenti, disertò.</p>','Anche l\'Impero si riorganizzava. Vader aveva ordinato di dare la caccia ai profughi sfuggiti alla distruzione di Alderaan, e la commodoro <span class="nm" data-n="sloane">Rae Sloane</span>, al comando dello Star Destroyer <i>Vigilance</i>, mandò lo Squadrone Elica del capitano Lindon Javes a intercettarne un convoglio. Javes si rifiutava di uccidere innocenti, e quando arrivarono le forze dell\'Alleanza passò dalla loro parte: più tardi avrebbe guidato lo Squadrone Vanguard della Nuova Repubblica.</p>')
rep('"sloane": ["Rae Sloane", "Ufficiale della flotta imperiale, ora contrammiraglio."]','"sloane": ["Rae Sloane", "Ufficiale della flotta imperiale, retrocessa a commodoro dopo un fallimento contro i ribelli."]')
rep("Rae Sloane, ormai ammiraglio, nel palazzo","Rae Sloane, promossa ammiraglio dopo Endor, nel palazzo")
rep("Su Rodia una donna del posto gli raccontò dei Jedi e di suo padre, e gli regalò la spada laser di uno zio.","Su Rodia una mercante d'armi, Taneetch Soonta, gli raccontò di suo zio Huulik, un Jedi ucciso nell'Ordine 66, e lo portò a visitarne la tomba; quando una belva li aggredì, gli diede la spada laser dello zio, e Luke la usò per salvarli entrambi.")
rep("<p>Han fu caricato su una navetta diretta all'<i>Executor</i>. Lobot la mise fuori uso, e la inseguirono il Consiglio Hutt, il <i>Falcon</i>, Valance e Boba. Qi'ra fece in modo che il <i>Falcon</i> potesse atterrare sull'<i>Executor</i>, e Leia, Lando e Chewbacca raggiunsero Han; ma un'esplosione aprì lo scafo, e Han fu risucchiato nello spazio. Lo recuperò Boba Fett.","<p>Han fu portato a bordo dell'<i>Executor</i> e chiuso nel livello di detenzione. Un attacco a sorpresa della flotta hutt permise a Leia, Lando e Chewbacca di infiltrarsi sull'ammiraglia e di raggiungerlo, ma Boba li intercettò; poi un colpo di una nave hutt aprì una falla nella sala, e Han fu risucchiato nello spazio. Boba lo inseguì con lo zaino a razzo e lo riprese prima che cadesse nel mare di Jekara.")
rep("lo mandò su <a class=\"pl\" data-p=\"tempes\">Tempes</a> a cercare una spada dalla lama gialla.</p>","lo mandò su <a class=\"pl\" data-p=\"tempes\">Tempes</a>, dove sorgeva un avamposto dei Jedi dell'Alta Repubblica. Sul piedistallo Luke trovò un'antica spada dalla lama gialla; Vader aveva trasformato il luogo in una trappola, e lo spirito del Grande Inquisitore, costretto a sorvegliarlo, lo assalì. Luke lo vinse con la spada appena trovata e fuggì prima che arrivasse Vader. Tornato alla flotta, accese per i compagni la lama gialla, segno di speranza.</p>")
rep("Anche Luke, in quei mesi, dopo la ricerca su Tempes, mise alla prova sé stesso:","Anche Luke, in quei mesi, mise alla prova sé stesso. In uno scontro con dei droidi sentinella la spada gialla si danneggiò e il suo cristallo si incrinò, e da allora la lama si spegneva nei momenti peggiori:")
rep("Per ricostruire, almeno in parte, la memoria di 0-0-0 rapì addirittura <span class=\"nm\" data-n=\"hera\">Hera Syndulla</span>, generale dei ribelli, e la costrinse ad aprirle un archivio.","Ricattata da 0-0-0, che si era messo a capo di una banda criminale, la Son-tuul Pride, rapì per suo conto perfino la generale ribelle <span class=\"nm\" data-n=\"hera\">Hera Syndulla</span>.")
# riscrittura dei paragrafi-catalogo del Vol. IV
m=re.search(r'<h2>Altre strade</h2>\s*<p>Nella galassia dell\'Impero ognuno cercava la propria strada\..*?</p>',s,re.S)
if m:
    s=s.replace(m.group(0),'''<h2>Vite ai margini</h2>
    <p>Negli stessi anni, lontano dalle flotte e dai palazzi, cominciavano storie che sarebbero diventate importanti molto più tardi. Una era quella di Chelli Aphra, la futura archeologa al servizio di Vader. Sua madre, Lona, lasciò il marito, ossessionato dallo studio dei Jedi, e portò la figlia con sé su <a class="pl" data-p="arbiflux">Arbiflux</a>; anni dopo, quando la madre fu uccisa e Chelli dovette tornare dal padre, la ragazza bruciò la casa della sua infanzia.</p>
    <p>Un'altra era quella di <span class="nm" data-n="rax">Gallius Rax</span>, un giovane cresciuto su Jakku, che in quegli anni fu assegnato ai servizi informativi della marina imperiale: era il primo passo di una carriera che, dopo Endor, lo avrebbe messo alla testa di ciò che restava dell'Impero.</p>
    <p>Anche le macchine della guerra finita cercavano un posto. Molti droidi da battaglia separatisti, rimasti senza padroni, si riunirono nella Droid Gotra, una banda che lottava, spesso con la violenza, per i diritti dei droidi, e che anni dopo Han e Lando avrebbero trovato sulla loro strada.</p>''',1)
else: MISS.append('altre strade')
m=re.search(r'<h2>Altre storie di contrabbandieri</h2>\s*<p>La galassia dei contrabbandieri era piena di storie simili\..*?</p>',s,re.S)
if m:
    s=s.replace(m.group(0),'''<h2>La malavita</h2>
    <p>Gli anni in cui Han imparava il mestiere erano anche gli anni d'oro della malavita. Beckett e la sua compagna Val, che Han avrebbe conosciuto su Mimban, si erano fatti un nome evadendo dal covo di una banda rivale. Dove i sindacati facevano affari, le corse di sgusci attiravano piloti e scommettitori: su <a class="pl" data-p="batuu">Batuu</a> i piloti correvano per qualificarsi al circuito degli Hutt.</p>
    <p>Non tutti, in quel mondo, cercavano soltanto il guadagno. Su una colonia geonosiana un antiquario che da anni custodiva in segreto reliquie dei Jedi dovette scegliere se salvarle o salvare una ribelle corelliana braccata dall'Impero. E Maul, che dall'ombra guidava l'Alba Cremisi, cercò in un castello Sith abbandonato un'arma contro il suo vecchio maestro e contro Kenobi, ma vi trovò soltanto i fantasmi del suo passato.</p>''',1)
else: MISS.append('altre storie')
wedit('impero-spazio-selvaggio',add=[["dottoressa-aphra-2016-vol-1-aphra-186","Dottoressa Aphra (2016) Vol. 1 – Aphra","fumetto"],["aftermath-la-fine-dell-impero-268","Aftermath – La Fine dell'Impero","romanzo"],["last-shot-297","Last Shot","romanzo"]])

wedit('nuova-guerra-fredda',add=[["","Star Wars: Life Day","fumetto"]])
wedit('alta-dopo-tempesta',add=[["","Star Wars: Tales from the Galaxy's Edge","videogioco"]])
wedit('impero-mon-cala',add=[["","Darth Vader Annual 2","fumetto"]])
rep("lv:5,hu:1,lgm:{ar:['rep3','lgr1']}}","lv:5,hu:1,lgm:{hu:0,ar:['rep3','lgr1','hutt1']}}")
# dopo Ruusan: la Repubblica riprende i territori contesi e quelli dei Sith
for _sl in ['ultimo-sith','rinascita','grande-pace']:
    _a=s.index('const MAPS={'); _m=re.search(r"\n '?%s'?:\{c:[^\n]*"%_sl,s[_a:])
    if _m:
        _l=_m.group(0); _n=re.sub(r"'lgr3(_\w+)?'","'lgr3p'",_l); s=s[:_a+_m.start()]+_n+s[_a+_m.end():]
    else: MISS.append('lgr3p '+_sl)
# guerre mandaloriane e guerra civile jedi: niente «Spazio mandaloriano» separato
for _sl in ['guerre-mandaloriane','guerra-civile-jedi']:
    _a=s.index('const MAPS={'); _m=re.search(r"\n '?%s'?:\{c:[^\n]*"%_sl,s[_a:])
    if _m:
        _l=_m.group(0); _n=re.sub(r",?'mand(_\w+)?'","",_l).replace("ar:[,","ar:["); s=s[:_a+_m.start()]+_n+s[_a+_m.end():]
# sottoimpressione: in canon, se la carta ha uno Spazio Hutt, la regione Hutt di HOLOMAP compare e l'Orlo Intermedio le gira attorno
rep(" const lv=M.lv??7;"," const lv=M.lv??7;const HU=M.hu||(!LG()&&(M.ar||[]).some(k=>/^(hr\\dh|cw\\dh|gcw\\dh|nr\\dh)/.test(k)));")
rep("x[0]=='hutt'?M.hu:x[1]<=lv","x[0]=='hutt'?HU:x[1]<=lv")
rep("REG[k=='mid'&&M.hu?'midH':k]","REG[k=='mid'&&HU?'midH':k]")
open(P,'w').write(s)
print('MANCANTI:',MISS)

# Spazio Hutt: forma delle carte delle Guerre dei Cloni (Essential Atlas) fino alla fine delle Guerre dei Cloni; con Legends acceso anche la sporgenza nella Regione d'Espansione
s=open(P).read()
import json as _j
_RX=_j.load(open('/home/claude/build/atlas/reg_hutt.json'))
_i=s.index('const REG=')+len('const REG='); _e=s.index(';',_i); _RG=_j.loads(s[_i:_e]); _RG.update(_RX)
s=s[:_i]+_j.dumps(_RG,separators=(',',':'))+s[_e:]
open(P,'w').write(s)
rep("let ex=(M.ar||[]).map(k=>{const A=AREAS[k];","let ex=(M.ar||[]).map(k=>{const A=AREAS[LG()&&AREAS[k+'L']?k+'L':k];")
rep("const HU=M.hu||","const HA=(M.ar||[]).some(k=>/^(hr\\dh|cw\\dh)/.test(k));const HU=M.hu||")
rep("REG[k=='mid'&&HU?'midH':k]","REG[k=='hutt'&&HA?'huttA':k=='mid'&&HU?(HA?'midHA':'midH'):k]")
open(P,'w').write(s)
print('MISS2',MISS)
# mondi fondatori: in canon la forma dell'Atlas (ritagliata ai limiti canon) e l'Impero Hutt, come col Legends acceso
s=open(P).read()
_a=s.index('const MAPS={'); _m=re.search(r"\n 'mondi-fondatori':\{c:[^\n]*",s[_a:])
_l=_m.group(0); _n=_l.replace("lv:2,ar:['proto'],","hu:0,lv:2,ar:['huttemp','crep1'],",1)
if _n==_l: MISS.append('mondi-fondatori proto')
s=s[:_a+_m.start()]+_n+s[_a+_m.end():]
open(P,'w').write(s); print('MISS3',MISS)

# Carta unica: nei capitoli presenti in canon e Legends le aree sono le stesse nelle due modalità (quelle col Legends acceso);
# il Legends aggiunge solo luoghi e rotte. Nelle Nuove Guerre Sith niente Spazio mandaloriano: la carta dell'Atlas non lo mostra.
s=open(P).read()
_vv=s[s.index('const VOLS='):]; _vv=_vv[:_vv.index('\n];')]
_LONLY=set(re.findall(r"\['L',(?:'[^']*'|\"[^\"]*\"),'([\w-]+)'",_vv))  # capitoli solo Legends
_a=s.index('const MAPS={'); _e=s.index('\n};',_a); _L=s[_a:_e].split('\n')
for _i,_l in enumerate(_L):
    _m=re.match(r"( '?([\w-]+)'?:\{)(.*)(\},?)$",_l)
    if not _m: continue
    _k=_m.group(2); _b=_m.group(3)
    if 'lgm:' not in _b: continue
    _h,_t=_b.split('lgm:',1)
    _ca=re.search(r"(?<![\w])ar:\[([^\]]*)\]",_h); _la=re.search(r"ar:\[([^\]]*)\]",_t.split('}')[0])
    if _la and _k in ('nuove-guerre-sith','spada-oscura','sacco-tempio','caduta-coruscant'):
        _new=re.sub(r",?'mand(_\w+)?'","",_la.group(0)).replace("ar:[,","ar:["); _t=_t.replace(_la.group(0),_new,1); _la=re.search(r"ar:\[([^\]]*)\]",_t.split('}')[0])
    if _la and not _ca and _k not in _LONLY and _la.group(1).strip():
        _h=_h.rstrip(',')+','+_la.group(0)+','; _ca=re.search(r"(?<![\w])ar:\[([^\]]*)\]",_h)
    if not (_ca and _la): _L[_i]=_m.group(1)+_h+'lgm:'+_t+_m.group(4); continue
    _h=_h.replace(_ca.group(0),_la.group(0),1)
    _hu=re.search(r"hu:\d",_t.split('}')[0])
    if _hu:
        _h=re.sub(r"hu:\d",_hu.group(0),_h,1) if re.search(r"hu:\d",_h) else _h.replace('lab:{}','lab:{},'+_hu.group(0),1)
    _t=_t.replace(_la.group(0),'',1).replace('{,','{').replace(',,',',').replace(',}','}')
    _L[_i]=_m.group(1)+_h+'lgm:'+_t+_m.group(4)
s=s[:_a]+'\n'.join(_L)+s[_e:]
s=s.replace(',lgm:{}','')
open(P,'w').write(s)
# niente «Galassia esplorata» sulle carte: confonde
s=open(P).read()
_a=s.index('const MAPS={'); _e=s.index('\n};',_a)
_mb=re.sub(r"'rep\d(_\w+)?',?","",s[_a:_e]).replace(",]","]")
s=s[:_a]+_mb+s[_e:]
open(P,'w').write(s)

# guerra civile jedi: Repubblica ritagliata al contorno della carta della guerra
s=open(P).read()
_a=s.index('const MAPS={'); _m=re.search(r"\n 'guerra-civile-jedi':\{c:[^\n]*",s[_a:])
_l=_m.group(0); _n=re.sub(r"'lgr2(_\w+)?'","'lgr2j'",_l)
if _n==_l: MISS.append('gcj lgr2')
s=s[:_a+_m.start()]+_n+s[_a+_m.end():]
open(P,'w').write(s); print('MISS4',MISS)
# Spazio mandaloriano stimato (nessuna fonte ne dà la forma): tolto dalle carte; restano le Conquiste mandaloriane ricalcate dall'Atlas
s=open(P).read()
_a=s.index('const MAPS={'); _e=s.index('\n};',_a)
_mb=re.sub(r"'mand(_\w+)?',?","",s[_a:_e]).replace(",]","]")
s=s[:_a]+_mb+s[_e:]
open(P,'w').write(s)

# aree eliminate a mano da Pietro nell'editor: tolte da tutte le carte
import os
if os.path.exists('/home/claude/build/atlas/manual_drop.json'):
    _D=json.load(open('/home/claude/build/atlas/manual_drop.json'))
    if _D:
        s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _mb=s[_a:_e]
        for _k in _D: _mb=re.sub(r"'%s(_\w+)?L?',?"%re.escape(_k),"",_mb)
        s=s[:_a]+_mb.replace(",]","]")+s[_e:]; open(P,'w').write(s)
# Spazio Hutt secondo la cronologia Legends (vale per canon e Legends: il canon non dà date): l'Impero Hutt nasce dopo il 25.200 BBY
# e smette di dirsi impero entro un secolo dalla sconfitta di Xim (25.096 BBY); poi è Spazio Hutt
s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _mb=s[_a:_e]
def _fixmap(mb,k,f):
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(k),mb)
    if not m: MISS.append('hutt '+k); return mb
    return mb[:m.start()]+f(m.group(0))+mb[m.end():]
_mb=_fixmap(_mb,'mondi-fondatori',lambda l:re.sub(r"'huttemp(_\w+)?'","'hutt1'",l))
s=s[:_a]+_mb+s[_e:]; open(P,'w').write(s); print('MISS5',MISS)
# Ascendenza Chiss: esiste dal 5100 BBY (unione delle Grandi Famiglie) fino all'epoca della Nuova Repubblica: compare in tutte le carte con aree politiche da «L'Ascendenza» in poi
s=open(P).read()
_vv=s[s.index('const VOLS='):]; _vv=_vv[:_vv.index('\n];')]
_ORD=[]
for _x in re.findall(r"\[[^\[\]]*?,(?:'[^']*'|\"[^\"]*\"),'([\w-]+)'",_vv):
    if _x not in _ORD: _ORD.append(_x)
_after=set(_ORD[_ORD.index('ascendenza'):])
_a=s.index('const MAPS={'); _e=s.index('\n};',_a); _L=s[_a:_e].split('\n')
def _addch(m):
    ks=re.findall(r"'([\w-]+)'",m.group(1))
    if not ks or any(k.split('_')[0]=='chiss' for k in ks): return m.group(0)
    return "ar:["+m.group(1)+",'chiss']"
for _i,_l in enumerate(_L):
    _m=re.match(r" '?([\w-]+)'?:\{",_l)
    if _m and _m.group(1) in _after: _L[_i]=re.sub(r"(?<![\w])ar:\[([^\]]+)\]",_addch,_l)
s=s[:_a]+'\n'.join(_L)+s[_e:]; open(P,'w').write(s)

# dopo il 23.900 BBY l'Ammasso di Tion fa parte della Repubblica (The Essential Atlas)
s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _mb=s[_a:_e]
for _k in ['alsakan','grande-manifesto','ordu-aspectu','cataclismi-hutt','mondi-forza','schiavisti']:
    _mb=_fixmap(_mb,_k,lambda l:re.sub(r"'tion(_\w+)?',?","",re.sub(r"'lgr1(_\w+)?'","'lgr1t'",l)).replace(",]","]"))
s=s[:_a]+_mb+s[_e:]; open(P,'w').write(s); print('MISS6',MISS)
# Impero zygerriano: esisteva da migliaia di anni quando la Repubblica lo abbatté: compare dai Mondi fondatori fino alla sua fine
s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _L=s[_a:_e].split('\n')
_Z=set(_ORD[_ORD.index('mondi-fondatori'):_ORD.index('schiavisti')])
def _addz(m):
    ks=re.findall(r"'([\w-]+)'",m.group(1))
    if not ks or any(k.split('_')[0]=='zyg' for k in ks): return m.group(0)
    return "ar:["+m.group(1)+",'zyg']"
for _i,_l in enumerate(_L):
    _m=re.match(r" '?([\w-]+)'?:\{",_l)
    if _m and _m.group(1) in _Z: _L[_i]=re.sub(r"(?<![\w])ar:\[([^\]]+)\]",_addz,_l)
s=s[:_a]+'\n'.join(_L)+s[_e:]; open(P,'w').write(s)
# dopo la guerra civile jedi la Repubblica riconquista lo Spazio Sith (guerra civile sith, 3956 BBY): niente Spazio Sith fino al ritorno dell'Impero nel 3681 BBY
s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _mb=s[_a:_e]
for _k in ['purga-jedi','hydian']:
    _mb=_fixmap(_mb,_k,lambda l:re.sub(r"'sithemp(_\w+)?',?","",l).replace(",]","]"))
s=s[:_a]+_mb+s[_e:]; open(P,'w').write(s); print('MISS7',MISS)

# epoca di The Old Republic: Impero Sith dai mondi noti e Repubblica ridotta; Frontiera (2320-2000 BBY): stessa forma della Repubblica della carta delle Nuove Guerre Sith, per continuità
s=open(P).read(); _a=s.index('const MAPS={'); _e=s.index('\n};',_a); _mb=s[_a:_e]
_mb=_fixmap(_mb,'grande-guerra',lambda l:re.sub(r"'lgr2(_\w+)?'","'lgr2gg'",re.sub(r"'sithemp(_\w+)?'","'sithgg'",l)))
for _k in ['pace-fredda','guerra-galattica','impero-eterno','terza-guerra']:
    _mb=_fixmap(_mb,_k,lambda l:re.sub(r"'lgr2(_\w+)?'","'lgr2cw'",re.sub(r"'sithemp(_\w+)?'","'sithcw'",l)))
_mb=_fixmap(_mb,'frontiera',lambda l:re.sub(r"'lgr2(_\w+)?'","'lgr3f'",l))  # lo Spazio Hutt resta quello piccolo: si allarga dopo il crollo dei Sith
s=s[:_a]+_mb+s[_e:]; open(P,'w').write(s); print('MISS8',MISS)
