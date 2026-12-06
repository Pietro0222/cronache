# Genera i capitoli del Volume V (L'Era della Ribellione) in v5/cap
import json, os
D = '/home/claude/build/v5/cap/'
C = '#E86F4B'
CH = []

EXTRA={}
def cap(slug, title, part, pres, data, luogo, datalink, src, notes, c, pts, body, lv=6, ar="'gcw'"):
    notes=dict(notes); notes.update(EXTRA.get(slug,{}))
    m = "{c:'%s',col:'%s',pts:[%s],lab:{},lv:%d,ar:[%s]}" % (c, C, ','.join(repr(p) for p in pts), lv, ar)
    meta = dict(title=title, part=part, pres=pres, data=data, luogo=luogo, datalink=datalink, src=src, notes=notes, map=m)
    open(D + slug + '.html', 'w').write('<!--json\n' + json.dumps(meta, ensure_ascii=False) + '\n-->\n' + body.strip('\n') + '\n')
    CH.append((part, slug))

def pl(k, t=None): return f'<a class="pl" data-p="{k}">{t or k.capitalize()}</a>'
def nm(k, t): return f'<span class="nm" data-n="{k}">{t}</span>'
def dt(t): return f'<span class="dt">{t}</span>'

EXTRA={
 'ribellione-speranza':{'jabba':['Jabba l\'Hutt','Il più potente signore del crimine di Tatooine.']},
 'ribellione-yavin':{'alay':['Ala-Y','Bombardiere leggero dell\'Alleanza.']},
 'ribellione-cymoon':{'atat':['AT-AT','Camminatore corazzato imperiale a quattro zampe.']},
 'ribellione-accresker':{'ponda':['Ponda Baba','Criminale aqualish, socio di Evazan.'],'halcyon':['Halcyon','Nave da crociera della Chandrila Star Line.']},
 'ribellione-vendetta-shu-torun':{'shara':['Shara Bey','Pilota ribelle.'],'kes':['Kes Dameron','Soldato ribelle, marito di Shara Bey.']},
 'ribellione-starlight':{'twilight':['Compagnia Twilight','Reparto di fanteria della ribellione.']},
 'ribellione-cacciatori':{'hutt':['Consiglio Hutt','Il consiglio dei capi dei clan hutt.']},
 'ribellione-dagobah':{'ig88':['IG-88','Droide assassino e cacciatore di taglie.']},
 'ribellione-alfabeto':{'agate':['Kyrsta Agate','Commodoro della flotta della Nuova Repubblica.']},
}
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
  'jawa': ['jawa', 'Piccoli abitanti del deserto di Tatooine, raccoglitori e venditori di rottami e droidi.'],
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
    <p>Nel deserto i due droidi furono catturati dai {nm('jawa','jawa')}, che li vendettero a Owen Lars, un coltivatore di umidità. Suo nipote, {nm('luke','Luke Skywalker')}, sognava di lasciare Tatooine per entrare nell'accademia imperiale, ma lo zio voleva che restasse un'altra stagione. Pulendo R2-D2, Luke vide per caso una parte del messaggio di Leia. Quella notte il droide scappò per cercare Kenobi; Luke lo inseguì e fu attaccato dai {nm('tusken','Sabbipodi')}. Lo salvò un vecchio eremita, Ben Kenobi.</p>
    <p>Ben era {nm('obiwan','Obi-Wan Kenobi')}. Raccontò a Luke che suo padre non era stato un navigatore di un mercantile, come diceva lo zio, ma un cavaliere Jedi, ucciso da Darth Vader, e gli diede la sua spada laser. Il messaggio completo di Leia chiedeva a Obi-Wan di portare i piani al padre di lei su Alderaan. Luke rifiutò di seguirlo; ma quando tornò a casa trovò la fattoria bruciata e gli zii uccisi dai soldati che cercavano i droidi. Allora decise di partire con Obi-Wan e di imparare le vie della Forza.</p>

    <h2>Mos Eisley</h2>
    <p>Nella cantina di Mos Eisley, un porto pieno di criminali, Obi-Wan trovò due piloti disposti a portarli su Alderaan senza fare domande: il contrabbandiere {nm('han','Han Solo')} e il suo socio wookiee {nm('chewie','Chewbacca')}. Han aveva un grosso debito con il signore del crimine {nm('jabba','Jabba l\'Hutt')} e accettò per la ricompensa. Poco prima un cacciatore di taglie, Greedo, aveva cercato di portarlo da Jabba; Han lo aveva ucciso. Inseguito dai soldati imperiali, il <i>Millennium Falcon</i> lasciò il pianeta. Durante il viaggio Obi-Wan cominciò a insegnare a Luke a combattere con la spada laser.</p>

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
    <p>Trenta caccia, {nm('alax','Ala-X')} dello Squadrone Rosso e {nm('alay','Ala-Y')} dello Squadrone Oro, si lanciarono contro la stazione quando mancavano quindici minuti al momento in cui la luna sarebbe stata sotto tiro. Il cannoneggiamento dalla superficie era inutile contro bersagli così piccoli, e Vader ordinò ai piloti dei TIE di attaccarli uno per uno; lui stesso salì sul suo caccia. Il primo pilota ribelle abbattuto fu Jek Porkins. Il primo attacco alla trincea, guidato dallo Squadrone Oro, fu distrutto da Vader; anche il secondo fallì, e il capo dello Squadrone Rosso, Garven Dreis, cadde.</p>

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
    <p>In quel momento arrivò Darth Vader, venuto a sua volta a trattare con gli inviati di Jabba. Luke lo affrontò per vendicare il padre e Obi-Wan, ma non aveva nessuna possibilità: Vader gli strappò di mano la spada laser e stava per ucciderlo quando la riconobbe. Era stata la sua. Han lo salvò sfondando un muro con un camminatore {nm('atat','AT-AT')} rubato. Molti schiavi morirono nella fuga, e Luke, disobbedendo a Leia, tornò indietro con una moto speeder per far esplodere il reattore. La fabbrica saltò in aria e i ribelli fuggirono sul <i>Falcon</i>. Fu una vittoria, ma Luke tornò alla flotta convinto di non essere un Jedi e di essere un pericolo per gli altri.</p>

    <h2>La rabbia di Vader</h2>
    <p>L'Imperatore non perdonò Vader. Era il più alto in grado fra i sopravvissuti della Morte Nera, e l'idea di lasciar fuggire il <i>Falcon</i> con un segnalatore era stata sua. Palpatine lo mise agli ordini del gran generale {nm('tagge','Cassio Tagge')}, che considerava la Morte Nera una follia di Tarkin, e gli ordinò di concludere le trattative con Jabba. Vader non gli disse niente del pilota che aveva sentito nella Forza. Su {pl('tatooine')}, dopo aver minacciato lo Hutt, ottenne da lui due cacciatori di taglie: mandò {nm('boba','Boba Fett')} a cercare il pilota di Yavin e {nm('krrsantan','Krrsantan')} a catturare un agente segreto dell'Imperatore, del quale voleva sapere tutto. Poi si allontanò nel deserto e massacrò un accampamento di Sabbipodi, come aveva fatto da giovane dopo la morte della madre.</p>

    <h2>Ritorno a Tatooine</h2>
    <p>Luke tornò anche lui su Tatooine, nella casa di Obi-Wan, in cerca di risposte. Trovò una cassetta indirizzata a lui; ma Boba Fett lo stava aspettando. Accecato da una granata, Luke si difese con la spada laser, e R2-D2 lo salvò colpendo il cacciatore alla testa proprio con la cassetta. Dentro c'erano i diari di Obi-Wan, che raccontavano i suoi anni di esilio sul pianeta e di come avesse vegliato da lontano su Luke bambino. Boba Fett aveva perso la sua preda, ma aveva scoperto il suo nome. Quando lo riferì a Vader, il Signore Oscuro riconobbe quel nome: Skywalker.</p>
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
    <p>Per sapere chi fosse davvero il pilota di Yavin, Vader mandò Aphra a cercare la verità, e lei la trovò su {pl('naboo')}, nella villa di {nm('tahn','Tahn')}, l'imbalsamatrice che aveva preparato il corpo di Padmé per il funerale: Padmé non era morta incinta, aveva partorito un figlio vivo, e i Jedi lo avevano portato via. Luke Skywalker era suo figlio, e l'Imperatore gli aveva mentito.</p>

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
    <p>Durante l'assalto alla cittadella del barone Rubix, Cylo tradì: la trivella da guerra di Vader fu deviata in una vena di roccia e circondata dai nemici. Vader partì con i gemelli per riprendere il contatto con la flotta, e lungo la strada i due lo attaccarono. Aiolin capì che non potevano vincere, ma Morit la spinse nella lava e fuggì da Cylo. Vader la tirò fuori, ancora viva: prima di morire lei gli confermò il tradimento di Cylo, e Vader mise fine alle sue sofferenze. Trios vinse la guerra, fece giustiziare Rubix e mise al suo posto la figlia di lui.</p>

    <h2>La fine di Thanoth</h2>
    <p>L'ispettore Thanoth trovò Aphra. Ma aveva capito anche chi era davvero Vader, e che cosa stava facendo alle spalle dell'Imperatore. Gli diede appuntamento su {pl('anthan')} e gli disse dove si nascondeva l'archeologa, sulle {pl('cosmatanic-steppes','Steppe Cosmataniche')}; sapeva che dopo quella rivelazione non sarebbe sopravvissuto, e lo ringraziò chiamandolo Anakin. Vader lo uccise. Poi mandò i due droidi e Krrsantan a riportare Aphra.</p>

    <h2>La fine dei giochi</h2>
    <p>L'Imperatore spiegò a Vader che Cylo era stato uno degli scienziati che lo avevano salvato dopo Mustafar; ora era diventato troppo potente, e il tradimento gli dava il pretesto per eliminarlo. Vader inseguì la flotta di Cylo fino ai cantieri di {pl('kuat')}, dove si trovava l'{nm('executor','<i>Executor</i>')}, la prima Super Star Destroyer, non ancora completata. Uccise Voidgazer e Morit. Cylo spense con un dispositivo segreto la sua armatura, e Vader cadde in ginocchio; per qualche istante rivisse Mustafar, combatté contro il giovane Anakin e soffocò l'immagine di Padmé che gli chiedeva di restare con lei. Poi si rialzò e uccise Cylo. Mandò la nave di Cylo contro una stella, distruggendo anche i suoi corpi di ricambio.</p>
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
    <p class="first">L'Alleanza voleva portare aiuti a {pl('tureen','Tureen VII')}, un pianeta stretto dal blocco imperiale. Durante la missione i ribelli si scontrarono con Vader e con un reparto nuovo, la {nm('tf99','Task Force 99')}, formata da assaltatori che avevano perso i compagni sulla Morte Nera e cercavano vendetta. Riuscirono a fuggire. Gli aiuti erano arrivati; il problema restava la flotta imperiale, molto più forte della loro.</p>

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
    <p>Per far funzionare il cristallo Aphra aveva bisogno di aiuto, e chiese a Luke di accompagnarla su {pl('ktath-atn',"Ktath'atn")}. Luke accettò malvolentieri: lei gli aveva promesso di parlargli di antichi Jedi. Nella Cittadella urlante regnava una regina che governava con i {nm('abersyn','simbionti Abersyn')}, parassiti capaci di controllare le menti. La regina cercò di impossessarsi di loro; poco dopo arrivarono Leia, Han e Sana, e Han finì ipnotizzato. Allora Aphra infettò Luke con un simbionte, sperando che lo rendesse abbastanza forte da battere la regina. Luke usò la Forza per liberarsi del parassita e uccise la regina; con la sua morte Han tornò in sé.</p>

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
    <p>Per convincere Tolvan a farla uscire, Aphra rivelò sotto interrogatorio che la prigione era infestata da una colonia di spore, che proteggevano il corpo di un Jedi caduto e si servivano della Forza per invadere le menti. L'Impero abbandonò la prigione e la mandò alla deriva verso {pl('tiferep-major','Tiferep Major')}, un pianeta ribelle. Vader la fermò con un raggio traente prima dell'impatto. Per salvarsi, Aphra e Tolvan riscrissero la memoria dell'ufficiale, che raccontò a Vader di aver ucciso l'archeologa.</p>

    <h2>Le bombe di Evazan</h2>
    <p>Uno dei prigionieri di Accresker si rivelò essere {nm('evazan','Cornelius Evazan')}, un chirurgo criminale che frequentava la cantina di Mos Eisley. Per divertimento, che lui chiamava arte, impiantò ad Aphra e a 0-0-0 due bombe che sarebbero esplose se si fossero allontanati l'uno dall'altra, e fuggì con il suo socio {nm('ponda','Ponda Baba')}. Su {pl('milvayne')} un cibernetico non riuscì a liberarli: restavano dieci ore. Combatterono insieme contro gli assaltatori finché due cacciatori di taglie al servizio di Aphra, Nokk e Winloss, disinnescarono le bombe. Durante la fuga 0-0-0 rivelò che Tolvan era passata ai ribelli, e Aphra gli restituì la memoria.</p>

    <h2>Su mille fronti</h2>
    <p>Intanto l'Alleanza lanciava la sua prima grande offensiva, nell'Orlo Intermedio. La {nm('twilight','Compagnia Twilight')}, un reparto di fanteria, combatté su {pl('phorsa-gedd','Phorsa Gedd')}, {pl('ord-tiddell','Ord Tiddell')} e altri mondi. Mon Mothma chiese a Han e Chewbacca di consegnare Grakkus, che i ribelli avevano strappato a un trasporto imperiale, al generale {nm('draven','Davits Draven')}; durante il viaggio Han ingannò lo hutt e si fece rivelare la sua base segreta su {pl('teth')}. Su {pl('tibrin')} Luke e Leia, sotto copertura, convinsero gli ishi tib a unirsi all'Alleanza, ma Luke fu catturato e Leia dovette travestirsi da ufficiale imperiale per liberarlo da uno Star Destroyer. Su {pl('sarka')}, in missione per procurarsi cristalli per i cannoni laser, i due offesero senza volerlo i loro ospiti e furono marchiati per qualche tempo come criminali.</p>
    <p>Non tutti erano in guerra. Sulla nave da crociera {nm('halcyon','<i>Halcyon</i>')} Lando Calrissian e il pirata {nm('hondo','Hondo Ohnaka')} aiutarono {nm('maz','Maz Kanata')} a rubare agli imperiali una cassetta piena di gioielli: per Maz il vero tesoro era la cassetta stessa, che anni prima le aveva regalato Chewbacca.</p>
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
    <p>Gli imperiali usavano un'enorme trivella orbitale per scavare la luna. Luke e Benthic si infiltrarono nella macchina e ne disattivarono gli scudi; Han e Leia la distrussero con il <i>Millennium Falcon</i>. Chewbacca riuscì intanto a procurarsi i piani del <i>Leviatano</i>, un gigantesco veicolo minerario che scorticava la crosta della luna, e Han lo mise fuori uso facendolo precipitare in un cratere. Distruggere attrezzature imperiali molto costose, disse Han, era la specialità sua e di Luke.</p>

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
    <p>Dalla battaglia nacque lo {nm('ribelle','Squadrone Rogue')}, uno squadrone di caccia scelto che Luke formò con i piloti sopravvissuti. Han, Leia, Luke e i droidi fuggirono a loro volta da Mako-Ta e arrivarono su Hubin, un pianeta sperduto. Lì vivevano i sopravvissuti del {nm('markona','Clan Markona')}, guidati dal misterioso {nm('thane','Thane')}, che giurava di non avere trasmettitori né navi. Luke si interessò a sua figlia, Tula. La Task Force 99 catturò Sana Starros, rimasta indietro, e torturandola scoprì dove si trovavano i ribelli. Thane si sacrificò per lasciarli fuggire, e i ribelli e il clan scapparono rubando la navetta degli assaltatori.</p>
''')

cap('ribellione-vendetta-shu-torun', 'La vendetta di Leia', 'V',
 "Leia vuole punire la regina che ha tradito l'Alleanza e si allea con un partigiano che vuole vendicarsi di tutto l'Impero. Intanto Aphra trova un'arma capace di uccidere l'Imperatore.",
 '2 ABY', 'Shu-Torun', 'TL#star-wars-2015-vol-11-la-flagellazione-di--200',
 [['Star Wars (2015)', 'Star_Wars_(2015)'], ['Trios', 'Trios'], ['Farkiller', 'Farkiller'], ['Pitina Mar-Mas Voor', 'Pitina_Mar-Mas_Voor']],
 {'trios': ['Trios', 'Regina di Shu-Torun, insediata da Vader.'],
  'benthic': ['Benthic Due Tubi', 'Partigiano tognath, ex compagno di Saw Gerrera.'],
  'spike': ['la Spina', 'Fortezza e centrale energetica di Shu-Torun.'],
  'farkiller': ['Farkiller', 'Antico fucile capace di colpire a distanze enormi.'],
  'pitina': ['Pitina Mar-Mas Voor', 'Ministra della propaganda imperiale.']},
 'shu-torun', ['shu-torun', 'yavin', 'tatooine'],
 f'''
    <h2>La Spina</h2>
    <p class="first">Leia non dimenticò Mako-Ta. Reclutò Benthic Due Tubi e i suoi partigiani più estremisti per colpire {nm('spike','la Spina')}, la fortezza che teneva insieme {pl('shu-torun','Shu-Torun')}. Luke guidò la missione per spegnere la fortezza e paralizzare il pianeta. Ma Benthic, che ricordava che cosa l'Impero aveva fatto a Jedha, voleva altro: sovraccaricare la Spina e far esplodere l'intero pianeta.</p>
    <p>Nello scontro Leia ferì a morte la regina Trios. Morendo, lei la avvertì che il pianeta stava per essere distrutto, e le chiese di salvarlo. Leia promise, e convinse Benthic a fermarsi: non sarebbero diventati come l'Impero. Shu-Torun fu salvo. Vader arrivò troppo tardi e uccise il comandante Kanchar, che aveva lasciato fuggire i ribelli.</p>

    <h2>Un fucile per l'Imperatore</h2>
    <p>Aphra, nel frattempo, rubò il {nm('farkiller','Farkiller')}, un antico fucile capace di colpire un bersaglio a distanze impossibili. Lo cercavano sia i ribelli sia la ministra imperiale della propaganda, {nm('pitina','Pitina Mar-Mas Voor')}, e per lo stesso motivo: uccidere l'Imperatore. Aphra scelse di salvarsi rivelando entrambi i complotti. Vader giustiziò la ministra per tradimento; ad Aphra disse che da quel momento lo avrebbe aiutato a cercare le basi ribelli.</p>

    <h2>Affari e spiriti</h2>
    <p>Anche gli altri cercavano di sopravvivere alla guerra. Lando, in difficoltà con i soldi, chiuse un affare ma rinunciò al guadagno per liberare una colonia mineraria su Fantanine. Su {pl('yavin','Yavin 4')} nacque Poe Dameron, figlio dei ribelli {nm('shara','Shara Bey')} e {nm('kes','Kes Dameron')}. Su {pl('tatooine')} Jabba aiutò i Sabbipodi a difendere il loro vino sacro del deserto da chi voleva rubarlo per venderlo.</p>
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
    <p>Prima della tempesta ci furono missioni minori. Su {pl('nothoiin')} Leia e C-3PO incontrarono un gruppo di assaltatori disertori che la presero per una cacciatrice di taglie. Su Hoth Luke e Chewbacca salvarono due piloti, Kes Dameron e Shara Bey, intrappolati dal ghiaccio che crollava; nella base Leia, Chewbacca e R2-D2 catturarono un wampa infuriato. Magna Tolvan guidò una squadra ribelle a recuperare una spia infiltrata e a portarla su Hoth. Arrivò anche la Compagnia Twilight, chiamata a una conferenza strategica: poco prima la governatrice imperiale Everi Chalis era passata con i ribelli e le aveva fornito i bersagli per una serie di attacchi contro i cantieri di {pl('kuat')}. Negli stessi anni un contrabbandiere dall'aspetto di coniglio, Jaxxon, aiutò Leia a far arrivare alla ribellione delle uova rarissime e, con l'aiuto di Han, Luke e Chewbacca, sfuggì al cacciatore di taglie Dengar.</p>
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
    <p>Vader fece uscire la flotta dal campo di asteroidi per ricevere un messaggio dell'Imperatore. Palpatine aveva avvertito un grande turbamento nella Forza: il figlio di Anakin Skywalker poteva distruggerli entrambi. Vader propose di portarlo dalla loro parte, e promise che lo avrebbe convertito al lato oscuro o lo avrebbe ucciso. Poi assoldò un gruppo di cacciatori di taglie per trovare il <i>Falcon</i>: Dengar, {nm('ig88','IG-88')}, 4-LOM, Zuckuss, Bossk e {nm('boba','Boba Fett')}.</p>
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
    <p>Gli Star Destroyer chiudevano la via di fuga, e l'iperguida non funzionava. Luke sentì Vader che lo chiamava: figlio. Chiese a Obi-Wan perché non gliel'avesse detto. All'ultimo momento R2-D2 riparò l'iperguida e il <i>Falcon</i> saltò nell'iperspazio. Ritrovò la flotta ribelle sotto l'attacco imperiale nell'Orlo Intermedio: dalla nave Luke usò la Forza per far perdere il controllo ai caccia TIE, e la flotta riuscì a fuggire. Sulla fregata medica della flotta ribelle Luke ricevette una nuova mano meccanica. Lando e Chewbacca ripartirono sul <i>Falcon</i> per cercare Han, mentre Luke e Leia, dall'oblò, li guardavano allontanarsi.</p>
''')
print(len(CH))

# ---------------------------------------------------------------- PARTE VIII
cap('ribellione-padme', 'Il cuore nero dei Sith', 'VIII',
 "Dopo Bespin Vader vuole sapere chi gli ha nascosto il figlio. La sua indagine lo porta sulle tracce di Padmé, fino alla tomba dove lei aveva detto le ultime parole su di lui; per punizione l'Imperatore lo abbandona, poi gli mostra il potere che sta preparando su un mondo nascosto.",
 '3 ABY', 'Tatooine, Naboo, Polis Massa, Mustafar, Exegol', 'TL#darth-vader-2020-vol-1-il-cuore-nero-dei-s-212',
 [['Anakin Skywalker', 'Anakin_Skywalker'], ['Sabé', 'Sabé'], ['Ochi', 'Ochi'], ['Exegol', 'Exegol']],
 {'zed': ['ZED-6-7', 'Droide medico-legale al servizio di Vader.'],
  'sabe': ['Sabé', 'Antica ancella e controfigura della regina Padmé.'],
  'amidaliani': ['Amidaliani', 'Gruppo di fedeli di Padmé che volevano vendicarne la morte.'],
  'ochi': ['Ochi di Bestoon', 'Assassino al servizio dei Sith.'],
  'wayfinder': ['wayfinder', 'Antico strumento dei Sith che indica la rotta verso Exegol.'],
  'exegol': ['Exegol', 'Il mondo nascosto dei Sith, nelle Regioni Ignote.']},
 'mustafar', ['tatooine', 'coruscant', 'naboo', 'vendaxa', 'polis-massa', 'mustafar', 'exegol'],
 f'''
    <h2>Chi ha nascosto Luke</h2>
    <p class="first">Dopo il duello su Bespin Vader sapeva di avere un figlio, e che qualcuno glielo aveva tenuto nascosto. Con un droide medico-legale, {nm('zed','ZED-6-7')}, cominciò un'indagine personale: andò alla fattoria dei Lars su {pl('tatooine')} e nell'appartamento che era stato di Padmé su {pl('coruscant')}, deciso a vendicarsi di chiunque avesse avuto una parte nell'inganno. Su {pl('naboo')} lo attaccarono gli {nm('amidaliani','Amidaliani')}, i fedeli di Padmé guidati dalla sua antica ancella {nm('sabe','Sabé')}, convinti che fosse lui l'assassino di Padmé e di Anakin. Vader e i suoi soldati uccisero molti di loro, fra cui Gregar Typho e Ric Olié, che erano stati al servizio della regina. Sabé sopravvisse. Su {pl('vendaxa')} Vader la convinse ad aiutarlo a scoprire la verità sulla morte di Padmé.</p>

    <h2>La tomba di Padmé</h2>
    <p>Le tracce portavano a {pl('polis-massa','Polis Massa')}, l'asteroide dove Padmé aveva partorito. Vader e ZED-6-7 trovarono il droide levatrice che l'aveva assistita e la registrazione dei suoi ultimi momenti. Morendo, Padmé aveva detto a Obi-Wan che in Anakin c'era ancora del buono.</p>
    <p>La ricerca, però, era stata fatta senza il permesso dell'Imperatore. Per punirlo, Palpatine abbandonò Vader su {pl('mustafar')}, ferito e senza permesso di usare la Forza, e gli mandò contro un assassino, {nm('ochi','Ochi di Bestoon')}. Durante lo scontro Ochi lasciò capire che l'Imperatore stava costruendo un nuovo grande potere.</p>

    <h2>Il mondo nascosto</h2>
    <p>Su Mustafar Vader si procurò un {nm('wayfinder','wayfinder')} dei Sith, custodito dall'Occhio della palude di Webbish, e seguì la rotta fino a {nm('exegol','Exegol')}, nelle Regioni Ignote. Lì scoprì una montagna di cristalli kyber che doveva alimentare una flotta di Star Destroyer capaci di distruggere i pianeti. Capì di non poter battere l'Imperatore, e accettò di continuare a servirlo.</p>
    <p>Lando e Chewbacca, intanto, cercavano Han, ma tornarono alla flotta senza averlo trovato.</p>
''')

cap('ribellione-starlight', 'Operazione Starlight', 'VIII',
 "La ribellione scopre che l'Impero legge i suoi messaggi segreti e deve inventare nuovi codici. Intanto Luke cerca chi possa insegnargli la Forza, e nella malavita si muovono cacciatori di taglie e antichi tesori.",
 '3 ABY', 'Bespin, Coruscant, Serelia, Tempes', 'TL#star-wars-2020-vol-2-operazione-starlight-215',
 [['Star Wars (2020)', 'Star_Wars_(2020)'], ['Operation Starlight', 'Operation_Starlight'], ['Nakano Lash', 'Nakano_Lash'], ['Cadeliah', 'Cadeliah']],
 {'zahra': ['Ellian Zahra', 'Comandante imperiale, allieva di Tarkin.'],
  'verla': ['Verla', 'Donna sensibile alla Forza che viveva su Serelia.'],
  'trawak': ['trawak', 'Antica lingua, conosciuta da pochissimi droidi.'],
  'kes': ['Kes Dameron', 'Soldato ribelle, marito della pilota Shara Bey.'],
  'shara': ['Shara Bey', 'Pilota ribelle, madre di Poe Dameron.'],
  'lash': ['Nakano Lash', 'Cacciatrice di taglie, scomparsa da anni.'],
  'valance': ['Beilert Valance', 'Cacciatore di taglie cyborg, ex ufficiale imperiale.'],
  'cadeliah': ['Cadeliah', 'Bambina erede di due sindacati criminali rivali.'],
  'domina': ['Domina Tagge', 'Capo della potente famiglia Tagge.'],
  'chalis': ['Everi Chalis', 'Governatrice imperiale passata alla ribellione.']},
 'coruscant', ['bespin', 'serelia', 'tempes', 'coruscant', 'lowik', 'ruusan', 'kuat', 'sullust', 'cantonica'],
 f'''
    <h2>La spada perduta</h2>
    <p class="first">L'Alleanza era a pezzi dopo Hoth, e gli imperiali la braccavano. La comandante {nm('zahra','Ellian Zahra')}, che era stata l'allieva prediletta di Tarkin, voleva vendicarne la morte su Leia: la inseguì, salì a bordo della sua nave e la affrontò con una spada, ferendola. Luke arrivò in tempo e Zahra fuggì.</p>
    <p>Luke, Leia e Lando tornarono sulla Città delle Nuvole: Lando aveva un conto in sospeso, e liberò Lobot, rimasto lì. Luke cercò la spada laser di suo padre, persa nel duello, ma la trovò un ugnaught e non lui. Poi, su {pl('serelia')}, Luke cercò una donna di nome {nm('verla','Verla')}, che sperava potesse aiutarlo a costruire una nuova spada. Verla avvertì che era il figlio di Vader e cercò di annegarlo; R2-D2 la fermò. Convinta alla fine che in Luke ci fosse del buono, lo mandò su {pl('tempes')} a cercare una spada dalla lama gialla.</p>

    <h2>I codici</h2>
    <p>L'Alleanza scoprì che l'Impero aveva violato i suoi codici: ogni messaggio era ascoltato. Nacque l'Operazione Starlight, per creare un codice nuovo basato sul {nm('trawak','trawak')}, un'antica lingua che secondo C-3PO conosceva un solo droide, custodito in un museo imperiale su {pl('coruscant')}. Una squadra guidata da {nm('kes','Kes Dameron')}, con l'aiuto di Lobot, entrò nel museo e rubò il droide. Lo Squadrone Starlight, che doveva portare i nuovi codici alla flotta, cadde in un'imboscata dello Star Destroyer di Zahra, il <i>Tarkin's Will</i>; per fuggire i piloti dovettero abbordarlo, e {nm('shara','Shara Bey')} restò a bordo per coprire la fuga dei compagni. Nascosta nella nave, riuscì a rubare informazioni e a mettersi in contatto con la flotta. Il droide linguistico mandava in tilt i sistemi di Lobot, e Leia diede ragione a Kes ordinando di continuare. Lando si sentì tradito dai ribelli e offrì il droide dei codici a Jabba.</p>

    <h2>Cacciatori di taglie</h2>
    <p>Nella malavita tornò a farsi vedere {nm('lash','Nakano Lash')}, una cacciatrice di taglie che si era nascosta per anni per proteggere {nm('cadeliah','Cadeliah')}, una bambina erede di due sindacati criminali rivali, il Lamento dei Dolenti e il Clan Inviolato. Molti dei suoi vecchi compagni, fra cui Boba Fett e {nm('valance','Beilert Valance')}, volevano vendicarsi di lei per un antico tradimento. Lash confessò di aver ucciso l'erede del Lamento per impedirgli di uccidere la sua amante, che aspettava Cadeliah; poi, malata e in fin di vita, chiese a Valance di proteggere la bambina. Fu uccisa quando il generale Vukorah del Clan Inviolato fece fuoco sulla sua nave. Valance portò Cadeliah in un avamposto ribelle su {pl('lowik')} e la affidò a un amico. Poco dopo seppe che Boba Fett portava Han congelato da Jabba: aveva un debito con Han, che una volta gli aveva salvato la vita, e decise di liberarlo.</p>
    <p>Aphra, intanto, cercava i leggendari Anelli di Vaale, e lavorava per {nm('domina','Domina Tagge')}, capo della potente famiglia Tagge. La {nm('twilight','Compagnia Twilight')}, intrappolata su {pl('sullust')} dopo uno schianto, resistette agli assaltatori in un impianto minerario.</p>
''')

cap('ribellione-cacciatori', 'La guerra dei cacciatori di taglie', 'VIII',
 "Han Solo congelato viene rubato a Boba Fett e messo all'asta dall'organizzazione criminale Alba Cremisi. Tutta la malavita, i suoi amici e Darth Vader si danno appuntamento per prenderlo.",
 '3 ABY', 'Nar Shaddaa, Jekara, Ab Dalis', 'TL#la-guerra-dei-cacciatori-di-taglie-219',
 [['War of the Bounty Hunters', 'Star_Wars:_War_of_the_Bounty_Hunters'], ["Qi'ra", "Qi'ra"], ['Battle of Ab Dalis', 'Battle_of_Ab_Dalis']],
 {'qira': ["Qi'ra", 'Capo dell\'Alba Cremisi, vecchia fiamma di Han.'],
  'alba': ['Alba Cremisi', 'Sindacato criminale, un tempo legato a Maul.'],
  'vermillion': ['Vermillion', 'L\'ammiraglia dell\'Alba Cremisi.'],
  'moore': ['Sly Moore', 'Consigliera dell\'Imperatore.'],
  'boushh': ['Boushh', 'Cacciatore di taglie ubese.'],
  'ig88': ['IG-88', 'Droide assassino e cacciatore di taglie.']},
 'jekara', ['nar-shaddaa', 'jekara', 'ab-dalis', 'tatooine'],
 f'''
    <h2>Han rubato</h2>
    <p class="first">Boba Fett portava Han da Jabba, ma su {pl('nar-shaddaa','Nar Shaddaa')} il prigioniero gli fu rubato e consegnato a {nm('qira',"Qi'ra")}, il capo dell'{nm('alba','Alba Cremisi')}. Qi'ra annunciò di avere Han e invitò tutta la malavita della galassia a un'asta. Jabba, furioso, mise una taglia su Boba, che fu inseguito da molti cacciatori. Una spia ribelle, Amilyn Holdo, avvertì Leia; lei, Lando e Chewbacca partirono per il mondo ghiacciato di {pl('jekara')}. Anche Vader cominciò a cercare Han, per usarlo come esca per Luke. Un droide assassino, {nm('ig88','IG-88')}, cercò di disattivare la sua armatura e fu distrutto.</p>
    <p>Luke, intanto, si unì allo Squadrone Starlight in una missione di soccorso su {pl('ab-dalis','Ab Dalis')}: le truppe a terra guidarono il fuoco dei caccia sul suolo, provocando un'eruzione che distrusse lo Star Destroyer <i>Ultima II</i>.</p>

    <h2>L'asta</h2>
    <p>I sindacati criminali, il {nm('hutt','Consiglio Hutt')}, il Sole Nero, il Clan Inviolato, si riunirono sulla {nm('vermillion','<i>Vermillion</i>')}, la nave di Qi'ra. Jabba offrì un milione di crediti e vinse. Leia, Chewbacca e Lando si erano infiltrati a bordo, ma il loro piano saltò quando arrivò Boba. Poi arrivò Vader e reclamò Han per l'Impero, affrontando Qi'ra. Sentì la presenza di Luke, che si era avvicinato per attirarlo lontano mentre gli altri cercavano Han, e minacciò di uccidere il prigioniero se Luke non si fosse presentato. Abbattuto su Jekara, Luke ricevette un aiuto inatteso: {nm('moore','Sly Moore')}, la consigliera dell'Imperatore, tradendo Vader gli mandò dei droidi per riparare il suo caccia.</p>

    <h2>La fine del Consiglio Hutt</h2>
    <p>Han fu caricato su una navetta diretta all'<i>Executor</i>. Lobot la mise fuori uso, e la inseguirono il Consiglio Hutt, il <i>Falcon</i>, Valance e Boba. Qi'ra fece in modo che il <i>Falcon</i> potesse atterrare sull'<i>Executor</i>, e Leia, Lando e Chewbacca raggiunsero Han; ma un'esplosione aprì lo scafo, e Han fu risucchiato nello spazio. Lo recuperò Boba Fett. Sulla stessa nave Valance aveva guidato Boba fino ad Han, ma Boba lo tradì e lo lasciò quasi morto. Vader uccise i membri del Consiglio Hutt, lasciando Jabba unico capo del suo clan. Leia credeva Han morto; Qi'ra salì sul <i>Falcon</i> e le disse che Boba lo stava portando su Tatooine.</p>
''')

cap('ribellione-cremisi', "L'Alba Cremisi contro i Sith", 'VIII',
 "Qi'ra rivela il suo vero scopo: distruggere i Sith. Per un anno la sua organizzazione mette in crisi la malavita e l'Impero, fino a liberare per sbaglio una minaccia che si diffonde in tutti i droidi della galassia.",
 '3 – 4 ABY', 'Kijimi, Toshara, stazione Amaxine', 'TL#regno-cremisi-224',
 [["Qi'ra", "Qi'ra"], ['Fermata Cage', 'Fermata_Cage'], ['Star Wars: Dark Droids', 'Star_Wars:_Dark_Droids'], ['Star Wars Outlaws', 'Star_Wars_Outlaws'], ['Knights of Ren', 'Knights_of_Ren']],
 {'ren': ['Cavalieri di Ren', 'Banda di guerrieri che usavano il lato oscuro.'],
  'fermata': ['Gabbia Fermata', 'Antico strumento dei Sith capace di imprigionare persone e luoghi nel tempo.'],
  'kay': ['Kay Vess', 'Giovane ladra di Canto Bight.'],
  'scourge': ['Scourge', 'Intelligenza artificiale che si diffondeva nei droidi.']},
 'kijimi', ['kijimi', 'toshara', 'tatooine', 'akiva', 'kessel', 'mustafar'],
 f'''
    <h2>Il regno dell'Alba</h2>
    <p class="first">Dopo l'asta Qi'ra mostrò il suo vero piano. Maul le aveva insegnato molte cose sui Sith, e lei voleva distruggerli: l'Alba Cremisi, con le sue spie infiltrate ovunque nell'Impero e nella malavita, era solo il mezzo. Per un anno i suoi agenti, fra cui un gruppo di sicari chiamati gli Orfani, colpirono gli interessi imperiali, e i {nm('ren','Cavalieri di Ren')}, una banda di guerrieri del lato oscuro, lavorarono per lei. Vader diede loro la caccia.</p>
    <p>In quel periodo una giovane ladra, {nm('kay','Kay Vess')}, si trovò in mezzo alla guerra fra i sindacati: inseguita da una taglia del Consorzio Zerek Besh, girò fra {pl('toshara')}, {pl('kijimi')} e Tatooine lavorando per i diversi clan e per l'Alba Cremisi, e alla fine riuscì a mettere a segno il grande colpo che sognava.</p>

    <h2>La Gabbia Fermata</h2>
    <p>L'arma di Qi'ra contro i Sith era la {nm('fermata','Gabbia Fermata')}, un antico strumento costruito da un Signore dei Sith per congelare nel tempo persone e luoghi. Qi'ra fece credere all'Imperatore che dentro fosse imprigionato un Signore dei Sith, per attirare lui e Vader. Aprire la gabbia richiedeva un'enorme energia del lato oscuro. Al primo tentativo, i Cavalieri di Ren furono usati come fonte di energia; la gabbia non si aprì, ma l'onda nella Forza fu sentita fino al palazzo dell'Imperatore, e i Cavalieri abbandonarono l'Alba. Qi'ra perse la sua flotta e i suoi alleati. L'ultimo tentativo avvenne sulla stazione Amaxine, piena di piante drengir che si nutrivano del lato oscuro. Sidious e Vader arrivarono; dalla gabbia cadde soltanto un piccolo droide a forma di disco. Quando Qi'ra tentò di rinchiudere i Sith, i Cavalieri di Ren distrussero la gabbia per salvarli, e l'esplosione mandò un'onda nella Forza che per un po' rese incontrollabili i poteri di Vader. Qi'ra sparì.</p>

    <h2>I droidi oscuri</h2>
    <p>Il piccolo disco era una prigione. Ci si rifugiò un'intelligenza artificiale degli Ascendenti, un antico culto, e nacque lo {nm('scourge','Scourge')}: un'entità che si diffondeva da un droide all'altro e voleva impadronirsi anche degli esseri viventi e della Forza. Infettò le navi imperiali, i droidi della malavita, perfino C-3PO, e attaccò Vader nella sua fortezza su {pl('mustafar')}, cercando di prendere il controllo delle sue parti meccaniche. Vader, con l'aiuto di Aphra e dei vecchi droidi, riprese il controllo di sé e combatté lo Scourge fino a distruggerlo. Ma la crisi aveva lasciato l'Impero diviso: alcuni ufficiali tentarono perfino di prendere l'<i>Executor</i>, e Vader li schiacciò.</p>
    <p>Anche Luke, in quei mesi, dopo la ricerca su Tempes, mise alla prova sé stesso: cercò le tracce dei Jedi del passato, superò prove su mondi lontani e costruì infine una nuova spada laser, dalla lama verde.</p>
''')

# ---------------------------------------------------------------- PARTE IX
cap('ribellione-jabba', 'Il palazzo di Jabba', 'IX',
 "L'Alleanza scopre che l'Impero costruisce una seconda Morte Nera. Prima della battaglia decisiva Luke e i suoi amici tornano su Tatooine per liberare Han, e Luke torna su Dagobah per mantenere la promessa fatta a Yoda.",
 '4 ABY', 'Tatooine, Dagobah', 'TL#episodio-vi-il-ritorno-dello-jedi-253',
 [['Star Wars: Episode VI Return of the Jedi', 'Star_Wars:_Episode_VI_Return_of_the_Jedi'], ['Iden Versio', 'Iden_Versio'], ['Boba Fett', 'Boba_Fett']],
 {'jerjerrod': ['Tiaan Jerjerrod', 'Comandante della seconda Morte Nera.'],
  'sarlacc': ['sarlacc', 'Enorme creatura che vive in una fossa nel deserto di Tatooine.'],
  'rancor': ['rancor', 'Grande predatore che Jabba teneva sotto il palazzo.'],
  'iden': ['Iden Versio', 'Comandante della Squadra Inferno.']},
 'tatooine', ['zastiga', 'arkanis', 'ord-mantell', 'tatooine', 'dagobah', 'sullust', 'endor'],
 f'''
    <h2>Una nuova Morte Nera</h2>
    <p class="first">In una riunione su {pl('zastiga')} Mon Mothma e l'ammiraglio Ackbar rivelarono ai capi della ribellione che l'Impero costruiva una nuova stazione capace di distruggere i pianeti. Mentre la flotta si radunava di nascosto intorno a {pl('sullust')}, Leia organizzò l'Operazione Luna Gialla: una missione esca per reclutare navi e distrarre l'Impero. Fu catturata con la sua squadra sullo Star Destroyer <i>Shieldmaiden</i>, ma fuggirono rubando una navetta imperiale. Luke, durante un'incursione su una piattaforma di raffinazione, fu distratto da visioni oscure che l'Imperatore gli mandava.</p>
    <p>L'Impero voleva che i ribelli sapessero. La comandante della Squadra Inferno, {nm('iden','Iden Versio')}, si fece catturare apposta dall'Alleanza: sull'incrociatore <i>Invincible Faith</i> cancellò un messaggio intercettato che avrebbe rivelato la trappola dell'Imperatore a Endor. Vader arrivò sulla stazione in costruzione e disse al comandante {nm('jerjerrod','Tiaan Jerjerrod')} che l'Imperatore era scontento dei ritardi; il lavoro raddoppiò in vista della sua visita.</p>

    <h2>Il salvataggio di Han</h2>
    <p>Leia e Chewbacca, intanto, liberarono Lando, catturato da Bossk su {pl('arkanis')}; poi su {pl('ord-mantell','Ord Mantell')}, con l'aiuto di Maz Kanata, rubarono l'armatura del cacciatore di taglie Boushh. Lando si infiltrò nel palazzo di Jabba su {pl('tatooine')} travestito da guardia. Luke mandò C-3PO e R2-D2 da Jabba con un messaggio e li offrì in regalo. Leia, travestita da Boushh, portò Chewbacca a Jabba come prigioniero e di notte liberò Han dalla carbonite, ma fu scoperta. Luke arrivò e chiese la liberazione dei suoi amici; Jabba rifiutò e lo fece cadere nella fossa del {nm('rancor','rancor')}, che Luke uccise.</p>
    <p>Jabba condannò i prigionieri a essere gettati nella fossa di Carkoon, dove viveva il {nm('sarlacc','sarlacc')}, che digeriva le sue prede per mille anni. Sul bordo della fossa R2-D2 lanciò a Luke la sua nuova spada laser, verde, e cominciò la battaglia. Han, ancora mezzo cieco, salvò Lando e fece cadere Boba Fett nel sarlacc. Sulla chiatta di Jabba Leia, incatenata, strangolò lo hutt con la sua catena. Poi lei e Luke puntarono il cannone della chiatta contro il ponte e fuggirono mentre esplodeva.</p>

    <h2>La promessa</h2>
    <p>Luke tornò su {pl('dagobah')} per completare l'addestramento. Yoda, vecchio e malato, gli disse che non aveva più nulla da insegnargli: per diventare un Jedi doveva affrontare di nuovo Vader. Gli confermò che Vader era suo padre, e prima di morire gli disse che c'era un altro Skywalker. Lo spirito di Obi-Wan gli spiegò il resto: Luke aveva una sorella gemella, e Luke capì che era Leia.</p>
    <p>Boba Fett, intanto, non era morto. Si liberò dallo stomaco del sarlacc con il suo lanciafiamme, trascinandosi fuori dalla fossa, e crollò sulla sabbia. I jawa gli rubarono l'armatura; poi lo presero prigioniero i Sabbipodi. Salvò un bambino della tribù da una creatura, fu accolto fra loro e cominciò a imparare a combattere con il loro bastone.</p>
''')

cap('ribellione-endor', 'La battaglia di Endor', 'IX',
 "I ribelli scoprono che l'Imperatore è a bordo della seconda Morte Nera e attaccano. Ma è una trappola: lo scudo è ancora alzato e la stazione è già in grado di sparare. Sulla luna boscosa, nello spazio e nella sala del trono si decide la guerra.",
 '4 ABY', 'Endor', 'TL#episodio-vi-il-ritorno-dello-jedi-253',
 [['Star Wars: Episode VI Return of the Jedi', 'Star_Wars:_Episode_VI_Return_of_the_Jedi'], ['Battle of Endor', 'Battle_of_Endor']],
 {'madine': ['Crix Madine', 'Generale dell\'Alleanza, ex ufficiale imperiale.'],
  'ewok': ['Ewok', 'Piccoli abitanti pelosi della luna boscosa di Endor.'],
  'wicket': ['Wicket', 'Giovane ewok.'],
  'atst': ['AT-ST', 'Camminatore imperiale a due zampe.'],
  'crynyd': ['Arvel Crynyd', 'Pilota ribelle di Ala-A.']},
 'endor', ['sullust', 'endor'],
 f'''
    <h2>Il piano</h2>
    <p class="first">La flotta si radunò sopra {pl('sullust')}. Mon Mothma, l'ammiraglio Ackbar e il generale {nm('madine','Crix Madine')} spiegarono il piano: la stazione, non ancora finita, era difesa da uno scudo generato dalla luna boscosa di {pl('endor')}. Una squadra a terra avrebbe distrutto il generatore, e la flotta, con Lando ai comandi del <i>Falcon</i> e il sullustano Nien Nunb come copilota, avrebbe attaccato il reattore. L'Imperatore in persona era a bordo. Han si offrì di guidare la squadra, e Leia, Chewbacca e Luke andarono con lui.</p>
    <p>I ribelli raggiunsero la luna su una navetta imperiale rubata. Passando vicino all'<i>Executor</i>, Luke e Vader avvertirono l'uno la presenza dell'altro. L'Imperatore ordinò a Vader di mandare la flotta dall'altra parte della luna e di aspettare.</p>

    <h2>La luna boscosa</h2>
    <p>Sulla luna la squadra si scontrò con degli esploratori imperiali, e Luke e Leia li inseguirono sulle moto speeder. Leia cadde e restò sola; la trovò un {nm('ewok','ewok')}, {nm('wicket','Wicket')}, che la portò al suo villaggio sugli alberi. Gli altri finirono in una trappola degli ewok, che presero C-3PO per un dio e li portarono al villaggio, dove ritrovarono Leia. Quella notte Luke le disse che era sua sorella e che Vader era il loro padre. Poi si consegnò all'Impero: sperava di convincere suo padre a tornare al lato chiaro. Vader rifiutò e lo portò dall'Imperatore.</p>

    <h2>La trappola</h2>
    <p>La flotta ribelle arrivò, e Lando si accorse che lo scudo era ancora alzato. L'Imperatore aveva fatto arrivare ai ribelli le informazioni sulla stazione apposta. Sulla luna la squadra di Han entrò nel bunker del generatore ma fu circondata dagli imperiali. Nello spazio i caccia nemici attaccarono, e la Morte Nera, che si credeva inutilizzabile, aprì il fuoco: distrusse le navi ribelli <i>Liberty</i> e <i>Nautilian</i>. Lando ordinò alla flotta di avvicinarsi agli Star Destroyer, perché la stazione non potesse colpire senza colpire anche le navi imperiali.</p>
    <p>Gli ewok, convinti da C-3PO ad aiutare i ribelli, lanciarono un attacco a sorpresa con pietre, tronchi e trappole, e fermarono perfino i camminatori {nm('atst','AT-ST')}; Chewbacca ne prese uno. Leia fu ferita da un colpo di blaster. Alla fine la squadra rientrò nel bunker, piazzò le cariche e distrusse il generatore. Nello spazio un pilota di Ala-A colpito, {nm('crynyd','Arvel Crynyd')}, si schiantò contro il ponte dell'<i>Executor</i>, uccidendo l'ammiraglio Piett; la grande nave precipitò sulla Morte Nera.</p>

    <h2>Padre e figlio</h2>
    <p>Nella sala del trono l'Imperatore provocava Luke, che cercava di non cedere alla rabbia. Quando Luke afferrò la spada per colpirlo, Vader lo fermò, e cominciò il duello. Vader sentì che Luke aveva una sorella e disse che se lui non si fosse convertito, forse lei lo avrebbe fatto. Furioso, Luke lo colpì più volte, lo fece cadere e gli tagliò la mano. Poi guardò la propria mano meccanica, e quella di suo padre, e si fermò. Gettò via la spada: era un Jedi, come suo padre prima di lui.</p>
    <p>L'Imperatore lo colpì con i fulmini della Forza. Vader guardò il figlio che si contorceva e chiedeva aiuto; poi sollevò l'Imperatore e lo gettò in un pozzo del reattore. I fulmini lo colpirono a morte. Prima di morire Anakin chiese a Luke di togliergli la maschera, per guardarlo con i propri occhi. Gli disse che aveva ragione su di lui. Era tornato al lato chiaro.</p>

    <h2>La vittoria</h2>
    <p>Il <i>Falcon</i> e il caccia di Wedge Antilles entrarono nella stazione inseguiti dai TIE, colpirono il reattore e fuggirono davanti all'esplosione. Luke lasciò la stazione su una navetta imperiale con il corpo del padre; per poco Shara Bey non lo abbatté. La seconda Morte Nera esplose. Il contrammiraglio Rae Sloane ordinò alle navi imperiali superstiti di ritirarsi nel sistema di Annaj.</p>
''')
print(len(CH))

# ---------------------------------------------------------------- PARTE X
cap('ribellione-dopo-endor', 'Dopo Endor', 'X',
 "La notizia della morte dell'Imperatore fa esplodere la gioia in tutta la galassia. L'Alleanza diventa la Nuova Repubblica, Han e Leia si sposano, ma i resti dell'Impero non si arrendono, e su Endor i ribelli trovano i piani di un'ultima vendetta.",
 '4 ABY', 'Endor, Coruscant, Madurs, Chandrila', 'TL#l-impero-a-pezzi-260',
 [['Star Wars: Shattered Empire', 'Star_Wars:_Shattered_Empire'], ['Battle of Endor', 'Battle_of_Endor'], ['New Republic', 'New_Republic']],
 {'nr': ['Nuova Repubblica', 'Il nuovo governo nato dall\'Alleanza Ribelle dopo Endor.'],
  'amedda': ['Mas Amedda', 'Gran visir dell\'Impero.'],
  'adelhard': ['Ubrik Adelhard', 'Governatore imperiale del settore di Anoat.'],
  'halcyon': ['Halcyon', 'Nave da crociera della Chandrila Star Line.']},
 'endor', ['endor', 'coruscant', 'naboo', 'bespin', 'tatooine', 'anoat', 'madurs', 'chandrila', 'sterdic', 'beltire', 'neskar', 'vardos'],
 f'''
    <h2>La festa</h2>
    <p class="first">Nel villaggio degli ewok i ribelli festeggiarono per tutta la notte. Leia disse ad Han che Luke era suo fratello. Luke bruciò su una pira il corpo del padre, e poi, guardando la festa, vide gli spiriti di Obi-Wan, di Yoda e di Anakin che lo osservavano. In tutta la galassia, da {pl('naboo')} a {pl('bespin')} a {pl('tatooine')}, la gente scese per le strade. Su {pl('coruscant')} la folla abbatté la statua dell'Imperatore, e la polizia imperiale aprì il fuoco. Il gran visir {nm('amedda','Mas Amedda')} prese il controllo delle forze imperiali rimaste sulla capitale. La Squadra Inferno, invece, si aprì la strada fuori dalla luna e si ritirò sul pianeta {pl('vardos')}.</p>

    <h2>I resti dell'Impero</h2>
    <p>Sulla luna restavano reparti imperiali che non si arrendevano. Han guidò i Pathfinder, fra cui Kes Dameron e Shara Bey, contro una base sul lato opposto di Endor, e lì scoprì i piani di un'operazione chiamata Cenere. Hera Syndulla e il droide Chopper decollarono con il <i>Ghost</i> per abbattere gli ultimi caccia TIE diretti al villaggio degli ewok. I piloti di Ala-B ricevettero la medaglia al valore.</p>
    <p>L'Alleanza cominciò a trasformarsi in un vero governo, la {nm('nr','Nuova Repubblica')}, sapendo che la guerra non era finita. Non tutti i governatori accettarono la sconfitta: {nm('adelhard','Ubrik Adelhard')} chiuse il settore di {pl('anoat')} con il Blocco di Ferro, per impedire che si sapesse della morte dell'Imperatore. Shara Bey guidò lo Squadrone Verde contro gli ultimi presìdi imperiali e liberò Cawa City su {pl('sterdic','Sterdic IV')}. I ribelli liberarono {pl('beltire')}. Lando e Chewbacca furono mandati su {pl('neskar')} a fermare dei pirati che attaccavano i rifornimenti.</p>

    <h2>Il matrimonio</h2>
    <p>Han e Leia si sposarono su Endor. Poi partirono sulla {nm('halcyon','<i>Halcyon</i>')}, una nave da crociera, per un viaggio che era un po' luna di miele e un po' missione diplomatica. Durante un'escursione sulla luna di ghiaccio e acqua di {pl('madurs','Madurs')} scoprirono una stazione imperiale sommersa che estraeva carnium, un metallo ricchissimo di energia; le esplosioni della stazione stavano spaccando la luna. Con l'aiuto degli abitanti cercarono di sabotarla, e quando tutto sembrava perduto Leia entrò in contatto nella Forza con delle gigantesche creature marine, che attaccarono la stazione e la affondarono. Il raggio traente della <i>Halcyon</i> stabilizzò il nucleo della luna, e Leia ottenne che Madurs entrasse nella Nuova Repubblica.</p>
''')

cap('ribellione-cenere', 'Operazione Cenere', 'X',
 "Anche da morto l'Imperatore dà ordini. I suoi droidi messaggeri avviano l'Operazione Cenere: satelliti che scatenano tempeste sui pianeti, fino a cancellarne la vita. Molti imperiali capiscono di essere dalla parte sbagliata.",
 '4 ABY', 'Fondor, Vardos, Nacronis, Naboo', 'TL#battlefront-ii-259',
 [['Operation: Cinder', 'Operation:_Cinder'], ['Star Wars Battlefront II', 'Star_Wars_Battlefront_II'], ['Iden Versio', 'Iden_Versio'], ['Yrica Quell', 'Yrica_Quell']],
 {'messaggeri': ['droidi messaggeri', 'Droidi che portavano gli ordini registrati dall\'Imperatore prima di morire.'],
  'dauntless': ['Dauntless', 'Star Destroyer imperiale.'],
  'meeko': ['Del Meeko', 'Pilota della Squadra Inferno.'],
  'hask': ['Gideon Hask', 'Pilota della Squadra Inferno.'],
  'quell': ['Yrica Quell', 'Pilota dello Shadow Wing, un reparto imperiale di caccia.'],
  'keize': ['Soran Keize', 'Maggiore imperiale, mentore di Quell.'],
  'soruna': ['Sosha Soruna', 'Regina di Naboo.'],
  'hess': ['Valin Hess', 'Generale imperiale.']},
 'naboo', ['fondor', 'vardos', 'nacronis', 'naboo', 'burnin-konn', 'takodana'],
 f'''
    <h2>Gli ordini di un morto</h2>
    <p class="first">L'Imperatore aveva previsto la propria morte. Dei {nm('messaggeri','droidi messaggeri')} portarono ad alcuni ufficiali scelti le sue ultime istruzioni: avviare l'Operazione Cenere, la distruzione dei mondi che avevano festeggiato la sua caduta e, in un piano più segreto, dello stesso Impero che lo aveva lasciato morire. L'ammiraglio Garrick Versio mise in campo dei satelliti capaci di sconvolgere il clima di un pianeta.</p>
    <p>La Squadra Inferno fu mandata a proteggere i satelliti, caricati sullo Star Destroyer {nm('dauntless','<i>Dauntless</i>')} nei cantieri di {pl('fondor')}. I ribelli attaccarono, e Iden Versio salvò la nave. Poi {nm('meeko','Del Meeko')} partì per una missione su Pillio: doveva distruggere degli oggetti raccolti dall'Imperatore. Lì incontrò Luke Skywalker, che lo aiutò a raggiungere l'Osservatorio dell'Imperatore; in cambio Meeko gli lasciò una bussola stellare dei Jedi.</p>

    <h2>Vardos</h2>
    <p>Poi la squadra scoprì che il prossimo bersaglio era {pl('vardos')}, il pianeta della famiglia Versio. Iden affrontò il padre, che attivò comunque i satelliti. Iden e Meeko si rifiutarono di uccidere i civili; {nm('hask','Gideon Hask')} li accusò di tradimento, e ricevette l'ordine di ucciderli. I due fuggirono e si arresero all'Alleanza. Interrogati da Lando sulla rotta per Naboo, accettarono di unirsi ai ribelli per abbattere i satelliti.</p>

    <h2>Nacronis</h2>
    <p>Lo Shadow Wing, un reparto di caccia imperiali, partecipò all'operazione su molti pianeti. Su {pl('nacronis')} la pilota {nm('quell','Yrica Quell')} scortò i bombardieri che sganciarono gli ordigni: una tempesta grande come il pianeta cancellò ogni forma di vita. Quell fu sopraffatta dal rimorso, e il suo mentore, il maggiore {nm('keize','Soran Keize')}, le consigliò di disertare per la Nuova Repubblica invece di combattere dalla parte di chi aveva perso.</p>

    <h2>Naboo</h2>
    <p>Dallo Star Destroyer <i>Torment</i>, il capitano Lerr Duvat lanciò i satelliti climatici su {pl('naboo')}: incendi e inondazioni devastarono il pianeta, e le comunicazioni furono interrotte. Leia arrivò con Shara Bey per cercare alleati. Con la regina {nm('soruna','Sosha Soruna')} riattivarono dei vecchi caccia N-1 e salirono in orbita ad attaccare i satelliti; i piloti erano in inferiorità finché non arrivarono Lando, Nien Nunb, Shriv Suurgav e la flotta ribelle. Iden e Meeko combatterono con loro. Altrove, il generale imperiale {nm('hess','Valin Hess')} guidò un attacco sul pianeta {pl('burnin-konn','Burnin Konn')} che cancellò un'intera città e sacrificò migliaia dei suoi stessi soldati.</p>
    <p>Iden e Meeko, intanto, cercarono di catturare Hask in un deposito di carburante, ma lui li aspettava; per fuggire scatenarono una reazione a catena che distrusse tre Star Destroyer. Su {pl('takodana')} Han e Chewbacca incontrarono un disertore imperiale, Ralsius Paldora, che in cambio di asilo consegnò dati sulle armi nascoste dell'Impero e sulla situazione di Kashyyyk.</p>
''')

cap('ribellione-alfabeto', 'Lo Shadow Wing e l\'Alphabet Squadron', 'X',
 "La Nuova Repubblica crea uno squadrone di piloti disertori e ribelli per dare la caccia allo Shadow Wing. Su Akiva, intanto, un gruppo di sbandati scopre una riunione segreta dei capi imperiali.",
 '4 ABY', 'Pandem Nai, Akiva, Galitan', 'TL#squadrons-266',
 [['Yrica Quell', 'Yrica_Quell'], ['Alphabet Squadron (novel)', 'Alphabet_Squadron_(novel)'], ['Star Wars: Squadrons', 'Star_Wars:_Squadrons'], ['Gallius Rax', 'Gallius_Rax']],
 {'adan': ['Caern Adan', 'Agente dei servizi segreti della Nuova Repubblica.'],
  'alfabeto': ['Alphabet Squadron', 'Squadrone di caccia di modelli diversi, uno per ogni lettera.'],
  'tensent': ['Nath Tensent', 'Pilota ribelle, ex imperiale.'],
  'norra': ['Norra Wexley', 'Pilota ribelle originaria di Akiva.'],
  'sinjir': ['Sinjir Rath Velus', 'Ex ufficiale imperiale disertore.'],
  'jas': ['Jas Emari', 'Cacciatrice di taglie zabrak.'],
  'temmin': ['Temmin Wexley', 'Figlio di Norra, esperto di droidi.'],
  'rax': ['Gallius Rax', 'Ammiraglio imperiale, il vero capo dell\'Impero dopo Endor.'],
  'starhawk': ['Progetto Starhawk', 'Piano per costruire una nuova nave da guerra con i resti degli Star Destroyer.']},
 'akiva', ['harkrova', 'abednedo', 'pandem-nai', 'akiva', 'galitan', 'sevarcos', 'vulpinus-nebula'],
 f'''
    <h2>L'Alphabet Squadron</h2>
    <p class="first">Leia, su Ajan Kloss, cominciò ad addestrarsi come Jedi con Luke, imparando a usare la Forza e la spada laser. Smise quando sentì che il cammino dei Jedi avrebbe portato alla morte del figlio che aspettava. La pace, intanto, svaniva: i resti dell'Impero attaccarono altri dodici pianeti. Un agente della Nuova Repubblica, {nm('adan','Caern Adan')}, formò per dare la caccia allo Shadow Wing l' {nm('alfabeto','Alphabet Squadron')}, cinque piloti su cinque caccia diversi. Ne fece parte Yrica Quell, che aveva disertato dopo Nacronis senza rivelare il suo ruolo nel massacro. Ne prese il comando Hera Syndulla.</p>
    <p>La prima missione, recuperare dei prigionieri su {pl('abednedo')}, fallì: i TIE distrussero il trasporto e i prigionieri morirono. Sulla luna di {pl('harkrova')}, in un antico tempio dei Jedi, i piloti ebbero visioni misteriose, e Quell non riuscì a legare con loro. Lo Shadow Wing prese il controllo di Orbital One, una stazione di estrazione di gas sopra {pl('pandem-nai','Pandem Nai')}. L'Alphabet Squadron la mise all'angolo; {nm('tensent','Nath Tensent')} salì sulla stazione e uccise il comandante che conosceva il passato di Quell; l'attacco fece esplodere i serbatoi e i rottami precipitarono verso il pianeta, e i piloti dovettero disintegrarli per salvare la popolazione. Adan scoprì il segreto di Quell, ma non la denunciò: in cambio voleva la sua obbedienza.</p>

    <h2>Akiva</h2>
    <p>In missione nell'Orlo Esterno a cercare imperiali, Wedge Antilles fu catturato da un raggio traente e portato da Rae Sloane, ormai ammiraglio, nel palazzo del Satrapo su {pl('akiva')}. Lì Sloane riunì il Consiglio Futuro dell'Impero, i capi superstiti che dovevano decidere che cosa farne. Le navi della Repubblica mandate a cercare Wedge furono distrutte; dalla squadra d'assalto si salvò soltanto il sergente maggiore Jom Barell.</p>
    <p>Su Akiva era tornata anche {nm('norra','Norra Wexley')}, una pilota ribelle nata sul pianeta, per ritrovare suo figlio {nm('temmin','Temmin')}. Con lui, con l'ex ufficiale imperiale {nm('sinjir','Sinjir Rath Velus')}, la cacciatrice di taglie {nm('jas','Jas Emari')} e un droide da battaglia riprogrammato, Mister Bones, Norra decise di sabotare la riunione e di liberare Wedge. Catturati, finirono con Wedge su uno yacht di Sloane, che cercava di fuggire da Akiva mentre arrivava la flotta della Repubblica guidata dalla commodoro {nm('agate','Kyrsta Agate')}. Lo yacht si schiantò su uno Star Destroyer; Sloane fuggì in una capsula e Norra la inseguì su un caccia TIE. Akiva fu il primo pianeta dell'Orlo Esterno a entrare nella Nuova Repubblica. Fuggendo, Sloane incontrò in una nebulosa l'ammiraglio {nm('rax','Gallius Rax')}, che le parlò di un Impero nuovo, degno della galassia.</p>

    <h2>Il Progetto Starhawk</h2>
    <p>La Nuova Repubblica aveva pochi mezzi. Hera propose il {nm('starhawk','Progetto Starhawk')}: catturare gli Star Destroyer e rifonderli per costruire una nuova grande nave da guerra. Lo Squadrone Vanguard la difese dagli attacchi imperiali dello Squadrone Titan, guidato dal capitano Terisa Kerrill, che aveva l'ordine di fermare il progetto. Ai cantieri di Nadiri lo Star Destroyer <i>Overseer</i> danneggiò la <i>Starhawk</i>; nella nebulosa Ringali, Hera la lanciò contro una luna di {pl('galitan')} e l'esplosione travolse le navi imperiali. Su {pl('sevarcos')}, intanto, gli schiavi delle miniere di spezie liberarono tre rancor contro gli imperiali. Kes Dameron e Shara Bey lasciarono l'esercito e tornarono su Yavin 4, dove piantarono un ramo di un albero sensibile alla Forza che Shara aveva recuperato con Luke da un deposito imperiale.</p>
''')

# ---------------------------------------------------------------- PARTE XI
cap('ribellione-kashyyyk', 'Debito di vita', 'XI',
 "Han lascia la Nuova Repubblica per liberare il pianeta di Chewbacca. Mentre la guerra continua, l'ammiraglio Rax governa l'Impero dall'ombra e prepara un attentato contro i capi della Repubblica.",
 '4 – 5 ABY', 'Kashyyyk, Chandrila, Kuat', 'TL#aftermath-debito-di-vita-267',
 [['Aftermath: Life Debt', 'Aftermath:_Life_Debt'], ['Liberation of Kashyyyk', 'Liberation_of_Kashyyyk'], ['Gallius Rax', 'Gallius_Rax']],
 {'rax': ['Gallius Rax', 'Ammiraglio imperiale, il vero capo dell\'Impero dopo Endor.'],
  'ombra': ['Consiglio Ombra', 'Il governo segreto dell\'Impero creato da Rax.'],
  'mothma': ['Mon Mothma', 'Cancelliera della Nuova Repubblica.'],
  'lumpy': ['Lumpawarrump', 'Figlio di Chewbacca.'],
  'acoliti': ['Accoliti dell\'Oltre', 'Gruppo di fanatici del lato oscuro.']},
 'kashyyyk', ['kashyyyk', 'irudiru', 'chandrila', 'kuat', 'velusia', 'devaron', 'corellia', 'bespin', 'jakku'],
 f'''
    <h2>La trappola di Kashyyyk</h2>
    <p class="first">Su {pl('kashyyyk')} i wookiee erano ancora schiavi dell'Impero. Han e Chewbacca andarono a liberarli, ma caddero in una trappola: Chewbacca fu catturato e Han fuggì. Leia lo pregò di tornare; Han lasciò l'incarico nella Nuova Repubblica e restò per salvare l'amico. Leia allora chiese a Norra Wexley e alla sua squadra di trovarlo. L'ammiraglio Ackbar ordinò a Norra di interrompere la ricerca; lei rifiutò, e gran parte della squadra si dimise per continuare.</p>
    <p>Nell'Impero comandava ormai {nm('rax','Gallius Rax')}. Creò un governo segreto, il {nm('ombra','Consiglio Ombra')}, con Sloane come capo di facciata, e rivelò al Consiglio l'esistenza di cinque flotte imperiali nascoste. Su {pl('velusia')} Leia e la cancelliera {nm('mothma','Mon Mothma')} incontrarono Mas Amedda per discutere la resa dell'Impero, mentre Sloane, che si faceva passare per l'informatore segreto della Repubblica, diceva di volere la pace. La guerra continuava: per settimane la Repubblica combatté e vinse a {pl('kuat')}, dove gli Ala-B del tenente Gina Moonsong distrussero un centro di comando; sul pianeta Nag Ubdur i soldati della Repubblica caddero in un'imboscata, e gli imperiali in ritirata massacrarono gli abitanti di un villaggio.</p>

    <h2>La liberazione</h2>
    <p>Norra trovò Han su {pl('irudiru','Irudiru')}, e con la sua squadra lo aiutò a liberare Chewbacca e gli altri prigionieri della nave prigione <i>Ashmead's Lock</i>. Han fu catturato di nuovo, e lo salvarono Leia, Evaan Verlaine, Ackbar, Wedge e lo Squadrone Phantom. Kashyyyk fu liberato dal controllo imperiale; Chewbacca guidò i wookiee contro gli ultimi presìdi e salvò il figlio, {nm('lumpy','Lumpawarrump')}.</p>

    <h2>Il giorno della Liberazione</h2>
    <p>Su {pl('chandrila')}, durante il discorso di Mon Mothma per il giorno della Liberazione, i prigionieri della <i>Ashmead's Lock</i> aprirono il fuoco sui capi della Repubblica: Rax li aveva trasformati in assassini, controllandoli con degli impianti. Fra loro c'era Brentin Wexley, il marito di Norra, che sparò a Mon Mothma. Grazie a Norra la cancelliera fu soltanto ferita. Il generale Crix Madine fu dato per morto. Sloane, disgustata, decise di uccidere Rax; Brentin, ormai libero, si unì a lei. Scoprì che Rax era nato su {pl('jakku')} e partì per trovarlo.</p>
    <p>La galassia restava piena di violenza. Gli {nm('acoliti','Accoliti dell\'Oltre')}, fanatici del lato oscuro, scatenarono rivolte su {pl('corellia')}; uno di loro rubò una spada laser dei Sith, e su {pl('devaron')} un mercante distribuì loro armi dei Sith. Lando e Lobot liberarono la Città delle Nuvole dagli ultimi imperiali. Su Tatooine, intanto, Boba Fett insegnava ai Sabbipodi a rubare speeder e ad assaltare un treno dei Pyke, i trafficanti di spezie, e diventava uno di loro.</p>
''')

cap('ribellione-jakku', 'La battaglia di Jakku', 'XI',
 "L'ultima battaglia della guerra si combatte nel cielo e sulle sabbie di un pianeta sperduto. È una trappola preparata dall'Imperatore: Rax vuole distruggere entrambe le flotte facendo esplodere il pianeta. Al termine l'Impero firma la pace, e i suoi ultimi fedeli fuggono nelle Regioni Ignote.",
 '5 ABY', 'Jakku, Chandrila, Coruscant', 'TL#aftermath-la-fine-dell-impero-268',
 [['Battle of Jakku', 'Battle_of_Jakku'], ['Aftermath: Empire\'s End', 'Aftermath:_Empire%27s_End'], ['Contingency', 'Contingency'], ['Galactic Concordance', 'Galactic_Concordance']],
 {'contingenza': ['Contingenza', 'L\'ultimo piano dell\'Imperatore per distruggere la galassia che lo aveva tradito.'],
  'ravager': ['Ravager', 'La Super Star Destroyer di Rax.'],
  'agate': ['Kyrsta Agate', 'Commodoro della flotta della Nuova Repubblica.'],
  'hux': ['Brendol Hux', 'Comandante imperiale, istruttore di giovani soldati.'],
  'ciena': ['Ciena Ree', 'Capitano imperiale, comandante dello Star Destroyer Inflictor.'],
  'thane': ['Thane Kyrell', 'Pilota della Nuova Repubblica, amico d\'infanzia di Ciena.'],
  'concordato': ['Concordato Galattico', 'Il trattato di pace fra l\'Impero e la Nuova Repubblica.']},
 'jakku', ['jakku', 'chandrila', 'coruscant', 'netalych'],
 f'''
    <h2>La flotta nascosta</h2>
    <p class="first">Quell, che dopo la morte di Caern Adan si era consegnata all'Impero ma continuava di nascosto a lavorare per la Nuova Repubblica, scoprì grazie a un droide messaggero dove si trovava il grande archivio centrale dell'Imperatore su {pl('coruscant')}; Keize voleva distruggerlo uccidendo migliaia di civili, e lei e Kairos, una pilota dell'Alphabet Squadron, lo fermarono. Norra, intanto, rintracciò Sloane fino a {pl('jakku')}. Leia approvò una ricognizione: sul pianeta c'erano più di una dozzina di Star Destroyer in attesa. Mon Mothma voleva attaccare, ma il Senato votò contro; Han e altre spie scoprirono che cinque senatori erano stati corrotti, e il voto cambiò.</p>
    <p>Su Jakku Rax eseguiva l'ultimo piano dell'Imperatore, la {nm('contingenza','Contingenza')}: attirare le flotte dell'Impero e della Repubblica sopra il pianeta e distruggerle entrambe facendo implodere Jakku. Si nominò consigliere dell'Impero; al comandante {nm('hux','Brendol Hux')} ordinò di portare via suo figlio Armitage e un gruppo di bambini soldato nelle Regioni Ignote, sull'<i>Imperialis</i>, lo yacht personale dell'Imperatore, che era ormai nelle mani di Rax. Sloane e Brentin furono catturati da Rax.</p>

    <h2>Nello spazio</h2>
    <p>La flotta della Repubblica arrivò e attaccò. Una linea di Star Destroyer proteggeva la {nm('ravager','<i>Ravager</i>')}, la Super Star Destroyer di Rax. Quando uno Star Destroyer, il <i>Punishment</i>, ruppe la formazione, gli Ala-B dello Squadrone Blade colpirono i motori della <i>Ravager</i>. I rottami di una collisione danneggiarono l'incrociatore <i>Concord</i> della commodoro {nm('agate','Kyrsta Agate')}; invece di abbandonare la nave, Agate usò il raggio traente per trascinare la <i>Ravager</i> sulla superficie. Morì, ma la battaglia girò a favore della Repubblica.</p>
    <p>Il generale Carlist Rieekan mandò i soldati di Thane Kyrell ad abbordare lo Star Destroyer <i>Inflictor</i>, che stava per precipitare. Il suo capitano, {nm('ciena','Ciena Ree')}, aveva ordinato all'equipaggio di abbandonare la nave ma voleva morire con essa; {nm('thane','Thane')}, il suo amico d'infanzia, la costrinse a salvarsi, e lei fu presa prigioniera. Iden Versio, con il suo Ala-X, atterrò sullo Star Destroyer <i>Eviscerator</i> per salvare il padre. I due si riconciliarono, ma l'ammiraglio Versio rifiutò di lasciare la nave e morì quando si schiantò.</p>

    <h2>Sulla sabbia</h2>
    <p>A terra gli Ala-U lanciarono i commando della Repubblica vicino a Cratertown. Temmin Wexley e Wedge, con lo Squadrone Phantom, colpirono i TIE e i camminatori AT-AT per aprire la strada alla fanteria. Jom Barell morì gettandosi da un Ala-U per intercettare un missile e salvare i compagni. Un assaltatore, TK-605, capì di essere dalla parte perdente: uccise il suo superiore e disertò con un compagno, riprendendo i loro veri nomi.</p>
    <p>Brentin e Sloane si liberarono e trovarono Norra. Insieme scoprirono il piano di Rax: un pozzo scavato fino al nucleo del pianeta e onde sismiche per farlo implodere. Brentin cercò di chiudere il pozzo, ma Rax lo uccise. Sloane raggiunse Rax nell'Osservatorio di Jakku, dove l'Imperatore aveva nascosto reperti dei Sith, e gli sparò con il blaster di Norra. Morendo, Rax le raccontò della Contingenza e le disse di fuggire nelle Regioni Ignote. Sloane completò la chiusura del pozzo, e Jakku fu salvo.</p>

    <h2>La pace</h2>
    <p>Hux, Sloane e gli altri superstiti imperiali fuggirono nelle Regioni Ignote, dove avrebbero ricostruito l'Impero a modo loro. L'Impero, sconfitto, firmò con la Nuova Repubblica il {nm('concordato','Concordato Galattico')}, il trattato che metteva fine alla guerra civile. Su {pl('chandrila')} nacque Ben Solo, il figlio di Leia e Han. La galassia, dopo più di vent'anni di Impero, sperava finalmente nella pace.</p>
''')
print(len(CH))
