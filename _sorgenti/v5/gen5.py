# Genera i capitoli del Volume V (L'Era della Ribellione) in v5/cap
import json, os
D = '/home/claude/build/v5/cap/'
C = '#E86F4B'
CH = []

def cap(slug, title, part, pres, data, luogo, datalink, src, notes, c, pts, body, lv=6, ar="'gcw'"):
    m = "{c:'%s',col:'%s',pts:[%s],lab:{},lv:%d,ar:[%s]}" % (c, C, ','.join(repr(p) for p in pts), lv, ar)
    meta = dict(title=title, part=part, pres=pres, data=data, luogo=luogo, datalink=datalink, src=src, notes=notes, map=m)
    open(D + slug + '.html', 'w').write('<!--json\n' + json.dumps(meta, ensure_ascii=False) + '\n-->\n' + body.strip('\n') + '\n')
    CH.append((part, slug))

def pl(k, t=None): return f'<a class="pl" data-p="{k}">{t or k.capitalize()}</a>'
def nm(k, t): return f'<span class="nm" data-n="{k}">{t}</span>'
def dt(t): return f'<span class="dt">{t}</span>'

# ---------------------------------------------------------------- PARTE I
cap('ribellione-speranza', 'Una nuova speranza', 'I',
 "I progetti della Morte Nera arrivano su Tatooine dentro un piccolo droide. Un ragazzo di campagna, un vecchio Jedi in esilio e due contrabbandieri li portano fino alla stazione da battaglia, dove la principessa Leia è prigioniera.",
 '0 BBY', 'Tatooine, Alderaan, Morte Nera', 'TL#episodio-iv-una-nuova-speranza-167',
 [['Star Wars: Episode IV A New Hope', 'Star_Wars:_Episode_IV_A_New_Hope'], ['Luke Skywalker', 'Luke_Skywalker'], ['Destruction of Alderaan', 'Destruction_of_Alderaan']],
 {'tantive': ['Tantive IV', 'La corvetta di Bail Organa, usata da Leia per le missioni dei ribelli.'],
  'devastator': ['Devastator', 'Lo Star Destroyer di Darth Vader.'],
  'leia': ['Leia Organa', 'Principessa di Alderaan e senatrice imperiale, in segreto agente della ribellione.'],
  'luke': ['Luke Skywalker', 'Giovane contadino di Tatooine, cresciuto dagli zii Owen e Beru Lars.'],
  'obiwan': ['Obi-Wan Kenobi', 'Maestro Jedi sopravvissuto all\'Ordine 66, in esilio su Tatooine con il nome di Ben.'],
  'jawa': ['Jawa', 'Piccoli abitanti del deserto di Tatooine, raccoglitori e venditori di rottami e droidi.'],
  'tusken': ['Sabbipodi', 'I predoni nomadi del deserto di Tatooine, detti anche Tusken.'],
  'han': ['Han Solo', 'Contrabbandiere corelliano, capitano del Millennium Falcon.'],
  'chewie': ['Chewbacca', 'Wookiee, socio e copilota di Han Solo.'],
  'tarkin': ['Tarkin', 'Gran moff, comandante della Morte Nera.'],
  'dianoga': ['Dianoga', 'Creatura con tentacoli che vive nei rifiuti delle navi e delle stazioni.']},
 'tatooine', ['tatooine', 'alderaan', 'yavin', 'dantooine'],
 f'''
    <h2>I progetti in fuga</h2>
    <p class="first">I progetti rubati su Scarif erano arrivati a bordo della {nm('tantive','<i>Tantive IV</i>')}, la nave di {nm('leia','Leia Organa')}. Lo Star Destroyer di Darth Vader, il {nm('devastator','<i>Devastator</i>')}, la raggiunse sopra {pl('tatooine')}, la abbordò e la catturò. Prima di essere presa, Leia nascose i piani nella memoria di un piccolo droide astromeccanico, R2-D2, insieme a un messaggio per il maestro Jedi Obi-Wan Kenobi. R2-D2 e il droide protocollare C-3PO fuggirono su una capsula di salvataggio. I cannonieri imperiali non la colpirono: a bordo non c'erano forme di vita.</p>
    <p>Vader interrogò Leia, che fingeva di essere in missione diplomatica, e capì presto che i piani dovevano essere nella capsula. Mandò un distaccamento di soldati sul pianeta a cercarla.</p>

    <h2>Il ragazzo della fattoria</h2>
    <p>Nel deserto i due droidi furono catturati dai {nm('jawa','Jawa')}, che li vendettero a Owen Lars, un coltivatore di umidità. Suo nipote, {nm('luke','Luke Skywalker')}, sognava di lasciare Tatooine per entrare nell'accademia imperiale, ma lo zio voleva che restasse un'altra stagione. Pulendo R2-D2, Luke vide per caso una parte del messaggio di Leia. Quella notte il droide scappò per cercare Kenobi; Luke lo inseguì e fu attaccato dai {nm('tusken','Sabbipodi')}. Lo salvò un vecchio eremita, Ben Kenobi.</p>
    <p>Ben era {nm('obiwan','Obi-Wan Kenobi')}. Raccontò a Luke che suo padre non era stato un navigatore di un mercantile, come diceva lo zio, ma un cavaliere Jedi, ucciso da Darth Vader, e gli diede la sua spada laser. Il messaggio completo di Leia chiedeva a Obi-Wan di portare i piani al padre di lei su Alderaan. Luke rifiutò di seguirlo; ma quando tornò a casa trovò la fattoria bruciata e gli zii uccisi dai soldati che cercavano i droidi. Allora decise di partire con Obi-Wan e di imparare le vie della Forza.</p>

    <h2>Mos Eisley</h2>
    <p>Nella cantina di Mos Eisley, un porto pieno di criminali, Obi-Wan trovò due piloti disposti a portarli su Alderaan senza fare domande: il contrabbandiere {nm('han','Han Solo')} e il suo socio wookiee {nm('chewie','Chewbacca')}. Han aveva un grosso debito con il signore del crimine Jabba l'Hutt e accettò per la ricompensa. Poco prima un cacciatore di taglie, Greedo, aveva cercato di portarlo da Jabba; Han lo aveva ucciso. Inseguito dai soldati imperiali, il <i>Millennium Falcon</i> lasciò il pianeta. Durante il viaggio Obi-Wan cominciò a insegnare a Luke a combattere con la spada laser.</p>

    <h2>La fine di Alderaan</h2>
    <p>Intanto sulla Morte Nera il gran moff {nm('tarkin','Tarkin')} annunciò agli ufficiali che l'Imperatore aveva sciolto il Senato imperiale: d'ora in poi i governatori regionali avrebbero controllato direttamente i loro sistemi, e la paura della stazione avrebbe tenuto in riga i mondi. Per costringere Leia a rivelare dove fosse la base ribelle, Tarkin portò la stazione sopra {pl('alderaan')}, il suo pianeta. Leia indicò {pl('dantooine')}. Tarkin fece fuoco lo stesso, e Alderaan fu distrutto con miliardi di abitanti; molto lontano, Obi-Wan avvertì un grande turbamento nella Forza. Più tardi Tarkin scoprì che la base di Dantooine era abbandonata da tempo e ordinò l'esecuzione della principessa.</p>

    <h2>Sulla Morte Nera</h2>
    <p>Il <i>Falcon</i> uscì dall'iperspazio fra i detriti del pianeta e fu catturato dal raggio traente della stazione. I fuggiaschi si nascosero nei compartimenti segreti della nave; poi Obi-Wan partì da solo per disattivare il raggio. R2-D2 scoprì che Leia era prigioniera a bordo, e Luke convinse Han a salvarla. Travestiti da soldati, con Chewbacca finto prigioniero, raggiunsero il blocco di detenzione e la liberarono. Fu Leia, presi in mano gli eventi, a trovare l'uscita: un buco nel muro che portava a un compattatore di rifiuti. Lì un {nm('dianoga','dianoga')} trascinò Luke sott'acqua, e le pareti cominciarono a chiudersi; C-3PO e R2-D2 fermarono la macchina appena in tempo.</p>
    <p>Vader aveva avvertito nella stazione una presenza che non sentiva da molti anni. Davanti alla nave, Obi-Wan e il suo vecchio allievo si affrontarono per l'ultima volta. Quando vide Luke e Leia arrivare all'hangar, Obi-Wan abbassò la spada e si lasciò colpire: il suo corpo scomparve, e la sua voce disse a Luke di correre. Il <i>Falcon</i> fuggì, abbatté i caccia che lo inseguivano e raggiunse la base segreta dei ribelli su {pl('yavin','Yavin 4')}. Non sapeva di portarsi dietro un segnalatore: Vader lo aveva fatto nascondere a bordo, e la Morte Nera seguiva la nave.</p>
''')

cap('ribellione-yavin', 'La battaglia di Yavin', 'I',
 "Trenta piccoli caccia contro una stazione grande come una luna. Grazie ai progetti rubati i ribelli trovano un punto debole, e un pilota alla sua prima battaglia lo colpisce. L'Impero perde l'arma che doveva renderlo invincibile.",
 '0 BBY', 'Yavin', 'TL#episodio-iv-una-nuova-speranza-167',
 [['Star Wars: Episode IV A New Hope', 'Star_Wars:_Episode_IV_A_New_Hope'], ['Battle of Yavin', 'Battle_of_Yavin'], ['Iden Versio', 'Iden_Versio']],
 {'dodonna': ['Jan Dodonna', 'Generale dell\'Alleanza, al comando della base di Yavin.'],
  'rosso': ['Squadrone Rosso', 'Lo squadrone di caccia Ala-X della base di Yavin.'],
  'alax': ['Ala-X', 'Il caccia stellare principale dell\'Alleanza.'],
  'biggs': ['Biggs Darklighter', 'Pilota ribelle di Tatooine, vecchio amico di Luke.'],
  'wedge': ['Wedge Antilles', 'Pilota corelliano dello Squadrone Rosso.'],
  'iden': ['Iden Versio', 'Pilota imperiale, figlia dell\'ammiraglio Garrick Versio.']},
 'yavin', ['yavin', 'hosnian'],
 f'''
    <h2>Il punto debole</h2>
    <p class="first">Su {pl('yavin','Yavin 4')}, la luna coperta di giungla dove l'Alleanza aveva la sua base fra le rovine di antichi templi, i tecnici analizzarono i progetti. Il generale {nm('dodonna','Jan Dodonna')} spiegò ai piloti il piano: la stazione era difesa contro le grandi navi, non contro i piccoli caccia. In fondo a una lunga trincea si apriva un condotto di scarico termico largo pochi metri; un siluro protonico lanciato lì dentro avrebbe raggiunto il reattore e causato una reazione a catena. Era il difetto che Galen Erso aveva nascosto apposta nel progetto. Luke superò la prova al simulatore e fu assegnato allo {nm('rosso','Squadrone Rosso')} come Rosso Cinque, dove ritrovò il suo vecchio amico {nm('biggs','Biggs Darklighter')}. Han invece prese la ricompensa e si preparò a partire: Luke cercò di convincerlo a restare, ma lui rifiutò.</p>
    <p>La Morte Nera arrivò nel sistema e cominciò a girare intorno al pianeta gassoso per avere la luna sotto tiro. Tarkin, avvertito che l'attacco poteva essere pericoloso, rifiutò di evacuare.</p>

    <h2>L'attacco</h2>
    <p>Trenta caccia, {nm('alax','Ala-X')} dello Squadrone Rosso e Ala-Y dello Squadrone Oro, si lanciarono contro la stazione quando mancavano quindici minuti al momento in cui la luna sarebbe stata sotto tiro. Il cannoneggiamento dalla superficie era inutile contro bersagli così piccoli, e Vader ordinò ai piloti dei TIE di attaccarli uno per uno; lui stesso salì sul suo caccia. Il primo pilota ribelle abbattuto fu Jek Porkins. Il primo attacco alla trincea, guidato dallo Squadrone Oro, fu distrutto da Vader; anche il secondo fallì, e il capo dello Squadrone Rosso, Garven Dreis, cadde.</p>

    <h2>Un colpo su un milione</h2>
    <p>Rimasero Luke, Biggs e {nm('wedge','Wedge Antilles')}. Wedge, colpito, dovette ritirarsi; Biggs fu abbattuto da Vader. Mentre Luke correva nella trincea sentì la voce di Obi-Wan che gli diceva di fidarsi della Forza, e spense il computer di puntamento. Vader, che aveva avvertito la Forza nel pilota, stava per colpirlo quando il <i>Millennium Falcon</i> piombò dall'alto: Han era tornato. Un caccia della scorta esplose, l'altro urtò quello di Vader e lo mandò alla deriva nello spazio. Luke lanciò i siluri, che entrarono nel condotto. Pochi secondi dopo la Morte Nera esplose, e con essa Tarkin e gran parte del suo equipaggio.</p>

    <h2>Dopo la vittoria</h2>
    <p>Fra i caccia imperiali che fuggirono dai rottami c'era quello di {nm('iden','Iden Versio')}, una giovane pilota. Il suo caccia, danneggiato, si schiantò su Yavin 4; Iden riuscì a sfuggire ai ribelli, rubò una loro nave e raggiunse {pl('hosnian','Hosnian Prime')}, dove fu curata in una vasca di bacta. Vader invece fu recuperato da due tenenti imperiali, Ciena Ree e Berisse Saluu, che lo riportarono sul <i>Devastator</i>.</p>
    <p>Sulla luna, nel grande tempio, la principessa Leia consegnò a Luke e a Han le medaglie al valore davanti alle truppe schierate; Chewbacca non ne ebbe una, ma ebbe la sua parte di applausi. Era la prima grande vittoria della ribellione. Per la galassia era anche la prova che l'Impero poteva essere battuto.</p>
''')
print(len(CH))

# ---------------------------------------------------------------- PARTE II
cap('ribellione-superstiti', 'I superstiti di Alderaan', 'II',
 "La base di Yavin non è più segreta, e i ribelli devono lasciarla. Mentre l'Impero crea nuovi reparti per dare loro la caccia, Leia disobbedisce agli ordini per salvare gli ultimi alderaaniani sparsi nella galassia.",
 '0 ABY', 'Yavin, Naboo, Sullust, Cyrkon', 'TL#principessa-leia-170',
 [['Star Wars: Princess Leia', 'Star_Wars:_Princess_Leia'], ['Evaan Verlaine', 'Evaan_Verlaine'], ['Caluan Ematt', 'Caluan_Ematt'], ['Evacuation of Yavin 4', 'Evacuation_of_Yavin_4']],
 {'evaan': ['Evaan Verlaine', 'Pilota di Ala-Y nata su Alderaan, fedele alla casa reale.'],
  'melodico': ['Ordine Melodico', 'Comunità di musicisti alderaaniani che viveva su Naboo.'],
  'junn': ['Lord Junn', 'Nobile di Naboo, vecchio conoscente di Leia.'],
  'ematt': ['Caluan Ematt', 'Ufficiale ribelle, capo di un reparto da ricognizione.'],
  'sloane': ['Rae Sloane', 'Ufficiale della flotta imperiale, ora contrammiraglio.'],
  'nien': ['Nien Nunb', 'Contrabbandiere sullustano, alleato dei ribelli.']},
 'yavin', ['yavin', 'naboo', 'sullust', 'taanab', 'cyrkon'],
 f'''
    <h2>Una base scoperta</h2>
    <p class="first">L'Impero aveva seguito il <i>Millennium Falcon</i> fino a {pl('yavin','Yavin 4')}: la base non era più al sicuro. Il generale Dodonna ordinò di evacuarla, e per settimane i ribelli caricarono uomini e materiali sulle navi della flotta. Anche l'Impero si riorganizzava. Il contrammiraglio {nm('sloane','Rae Sloane')} creò uno squadrone, l'Elica, per intercettare le navi dei profughi alderaaniani; i piloti di caccia di stanza su Axxila seppero della fine della stazione e furono mandati in nuovi reparti. Non tutti gli ufficiali accettarono la nuova guerra: il capitano Lindon Javes, che si rifiutava di uccidere innocenti, disertò.</p>

    <h2>La principessa di ghiaccio</h2>
    <p>Alla cerimonia delle medaglie Leia aveva parlato dei genitori e di Alderaan con calma, quasi senza emozione, e qualcuno cominciò a chiamarla la principessa di ghiaccio. In realtà stava pensando ai sopravvissuti: molti alderaaniani si trovavano altrove quando il pianeta era stato distrutto, e si diceva che l'Impero volesse eliminarli uno per uno. Leia chiese di cercarli, ma Dodonna rifiutò: sulla sua testa c'era una taglia, e doveva restare al sicuro con il comando dell'Alleanza.</p>
    <p>Leia disobbedì. Con {nm('evaan','Evaan Verlaine')}, una pilota di Ala-Y nata su Alderaan, e con R2-D2 prese una navetta e lasciò la luna. Luke e Wedge, mandati a fermarle, furono ingannati da un finto guasto e le lasciarono saltare nell'iperspazio.</p>

    <h2>Naboo e Sullust</h2>
    <p>La prima tappa fu {pl('naboo')}, il mondo dell'Imperatore, dove viveva l'{nm('melodico','Ordine Melodico')}, un gruppo di musicisti alderaaniani. Nella capitale, Theed, Leia si fermò davanti a un murale di Padmé Amidala, l'antica regina del pianeta, senza sapere chi fosse per lei. Un vecchio conoscente, {nm('junn','Lord Junn')}, finse di aiutarle e intanto le tradì; le due donne dovettero farsi strada con le armi fino ai musicisti, che accettarono di seguirle. Junn, smascherato, cedette loro la sua nave in cambio della vita.</p>
    <p>Su {pl('sullust')} trovarono una colonia di alderaaniani, ma i suoi capi diffidavano di Leia, e un'incursione imperiale trasformò l'incontro in una battaglia. Il traditore era nel gruppo stesso: una delle musiciste, Tace, raccontava senza saperlo i loro spostamenti alla sorella Tula, che era un'ufficiale imperiale. In inferiorità numerica, gli alderaaniani furono salvati dall'arrivo di una nave da guerra di Espirion, che distrusse uno Star Destroyer. Alla fine i profughi scelsero Evaan come principessa della loro diaspora, e Leia ringraziò con un'antica onorificenza alderaaniana, le Onde di Calcedonio, il contrabbandiere sullustano {nm('nien','Nien Nunb')}, che li aveva aiutati.</p>

    <h2>Gli Shrike</h2>
    <p>Intanto l'Ufficio per la Sicurezza Imperiale tendeva una trappola agli Shrike, un reparto ribelle da ricognizione, su {pl('taanab')}. Ne sopravvisse soltanto il comandante, {nm('ematt','Caluan Ematt')}, che si nascose sul mondo di {pl('cyrkon')} con informazioni preziose per l'Alleanza. Leia chiese a Han e a Chewbacca, che volevano solo pagare i loro debiti e andarsene, di andarlo a prendere. I due lo trovarono e lo riportarono indietro, inseguiti dagli agenti imperiali. Subito dopo l'Alleanza li mandò in altre missioni, su Umbara e su Kiros, e la loro partenza fu ancora una volta rinviata.</p>
''')

cap('ribellione-inferno', 'La Squadra Inferno', 'II',
 "Per vendicare la Morte Nera l'Impero crea un reparto scelto. La Squadra Inferno si infiltra fra gli ultimi seguaci di Saw Gerrera, scopre chi li informa e li distrugge dall'interno.",
 '0 ABY', 'Arvaka Prime, Jeosyn, Affadar', '',
 [['Battlefront II: Inferno Squad', 'Battlefront_II:_Inferno_Squad'], ['Inferno Squad', 'Inferno_Squad'], ['Iden Versio', 'Iden_Versio'], ['Dreamers', 'Dreamers']],
 {'garrick': ['Garrick Versio', 'Ammiraglio imperiale, padre di Iden.'],
  'hask': ['Gideon Hask', 'Pilota imperiale della Squadra Inferno.'],
  'meeko': ['Del Meeko', 'Tecnico e pilota imperiale della Squadra Inferno.'],
  'seyn': ['Seyn Marana', 'Agente dell\'Ufficio per la Sicurezza Imperiale, esperta di lingue e codici.'],
  'sognatori': ['Sognatori', 'I partigiani di Saw Gerrera sopravvissuti a Jedha.'],
  'mentore': ['il Mentore', 'Il capo misterioso dei Sognatori.']},
 'jeosyn', ['arvaka-prime', 'jeosyn', 'affadar', 'vardos'],
 f'''
    <h2>Un reparto nuovo</h2>
    <p class="first">Dopo Yavin l'ammiraglio {nm('garrick','Garrick Versio')} propose all'Imperatore un reparto di pochi specialisti, capaci di colpire i ribelli prima che colpissero. Lo chiamò Squadra Inferno e lo affidò a sua figlia, Iden Versio, sopravvissuta alla battaglia della Morte Nera. Con lei c'erano tre agenti: i piloti {nm('hask','Gideon Hask')} e {nm('meeko','Del Meeko')}, e {nm('seyn','Seyn Marana')}, dell'Ufficio per la Sicurezza Imperiale. La prima missione si svolse su {pl('arvaka-prime','Arvaka Prime')}: la squadra si infiltrò nel ricevimento di nozze della figlia di un moff, Jaccun Pereez, e recuperò i dati con cui lui voleva ricattare l'Impero per pagare i suoi debiti di gioco.</p>

    <h2>I Sognatori</h2>
    <p>Il bersaglio vero erano i {nm('sognatori','Sognatori')}, i partigiani di Saw Gerrera sopravvissuti alla distruzione di Jedha. Qualcuno dall'interno dell'Impero dava loro informazioni, e i loro attacchi colpivano sempre nel segno. Garrick preparò per ognuno degli agenti una storia di copertura. Meeko e Hask si presentarono come fratelli disertori; Seyn come una schiava da liberare; Iden finse di tradire l'Impero e si fece arrestare, poi salvare. Uno dopo l'altro arrivarono alla base dei Sognatori, nascosta sul lato in ombra di {pl('jeosyn')}.</p>
    <p>A guidarli c'era un uomo che si faceva chiamare {nm('mentore','il Mentore')}. Riconobbe Iden e volle farne la voce dei Sognatori: con lei registrarono messaggi contro l'Impero e attaccarono un impianto di depurazione su {pl('affadar')}, che vendeva acqua avvelenata. Vivendo con i ribelli, gli agenti cominciarono a vederne il lato umano. Ma la missione non cambiò.</p>

    <h2>La caduta dei Sognatori</h2>
    <p>Dopo l'attacco ad Affadar l'Impero seguì un segnalatore fino alla base, e la squadra riuscì a stento a salvarsi. Per non far scoprire i compagni, gli agenti incolparono del tradimento Azen Novaren, un ribelle che lavorava davvero per l'Ufficio per la Sicurezza Imperiale, e i Sognatori lo torturarono a morte. Poco dopo il capo militare dei ribelli mandò un gruppo a far saltare una fabbrica d'armi dove lavoravano degli studenti. Seyn sabotò le bombe; quando i Sognatori cominciarono a sospettare di lei, si tolse la vita per non compromettere la missione.</p>
    <p>Alla fine il Mentore si rivelò a Iden. Era Lux Bonteri, un vecchio separatista che nelle Guerre dei Cloni aveva combattuto al fianco dei ribelli di Onderon e che ora vendeva segreti dell'Impero, ottenuti dalla figliastra che lavorava per il governo. In cambio dell'amnistia, disse, avrebbe consegnato i Sognatori. Iden lo stordì. Contro gli ordini, Hask e Meeko uccisero i Sognatori rimasti, e la squadra lasciò Jeosyn. Il gruppo di Saw Gerrera non esisteva più.</p>
''')

cap('ribellione-canaglie', 'Canaglie e contrabbandieri', 'II',
 "Non tutti combattono per una causa. Lando Calrissian ruba la nave sbagliata, Chewbacca si ritrova in una miniera di schiavi, e Han Solo partecipa a una corsa leggendaria per salvare gli informatori dell'Alleanza.",
 '0 ABY', 'Andelm IV, Dragon Void', 'TL#lando-172',
 [['Star Wars: Lando', 'Star_Wars:_Lando'], ['Imperialis', 'Imperialis'], ['Zarro', 'Zarro'], ['Dragon Void Run', 'Dragon_Void_Run'], ['Loo Re Anno', 'Loo_Re_Anno']],
 {'lando': ['Lando Calrissian', 'Giocatore d\'azzardo e truffatore, vecchio amico e rivale di Han Solo.'],
  'lobot': ['Lobot', 'Socio di Lando, con un impianto cibernetico collegato al cervello.'],
  'toren': ['Papa Toren', 'Signore del crimine.'],
  'chanath': ['Chanath Cha', 'Cacciatrice di taglie al servizio dell\'Imperatore.'],
  'jaum': ['Jaum', 'Signore del crimine che sfruttava una miniera su Andelm IV.'],
  'cracken': ['Airen Cracken', 'Generale dei servizi segreti ribelli.'],
  'loo': ['Loo Re Anno', 'Pilota ammiraglio imperiale, campionessa della corsa.']},
 'andelm', ['andelm', 'dragon-void', 'kudo'],
 f'''
    <h2>La nave dell'Imperatore</h2>
    <p class="first">{nm('lando','Lando Calrissian')} aveva debiti con un signore del crimine, {nm('toren','Papa Toren')}, e accettò di rubare per lui uno yacht imperiale. Con il suo socio {nm('lobot','Lobot')} entrò nella nave e la portò via. Solo dopo scoprirono che era l'<i>Imperialis</i>, la nave personale di Sheev Palpatine, piena di tesori e di antichi oggetti dei Sith. L'Imperatore mandò le sue Guardie Reali e una cacciatrice di taglie, {nm('chanath','Chanath Cha')}, a recuperarla o distruggerla. Lobot fu ferito dalle guardie; Chanath lasciò vivere Lando, ma mise fuori uso le capsule di salvataggio e attivò l'autodistruzione. Lobot riuscì a riattivare le capsule in tempo, ma lo sforzo sovraccaricò il suo impianto. Prima di spegnersi lasciò a Lando un messaggio registrato: gli chiedeva di trovare una causa in cui credere.</p>

    <h2>Chewbacca su Andelm</h2>
    <p>Durante una missione Chewbacca precipitò con il suo Ala-A su {pl('andelm','Andelm IV')}. Lì il criminale {nm('jaum','Jaum')} costringeva gli abitanti a lavorare in una miniera per l'Impero. Una ragazza, Zarro, convinse il wookiee a entrarci per liberare suo padre, Arrax, e gli altri prigionieri. Sopravvissuto a un'esplosione e a un attacco dei soldati imperiali, Chewbacca guidò la fuga dei minatori. Lui e Zarro furono catturati e portati su uno Star Destroyer, ma nel caos rubarono un bombardiere TIE e scapparono. Andelm IV era libero, e Zarro riabbracciò il padre.</p>

    <h2>La corsa del Dragon Void</h2>
    <p>Han non voleva prestare il <i>Falcon</i> all'Alleanza. Leia e il generale {nm('cracken','Airen Cracken')} gli proposero allora un'altra missione: iscriversi alla corsa del Dragon Void, una gara leggendaria che tornava dopo molti anni, e usare le tappe come copertura per raccogliere informatori ribelli in pericolo. Leia andò con lui. Fra un passaggio e l'altro Han e Chewbacca dovettero battere l'Impero sul tempo per raggiungere gli informatori, uno dei quali era un traditore. Al traguardo Han arrivò insieme a una rivale, la pilota imperiale {nm('loo','Loo Re Anno')}, ed entrambi furono dichiarati vincitori.</p>
    <p>Dopo la corsa Han capì da che parte stava, e tornò con l'Alleanza. Fra lui e la principessa era nato qualcosa di più di una collaborazione.</p>
''')

# ---------------------------------------------------------------- PARTE III
cap('ribellione-cymoon', "L'assalto a Cymoon", 'III',
 "Per sfruttare la vittoria di Yavin i ribelli colpiscono la più grande fabbrica d'armi dell'Impero. Ma a Cymoon arriva anche Darth Vader, che riconosce la spada laser di Luke: è quella che un tempo era sua.",
 '0 ABY', 'Cymoon 1, Tatooine', 'TL#star-wars-2015-vol-1-skywalker-colpisce-176',
 [['Star Wars (2015) 1', 'Star_Wars_(2015)_1'], ['Assault on Cymoon', 'Assault_on_Cymoon'], ['Luke Skywalker', 'Luke_Skywalker'], ['Anakin Skywalker', 'Anakin_Skywalker']],
 {'jabba': ['Jabba l\'Hutt', 'Il più potente signore del crimine di Tatooine.'],
  'tagge': ['Cassio Tagge', 'Generale imperiale, nominato gran generale dopo Yavin.'],
  'boba': ['Boba Fett', 'Cacciatore di taglie mandaloriano, figlio clone di Jango Fett.'],
  'krrsantan': ['Krrsantan', 'Cacciatore di taglie wookiee, detto Krrsantan il Nero.']},
 'cymoon', ['cymoon', 'tatooine', 'coruscant'],
 f'''
    <h2>La fabbrica Alfa</h2>
    <p class="first">L'Alleanza voleva colpire prima che l'Impero si riprendesse. Il bersaglio scelto da Leia fu la Fabbrica d'Armi Alfa su {pl('cymoon','Cymoon 1')}, il più grande impianto della galassia per la costruzione di navi e mezzi da guerra. Per entrarci i ribelli intercettarono un emissario di {nm('jabba','Jabba l\'Hutt')}, che doveva trattare una fornitura di armi; Han prese il suo posto, Luke e Leia si travestirono da guardie del corpo. Dentro, mentre Han e Leia minavano la centrale energetica, Luke liberò un gruppo di schiavi che lavoravano nella fabbrica.</p>
    <p>In quel momento arrivò Darth Vader, venuto a sua volta a trattare con gli inviati di Jabba. Luke lo affrontò per vendicare il padre e Obi-Wan, ma non aveva nessuna possibilità: Vader gli strappò di mano la spada laser e stava per ucciderlo quando la riconobbe. Era stata la sua. Han lo salvò sfondando un muro con un camminatore AT-AT rubato. Molti schiavi morirono nella fuga, e Luke, disobbedendo a Leia, tornò indietro con una moto speeder per far esplodere il reattore. La fabbrica saltò in aria e i ribelli fuggirono sul <i>Falcon</i>. Fu una vittoria, ma Luke tornò alla flotta convinto di non essere un Jedi e di essere un pericolo per gli altri.</p>

    <h2>La rabbia di Vader</h2>
    <p>L'Imperatore non perdonò Vader. Era l'unico sopravvissuto della Morte Nera, e l'idea di lasciar fuggire il <i>Falcon</i> con un segnalatore era stata sua. Palpatine lo mise agli ordini del gran generale {nm('tagge','Cassio Tagge')}, che considerava la Morte Nera una follia di Tarkin, e gli ordinò di concludere le trattative con Jabba. Vader non gli disse niente del pilota che aveva sentito nella Forza. Su {pl('tatooine')}, dopo aver minacciato lo Hutt, ottenne da lui due cacciatori di taglie: mandò {nm('boba','Boba Fett')} a cercare il pilota di Yavin e {nm('krrsantan','Krrsantan')} a catturare un agente segreto dell'Imperatore, del quale voleva sapere tutto. Poi si allontanò nel deserto e massacrò un accampamento di Sabbipodi, come aveva fatto da giovane dopo la morte della madre.</p>

    <h2>Ritorno a Tatooine</h2>
    <p>Luke tornò anche lui su Tatooine, nella casa di Obi-Wan, in cerca di risposte. Trovò una cassetta indirizzata a lui; ma Boba Fett lo stava aspettando. Accecato da una granata, Luke si difese con la spada laser, e R2-D2 lo salvò colpendo il cacciatore alla testa proprio con la cassetta. Dentro c'erano i diari di Obi-Wan, che raccontavano i suoi anni di esilio sul pianeta e di come avesse vegliato da lontano su Luke bambino. Boba Fett aveva perso la sua preda, ma aveva scoperto il suo nome. Quando lo riferì a Vader, il Signore Oscuro capì: Luke Skywalker era suo figlio, e l'Imperatore gli aveva mentito.</p>
''')

cap('ribellione-erede', 'Il primo Jedi della Ribellione', 'III',
 "Luke non ha un maestro, ma vuole diventare un Jedi. Fra una missione e l'altra impara da solo a muovere un oggetto con la Forza, perde una compagna e trova su Devaron un antico tempio dei Jedi.",
 '0 ABY', 'Rodia, Denon, Omereth, Devaron', 'TL#l-erede-dei-jedi-175',
 [['Heir to the Jedi', 'Heir_to_the_Jedi'], ['Nakari Kelen', 'Nakari_Kelen'], ['Drusil Bephorin', 'Drusil_Bephorin'], ['Temple of Eedit', 'Temple_of_Eedit'], ['Sarco Plank', 'Sarco_Plank']],
 {'ackbar': ['Gial Ackbar', 'Ammiraglio mon calamari dell\'Alleanza.'],
  'nakari': ['Nakari Kelen', 'Pilota e tiratrice scelta, figlia di un industriale.'],
  'drusil': ['Drusil Bephorin', 'Crittografa givin, prigioniera dell\'Impero.'],
  'givin': ['Givin', 'Specie dalla pelle ossea, famosa per l\'abilità nei calcoli.'],
  'plank': ['Sarco Plank', 'Guida e predatore di reperti, armato di un bastone elettrico.'],
  'farnay': ['Farnay', 'Ragazza devaroniana che aiutò Luke.']},
 'devaron', ['rodia', 'denon', 'omereth', 'devaron', 'fex'],
 f'''
    <h2>La Gemma del Deserto</h2>
    <p class="first">Per l'ammiraglio {nm('ackbar','Gial Ackbar')} Luke partì in missione su {pl('rodia')}, dove doveva aprire una linea segreta di rifornimento di armi. Lo accompagnava {nm('nakari','Nakari Kelen')}, una pilota con una nave veloce, la <i>Gemma del Deserto</i>. Su Rodia una donna del posto gli raccontò dei Jedi e di suo padre, e gli regalò la spada laser di uno zio. Poi Leia e Ackbar gli affidarono un incarico più difficile: liberare da {pl('denon')} {nm('drusil','Drusil Bephorin')}, una crittografa {nm('givin','givin')} capace di violare i codici imperiali, che voleva passare con la ribellione.</p>

    <h2>La forza di muovere</h2>
    <p>Durante i viaggi Luke si esercitava da solo, senza un maestro, cercando di sollevare piccoli oggetti con la Forza. Nakari lo incoraggiava, e fra i due nacque qualcosa di più dell'amicizia. Su Denon ci riuscì per la prima volta. Il piano per far fuggire Drusil funzionò, e la nave sfuggì agli agenti imperiali. Ma su {pl('omereth')} un gruppo di cacciatori di taglie li raggiunse. Nello scontro Luke cercò di usare la Forza per proteggere Nakari da una granata e non ci riuscì: lei morì davanti ai suoi occhi. Luke portò a termine la missione, riaccompagnò Drusil dalla sua famiglia e riportò il corpo di Nakari al padre. Luke sapeva di dovere a lei, al suo incoraggiamento, quel primo successo con la Forza.</p>

    <h2>Il tempio di Eedit</h2>
    <p>Un'altra volta, durante una missione con lo Squadrone Rosso, Luke ebbe la visione di un tempio Jedi su {pl('devaron')}. Ci andò con C-3PO e R2-D2. Per arrivarci si affidò a una guida, {nm('plank','Sarco Plank')}, e a una ragazza del posto, {nm('farnay','Farnay')}. Dentro il tempio di Eedit sentì la voce di Obi-Wan e trovò dei telecomandi da addestramento, simili a quello del <i>Falcon</i>; per giorni si allenò finché non riuscì a superare le prove. All'uscita lo aspettavano i soldati imperiali. Plank lo aiutò a batterli, ma voleva saccheggiare il tempio e lo sfidò: Luke lo sconfisse e lo fece precipitare in un pozzo. A Farnay promise che un giorno sarebbe diventato un vero Jedi e avrebbe ricostruito l'Ordine.</p>
''')

cap('ribellione-vader-aphra', "Vader e la dottoressa Aphra", 'III',
 "Umiliato dall'Imperatore, Vader comincia a costruirsi un potere tutto suo. Con un'archeologa senza scrupoli e due droidi assassini cerca il figlio e combatte i rivali che Palpatine gli ha messo accanto.",
 '0 ABY', 'Geonosis, Anthan, Naboo', 'TL#darth-vader-2015-vol-1-vader-177',
 [['Star Wars: Darth Vader (2015)', 'Star_Wars:_Darth_Vader_(2015)'], ['Chelli Lona Aphra', 'Chelli_Lona_Aphra'], ['Cylo', 'Cylo'], ['Thanoth', 'Thanoth'], ['0-0-0', '0-0-0'], ['BT-1', 'BT-1']],
 {'aphra': ['Chelli Aphra', 'Archeologa e ladra di reperti, esperta di droidi e di armi antiche.'],
  'zero': ['0-0-0', 'Droide protocollare specializzato in torture, detto Tripla Zero.'],
  'bt1': ['BT-1', 'Droide assassino travestito da astromeccanico.'],
  'cylo': ['Cylo', 'Scienziato al servizio dell\'Imperatore, specialista in cibernetica.'],
  'astarte': ['Morit e Aiolin Astarte', 'Gemelli potenziati da Cylo e armati di spade laser.'],
  'karbin': ['Karbin', 'Comandante mon calamari potenziato da Cylo, con quattro braccia meccaniche.'],
  'thanoth': ['Thanoth', 'Ispettore imperiale, investigatore acuto.'],
  'tahn': ['Tahn', 'L\'imbalsamatrice che aveva preparato il corpo di Padmé.']},
 'geonosis', ['geonosis', 'anthan', 'naboo', 'son-tuul', 'shu-torun'],
 f'''
    <h2>Un esercito privato</h2>
    <p class="first">Sotto il controllo di Tagge, Vader decise di procurarsi strumenti che nessuno potesse sorvegliare. Indagando su un gruppo di pirati appoggiati da un sindacato criminale, scoprì che i loro droidi venivano da una certa {nm('aphra','dottoressa Chelli Aphra')}, un'archeologa che commerciava in armi e reperti. La trovò, la salvò da chi voleva arrestarla e la prese al suo servizio. Aphra gli portò due droidi micidiali, il droide protocollare {nm('zero','0-0-0')}, specializzato in torture, e {nm('bt1','BT-1')}, un assassino travestito da astromeccanico. Poi lo guidò su {pl('geonosis')}, dove la regina Karina dei geonosiani, sopravvissuta alla sterilizzazione del pianeta, custodiva una fabbrica di droidi. Vader la tolse alla regina e ne fece la fonte di un esercito personale di droidi commando, fedeli soltanto a lui.</p>

    <h2>I rivali</h2>
    <p>Krrsantan portò a Vader l'agente segreto dell'Imperatore. Si chiamava {nm('cylo','Cylo')}, ed era uno scienziato: Palpatine gli aveva ordinato di creare dei sostituti di Vader. Nel suo laboratorio, in una nebulosa dell'Orlo Esterno, Vader trovò i suoi esperimenti: i gemelli {nm('astarte','Morit e Aiolin Astarte')}, la scienziata Tulon Voidgazer, il comandante {nm('karbin','Karbin')}. Cylo non credeva nella Forza; per lui era una cosa superata. L'Imperatore in persona assistette ai duelli fra Vader e gli esperimenti, e poi ricordò al suo allievo che era stato lui a deluderlo, su Mustafar, costringendolo a cercare altrove.</p>
    <p>Nello stesso periodo Boba Fett gli rivelò il nome del pilota di Yavin. Vader mandò Aphra a cercare la verità, e lei la trovò su {pl('naboo')}, nella villa di {nm('tahn','Tahn')}, l'imbalsamatrice che aveva preparato il corpo di Padmé per il funerale: Padmé non era morta incinta, aveva partorito un figlio vivo, e i Jedi lo avevano portato via.</p>

    <h2>L'ispettore Thanoth</h2>
    <p>Vader finanziava i suoi piani di nascosto. Durante un'operazione contro un'organizzazione criminale, la Son-tuul Pride, che operava su {pl('son-tuul','Son-tuul')}, confiscò un'enorme quantità di crediti e passò ad Aphra le informazioni per rubarli. Tagge, ignaro, gli affidò proprio le indagini sul furto, e gli mise accanto un nuovo assistente, l'ispettore {nm('thanoth','Thanoth')}, un investigatore molto più acuto dei suoi colleghi. Vader dovette correre davanti a lui per cancellare le proprie tracce, uccidendo chiunque potesse fare il nome di Aphra, e alla fine diede la colpa del furto a una cellula ribelle, i Plasma Devils, che distrusse su {pl('anthan')}.</p>
    <p>Su {pl('shu-torun','Shu-Torun')}, un mondo ricco di minerali che non rispettava le quote imposte dall'Impero, Vader fece uccidere il re e i suoi figli dai due droidi, salvando soltanto la principessa Trios. Le consegnò un frammento di Alderaan come ricordo di che cosa succedeva ai mondi che resistevano, e la fece regina di un pianeta ormai fedele all'Impero.</p>
''')

cap('ribellione-nar-shaddaa', 'La luna dei contrabbandieri', 'III',
 "In cerca dei segreti dei Jedi, Luke finisce prigioniero di un signore del crimine su Nar Shaddaa. Han e Leia lo inseguono, con una donna che dice di essere la moglie di Han, mentre una spia ribelle tenta di uccidere l'Imperatore.",
 '0 ABY', 'Nar Shaddaa, Coruscant', 'TL#star-wars-2015-vol-2-resa-dei-conti-sulla--178',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Grakkus Jahibakti Tingi', 'Grakkus_Jahibakti_Tingi'], ['Sana Starros', 'Sana_Starros'], ['Eneb Ray', 'Eneb_Ray']],
 {'grakkus': ['Grakkus', 'Signore del crimine hutt, collezionista di reperti dei Jedi.'],
  'kongo': ['Kongo lo Sventratore', 'Un roggwart, bestia enorme usata nei combattimenti.'],
  'sana': ['Sana Starros', 'Contrabbandiera, vecchia conoscenza di Han.'],
  'eneb': ['Eneb Ray', 'Spia ribelle infiltrata su Coruscant.']},
 'nar-shaddaa', ['nar-shaddaa', 'coruscant', 'tatooine'],
 f'''
    <h2>Il tempio e la luna</h2>
    <p class="first">I diari di Obi-Wan raccontavano storie, non insegnavano a usare la spada o la Forza. Luke decise allora di andare nel vecchio Tempio Jedi di Coruscant per cercare risposte. Per arrivarci gli serviva qualcuno che lo portasse di nascosto, e si fermò su {pl('nar-shaddaa','Nar Shaddaa')}, la luna dei contrabbandieri. Lì un hutt, {nm('grakkus','Grakkus')}, che collezionava reperti dei Jedi, lo fece catturare. Voleva che aprisse gli olocron della sua collezione; e per divertire i suoi clienti lo costrinse a combattere nell'arena contro {nm('kongo','Kongo lo Sventratore')}, un enorme roggwart.</p>

    <h2>La moglie di Han</h2>
    <p>Han e Leia, intanto, cercavano un pianeta per una nuova base. Inseguiti dai caccia TIE, si rifugiarono su un mondo sconosciuto, dove li raggiunse {nm('sana','Sana Starros')}, una contrabbandiera che si presentò come la moglie di Han. Han giurò che era stato uno scherzo finito male; Sana voleva la taglia sulla principessa. Leia la convinse a lavorare per lei, pagandola per aiutarli a salvare Luke. Il segnale di soccorso di R2-D2 portò anche Chewbacca e C-3PO su Nar Shaddaa. Han, Leia e Sana si unirono alla battaglia per liberare Luke, e nella confusione usarono le spade laser della collezione di Grakkus. Nello stesso momento un reparto speciale di Vader, il Vader's Fist, assaltò il palazzo e catturò lo hutt. Luke riuscì a fuggire, ancora una volta inseguito da Boba Fett.</p>

    <h2>Un attentato all'Imperatore</h2>
    <p>Su {pl('coruscant')} la spia ribelle {nm('eneb','Eneb Ray')} era stata incaricata di liberare alcuni senatori imprigionati nella prigione di Arrth-Eno. Durante la missione gli si presentò un'occasione che sembrava unica: l'Imperatore era a pochi passi. Eneb gli sparò, ma era una controfigura. Palpatine, che aveva previsto tutto, fece esplodere una bomba che uccise tutti i detenuti, e la strage fu attribuita ai ribelli. Eneb sopravvisse, convinto che contro l'Impero servisse una violenza ancora più grande.</p>
''')

cap('ribellione-vader-colpito', 'Vader colpito', 'III',
 "Vader trova suo figlio su Vrogas Vas e lo affronta da solo, contro un'intera flotta ribelle. Il Signore Oscuro sopravvive, ma Aphra cade prigioniera, e in una prigione dell'Alleanza una spia ribelle si rivela pericolosa quanto l'Impero.",
 '0 ABY', 'Vrogas Vas, Sunspot', 'TL#vader-colpito-180',
 [['Star Wars: Vader Down', 'Star_Wars:_Vader_Down'], ['Battle of Vrogas Vas', 'Battle_of_Vrogas_Vas'], ['Karbin', 'Karbin'], ['Sunspot Prison', 'Sunspot_Prison']],
 {'karbin': ['Karbin', 'Comandante mon calamari potenziato da Cylo, con quattro braccia meccaniche.'],
  'sunspot': ['Sunspot', 'Prigione dell\'Alleanza su una stazione vicino a una stella.']},
 'vrogas-vas', ['vrogas-vas', 'shu-torun'],
 f'''
    <h2>Un solo caccia</h2>
    <p class="first">Aphra scoprì dove si trovava Luke: su {pl('vrogas-vas','Vrogas Vas')}, un pianeta dove la flotta ribelle aveva fatto tappa. Vader decise di andarci da solo. Uscito dall'iperspazio con il suo caccia TIE, si trovò davanti tre squadroni di Ala-X, e invece di fuggire li attaccò. Ne distrusse due. Luke, alla guida del suo caccia, si lanciò contro di lui per speronarlo: i due apparecchi si scontrarono e precipitarono sul pianeta.</p>
    <p>A terra Vader fu attaccato da un intero reparto ribelle. Respinse i caccia con la Forza, fece esplodere le granate dei commando prima che potessero lanciarle, distrusse un carro con il suo stesso colpo. Quando arrivò Leia alla guida di un altro gruppo, Vader la lasciò parlare con Luke, sperando di farlo venire allo scoperto, e lei ordinò un bombardamento sulla propria posizione pur di colpirlo.</p>

    <h2>La rivalità con Karbin</h2>
    <p>Prima delle bombe arrivò il comandante {nm('karbin','Karbin')}, uno degli esperimenti di Cylo, con le sue truppe: voleva prendersi la vittoria e la cattura del pilota di Yavin. Vader lo sfidò a duello. Lo scontro li portò fra le rovine di un antico tempio dei Jedi, dove Vader sentì per un momento le voci di Qui-Gon Jinn, Obi-Wan e Yoda. Karbin aveva quattro spade laser e capì, prima di morire, che fra Vader e il pilota c'era un legame segreto. Vader lo uccise.</p>
    <p>Intanto Aphra, i suoi droidi e Krrsantan erano scesi per catturare Luke. Lo presero, ma Han e Chewbacca lo liberarono; Chewbacca affrontò Krrsantan, che fu messo fuori combattimento da una scossa di C-3PO. Alla fine fu Aphra a cadere prigioniera dei ribelli. Vader dovette guardare il <i>Millennium Falcon</i> che portava via suo figlio.</p>

    <h2>La prigione di Sunspot</h2>
    <p>Leia portò Aphra a {nm('sunspot','Sunspot')}, una prigione segreta dell'Alleanza dove erano rinchiusi anche criminali di guerra imperiali. La spia Eneb Ray, sopravvissuta all'attentato di Coruscant, assaltò la prigione e uccise i prigionieri imperiali: voleva convincere Leia che solo la violenza avrebbe vinto la guerra. Mentre Luke e Han, impegnati in un traffico di carne di nerf, accorrevano in aiuto, Leia, Sana e Aphra fecero fronte comune e catturarono Eneb. Nel caos ad Aphra fu permesso di fuggire.</p>
''')

cap('ribellione-shu-torun', 'La guerra di Shu-Torun', 'III',
 "I nobili di Shu-Torun si ribellano alla regina imposta da Vader. L'Imperatore manda Vader a schiacciarli insieme a Cylo, ma è una trappola: la fine della partita fra i due rivali arriva su una nave ancora in costruzione, l'Executor.",
 '0 ABY', 'Shu-Torun, Kuat', 'TL#darth-vader-2015-vol-3-la-guerra-di-shu-to-182',
 [['Shu-Torun', 'Shu-Torun'], ['Trios', 'Trios'], ['Aiolin Astarte', 'Aiolin_Astarte'], ['Thanoth', 'Thanoth'], ['Cylo', 'Cylo'], ['Anakin Skywalker', 'Anakin_Skywalker']],
 {'trios': ['Trios', 'Regina di Shu-Torun, insediata da Vader.'],
  'voidgazer': ['Tulon Voidgazer', 'Scienziata del gruppo di Cylo.'],
  'executor': ['Executor', 'La prima delle grandi Super Star Destroyer, ammiraglia di Vader.'],
  'ozzel': ['Kendal Ozzel', 'Ammiraglio imperiale.']},
 'shu-torun', ['shu-torun', 'kuat', 'anthan', 'cosmatanic-steppes'],
 f'''
    <h2>La rivolta dei baroni</h2>
    <p class="first">Su {pl('shu-torun','Shu-Torun')} i baroni delle miniere si ribellarono contro {nm('trios','Trios')}, la regina imposta dall'Impero. L'Imperatore mandò Vader a domare la rivolta e, su richiesta di Tagge, gli affiancò Cylo con i suoi esperimenti: i gemelli Astarte e {nm('voidgazer','Tulon Voidgazer')}. Vader distrusse una cittadella ribelle per dare l'esempio e, in segreto, mandò dei cacciatori di taglie a cercare Aphra, viva o morta. Uno di loro, Beebox, gli portò delle ceneri dicendo che erano le sue; Vader capì l'inganno e lo uccise.</p>
    <p>Durante l'assalto alla cittadella del barone Rubix, Cylo tradì: la trivella da guerra di Vader fu deviata in una vena di roccia e circondata dai nemici. Vader partì con i gemelli per riprendere il contatto con la flotta, e lungo la strada i due lo attaccarono. Aiolin capì che non potevano vincere, ma Morit la spinse nella lava e fuggì da Cylo. Vader la tirò fuori, ancora viva: prima di morire lei gli confermò il tradimento di Cylo, e Vader mise fine alle sue sofferenze. Trios vinse la guerra, fece giustiziare Rubix e mise sua figlia al suo posto.</p>

    <h2>La fine di Thanoth</h2>
    <p>L'ispettore Thanoth trovò Aphra. Ma aveva capito anche chi era davvero Vader, e che cosa stava facendo alle spalle dell'Imperatore. Gli diede appuntamento su {pl('anthan')} e gli disse dove si nascondeva l'archeologa, sulle {pl('cosmatanic-steppes','Steppe Cosmataniche')}; sapeva che dopo quella rivelazione non sarebbe sopravvissuto, e lo ringraziò chiamandolo Anakin. Vader lo uccise. Poi mandò i due droidi e Krrsantan a riportare Aphra.</p>

    <h2>La fine dei giochi</h2>
    <p>L'Imperatore spiegò a Vader che Cylo era stato uno degli scienziati che lo avevano salvato dopo Mustafar; ora era diventato troppo potente, e il tradimento gli dava il pretesto per eliminarlo. Vader inseguì la flotta di Cylo fino ai cantieri di {pl('kuat')}, dove si trovava l'{nm('executor','<i>Executor</i>')}, la prima Super Star Destroyer, non ancora completata. Uccise Voidgazer e Morit. Cylo spense con un dispositivo segreto la sua armatura, e Vader cadde in ginocchio; per qualche istante rivisse Mustafar, combatté contro il giovane Anakin e soffocò l'immagine di Padmé che gli chiedeva di restare con lei. Poi si rialzò e uccise Cylo. Mandò la sua nave contro una stella, distruggendo anche i suoi corpi di ricambio.</p>
    <p>Aphra, riportata a bordo, raccontò all'Imperatore tutti i piani segreti di Vader, tacendo però di Luke. Palpatine non si arrabbiò: il suo allievo aveva dimostrato di saper agire nell'ombra. Vader gettò Aphra da una camera di equilibrio nello spazio, ma i suoi droidi e Krrsantan la recuperarono di nascosto. L'Imperatore degradò Tagge e affidò a Vader il comando dell'<i>Executor</i> e di tutta la flotta. Vader giustiziò Tagge e ordinò all'ammiraglio {nm('ozzel','Kendal Ozzel')} di preparare la nave. Pensava a suo figlio.</p>
''')
print(len(CH))
