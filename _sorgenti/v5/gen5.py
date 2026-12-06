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

# ---------------------------------------------------------------- PARTE IV
cap('ribellione-harbinger', "L'ultimo volo della Harbinger", 'IV',
 "Per forzare un blocco imperiale i ribelli rubano uno Star Destroyer e fanno credere all'Impero di averlo perso. Un reparto speciale di assaltatori, la Task Force 99, si mette sulle loro tracce.",
 '0 ABY', 'Tureen VII, Skorii-Lei', 'TL#star-wars-2015-vol-4-l-ultimo-volo-della-h-184',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Harbinger', 'Harbinger'], ['SCAR Squadron', 'SCAR_Squadron'], ['Luke Skywalker', 'Luke_Skywalker']],
 {'tf99': ['Task Force 99', 'Reparto scelto di assaltatori imperiali, detto anche Squadrone SCAR.'],
  'kreel': ['Kreel', 'Sergente imperiale, comandante della Task Force 99.'],
  'harbinger': ['Harbinger', 'Star Destroyer imperiale rubato dai ribelli.'],
  'pash': ['Pash Davane', 'Operaia di un cantiere imperiale, simpatizzante dei ribelli.']},
 'tureen', ['tureen', 'vagadarr', 'horox'],
 f'''
    <h2>Il blocco di Tureen</h2>
    <p class="first">L'Alleanza voleva portare aiuti a {pl('tureen','Tureen VII')}, un pianeta stretto dal blocco imperiale. Durante la missione i ribelli si scontrarono con Vader e con un reparto nuovo, la {nm('tf99','Task Force 99')}, formata da assaltatori che avevano perso i compagni sulla Morte Nera e cercavano vendetta. Riuscirono a fuggire, ma C-3PO rimase indietro. Gli aiuti erano arrivati; il problema restava la flotta imperiale, molto più forte della loro.</p>

    <h2>Rubare uno Star Destroyer</h2>
    <p>L'idea fu di prendere all'Impero una delle sue navi. Han, Leia, Luke, Chewbacca, Sana Starros e i droidi si infiltrarono nello Star Destroyer {nm('harbinger','<i>Harbinger</i>')}, che stava per essere smantellato, e ne presero il controllo. Per far credere che fosse andato distrutto espulsero il reattore e lo fecero esplodere: l'Impero non cercò una nave che pensava perduta. Con la <i>Harbinger</i> i ribelli forzarono il blocco di Tureen VII.</p>
    <p>La Task Force 99 non ci cascò. Guidata dal sergente {nm('kreel','Kreel')}, la squadra seguì la nave fino a Tureen e cercò di riprenderla. Luke affrontò Kreel, che combatteva con un bastone elettrico, e usò la Forza per aprire ai compagni la via della fuga. La <i>Harbinger</i> fu sacrificata, ma i ribelli si salvarono.</p>

    <h2>Altre missioni</h2>
    <p>Per recuperare informazioni vitali Leia partì per Skorii-Lei, dove fu ferita; la curò di nascosto {nm('pash','Pash Davane')}, un'operaia del posto. Su {pl('horox','Horox III')} la Task Force 99 attaccò un avamposto ribelle senza lasciare superstiti. Intanto Luke, che continuava ad allenarsi da solo, rileggeva i diari di Obi-Wan: uno raccontava di quando Yoda, decenni prima, aveva scoperto su un pianeta lontano un popolo di bambini che combatteva una guerra senza fine. Era una lezione sul prezzo della guerra, e Luke cominciò a capirla.</p>
''')

cap('ribellione-rur', "L'archeologa e l'Eterno Rur", 'IV',
 "Sopravvissuta a Vader, Aphra torna al suo mestiere e trascina il padre e Luke in due imprese pericolose: risvegliare un'antica intelligenza malvagia e liberare un pianeta da una regina che controlla le menti.",
 '0 ABY', 'Yavin 4, Ktath\'atn', 'TL#dottoressa-aphra-2016-vol-1-aphra-186',
 [['Chelli Lona Aphra', 'Chelli_Lona_Aphra'], ['Korin Aphra', 'Korin_Aphra'], ['Rur', 'Rur'], ['Magna Tolvan', 'Magna_Tolvan'], ['The Screaming Citadel', 'The_Screaming_Citadel']],
 {'korin': ['Korin Aphra', 'Archeologo, padre di Chelli Aphra.'],
  'ordu': ['Ordu Aspectu', 'Antico gruppo dissidente dei Jedi, che cercava l\'immortalità.'],
  'rur': ['Rur', 'Jedi dell\'Ordu Aspectu che si era trasferito in un cristallo, diventando un\'intelligenza artificiale.'],
  'tolvan': ['Magna Tolvan', 'Ufficiale imperiale incaricata di catturare Aphra.'],
  'abersyn': ['simbionti Abersyn', 'Creature parassite che rendono succubi i loro ospiti.']},
 'yavin', ['yavin', 'ktath-atn'],
 f'''
    <h2>Un affare di famiglia</h2>
    <p class="first">Gettata nello spazio da Vader e salvata in segreto dai suoi droidi e da Krrsantan, Aphra tornò a fare l'archeologa per pagare i debiti. Scoprì che il suo dottorato era stato sospeso, e che a farlo sospendere era stato suo padre, {nm('korin','Korin Aphra')}, per costringerla ad aiutarlo. Korin studiava da tutta la vita l'{nm('ordu','Ordu Aspectu')}, un gruppo di Jedi che millenni prima si era staccato dall'Ordine per cercare la vita eterna.</p>
    <p>Su {pl('yavin','Yavin 4')}, dentro il Grande Tempio di Massassi ormai abbandonato dai ribelli, padre e figlia usarono dei cristalli per scoprire dove si trovava la Cittadella di Rur. Lì trovarono l'Eterno {nm('rur','Rur')}, un Jedi dell'Ordu che si era trasferito dentro un cristallo ed era diventato un'intelligenza artificiale. Li seguiva un'ufficiale imperiale, {nm('tolvan','Magna Tolvan')}; quando attaccò, Rur ordinò ai suoi droidi di massacrare gli imperiali. Aphra riuscì a fuggire. Lasciò Tolvan su un mondo dell'Orlo e tenne per sé il vero cristallo di Rur, per venderlo all'asta.</p>

    <h2>La cittadella urlante</h2>
    <p>Per far funzionare il cristallo Aphra aveva bisogno di aiuto, e chiese a Luke di accompagnarla su {pl('ktath-atn',"Ktath'atn")}. Luke accettò malvolentieri: le aveva promesso di parlargli di antichi Jedi. Nella Cittadella urlante regnava una regina che governava con i {nm('abersyn','simbionti Abersyn')}, parassiti capaci di controllare le menti. La regina cercò di impossessarsi di loro; poco dopo arrivarono Leia, Han e Sana, e Han finì ipnotizzato. Allora Aphra infettò Luke con un simbionte, sperando che lo rendesse abbastanza forte da battere la regina. Luke usò la Forza per liberarsi del parassita e uccise la regina; con la sua morte Han tornò in sé.</p>

    <h2>L'asta</h2>
    <p>Rimessa in funzione la mente di Rur, Aphra organizzò un'asta segreta del cristallo. Ma aveva ordinato ai suoi droidi di non uccidere i compratori, e 0-0-0, offeso, avvertì Vader. Poi trasferì Rur in un corpo di droide: l'intelligenza dei Jedi impugnò delle spade laser e cominciò a uccidere i presenti. Vader arrivò, distrusse Rur e prese il cristallo per l'Imperatore. Aphra, ancora una volta, riuscì a scappare.</p>
''')

cap('ribellione-accresker', 'La prigioniera di Accresker', 'IV',
 "Aphra si lega all'ufficiale che doveva arrestarla, finisce in una prigione imperiale piena di spore e, uscita viva da lì, si ritrova con una bomba nel collo. Intanto i ribelli combattono su mille fronti.",
 '1 ABY', 'Accresker, Milvayne, Orlo Intermedio', 'TL#dottoressa-aphra-2016-vol-4-la-prigione-de-194',
 [['Chelli Lona Aphra', 'Chelli_Lona_Aphra'], ['Magna Tolvan', 'Magna_Tolvan'], ['Accresker Jail', 'Accresker_Jail'], ['Cornelius Evazan', 'Cornelius_Evazan'], ['Mid Rim Offensive', 'Mid_Rim_Offensive']],
 {'tolvan': ['Magna Tolvan', 'Ufficiale imperiale incaricata di catturare Aphra.'],
  'hera': ['Hera Syndulla', 'Pilota twi\'lek e generale dell\'Alleanza.'],
  'evazan': ['Cornelius Evazan', 'Chirurgo criminale, ricercato in molti sistemi.'],
  'twilight': ['Compagnia Twilight', 'Reparto di fanteria della ribellione.'],
  'draven': ['Davits Draven', 'Generale dei servizi segreti dell\'Alleanza.'],
  'maz': ['Maz Kanata', 'Antichissima pirata, proprietaria di un castello su Takodana.'],
  'hondo': ['Hondo Ohnaka', 'Pirata weequay.']},
 'milvayne', ['tiferep-major', 'milvayne', 'phorsa-gedd', 'ord-tiddell', 'teth', 'tibrin', 'sarka'],
 f'''
    <h2>Aphra e Tolvan</h2>
    <p class="first">In quel periodo Aphra aveva sempre bisogno di soldi e di nascondigli. Per ricostruire la memoria di 0-0-0 rapì addirittura {nm('hera','Hera Syndulla')}, generale dei ribelli, e la costrinse ad aprirle un archivio. Nello stesso tempo l'ufficiale imperiale {nm('tolvan','Magna Tolvan')}, che avrebbe dovuto catturarla, divenne la sua amante. Dopo due giorni insieme Tolvan la usò per colpire la Son-tuul Pride e poi la fece rinchiudere nella prigione imperiale di Accresker.</p>
    <p>Aphra convinse Tolvan a farla uscire. Ma sotto interrogatorio rivelò che la prigione era infestata da una colonia di spore, che proteggevano il corpo di un Jedi caduto e si servivano della Forza per invadere le menti. L'Impero abbandonò la prigione e la mandò alla deriva verso {pl('tiferep-major','Tiferep Major')}, un pianeta ribelle. Vader la fermò con un raggio traente prima dell'impatto. Per salvarsi, Aphra e Tolvan riscrissero la memoria dell'ufficiale, che raccontò a Vader di aver ucciso l'archeologa.</p>

    <h2>Le bombe di Evazan</h2>
    <p>Uno dei prigionieri di Accresker si rivelò essere {nm('evazan','Cornelius Evazan')}, il chirurgo criminale della cantina di Mos Eisley. Per gioco, che chiamava arte, impiantò ad Aphra e a 0-0-0 due bombe che sarebbero esplose se si fossero allontanati l'uno dall'altra, e fuggì con il suo socio Ponda Baba. Aphra e il droide raggiunsero su {pl('milvayne')} un cibernetico che non li liberò, e restarono con dieci ore di tempo. Combatterono insieme contro gli assaltatori finché due cacciatori di taglie al servizio di Aphra, Nokk e Winloss, disinnescarono le bombe. Durante la fuga 0-0-0 rivelò che Tolvan era passata ai ribelli, e Aphra gli restituì la memoria.</p>

    <h2>Su mille fronti</h2>
    <p>Intanto l'Alleanza lanciava la sua prima grande offensiva, nell'Orlo Intermedio. La {nm('twilight','Compagnia Twilight')}, un reparto di fanteria, combatté su {pl('phorsa-gedd','Phorsa Gedd')}, {pl('ord-tiddell','Ord Tiddell')} e altri mondi. Mon Mothma chiese a Han e Chewbacca di consegnare Grakkus, ancora prigioniero, al generale {nm('draven','Davits Draven')}; durante il viaggio Han ingannò lo hutt e si fece rivelare la sua base segreta su {pl('teth')}. Su {pl('tibrin')} Luke e Leia, sotto copertura, convinsero gli ishi tib a unirsi all'Alleanza, ma Luke fu catturato e Leia dovette travestirsi da ufficiale imperiale per liberarlo da uno Star Destroyer. Su {pl('sarka')}, in missione per procurarsi cristalli per i cannoni laser, i due offesero senza volerlo i loro ospiti e furono marchiati per qualche tempo come criminali.</p>
    <p>Non tutti erano in guerra. Sulla nave da crociera <i>Halcyon</i> Lando Calrissian e il pirata {nm('hondo','Hondo Ohnaka')} aiutarono {nm('maz','Maz Kanata')} a rubare agli imperiali una cassetta piena di gioielli: per Maz il vero tesoro era la cassetta stessa, che anni prima le aveva regalato Chewbacca.</p>
''')

cap('ribellione-jedha', 'Le ceneri di Jedha', 'IV',
 "L'Impero torna sulle rovine di Jedha per estrarre gli ultimi cristalli kyber. I ribelli si alleano con i partigiani di Saw Gerrera per fermarlo, e una regina fedele all'Impero offre a Leia un'alleanza segreta.",
 '1 ABY', 'Jedha', 'TL#star-wars-2015-vol-7-le-ceneri-di-jedha-190',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Benthic', 'Benthic'], ['Kanchar', 'Kanchar'], ['Trios', 'Trios']],
 {'kanchar': ['Kanchar', 'Comandante imperiale.'],
  'trios': ['Trios', 'Regina di Shu-Torun, insediata da Vader.'],
  'benthic': ['Benthic Due Tubi', 'Partigiano tognath, ex compagno di Saw Gerrera.']},
 'jedha', ['jedha', 'shu-torun'],
 f'''
    <h2>Una luna in frantumi</h2>
    <p class="first">Il colpo della Morte Nera aveva distrutto la Città Santa e sconvolto {pl('jedha')}, ma la luna conteneva ancora cristalli kyber. L'Impero tornò per estrarli, guidato dal comandante {nm('kanchar','Kanchar')} e dalla regina {nm('trios','Trios')} di Shu-Torun, il cui popolo era esperto nello scavo. I ribelli arrivarono poco dopo. Sulla luna trovarono gli ultimi partigiani di Saw Gerrera, e fra loro {nm('benthic','Benthic Due Tubi')}, un tognath che non perdonava all'Impero la distruzione della sua gente.</p>

    <h2>La trivella orbitale</h2>
    <p>Gli imperiali usavano un'enorme trivella orbitale per scavare il pianeta. Luke e Benthic si infiltrarono nella macchina e ne disattivarono gli scudi; Han e Leia la distrussero con il <i>Millennium Falcon</i>. Chewbacca riuscì intanto a procurarsi i piani del <i>Leviatano</i>, un gigantesco veicolo minerario che scorticava la crosta del pianeta, e Han lo mise fuori uso facendolo precipitare in un cratere. Distruggere attrezzature imperiali molto costose, disse Han, era la specialità sua e di Luke.</p>

    <h2>L'offerta di Trios</h2>
    <p>Prima che i ribelli lasciassero Jedha, la regina Trios fece a Leia un'offerta inattesa. Aveva visto che cosa l'Impero faceva ai mondi, compreso il suo, e le propose un'alleanza segreta. Leia accettò. Era una decisione che avrebbe avuto conseguenze terribili.</p>
''')

# ---------------------------------------------------------------- PARTE V
cap('ribellione-mako-ta', 'Il tradimento di Mako-Ta', 'V',
 "Leia convince i Mon Calamari a portare le loro grandi navi nella flotta ribelle. Ma il giorno della cerimonia l'Impero attacca: l'Alleanza perde i suoi capi e gran parte delle sue navi, tradita dall'alleata in cui Leia aveva creduto.",
 '1 – 2 ABY', 'Mon Cala, Mako-Ta, Hubin', 'TL#star-wars-2015-vol-9-la-speranza-muore-196',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Lee-Char', 'Lee-Char'], ['Battle of Mako-Ta', 'Battle_of_Mako-Ta'], ['Rogue Squadron', 'Rogue_Squadron']],
 {'leechar': ['Lee-Char', 'Re dei Mon Calamari, prigioniero dell\'Impero.'],
  'raddus': ['Raddus', 'Ammiraglio mon calamari della flotta ribelle.'],
  'mortesq': ['Squadrone della Morte', 'Il gruppo di navi guidato dall\'Executor di Vader.'],
  'ribelle': ['Squadrone Rogue', 'Squadrone di caccia scelto dell\'Alleanza.'],
  'markona': ['Clan Markona', 'Comunità di sopravvissuti sul pianeta Hubin.'],
  'thane': ['Thane', 'Capo del Clan Markona.']},
 'mako-ta', ['mon-cala', 'strokill-prime', 'mako-ta', 'crait', 'yavin'],
 f'''
    <h2>Il re prigioniero</h2>
    <p class="first">La flotta ribelle era piccola. Le navi dei Mon Calamari, grandi incrociatori nati come navi civili, avrebbero potuto cambiare la guerra, ma il loro popolo non voleva combattere senza il suo re, {nm('leechar','Lee-Char')}, prigioniero dell'Impero. Leia chiese aiuto alla regina Trios, che le indicò dove si trovava. I ribelli entrarono in una prigione di massima sicurezza su {pl('strokill-prime','Strokill Prime')}, ma scoprirono che il re era tenuto in vita soltanto dalle macchine. Prima di morire Lee-Char registrò un messaggio per il suo popolo, chiedendogli di ribellarsi. I ribelli fuggirono con il messaggio, e i Mon Calamari portarono le loro navi nell'Alleanza.</p>
    <p>Intanto l'Alleanza cercava un luogo dove fare base. Leia guidò una ricognizione su {pl('crait')}, un pianeta di sale nell'Orlo Esterno, dove la sua squadra si scontrò con la Task Force 99: il pianeta non era adatto.</p>

    <h2>Mako-Ta</h2>
    <p>Le navi mon calamari si radunarono ai cantieri spaziali di {pl('mako-ta','Mako-Ta')} per essere armate. Durante la cerimonia che celebrava il loro ingresso nella flotta, l'Impero colpì. Trios aveva avvertito Vader: con un dispositivo nascosto, le navi ribelli furono disattivate e non poterono saltare nell'iperspazio. Poi lo {nm('mortesq','Squadrone della Morte')}, guidato dall'<i>Executor</i>, attaccò. Il generale Dodonna morì con il suo incrociatore. Molti capi dell'Alleanza furono uccisi o dati per morti, e Leia fu promossa generale.</p>
    <p>Per riattivare la flotta servivano i codici di controllo, e i codici erano sull'<i>Executor</i>. Leia e il generale Draven si infiltrarono nella nave ammiraglia di Vader. Leia fuggì con i codici su un caccia TIE, ma Draven e la sua squadra furono uccisi da Vader. Leia giurò che Trios avrebbe pagato per il suo tradimento.</p>

    <h2>La fuga</h2>
    <p>Dalla battaglia nacque lo {nm('ribelle','Squadrone Rogue')}, uno squadrone di caccia scelto che Luke formò con i piloti sopravvissuti. Han, Leia, Luke e i droidi fuggirono a loro volta da Mako-Ta e arrivarono su Hubin, un pianeta sperduto. Lì vivevano i sopravvissuti del {nm('markona','Clan Markona')}, guidati dal misterioso {nm('thane','Thane')}, che giurava di non avere trasmettitori né navi. Luke si interessò a sua figlia, Tula. La Task Force 99 torturò Sana Starros e scoprì dove si trovavano i ribelli. Thane si sacrificò per lasciarli fuggire, e i ribelli e il clan scapparono rubando la navetta degli assaltatori.</p>
''')

cap('ribellione-vendetta-shu-torun', 'La vendetta di Leia', 'V',
 "Leia vuole punire la regina che ha tradito l'Alleanza e si allea con un partigiano che vuole vendicarsi di tutto l'Impero. Intanto Aphra trova un'arma capace di uccidere l'Imperatore.",
 '2 ABY', 'Shu-Torun', 'TL#star-wars-2015-vol-11-la-flagellazione-di--200',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Trios', 'Trios'], ['Farkiller', 'Farkiller'], ['Pitina Mar-Mas Voor', 'Pitina_Mar-Mas_Voor']],
 {'trios': ['Trios', 'Regina di Shu-Torun, insediata da Vader.'],
  'benthic': ['Benthic Due Tubi', 'Partigiano tognath, ex compagno di Saw Gerrera.'],
  'spike': ['la Spina', 'Fortezza e centrale energetica di Shu-Torun.'],
  'farkiller': ['Farkiller', 'Antico fucile capace di colpire a distanze enormi.'],
  'pitina': ['Pitina Mar-Mas Voor', 'Ministro della propaganda imperiale.']},
 'shu-torun', ['shu-torun', 'yavin', 'tatooine'],
 f'''
    <h2>La Spina</h2>
    <p class="first">Leia non dimenticò Mako-Ta. Reclutò Benthic Due Tubi e i suoi partigiani più estremisti per colpire {nm('spike','la Spina')}, la fortezza che teneva insieme {pl('shu-torun','Shu-Torun')}. Luke guidò la missione per spegnere la fortezza e paralizzare il pianeta. Ma Benthic, che ricordava che cosa l'Impero aveva fatto a Jedha, voleva altro: sovraccaricare la Spina e far esplodere l'intero pianeta.</p>
    <p>Nello scontro Leia ferì a morte la regina Trios. Morendo, lei la avvertì che il pianeta stava per essere distrutto, e le chiese di salvarlo. Leia promise, e convinse Benthic a fermarsi: non sarebbero diventati come l'Impero. Shu-Torun fu salvo. Vader arrivò troppo tardi e uccise il comandante Kanchar, che aveva lasciato fuggire i ribelli.</p>

    <h2>Un fucile per l'Imperatore</h2>
    <p>Aphra, nel frattempo, rubò il {nm('farkiller','Farkiller')}, un antico fucile capace di colpire un bersaglio a distanze impossibili. Lo cercavano sia i ribelli sia il ministro imperiale della propaganda, {nm('pitina','Pitina Mar-Mas Voor')}, e per lo stesso motivo: uccidere l'Imperatore. Aphra scelse di salvarsi rivelando entrambi i complotti. Vader giustiziò la ministra per tradimento; ad Aphra disse che da quel momento lo avrebbe aiutato a cercare le basi ribelli.</p>

    <h2>Affari e spiriti</h2>
    <p>Anche gli altri cercavano di sopravvivere alla guerra. Lando, in difficoltà con i soldi, chiuse un affare ma rinunciò al guadagno per liberare una colonia mineraria su Fantanine. Su {pl('yavin','Yavin 4')} nacque Poe Dameron, figlio dei piloti ribelli Shara Bey e Kes Dameron. Su {pl('tatooine')} Jabba aiutò i Sabbipodi a difendere il loro vino sacro del deserto da chi voleva rubarlo per venderlo.</p>
''')

# ---------------------------------------------------------------- PARTE VI
cap('ribellione-caccia', 'La caccia alla ribellione', 'VI',
 "Dopo la sconfitta, l'Alleanza si disperde e cerca un nuovo rifugio. L'Impero lancia nella galassia centomila droidi sonda per trovarla, e Aphra fa di tutto per ritardare la scoperta della base di Hoth.",
 '2 – 3 ABY', 'Sergia, Lanz Carpo, K43, Tython, Hoth', 'TL#star-wars-2015-vol-12-ribelli-e-banditi-203',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Mid Rim Retreat', 'Mid_Rim_Retreat'], ['Project Swarm', 'Project_Swarm'], ['Martyrium of Frozen Tears', 'Martyrium_of_Frozen_Tears'], ['Echo Base', 'Echo_Base']],
 {'calip': ['Warba Calip', 'Ladra che si fingeva sensibile alla Forza.'],
  'carpo': ['Boss Carpo', 'Signore del crimine di Lanz Carpo.'],
  'dar': ['Dar Champion', 'Ex fidanzato di Leia, al servizio di Boss Carpo.'],
  'kakran': ['Kakran', 'Esseri di roccia del pianeta K43.'],
  'swarm': ['Progetto Swarm', 'Il piano imperiale per trovare le basi ribelli con i droidi sonda.'],
  'martyrium': ['Martyrium delle Lacrime Gelate', 'Antico confessionale di kyberite, carico di Forza.'],
  'eco': ['Base Eco', 'La nuova base dell\'Alleanza su Hoth.']},
 'hoth', ['sergia', 'lanz-carpo', 'tython', 'nothoiin', 'hoth'],
 f'''
    <h2>La ritirata</h2>
    <p class="first">Nel <span class="dt">2 ABY</span> l'offensiva dell'Alleanza nell'Orlo Intermedio crollò, e cominciò la ritirata. Per distrarre l'Impero mentre la flotta si riorganizzava, i capi ribelli si divisero in missioni separate. Luke andò su {pl('sergia')}, dove incontrò {nm('calip','Warba Calip')}, una ladra che fingeva di essere sensibile alla Forza: lo convinse a rapinare una guarnigione imperiale dicendo che lo avrebbe aiutato nell'addestramento, e poi gli rubò la spada laser. Han e Leia andarono su {pl('lanz-carpo','Lanz Carpo')} per spingere l'Impero ad attaccare il signore del crimine locale, {nm('carpo','Boss Carpo')}; ma {nm('dar','Dar Champion')}, un vecchio fidanzato di Leia che lavorava per lui, mandò all'aria il piano.</p>
    <p>Chewbacca e C-3PO andarono su K43, un pianeta di roccia e lava, a piazzare detonatori per colpire gli Star Destroyer. Il pianeta era abitato dai {nm('kakran','Kakran')}, esseri di roccia. Vader atterrò sul pianeta per usare i due come esca contro Luke; i Kakran disattivarono i detonatori, Vader li riattivò, e alla fine K43 si spaccò in due rivelando una gigantesca nonna kakran, grande come una luna, che fracassò uno Star Destroyer. Boss Carpo, arrivato inseguendo Han e Leia, morì nello scontro.</p>

    <h2>Centomila sonde</h2>
    <p>Per trovare le basi ribelli l'Impero lanciò il {nm('swarm','Progetto Swarm')}: centomila droidi sonda Viper sparsi nella galassia. Nel <span class="dt">3 ABY</span> i ribelli avevano cominciato a costruire una nuova base, la {nm('eco','Base Eco')}, sul pianeta ghiacciato di {pl('hoth')}. Aphra scoprì dove si trovava: Magna Tolvan, ormai passata con i ribelli, portava sulla spalla un tatuaggio elettronico con i dati della base, e le due ritrovarono per un momento il loro amore. Aphra non voleva consegnare l'Alleanza a Vader. Lo attirò su {pl('tython')}, dicendo di avere notizie su una base, e lo portò nel {nm('martyrium','Martyrium delle Lacrime Gelate')}, un antico confessionale di kyberite così carico di Forza da paralizzarlo. Mentre era immobile entrò nei sistemi della sua armatura e cancellò i dati raccolti dalle sonde. Poi fuggì con 0-0-0 e BT-1. Riuscì soltanto a ritardare l'inevitabile.</p>

    <h2>Gli ultimi giorni di pace</h2>
    <p>Prima della tempesta ci furono missioni minori. Su {pl('nothoiin')} Leia e C-3PO incontrarono un gruppo di assaltatori disertori che la presero per una cacciatrice di taglie. Su Hoth Luke e Chewbacca salvarono due piloti, Kes Dameron e Shara Bey, intrappolati dal ghiaccio che crollava; nella base Leia, Chewbacca e R2-D2 catturarono un wampa infuriato. Magna Tolvan guidò una squadra ribelle a recuperare una spia infiltrata e a portarla su Hoth. Arrivò anche la Compagnia Twilight, chiamata a una conferenza strategica. Negli stessi anni un contrabbandiere dall'aspetto di coniglio, Jaxxon, aiutò Leia a far arrivare alla ribellione delle uova rarissime e, con l'aiuto di Han, Luke e Chewbacca, sfuggì al cacciatore di taglie Dengar.</p>
''')

# ---------------------------------------------------------------- PARTE VII
cap('ribellione-hoth', 'La battaglia di Hoth', 'VII',
 "Una sonda imperiale scopre la base ribelle sul pianeta di ghiaccio. Vader arriva con lo Squadrone della Morte, e i camminatori imperiali avanzano sulla neve mentre i ribelli cercano di mettere in salvo i trasporti.",
 '3 ABY', 'Hoth', 'TL#episodio-v-l-impero-colpisce-ancora-208',
 [['Star Wars: Episode V The Empire Strikes Back', 'Star_Wars:_Episode_V_The_Empire_Strikes_Back'], ['Battle of Hoth', 'Battle_of_Hoth'], ['Echo Base', 'Echo_Base']],
 {'wampa': ['wampa', 'Grande predatore delle nevi di Hoth.'],
  'rieekan': ['Carlist Rieekan', 'Generale alderaaniano, comandante della Base Eco.'],
  'ozzel': ['Kendal Ozzel', 'Ammiraglio imperiale.'],
  'piett': ['Firmus Piett', 'Capitano dell\'Executor, poi ammiraglio.'],
  'veers': ['Maximilian Veers', 'Generale imperiale delle forze di terra.'],
  'atat': ['AT-AT', 'Camminatore corazzato imperiale a quattro zampe.'],
  'nevi': ['speeder da neve', 'Gli speeder T-47 adattati al freddo di Hoth.'],
  'thane': ['Thane Kyrell', 'Pilota ribelle, un tempo ufficiale imperiale.']},
 'hoth', ['hoth', 'dagobah'],
 f'''
    <h2>Il pianeta di ghiaccio</h2>
    <p class="first">Su {pl('hoth')} Luke, in pattuglia, fu attaccato da un {nm('wampa','wampa')} e trascinato nella sua tana. Appeso a testa in giù, usò la Forza per riprendere la spada laser, si liberò e fuggì nella tormenta. Stremato, cadde nella neve; gli apparve lo spirito di Obi-Wan, che gli disse di andare nel sistema di Dagobah per imparare dal maestro Jedi Yoda. Han lo trovò e lo salvò, e il mattino dopo una pattuglia li riportò alla base.</p>
    <p>Intanto Han e Chewbacca avevano sparato a un droide sonda imperiale, che si era autodistrutto. Il generale {nm('rieekan','Carlist Rieekan')} capì che l'Impero sapeva dov'erano e ordinò l'evacuazione. Nell'hangar Leia spiegò il piano ai piloti: i trasporti sarebbero partiti uno alla volta, protetti dallo scudo e da un cannone ionico.</p>

    <h2>L'arrivo della flotta</h2>
    <p>Vader, convinto di aver trovato la base, guidò lo Squadrone della Morte verso Hoth. L'ammiraglio {nm('ozzel','Ozzel')} uscì dall'iperspazio troppo vicino al pianeta, e i ribelli fecero in tempo ad alzare lo scudo che impediva il bombardamento. Vader lo uccise con la Forza e promosse ammiraglio il capitano {nm('piett','Firmus Piett')}. Poi affidò l'attacco di terra al generale {nm('veers','Maximilian Veers')}. Il cannone ionico della base mise fuori combattimento uno Star Destroyer, il <i>Tyrant</i>, e il primo trasporto riuscì a fuggire.</p>

    <h2>I camminatori</h2>
    <p>Veers sbarcò oltre lo scudo e avanzò con i suoi {nm('atat','AT-AT')} verso il generatore. Le trincee ribelli non potevano fermare i camminatori. Lo Squadrone Rogue, guidato da Luke sugli {nm('nevi','speeder da neve')}, scoprì che i colpi non passavano la corazza: Luke perse il suo artigliere, Dak Ralter, e ordinò di usare gli arpioni. Wedge Antilles e Wes Janson avvolsero con il cavo le zampe di un AT-AT e lo fecero cadere; i piloti {nm('thane','Thane Kyrell')} e Yendor ne fermarono un altro colpendo le giunture delle zampe. Zev Senesca fu abbattuto. Luke, a terra dopo lo schianto del suo speeder, si fece sollevare dall'arpione fino alla pancia di un camminatore, aprì un portello con la spada laser e vi lanciò dentro una granata. Ma l'AT-AT di Veers raggiunse il generatore e lo distrusse.</p>

    <h2>La caduta della Base Eco</h2>
    <p>Il centro di comando fu colpito, e cominciò l'evacuazione finale. Un crollo nel corridoio tagliò a Leia la strada verso il suo trasporto, e Han la portò sul <i>Falcon</i>. Vader e i soldati delle nevi entrarono nella base: il Signore Oscuro aprì con la Forza la porta blindata dello scudo, uccise i soldati della Compagnia Twilight che la difendevano e ordinò di prendere vivi i capi ribelli. Il <i>Falcon</i>, con Han, Leia, Chewbacca e C-3PO, partì sotto il fuoco con l'iperguida guasta. Dei trenta trasporti ribelli, diciassette furono distrutti dal blocco imperiale. Luke ritrovò R2-D2 e, invece di raggiungere la flotta, puntò verso Dagobah.</p>
''')

cap('ribellione-dagobah', 'Dagobah e la fuga del Falcon', 'VII',
 "Luke trova il vecchio maestro Yoda in una palude. Han, senza iperguida, sfugge agli Star Destroyer fra gli asteroidi e nella bocca di un mostro. Vader assolda i cacciatori di taglie e promette all'Imperatore il figlio di Anakin Skywalker.",
 '3 ABY', 'Dagobah, campo di asteroidi di Hoth', 'TL#episodio-v-l-impero-colpisce-ancora-208',
 [['Star Wars: Episode V The Empire Strikes Back', 'Star_Wars:_Episode_V_The_Empire_Strikes_Back'], ['Yoda', 'Yoda'], ['Exogorth', 'Exogorth'], ['Ciena Ree', 'Ciena_Ree']],
 {'yoda': ['Yoda', 'Gran Maestro dei Jedi, in esilio dopo l\'Ordine 66.'],
  'esogorth': ['esogorth', 'Enorme creatura che vive negli asteroidi, detta anche lumaca spaziale.'],
  'mynock': ['mynock', 'Parassiti volanti che si nutrono di energia delle navi.'],
  'ciena': ['Ciena Ree', 'Ufficiale imperiale, cresciuta su Jelucan con il ribelle Thane Kyrell.'],
  'boba': ['Boba Fett', 'Cacciatore di taglie mandaloriano.']},
 'dagobah', ['dagobah', 'hoth', 'bespin'],
 f'''
    <h2>La palude</h2>
    <p class="first">Su {pl('dagobah')} Luke fece atterrare il suo caccia in una palude coperta di nebbia; R2-D2 rischiò di essere divorato da un serpente. Mentre montava il campo arrivò una piccola creatura verde, curiosa e dispettosa, che frugava fra le sue cose e diceva di conoscere Yoda. Era {nm('yoda','Yoda')}. Il vecchio maestro aveva visto Luke in sogno, pieno di rabbia e di sofferenza; con lo spirito di Obi-Wan discusse se fosse troppo vecchio e impaziente per cominciare. Poi accettò.</p>
    <p>L'addestramento fu duro: correre nella giungla con Yoda sulla schiena, saltare fra gli alberi, sollevare pietre con la mente. In una grotta oscura Luke affrontò una visione di Vader, gli tagliò la testa, e dentro il casco vide il proprio volto. Quando non riuscì a sollevare il suo caccia, sprofondato nel fango, Yoda lo sollevò davanti a lui: la grandezza, gli disse, non conta.</p>

    <h2>Il campo di asteroidi</h2>
    <p>Il <i>Falcon</i>, inseguito dagli Star Destroyer e senza iperguida, si gettò in un campo di asteroidi. Vader ordinò all'ammiraglio Piett di inseguirlo comunque, e molti caccia TIE furono distrutti dalle rocce. Han nascose la nave in quella che sembrava una caverna dentro un asteroide. Lì, mentre riparavano il <i>Falcon</i>, lui e Leia si baciarono. Ma la caverna era la bocca di un {nm('esogorth','esogorth')}, una gigantesca lumaca spaziale, e i {nm('mynock','mynock')} attaccati ai cavi della nave lo rivelarono appena in tempo: il <i>Falcon</i> fuggì mentre le fauci si chiudevano.</p>

    <h2>L'ordine dell'Imperatore</h2>
    <p>Vader fece uscire la flotta dal campo di asteroidi per ricevere un messaggio dell'Imperatore. Palpatine aveva avvertito un grande turbamento nella Forza: il figlio di Anakin Skywalker poteva distruggerli entrambi. Vader propose di portarlo dalla loro parte, e promise che lo avrebbe convertito al lato oscuro o lo avrebbe ucciso. Poi assoldò un gruppo di cacciatori di taglie per trovare il <i>Falcon</i>: Dengar, IG-88, 4-LOM, Zuckuss, Bossk e {nm('boba','Boba Fett')}.</p>
    <p>Han tentò un'ultima mossa: diresse il <i>Falcon</i> contro uno Star Destroyer e si agganciò al retro della sua torre di comando, dove i sensori non vedevano. Gli imperiali credettero che fosse saltato nell'iperspazio. Quando la flotta scaricò i rifiuti prima del salto, il <i>Falcon</i> si staccò con loro e fece rotta verso {pl('bespin')}, dove un vecchio amico di Han, Lando Calrissian, governava una città fra le nuvole. Ma Boba Fett lo aveva seguito.</p>
    <p>Su Dagobah Luke ebbe una visione di Leia e Han in pericolo, in una città fra le nuvole. Yoda e Obi-Wan lo pregarono di non interrompere l'addestramento; se fosse partito, avrebbe aiutato i piani di Vader. Luke promise che sarebbe tornato, e partì.</p>
''')

cap('ribellione-bespin', 'La Città delle Nuvole', 'VII',
 "Lando consegna gli amici a Vader per salvare la sua città. Han viene congelato nella carbonite, e Luke, arrivato troppo presto, affronta il Signore Oscuro e scopre la verità su suo padre.",
 '3 ABY', 'Bespin', 'TL#episodio-v-l-impero-colpisce-ancora-208',
 [['Star Wars: Episode V The Empire Strikes Back', 'Star_Wars:_Episode_V_The_Empire_Strikes_Back'], ['Duel on Cloud City', 'Duel_on_Cloud_City'], ['Cloud City', 'Cloud_City']],
 {'nuvole': ['Città delle Nuvole', 'Città mineraria sospesa nell\'atmosfera di Bespin, dove si estrae gas tibanna.'],
  'lando': ['Lando Calrissian', 'Amministratore della Città delle Nuvole, vecchio amico di Han.'],
  'lobot': ['Lobot', 'Assistente di Lando, con un impianto cibernetico.'],
  'carbonite': ['carbonite', 'Metallo usato per conservare il gas; un essere vivente congelato al suo interno resta in animazione sospesa.'],
  'ciena': ['Ciena Ree', 'Ufficiale imperiale, cresciuta su Jelucan con il ribelle Thane Kyrell.']},
 'bespin', ['bespin', 'dagobah', 'hoth'],
 f'''
    <h2>Un vecchio amico</h2>
    <p class="first">La {nm('nuvole','Città delle Nuvole')}, sospesa nell'atmosfera di {pl('bespin')}, era una colonia mineraria che estraeva gas tibanna. La governava {nm('lando','Lando Calrissian')}, che accolse Han come un vecchio amico. Ma Vader era arrivato prima di loro. Per salvare la sua città dall'occupazione imperiale, Lando aveva accettato di consegnargli gli ospiti. Gli imperiali, intanto, mandarono una squadra guidata dal tenente {nm('ciena','Ciena Ree')} a disattivare l'iperguida del <i>Falcon</i>. C-3PO, finito nella sala sbagliata, fu fatto a pezzi dagli assaltatori; Chewbacca ne raccolse i resti.</p>
    <p>A una cena, Han, Leia e Chewbacca si trovarono davanti Vader. Han fu torturato: Vader non voleva informazioni, voleva che Luke sentisse il dolore degli amici e venisse a salvarli. Per provare la camera di congelamento in cui intendeva imprigionare Luke, Vader fece congelare Han nella {nm('carbonite','carbonite')}. Prima che la macchina si accendesse, Leia gli disse che lo amava; Han rispose che lo sapeva. Han sopravvisse, e Vader lo consegnò a Boba Fett, che voleva portarlo da Jabba.</p>

    <h2>Il cambio di campo</h2>
    <p>Lando aveva capito che Vader non avrebbe rispettato i patti. Con un segnale a {nm('lobot','Lobot')} fece liberare Leia, Chewbacca e C-3PO dai soldati che li scortavano, e ordinò di evacuare la città. Cercarono di fermare Boba Fett, ma la sua nave era già partita con Han. R2-D2 entrò nel computer centrale della città, aprì la porta della piattaforma e scoprì che l'iperguida del <i>Falcon</i> era stata disattivata. Sotto il fuoco degli assaltatori, i fuggiaschi salirono sulla nave e partirono.</p>

    <h2>Padre e figlio</h2>
    <p>Luke era arrivato nella città e aveva trovato Vader nella camera di congelamento. Il duello cominciò lì. Luke cadde nella fossa del congelamento ma si salvò con un salto; Vader lo spinse fuori scagliandogli addosso le macchine con la Forza, finché una finestra si ruppe e Luke fu risucchiato su una piattaforma esterna. Il duello continuò sopra il condotto centrale della città. Vader gli tagliò la mano destra con la spada laser. Poi gli offrì di unirsi a lui per rovesciare l'Imperatore e governare insieme la galassia, come padre e figlio: Obi-Wan non gli aveva detto che cosa fosse accaduto a suo padre. Era lui suo padre.</p>
    <p>Luke non volle crederci. Piuttosto che unirsi a Vader si lasciò cadere nel vuoto, fu risucchiato da un condotto e restò appeso a un'antenna sotto la città. Chiamò Obi-Wan, che non rispose; poi chiamò Leia. Sul <i>Falcon</i> Leia lo sentì nella Forza e, nonostante le proteste di Lando, fece tornare indietro la nave a prenderlo.</p>

    <h2>La fuga</h2>
    <p>Gli Star Destroyer chiudevano la via di fuga, e l'iperguida non funzionava. Luke sentì Vader che lo chiamava: figlio. Chiese a Obi-Wan perché non gliel'avesse detto. All'ultimo momento R2-D2 riparò l'iperguida e il <i>Falcon</i> saltò nell'iperspazio. Sulla fregata medica della flotta ribelle Luke ricevette una nuova mano meccanica. Lando e Chewbacca ripartirono sul <i>Falcon</i> per cercare Han, mentre Luke e Leia, dall'oblò, li guardavano allontanarsi.</p>
''')
print(len(CH))
