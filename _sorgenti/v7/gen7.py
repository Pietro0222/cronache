# Genera i capitoli del Volume VII (L'Ascesa del Primo Ordine) in v7/cap
import json, os
D = '/home/claude/build/v7/cap/'
C = '#E33161'
CH = []

EXTRA={}
def cap(slug, title, part, pres, data, luogo, datalink, src, notes, c, pts, body, lv=6, ar="'nr3'"):
    notes=dict(notes); notes.update(EXTRA.get(slug,{}))
    m = "{c:'%s',col:'%s',pts:[%s],lab:{},lv:%d,ar:[%s]}" % (c, C, ','.join(repr(p) for p in pts), lv, ar)
    meta = dict(title=title, part=part, pres=pres, data=data, luogo=luogo, datalink=datalink, src=src, notes=notes, map=m)
    open(D + slug + '.html', 'w').write('<!--json\n' + json.dumps(meta, ensure_ascii=False) + '\n-->\n' + body.strip('\n') + '\n')
    CH.append((part, slug))

EXTRA={}

def pl(k, t=None): return f'<a class="pl" data-p="{k}">{t or k.capitalize()}</a>'
def nm(k, t): return f'<span class="nm" data-n="{k}">{t}</span>'
def dt(t): return f'<span class="dt">{t}</span>'



# ---------------------------------------------------------------- PARTE I
cap('ordine-bb8', 'La caccia a BB-8', 'I',
 "Una mappa per trovare Luke Skywalker finisce dentro un piccolo droide su Jakku. Per averla il Primo Ordine brucia un villaggio, e un assaltatore che si rifiuta di sparare, una rigattiera e due vecchi contrabbandieri si trovano dalla stessa parte.",
 '34 ABY', 'Jakku, Athulla, Castilon', 'TL#episodio-vii-il-risveglio-della-forza-316',
 [['Star Wars: Episode VII The Force Awakens', 'Star_Wars:_Episode_VII_The_Force_Awakens'], ['Battle of Tuanul', 'Battle_of_Tuanul'], ['Star Wars Battlefront II', 'Star_Wars_Battlefront_II'], ['Star Wars Resistance', 'Star_Wars_Resistance']],
 {'tekka': ['Lor San Tekka', 'Esploratore devoto alla Forza, vecchio amico di Leia e di Luke.'],
  'poe': ['Poe Dameron', 'Il miglior pilota della Resistenza.'],
  'bb8': ['BB-8', 'Il droide astromeccanico di Poe.'],
  'kylo': ['Kylo Ren', 'Il nome assunto da Ben Solo, figlio di Leia e di Han, passato al lato oscuro; apprendista di Snoke.'],
  'phasma': ['Phasma', 'Capitano del Primo Ordine, comandante degli assaltatori.'],
  'finn': ['Finn', 'Il nome che Poe diede all\'assaltatore FN-2187, rapito da bambino dal Primo Ordine.'],
  'rey': ['Rey', 'Rigattiera di Jakku, abbandonata dai genitori da bambina.'],
  'plutt': ['Unkar Plutt', 'Rigattiere di Jakku.'],
  'hux': ['Armitage Hux', 'Generale del Primo Ordine.'],
  'iden': ['Iden Versio', 'Ex comandante della Squadra Inferno, passata alla ribellione dopo Endor.'],
  'resurrection': ['Progetto Resurrection', 'Il piano del Primo Ordine per rapire bambini e farne assaltatori.'],
  'colossus': ['Colossus', 'Stazione di rifornimento sull\'oceano di Castilon, dove Kazuda Xiono faceva la spia per la Resistenza.'],
  'rathtar': ['rathtar', 'Grandi e voraci creature tentacolate.'], 'kaz': ['Kazuda Xiono', 'Pilota della Repubblica diventato spia della Resistenza.'], 'tam': ['Tam Ryvora', 'Meccanica del Colossus, amica di Kaz.']},
 'jakku', ['jakku', 'castilon', 'vardos'], ar="'nr2'",
 body=f'''
    <h2>Tuanul</h2>
    <p class="first">Nel {dt('34 ABY')}, nel villaggio di Tuanul, su {pl('jakku')}, {nm('poe','Poe Dameron')} e il droide {nm('bb8','BB-8')} incontrarono in segreto {nm('tekka','Lor San Tekka')}. Il vecchio esploratore diede loro la chiave per trovare l'ultimo dei Jedi: un frammento di mappa che portava a Luke Skywalker. Solo un Jedi, diceva, poteva riportare l'equilibrio nella galassia.</p>
    <p>Poco dopo arrivarono gli assaltatori del Primo Ordine, guidati da {nm('kylo','Kylo Ren')} e da {nm('phasma','Phasma')}. Il villaggio fu attaccato; Kylo uccise San Tekka con la spada laser, Poe fu catturato, e gli abitanti furono giustiziati e il villaggio bruciato. BB-8 fuggì nel deserto con la mappa. Uno degli assaltatori, FN-2187, alla sua prima battaglia, vide la crudeltà del Primo Ordine contro contadini quasi disarmati e non sparò.</p>

    <h2>La fuga</h2>
    <p>Sullo Star Destroyer <i>Finalizer</i> Kylo entrò con la Forza nella mente di Poe e scoprì che la mappa era nel droide. FN-2187 era deciso a disertare, ma non sapeva pilotare; aiutò Poe a fuggire e insieme rubarono un caccia TIE. Poe, invece di usare la sua matricola, lo chiamò {nm('finn','Finn')}. Il generale {nm('hux','Hux')} fece abbattere il caccia, che precipitò su Jakku; Finn si salvò, e credette Poe morto. Poe si risvegliò da solo fra i relitti e fu raccolto da un rigattiere di passaggio.</p>
    <p>Intanto BB-8 era finito nella rete di un razziatore; lo liberò {nm('rey','Rey')}, una giovane rigattiera che viveva da sola nel deserto. Finn arrivò al mercato di Niima esausto e assetato, e la incontrò. Quando gli assaltatori arrivarono a cercare il droide, Rey e Finn non riuscirono a fuggire a piedi: rubarono dal deposito di {nm('plutt','Unkar Plutt')} una vecchia nave da carico, il <i>Millennium Falcon</i>, e con la bravura di lei al comando e la mira di lui ai cannoni abbatterono i TIE e lasciarono il pianeta.</p>
    <p>Nello spazio il <i>Falcon</i> fu catturato da una nave più grande, l'<i>Eravana</i>. Erano Han Solo e Chewbacca, che stavano trasportando dei {nm('rathtar','rathtar')} e che, vedendo la loro vecchia nave sui sensori, erano venuti a riprendersela. Rubata anni prima da Gannis Ducain, il <i>Falcon</i> era passato di mano in mano prima di tornare da Han. In quel momento salirono a bordo due bande, i Guavian e il Kanjiklub, a riscuotere i debiti di Han; Rey, per sbaglio, liberò i rathtar, e nella confusione i quattro fuggirono con il <i>Falcon</i>. Saputo che BB-8 portava la mappa per trovare Luke, Han accettò di riportare il droide alla Resistenza. La prossima tappa era Takodana.</p>

    <h2>Altri fronti</h2>
    <p>{nm('iden','Iden Versio')}, che con il marito Del Meeko aveva lasciato l'Impero dopo Endor, viveva con la figlia Zay. Il loro amico Shriv Suurgav aveva ritrovato la nave di Del, la <i>Corvus</i>, abbandonata; i tre seguirono le sue tracce fino al mondo di Athulla, dove scoprirono il {nm('resurrection','Progetto Resurrection')}: il Primo Ordine rapiva bambini per farne assaltatori. Sconfissero le navi della sicurezza dell'Ordine e partirono per Vardos, il mondo natale di Iden, dove sembrava portare la pista di Del, di cui non avevano più notizie; Zay rimase in orbita sulla <i>Corvus</i>.</p>
    <p>Sul {nm('colossus','Colossus')}, la stazione di rifornimento di {pl('castilon')} dove il pilota {nm('kaz','Kazuda Xiono')} faceva la spia per la Resistenza, chi criticava il Primo Ordine cominciava a sparire. Gli Assi, i piloti della stazione, furono messi a terra; due di loro, Zia Z e Hype Fazon, fuggirono dalla prigionia dell'Ordine con l'aiuto di Kaz. {nm('tam','Tam Ryvora')}, una meccanica che non si fidava più dei suoi amici, si consegnò al Primo Ordine.</p>
''')

cap('ordine-hosnian', 'Il cataclisma di Hosnian', 'I',
 "Nel castello di Maz Kanata una spada laser chiama Rey. Lo stesso giorno il Primo Ordine accende la sua arma e cancella in un colpo il governo della Nuova Repubblica. La guerra non è più fredda.",
 '34 ABY', 'Takodana, Hosnian Prime, Castilon, Vardos', 'TL#episodio-vii-il-risveglio-della-forza-316',
 [['Star Wars: Episode VII The Force Awakens', 'Star_Wars:_Episode_VII_The_Force_Awakens'], ['Hosnian Cataclysm', 'Hosnian_Cataclysm'], ['Battle of Takodana', 'Battle_of_Takodana'], ['Star Wars Resistance', 'Star_Wars_Resistance']],
 {'maz': ['Maz Kanata', 'Antichissima piratessa, padrona di un castello su Takodana.'],
  'spada': ['la spada di Skywalker', 'La spada laser costruita da Anakin Skywalker e poi usata da Luke, perduta sulla Città delle Nuvole.'],
  'starkiller': ['base Starkiller', 'Un pianeta delle Regioni Ignote trasformato dal Primo Ordine in base e in arma.'],
  'hosnian': ['Hosnian Prime', 'Il pianeta su cui sedeva il Senato della Nuova Repubblica.'],
  'snoke': ['Snoke', 'Il Leader Supremo del Primo Ordine, maestro di Kylo Ren.'],
  'kaz': ['Kazuda Xiono', 'Pilota della Repubblica diventato spia della Resistenza sul Colossus.'],
  'hask': ['Gideon Hask', 'Ex pilota della Squadra Inferno, ora agente del Primo Ordine.'],
  'snap': ['Snap Wexley', 'Pilota e ricognitore della Resistenza.'], 'doza': ['Doza', 'Capitano del Colossus, ex imperiale.'], 'pyre': ['Pyre', 'Comandante del Primo Ordine.']},
 'takodana', ['takodana', 'hosnian', 'starkiller', 'castilon', 'vardos', 'd-qar'], ar="'nr2'",
 body=f'''
    <h2>Il castello di Maz</h2>
    <p class="first">Su {pl('takodana')} Han portò Rey, Finn e BB-8 nel castello di {nm('maz','Maz Kanata')}, una piratessa che conosceva da anni e che avrebbe potuto far arrivare il droide alla Resistenza. Finn ammise a Rey di non aver mai fatto parte della Resistenza e cercò un passaggio con dei mercenari per ricominciare lontano. Rey, sentendo il pianto di un bambino, scese in una sala del castello e trovò in una cassa {nm('spada','la spada laser di Skywalker')}. Al primo tocco ebbe visioni del proprio passato e della caduta di Kylo Ren. Maz le disse di prenderla; spaventata, Rey rifiutò e fuggì nel bosco.</p>

    <h2>Il cataclisma</h2>
    <p>Lo stesso giorno il Primo Ordine accese la sua nuova arma. La {nm('starkiller','base Starkiller')}, un pianeta svuotato e trasformato in cannone, sparò dalle Regioni Ignote. Cinque scie di fuoco attraversarono la galassia, visibili da molti mondi, e colpirono il sistema di Hosnian: furono distrutti Courtsilius, Raysho, Cardota, Hosnian e {nm('hosnian','Hosnian Prime')}, la capitale della Repubblica. Con loro morirono il Cancelliere Villecham, il Senato e gran parte della flotta di difesa della Repubblica. Hux, davanti alle truppe schierate, aveva annunciato l'ultimo giorno della Repubblica.</p>

    <h2>Takodana</h2>
    <p>Avvertiti della presenza del droide, il Primo Ordine e la Resistenza corsero su Takodana. Finn, capito che l'arma era pronta, tornò dagli amici. Maz gli diede la spada di Luke, e lui la usò contro un assaltatore che lo aveva conosciuto, FN-2199, finché Han non lo abbatté con un colpo di blaster. Han, Finn e Chewie furono circondati e catturati; poi arrivarono gli Ala-X di Poe, che era tornato su D'Qar e guidava l'attacco, e li liberarono.</p>
    <p>Rey invece fu raggiunta nel bosco da Kylo, che la paralizzò con la Forza. Capì che lei aveva visto la mappa e la portò via. Quando la battaglia finì, Han rivide Leia, ora generale della Resistenza, dopo anni di separazione. Sulla base Starkiller, dove l'aveva portata, Kylo cercò di entrare nella mente di Rey; lei resistette, e attingendo alla Forza scoprì le sue paure. {nm('snoke','Snoke')}, colpito dal potere della ragazza, ordinò di portargliela.</p>
    <p>Su D'Qar la Resistenza preparò l'attacco. {nm('snap','Snap Wexley')} e Karé Kun fecero una ricognizione sulla base Starkiller, e Snap si salvò solo grazie all'abilità di Karé; ma la loro missione rivelò al Primo Ordine dove fosse la base della Resistenza, che divenne il prossimo bersaglio.</p>

    <h2>Il Colossus</h2>
    <p>Sul Colossus di {pl('castilon')}, {nm('kaz','Kazuda Xiono')} vide la trasmissione di Hux e assistette impotente alla distruzione di Hosnian, dove viveva suo padre. Jarek Yeager affondò la stazione nell'oceano per raggiungere a nuoto il disturbatore di comunicazioni e chiamare Leia; ci riuscì, ma fu arrestato, e Leia non poté mandare aiuto. Allagando la stazione per cacciare gli assaltatori, Kaz e Neeku scoprirono un'iperguida: il Colossus era una nave. Tam Ryvora, interrogata, accettò di entrare nel Primo Ordine come pilota.</p>
    <p>Kaz e Torra liberarono il padre di lei, il capitano {nm('doza','Doza')}, e Yeager. Mentre la stazione emergeva, il comandante del Primo Ordine {nm('pyre','Pyre')} e l'agente Tierny la abbandonarono portandosi via Tam. Gli Assi difesero la piattaforma dai TIE; Zia Z e Hype Fazon tornarono con una navetta rubata, e i pirati di Kragan Gorr arrivarono a dare manforte. Il Colossus saltò nell'iperspazio verso D'Qar, ma senza coordinate complete.</p>
    <p>Su {pl('vardos')} Iden e Shriv trovarono il corpo del protettore Gleb, giustiziato per ordine di Kylo Ren dall'agente {nm('hask','Gideon Hask')}. Iden vide la <i>Corvus</i>, con Zay a bordo, abbattuta da uno Star Destroyer. Lei e Shriv furono presi dal Primo Ordine, e solo allora Iden capì che le strisce di fuoco viste in cielo poco prima erano il cataclisma di Hosnian. Seppe anche che Del era stato catturato e giustiziato da Hask. Hask ordinò di giustiziare anche loro, ma i due fuggirono e ritrovarono Zay, sopravvissuta allo schianto; Iden le disse che era stato Hask a uccidere suo padre. Insieme rubarono due caccia TIE e si infilarono nello Star Destroyer <i>Retribution</i> da un condotto di scarico, poco prima che saltasse nell'iperspazio.</p>
''')

cap('ordine-starkiller', 'La battaglia della base Starkiller', 'I',
 "Per salvare la sua base, la Resistenza deve distruggere un pianeta. Mentre gli Ala-X attaccano dall'alto, Han, Chewbacca e Finn entrano nella base a piedi. Lì Han ritrova suo figlio.",
 '34 ABY', 'Base Starkiller, D\'Qar', 'TL#episodio-vii-il-risveglio-della-forza-316',
 [['Star Wars: Episode VII The Force Awakens', 'Star_Wars:_Episode_VII_The_Force_Awakens'], ['Battle of Starkiller Base', 'Battle_of_Starkiller_Base'], ['Captain Phasma (comic)', 'Captain_Phasma'], ['Star Wars Battlefront II', 'Star_Wars_Battlefront_II']],
 {'starkiller': ['base Starkiller', 'Un pianeta delle Regioni Ignote trasformato dal Primo Ordine in base e in arma.'],
  'oscillatore': ['oscillatore termico', 'L\'impianto che conteneva l\'energia nel cuore del pianeta.'],
  'rivas': ['Sol Rivas', 'Tenente del Primo Ordine che aveva scoperto il tradimento di Phasma.'],
  'jsquad': ['Squadriglia J', 'Un gruppo di allievi piloti della Resistenza.']},
 'starkiller', ['starkiller', 'd-qar'],
 body=f'''
    <h2>Lo scudo</h2>
    <p class="first">La {nm('starkiller','base Starkiller')} sparava assorbendo l'energia di una stella; quando l'avesse finita, avrebbe colpito D'Qar. Nella sala tattica della Resistenza gli ufficiali, con le informazioni raccolte da Snap e Karé e con Finn, che aveva lavorato nella base, trovarono il punto debole: l'{nm('oscillatore','oscillatore termico')} che teneva sotto controllo l'energia del pianeta. Ma prima bisognava abbattere lo scudo.</p>
    <p>Il <i>Falcon</i> uscì dall'iperspazio rasente alla superficie innevata. Han, Chewbacca e Finn entrarono da un tunnel e catturarono Phasma, costringendola ad abbassare lo scudo; poi Finn la gettò nel compattatore di rifiuti. Rey, intanto, aveva usato su un assaltatore un trucco mentale dei Jedi e si era liberata da sola. Prima della caduta della base, Phasma riuscì a entrare nel centro operativo e a cancellare le registrazioni di quello che aveva fatto, lasciando informazioni false.</p>

    <h2>L'attacco</h2>
    <p>Gli Ala-X di Poe attaccarono l'oscillatore, ma i bombardamenti non ne scalfivano la corazza, e i TIE e i cannoni a terra decimarono metà della flotta. Han e Chewbacca piazzarono cariche esplosive a due livelli dell'impianto, mentre Rey e Finn aprivano il portello di manutenzione. In quel momento arrivò Kylo Ren.</p>
    <p>Han lo affrontò su una passerella sospesa sul vuoto e lo chiamò con il suo nome: «Ben». Per un momento sembrò che potesse riportarlo indietro. Ma mentre la base spegneva il sole sopra di loro, Kylo gli trafisse il petto con la spada laser. Chewbacca, disperato, sparò a Kylo e fece esplodere le cariche.</p>
    <p>Nel bosco innevato Kylo raggiunse Rey e Finn. Disarmò Rey e ferì gravemente Finn, che aveva preso la spada di Skywalker. Allora Rey chiamò a sé la spada con la Forza e lo affrontò. Nonostante la sua inesperienza lo ferì, lasciandogli una cicatrice sul volto, finché la terra cominciò a spaccarsi sotto di loro. Poe, nell'ultimo istante prima dello sparo, entrò nella breccia aperta da Chewbacca e colpì l'oscillatore, innescando la reazione a catena. Chewbacca raggiunse con il <i>Falcon</i> Rey e Finn e li portò via; il pianeta implose.</p>

    <h2>Altre battaglie</h2>
    <p>Sullo Star Destroyer <i>Retribution</i> Iden, Zay e Shriv scoprirono che il Primo Ordine aveva arruolato i bambini di interi sistemi e che aveva navi sufficienti per conquistare la galassia. Il droide di Iden scaricò i progetti di un nuovo dreadnought del Primo Ordine. Mentre piazzavano gli esplosivi, Hask li sorprese e prese Zay in ostaggio; lei riuscì a liberarsi, e Iden lo colpì facendolo precipitare nel nucleo del reattore. La nave, con i motori distrutti, uscì dall'iperspazio vicino alla base Starkiller. Iden era stata colpita da un colpo vagante di Hask: prima di morire affidò a Zay il droide e i progetti per la Resistenza.</p>
    <p>Phasma, prima della distruzione della base, diede la caccia al tenente {nm('rivas','Sol Rivas')}, che aveva scoperto il suo tradimento; entrambi fuggirono nello spazio. La {nm('jsquad','Squadriglia J')}, arrivata sulla base per liberare il suo capo, Jo Jerjerrod, lo ritrovò e fuggì con la propria nave mentre il pianeta implodeva. Il Colossus, uscito dall'iperspazio a tre parsec da D'Qar, era senza combustibile e aveva bisogno di riparazioni.</p>
''')

# ---------------------------------------------------------------- PARTE II
cap('ordine-evacuazione', 'La fuga da D\'Qar', 'II',
 "La base Starkiller è distrutta, ma il Primo Ordine trova la Resistenza prima che possa fuggire. Poe vince una battaglia disobbedendo agli ordini e la paga con molte vite; poi un attacco al ponte di comando decapita la Resistenza. Rey, intanto, trova Luke Skywalker.",
 '34 ABY', 'D\'Qar, Ahch-To, Luprora', 'TL#episodio-viii-gli-ultimi-jedi-325',
 [['Star Wars: Episode VIII The Last Jedi', 'Star_Wars:_Episode_VIII_The_Last_Jedi'], ['Evacuation of D\'Qar', 'Evacuation_of_D%27Qar'], ['Captain Phasma (comic)', 'Captain_Phasma']],
 {'ahchto': ['Ahch-To', 'Il pianeta oceanico dove sorgeva il primo tempio dei Jedi.'],
  'paige': ['Paige Tico', 'Mitragliera del bombardiere Cobalt Hammer, sorella di Rose.'],
  'holdo': ['Amilyn Holdo', 'Vice ammiraglio, vecchia amica di Leia.'],
  'supremacy': ['Supremacy', 'L\'enorme nave ammiraglia di Snoke.'],
  'dreadnought': ['dreadnought', 'Una gigantesca nave da guerra del Primo Ordine, armata per bombardare i pianeti.'],
  'rivas': ['Sol Rivas', 'Tenente del Primo Ordine che aveva scoperto il tradimento di Phasma.'], 'rose': ['Rose Tico', 'Tecnica della Resistenza, sorella di Paige.']},
 'd-qar', ['d-qar', 'ahch-to', 'necropolis', 'luprora', 'refnu', 'atterra'],
 body=f'''
    <h2>La mappa completa</h2>
    <p class="first">Dopo la battaglia la Resistenza tornò su D'Qar. Finn fu portato d'urgenza in infermeria. BB-8 mostrò la sua mappa, ma era incompleta; R2-D2, che dalla partenza di Luke era rimasto spento, si risvegliò e rivelò il pezzo mancante. Leia diede a Rey un segnalatore per ritrovare la flotta e la mandò con Chewbacca e R2-D2 a prendere Luke, sul pianeta {nm('ahchto','Ahch-To')}. Durante il viaggio il <i>Falcon</i> dovette fare un atterraggio d'emergenza sul mondo-discarica di {pl('necropolis')}, dove Rey, cercando pezzi di ricambio, liberò con la Forza dei lavoratori ridotti in schiavitù.</p>
    <p>Su Ahch-To Rey trovò Luke e gli tese la spada laser di suo padre. Luke la prese, la gettò dietro le spalle e le disse di andarsene.</p>

    <h2>L'evacuazione</h2>
    <p>Leia sapeva che il Primo Ordine, anche senza la sua base, restava fortissimo, e ordinò di evacuare D'Qar. Le ultime navi della Resistenza che rifornivano i ribelli di Atterra tornarono a Refnu e seppero dalla vice ammiraglio {nm('holdo','Amilyn Holdo')} quello che era successo; Holdo chiese Rose Tico per la squadra della sua nave, separando {nm('rose','Rose')} dalla sorella {nm('paige','Paige')}. Lo Squadrone Nero partì in cerca di alleati.</p>
    <p>Prima che l'evacuazione fosse completa arrivò la flotta del Primo Ordine. Per guadagnare tempo Poe chiamò Hux in una finta trattativa, poi, disobbedendo a Leia, guidò i suoi caccia contro un {nm('dreadnought','dreadnought')} del Primo Ordine. Riuscì a distruggerlo, ma molte navi e bombardieri furono sacrificati: fra i morti ci fu l'intero Squadrone Cobalt, con Paige Tico, che sganciò le bombe con l'ultimo gesto della sua vita. Leia, furiosa, lo schiaffeggiò e lo degradò a capitano.</p>
    <p>La flotta della Resistenza saltò nell'iperspazio, ma il Primo Ordine la ritrovò subito: grazie a un nuovo sistema di tracciamento, la {nm('supremacy','<i>Supremacy</i>')}, l'ammiraglia di Snoke, l'aveva seguita. Kylo, che dopo i rimproveri di Snoke aveva distrutto il suo elmo in un accesso d'ira, e due gregari bombardarono l'hangar e il ponte della <i>Raddus</i>. Molti ufficiali e vecchi eroi, fra cui l'ammiraglio Ackbar, furono risucchiati nello spazio. Anche Leia; ma attingendo alla Forza si spinse fino alla nave, unica sopravvissuta del ponte. Era in coma, e il comando passò a Holdo.</p>
    <p>Lontano da lì, Rivas aveva fatto un atterraggio d'emergenza su {pl('luprora')} ed era stato catturato dagli indigeni R'ora. Phasma convinse i coloni lupr'or a muovere guerra agli R'ora per uccidere Rivas, lo trovò e lo uccise, insieme al pilota che l'aveva accompagnata e che aveva scoperto il suo segreto. Poi tornò sul <i>Finalizer</i>.</p>
''')

cap('ordine-ahch-to', 'L\'ultimo Jedi', 'II',
 "Su un'isola in mezzo all'oceano, Rey cerca di convincere Luke a tornare. Lui le dà tre lezioni e un rifiuto, mentre un legame misterioso unisce lei e Kylo Ren. Finn e Rose, intanto, vanno a cercare un pirata informatico in una città di casinò.",
 '34 ABY', 'Ahch-To, Canto Bight', 'TL#episodio-viii-gli-ultimi-jedi-325',
 [['Star Wars: Episode VIII The Last Jedi', 'Star_Wars:_Episode_VIII_The_Last_Jedi'], ['Canto Bight', 'Canto_Bight'], ['Force dyad', 'Force_dyad'], ['DJ', 'DJ']],
 {'rose': ['Rose Tico', 'Tecnica della Resistenza, sorella di Paige.'],
  'canto': ['Canto Bight', 'Città di casinò sul pianeta Cantonica, frequentata dai ricchi della galassia.'],
  'dj': ['DJ', 'Ladro e pirata informatico, che non si schierava con nessuno.'],
  'testi': ['testi sacri dei Jedi', 'Gli antichissimi libri conservati nell\'albero del primo tempio di Ahch-To.']},
 'ahch-to', ['ahch-to', 'cantonica'],
 body=f'''
    <h2>Tre lezioni</h2>
    <p class="first">Su Ahch-To Rey scoprì in un albero cavo i {nm('testi','testi sacri dei Jedi')}. Disse a Luke di aver visto l'isola nei suoi sogni e che la Resistenza l'aveva mandata a chiedere il suo aiuto; qualcosa si era risvegliato in lei. Luke rifiutò: i Jedi dovevano finire. Fu R2-D2 a fargli cambiare idea, mostrandogli di nuovo il messaggio con cui, tanti anni prima, Leia chiedeva aiuto a Obi-Wan Kenobi. Sentendosi manipolato dal suo vecchio droide, Luke accettò di dare a Rey tre lezioni sui Jedi.</p>
    <p>Nella prima le spiegò la natura della Forza; meditando, Rey sentì il richiamo del lato oscuro, e capì che Luke si era chiuso alla Forza. Nella seconda Luke le disse che l'eredità dei Jedi era fatta di ipocrisia e di fallimenti: un maestro Jedi aveva creato Darth Vader. Rey rispose che era stato un altro Jedi a salvarlo. Luke le raccontò allora della sua scuola e del nipote che era passato al lato oscuro. Nella terza la ingannò fingendo che il villaggio delle custodi dell'isola fosse sotto attacco: era solo una festa, e un vero Jedi, le disse, non si sarebbe immischiato.</p>

    <h2>Il legame</h2>
    <p>A un certo momento Rey e Kylo, lei su Ahch-To e lui sulla <i>Supremacy</i>, sentirono improvvisamente la presenza l'uno dell'altra. Potevano vedersi e parlarsi da un capo all'altro della galassia; Rey, spaventata, gli sparò con il blaster, ma il colpo bucò solo il muro di una capanna. Nessuno dei due capiva da dove venisse quel legame. In altri incontri Kylo le chiese se sapeva perché avesse distrutto il tempio di Luke; Rey gli chiese perché avesse ucciso Han. Kylo le disse che i suoi genitori l'avevano buttata via come spazzatura, e che Luke aveva cercato di ucciderlo perché temeva il suo potere.</p>
    <p>Rey affrontò Luke, che ammise: aveva sentito l'oscurità di Ben e la morte che avrebbe portato, e per un istante aveva pensato di ucciderlo, prima di pentirsene subito. Rey entrò in una grotta del lato oscuro sull'isola sperando di vedere i suoi genitori, ma vide solo la propria immagine riflessa all'infinito. Raccontandolo a Kylo, disse di non essersi mai sentita così sola; le loro mani si toccarono attraverso la Forza, finché Luke non li sorprese. Rey era convinta che ci fosse ancora del buono in Ben. Luke la mise in guardia, ma lei lasciò Ahch-To senza di lui, portando con sé, di nascosto da Luke, i testi sacri.</p>

    <h2>Canto Bight</h2>
    <p>Sulla <i>Raddus</i>, Finn, appena risvegliato, cercò di fuggire per mettere in salvo Rey. Lo fermò {nm('rose','Rose Tico')}, che lo credeva un disertore; quando le spiegò, lei gli raccontò che il Primo Ordine li seguiva grazie a un tracciatore nell'iperspazio, e insieme idearono un piano per disattivarlo sulla <i>Supremacy</i>. Maz Kanata li indirizzò verso un pirata informatico capace di violare i codici del Primo Ordine, a {nm('canto','Canto Bight')}.</p>
    <p>Nella città dei casinò Finn, Rose e BB-8 trovarono il loro uomo, ma furono arrestati per aver parcheggiato la navetta sulla spiaggia. In cella conobbero un altro prigioniero, {nm('dj','DJ')}, che si offrì di aiutarli per un prezzo, e aprì la porta della cella. Fuggirono attraverso le scuderie dei fathier da corsa, liberando gli animali; poi DJ e BB-8 li raccolsero su uno yacht rubato e partirono per la <i>Supremacy</i>. Intanto lo Squadrone Nero, in cerca di alleati nell'Orlo, finì sul pianeta Pastona per errore a eliminare il principale rivale al trono di re Siroc.</p>
''')

cap('ordine-supremacy', 'La sala del trono', 'II',
 "La flotta della Resistenza muore di fame di carburante, e Poe si ribella al suo comandante. Rey si consegna al Primo Ordine per salvare Ben Solo. Nella sala di Snoke, l'allievo uccide il maestro, e la vice ammiraglio Holdo si lancia nell'iperspazio contro la nave ammiraglia.",
 '34 ABY', 'Supremacy, Ahch-To', 'TL#episodio-viii-gli-ultimi-jedi-325',
 [['Star Wars: Episode VIII The Last Jedi', 'Star_Wars:_Episode_VIII_The_Last_Jedi'], ['Holdo Maneuver', 'Holdo_Maneuver'], ['Snoke', 'Snoke']],
 {'pretoriane': ['Guardie Pretoriane', 'Le guardie del corpo di Snoke.'],
  'holdo': ['Amilyn Holdo', 'Vice ammiraglio, al comando della Resistenza dopo il ferimento di Leia.'],
  'crait': ['Crait', 'Pianeta di sale, con una vecchia base della ribellione.']},
 'ahch-to', ['ahch-to', 'crait'],
 body=f'''
    <h2>La lezione di Yoda</h2>
    <p class="first">Su Ahch-To Luke andò a bruciare l'albero con i testi sacri. Gli apparve il suo vecchio maestro, Yoda, come spirito della Forza: il più grande maestro, gli disse, è il fallimento. Poi incendiò l'albero con un fulmine. Luke credette che i libri fossero distrutti.</p>

    <h2>L'ammutinamento</h2>
    <p>{nm('holdo','Holdo')} preparava la salvezza della Resistenza: abbandonare la <i>Raddus</i> su navette da trasporto disarmate e occultate, invisibili ai sensori, e raggiungere una vecchia base ribelle sul pianeta {pl('crait')}. Non spiegò il piano a Poe, che, scoprendo che Holdo faceva rifornire le navette, si convinse che volesse arrendersi. Poe comunicò alla squadra di Finn che servivano tempo e aiuto; poi, disperato, guidò un ammutinamento e prese il comando. Leia si risvegliò dal coma, lo fermò con il blaster stordente e lo fece portare sulle navette. Holdo rimase da sola a pilotare la <i>Raddus</i>.</p>
    <p>Grazie a DJ, Finn, Rose e BB-8 erano saliti sulla <i>Supremacy</i> senza farsi scoprire, ma furono catturati prima di disattivare il tracciatore; solo BB-8 sfuggì. DJ li tradì: in cambio della libertà rivelò al Primo Ordine il piano di evacuazione, e i cannoni dell'Ordine cominciarono a distruggere le navette in fuga verso Crait.</p>

    <h2>Snoke</h2>
    <p>Rey arrivò sulla <i>Supremacy</i> e si consegnò, sperando di riportare Kylo alla luce. Kylo la portò da Snoke, che sostenne di aver creato lui il loro legame. Sicuro di non poter essere tradito, Snoke ordinò al suo allievo di ucciderla. Kylo invece fece ruotare con la Forza la spada di Skywalker accanto a lui e la accese, tagliando Snoke in due. Insieme, Rey e Kylo combatterono e uccisero le {nm('pretoriane','Guardie Pretoriane')} nella sala del trono in fiamme.</p>
    <p>Poi Kylo le chiese di regnare con lui sulla galassia; Rey rifiutò. Entrambi cercarono di prendere la spada con la Forza, e la spada si spezzò in due.</p>
    <p>In quel momento Holdo girò la <i>Raddus</i> contro la <i>Supremacy</i> e saltò nell'iperspazio. L'urto tagliò in due l'ammiraglia e distrusse molti altri Star Destroyer; quella manovra sarebbe stata ricordata come la manovra di Holdo. Holdo morì. Nella confusione Finn e Rose sfuggirono all'esecuzione. Finn affrontò il suo vecchio comandante, Phasma, e la fece cadere da una piattaforma che si sbriciolava nel fuoco; con BB-8 e Rose fuggì su una navetta. Rey prese la navetta personale di Snoke e raggiunse il <i>Falcon</i>.</p>
''')

cap('ordine-crait', 'La battaglia di Crait', 'II',
 "Asserragliati in una vecchia base ribelle, gli ultimi superstiti della Resistenza chiamano aiuto, ma nessuno risponde. Quando tutto sembra perduto, compare Luke Skywalker.",
 '34 ABY', 'Crait, Ikkrukk, Ahch-To', 'TL#episodio-viii-gli-ultimi-jedi-325',
 [['Star Wars: Episode VIII The Last Jedi', 'Star_Wars:_Episode_VIII_The_Last_Jedi'], ['Battle of Crait', 'Battle_of_Crait'], ['Luke Skywalker', 'Luke_Skywalker']],
 {'crait': ['Crait', 'Pianeta di sale, con una vecchia base della ribellione.'],
  'ematt': ['Caluan Ematt', 'Veterano della ribellione, ufficiale della Resistenza.'],
  'vulptex': ['vulptice', 'Creature di Crait simili a volpi, con il pelo di cristallo.']},
 'crait', ['crait', 'ikkrukk', 'ahch-to'],
 body=f'''
    <h2>La base di sale</h2>
    <p class="first">Su {nm('crait','Crait')} i superstiti si barricarono in un vecchio bunker ribelle e lanciarono verso l'Orlo Esterno, con il codice personale di Leia, una richiesta di soccorso. Kylo Ren accusò Rey della morte di Snoke e si proclamò nuovo Leader Supremo. Il Primo Ordine arrivò con un cannone d'assedio, un ariete corazzato capace di sfondare la porta della fortezza. Lo Squadrone Nero, intanto, andava a Grail City, sul pianeta {pl('ikkrukk')}, a cercare alleati; trovò la città sotto attacco del Primo Ordine e si lanciò a difenderla.</p>
    <p>L'ufficiale {nm('ematt','Caluan Ematt')} guidò i soldati nelle trincee scavate nel sale. Una flotta di vecchi speeder arrugginiti, guidati da Poe, con Finn e Rose, uscì contro il cannone; ma i camminatori AT-M6 erano troppo forti, e le perdite furono pesanti. Rey e Chewbacca arrivarono con il <i>Falcon</i>, attirando i TIE lontano dalla fortezza. Finn ignorò l'ordine di ritirata e lanciò il suo speeder contro il cuore del cannone; all'ultimo istante Rose lo urtò con il suo, salvandolo. Il cannone sfondò la porta.</p>

    <h2>Luke</h2>
    <p>La richiesta di aiuto era arrivata in molti luoghi, ma nessuno aveva risposto. Proprio quando Leia perdeva la speranza, comparve Luke. I due fratelli si ritrovarono; poi Luke uscì da solo sulla pianura di sale e sostenne senza un graffio il fuoco di tutti i camminatori. Kylo lo affrontò. Luke era quasi sereno; Kylo, come un animale pronto a colpire, era mosso dall'odio. Il colpo della lama rossa lo attraversò senza ferirlo: Kylo stava combattendo un'immagine. Luke era rimasto su Ahch-To e si era proiettato attraverso la galassia con la Forza, per dare al nipote un'ultima lezione e ai suoi amici il tempo di fuggire.</p>
    <p>Poe capì e guidò i superstiti attraverso i tunnel della vecchia miniera, seguendo le {nm('vulptex','vulptici')} verso un'uscita. Rey sollevò con la Forza le rocce che chiudevano il passaggio, e i fuggiaschi salirono sul <i>Falcon</i>. Su Ahch-To, sfinito, Luke lasciò il suo corpo e divenne uno con la Forza. Il Primo Ordine prese la base, ma il bottino era fatto di vecchia tecnologia e di speeder distrutti.</p>
''')

# ---------------------------------------------------------------- PARTE III
cap('ordine-rinascita', 'La Resistenza rinasce', 'III',
 "I superstiti di Crait stanno tutti sul Millennium Falcon. Leia ricomincia da capo, cercando vecchi amici e nuovi alleati, mentre Kylo Ren, nuovo Leader Supremo, va in cerca dell'eredità del nonno.",
 '34 ABY', 'Ryloth, Corellia, Akiva, Mustafar, Naboo', 'TL#l-eredita-di-vader-2025-il-regno-di-kylo-r-328',
 [['Resistance Reborn', 'Resistance_Reborn'], ['Corellian Fifteen', 'Corellian_Fifteen'], ['Legacy of Vader', 'Legacy_of_Vader'], ['Star Wars Resistance', 'Star_Wars_Resistance']],
 {'yendor': ['Yendor', 'Twi\'lek di Ryloth, vecchio amico di Leia.'],
  'norra': ['Norra Wexley', 'Pilota della ribellione, madre di Snap.'],
  'wedge': ['Wedge Antilles', 'Pilota leggendario della ribellione.'],
  'quindici': ['Quindici di Corellia', 'Un gruppo di prigionieri politici del Primo Ordine.'],
  'collettivo': ['il Collettivo', 'Un\'organizzazione clandestina che commerciava informazioni.'],
  'casterfo': ['Ransolm Casterfo', 'Ex senatore centrista, arrestato ingiustamente anni prima e prigioniero del Primo Ordine.'],
  'nasz': ['Teza Nasz', 'Ex stratega imperiale, passata alla Resistenza.'],
  'vanee': ['Vaneé', 'Il vecchio servitore di Darth Vader, ridotto a una testa tenuta in vita da una macchina.'],
  'alazmec': ['Alazmec di Winsit', 'Una setta che venerava la memoria di Vader e custodiva il suo castello.'],
  'tava': ['Tava Ren', 'Guerriera dei Cavalieri di Ren.'],
  'grandea': ['Grandea', 'Jedi sopravvissuta all\'Ordine 66.']},
 'ryloth', ['ryloth', 'corellia', 'bracca', 'akiva', 'ikkrukk', 'mustafar', 'tatooine', 'naboo', 'd-qar'],
 body=f'''
    <h2>Tutti su una nave</h2>
    <p class="first">Dopo Crait i superstiti della Resistenza stavano tutti a bordo del <i>Millennium Falcon</i>: Leia, Chewbacca, Rey, Finn, Rose, Poe e pochi altri. Leia sapeva per esperienza che un piccolo gruppo di ribelli poteva diventare una forza temibile. Guidò il <i>Falcon</i> su {pl('ryloth')}, dove il vecchio amico {nm('yendor','Yendor')} li accolse in una base provvisoria. I nervi erano tesi: una nuova recluta, Pacer Agoyo, non sopportava di lavorare con l'ex stratega imperiale {nm('nasz','Teza Nasz')}, e Leia e Poe dovettero calmarli. Fu in quei giorni che Leia disse: «Mio padre era Darth Vader. C'è qualcuno che vuole mettere in dubbio la mia lealtà alla Resistenza?»</p>
    <p>Poe fu richiamato ad aiutare lo Squadrone Nero, che era bloccato dal Primo Ordine a Grail City, su {pl('ikkrukk')}; la città fu salvata, ma il suo governo rifiutò di unirsi alla Resistenza. Snap andò su {pl('akiva')} a chiamare dalla pensione la madre, {nm('norra','Norra Wexley')}, e {nm('wedge','Wedge Antilles')}; esitarono, poi accettarono, e dovettero fuggire dal pianeta sotto il fuoco dei simpatizzanti del Primo Ordine. Shriv guidò la nuova Squadriglia Dross sul pianeta-discarica di {pl('bracca')}, dove rubò sei Ala-X destinati alla demolizione.</p>

    <h2>I Quindici di Corellia</h2>
    <p>Un cadetto del Primo Ordine aveva rubato dal datapad del suo superiore l'elenco dei {nm('quindici','Quindici di Corellia')}, prigionieri politici dell'Ordine, insieme ad altri nomi da sorvegliare, e lo aveva venduto al {nm('collettivo','Collettivo')}. Poe e Finn andarono a Coronet City, su {pl('corellia')}, dove l'elenco sarebbe stato messo all'asta in casa di un uomo d'affari, Hasadar Shu. Il Primo Ordine fece irruzione e lo uccise; la vedova, Nifera Shu, si salvò alleandosi con la Resistenza e consegnò a Poe l'elenco e i crediti che riuscì a portare via.</p>
    <p>Wedge, Norra e Snap tornarono su Corellia a liberare i prigionieri. L'ufficiale che li custodiva, Winshur Bratt, fu ucciso da Teza Nasz; un'impiegata del Primo Ordine che Bratt maltrattava, Yama Dex, passò alla Resistenza. Fra i liberati c'era {nm('casterfo','Ransolm Casterfo')}, il vecchio amico e rivale di Leia; undici dei Quindici accettarono di unirsi a loro. Intanto il Primo Ordine scoprì la base di Ryloth e la attaccò. Yendor, che in quei giorni perse una figlia, aiutò la Resistenza a fuggire. Le squadre si riunirono in un rifugio del Collettivo; sull'elenco di Shu c'erano altri nemici del Primo Ordine che Leia sperava di contattare.</p>

    <h2>Il Colossus</h2>
    <p>Il Colossus arrivò sopra D'Qar e trovò un campo di battaglia: la base era distrutta, e con lei il combustibile di cui la stazione aveva bisogno. Kaz ebbe l'idea di prenderlo dal relitto del dreadnought abbattuto da Poe. Ma Tam, con il comunicatore e il messaggio ricevuto da Kaz, aveva permesso al Primo Ordine di rintracciarli; lo Star Destroyer del comandante Pyre si avvicinava. Il Colossus riuscì a fuggire.</p>

    <h2>Il nuovo Leader Supremo</h2>
    <p>Sul <i>Finalizer</i> Kylo Ren mostrò agli ufficiali il corpo tagliato in due di Snoke, accusò Rey della sua morte e pretese la loro fedeltà. Ordinò di costruirgli un trono, mentre Hux, frustrato, cercava di parlargli della flotta. Tormentato dalle visioni dei genitori, dello zio e della ragazza che aveva rifiutato di seguirlo, andò su {pl('mustafar')}, al castello di Vader. Si aprì la strada fra gli {nm('alazmec','Alazmec di Winsit')}, la setta che lo custodiva, e trovò {nm('vanee','Vaneé')}, il vecchio servitore del nonno, ridotto a una testa tenuta in vita da una macchina. Vaneé gli offrì di insegnargli come Vader aveva trasformato il dolore in forza.</p>
    <p>Con Vaneé Kylo andò su {pl('tatooine')}, il mondo di Anakin, dove fu imprigionato per un po' dall'hutt Gardulla, e su {pl('naboo')}, il mondo di Padmé, che il Primo Ordine poi attaccò. Si impadronì di Corellia e cercò una delle ultime sopravvissute all'Ordine 66, la Jedi {nm('grandea','Grandea')}, su un pianeta innevato. Dovette difendersi da {nm('tava','Tava Ren')}, che per guidare i Cavalieri di Ren doveva ucciderlo. Visitò Crait e alcuni vecchi avamposti jedi, come il tempio di Elphrona, e ordinò a Hux di ridurli in macerie.</p>
''')

cap('ordine-alleati', 'In cerca di alleati', 'III',
 "La Resistenza recluta, prende in prestito navi e accumula armi, mentre il Primo Ordine punisce ogni pianeta che le dà ascolto. Su Mon Cala, il mondo dell'ammiraglio Ackbar, Leia scopre che anche gli amici di un tempo hanno paura.",
 '34 ABY', 'Mon Cala, Avedot, Kashyyyk, Ashas Ree, Fondor', 'TL#lealta-330',
 [['Allegiance (comic)', 'Star_Wars:_Allegiance'], ['Star Wars Resistance', 'Star_Wars_Resistance'], ['Mika Grey', 'Mika_Grey']],
 {'aftab': ['Aftab Ackbar', 'Pilota, figlio dell\'ammiraglio Ackbar.'],
  'ri': ['Nossor Ri', 'Capo quarren, generale di Mon Cala.'],
  'echchar': ['Ech-Char', 'Re di Mon Cala.'],
  'mika': ['Mika Grey', 'Archeologa e cacciatrice di tesori sensibile alla Forza.'],
  'kaz': ['Kazuda Xiono', 'Pilota della Resistenza a bordo del Colossus.'],
  'doza': ['Doza', 'Capitano del Colossus.']},
 'mon-cala', ['mon-cala', 'avedot', 'kashyyyk', 'ashas-ree', 'fondor', 'tah-nuhna', 'vendaxa', 'anoat'],
 body=f'''
    <h2>Il terrore del Primo Ordine</h2>
    <p class="first">Il Primo Ordine cominciò a punire chiunque desse ascolto alla Resistenza. Distrusse il pianeta di ghiaccio {pl('tah-nuhna','Tah\'Nuhna')} con tutti i suoi abitanti per aver offerto rifornimenti ai ribelli. Accusò di tradimento la popolazione di {pl('fondor')}, solo perché era stata contattata dalla Resistenza, anche se aveva rifiutato di aiutarla, e si prese i suoi cantieri. Kylo e Hux andarono su {pl('vendaxa')} a cercare la Resistenza; furono attaccati da un acklay e tornarono a mani vuote.</p>
    <p>La Resistenza piantò un campo su {pl('anoat')}. Poe e Finn andarono sulla luna di {pl('avedot')}, dove un vecchio deposito della Repubblica nascondeva una scorta di armi. Inseguiti dai cacciatori di taglie della banda Kendoh, riuscirono a caricare solo le prime casse e fecero esplodere il resto. Sul {pl('kashyyyk')}, nella Foresta Nera, Chewbacca, Nien Nunb e altri combattenti liberarono dei wookiee prigionieri in un accampamento del Primo Ordine e lo misero in fuga.</p>

    <h2>Mon Cala</h2>
    <p>Leia, con Chewbacca, Rey, Rose e C-3PO, portò il <i>Falcon</i> a Dac City, su {pl('mon-cala')}, sperando di ottenere navi. Molti quarren e mon calamari erano ostili; il figlio dell'ammiraglio Ackbar, {nm('aftab','Aftab')}, la accolse a braccia aperte. Un gruppo di quarren fedele al generale {nm('ri','Nossor Ri')}, contrario alla presenza della Resistenza, attaccò la sua squadra, e un protetto di Ri avvertì Hux. Dopo una rissa la delegazione fu chiamata davanti alla Corte di Giustizia: Rey accettò di sfidare in un antico Rito della Sfida un droide di sicurezza armato di una reliquia di guerra. Stava per perdere quando gli amici intervennero e Rose decapitò il droide. Era una violazione delle regole sacre, e il re {nm('echchar','Ech-Char')} bandì la Resistenza.</p>
    <p>Il Primo Ordine circondò Mon Cala. Un quarren piazzò un esplosivo sulla navetta di Leia; Rey usò la Forza per proteggere i compagni. Alla fine Nossor Ri, per rimediare al tradimento del suo protetto, lanciò una nave mon calamari contro la flotta dell'Ordine e si sacrificò; la Resistenza fuggì con un gruppo di nuove reclute, fra cui Aftab Ackbar.</p>

    <h2>Reliquie e mercenari</h2>
    <p>Su {pl('ashas-ree','Ashas Ree')}, nell'Orlo Esterno, la cacciatrice di tesori {nm('mika','Mika Grey')} rimase intrappolata in un tempio della Forza mentre cercava una reliquia dei Sith nascosta sotto l'edificio. Kaz, Torra e due ragazzi la trovarono e ne restarono intrappolati a loro volta; alla fine fuggirono con la reliquia, e Mika la usò per uccidere i Predoni del Primo Ordine che la seguivano.</p>
    <p>Il Colossus sopravviveva a fatica. Accolse una spia del Primo Ordine, Nena Nalor, che ne mise fuori uso i sistemi e la vendette all'Ordine; fu salvato da riparazioni d'emergenza. La moglie del capitano {nm('doza','Doza')}, Venisa, combattente della Resistenza, fu catturata cercando di raggiungere la famiglia; Tam, che la sorvegliava, la aiutò a fuggire ma non volle andare con lei. In un casinò gli Assi dovettero vedersela con l'hutt Vranki il Blu, che truccava le corse.</p>
''')

cap('ordine-batuu', 'Batuu', 'III',
 "Su un mondo ai confini dello spazio conosciuto, una spia della Resistenza apre un avamposto. Il Primo Ordine lo scopre, e Kylo Ren viene di persona. Intanto il Colossus, braccato, sceglie da che parte stare.",
 '34 ABY', 'Minfar, Batuu, Barabesh, Ajan Kloss', 'TL#galaxy-s-edge-ai-margini-della-galassia-331',
 [['Spark of the Resistance', 'Spark_of_the_Resistance'], ['Galaxy\'s Edge: Black Spire', 'Galaxy%27s_Edge:_Black_Spire'], ['Galaxy\'s Edge: A Crash of Fate', 'Galaxy%27s_Edge:_A_Crash_of_Fate'], ['Battle of Barabesh', 'Battle_of_Barabesh']],
 {'zixon': ['zixon', 'Popolo pacifico del pianeta Minfar.'],
  'vi': ['Vi Moradi', 'Spia della Resistenza, nome in codice Starlight.'],
  'archex': ['Archex', 'Il nome con cui l\'ex capitano Cardinal del Primo Ordine si era unito alla Resistenza.'],
  'oga': ['Oga Garra', 'Padrona della cantina e capo della malavita di Batuu.'],
  'dok': ['Dok-Ondar', 'Collezionista ithoriano di Batuu.'],
  'hondo': ['Hondo Ohnaka', 'Vecchio pirata weequay.'],
  'halcyon': ['Halcyon', 'Nave da crociera di lusso di Chandrila, in servizio da quasi tre secoli.'],
  'izzy': ['Izzy Garsea', 'Giovane contrabbandiera cresciuta in parte su Batuu.'],
  'tam': ['Tam Ryvora', 'Ex meccanica del Colossus, diventata pilota del Primo Ordine.'],
  'pyre': ['Pyre', 'Comandante del Primo Ordine.']},
 'batuu', ['minfar', 'tevel', 'garel', 'varkana', 'batuu', 'aeos', 'barabesh', 'pacara', 'dantooine', 'ajan-kloss'],
 body=f'''
    <h2>Minfar</h2>
    <p class="first">Su {pl('garel')} C-3PO, BB-8 e R2-D2 aiutarono una ragazza a violare le comunicazioni del Primo Ordine. Finn e Poe liberarono il pianeta del bacta, {pl('tevel')}. Rey, Rose, Poe e BB-8, di ritorno da una missione di rifornimento, ricevettero una richiesta di soccorso da {pl('minfar')} e, contro gli ordini, decisero di rispondere. Il <i>Falcon</i> precipitò sul pianeta dopo uno scontro con il Primo Ordine. Gli {nm('zixon','zixon')}, un popolo pacifico, erano minacciati dagli assaltatori del comandante Spiftz, che cercavano un'arma costruita dall'Impero, il Corno dell'Eco, capace di controllarli. Con l'aiuto degli zixon e della scienziata Glenna Kip, che aveva costruito il Corno e ora voleva distruggerlo, i ribelli liberarono i guerrieri asserviti; Poe si infiltrò nell'incrociatore di Spiftz, lo distrusse insieme al Corno e fece esplodere la nave. La Resistenza vinse la battaglia sopra Minfar e si guadagnò l'alleanza degli zixon.</p>

    <h2>Black Spire</h2>
    <p>Leia mandò {nm('vi','Vi Moradi')} e {nm('archex','Archex')}, l'ex capitano Cardinal, ad aprire un avamposto su {pl('batuu')}, un mondo ai margini della galassia. La loro nave precipitò e fu saccheggiata. Vi trovò lavoro presso un rigattiere, cominciò a reclutare abitanti del posto e affrontò il tenente Kath, venuto con un drappello a catturarla; la padrona della cantina, {nm('oga','Oga Garra')}, la mise in gara con lui per trovare un manufatto. Catturata, Vi non rivelò nulla. Archex indossò la sua vecchia armatura rossa di Cardinal e si consegnò a Kath per salvarla; morì quando la navetta del Primo Ordine esplose. Leia promosse Vi capitano.</p>
    <p>Anche la nave da crociera {nm('halcyon','<i>Halcyon</i>')} passò per Batuu. A bordo viaggiavano spie della Resistenza; la nave fu attaccata dal pirata Crimson Jack e poi requisita dal Primo Ordine, che cercava gli agenti. Su Batuu la giovane contrabbandiera {nm('izzy','Izzy Garsea')}, incaricata di consegnare un pacco al collezionista {nm('dok','Dok-Ondar')}, ritrovò l'amico d'infanzia Jules e consegnò il pacco alla Resistenza. Chewbacca aveva prestato il <i>Falcon</i> al pirata {nm('hondo','Hondo Ohnaka')} in cambio di pezzi di ricambio; Hondo lo usò per i suoi affari e lo vendette per finta alla mercenaria Bazine Netal.</p>
    <p>Saputo che su Batuu c'era una base della Resistenza, il Primo Ordine occupò il villaggio di Black Spire, e Kylo Ren venne di persona. Sulla <i>Halcyon</i> Rey e Kylo si scontrarono di nuovo con le spade laser. Finn scoprì che Kylo si avvicinava a Rey; Poe arrivò con i rinforzi e distrusse il presidio del Primo Ordine, e le reclute fuggirono alle rovine dove Vi aveva il suo campo.</p>

    <h2>Il Colossus sceglie</h2>
    <p>Braccato, il Colossus si rifugiò su {pl('aeos','Aeos Prime')}, la cui regina lo protesse. {nm('tam','Tam')}, ormai pilota del Primo Ordine, salvò uno Star Destroyer e fu promossa; ma quando l'Ordine punì gli aeosiani per aver aiutato il Colossus, Tam capì di aver scelto la parte sbagliata. Gli Assi scortarono con la squadriglia Jade della Resistenza nuove reclute da Dantooine, e il capitano Doza annunciò che il Colossus si univa alla Resistenza. Kylo diede al comandante {nm('pyre','Pyre')} un'ultima occasione. Tam e Jace Rucklin portarono Yeager e Kaz prigionieri sullo Star Destroyer <i>Thunderer</i>, nel sistema di {pl('barabesh')}, dove il Colossus si era nascosto; i prigionieri, con l'aiuto di Tam, sabotarono la nave dall'interno. Il <i>Thunderer</i> fu distrutto, con Pyre e Rucklin; Kylo giustiziò con la Forza l'agente Tierny.</p>
    <p>La Resistenza trovò infine una nuova casa su Ajan Kloss, un pianeta di giungla nell'Orlo Esterno, dove un tempo Luke aveva addestrato la sua prima, non ufficiale, allieva: sua sorella. Altre reclute furono catturate mentre andavano verso la base di {pl('pacara')}; Nien Nunb fece in tempo a cancellare i dati di volo.</p>
''')

# ---------------------------------------------------------------- PARTE IV
cap('ordine-palpatine', 'Il ritorno di Palpatine', 'IV',
 "Una voce che tutti credevano spenta da trent'anni annuncia il giorno della vendetta. Kylo Ren la segue fino a Exegol, dove lo aspetta una flotta capace di distruggere i pianeti, al prezzo della vita di Rey.",
 '35 ABY', 'Mustafar, Exegol, Ajan Kloss, Pasaana', 'TL#episodio-ix-l-ascesa-di-skywalker-334',
 [['Star Wars: Episode IX The Rise of Skywalker', 'Star_Wars:_Episode_IX_The_Rise_of_Skywalker'], ['Final Order', 'Final_Order'], ['Sith wayfinder', 'Sith_wayfinder'], ['The Fall of Kylo Ren', 'The_Fall_of_Kylo_Ren']],
 {'palpatine': ['Palpatine', 'L\'Imperatore, Signore Oscuro dei Sith Darth Sidious, creduto morto a Endor.'],
  'eterni': ['Sith Eterni', 'I seguaci dei Sith rimasti su Exegol.'],
  'ordine': ['Ordine Finale', 'La flotta di Star Destroyer armati per distruggere i pianeti, costruita su Exegol.'],
  'segnavia': ['segnavia', 'Un congegno sith che indicava la rotta per Exegol.'],
  'pryde': ['Pryde', 'Generale del Primo Ordine, veterano dell\'Impero.'],
  'cavalieri': ['Cavalieri di Ren', 'I guerrieri del lato oscuro al servizio di Kylo Ren.'],
  'lando': ['Lando Calrissian', 'Vecchio amico di Han, eroe della ribellione.'],
  'ochi': ['Ochi di Bestoon', 'Assassino al servizio dei Sith, morto su Pasaana.']},
 'exegol', ['mustafar', 'exegol', 'pasaana', 'kijimi', 'ajan-kloss'],
 body=f'''
    <h2>Il giorno della vendetta</h2>
    <p class="first">Nel {dt('35 ABY')} una trasmissione raggiunse tutta la galassia. Era la voce di {nm('palpatine','Palpatine')}: il lavoro di generazioni era compiuto, il grande errore era corretto, era arrivato il giorno della vendetta, il giorno dei Sith.</p>
    <p>Nel Primo Ordine Kylo Ren aveva rimesso in riga con la paura i generali Hux e {nm('pryde','Pryde')}, che si contendevano il potere. Ora voleva eliminare ogni minaccia. Su {pl('mustafar')} i suoi soldati sterminarono gli Alazmec, e Kylo recuperò dall'Occhio di Webbish Bog il {nm('segnavia','segnavia')} che era appartenuto a Vader: indicava la rotta per {pl('exegol')}, il mondo nascosto delle Regioni Ignote.</p>
    <p>Su Exegol Palpatine lo aspettava in un corpo clonato e malato, tenuto in vita da una macchina. Kylo capì di essere stato manipolato per tutta la vita: era stato Palpatine, attraverso Snoke e la memoria di Vader, ad alimentare la sua oscurità. Palpatine gli mostrò una flotta di Star Destroyer armati per distruggere i pianeti, l'{nm('ordine','Ordine Finale')}, costruita dai suoi seguaci, i {nm('eterni','Sith Eterni')}, per l'ultima fase del suo piano: un nuovo Impero. Gliela offrì, insieme al trono dei Sith, se avesse ucciso Rey. Kylo accettò. Tornò dai {nm('cavalieri','Cavalieri di Ren')} e si fece riforgiare la maschera. Sullo Star Destroyer <i>Steadfast</i> gettò sul tavolo dei comandanti la testa tagliata di una spia della Resistenza e annunciò che c'era un traditore.</p>

    <h2>Ajan Kloss</h2>
    <p>Su Ajan Kloss Rey continuava ad addestrarsi con Leia. Meditando cercava di sentire i Jedi del passato, senza riuscirci; si allenava con la spada di Luke nella giungla. Una visione la turbò: il trono dei Sith, con lei e Kylo seduti sopra, e una voce che gridava «Exegol». Finn e la sua squadra tornarono da un incontro con un informatore su una colonia di ghiacciai: un traditore nel Primo Ordine faceva sapere che Palpatine era vivo e si trovava su Exegol.</p>
    <p>Dai testi cifrati di Luke, che Rey aveva portato via da Ahch-To, si capiva che per raggiungere Exegol serviva un segnavia. Rey, Poe, Finn, Chewbacca, BB-8 e C-3PO seguirono le tracce di Luke fino al pianeta {pl('pasaana')}, dove anni prima la sua pista si era fermata.</p>

    <h2>Pasaana</h2>
    <p>Su Pasaana capitarono nel pieno della Festa degli Antenati degli Aki-Aki. Rey e Kylo si ritrovarono attraverso la Forza, e Kylo le strappò una collana, regalo di una bambina aki-aki: analizzata, gli disse dove cominciare la caccia. Arrivò {nm('lando','Lando Calrissian')}, che era rimasto sul pianeta da quando aveva cercato con Luke un segnavia sith, e li indirizzò verso il canyon dove era abbandonata la nave di un cacciatore di Jedi. Il Primo Ordine li inseguì nel deserto; i fuggiaschi furono inghiottiti dalle Sabbie Mobili.</p>
    <p>Sotto terra trovarono lo speeder e lo scheletro di {nm('ochi','Ochi di Bestoon')}, il cacciatore. Accanto c'era un pugnale con iscrizioni sith, che recava la posizione del segnavia personale di Palpatine; ma la programmazione di C-3PO gli impediva di tradurre la lingua dei Sith. Rey guarì con la Forza un vexis ferito, che aprì loro una via d'uscita. Puntarono verso la nave di Ochi, la <i>Bestoon Legacy</i>, mentre i Cavalieri di Ren catturavano Chewbacca e lo caricavano su un trasporto.</p>
    <p>Rey sentì Kylo. Gli andò incontro da sola nel deserto e gli abbatté il caccia con la spada di Skywalker. Quando il trasporto si alzò, con Chewbacca e, credevano, il pugnale a bordo, Rey e Kylo cercarono di trattenerlo con la Forza, come la spada nella sala di Snoke. Questa volta Rey perse il controllo: dalle sue dita partì un fulmine, e il trasporto esplose. Credendo di aver ucciso Chewbacca, sconvolta, Rey fuggì con gli altri sulla <i>Bestoon Legacy</i>. Lando cercò di recuperare il <i>Falcon</i>, ma il Primo Ordine lo aveva già preso.</p>
''')

cap('ordine-kef-bir', 'La figlia dei Sith', 'IV',
 "Per decifrare il pugnale la Resistenza sacrifica la memoria di C-3PO. Sulla nave di Kylo Ren Rey scopre di chi è nipote, e fra le rovine della seconda Morte Nera affronta Kylo per l'ultima volta, mentre Leia raccoglie le sue ultime forze per raggiungere il figlio.",
 '35 ABY', 'Kijimi, Kef Bir, Ahch-To', 'TL#episodio-ix-l-ascesa-di-skywalker-334',
 [['Star Wars: Episode IX The Rise of Skywalker', 'Star_Wars:_Episode_IX_The_Rise_of_Skywalker'], ['Kef Bir', 'Kef_Bir'], ['Jannah', 'Jannah'], ['Leia Organa', 'Leia_Organa']],
 {'zorii': ['Zorii Bliss', 'Capo degli Spice Runners di Kijimi, vecchia amica di Poe.'],
  'babu': ['Babu Frik', 'Minuscolo e geniale droidista di Kijimi.'],
  'jannah': ['Jannah', 'Ex assaltatrice, capo di una banda di disertori su Kef Bir.'],
  'pryde': ['Pryde', 'Generale del Primo Ordine, veterano dell\'Impero.'],
  'diade': ['diade nella Forza', 'Un legame fra due persone che nella Forza sono come una sola.'],
  'compagnia': ['Compagnia 77', 'Un reparto di assaltatori che si era ammutinato al Primo Ordine.']},
 'kef-bir', ['kijimi', 'kef-bir', 'ahch-to', 'exegol', 'ajan-kloss'],
 body=f'''
    <h2>Kijimi</h2>
    <p class="first">Per leggere il messaggio sith del pugnale bisognava entrare nella memoria proibita di C-3PO. Poe propose di andare su {pl('kijimi')} da un droidista che conosceva. Sul pianeta, pieno di assaltatori, li fermò una vecchia amica di Poe, {nm('zorii','Zorii Bliss')}, che pensò seriamente di ucciderlo; Rey lo difese, e Zorii li portò dal minuscolo {nm('babu','Babu Frik')}. Babu trovò nei registri del droide le rune; ma estrarle avrebbe cancellato del tutto la memoria di C-3PO. Il droide accettò. Con gli occhi rossi, C-3PO rivelò che il segnavia era su una luna di Endor. BB-8 trovò e riattivò D-O, il droide di Ochi. Zorii regalò a Poe la medaglia di un capitano del Primo Ordine, che permetteva di atterrare su qualunque nave.</p>
    <p>Lo <i>Steadfast</i> arrivò sopra Kijimi, e Rey sentì che Chewbacca era a bordo, vivo: il pugnale era nel trasporto sbagliato. Con la medaglia i quattro atterrarono sulla nave. Finn e Poe liberarono Chewbacca, ma furono catturati. A salvarli fu Hux, che li guidò fino al <i>Falcon</i>, portato a bordo dopo la cattura su Pasaana: era lui la spia nel Primo Ordine, non perché volesse la vittoria della Resistenza, ma perché voleva la sconfitta di Kylo. Per coprirlo, Finn gli sparò a una gamba. Il generale {nm('pryde','Pryde')} capì e lo giustiziò.</p>
    <p>Rey, intanto, era entrata negli alloggi di Kylo e aveva trovato il pugnale. Kylo arrivò attraverso il loro legame nella Forza; si affrontarono con le spade, e lui la costrinse a ricordare la verità sulla sua famiglia. I suoi genitori erano stati uccisi da Ochi per ordine di Palpatine, e lei era la nipote di Palpatine. Lui e Rey erano una {nm('diade','diade nella Forza')}. Kylo le propose ancora di unirsi a lui; Rey rifiutò e saltò sul <i>Falcon</i>, con cui gli amici stavano fuggendo e che passava in quel momento davanti a lei.</p>

    <h2>Kef Bir</h2>
    <p>Il <i>Falcon</i> si schiantò sulla luna oceanica di {pl('kef-bir','Kef Bir')}, uno dei satelliti di Endor. Lì vivevano {nm('jannah','Jannah')} e i suoi compagni, ex assaltatori della {nm('compagnia','Compagnia 77')} che si erano ammutinati durante una battaglia, e che ora montavano gli orbak. Aiutando Finn con il <i>Falcon</i>, Jannah gli raccontò la loro storia. Con il pugnale Rey individuò fra i relitti della seconda Morte Nera il punto dove si trovava il segnavia e lo raggiunse con uno skimmer fra le onde. Nella camera accanto al vecchio trono dell'Imperatore lo trovò, e lo stesso posto le mostrò una visione di sé stessa passata al lato oscuro.</p>
    <p>Kylo l'aveva seguita. Distrusse il segnavia, in modo che senza di lui Rey non potesse arrivare a Exegol. Rey lo attaccò con furia; il duello continuò su un pezzo di relitto scosso dalle onde. Finn tentò di aiutarla, ma lei lo respinse con la Forza per proteggerlo.</p>
    <p>Lontano, su Ajan Kloss, Leia sentì lo scontro. Raccolse le ultime forze per raggiungere il figlio attraverso la Forza, e Kylo sentì la madre pronunciare il nome che gli aveva dato alla nascita: Ben. Poi Leia morì. Kylo lasciò cadere la spada; Rey la afferrò e lo colpì a morte con la sua stessa lama. Sentendo la morte di Leia e pentita di quello che aveva fatto, Rey lo guarì con la Forza, chiudendo anche la cicatrice che gli aveva lasciato sulla base Starkiller. Poi prese il caccia di Kylo e fuggì su Ahch-To.</p>
    <p>Solo sul relitto, Kylo vide il ricordo di suo padre. Parlando con lui ripensò alla sua strada e rinnegò Kylo Ren: gettò in mare la spada rossa e tornò a essere Ben Solo, il figlio di Leia e di Han.</p>

    <h2>L'ultima lezione</h2>
    <p>Su Ahch-To Rey bruciò il caccia di Kylo e gettò la spada di Skywalker nel fuoco. Lo spirito di Luke la afferrò. Le disse che lui e Leia sapevano di chi era nipote, ma avevano scelto di addestrarla lo stesso, convinti che non fosse quello a definirla; affrontare la paura era il destino di un Jedi, e nascondersi avrebbe significato la fine dei Jedi e della Resistenza. Le diede la spada di Leia, e sollevò dall'acqua il suo vecchio Ala-X. Rey partì con le due spade e con il segnavia di Vader, recuperato dal caccia di Kylo.</p>
    <p>Intanto Chewbacca, Poe e Finn tornarono su Ajan Kloss e trovarono la Resistenza in lutto per Leia. Poe fu nominato generale, e nominò Finn generale insieme a lui. L'Ordine Finale si levò dalla superficie di Exegol, con Pryde al comando: per mostrare la sua forza, uno solo dei suoi Star Destroyer, mandato avanti, distrusse Kijimi, e un messaggio ordinò a tutti i mondi di arrendersi.</p>
''')

cap('ordine-exegol', 'La battaglia di Exegol', 'IV',
 "Una flotta di navi di ogni tipo contro l'armata dei Sith. Sotto il cielo di Exegol, Rey e Ben Solo affrontano insieme l'Imperatore, e la galassia insorge.",
 '35 ABY', 'Exegol, Ajan Kloss, Tatooine', 'TL#episodio-ix-l-ascesa-di-skywalker-334',
 [['Star Wars: Episode IX The Rise of Skywalker', 'Star_Wars:_Episode_IX_The_Rise_of_Skywalker'], ['Battle of Exegol', 'Battle_of_Exegol'], ['Rey Skywalker', 'Rey_Skywalker'], ['A Eulogy for Snap', 'A_Eulogy_for_Snap']],
 {'pryde': ['Pryde', 'Generale del Primo Ordine, al comando dell\'Ordine Finale.'],
  'jannah': ['Jannah', 'Ex assaltatrice della Compagnia 77, unita alla Resistenza.'],
  'eterni': ['Sith Eterni', 'I seguaci dei Sith rimasti su Exegol.'],
  'cavalieri': ['Cavalieri di Ren', 'I guerrieri del lato oscuro al servizio di Kylo Ren.']},
 'exegol', ['exegol', 'tatooine', 'ajan-kloss'],
 body=f'''
    <h2>L'ultima battaglia</h2>
    <p class="first">Su Ajan Kloss R2-D2 restituì a C-3PO la sua memoria. I dati di D-O e il segnale dell'Ala-X di Luke, con cui Rey trasmetteva la rotta, guidarono la Resistenza a Exegol. Poe e Finn guidarono l'ultimo briefing. Lando e Chewbacca partirono con il <i>Falcon</i> per i mondi del Nucleo, a chiamare in aiuto la gente; il resto della flotta partì per la battaglia.</p>
    <p>Era un'accozzaglia di piccole navi, fregate antiche, caccia, incrociatori mon calamari e cannoniere wookiee, contro una flotta di Star Destroyer capaci di distruggere pianeti. L'obiettivo era la torre di navigazione: senza il suo segnale gli Star Destroyer non potevano lasciare l'atmosfera di Exegol. {nm('pryde','Pryde')} trasferì il segnale sulla sua nave, lo <i>Steadfast</i>. Finn e {nm('jannah','Jannah')} atterrarono sullo scafo della nave con una squadra e cavalcarono una mandria di orbak, per evitare i guasti alle macchine; BB-8 aprì un portello sullo scafo, e Finn e Jannah gettarono dentro un esplosivo che mise fuori uso il segnale; Pryde ordinò subito di ripristinarlo, e i due rimasero sullo scafo per arrivare al ponte di comando. Ma i caccia della Resistenza cadevano uno dopo l'altro, e fra loro anche quello di Snap Wexley.</p>
    <p>Quando Poe stava per perdere la speranza, il <i>Falcon</i> tornò, con Lando e Chewbacca ai comandi e Wedge Antilles ai cannoni, seguito da un'enorme flotta di navi di ogni tipo: la gente della galassia aveva risposto. I nuovi arrivati colpirono gli Star Destroyer sotto i cannoni. Finn e Jannah distrussero il ponte dello <i>Steadfast</i> con un cannone laser, e Pryde morì quando la nave precipitò. Senza la nave comando, l'Ordine Finale non poteva più partire, e la Resistenza lo finì. Il <i>Falcon</i> raccolse Finn e Jannah mentre lo <i>Steadfast</i> esplodeva.</p>

    <h2>Il trono dei Sith</h2>
    <p>Sotto la superficie, nell'antico tempio dei Sith, Rey si presentò davanti al nonno, circondata dalla folla dei {nm('eterni','Sith Eterni')}. Palpatine voleva che lei lo uccidesse con odio: così il suo spirito sarebbe passato in lei, e avrebbe regnato attraverso di lei. Se avesse rifiutato, la Resistenza sarebbe stata distrutta. Ben Solo arrivò su un caccia recuperato su Kef Bir e si fece strada fino a lei, ma fu circondato dai {nm('cavalieri','Cavalieri di Ren')}. Rey, invece di colpire Palpatine, passò con la Forza a Ben la spada di Skywalker; con la spada di Leia lei combatté le guardie dell'Imperatore, mentre Ben uccideva i Cavalieri.</p>
    <p>Riuniti, Rey e Ben affrontarono Palpatine. Ma la forza della loro diade, involontariamente, lo guarì: si nutrì della loro energia e tornò l'Imperatore di un tempo. Gettò Ben in un crepaccio e scagliò fulmini contro la flotta della Resistenza. Rey, distrutta, chiese aiuto ai Jedi del passato, e le loro voci le risposero. Si rialzò con la spada di Leia in una mano e quella di Skywalker nell'altra, e rimandò contro Palpatine il suo stesso fulmine. L'Imperatore fu distrutto, e con lui il trono e i suoi seguaci.</p>
    <p>Lo sforzo era stato troppo grande, e Rey cadde a terra senza vita. Ben risalì dal crepaccio, la raggiunse e usò la propria forza vitale per riportarla in vita. Si baciarono; poi Ben si accasciò e divenne uno con la Forza. Con lui finiva la stirpe degli Skywalker.</p>

    <h2>La vittoria</h2>
    <p>Mentre le navi dell'Ordine Finale cadevano, Finn vide l'Ala-X di Luke uscire dal crollo: Rey era viva. La flotta tornò su Ajan Kloss. Dappertutto, arrivavano notizie, i cittadini della galassia si sollevavano perché l'Impero non tornasse mai più. Finn, Rey e Poe si riabbracciarono; Maz Kanata diede a Chewbacca la medaglia al valore che Han aveva ricevuto su Yavin. Lando raccontò a Jannah di venire dal sistema di Gold e, scoperto che lei non sapeva da dove venisse, le propose di scoprirlo insieme. Poe ricordò i caduti, fra cui Snap, che aveva combattuto sia a Jakku, la battaglia che aveva chiuso l'Impero, sia a Exegol, quella che aveva chiuso il Primo Ordine.</p>
    <p>Rey e BB-8 andarono con il <i>Falcon</i> su {pl('tatooine')}, alla fattoria dei Lars, dove Luke era cresciuto. Rey seppellì le spade di Leia e di Luke nella sabbia, vicino alla tomba di Shmi Skywalker. Si era costruita una spada sua, dalla lama gialla, usando il suo bastone come impugnatura. A una passante che le chiese il suo nome, mentre gli spiriti di Luke e Leia la guardavano sorridendo, rispose: «Rey Skywalker».</p>
''')
