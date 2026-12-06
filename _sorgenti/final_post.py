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
addmap('ordine-66',"{c:'coruscant',col:'#3B6FE0',pts:['coruscant','utapau','kashyyyk','felucia','mygeeto','saleucami','cato-neimoidia','kaller','bracca','ilum'],lab:{},lv:6,ar:['cw2r','cw2n','cw2x','cw2c','cw2h']}")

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

open(P,'w').write(s)
print('MANCANTI:',MISS)
