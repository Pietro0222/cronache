# Genera i capitoli del Volume VI (La Nuova Repubblica) in v6/cap
import json, os
D = '/home/claude/build/v6/cap/'
C = '#58C08A'
CH = []

EXTRA={}
def cap(slug, title, part, pres, data, luogo, datalink, src, notes, c, pts, body, lv=6, ar="'nr'"):
    notes=dict(notes); notes.update(EXTRA.get(slug,{}))
    m = "{c:'%s',col:'%s',pts:[%s],lab:{},lv:%d,ar:[%s]}" % (c, C, ','.join(repr(p) for p in pts), lv, ar)
    meta = dict(title=title, part=part, pres=pres, data=data, luogo=luogo, datalink=datalink, src=src, notes=notes, map=m)
    open(D + slug + '.html', 'w').write('<!--json\n' + json.dumps(meta, ensure_ascii=False) + '\n-->\n' + body.strip('\n') + '\n')
    CH.append((part, slug))

EXTRA={
 'nuova-salvataggio':{'boba':['Boba Fett','Cacciatore di taglie, figlio clone di Jango Fett.'],'luke':['Luke Skywalker','Maestro Jedi, figlio di Anakin Skywalker e fratello di Leia.']},
}

def pl(k, t=None): return f'<a class="pl" data-p="{k}">{t or k.capitalize()}</a>'
def nm(k, t): return f'<span class="nm" data-n="{k}">{t}</span>'
def dt(t): return f'<span class="dt">{t}</span>'


# ---------------------------------------------------------------- PARTE I
cap('nuova-concordato', 'Una repubblica senza esercito', 'I',
 "Il trattato di Jakku mette fine alla guerra civile. La Nuova Repubblica smobilita la sua flotta e affida la pace al Senato, mentre nell'Orlo Esterno i resti dell'Impero, i pirati e i disertori si contendono quello che la Repubblica non riesce a controllare.",
 '5 – 7 ABY', 'Chandrila, Jakku, Kaddak, Rothana', 'TL#dottoressa-aphra-2025-agente-del-caos-296',
 [['Galactic Concordance', 'Galactic_Concordance'], ['Military Disarmament Act', 'Military_Disarmament_Act'], ['Terex', 'Terex'], ['Corlac', 'Corlac'], ['Doctor Aphra – Chaos Agent', 'Doctor_Aphra_–_Chaos_Agent']],
 {'luke': ['Luke Skywalker', 'Cavaliere Jedi, figlio di Anakin Skywalker e fratello gemello di Leia.'], 'concordato': ['Concordato Galattico', 'Il trattato di pace fra l\'Impero e la Nuova Repubblica.'],
  'mothma': ['Mon Mothma', 'Ex senatrice di Chandrila, fondatrice dell\'Alleanza Ribelle e Cancelliere della Nuova Repubblica.'],
  'disarmo': ['Legge sul disarmo militare', 'La legge voluta da Mon Mothma che ridusse drasticamente le forze armate della Nuova Repubblica.'],
  'signori': ['signori della guerra', 'Ufficiali imperiali che dopo la caduta dell\'Impero governavano da soli un pianeta o un settore.'],
  'terex': ['Terex', 'Ex assaltatore imperiale, matricola TK-603.'],
  'corlac': ['Corlac', 'Ex assaltatore imperiale, matricola TK-605, compagno di diserzione di Terex.'],
  'carrion': ['Carrion Spike', 'La nave sperimentale del gran moff Tarkin, dotata di un dispositivo di occultamento.'],
  'ranc': ['Banda Ranc', 'Banda di pirati dell\'Orlo Esterno.'],
  'aphra': ['Chelli Aphra', 'Archeologa senza scrupoli, un tempo al servizio di Darth Vader.'],
  'dagger': ['DAGGER', 'Agenzia della Nuova Repubblica per le operazioni riservate.'],
  'phasma': ['Phasma', 'Guerriera nata su Parnassos, futuro capitano del Primo Ordine.']},
 'chandrila', ['chandrila', 'jakku', 'kaddak', 'rothana', 'parnassos', 'aargau'],
 f'''
    <h2>La pace di Chandrila</h2>
    <p class="first">Nel {dt('5 ABY')} il {nm('concordato','Concordato Galattico')}, firmato su {pl('chandrila')} dopo la battaglia di {pl('jakku')}, chiuse la guerra civile. L'Impero riconobbe la sconfitta, accettò di pagare riparazioni ai mondi che aveva oppresso e di non ricostruire le sue forze. Lo stesso giorno, nella capitale Hanna City, nacque Ben Solo, il figlio di Leia e di Han. Per molti fu un presagio felice.</p>
    <p>A guidare la Nuova Repubblica era il Cancelliere {nm('mothma','Mon Mothma')}, che aveva fondato l'Alleanza Ribelle. Mon Mothma temeva che un grande esercito, finita la guerra, diventasse lo strumento di un nuovo tiranno, come era successo con i cloni della vecchia Repubblica. Fece approvare la {nm('disarmo','Legge sul disarmo militare')}, che congedò gran parte dei soldati e mise in disarmo le navi da guerra. La difesa dei mondi passò in buona parte ai governi locali. Leia, che in Senato rappresentava i sopravvissuti di Alderaan, era fra i pochi a pensare che la guerra non fosse davvero finita.</p>

    <h2>L'Orlo senza legge</h2>
    <p>Nei mondi del Nucleo la pace era reale. Nell'Orlo Esterno la Repubblica era quasi assente. Qui i {nm('signori','signori della guerra')} imperiali tenevano ancora interi sistemi con i loro soldati, le bande criminali si spartivano i territori lasciati liberi dagli Hutt e dall'Impero, e i pirati attaccavano i convogli che i pochi caccia della Repubblica non riuscivano a proteggere. Molti veterani di entrambe le parti, rimasti senza lavoro, vendevano la loro esperienza al miglior offerente. Su {pl('parnassos')}, un mondo isolato e devastato, nel {dt('6 ABY')} nacque una bambina destinata a diventare la temuta {nm('phasma','Phasma')}.</p>
    <p>Fra loro c'erano due assaltatori sopravvissuti a Jakku. Durante la battaglia {nm('corlac','Corlac')} aveva ucciso il suo caporale e convinto il compagno, {nm('terex','Terex')}, a seppellire l'armatura e fuggire. Per un anno i due vissero di rottami sul pianeta, costruendo una nave con la testa di un AT-AT e le ali di un intercettore TIE. Poi andarono su {pl('kaddak')}, dove Corlac aveva amici nella malavita: Wenda e Bett, che gestivano un'officina di riparazioni e recuperi.</p>
    <p>Terex sognava ancora di ricostruire l'Impero. Corlac sfruttò quel sogno: Terex aveva fatto la guardia ai cantieri imperiali di {pl('rothana')}, abbandonati ma ancora sorvegliati da droidi e sistemi automatici, e ne conosceva i codici. Con il pretesto di una nuova flotta imperiale, i tre lo convinsero ad aprire loro le porte. Nel {dt('7 ABY')} i cantieri erano in loro mano. Mentre Terex riparava la {nm('carrion','<i>Carrion Spike</i>')}, la nave di Tarkin, Corlac confidò alle due donne che il piano imperiale era una finzione: le navi sarebbero servite a una flotta pirata, e Terex, finito il lavoro, andava eliminato. Terex lo ascoltò di nascosto attraverso il comunicatore. Attivò le armi della nave e distrusse la torre di controllo, uccidendo i tre. Preso atto che l'Impero era davvero finito, prese il comando della loro banda, la {nm('ranc','Banda Ranc')}, e cominciò a farsi chiamare Lord Terex.</p>

    <h2>Agenti della Repubblica</h2>
    <p>Per controllare un territorio così vasto la Repubblica ricorreva anche a persone di dubbia fama. L'archeologa {nm('aphra','Chelli Aphra')}, che aveva lavorato per Darth Vader, fu catturata e, per evitare la prigione, accettò di lavorare per un'agenzia segreta della Repubblica, la {nm('dagger','DAGGER')}. Per tenerla sotto controllo le furono bloccati i tatuaggi elettronici che le permettevano di violare i sistemi informatici. Fu mandata con {nm('luke','Luke Skywalker')} su {pl('aargau')} a recuperare un antico manufatto conteso da un collezionista della malavita, con Han Solo a restituire un'opera d'arte rubata a un vecchio gangster e con Chewbacca a proteggere un incontro diplomatico in un regno del deserto.</p>
    <p>Luke, da parte sua, girava la galassia per raccogliere quello che restava della tradizione dei Jedi. Fra le sue scoperte di quegli anni ci fu il tesoro nascosto di Jocasta Nu, l'ultima bibliotecaria del Tempio Jedi, che dopo l'Ordine 66 aveva cercato di salvare una parte degli archivi.</p>
''')

cap('nuova-fenril', 'La crisi di Fenril', 'I',
 "Un settore dell'Orlo chiede di entrare nella Repubblica, ma dietro la trattativa si nasconde un complotto. Pirati armati come un esercito, un popolo ridotto in schiavitù e una vecchia flotta separatista mettono alla prova la nuova pace.",
 'c. 6 ABY', 'Settore Fenril, Chandrila, Bespin', 'TL#star-wars-2025-nuova-repubblica-295',
 [['Star Wars (2025)', 'Star_Wars_(2025)'], ['Fenril Consortium', 'Fenril_Consortium'], ['Zantarrk Gang', 'Zantarrk_Gang'], ['Reyna Oskure', 'Reyna_Oskure'], ['Crown of Verity', 'Crown_of_Verity']],
 {'fenril': ['settore Fenril', 'Settore dell\'Orlo, formato da mondi come Pirros, Kaltrais e Nagi.'],
  'rynn': ['Rynn Zenat', 'Pilota della Nuova Repubblica, compagna di squadriglia di Luke.'],
  'pirrosi': ['pirrosi', 'Gli abitanti di Pirros, mondo guida del settore Fenril.'],
  'zantarrk': ['Banda Zantarrk', 'Banda criminale armata come un esercito, con assaltatori propri.'],
  'nagai': ['nagai', 'Popolo umanoide del pianeta Nagi.'],
  'corona': ['Corona della Verità', 'Antico manufatto jedi: chi la indossa non può essere ingannato né mentire.'],
  'valance': ['Beilert Valance', 'Ex ufficiale imperiale reso cyborg, poi cacciatore di taglie.'],
  'oskure': ['Reyna Oskure', 'Una strega anzati al servizio dei governanti del settore Fenril.'],
  'consorzio': ['Consorzio di Fenril', 'L\'alleanza dei mondi del settore Fenril contraria alla Nuova Repubblica.']},
 'chandrila', ['chandrila', 'bespin'],
 f'''
    <h2>L'imboscata</h2>
    <p class="first">Intorno al {dt('6 ABY')}, ai margini del {nm('fenril','settore Fenril')}, i pirati attaccavano i convogli della Repubblica. Luke Skywalker, che volava ancora come pilota, guidava una squadriglia di Ala-X con {nm('rynn','Rynn Zenat')}. Inseguendo una nave che aveva saccheggiato Pirros, la squadriglia fu attirata davanti a uno Star Destroyer e poi assalita da altri pirati. Una pilota, Sandrin, fu uccisa. Luke ordinò la ritirata ma scese con Rynn sul pianeta dove era precipitata una nave nemica. Lì sentì un'oscurità che non avvertiva dalla grotta di Dagobah. Il pilota sopravvissuto era un {nm('nagai','nagai')}, e prima di morire in un'esplosione gli disse di essere un ribelle e gli indicò dove cercare risposte.</p>

    <h2>Una trattativa avvelenata</h2>
    <p>Intanto, su {pl('chandrila')}, Leia e Mon Mothma ricevevano la delegazione dei {nm('pirrosi','pirrosi')}. Pirros era stato un membro fedele della vecchia Repubblica, e il suo ingresso nella nuova avrebbe portato con sé l'intero settore. Leia credeva che la vittoria sull'Impero non valesse nulla se la Repubblica non avesse saputo crescere. Ma la trattativa si guastò: l'accordo commerciale saltò, i convogli della Repubblica furono respinti, e Leia cominciò a sospettare che qualcuno stesse preparando una guerra.</p>
    <p>Dietro i pirati c'era la {nm('zantarrk','Banda Zantarrk')}, apparsa dal nulla con armi, navi e soldati in armatura da assaltatore. La banda deportava i nagai dal loro mondo, Nagi, e li costringeva al lavoro forzato. A guidare la resistenza nagai era Garlev, un vecchio compagno d'avventure di Han e di Lando.</p>

    <h2>La corona e la strega</h2>
    <p>Seguendo le parole del pilota nagai, Luke andò da solo su Gadrilam, un pianeta innevato fuori dalle carte, in cerca di un collezionista di reliquie jedi. Cercava la {nm('corona','Corona della Verità')}, di cui aveva letto nel diario di Obi-Wan: chi la portava non poteva essere ingannato, ma non poteva neppure mentire. La recuperò e la portò su Chandrila.</p>
    <p>Han, che con il cacciatore di taglie {nm('valance','Beilert Valance')} indagava sulla banda, fu chiamato da Lando sulla {pl('bespin','Città delle Nuvole')}: Garlev vi era arrivato ferito, chiedendo di loro. Prima che potesse parlare fu ucciso da {nm('oskure','Reyna Oskure')}, una strega anzati al servizio del primo ministro pirrosi, Kezrin Almovar. Leia, contro il parere di Mon Mothma, andò sul mondo di Kaltrais a trattare con il presidente del settore, che le sembrava cambiato; la visita finì in un attacco e lei rischiò di essere presa prigioniera dagli assaltatori della banda.</p>

    <h2>Verso la guerra</h2>
    <p>Su Loradil, cercando dei mercanti dispersi, Luke, Han, Rynn e Valance trovarono il relitto di una portaerei separatista con i suoi droidi ancora attivi, convinti che le Guerre dei Cloni non fossero mai finite. Indossate vecchie armature da clone, si aprirono la strada fra battaglioni di droidi da battaglia. Nel relitto Rynn trovò Marntiv, un testimone che la banda cercava di eliminare, e con lui le prove del legame fra i pirati e il governo di Fenril.</p>
    <p>Il settore aveva ormai scelto. Il {nm('consorzio','Consorzio di Fenril')} si mosse contro la Repubblica, e Mon Mothma e Leia dovettero accettare che la galassia fosse di nuovo sull'orlo della guerra. Su Kaltrais i prigionieri nagai, guidati dal giovane Jesrit, si ribellarono ai loro carcerieri in nome di Garlev. Luke e i suoi amici si unirono alla rivolta contro il Consorzio e contro Oskure, mentre la Corona della Verità diventava un'arma decisiva nello scontro.</p>
''')

cap('nuova-phylanx', 'L\'ultima occasione', 'I',
 "Un vecchio congegno che Han e Lando avevano incontrato anni prima torna a minacciare la galassia: nelle mani di uno scienziato folle, il trasmettitore Phylanx potrebbe trasformare ogni droide in un assassino.",
 '7 ABY', 'Chandrila, Bespin, Grava', 'TL#last-shot-297',
 [['Last Shot', 'Last_Shot'], ['Fyzen Gor', 'Fyzen_Gor'], ['Phylanx Redux Transmitter', 'Phylanx_Redux_Transmitter'], ['BX-778', 'BX-778']],
 {'gor': ['Fyzen Gor', 'Scienziato pau\'an, ex studente di medicina, che unisce parti organiche ai droidi.'],
  'phylanx': ['trasmettitore Phylanx Redux', 'Congegno capace di inviare un segnale a tutti i droidi della galassia.'],
  'l3': ['L3-37', 'La droide copilota di Lando, che anni prima aveva liberato molti droidi dalla loro programmazione.'],
  'kaasha': ['Kaasha Bateen', 'Esperta di strategia, compagna di Lando.'],
  'taka': ['Taka Jamoreesa', 'Giovane pilota, capitano della nave Vermillion.'],
  'peekpa': ['Peekpa', 'Ewok esperta di sistemi informatici.'],
  'krull': ['Krull', 'Capitano della Nuova Repubblica.'],
  'filo': ['Confraternita del Filo e dell\'Osso', 'Una setta di esseri metà organici e metà macchine, creati da Gor.']},
 'bespin', ['chandrila', 'bespin', 'grava'],
 f'''
    <h2>Un ricatto</h2>
    <p class="first">Nel {dt('7 ABY')} lo scienziato {nm('gor','Fyzen Gor')} uscì di prigione. Da studente di medicina aveva cominciato a montare parti organiche sui droidi, e libero ricominciò, rapendo e smembrando dei wookiee. Anni prima Lando e Han, ciascuno nel periodo in cui era stato padrone del <i>Millennium Falcon</i>, si erano imbattuti nella sua creatura più pericolosa: il {nm('phylanx','trasmettitore Phylanx Redux')}, un congegno capace di raggiungere con un solo segnale tutti i droidi della galassia.</p>
    <p>Sulla Città delle Nuvole un droide assassino si infiltrò nella casa di Lando e attivò un comando nascosto nel suo droide protocollare, che cercò di ucciderlo. Il messaggio era chiaro: Lando aveva settantadue ore per consegnare a Gor il trasmettitore, altrimenti la città sarebbe stata distrutta. Furioso, Lando andò su {pl('chandrila')} da Han, che riteneva responsabile di quella storia, e i due decisero di lavorare insieme.</p>

    <h2>Una squadra</h2>
    <p>Per inseguire Gor riunirono una piccola squadra: l'esperto di droidi Florx Biggles, la stratega {nm('kaasha','Kaasha Bateen')}, compagna di Lando, l'ewok {nm('peekpa','Peekpa')}, abilissima con i computer, e la giovane pilota {nm('taka','Taka Jamoreesa')} con la sua nave, la <i>Vermillion</i>. Chewbacca si unì a loro. La prima tappa fu la stazione Grimdock, dove Gor era stato imprigionato: la trovarono assediata da pirati e da un blocco della Repubblica, entrarono negli archivi e trovarono i dati sul congegno. Ne uscirono a fatica, inseguiti dalle guardie, e furono catturati dal capitano della Repubblica {nm('krull','Krull')}, che cercava di riportare in cella alcuni prigionieri rilasciati di nascosto, fra cui proprio Gor. Leia, con un messaggio, lo convinse che Han e Lando erano agenti in missione per il Senato.</p>
    <p>Su {pl('grava')} i due scoprirono la {nm('filo','Confraternita del Filo e dell\'Osso')}, una setta di creature metà carne e metà macchina guidata da Balthamus, uno dei primi esperimenti di Gor. Intanto Gor assaliva la <i>Vermillion</i>; Peekpa fuggì su una capsula per avvertirli. In una partita a carte, barando, Lando vinse contro un ex imperiale diventato fanatico di Gor, che gli rivelò il piano: il segnale avrebbe trasformato tutti i droidi della galassia in assassini.</p>

    <h2>La rivolta dei droidi</h2>
    <p>Lando raggiunse il trasmettitore. Al suo interno sentì una voce di droide che lo implorava di distruggerlo: era un droide ribelle alla propria programmazione, uno dei tanti liberati anni prima dalla sua copilota {nm('l3','L3-37')}. Gor riuscì comunque a caricare i dati e a inviare il segnale ai droidi della Calrissian Enterprises. Lando fece esplodere il congegno con dei detonatori termici, pronto a morire; due droidi simili a L3, frutto anche loro del suo vecchio lavoro, lo portarono in salvo all'ultimo momento. Gor fuggì su una cannoniera, ma Han, con la navetta <i>Chevalier</i>, la colpì dal basso, e quando Gor ne uscì lo finì con il blaster.</p>
    <p>Su Chandrila, nello stesso momento, il droide di cucina BX-778, che il segnale aveva infettato, si avvicinava con la lama pronta al piccolo Ben Solo, che piangeva. La distruzione del trasmettitore cancellò il comando, e il droide si fermò. Ben, che aveva due anni, non se ne accorse mai.</p>
''')

# ---------------------------------------------------------------- PARTE II
cap('nuova-trovatello', 'Il Mandaloriano e il trovatello', 'II',
 "Un cacciatore di taglie mandaloriano accetta un lavoro da un misterioso ex imperiale. La preda è un bambino della stessa specie del maestro Yoda, e il Mandaloriano, che era stato a sua volta un orfano salvato da un clan, decide di non consegnarlo.",
 '9 ABY', 'Nevarro, Arvala-7, Pagodon', 'TL#the-mandalorian-286',
 [['Chapter 1: The Mandalorian', 'Chapter_1:_The_Mandalorian'], ['Chapter 2: The Child', 'Chapter_2:_The_Child'], ['Chapter 3: The Sin', 'Chapter_3:_The_Sin'], ['Din Djarin', 'Din_Djarin'], ['Grogu', 'Grogu']],
 {'din': ['Din Djarin', 'Cacciatore di taglie mandaloriano, cresciuto come trovatello dai Figli della Ronda.'],
  'ronda': ['Figli della Ronda', 'Setta mandaloriana che segue il Credo antico: non togliere mai l\'elmo davanti ad altri esseri viventi.'],
  'beskar': ['beskar', 'Il ferro mandaloriano, quasi indistruttibile, con cui si forgiano le armature.'],
  'gilda': ['Gilda dei Cacciatori di Taglie', 'L\'organizzazione che assegna i contratti ai cacciatori di taglie e ne regola il lavoro.'],
  'greef': ['Greef Karga', 'Capo della Gilda dei Cacciatori di Taglie su Nevarro.'],
  'cliente': ['il Cliente', 'Ex ufficiale imperiale che lavorava per un resto dell\'Impero.'],
  'kuiil': ['Kuiil', 'Ugnaught, ex servo che si era riscattato dalla schiavitù, e allevatore di blurrg su Arvala-7.'],
  'ig11': ['IG-11', 'Droide assassino della serie IG.'],
  'razor': ['Razor Crest', 'La vecchia cannoniera di Din Djarin.'],
  'mudhorn': ['mudhorn', 'Grande bestia cornuta di Arvala-7.'],
  'armaiola': ['l\'Armaiola', 'La mandaloriana che forgia le armature e guida il clan di Din Djarin.'],
  'trovatello': ['trovatello', 'Un orfano accolto da un clan mandaloriano e cresciuto secondo il Credo.'],
  'pershing': ['Penn Pershing', 'Medico e scienziato al servizio dei resti dell\'Impero.']},
 'nevarro', ['nevarro', 'arvala', 'pagodon'],
 f'''
    <h2>Un cacciatore di taglie</h2>
    <p class="first">Nel {dt('9 ABY')}, nell'Orlo Esterno, il nome di {nm('din','Din Djarin')} lo conoscevano in pochi. Per tutti era il Mandaloriano: un cacciatore di taglie silenzioso, con un'armatura e un elmo che nessuno lo aveva mai visto togliere. Da bambino i suoi genitori erano stati uccisi dai droidi separatisti durante le Guerre dei Cloni, e lui era stato salvato e cresciuto dai {nm('ronda','Figli della Ronda')}, una setta mandaloriana che seguiva il Credo antico: chi lo abbracciava non doveva mai togliersi l'elmo davanti a un altro essere vivente. Il clan viveva nascosto nelle fogne di {pl('nevarro')}, e il denaro delle taglie serviva a mantenere i suoi orfani.</p>
    <p>Su un mondo ghiacciato, {pl('pagodon')}, il Mandaloriano catturò un mythrol in fuga e lo portò su Nevarro a {nm('greef','Greef Karga')}, che guidava la {nm('gilda','Gilda dei Cacciatori di Taglie')} della città. Karga aveva un incarico speciale, fuori dai canali normali: un uomo che si faceva chiamare {nm('cliente','il Cliente')}, un ex imperiale protetto da un drappello di assaltatori, pagava in {nm('beskar','beskar')}, il ferro mandaloriano. La preda aveva cinquant'anni; il Cliente la voleva viva, ma avrebbe accettato anche la prova della sua morte. Con quel beskar l'{nm('armaiola','Armaiola')} del clan forgiò per Din un nuovo spallaccio.</p>

    <h2>Il bambino</h2>
    <p>Su {pl('arvala','Arvala-7')} il Mandaloriano incontrò {nm('kuiil','Kuiil')}, un ugnaught che allevava blurrg e che lo guidò fino all'accampamento dei nikto dove era tenuta la preda. Lì scoprì di avere un rivale, il droide assassino {nm('ig11','IG-11')}, mandato a uccidere lo stesso bersaglio. Combatterono insieme contro le guardie. Dentro l'accampamento, in una culla fluttuante, trovarono un bambino dalle grandi orecchie verdi, della stessa specie del maestro Yoda: cinquant'anni, per quella specie, erano poco più dell'infanzia. Quando IG-11 si preparò a sparare, il Mandaloriano lo abbatté.</p>
    <p>Mentre era via, i jawa smontarono la sua nave, la {nm('razor','<i>Razor Crest</i>')}. In cambio dei pezzi chiesero l'uovo di un {nm('mudhorn','mudhorn')}. La bestia caricò il Mandaloriano e stava per ucciderlo quando il bambino la sollevò nell'aria con la Forza, dandogli il tempo di colpirla. Kuiil riparò la nave e rimise in funzione anche IG-11, insegnandogli di nuovo a camminare.</p>

    <h2>Il peccato</h2>
    <p>Su Nevarro il Mandaloriano consegnò il bambino al Cliente e a {nm('pershing','Penn Pershing')}, un medico che lavorava per lui, e ricevette una valigia piena di beskar. Ma il pensiero del piccolo non lo lasciava. Tornò indietro, forzò il rifugio del Cliente e lo liberò dalla macchina su cui lo stavano esaminando. Aveva tradito la Gilda: tutti i cacciatori della città gli si scagliarono contro. Stavano per sopraffarlo quando i guerrieri del suo clan uscirono dalle fogne e combatterono al suo fianco. Il Mandaloriano fuggì con il bambino; i suoi compagni, ormai scoperti, avrebbero dovuto lasciare Nevarro.</p>
''')

cap('nuova-nevarro', 'In fuga dalla Gilda', 'II',
 "Braccati da tutti i cacciatori di taglie, il Mandaloriano e il bambino cercano un rifugio nell'Orlo Esterno. Quando tornano su Nevarro per liberarla dal Cliente, scoprono che dietro di lui c'è un comandante imperiale molto più pericoloso.",
 '9 ABY', 'Sorgan, Tatooine, Nevarro', 'TL#the-mandalorian-286',
 [['Chapter 4: Sanctuary', 'Chapter_4:_Sanctuary'], ['Chapter 5: The Gunslinger', 'Chapter_5:_The_Gunslinger'], ['Chapter 6: The Prisoner', 'Chapter_6:_The_Prisoner'], ['Chapter 7: The Reckoning', 'Chapter_7:_The_Reckoning'], ['Chapter 8: Redemption', 'Chapter_8:_Redemption'], ['Moff Gideon', 'Moff_Gideon']],
 {'cara': ['Cara Dune', 'Ex soldato d\'assalto della ribellione, nata su Alderaan, diventata mercenaria.'],
  'peli': ['Peli Motto', 'Meccanica di un hangar di Mos Eisley.'],
  'fennec': ['Fennec Shand', 'Mercenaria e assassina d\'élite.'],
  'mayfeld': ['Migs Mayfeld', 'Ex tiratore scelto imperiale, diventato mercenario.'],
  'gideon': ['Moff Gideon', 'Comandante di un resto dell\'Impero nell\'Orlo Esterno, un tempo ufficiale dell\'Ufficio per la Sicurezza Imperiale.'],
  'spada': ['Spada Oscura', 'Antica spada laser dalla lama nera, simbolo del diritto a governare Mandalore.'],
  'acque': ['krill', 'Piccoli crostacei allevati nelle vasche di Sorgan.']},
 'nevarro', ['sorgan', 'tatooine', 'nevarro'],
 f'''
    <h2>Sorgan</h2>
    <p class="first">Il Mandaloriano e il bambino si nascosero su {pl('sorgan')}, un mondo di foreste quasi disabitato. Lì incontrarono {nm('cara','Cara Dune')}, una veterana delle truppe d'assalto ribelli nata su Alderaan, che dopo la guerra si era messa in proprio. I contadini di un villaggio che allevava {nm('acque','krill')} chiesero al Mandaloriano di difenderli da una banda di predoni che possedeva un vecchio AT-ST; lui accettò e pagò Cara perché lo aiutasse. Insegnarono agli abitanti a combattere e distrussero il camminatore. Per un momento il Mandaloriano pensò di lasciare il bambino a Omera, una vedova del villaggio. Poi un cacciatore di taglie lo trovò anche lì, e capì che il piccolo non sarebbe mai stato al sicuro senza di lui.</p>

    <h2>Tatooine</h2>
    <p>Danneggiata in uno scontro, la <i>Razor Crest</i> atterrò a Mos Eisley, su {pl('tatooine')}, dove la meccanica {nm('peli','Peli Motto')} accettò di ripararla. Nella cantina il Mandaloriano incontrò Toro Calican, un giovane che voleva entrare nella Gilda catturando la mercenaria {nm('fennec','Fennec Shand')}. La presero insieme nel Mare di Dune; poi Toro la uccise, o così parve, e prese in ostaggio Peli e il bambino per consegnare lui stesso il Mandaloriano. Il Mandaloriano lo uccise e se ne andò. Fennec, ferita e lasciata nel deserto, fu trovata da uno sconosciuto in armatura.</p>

    <h2>La prigione della Repubblica</h2>
    <p>Per guadagnare qualcosa il Mandaloriano accettò un lavoro da un vecchio socio, Ranzar Malk, su una stazione spaziale. Con un gruppo di mercenari, l'ex tiratore imperiale {nm('mayfeld','Migs Mayfeld')}, la twi'lek Xi'an, il devaroniano Burg e il droide Q9-0, doveva liberare un loro vecchio compagno, Qin, da una nave prigione della Nuova Repubblica. Liberato Qin, i mercenari tradirono il Mandaloriano e lo chiusero in una cella. Lui uscì, li catturò uno per uno e li lasciò rinchiusi nella nave; consegnò Qin a Malk, ma gli aveva nascosto addosso un segnalatore. Quando Malk cercò di ucciderlo, arrivarono gli Ala-X della Repubblica e attaccarono la stazione.</p>

    <h2>Il ritorno a Nevarro</h2>
    <p>Greef Karga gli propose un accordo: tornare su Nevarro con il bambino come esca e uccidere il Cliente, che teneva la città sotto il pugno dei suoi soldati. In cambio la Gilda lo avrebbe lasciato in pace. Il Mandaloriano chiamò Cara e Kuiil, che portò con sé IG-11, riprogrammato come balia. Durante il viaggio Karga fu morso da una creatura alata; il bambino lo guarì con la Forza, e Karga, che aveva in mente di tradire, cambiò idea.</p>
    <p>Il piano fallì lo stesso. Kuiil, che riportava il piccolo alla nave, fu ucciso dagli esploratori imperiali, che presero il bambino; IG-11 lo riprese. Il Cliente fu ucciso nella cantina da un tiro dall'esterno, e i sopravvissuti si trovarono circondati dalle truppe di {nm('gideon','Moff Gideon')}, il superiore del Cliente, che conosceva il nome e il passato di ciascuno e voleva il bambino. Un lanciafiamme imperiale avanzò verso di loro; il bambino fermò la fiammata con la Forza e la rimandò indietro.</p>
    <p>Din era stato ferito alla testa; per curarlo IG-11 dovette togliergli l'elmo, cosa che il Credo permetteva perché il droide non era un essere vivente. Attraverso le fogne raggiunsero il rifugio del clan. Lo trovarono vuoto: solo l'Armaiola era rimasta, fra le armature dei caduti. Lei forgiò per Din il suo emblema, il teschio del mudhorn, e dichiarò lui e il bambino un clan di due; finché il piccolo non fosse tornato fra i suoi simili, i Jedi, Din doveva proteggerlo come un padre. Gli donò anche un jetpack. Il droide poi si sacrificò facendosi esplodere fra i soldati che bloccavano la fuga su un fiume di lava. Fuori, Gideon li attaccava con un caccia TIE; Din lo abbatté con il jetpack. Ma Gideon uscì dai rottami tagliando la lamiera con un'arma che nessuno vedeva da anni: la {nm('spada','Spada Oscura')}.</p>
    <p>Karga rimase su Nevarro e offrì a Din di tornare nella Gilda; Din rifiutò e partì con il bambino.</p>
''')

cap('nuova-ricerca-jedi', 'Alla ricerca dei Jedi', 'II',
 "Per riportare il bambino fra i suoi simili, il Mandaloriano deve trovare altri Mandaloriani e poi un Jedi. Il viaggio lo porta da un drago del deserto a un mondo di mare, fino a una Jedi che aveva conosciuto il bambino prima della caduta dell'Ordine.",
 '9 ABY', 'Tatooine, Trask, Nevarro, Corvus', 'TL#the-mandalorian-288',
 [['Chapter 9: The Marshal', 'Chapter_9:_The_Marshal'], ['Chapter 10: The Passenger', 'Chapter_10:_The_Passenger'], ['Chapter 11: The Heiress', 'Chapter_11:_The_Heiress'], ['Chapter 12: The Siege', 'Chapter_12:_The_Siege'], ['Chapter 13: The Jedi', 'Chapter_13:_The_Jedi'], ['Bo-Katan Kryze', 'Bo-Katan_Kryze']],
 {'vanth': ['Cobb Vanth', 'Sceriffo di Mos Pelgo, che indossava un\'armatura mandaloriana comprata dai jawa.'],
  'krayt': ['drago krayt', 'Gigantesco rettile del deserto di Tatooine.'],
  'tusken': ['Sabbipodi', 'I predoni nomadi del deserto di Tatooine, detti anche Tusken.'],
  'boba': ['Boba Fett', 'Cacciatore di taglie, figlio clone di Jango Fett.'],
  'rana': ['Donna Rana', 'Passeggera di specie anfibia che portava le sue uova al marito.'],
  'bokatan': ['Bo-Katan Kryze', 'Mandaloriana del clan Kryze, già reggente di Mandalore.'],
  'notte': ['la Grande Purga', 'Lo sterminio dei mandaloriani compiuto dall\'Impero, che aveva devastato Mandalore.'],
  'ahsoka': ['Ahsoka Tano', 'Ex allieva di Anakin Skywalker, che aveva lasciato l\'Ordine Jedi prima della sua caduta.'],
  'elsbeth': ['Morgan Elsbeth', 'Magistrata di Calodan, al servizio dei resti dell\'Impero.'],
  'thrawn': ['Thrawn', 'Grande ammiraglio dell\'Impero, scomparso prima della fine della guerra.']},
 'corvus', ['tatooine', 'nevarro', 'corvus'],
 f'''
    <h2>Lo sceriffo e il drago</h2>
    <p class="first">I mandaloriani dispersi dalla {nm('notte','Grande Purga')} erano pochi e nascosti, e il Mandaloriano cominciò cercandoli. Una voce lo portò su {pl('tatooine')}, nel villaggio minerario di Mos Pelgo, dove lo sceriffo {nm('vanth','Cobb Vanth')} portava un'armatura mandaloriana. Non era un mandaloriano: l'aveva comprata dai jawa e se ne era servito per liberare il villaggio dai banditi. Din voleva l'armatura; Vanth gliela promise se lo avesse aiutato a uccidere il {nm('krayt','drago krayt')} che minacciava la gente. Per riuscirci convinsero gli abitanti a combattere a fianco dei {nm('tusken','Sabbipodi')}, loro nemici, e insieme uccisero la bestia. Vanth consegnò l'armatura. Da lontano, un uomo li guardava allontanarsi: {nm('boba','Boba Fett')}, a cui l'armatura era appartenuta.</p>

    <h2>La passeggera</h2>
    <p>Per sapere dove trovare altri mandaloriani, Din accettò di portare su Trask una passeggera, la {nm('rana','Donna Rana')}, con le sue uova. Durante il viaggio due Ala-X della Repubblica cercarono di fermarlo; per sfuggire la <i>Razor Crest</i> precipitò su una luna ghiacciata e fu assediata da ragni giganti. La salvarono gli stessi piloti della Repubblica, che però, sapendo che aveva aiutato la Repubblica a ricatturare i mercenari della nave prigione, lo lasciarono andare.</p>
    <p>Su Trask, una luna di mare, un quarren promise di portarlo da altri mandaloriani e lo attirò in una trappola. Lo salvarono tre guerrieri in armatura blu: {nm('bokatan','Bo-Katan Kryze')}, con Koska Reeves e Axe Woves. Quando si tolsero l'elmo, Din li accusò di non essere veri mandaloriani. Bo-Katan gli spiegò che i Figli della Ronda erano una setta di fanatici che si era staccata dalla società mandaloriana per tornare all'antica Via; la maggior parte dei mandaloriani non viveva così. Il suo scopo era riprendere Mandalore, e per riuscirci voleva la Spada Oscura, che apparteneva a lei e che ora era nelle mani di Gideon. In cambio dell'aiuto di Din per rubare un carico di armi a una nave imperiale, gli rivelò dove cercare un Jedi: sul pianeta {pl('corvus')}, nella città di Calodan, avrebbe trovato {nm('ahsoka','Ahsoka Tano')}.</p>

    <h2>Un laboratorio su Nevarro</h2>
    <p>Prima di Corvus, Din tornò su {pl('nevarro')} per riparare la nave. Greef Karga, ora magistrato, e Cara Dune, diventata sceriffa della Repubblica sul pianeta, avevano trasformato la città in un luogo vivibile. Gli chiesero di aiutarli a distruggere l'ultima base imperiale del pianeta. Dentro scoprirono un laboratorio e un messaggio del dottor Pershing a Gideon: gli esperimenti di trasfusione con il sangue del bambino non erano riusciti e serviva altro sangue del piccolo. Il messaggio era di tre giorni prima: Gideon era ancora sulle tracce del bambino.</p>

    <h2>La Jedi di Corvus</h2>
    <p>Sul pianeta Corvus, la magistrata di Calodan, {nm('elsbeth','Morgan Elsbeth')}, offrì a Din una lancia di beskar se avesse ucciso una Jedi che la tormentava. Din trovò Ahsoka e le spiegò perché era venuto. Attraverso la Forza Ahsoka parlò con il bambino, e il piccolo le raccontò di sé. Si chiamava Grogu; era cresciuto nel Tempio Jedi di Coruscant, istruito da diversi maestri, e dopo l'Ordine 66 qualcuno lo aveva portato in salvo, ed era sopravvissuto nascondendo i propri poteri.</p>
    <p>Ahsoka però rifiutò di addestrarlo: Grogu era troppo legato a Din, e un legame così rende vulnerabili alla paura e alla rabbia. Din si offrì di aiutarla contro la magistrata. Insieme liberarono la città, e Ahsoka chiese a Elsbeth dove fosse il suo padrone, il grande ammiraglio {nm('thrawn','Thrawn')}. Ahsoka indicò allora a Din un'altra strada: sul pianeta {pl('tython')}, sulle rovine di un antico tempio, c'era una pietra veggente legata alla Forza. Lì Grogu avrebbe potuto scegliere da solo il suo cammino, cercando con la mente un Jedi che lo raccogliesse.</p>
''')

cap('nuova-salvataggio', 'Il salvataggio di Grogu', 'II',
 "Su Tython Grogu chiama attraverso la Forza, ma la chiamata attira anche i nemici. Per salvarlo, il Mandaloriano sacrifica il suo Credo, riunisce una squadra di alleati e assalta la nave di Moff Gideon.",
 '9 ABY', 'Tython, Karthon, Morak', 'TL#the-mandalorian-288',
 [['Chapter 14: The Tragedy', 'Chapter_14:_The_Tragedy'], ['Chapter 15: The Believer', 'Chapter_15:_The_Believer'], ['Chapter 16: The Rescue', 'Chapter_16:_The_Rescue'], ['Dark trooper', 'Dark_trooper']],
 {'dark': ['dark trooper', 'Soldati robotici dell\'Impero, potenziati dal Progetto Dark Trooper.'],
  'rhydonium': ['rhydonium', 'Un combustibile molto instabile.'],
  'hess': ['Valin Hess', 'Ufficiale imperiale, comandante della raffineria di Morak.']},
 'tython', ['tython', 'karthon', 'morak'],
 f'''
    <h2>La pietra veggente</h2>
    <p class="first">Su {pl('tython')} Grogu si sedette al centro della pietra e si chiuse in una sfera di energia. Mentre lo faceva, arrivò una nave: era {nm('boba','Boba Fett')}, con Fennec Shand, che lui aveva salvato e fatto curare con impianti cibernetici. Boba chiese a Din l'armatura di suo padre. Din la reclamava come mandaloriano, finché Boba non gli mostrò il codice inciso nel metallo: Jango Fett, il padre da cui era stato clonato, era stato a sua volta un trovatello. Din riconobbe il suo diritto. In cambio Boba e Fennec promisero di proteggere il bambino.</p>
    <p>Fu allora che piombarono le truppe di Gideon. I tre respinsero la prima ondata e Boba si riprese l'armatura, ma un incrociatore distrusse la <i>Razor Crest</i> dall'orbita, lasciando solo la lancia di beskar. Poi scesero i {nm('dark','dark trooper')}, soldati robotici che nessuno riuscì a fermare: circondarono Grogu, ancora in meditazione, e lo portarono via.</p>

    <h2>Il prezzo del volto</h2>
    <p>Per trovare l'incrociatore di Gideon Din aveva bisogno di qualcuno che conoscesse i codici imperiali. Chiese a Cara Dune, che come sceriffa aveva accesso ai registri della Repubblica, di far uscire dalla prigione Migs Mayfeld, che era detenuto nel campo di lavoro di {pl('karthon')}. Mayfeld propose di cercare le coordinate in una raffineria imperiale su {pl('morak')}. Con lui Din si travestì da soldato e guidò un carico di {nm('rhydonium','rhydonium')} fino alla base, respingendo un attacco di pirati.</p>
    <p>Dentro, il terminale chiedeva un riconoscimento del volto. Mayfeld non poteva farlo, perché lo avrebbero riconosciuto; Din si tolse l'elmo. Era la prima volta, dopo il giuramento, che lo faceva davanti ad altri esseri viventi. Un ufficiale, {nm('hess','Valin Hess')}, lo vide e lo invitò a un brindisi all'Impero; la conversazione finì in una sparatoria, ma i due fuggirono con le coordinate. Mayfeld sparò ai serbatoi di rhydonium e fece esplodere la raffineria; poi Cara lo lasciò andare, registrandolo come morto.</p>

    <h2>L'assalto all'incrociatore</h2>
    <p>Din chiese aiuto anche a Bo-Katan e a Koska, promettendo che la Spada Oscura sarebbe stata loro. Con Boba e Fennec catturarono la navetta del dottor Pershing e la usarono per avvicinarsi all'incrociatore, fingendo una battaglia per farsi accogliere a bordo. Mentre i mandaloriani prendevano il ponte di comando, Din raggiunse la cella di Grogu, abbatté un dark trooper con la lancia di beskar e ne spedì altri nello spazio. Trovò Gideon con la Spada Oscura alzata sopra il bambino.</p>
    <p>Si affrontarono, la spada nera contro la lancia di beskar, e Din vinse. Ma chi aveva sconfitto Gideon in combattimento era ora il padrone della Spada: Din non poteva semplicemente cederla a Bo-Katan, che avrebbe dovuto vincerla a sua volta, e lei si rifiutò di prenderla da lui. Intanto i dark trooper erano tornati e prendevano a pugni le porte blindate del ponte. Gideon tentò un'ultima fuga e poi di uccidersi, e fu disarmato.</p>

    <h2>Un Jedi risponde</h2>
    <p>Quando tutto sembrava perduto, un solo caccia Ala-X atterrò nell'hangar. Ne uscì un uomo incappucciato con una spada laser verde, che distrusse i dark trooper uno dopo l'altro e raggiunse il ponte: era {nm('luke','Luke Skywalker')}. Aveva sentito la chiamata di Grogu da Tython. Promise di addestrarlo e di difenderlo con la propria vita. Prima di lasciarlo andare, Din si tolse di nuovo l'elmo per mostrare a Grogu il suo volto e gli disse di non avere paura. Grogu partì con Luke e con R2-D2, che lo affascinava. Din sperava di rivederlo.</p>
''')

# ---------------------------------------------------------------- PARTE III
cap('nuova-daimyo', 'Il daimyo di Mos Espa', 'III',
 "Sopravvissuto al sarlacc e adottato da una tribù di Sabbipodi, Boba Fett decide di smettere di lavorare per gli altri. Prende il trono di Jabba e deve difenderlo dal sindacato Pyke, con l'aiuto di un Mandaloriano e di un bambino che ha appena scelto il proprio destino.",
 '4 – 9 ABY', 'Tatooine, Ossus, Glavis', 'TL#the-book-of-boba-fett-289',
 [['The Book of Boba Fett', 'The_Book_of_Boba_Fett'], ['Boba Fett', 'Boba_Fett'], ['Battle of Mos Espa', 'Battle_of_Mos_Espa'], ['Cad Bane', 'Cad_Bane']],
 {'acquev': ['Acque Viventi', 'Le acque sacre sotto le miniere di Mandalore, in cui un mandaloriano poteva purificarsi.'], 'boba': ['Boba Fett', 'Cacciatore di taglie, figlio clone di Jango Fett.'],
  'sarlacc': ['sarlacc', 'Creatura gigantesca che vive sepolta nella sabbia di Tatooine.'],
  'tusken': ['Sabbipodi', 'I predoni nomadi del deserto di Tatooine, detti anche Tusken.'],
  'pyke': ['sindacato Pyke', 'Organizzazione criminale dei pyke, che controllava il traffico di spezia.'],
  'daimyo': ['daimyo', 'Titolo con cui Boba Fett si presentava: il signore che protegge il proprio territorio.'],
  'bib': ['Bib Fortuna', 'Twi\'lek, ex maggiordomo di Jabba, che dopo la sua morte ne aveva preso il palazzo.'],
  'gemelli': ['Gemelli Hutt', 'Fratello e sorella hutt, cugini di Jabba.'],
  'krrsantan': ['Krrsantan', 'Wookiee, gladiatore e cacciatore di taglie.'],
  'mod': ['Mod', 'Banda di giovani di Mos Espa con impianti cibernetici e speeder vistosi.'],
  'santuario': ['Santuario', 'La cantina di Garsa Fwip a Mos Espa.'],
  'bane': ['Cad Bane', 'Cacciatore di taglie duros, vecchio rivale di Boba.'],
  'vizsla': ['Paz Vizsla', 'Guerriero dei Figli della Ronda, discendente del clan Vizsla.'],
  'ossus': ['Ossus', 'Antico mondo dei Jedi, dove Luke costruiva la sua scuola.']},
 'tatooine', ['tatooine', 'ossus', 'glavis', 'nal-hutta'],
 f'''
    <h2>Dal sarlacc ai Sabbipodi</h2>
    <p class="first">Nel {dt('4 ABY')}, sopra il Pozzo di Carkoon, {nm('boba','Boba Fett')} era caduto nella bocca del {nm('sarlacc','sarlacc')}. Ne era uscito tagliandosi la strada con il lanciafiamme, ed era rimasto nel deserto senza armatura. I jawa lo derubarono; lo raccolse una tribù di {nm('tusken','Sabbipodi')}, che prima lo tenne prigioniero e poi, dopo che lui aveva salvato un bambino della tribù, lo accolse. Boba imparò a combattere con il bastone gaffi e a cavalcare i bantha, e fu adottato come uno di loro.</p>
    <p>Quando un treno di spezia del {nm('pyke','sindacato Pyke')} attraversò il loro territorio, Boba e i Sabbipodi lo assaltarono e lo fermarono. Tempo dopo, mentre Boba era lontano, la tribù fu sterminata; le tracce portavano ai Kintan Strider, una banda di motociclisti nikto che Boba aveva già affrontato. Boba restò di nuovo solo. Recuperò la sua nave, la <i>Firespray</i>, dal palazzo di Jabba, con l'aiuto di Fennec Shand, e infine, su Tython, l'armatura di suo padre.</p>

    <h2>Il trono di Jabba</h2>
    <p>Nel {dt('9 ABY')} Boba decise di non lavorare più per nessuno. Con Fennec entrò nel palazzo di Jabba, uccise {nm('bib','Bib Fortuna')}, che vi si era insediato, e si sedette sul trono. Voleva governare Mos Espa non con la paura, come Jabba, ma con il rispetto: si presentava come {nm('daimyo','daimyo')}, un signore che protegge il suo territorio. Le famiglie criminali della città gli portarono tributi; il sindaco, Mok Shaiz, mandò solo il suo maggiordomo con un saluto. Due guardie gamorreane, che erano state di Bib, giurarono di servirlo. Boba e Fennec andarono anche al {nm('santuario','Santuario')}, la cantina di Garsa Fwip, per assicurarle che sotto il nuovo signore il suo locale sarebbe stato protetto.</p>
    <p>Per le strade Boba e Fennec furono assaliti da sicari mascherati dell'ordine del Night Wind. Le guardie gamorreane li respinsero; Fennec catturò l'ultimo superstite, che disse di essere stato mandato dal sindaco. Poi arrivarono i {nm('gemelli','Gemelli Hutt')}, cugini di Jabba, con il gladiatore wookiee {nm('krrsantan','Krrsantan')}, a reclamare il trono. Boba ricordò loro che Jabba era morto e che Fortuna l'aveva ucciso lui. Quella notte Krrsantan lo attaccò mentre guariva in una vasca di bacta; lo fermarono Fennec e i {nm('mod','Mod')}, una banda di giovani con impianti cibernetici che Boba aveva preso al suo servizio. I Gemelli si scusarono regalandogli un piccolo rancor e se ne tornarono su {pl('nal-hutta','Nal Hutta')}: il sindaco, dissero, aveva promesso il trono di Jabba a un altro sindacato. Boba liberò Krrsantan, che rimase con lui.</p>
    <p>L'ufficio del sindaco era vuoto: Mok Shaiz era fuggito dai Pyke. Boba invitò le famiglie criminali di Mos Espa a un banchetto e spiegò che i Pyke prosciugavano la ricchezza di Tatooine con la spezia e corrompevano il sindaco. Non riuscì a farle alleare con lui; ottenne soltanto la promessa che sarebbero rimaste neutrali. Aveva molti crediti, ma pochi soldati.</p>

    <h2>Il ritorno del Mandaloriano</h2>
    <p>Intanto Din Djarin era tornato a cacciare taglie. Su un pianeta artificiale ad anello, {pl('glavis','Glavis')}, ritrovò l'Armaiola e {nm('vizsla','Paz Vizsla')}, un guerriero del suo vecchio clan, che lo sfidò per la Spada Oscura, creata da un suo antenato. Din spiegò di averla vinta a Moff Gideon, ora prigioniero della Repubblica; l'Armaiola fuse la lancia di beskar e, su sua richiesta, ne fece una cotta di maglia per Grogu. Poi gli chiese se si fosse mai tolto l'elmo. Din disse di sì, e l'Armaiola lo cacciò: non era più un mandaloriano. Avrebbe potuto riscattarsi solo bagnandosi nelle {nm('acquev','Acque Viventi')} sotto le miniere di Mandalore, che l'Impero aveva distrutto.</p>
    <p>Din tornò da Peli Motto su Tatooine, che gli aveva preparato un vecchio caccia N-1 di Naboo. Fennec gli chiese di aiutare Boba; Din accettò, ma prima volle fare visita a un amico. Su {nm('ossus','Ossus')}, dove dei droidi formica costruivano la scuola di Luke, incontrò Ahsoka. Lei lo convinse a non vedere Grogu: il loro legame avrebbe reso più difficile l'addestramento. Din le lasciò la cotta di maglia e se ne andò.</p>
    <p>Grogu intanto imparava da Luke: a saltare, a usare la Forza, a respingere i colpi di un drone d'addestramento. Ahsoka consegnò a Luke il dono di Din. Luke mise allora davanti al bambino due oggetti: la cotta di maglia e la spada laser di Yoda. Se avesse preso la cotta, sarebbe tornato da Din, ma non sarebbe diventato un Jedi. Se avesse scelto la spada, sarebbe stato il primo allievo della nuova accademia, ma forse non avrebbe rivisto Din per molti anni.</p>

    <h2>La guerra per Mos Espa</h2>
    <p>Din cercò alleati per Boba. A Mos Pelgo, ormai chiamata Freetown, Cobb Vanth promise di far intervenire la sua gente. Ma poco dopo arrivò il cacciatore di taglie duros {nm('bane','Cad Bane')}, al soldo dei Pyke: offrì a Vanth di pagarlo per restare fuori dal conflitto, e quando lui rifiutò uccise il suo vice e lo ferì gravemente. Nello stesso tempo i Pyke fecero saltare il Santuario di Garsa Fwip. A Mos Eisley, Bane riferì ai capi dei Pyke che Freetown non era più una minaccia; quanto ai Sabbipodi, non sarebbero venuti in aiuto di Boba, perché erano stati proprio i Pyke a sterminare la sua tribù, facendo ricadere la colpa sui Kintan Strider.</p>
    <p>Le famiglie criminali ruppero la loro promessa e si schierarono con i Pyke. Quando la battaglia cominciò, Boba e Din volarono con i jetpack fra i nemici, e arrivarono a dar man forte la guarnigione di Freetown, i Mod e Krrsantan. Bane si presentò a Mos Espa a nome dei Pyke e chiese a Boba di lasciar passare la spezia; Boba rifiutò. Allora comparvero due droidi Scorpenek, con scudi che nessuna arma riusciva a penetrare.</p>
    <p>In quel momento Peli Motto arrivò con Grogu. Il bambino aveva scelto la cotta di maglia. Non ci fu tempo per festeggiare: Boba lasciò a Din la protezione degli altri e tornò in groppa al suo rancor, che saltando sui tetti distrasse i droidi. Con l'aiuto degli alleati, del rancor e di Grogu, gli Scorpenek furono abbattuti. Poi Bane affrontò Boba da solo nella strada; l'armatura di Boba resistette ai suoi colpi, e Boba lo trafisse con il bastone gaffi della sua tribù. Il rancor, impazzito, devastò la città e quasi uccise Din; Grogu lo calmò con la Forza e lo fece addormentare. Fennec, intanto, era andata a Mos Eisley e uccideva uno dopo l'altro i capi dei Pyke, il sindaco e i capi delle famiglie traditrici.</p>
    <p>Mos Espa tornò tranquilla, e Boba e Fennec la percorrevano accolti dalla gente. Vanth guariva nella vasca di bacta del palazzo. Din e Grogu partirono insieme sul caccia di Naboo.</p>
''')

cap('nuova-mandalore', 'La riconquista di Mandalore', 'III',
 "Per tornare fra i suoi, il Mandaloriano deve bagnarsi nelle acque di un pianeta che tutti credono avvelenato. Con Bo-Katan riunisce i clan dispersi, e su Mandalore scopre che i resti dell'Impero preparano il ritorno del grande ammiraglio Thrawn.",
 '9 ABY', 'Nevarro, Mandalore, Coruscant, Plazir-15', 'TL#the-mandalorian-290',
 [['Chapter 17: The Apostate', 'Chapter_17:_The_Apostate'], ['Chapter 18: The Mines of Mandalore', 'Chapter_18:_The_Mines_of_Mandalore'], ['Chapter 19: The Convert', 'Chapter_19:_The_Convert'], ['Chapter 22: Guns for Hire', 'Chapter_22:_Guns_for_Hire'], ['Chapter 24: The Return', 'Chapter_24:_The_Return'], ['Shadow Council', 'Shadow_Council'], ['New Republic Amnesty Program', 'New_Republic_Amnesty_Program']],
 {'brendol': ['Brendol Hux', 'Ex comandante imperiale, fuggito dopo Jakku nelle Regioni Ignote.'], 'acquev': ['Acque Viventi', 'Le acque sacre sotto le miniere di Mandalore, in cui un mandaloriano poteva purificarsi.'],
  'mitosauro': ['mitosauro', 'La gigantesca creatura delle leggende mandaloriane, simbolo del popolo di Mandalore.'],
  'amnistia': ['Programma di Amnistia', 'Programma della Nuova Repubblica per reinserire nella società gli ex imperiali.'],
  'kane': ['Elia Kane', 'Ex ufficiale imperiale, in apparenza riabilitata, in realtà fedele a Gideon.'],
  'ragnar': ['Ragnar Vizsla', 'Il figlio di Paz Vizsla.'],
  'gufi': ['Gufi Notturni', 'I guerrieri mandaloriani fedeli a Bo-Katan.'],
  'ombra': ['Consiglio Ombra', 'Il consiglio segreto dei comandanti dei resti dell\'Impero.'],
  'pellaeon': ['Gilad Pellaeon', 'Capitano della flotta imperiale, vecchio ufficiale di Thrawn.'],
  'grande': ['Grande Forgia', 'L\'antica forgia di Mandalore, dove si lavorava il beskar.'],
  'teva': ['Carson Teva', 'Capitano dei piloti della Nuova Repubblica.']},
 'mandalore', ['nevarro', 'mandalore', 'kalevala', 'coruscant', 'plazir'],
 f'''
    <h2>Un apostata</h2>
    <p class="first">Din e Grogu tornarono su {pl('nevarro')}, che Greef Karga, ora alto magistrato, aveva trasformato in un porto prospero. Din voleva riportare in vita IG-11 e mettere al lavoro i suoi pezzi, ma il droide, riattivato, tornò a comportarsi da assassino. Per riscattarsi agli occhi dell'Armaiola, Din doveva bagnarsi nelle {nm('acquev','Acque Viventi')} di {pl('mandalore')}, che l'Impero aveva bombardato durante la Grande Purga e che tutti credevano avvelenato.</p>
    <p>Su {pl('kalevala')}, il mondo del suo clan, trovò Bo-Katan sola in un castello vuoto: senza la Spada Oscura i suoi guerrieri l'avevano abbandonata. Din scese su Mandalore. L'aria si poteva respirare. Nelle rovine fu catturato da un essere fatto di carne e di metallo; Bo-Katan, che lo aveva seguito, lo salvò e lo guidò fino alle miniere. Din si immerse nelle Acque Viventi, recitò il giuramento e scivolò sul fondo. Bo-Katan si tuffò a riprenderlo, e sott'acqua vide qualcosa che nessuno vedeva da secoli: un {nm('mitosauro','mitosauro')} vivo.</p>
    <p>Quando tornarono su Kalevala, dei caccia TIE distrussero il castello. Din portò Bo-Katan al nuovo rifugio del suo clan, dove l'Armaiola accettò il suo ritorno. Bo-Katan, che aveva visto il mitosauro, cominciò a credere nella Via e si unì a loro.</p>

    <h2>Il dottore convertito</h2>
    <p>Su {pl('coruscant')}, intanto, il dottor Pershing era stato accolto nel {nm('amnistia','Programma di Amnistia')}, con cui la Repubblica cercava di riportare gli ex imperiali alla vita civile. Lo assegnarono a un lavoro d'ufficio, ma lui voleva riprendere le sue ricerche, che riteneva utili a tutti. Un'altra ex imperiale del programma, {nm('kane','Elia Kane')}, finse di aiutarlo a procurarsi gli strumenti; poi lo fece arrestare e gli cancellò la memoria con una macchina imperiale. Kane lavorava ancora per Gideon.</p>

    <h2>Nevarro e Plazir-15</h2>
    <p>Durante l'addestramento dei giovani del clan, un rettile volante portò via il piccolo {nm('ragnar','Ragnar Vizsla')}; Bo-Katan e Din lo inseguirono fino al nido e lo riportarono al padre. Grogu, guardando i mandaloriani, ricordò il proprio passato: il giorno dell'Ordine 66 un maestro Jedi, Kelleran Beq, lo aveva portato via dal Tempio sotto il fuoco dei cloni e lo aveva messo su una nave in salvo.</p>
    <p>Quando i pirati di Gorian Shard attaccarono Nevarro, la Repubblica, troppo impegnata altrove, non mandò aiuti. Il capitano {nm('teva','Carson Teva')} li chiese invano; furono i mandaloriani a difendere la città, e in cambio Karga concesse loro terre sul pianeta. Teva trovò poi i resti della nave che doveva portare Gideon al processo: era stata attaccata, e fra i rottami c'era del beskar. Gideon era scappato.</p>
    <p>Bo-Katan e Din andarono a cercare i guerrieri che l'avevano abbandonata. Li trovarono come mercenari al servizio di {pl('plazir','Plazir-15')}, un mondo governato da una duchessa e dal suo consorte, dove la duchessa chiese a Din e Bo-Katan di scoprire perché i droidi della città impazzissero. Il colpevole era il commissario della polizia, un ex imperiale entrato con il Programma di Amnistia, che avvelenava la loro bevanda. Risolto il caso, Bo-Katan affrontò Axe Woves, il capo dei suoi {nm('gufi','Gufi Notturni')}, e lo sconfisse. Axe osservò che lei non aveva vinto la Spada Oscura. Din spiegò che Bo-Katan l'aveva salvato dalla creatura che lo aveva catturato su Mandalore: questo la rendeva padrona della Spada, che passò a lei. Bo-Katan unì i suoi guerrieri ai Figli della Ronda.</p>

    <h2>Il ritorno su Mandalore</h2>
    <p>I mandaloriani riuniti tornarono su Mandalore per riprenderlo. Nel sottosuolo scoprirono che anche Gideon era lì, e che teneva una riunione con il {nm('ombra','Consiglio Ombra')}, i comandanti dei resti dell'Impero: fra loro il capitano {nm('pellaeon','Gilad Pellaeon')}, che annunciò l'imminente ritorno del grande ammiraglio Thrawn, e il comandante {nm('brendol','Brendol Hux')}. Gideon aveva un'armatura di beskar e, in un laboratorio, un esercito di cloni di sé stesso che voleva dotare della Forza usando il sangue di Grogu.</p>
    <p>Gideon tese un'imboscata ai mandaloriani; Paz Vizsla rimase indietro a coprire la ritirata e morì per mano delle guardie pretoriane. Din fu catturato. Grogu, protetto dai suoi nuovi compagni, combatté le guardie con la Forza e liberò Din. Nello scontro finale Gideon spezzò la Spada Oscura, e Din e Bo-Katan, insieme, lo travolsero; una nave esplose sopra la base, e Gideon morì fra le fiamme. Mandalore era libero.</p>
    <p>L'Armaiola riaccese la {nm('grande','Grande Forgia')}. Din adottò Grogu come suo trovatello, e lui prese il nome di Din Grogu; l'Armaiola lo accolse come apprendista mandaloriano. Din e Grogu si stabilirono su Nevarro e cominciarono a lavorare per la Repubblica, con Carson Teva, dando la caccia agli ufficiali imperiali che erano ancora in giro.</p>
''')

cap('nuova-hutt', 'Il figlio di Jabba', 'III',
 "Al servizio della Nuova Repubblica, il Mandaloriano dà la caccia ai criminali di guerra imperiali. Un accordo con i Gemelli Hutt lo porta a cercare l'erede di Jabba su una luna di gladiatori, dove scopre che informatori e traditori stanno tutti dalla stessa parte.",
 '9 ABY', 'Adelphi, Nal Hutta, Shakari, Vespaara', 'TL#the-mandalorian-and-grogu-293',
 [['Star Wars: The Mandalorian and Grogu', 'Star_Wars:_The_Mandalorian_and_Grogu'], ['Rotta the Huttlet', 'Rotta_the_Huttlet'], ['Coin', 'Coin'], ['Star Wars: Hunters', 'Star_Wars:_Hunters']],
 {'ward': ['Ward', 'Colonnello della Nuova Repubblica, comandante dei piloti della base di Adelphi.'],
  'zeb': ['Garazeb Orrelios', 'Lasat, veterano della ribellione e del gruppo dello Spettro, ora soldato della Repubblica.'],
  'rotta': ['Rotta', 'Il figlio di Jabba l\'Hutt.'],
  'janu': ['Janu', 'Signore del crimine delle lune di Shakari.'],
  'coin': ['Coin', 'Comandante imperiale ricercato, nascosto sotto un falso nome.'],
  'embo': ['Embo', 'Cacciatore di taglie kyuzo.'],
  'anzellani': ['droidisti anzellani', 'Piccoli tecnici della specie anzellana, molto abili con le navi e i droidi.'],
  'gemelli': ['Gemelli Hutt', 'Fratello e sorella hutt, cugini di Jabba.'],
  'cacciatori': ['Cacciatori dell\'Orlo Esterno', 'Spettacolo di combattimenti nell\'arena di Vespaara, trasmesso in tutta la galassia.']},
 'nal-hutta', ['adelphi', 'nal-hutta', 'nevarro', 'vespaara'],
 f'''
    <h2>Cacciatori di criminali</h2>
    <p class="first">Senza un vero esercito, la Repubblica si affidava a cacciatori indipendenti per catturare i comandanti imperiali che ancora tenevano sotto controllo piccoli pezzi di galassia. Din Djarin era uno di loro. Su un mondo ghiacciato eliminò il signore della guerra Barro, che taglieggiava i capi locali, abbattendo uno dopo l'altro i camminatori della sua scorta; il {nm('zeb','lasat Garazeb Orrelios')}, un veterano della ribellione, lo aspettava in orbita con un Ala-U. Barro però doveva essere catturato vivo, per far trovare gli altri, e il {nm('ward','colonnello Ward')}, che comandava la base della Repubblica su {pl('adelphi')}, non ne fu contenta.</p>
    <p>Ward aveva un nuovo incarico. I servizi segreti della Repubblica avevano stretto un accordo con i {nm('gemelli','Gemelli Hutt')}: avrebbero fornito informazioni sugli imperiali in fuga, fra cui il misterioso comandante {nm('coin','Coin')}, se la Repubblica li avesse aiutati a ritrovare una persona. In anticipo Ward diede a Din una nave nuova, che lui chiamò <i>Razor Crest II</i>. Su {pl('nal-hutta','Nal Hutta')} i Gemelli gli affidarono il compito: recuperare {nm('rotta','Rotta')}, il figlio di Jabba, finito, dicevano, in cattive compagnie sulla luna di Shakari.</p>

    <h2>Il gladiatore</h2>
    <p>Rotta era diventato un campione dell'arena di Shakari. Non voleva essere salvato: il suo padrone, {nm('janu','Janu')}, gli aveva promesso la libertà dopo l'ultimo combattimento. E poi sapeva che i Gemelli, che lui chiamava zii, lo volevano morto, perché come erede di Jabba era l'ostacolo fra loro e l'impero del padre. Janu, un signore del crimine che riscuoteva tributi dalle lune, rifiutò di vendere la sua libertà a Din: aveva già deciso di farlo uccidere nell'arena.</p>
    <p>Din fu addormentato e gettato nell'arena contro Rotta. Lo vinse senza ferirlo e rifiutò di ucciderlo. Allora Janu liberò contro di loro un branco di bestie; Rotta e Din combatterono insieme, la barriera dell'arena cedette e le bestie si riversarono sulla folla. Rotta fuggì; Din, Grogu e Zeb lo ripresero.</p>
    <p>Sulla nave Rotta rivelò una cosa che i Gemelli si erano guardati dal dire: Janu e il comandante Coin erano la stessa persona. Din e Zeb assaltarono la villa di Janu sulla spiaggia, sorvegliata da assaltatori, e lo catturarono.</p>

    <h2>Il palazzo degli Hutt</h2>
    <p>Ward ebbe il suo criminale di guerra, ma l'accordo con i Gemelli era saltato. Din nascose Rotta su una nave cisterna e tornò su Nevarro. Una notte il cacciatore di taglie {nm('embo','Embo')}, pagato dai Gemelli, lo catturò e lo portò sul loro mondo. I Gemelli gli tolsero l'elmo per umiliarlo e lo gettarono in una vasca con un serpente drago. Grogu e i {nm('anzellani','droidisti anzellani')} che lavoravano alla nave di Din lo salvarono aprendo un varco nella vasca.</p>
    <p>Din tornò al palazzo per liberare Rotta, che i Gemelli avevano catturato e legato a una macchina di tortura. Rotta li affrontò; il pavimento cedette, e i Gemelli finirono in pasto al loro serpente. Embo se ne andò senza combattere. Mentre i droidi mercenari degli Hutt assediavano Din, arrivarono gli Ala-X e gli Ala-Y di Ward, che rase al suolo il palazzo. Dall'interrogatorio di Coin si era capito che gli Hutt facevano il doppio gioco, passando informazioni anche ai resti dell'Impero. Rotta scelse di restare con la Repubblica.</p>

    <h2>Lo spettacolo dell'arena</h2>
    <p>Non tutti gli Hutt vivevano di contrabbando. Su {pl('vespaara')} lo hutt Balada e il suo socio Daq Dragus organizzavano combattimenti nella Grande Arena; nel {dt('9 ABY')} firmarono un accordo di trasmissione, e i {nm('cacciatori','Cacciatori dell\'Orlo Esterno')} debuttarono sulla HoloNet, seguiti in tutta la galassia.</p>
''')

# ---------------------------------------------------------------- PARTE IV
cap('nuova-thrawn', 'La mappa per Peridea', 'IV',
 "Gli alleati di Thrawn cercano una via per raggiungere un'altra galassia, dove il grande ammiraglio è in esilio. Ahsoka Tano e la sua ex allieva Sabine Wren tentano di fermarli, ma Sabine ha un motivo per volere che la porta si apra: dall'altra parte c'è Ezra Bridger.",
 'c. 9 ABY', 'Seatos, Lothal, Chandrila, Peridea', 'TL#ahsoka-291',
 [['Ahsoka (season one)', 'Ahsoka_(season_one)'], ['Sabine Wren', 'Sabine_Wren'], ['Baylan Skoll', 'Baylan_Skoll'], ['Peridea', 'Peridea'], ['Eye of Sion', 'Eye_of_Sion']],
 {'sabine': ['Sabine Wren', 'Mandaloriana, artista e veterana della ribellione, un tempo allieva di Ahsoka.'],
  'ezra': ['Ezra Bridger', 'Jedi di Lothal, scomparso insieme a Thrawn nella liberazione del pianeta.'],
  'hera': ['Hera Syndulla', 'Twi\'lek, generale della Nuova Repubblica, ex capitano dello Spettro.'],
  'huyang': ['Huyang', 'Droide architetto che per secoli aveva aiutato i giovani Jedi a costruire le loro spade.'],
  'baylan': ['Baylan Skoll', 'Ex cavaliere Jedi sopravvissuto all\'Ordine 66, diventato mercenario.'],
  'shin': ['Shin Hati', 'L\'allieva di Baylan Skoll.'],
  'peridea': ['Peridea', 'Pianeta di un\'altra galassia, legato alle leggende dei Jedi.'],
  'sion': ['Occhio di Sion', 'L\'anello iperspaziale costruito da Morgan Elsbeth per raggiungere Peridea.'],
  'purrgil': ['purrgil', 'Grandi creature che viaggiano naturalmente nell\'iperspazio.'],
  'madri': ['Grandi Madri', 'Le ultime streghe di Dathomir, alleate di Thrawn.'],
  'mondi': ['Mondo fra i Mondi', 'Un regno della Forza fuori dallo spazio e dal tempo.']},
 'lothal', ['seatos', 'lothal', 'chandrila', 'corvus'],
 f'''
    <h2>La mappa</h2>
    <p class="first">Su {pl('corvus')} Ahsoka aveva saputo da Morgan Elsbeth che il grande ammiraglio Thrawn era vivo. Era scomparso anni prima, alla liberazione di Lothal, quando un branco di {nm('purrgil','purrgil')} aveva trascinato la sua nave nell'iperspazio; con lui era sparito {nm('ezra','Ezra Bridger')}, il giovane Jedi che lo aveva sconfitto. Intorno al {dt('9 ABY')}, in un tempio sul pianeta {pl('seatos')}, Ahsoka trovò una mappa nascosta in una sfera: indicava la strada per {nm('peridea','Peridea')}, un mondo di un'altra galassia dove Thrawn ed Ezra erano finiti.</p>
    <p>Elsbeth fu liberata da una nave prigione della Repubblica da {nm('baylan','Baylan Skoll')}, un ex Jedi sopravvissuto all'Ordine 66 che si vendeva come mercenario, e dalla sua allieva {nm('shin','Shin Hati')}. Volevano la mappa. Ahsoka la portò a decifrare su {pl('lothal')} alla sua ex allieva, la mandaloriana {nm('sabine','Sabine Wren')}, con cui non parlava da anni. Shin rubò la mappa e ferì Sabine con la spada laser; Ahsoka e il droide {nm('huyang','Huyang')}, suo vecchio amico, la salvarono.</p>

    <h2>Il Senato non ascolta</h2>
    <p>Il generale {nm('hera','Hera Syndulla')}, compagna d'armi di Ahsoka e di Sabine, chiese al Senato, su {pl('chandrila')}, una flotta per fermare gli alleati di Thrawn. Il senatore Xiono le rispose che Thrawn era morto e che la guerra era finita: la sua richiesta fu respinta. Hera andò lo stesso, con il figlio Jacen e con il suo vecchio droide astromeccanico, Chopper.</p>
    <p>Su Seatos Elsbeth aveva quasi finito il suo {nm('sion','Occhio di Sion')}, un gigantesco anello iperspaziale. In un duello Baylan colpì Ahsoka, che cadde in mare e si risvegliò nel {nm('mondi','Mondo fra i Mondi')}, un regno fuori dal tempo. Lì il suo vecchio maestro, Anakin Skywalker, la costrinse a rivivere le Guerre dei Cloni e ad accettare la parte di sé che le faceva paura. Ne uscì cambiata. Intanto Baylan offrì a Sabine di condurla da Ezra in cambio della mappa, e lei accettò.</p>

    <h2>Un'altra galassia</h2>
    <p>L'anello aprì la rotta, e la nave di Elsbeth viaggiò fino a Peridea. Ahsoka e Huyang la seguirono aggrappandosi a un branco di purrgil. Su Peridea Elsbeth ritrovò Thrawn, che si era alleato alle {nm('madri','Grandi Madri')}, le ultime streghe di Dathomir. Sabine fu abbandonata da Baylan e trovò Ezra, che viveva fra i nomadi del pianeta. Ahsoka li raggiunse, e i tre insieme respinsero gli attacchi delle truppe di Thrawn.</p>
    <p>Thrawn però aveva già ottenuto ciò che voleva. Le streghe caricarono sul suo Star Destroyer, la <i>Chimaera</i>, delle casse misteriose e, con la loro magia, aprirono la via del ritorno. Elsbeth morì in duello con Ahsoka. Ezra riuscì a salire sulla nave di Thrawn e a tornare a casa; Ahsoka e Sabine rimasero bloccate su Peridea. Thrawn era di nuovo nella galassia. Baylan, rimasto anche lui su Peridea, andò verso le antiche statue di un luogo che la leggenda legava alle origini della Forza.</p>
''')

cap('nuova-at-attin', 'Oltre la barriera', 'IV',
 "Quattro ragazzi di un mondo perfetto e isolato trovano un'astronave sepolta e finiscono in una galassia che non conoscono. Per tornare a casa si affidano a un uomo che dice di essere un Jedi, ma che è in realtà un pirata.",
 'c. 9 ABY', 'At Attin', 'TL#skeleton-crew-292',
 [['Star Wars: Skeleton Crew', 'Star_Wars:_Skeleton_Crew'], ['At Attin', 'At_Attin'], ['Jod Na Nawood', 'Jod_Na_Nawood'], ['Onyx Cinder', 'Onyx_Cinder']],
 {'attin': ['At Attin', 'Un pianeta nascosto dietro una barriera, che coniava crediti per la vecchia Repubblica.'],
  'jod': ['Jod Na Nawood', 'Pirata che si fingeva Jedi, il cui vero nome era Crimson Jack.'],
  'sm33': ['SM-33', 'Il vecchio droide primo ufficiale dell\'Onyx Cinder.'],
  'borgo': ['Port Borgo', 'Un covo di pirati.'],
  'brutus': ['Brutus', 'Capitano pirata.']},
 'at-attin', ['at-attin'],
 f'''
    <h2>Un mondo dietro la barriera</h2>
    <p class="first">Intorno al {dt('9 ABY')}, {nm('attin','At Attin')} era ancora un pianeta perfetto e immobile. I suoi abitanti vivevano in quartieri tutti uguali, lavoravano al servizio della Grande Opera, sotto lo sguardo di un Supervisore, e credevano di essere al sicuro. Non sapevano di essere uno dei mondi tesoro della vecchia Repubblica: da secoli il pianeta coniava crediti e li accumulava, nascosto dietro una barriera che nessuno poteva attraversare senza le coordinate.</p>
    <p>Quattro ragazzi, Wim, Neel, Fern e KB, trovarono nel bosco una vecchia astronave sepolta, l'<i>Onyx Cinder</i>. Senza volerlo la misero in moto e furono catapultati fuori dalla barriera, fino a {nm('borgo','Port Borgo')}, un covo di pirati. Con loro era il vecchio droide della nave, {nm('sm33','SM-33')}.</p>

    <h2>Il falso Jedi</h2>
    <p>In una cella di Port Borgo conobbero {nm('jod','Jod Na Nawood')}, che sapeva usare un po' la Forza e diceva di essere un Jedi. Li aiutò a fuggire e si offrì di riportarli a casa. In realtà era un pirata, Crimson Jack, e voleva il tesoro di At Attin. Il viaggio li portò di pianeta in pianeta in cerca delle coordinate, mentre Jod si guadagnava la fiducia dei ragazzi e la perdeva quando scoprivano chi era.</p>
    <p>Arrivati su At Attin, Jod lasciò entrare i pirati del capitano {nm('brutus','Brutus')}, che cominciarono a saccheggiare il pianeta. I ragazzi e i loro genitori si ribellarono. La barriera fu abbattuta e i ragazzi lanciarono un messaggio alla Nuova Repubblica, che mandò i suoi caccia. Jod fu sconfitto e i pirati cacciati. At Attin, per la prima volta da secoli, si riaprì alla galassia.</p>
''')

# ---------------------------------------------------------------- PARTE V
cap('nuova-accademia', 'La scuola di Luke', 'V',
 "Luke Skywalker raccoglie i primi allievi di un nuovo Ordine Jedi, e fra loro c'è suo nipote Ben, il più dotato di tutti. Ma una voce parla a Ben nella mente da quando era bambino, e in un tempio dimenticato i Cavalieri di Ren gli mostrano un'altra strada.",
 '9 – 19 ABY', 'Ossus, Yavin, Elphrona', 'TL#l-ascesa-di-kylo-ren-300',
 [['Luke Skywalker\'s Jedi Order', 'Luke_Skywalker%27s_Jedi_Order'], ['Ben Solo', 'Ben_Solo'], ['Voe', 'Voe'], ['Tai', 'Tai'], ['Knights of Ren', 'Knights_of_Ren'], ['Shara Bey', 'Shara_Bey']],
 {'exegol': ['Exegol', 'Mondo nascosto delle Regioni Ignote, roccaforte dei Sith.'], 'kes': ['Kes Dameron', 'Ex soldato ribelle, padre di Poe.'], 'ben': ['Ben Solo', 'Il figlio di Leia Organa e di Han Solo.'],
  'snoke': ['Snoke', 'Una voce nella Forza che si insinuava nei pensieri di Ben.'],
  'voe': ['Voe', 'Allieva di Luke, rivale di Ben.'],
  'tai': ['Tai', 'Allievo di Luke, amico di Ben.'],
  'tekka': ['Lor San Tekka', 'Esploratore devoto alla Forza, amico di Luke.'],
  'ren': ['Cavalieri di Ren', 'Una banda di guerrieri legati al lato oscuro della Forza.'],
  'shara': ['Shara Bey', 'Pilota ribelle di Ala-A, madre di Poe Dameron.'],
  'poe': ['Poe Dameron', 'Il figlio di Shara Bey e di Kes Dameron.'],
  'finn': ['FN-2187', 'Bambino rapito dal Primo Ordine e addestrato come assaltatore.'],
  'rey': ['Rey', 'Figlia di Dathan e di Miramir.'],
  'kadara': ['Kadara', 'La figlia di Lando Calrissian.']},
 'ossus', ['ossus', 'yavin', 'elphrona', 'parnassos'],
 f'''
    <h2>Gli anni della pace</h2>
    <p class="first">Thrawn era tornato, ma non si mostrò apertamente, e la Repubblica, che non aveva voluto ascoltare Hera Syndulla, continuò a considerare finita la guerra. Per una decina d'anni la galassia conobbe un periodo di pace. Nell'Orlo i resti dell'Impero erano ancora nascosti, ma non si facevano vedere; la Repubblica pensava a ricostruire. Su {pl('yavin','Yavin 4')} una pilota della ribellione, {nm('shara','Shara Bey')}, aveva portato in volo sul suo Ala-A il figlio {nm('poe','Poe')}, che aveva sei anni. Nel {dt('10 ABY')} Shara morì di una malattia rara, che colpiva chi passava troppo tempo nello spazio; Poe crebbe con il padre, {nm('kes','Kes Dameron')}.</p>
    <p>Su {pl('parnassos')}, dove sopravviveva solo chi era più forte, intorno al {dt('12 ABY')} la giovanissima Phasma organizzò l'uccisione del proprio clan, genitori compresi; lei e il fratello Keldo passarono nel clan degli Scyre.</p>
    <p>In quegli anni nacquero tre bambini destinati, molto più tardi, a contare. Nell'{dt('11 ABY')} nacque il bambino che il Primo Ordine avrebbe chiamato {nm('finn','FN-2187')}. Nel {dt('13 ABY')} nacque {nm('kadara','Kadara')}, la figlia di Lando; nel {dt('15 ABY')}, quando aveva due anni, fu rapita, e Lando non la ritrovò più. Nello stesso anno, sul pianeta {pl('hyperkarn')}, Dathan e Miramir ebbero una figlia, {nm('rey','Rey')}. Dathan era un clone imperfetto dell'Imperatore Palpatine, creato dai suoi seguaci sul mondo nascosto di {nm('exegol','Exegol')}. Per sfuggire agli agenti dei Sith, i tre si nascosero.</p>

    <h2>Il primo allievo</h2>
    <p>Luke aveva cominciato da Grogu. Ma Grogu era tornato da Din Djarin, e il primo vero allievo del nuovo Ordine fu suo nipote, {nm('ben','Ben Solo')}, che nel {dt('15 ABY')}, poco prima di compiere dieci anni, cominciò l'addestramento. Ben era potente nella Forza come pochi; ma da quando era piccolo una voce gli parlava nella mente, la voce di {nm('snoke','Snoke')}, che lo spaventava, gli diceva che senza di lei sarebbe stato debole e lo convinceva che la sua famiglia gli nascondesse qualcosa. Ben non ne parlò a nessuno. Leia, che sentiva l'oscurità attorno al figlio, contava sul fratello per guidarlo, ma non disse nulla a Han.</p>
    <p>Su {pl('ossus')}, l'antico mondo dei Jedi, Luke costruì il suo tempio e raccolse altri allievi, ragazzi sensibili alla Forza cresciuti senza maestri dopo l'Ordine 66. Intorno al {dt('16 ABY')} insegnava loro a sollevare le pietre con la Forza. A chi gli chiedeva perché alcuni ci riuscissero più in fretta degli altri, spiegava che la Forza scorre più facilmente in chi le è aperto, e che questo non vuol dire essere più forti. Ben superava tutti, nella meditazione come nella spada. {nm('voe','Voe')} cercava di batterlo in ogni lezione, e la rabbia di non riuscirci la faceva vergognare; {nm('tai','Tai')} cercava di aiutarlo a sopportare il peso del suo nome. Ben sentiva gli altri guardarlo come un privilegiato, e si sentiva solo.</p>

    <h2>Elphrona</h2>
    <p>Luke e Ben viaggiavano spesso in cerca di antichi testi e reliquie. Intorno al {dt('19 ABY')}, con l'esploratore {nm('tekka','Lor San Tekka')}, raggiunsero sul pianeta {pl('elphrona')} un avamposto jedi abbandonato, pieno di manufatti. Lì li attaccarono i {nm('ren','Cavalieri di Ren')}, una banda di guerrieri del lato oscuro. Mentre Ben proteggeva Lor San Tekka, Luke combatteva da solo contro i Cavalieri per difendere i suoi e le reliquie. Il loro capo, Ren, avvertì l'ombra dentro Ben, e prima di fuggire gli offrì un'altra strada: se un giorno avesse voluto sapere di più di quell'ombra, avrebbe potuto cercarli. Poco dopo Snoke tornò a parlargli: Luke lo trattava come un bambino, ma un giorno avrebbe capito qual era il suo vero potere.</p>
''')

cap('nuova-kijimi', 'Gli Spice Runners di Kijimi', 'V',
 "A sedici anni Poe Dameron vuole solo volare. Per lasciare Yavin 4 accetta di pilotare la nave di un gruppo di contrabbandieri, e scopre troppo tardi di essere entrato nella banda di trafficanti di spezia più temuta della galassia.",
 '18 – 19 ABY', 'Yavin, Sorgan, Quintil, Kijimi', '',
 [['Poe Dameron: Free Fall', 'Poe_Dameron:_Free_Fall'], ['Spice Runners of Kijimi', 'Spice_Runners_of_Kijimi'], ['Zorii Bliss', 'Zorii_Bliss'], ['Zeva Bliss', 'Zeva_Bliss']],
 {'poe': ['Poe Dameron', 'Il figlio di Shara Bey e di Kes Dameron.'],
  'kes': ['Kes Dameron', 'Ex soldato ribelle, padre di Poe.'],
  'spice': ['Spice Runners di Kijimi', 'La banda di trafficanti di spezia del pianeta Kijimi.'],
  'zorii': ['Zorii Wynn', 'Giovane contrabbandiera, figlia di Zeva Bliss; più tardi nota come Zorii Bliss.'],
  'tomasso': ['Tomasso', 'Il secondo in comando degli Spice Runners.'],
  'zeva': ['Zeva Bliss', 'Capo degli Spice Runners di Kijimi, madre di Zorii.'],
  'trune': ['Sela Trune', 'Agente del Servizio di Sicurezza della Nuova Repubblica.'],
  'salto': ['salto iperspaziale', 'Manovra in cui una nave entra ed esce più volte dall\'iperspazio per far perdere le proprie tracce.']},
 'kijimi', ['yavin', 'sorgan', 'quintil', 'judakann', 'kijimi'],
 f'''
    <h2>Un pilota senza permesso</h2>
    <p class="first">Nel {dt('18 ABY')} {nm('poe','Poe Dameron')} aveva sedici anni e sognava di lasciare {pl('yavin','Yavin 4')}. Una notte prese il vecchio Ala-A della madre e si mise a volteggiare sopra la luna; la milizia locale lo abbatté, e la nave finì in un lago, distrutta. Non era la prima volta che Poe finiva nei guai con la legge. Il padre, {nm('kes','Kes Dameron')}, lo fece uscire di cella, deluso e deciso a proteggerlo; Poe gli rinfacciò la madre, poi se ne pentì e se ne andò.</p>
    <p>In una cantina conobbe una ragazza, {nm('zorii','Zorii Wynn')}, che con i suoi compagni cercava un pilota per lasciare il pianeta. Poe si offrì. Solo a bordo della loro nave, la <i>Ragged Claw</i>, capì chi fossero: gli {nm('spice','Spice Runners di Kijimi')}, la banda di trafficanti di spezia più pericolosa della galassia. Gli agenti della Repubblica li inseguivano; Poe propose di fingere un rapimento e di usare lui come ostaggio, e la nave della Repubblica li lasciò passare.</p>

    <h2>Nella banda</h2>
    <p>Su {pl('quintil')} Poe e Zorii trovarono {nm('tomasso','Tomasso')}, il secondo della banda, che per Zorii era quasi un padre. Inseguiti da un sindacato rivale, Tomasso insegnò a Poe il {nm('salto','salto iperspaziale')}: entrare e uscire dall'iperspazio più volte per far perdere le tracce. In cambio Poe insegnò a Zorii a pilotare. Su {pl('sorgan')}, dove la banda aveva un rifugio, Poe fu accolto ufficialmente fra gli Spice Runners.</p>
    <p>Sulla sua pista c'erano due inseguitori. {nm('trune','Sela Trune')}, del Servizio di Sicurezza della Repubblica, dava la caccia agli Spice Runners per vendetta: le avevano ucciso la famiglia. Da lei Kes seppe che il rapimento era una finzione. Con l'amico L'ulo L'ampar, Kes rintracciò il figlio sul pianeta {pl('judakann')}, ma lì fu avvelenato dalle creature del posto e i due dovettero rinunciare.</p>

    <h2>Kijimi</h2>
    <p>Su {pl('kijimi')}, il mondo della banda, il capo degli Spice Runners, {nm('zeva','Zeva Bliss')}, che era la madre di Zorii, accolse Poe e Zorii come membri a pieno titolo. Poi uccise Tomasso con un pugnale, accusandolo di aver passato informazioni alla Repubblica, e fece abbattere la droide EV-6B6, che Poe e Zorii avevano trovato nella nave di un rivale. Zorii prese il posto di Tomasso.</p>
    <p>Nel {dt('19 ABY')} Zeva radunò in un monastero di Kijimi trafficanti, schiavisti e signori della guerra, con il pretesto di un'alleanza contro una Repubblica che non si curava di loro. In realtà voleva ucciderli tutti e prendersi la malavita del pianeta; a Poe e a Zorii toccava far scattare la trappola. Poe si rifiutò e liberò i prigionieri. Sela Trune, arrivata da sola contro gli ordini dei suoi superiori, fu pugnalata da Zeva e morì fra le braccia di Poe; lui stesso fu ferito e si salvò solo perché Zorii intervenne. Dovette fuggire anche da Kijimi. La sua vita da contrabbandiere era finita.</p>
''')

# ---------------------------------------------------------------- PARTE VI
cap('nuova-ombra-sith', 'L\'ombra dei Sith', 'VI',
 "L'Imperatore è morto, ma qualcosa di lui sopravvive. Un assassino dei Sith dà la caccia a una famiglia in fuga con una bambina, mentre Luke e Lando seguono le tracce di un antico male che si risveglia.",
 '21 ABY', 'Jakku, Taw Provode, Polaar, Pasaana', 'TL#l-ombra-dei-sith-298',
 [['Shadow of the Sith', 'Shadow_of_the_Sith'], ['Ochi of Bestoon', 'Ochi_of_Bestoon'], ['Exim Panshard', 'Exim_Panshard'], ['Dathan', 'Dathan'], ['Miramir', 'Miramir']],
 {'ochi': ['Ochi di Bestoon', 'Assassino al servizio dei Sith.'],
  'exegol': ['Exegol', 'Mondo nascosto delle Regioni Ignote, roccaforte dei Sith.'],
  'kiza': ['Kiza', 'Ex adepta degli Accoliti dell\'Oltre.'],
  'accoliti': ['Accoliti dell\'Oltre', 'Setta che venerava i Sith e collezionava i loro manufatti.'],
  'exim': ['Exim Panshard', 'Antico Signore dei Sith, il cui spirito sopravviveva in una maschera e in un cristallo corrotto.'],
  'komat': ['Komat', 'Ex membro degli Accoliti dell\'Oltre, pentito.'],
  'tekka': ['Lor San Tekka', 'Esploratore devoto alla Forza, amico di Luke.'],
  'plutt': ['Unkar Plutt', 'Rigattiere di Jakku, che comprava i rottami dai cercatori.'],
  'rey': ['Rey', 'Figlia di Dathan e di Miramir.']},
 'jakku', ['jakku', 'taw-provode', 'polaar', 'yoturba', 'pasaana', 'exegol', 'bestoon'],
 f'''
    <h2>Un sicario dei Sith</h2>
    <p class="first">Nel {dt('21 ABY')}, su una luna di rottami vicina all'Orlo Interno, {nm('kiza','Kiza')}, che era stata un'adepta degli {nm('accoliti','Accoliti dell\'Oltre')}, fece visita a {nm('ochi','Ochi di Bestoon')}, un assassino dei Sith. Kiza era posseduta dallo spirito di {nm('exim','Exim Panshard')}, un antico Signore dei Sith. Poi l'Imperatore Palpatine raggiunse Ochi attraverso la Forza: doveva trovare Dathan e Miramir e portargli la loro figlia. Kiza gli diede un pugnale che lo avrebbe ricondotto a {nm('exegol','Exegol')}, il mondo dove Ochi desiderava tornare, una volta trovata la famiglia.</p>
    <p>Dathan e Miramir si erano nascosti su {pl('jakku')} con la piccola {nm('rey','Rey')}. Scoperti dai cacciatori, fuggirono nello Spazio Selvaggio, furono attaccati dai predoni e salvati da uno squadrone della Repubblica.</p>

    <h2>Luke e Lando</h2>
    <p>Luke studiava i reperti che aveva raccolto quando ebbe una visione di Exegol: si trovava in una battaglia contro gli spettri dei Sith, e solo lo spirito di suo padre, Anakin, riuscì a liberarlo, avvertendolo che un'ombra pericolosa si stava avvicinando. Su {pl('yoturba')}, in uno scavo, Luke e {nm('tekka','Lor San Tekka')} trovarono un olocron dei Sith in frantumi e i frammenti di un cristallo kyber corrotto. Intanto Lando, che dopo il rapimento della figlia girava la galassia in cerca di lei, sentì in un bar un Ochi ubriaco parlare della sua missione, e corse ad avvertire Luke.</p>
    <p>I due scoprirono che la famiglia in fuga era diretta al complesso minerario di Nightside, e partirono con R2-D2. Lì Lando e R2-D2 aiutarono Dathan e Miramir a fuggire su una nave. Luke incontrò Kiza, attirata dal cristallo corrotto che lui portava con sé, e lei riuscì a scappare senza che lui sapesse chi fosse.</p>

    <h2>Taw Provode</h2>
    <p>Perse le tracce della famiglia, Luke, Lando e R2-D2 andarono su {pl('polaar')} da {nm('komat','Komat')}, un ex accolito pentito, che raccontò loro la storia di Kiza. I droidi di Kiza, che seguivano Luke, li attaccarono. Luke e R2-D2 partirono per affrontare Kiza; Lando e Komat corsero ad aiutare la famiglia.</p>
    <p>Dathan e Miramir erano finiti prigionieri della stazione di {pl('taw-provode','Taw Provode')}, il cui reggente era d'accordo con Ochi. Ochi catturò Lando e Komat e stava per uccidere Lando quando arrivò Luke. Dopo un breve duello fra Luke e Ochi, un caccia TIE pilotato da Exim attaccò tutti, e nella confusione Ochi da una parte e Lando dall'altra riuscirono a fuggire, ciascuno in cerca della famiglia. Lando e Komat ritrovarono Dathan e Miramir: insieme attirarono Ochi in una stazione di rifornimento imperiale e gli rubarono la nave. Intanto Luke aveva trovato la base di Kiza; non riuscì a liberarla da Exim, e lei morì. Lo spirito del Sith si impadronì del suo corpo, e Luke tornò su Taw Provode a cercare i compagni. Lì, con Komat, attirò lo spirito di Exim sulla luna cristallina del sistema, dove spezzò la sua maschera e sembrò porre fine al Signore dei Sith.</p>

    <h2>Jakku e Pasaana</h2>
    <p>Dathan e Miramir capirono che non avrebbero potuto proteggere Rey portandola con sé. Tornarono su Jakku con la nave di Ochi e la lasciarono al rigattiere {nm('plutt','Unkar Plutt')}. Prima di andarsene presero dalla sua bottega una collana di perline di Aki-Aki. Rey li guardò partire, disperata. Ochi li raggiunse prima che potessero lasciare il sistema e li uccise; ma loro non gli rivelarono dove fosse la figlia, e le perline lo convinsero che la bambina fosse sul pianeta {pl('pasaana')}.</p>
    <p>Ochi andò su Pasaana e morì quando il suo speeder affondò nelle sabbie mobili. Luke e Lando seguirono la sua nave fino al pianeta, ma non trovarono nessuno. Della bambina lasciata su Jakku nessuno seppe niente.</p>
''')

cap('nuova-primo-ordine', 'L\'ombra nelle Regioni Ignote', 'VI',
 "Nelle Regioni Ignote i superstiti dell'Impero costruiscono in segreto un nuovo ordine. Lo finanziano i cartelli criminali, lo riempiono bambini rapiti e guerrieri come Phasma, mentre la Repubblica continua a credere che la guerra sia finita.",
 '18 – 27 ABY', 'Regioni Ignote, Parnassos, Pamarthe, Hays Minor', 'TL#phasma-314',
 [['First Order', 'First_Order'], ['Amaxine warriors', 'Amaxine_warriors'], ['Phasma (novel)', 'Phasma_(novel)'], ['Greer Sonnel', 'Greer_Sonnel'], ['Rose Tico', 'Rose_Tico']],
 {'primo': ['Primo Ordine', 'L\'organizzazione militare nata dai superstiti dell\'Impero nelle Regioni Ignote.'],
  'amaxine': ['guerrieri Amaxine', 'Un gruppo paramilitare che prendeva il nome da un antico popolo di guerrieri.'],
  'di': ['Rinnrivin Di', 'Signore del crimine nikto, a capo di un cartello.'],
  'greer': ['Greer Sonnel', 'Pilota di Pamarthe, poi al servizio di Leia Organa.'],
  'phasma': ['Phasma', 'Guerriera nata su Parnassos, futuro capitano del Primo Ordine.'],
  'scyre': ['Scyre', 'Il clan di Parnassos in cui vivevano Phasma e il fratello Keldo.'],
  'brendol': ['Brendol Hux', 'Ex comandante imperiale, ora generale del Primo Ordine e responsabile dell\'addestramento.'],
  'cardinal': ['Cardinal', 'Capitano del Primo Ordine, allievo di Brendol Hux.'],
  'casterfo': ['Ransolm Casterfo', 'Politico del pianeta Riosa.'],
  'tico': ['Paige e Rose Tico', 'Sorelle del pianeta Hays Minor.']},
 'parnassos', ['parnassos', 'pamarthe', 'riosa'],
 f'''
    <h2>Un nuovo ordine</h2>
    <p class="first">Gli imperiali fuggiti nelle Regioni Ignote dopo Jakku non avevano dimenticato l'Impero. Nel {dt('21 ABY')}, lontano dagli occhi della Repubblica, cominciò a prendere forma quello che sarebbe diventato il {nm('primo','Primo Ordine')}. Meno di vent'anni dopo la nascita della Nuova Repubblica, i suoi capi complottavano in segreto per restaurare l'ordine dispotico dell'Impero. Le sue file si riempivano di bambini rapiti e cresciuti come soldati, e di vecchi imperiali in cerca di un nuovo Impero.</p>
    <p>Per crescere servivano soldi. Il Primo Ordine si serviva di un gruppo di facciata, i {nm('amaxine','guerrieri Amaxine')}, per finanziare in segreto il cartello criminale del nikto {nm('di','Rinnrivin Di')}, che allargava i suoi traffici fino ai territori degli Hutt; miliardi di crediti di profitto tornavano poi nelle casse del Primo Ordine.</p>
    <h2>La Repubblica distratta</h2>
    <p>La Repubblica non se ne accorgeva. Nel {dt('18 ABY')} {nm('casterfo','Ransolm Casterfo')} aveva lasciato il servizio di sicurezza del suo pianeta, {pl('riosa')}, per entrare in politica, ammiratore come molti giovani dell'ordine e dello stile dell'Impero. Nel 21 ABY la pilota {nm('greer','Greer Sonnel')}, di {pl('pamarthe')}, vinse una corsa pericolosa, la Gauntlet, in coppia con un pilota sconosciuto che l'aveva aiutata per tutto il percorso: era Han Solo, che sponsorizzava la gara e la reclutò nella sua squadra per il torneo dei Cinque Sabers. Nel {dt('25 ABY')} a Greer fu diagnosticata la stessa malattia del sangue che aveva ucciso Shara Bey; dovette smettere di correre e diventò la pilota della nave di Leia, la <i>Mirrorbright</i>.</p>

    <h2>Phasma</h2>
    <p>Su {pl('parnassos')} {nm('phasma','Phasma')} e il fratello Keldo, nel {dt('22 ABY')}, sventarono un'usurpazione all'interno del clan degli {nm('scyre','Scyre')} e ne divennero i capi. Due anni dopo una nave precipitò ai margini del loro territorio. Phasma vi trovò un sopravvissuto, il generale del Primo Ordine {nm('brendol','Brendol Hux')}, e cominciò a contrattare con lui.</p>
    <p>Fra i due fratelli si aprì una frattura. Quando un clan rivale, gli Artigli, attaccò gli Scyre, Keldo volle una tregua; Phasma lo considerò un tradimento. Contro la volontà del fratello lei e i suoi guerrieri più fidati partirono con Brendol verso un'altra parte del relitto. Keldo li inseguì, e Phasma lo uccise. Alla fine il Primo Ordine venne a prenderli. Dalla nave Brendol distrusse, per mostrare a Phasma la sua potenza, la sua vecchia casa. Phasma entrò nel Primo Ordine. Una delle sue guerriere, Frey, fu addestrata come assaltatrice con la matricola UV-8855.</p>
    <p>Nel Primo Ordine Phasma divenne la guardia del corpo di Brendol, prendendo il posto del capitano {nm('cardinal','Cardinal')}, l'allievo prediletto di Brendol, che da allora la odiò. Nel {dt('26 ABY')} Phasma tornò su Parnassos per forgiarsi un'armatura cromata, che sarebbe diventata il suo segno.</p>

    <h2>Gli ultimi anni di pace</h2>
    <p>All'accademia di Luke, intorno al {dt('24 ABY')}, Ben Solo faceva sempre più fatica a mostrarsi per quello che era. L'amico Tai gli diceva di non avere paura del giudizio degli altri, perché lo avrebbero accettato com'era. Intorno al {dt('26 ABY')}, sul mondo minerario di Hays Minor, due sorelle, {nm('tico','Paige e Rose Tico')}, si esercitavano sul simulatore di volo della nonna; Rose fece schiantare il caccia virtuale che pilotavano. Intorno al {dt('27 ABY')} C-3PO ricevette un aggiornamento: ormai conosceva quasi sette milioni di forme di comunicazione.</p>
''')

# ---------------------------------------------------------------- PARTE VII
cap('nuova-legami', 'La figlia di Darth Vader', 'VII',
 "Il Senato è paralizzato dallo scontro fra due partiti, e Leia indaga su un cartello criminale che nasconde qualcosa di più grande. Poi un segreto di famiglia, rivelato davanti a tutto il Senato, distrugge la sua carriera e la spinge a fondare una nuova ribellione.",
 '28 ABY', 'Hosnian Prime, Bastatha, Ryloth, Sibensko', 'TL#legami-di-sangue-294',
 [['Bloodline (novel)', 'Bloodline_(novel)'], ['Ransolm Casterfo', 'Ransolm_Casterfo'], ['Carise Sindian', 'Carise_Sindian'], ['Amaxine warriors', 'Amaxine_warriors'], ['Resistance', 'Resistance']],
 {'hosnian': ['Hosnian Prime', 'Il pianeta su cui sedeva allora il Senato della Nuova Repubblica.'],
  'populisti': ['Populisti', 'Il partito che voleva lasciare ai singoli mondi la massima autonomia.'],
  'centristi': ['Centristi', 'Il partito che voleva un governo centrale e un esercito forti.'],
  'casterfo': ['Ransolm Casterfo', 'Senatore centrista di Riosa, collezionista di cimeli imperiali.'],
  'di': ['Rinnrivin Di', 'Signore del crimine nikto, a capo di un cartello.'],
  'greer': ['Greer Sonnel', 'Pilota di Pamarthe, a capo dello staff di Leia.'],
  'seastriker': ['Joph Seastriker', 'Giovane pilota della Nuova Repubblica.'],
  'carise': ['Carise Sindian', 'Senatrice centrista, di nascosto agente del Primo Ordine.'],
  'birren': ['Birren', 'Mondo governato da una delle antiche Case Nobili, imparentata con gli Organa.'],
  'primo': ['Primo Senatore', 'La carica che il Senato voleva creare per dare alla Repubblica una guida forte.'],
  'amaxine': ['guerrieri Amaxine', 'Un gruppo paramilitare che prendeva il nome da un antico popolo di guerrieri.'],
  'garr': ['Tai-Lin Garr', 'Senatore populista, eroe della ribellione.'],
  'ackbar': ['Ackbar', 'Ammiraglio mon calamari, eroe di Endor.']},
 'hosnian', ['hosnian', 'bastatha', 'ryloth', 'sibensko', 'birren'],
 f'''
    <h2>Un Senato diviso</h2>
    <p class="first">Nel {dt('28 ABY')} il Senato della Nuova Repubblica, che allora si riuniva su {nm('hosnian','Hosnian Prime')}, era paralizzato. Da una parte stavano i {nm('populisti','Populisti')}, che volevano lasciare ai singoli mondi la massima autonomia e temevano qualunque potere centrale. Dall'altra i {nm('centristi','Centristi')}, che volevano un governo forte e un esercito, e fra i quali non mancava chi guardava all'Impero con nostalgia. Leia Organa, senatrice e populista, era stanca di vedere ogni proposta bloccata dalla lotta fra i partiti.</p>
    <p>Durante una cerimonia in onore di Bail Organa e degli altri eroi della Repubblica, un ambasciatore twi'lek chiese aiuto al Senato: il cartello del nikto {nm('di','Rinnrivin Di')} si stava allargando nel suo sistema. Leia accettò di indagare insieme a un giovane senatore centrista di Riosa, {nm('casterfo','Ransolm Casterfo')}, che collezionava cimeli dell'Impero e che lei, all'inizio, detestava. Con loro partirono la capo dello staff di Leia, {nm('greer','Greer Sonnel')}, e il pilota {nm('seastriker','Joph Seastriker')}.</p>

    <h2>Il cartello di Rinnrivin Di</h2>
    <p>Su {pl('bastatha')} scoprirono che il cartello era più potente e ricco di quanto sembrasse. Di, che incontrarono più tardi su Harloff Minor, rese omaggio a Leia regalandole un olocubo con le immagini di lei che strangolava Jabba l'Hutt. Su {pl('ryloth')} Leia trovò la prova che il cartello riceveva finanziamenti segreti, e che quel denaro ne spiegava la crescita improvvisa. Lavorando insieme, Leia e Casterfo cominciarono a fidarsi l'uno dell'altra.</p>
    <p>Intanto morì Lord Mellowyn, governatore di {nm('birren','Birren')} e lontano parente di Bail Organa. Il titolo toccava a Leia, che non lo voleva e lo offrì alla senatrice {nm('carise','Carise Sindian')}, una centrista che teneva molto ai titoli nobiliari. Il Senato, intanto, discuteva una proposta dei Centristi: creare la carica di {nm('primo','Primo Senatore')}, un capo con veri poteri esecutivi. Per non lasciarla ai Centristi, i Populisti candidarono Leia.</p>
    <p>Poco dopo un attentato distrusse l'edificio delle conferenze del Senato. Leia era stata avvertita da un biglietto scritto su un tovagliolo e riuscì a far evacuare la sala, salvando molti politici; l'episodio, ricordato come l'attentato del tovagliolo, avvelenò ancora di più i rapporti fra i partiti. Dietro c'erano la senatrice Sindian e i {nm('amaxine','guerrieri Amaxine')}, che lavoravano per il Primo Ordine: lo scopo era tenere la Repubblica occupata mentre l'Ordine si preparava a presentarsi alla galassia.</p>

    <h2>Il segreto</h2>
    <p>Su Birren, nella casa di Mellowyn, Carise Sindian trovò un cofanetto di legno con un carillon. Dentro c'era una registrazione segreta di Bail Organa per la figlia: Leia era nata da Padmé Amidala e da Darth Vader. Leia lo sapeva dalla vigilia della battaglia di Endor, ma non l'aveva detto a nessuno, nemmeno a suo figlio. Sindian rivelò la registrazione a Casterfo, che, sentendosi ingannato, si oppose alla candidatura di Leia e rese pubblico il segreto davanti a tutto il Senato.</p>
    <p>Lo scandalo fu enorme. Leia perse l'appoggio di entrambi i partiti, ritirò la candidatura e lasciò il Senato. Ben Solo, che studiava con Luke lontano da casa, seppe la verità sul nonno dalle notizie, e ne fu sconvolto; Leia avrebbe rimpianto per sempre di non avergliela detta lei.</p>

    <h2>Sibensko</h2>
    <p>Leia continuò l'indagine da sola, senza più cariche. Con C-3PO, Greer e Joph si infiltrò nella città sottomarina di Di su {pl('sibensko')}, e sotto la città trovò una base militare degli Amaxine. Fu scoperta e attaccata; la salvò Han, arrivato all'ultimo momento, mentre una serie di detonatori termici innescati da una nave abbattuta distruggeva la base. Al posto di Leia i Populisti avevano candidato il senatore {nm('garr','Tai-Lin Garr')}, un eroe della ribellione; poco dopo fu ucciso durante un comizio da Arliz Hadrassian, il capo degli Amaxine. Sindian fece ricadere la colpa su Casterfo, che fu arrestato.</p>
    <p>Con l'aiuto di Casterfo, Leia dimostrò che gli Amaxine facevano arrivare miliardi di crediti ai pianeti centristi, sospettati di traffici d'armi. Poi rivelò alle Case Nobili di Birren che Sindian aveva tradito il suo giuramento, e lei perse il governo del pianeta. Ma i Centristi non volevano sentir parlare di un nemico nascosto nelle Regioni Ignote, e la Repubblica non aveva un esercito per affrontarlo.</p>
    <p>Allora Leia fece da sola. In un hangar vuoto riunì vecchi eroi della guerra civile, come l'ammiraglio {nm('ackbar','Ackbar')}, e giovani piloti come Joph Seastriker, e tenne la prima riunione di quella che sarebbe diventata la Resistenza: un piccolo esercito privato, nato per difendere la pace della galassia che la Repubblica non sapeva più proteggere.</p>
''')

cap('nuova-kylo-ren', 'L\'ascesa di Kylo Ren', 'VII',
 "Una notte Luke accende la spada sopra il nipote addormentato, e in un istante tutto quello che ha costruito crolla. Il tempio brucia, Ben fugge, e fra i Cavalieri di Ren nasce un nuovo signore del lato oscuro.",
 '28 ABY', 'Elphrona, Varnak, Mimban', 'TL#l-ascesa-di-kylo-ren-300',
 [['The Rise of Kylo Ren', 'The_Rise_of_Kylo_Ren'], ['Destruction of Luke Skywalker\'s Jedi Temple', 'Destruction_of_Luke_Skywalker%27s_Jedi_Temple'], ['Kylo Ren', 'Kylo_Ren'], ['Knights of Ren', 'Knights_of_Ren']],
 {'ben': ['Ben Solo', 'Il figlio di Leia Organa e di Han Solo, allievo di Luke.'],
  'snoke': ['Snoke', 'Una voce nella Forza che parlava a Ben da quando era bambino.'],
  'ren': ['Cavalieri di Ren', 'Una banda di guerrieri legati al lato oscuro della Forza.'],
  'hennix': ['Hennix', 'Allievo di Luke, amico di Ben.'],
  'voe': ['Voe', 'Allieva di Luke, rivale di Ben.'],
  'tai': ['Tai', 'Allievo di Luke, amico di Ben.'],
  'buzzard': ['Night Buzzard', 'La nave dei Cavalieri di Ren.'],
  'karr': ['Karr Nuq Sin', 'Ragazzo del pianeta Merokia, sensibile alla Forza.']},
 'elphrona', ['ossus', 'elphrona', 'varnak', 'mimban'],
 f'''
    <h2>La notte del tempio</h2>
    <p class="first">Luke avvertiva da tempo un'oscurità crescente nel nipote. Nel {dt('28 ABY')}, una notte, entrò nella sua capanna mentre {nm('ben','Ben Solo')} dormiva e guardò nella sua mente. Quello che vide lo spaventò, e in un attimo di debolezza, di cui si sarebbe pentito per sempre, accese la spada laser sopra il ragazzo. Ben si svegliò e vide lo zio con la lama accesa. Il loro rapporto finì lì.</p>
    <p>Ben chiamò con la Forza un fulmine, che incendiò il tempio. Chi era dentro morì. Tre allievi, {nm('hennix','Hennix')}, {nm('tai','Tai')} e {nm('voe','Voe')}, erano fuori e si salvarono. Non credettero al racconto di Ben, secondo cui Luke aveva cercato di ucciderlo nel sonno, e lo affrontarono; Hennix fu ferito gravemente. Ben fuggì e trovò rifugio in una stazione spaziale degli Amaxine. Lì la voce di {nm('snoke','Snoke')}, che lo seguiva da quando era bambino, diventò il suo maestro.</p>

    <h2>I Cavalieri di Ren</h2>
    <p>Ben tornò su {pl('elphrona')}, all'avamposto jedi dove aveva visto per l'ultima volta i {nm('ren','Cavalieri di Ren')}. Trovò la maschera del loro capo, Ren, e la usò per parlargli: i Cavalieri erano sul pianeta {pl('varnak')}. In quel momento arrivarono Voe, Tai e Hennix. Nello scontro Ben spinse Voe giù da una rupe; lei usò la Forza per attutire la caduta, ma Hennix, credendola morta, scagliò la spada contro Ben. Ben la deviò, e Hennix fu ucciso dalla sua stessa lama. Ben rinchiuse Tai e Voe nell'avamposto facendo crollare su di loro colonne e statue.</p>
    <p>Su Varnak trovò i Cavalieri. Per entrare fra loro bisognava togliere la vita a qualcuno, una «buona morte», come la chiamava Ren. Ben non fu accolto subito, ma, per la sua forza nel lato oscuro e per la raccomandazione di Snoke, gli fu permesso di viaggiare con loro. Sul {pl('mimban','Satellite Minerario di Mimban')} i Cavalieri cercavano una reliquia; Ben la trovò entrando con la Forza nella mente di un prigioniero. Tai e Voe, liberatisi, arrivarono ad affrontarlo ancora. Ben uccise Tai spezzandogli il collo con la Forza.</p>
    <p>Ren, convinto che Ben non avesse niente di speciale, lo sfidò. Pieno di rabbia, Ben lo abbatté e prese il comando dei Cavalieri. Disse a Voe che non sarebbe mai diventata una Jedi, perché non c'era più nessuno che potesse addestrarla, e la uccise a sangue freddo con la lama rossa di Ren.</p>

    <h2>Kylo Ren</h2>
    <p>A bordo della {nm('buzzard','<i>Night Buzzard</i>')}, la nave dei Cavalieri, Ben rivendicò l'eredità oscura che lo perseguitava. Fece sanguinare il cristallo kyber della sua spada e ne modificò l'impugnatura, finché la lama non divenne come lui: fredda, scura, instabile. Accese la nuova lama rossa e si diede un nuovo nome: Kylo Ren, apprendista di Snoke, che si faceva chiamare Leader Supremo e guidava in segreto il Primo Ordine.</p>
    <p>Negli anni seguenti, nel sistema di Rarlech, Snoke completò il suo addestramento. Kylo si era fatto un elmo, e Snoke ne fu scontento: secondo lui Kylo ci si nascondeva dietro, o fingeva di essere Darth Vader. Lo mandò anche su Dagobah, dove Kylo dovette sconfiggere le visioni del proprio passato; uccise un'immagine che somigliava a Luke e, nella sua rabbia, distrusse la grotta.</p>
    <p>Luke, sconvolto dalla distruzione del tempio e dalla perdita del nipote, sparì. Si diceva che fosse andato in esilio, e nessuno sapeva dove. Leia, rimasta sola con la Resistenza, intorno al {dt('28 ABY')} reclutò fra gli altri il generale Larma D'Acy; l'incrociatore <i>Raddus</i> e la nave <i>Anodyne</i> si unirono alla sua flotta. Nello stesso anno, sul pianeta Merokia, un ragazzo di tredici anni, {nm('karr','Karr Nuq Sin')}, scoprì che toccando certi oggetti aveva visioni: era sensibile alla Forza.</p>
''')

# ---------------------------------------------------------------- PARTE VIII
cap('nuova-guerra-fredda', 'La guerra fredda', 'VIII',
 "Il Primo Ordine esce allo scoperto e si prende i cantieri di Corellia, mentre la Repubblica finge di non vedere. Nella galassia senza Jedi, cacciatori di reliquie, ragazzi sensibili alla Forza e una rigattiera di Jakku vivono le loro piccole storie all'ombra della guerra che si avvicina.",
 '29 – 33 ABY', 'Corellia, Jakku, Batuu, Merokia, Takodana', 'TL#l-eta-della-resistenza-nemici-generale-hux-307',
 [['First Order', 'First_Order'], ['Brendol Hux', 'Brendol_Hux'], ['Force Collector', 'Force_Collector'], ['Mika Grey', 'Mika_Grey'], ['C-3PO', 'C-3PO']],
 {'primo': ['Primo Ordine', 'L\'organizzazione militare nata dai superstiti dell\'Impero nelle Regioni Ignote.'],
  'armitage': ['Armitage Hux', 'Figlio di Brendol Hux, generale del Primo Ordine.'],
  'brendol': ['Brendol Hux', 'Generale del Primo Ordine, responsabile dell\'addestramento.'],
  'phasma': ['Phasma', 'Capitano del Primo Ordine, comandante degli assaltatori.'],
  'bazine': ['Bazine Netal', 'Mercenaria e spia, maestra dei travestimenti.'],
  'mika': ['Mika Grey', 'Archeologa e cacciatrice di tesori sensibile alla Forza.'],
  'rey': ['Rey', 'Rigattiera di Jakku, abbandonata dai genitori da bambina.'],
  'karr': ['Karr Nuq Sin', 'Ragazzo del pianeta Merokia, sensibile alla Forza.'],
  'maz': ['Maz Kanata', 'Antichissima piratessa, padrona di un castello su Takodana.'],
  'finn': ['FN-2187', 'Assaltatore del Primo Ordine, rapito da bambino.'],
  'corsaro': ['Corsaro Cremisi', 'Il capitano pirata Sidon Ithano.'],
  'kix': ['Kix', 'Medico clone della Repubblica, rimasto in sonno criogenico dalle Guerre dei Cloni.'],
  'zillo': ['zillo', 'Gigantesca bestia dalla pelle quasi indistruttibile.'], 'starkiller': ['base Starkiller', 'Un pianeta delle Regioni Ignote trasformato dal Primo Ordine in base e in arma.'], 'bb8': ['BB-8', 'Piccolo droide astromeccanico sferico.']},
 'corellia', ['corellia', 'jakku', 'batuu', 'merokia', 'takodana', 'vargos', 'iktotch'],
 f'''
    <h2>Il Primo Ordine esce allo scoperto</h2>
    <p class="first">Nel {dt('29 ABY')} il {nm('primo','Primo Ordine')} si presentò alla galassia. La Repubblica lo trattò come un problema minore: un gruppo di nostalgici ai margini dello spazio conosciuto, troppo debole per preoccupare. In realtà l'Ordine cresceva in fretta. Saccheggiava le risorse di interi mondi, scavandoli a cielo aperto, e intorno al 29 ABY si impadronì dei celebri cantieri navali di {pl('corellia')}, dove cominciò a costruire la sua flotta. La sua propaganda raccontava di liberare i popoli; quando annunciò di aver liberato un campo di lavoro sulla luna di {pl('iktotch')}, quel campo era in realtà suo.</p>
    <p>Dentro l'Ordine la lotta per il potere era feroce. Nel {dt('30 ABY')} morì il generale {nm('brendol','Brendol Hux')}; la causa ufficiale rimase «sconosciuta». Solo anni dopo si sarebbe saputo che lo aveva avvelenato {nm('phasma','Phasma')}, con il veleno di un coleottero di Parnassos. Il figlio di Brendol, {nm('armitage','Armitage Hux')}, ne prese il posto.</p>
    <p>Intanto, intorno al 29 ABY, Han e Leia si separarono. Han tornò a girare la galassia come contrabbandiere, con Chewbacca, cercando il <i>Millennium Falcon</i>, che gli era stato rubato. Intorno al 31 ABY Han e Chewbacca finirono su {pl('batuu')} per un giorno della Vita, attirati dalla banda Kanjiklub che voleva riscuotere un vecchio debito di Han; si salvarono alleandosi con la padrona della cantina, Oga Garra, che comandava la malavita del pianeta.</p>

    <h2>Cercatori</h2>
    <p>In una galassia senza Jedi, gli oggetti della Forza attiravano molti cercatori. Nel 29 ABY la mercenaria {nm('bazine','Bazine Netal')} accettò da un cliente anonimo di recuperare una valigetta dalla cripta dell'ex assaltatore imperiale Jor Tribulus. Intorno al {dt('31 ABY')} l'archeologa {nm('mika','Mika Grey')} cominciò a cercare reliquie dei Sith, sperando di tenerle lontane da chi le avrebbe usate per dominare gli altri; intorno al 33 ABY, sul mondo di {pl('vargos','Vargos Nove')}, incontrò per la prima volta i Predoni del Primo Ordine, una squadra scelta che cercava proprio quelle reliquie per Kylo Ren.</p>
    <p>Nel {dt('32 ABY')} {nm('karr','Karr Nuq Sin')}, che aveva ormai diciassette anni, fuggì da {pl('merokia')} con l'amica Maize Raynshi a bordo di uno yacht rubato al Primo Ordine, deciso a scoprire la verità sui Jedi. Su {pl('jakku')}, a Niima, trovò il <i>Millennium Falcon</i> abbandonato, e toccando un vecchio drone d'addestramento ebbe una visione. Su {pl('takodana')}, nel castello di {nm('maz','Maz Kanata')}, toccò la medaglia di Yavin di Luke e un braccio che era appartenuto a C-3PO, e vide il passato di Luke e Anakin Skywalker.</p>
    <p>Nel 33 ABY il pirata {nm('corsaro','Corsaro Cremisi')}, seguendo il segnale di una vecchia nave separatista, trovò in una capsula criogenica un soldato clone della Repubblica, {nm('kix','Kix')}, rimasto addormentato dai tempi delle Guerre dei Cloni; Kix entrò nel suo equipaggio.</p>

    <h2>Jakku</h2>
    <p>Su Jakku viveva {nm('rey','Rey')}, la bambina abbandonata anni prima, ormai cresciuta. Recuperava pezzi dai relitti delle navi della battaglia di Jakku e li vendeva al rigattiere Unkar Plutt per qualche razione. Viveva nella carcassa di un AT-AT, a cui aveva aggiunto un generatore, e intorno al 31 ABY si era costruita una slitta con il pezzo di una capsula di salvataggio. Imparò da sola a pilotare con un simulatore di volo recuperato; quando Plutt fu rapito da una banda di predoni in cerca di una mappa, fu lei a salvarlo, fingendosi una creatura del deserto con dei vecchi comunicatori.</p>

    <h2>Assaltatori e generali</h2>
    <p>Nel 33 ABY l'assaltatore {nm('finn','FN-2187')} fu messo a pulire i pavimenti della {nm('starkiller','base Starkiller')}, e dovette affrontare un'infestazione sul ponte nove. Quando scoprì che i lavori avevano sconvolto la vita di alcune creature alate del posto, le portò di nascosto in salvo su una luna di rifiuti. Il droide {nm('bb8','BB-8')}, che più tardi sarebbe diventato il compagno di Poe Dameron, intanto liberava droidi maltrattati.</p>
    <p>Lo stesso anno Kylo Ren e Armitage Hux precipitarono su un mondo dell'Orlo, sabotati da un sottoposto. Mentre Kylo era svenuto, Hux conquistò la fiducia dell'unica abitante, Bylsma, un'anziana di Alderaan, raccontandole storie della caduta dell'Impero; con la scusa di chiedere aiuto per il figlio della principessa Leia chiamò il Primo Ordine, e poi indicò il pianeta come bersaglio di prova per l'arma della base Starkiller. Nello Spazio Selvaggio Kylo trattò con i Benathy, che razziavano i mondi vicini; il loro re, Kristoff, lo insultò, e un guerriero del Primo Ordine lo uccise con le sue guardie. Nella battaglia comparve il dio dei Benathy, una bestia {nm('zillo','zillo')}, che inghiottì Kylo; lui ne uscì tagliandogli la gola dall'interno, e i Benathy si piegarono al Primo Ordine.</p>
''')

cap('nuova-resistenza', 'I ribelli rinascono', 'VIII',
 "La Repubblica non vuole vedere il pericolo, e i suoi migliori piloti cominciano a passare alla Resistenza di Leia. Fra loro c'è Poe Dameron, che porta con sé tutto il suo squadrone.",
 '33 ABY', 'D\'Qar, Taul, Takodana', 'TL#l-eta-della-resistenza-eroi-poe-dameron-303',
 [['Resistance', 'Resistance'], ['Poe Dameron', 'Poe_Dameron'], ['Amilyn Holdo', 'Amilyn_Holdo'], ['Star Wars Special: C-3PO', 'Star_Wars_Special:_C-3PO']],
 {'resistenza': ['Resistenza', 'L\'organizzazione militare privata fondata da Leia Organa contro il Primo Ordine.'],
  'poe': ['Poe Dameron', 'Pilota della Nuova Repubblica, figlio di Shara Bey e di Kes Dameron.'],
  'holdo': ['Amilyn Holdo', 'Vice ammiraglio, vecchia amica di Leia.'],
  'nunb': ['Nien Nunb', 'Pilota sullustano, veterano di Endor.'],
  'dqar': ['D\'Qar', 'Il pianeta della base principale della Resistenza.'],
  'snap': ['Snap Wexley', 'Pilota e ricognitore della Resistenza, figlio di Norra Wexley.'],
  'omr1': ['O-MR1', 'Droide protocollare del Primo Ordine.'],
  'ackbar': ['Ackbar', 'Ammiraglio mon calamari, eroe di Endor.'],
  'prana': ['re Prana', 'Collezionista di creature.'], 'jsquad': ['Squadriglia J', 'Un gruppo di allievi piloti della Resistenza.']},
 'd-qar', ['d-qar'],
 f'''
    <h2>Il pilota ribelle</h2>
    <p class="first">Nel {dt('33 ABY')} i rapporti dei servizi segreti mostravano chiaramente che il Primo Ordine si preparava alla guerra, e che la Repubblica non faceva nulla. La vice ammiraglio {nm('holdo','Amilyn Holdo')}, amica di Leia, e il pilota {nm('nunb','Nien Nunb')} si infiltrarono in una stazione della Repubblica per trovare le prove di quell'inerzia. Fuggirono su una nave rubata, inseguiti dallo Squadrone Rapier della Repubblica, guidato da un giovane pilota, {nm('poe','Poe Dameron')}, e lo seminarono in un campo di asteroidi.</p>
    <p>Poco dopo Poe e il suo squadrone risposero a una chiamata di soccorso di un mercantile e furono attaccati da caccia TIE del Primo Ordine. Disobbedendo agli ordini, Poe andò da solo in un sistema remoto a cercare il mercantile, e vi scoprì una flotta del Primo Ordine in crescita. La Repubblica non volle muoversi. Allora Poe passò alla {nm('resistenza','Resistenza')}: Leia stessa lo reclutò con tutto lo Squadrone Rapier, che si trasferì sull'incrociatore <i>Echo of Hope</i>. Nella sua prima azione, l'operazione Saber Strike, Poe catturò lo yacht <i>Hevurion Grace</i> per raccogliere informazioni sul suo proprietario, il senatore Erudo Ro-Kiintor, sospettato di collaborare con il Primo Ordine.</p>

    <h2>D'Qar</h2>
    <p>La base principale della Resistenza era su {nm('dqar','D\'Qar')}. Lì Leia, controvoglia, cominciò a dettare le sue memorie alla droide protocollare PZ-4CO, che aveva impiegato quarantaquattro giorni a convincerla. La Resistenza reclutava anche ragazzi: il pilota {nm('snap','Snap Wexley')} portò alla base l'orfano Mattis Banz, che a quattordici anni voleva diventare pilota e fu assegnato alla {nm('jsquad','Squadriglia J')} degli allievi.</p>
    <p>Il Primo Ordine catturò l'ammiraglio {nm('ackbar','Ackbar')}. Per trovarlo C-3PO viaggiava su una nave della Resistenza che precipitò sul pianeta Taul; sopravvissero solo alcuni droidi, fra cui un droide del Primo Ordine catturato, {nm('omr1','O-MR1')}, che sapeva dove fosse Ackbar. Lungo il cammino verso un segnale di soccorso i droidi morirono uno dopo l'altro; O-MR1 si sacrificò per far arrivare C-3PO al segnale e si sciolse sotto la pioggia acida, lasciando solo un braccio rosso. C-3PO lo montò al posto del suo, in suo onore. Grazie all'informazione, Ackbar fu salvato prima che il Primo Ordine potesse giustiziarlo.</p>
    <p>Han Solo, intanto, aveva accettato da un collezionista di creature, {nm('prana','re Prana')}, il trasporto di alcuni pericolosi rathtar, a bordo del suo grosso cargo, l'<i>Eravana</i>.</p>
''')

# ---------------------------------------------------------------- PARTE IX
cap('nuova-squadrone-nero', 'Lo Squadrone Nero', 'IX',
 "Leia affida a Poe Dameron una squadriglia scelta con una missione: trovare l'esploratore Lor San Tekka, che forse sa dove si nasconde Luke. Sulle loro tracce c'è un vecchio nemico, Terex, che ha ritrovato il suo posto nel Primo Ordine.",
 '34 ABY', 'Ovanis, Megalox, Kaddak, Spalex, Cato Neimoidia', 'TL#poe-dameron-vol-1-squadriglia-nera-304',
 [['Poe Dameron (comic series)', 'Poe_Dameron_(comic_series)'], ['Black Squadron', 'Black_Squadron'], ['Terex', 'Terex'], ['Oddy Muva', 'Oddy_Muva'], ['Lor San Tekka', 'Lor_San_Tekka']],
 {'nero': ['Squadrone Nero', 'La squadriglia scelta di Poe Dameron.'],
  'tekka': ['Lor San Tekka', 'Esploratore devoto alla Forza, vecchio amico di Leia e di Luke.'],
  'oddy': ['Oddy Muva', 'Tecnico dello Squadrone Nero.'],
  'terex': ['Terex', 'Ex assaltatore imperiale, capo della Banda Ranc, ora agente del Primo Ordine.'],
  'grakkus': ['Grakkus', 'Hutt collezionista di reliquie jedi, chiuso in prigione.'],
  'bb8': ['BB-8', 'Il droide astromeccanico di Poe.'],
  'malarus': ['Malarus', 'Comandante del Primo Ordine.'],
  'suralinda': ['Suralinda Javos', 'Ex giornalista, amica di Poe.'],
  'lulo': ['L\'ulo L\'ampar', 'Pilota duros, vecchio amico di Shara Bey e di Kes Dameron.'],
  'tico': ['Paige e Rose Tico', 'Sorelle di Hays Minor, entrate nella Resistenza.']},
 'kaddak', ['ovanis', 'megalox-beta', 'kaddak', 'abednedo', 'spalex', 'jaelen', 'cato-neimoidia', 'd-qar'],
 f'''
    <h2>La missione</h2>
    <p class="first">Nel {dt('34 ABY')} Leia incaricò Poe di formare lo {nm('nero','Squadrone Nero')} per trovare {nm('tekka','Lor San Tekka')}, l'esploratore che forse sapeva dove fosse finito Luke. Poe scelse quattro piloti, Snap Wexley, L'ulo L'ampar, Jessika Pava e Karé Kun, e un tecnico, {nm('oddy','Oddy Muva')}. Non sapeva che Oddy era costretto a fare la spia: {nm('terex','Terex')}, l'ex assaltatore diventato capo della Banda Ranc, era ora un agente del Primo Ordine e teneva come schiava la moglie di Oddy, Sowa Chuan.</p>
    <p>Grazie a un segnalatore che Oddy aveva nascosto sulla sua nave, Terex seguì Poe dovunque. Sul pianeta {pl('ovanis')} la comunità religiosa della Crèche rivelò a Poe che San Tekka era andato a trovare {nm('grakkus','Grakkus')} l'Hutt nella prigione di {pl('megalox-beta','Megalox')}. Lo squadrone entrò nella prigione, si fece strada fra i detenuti e liberò l'hutt in cambio di informazioni. Tornato su D'Qar, Poe capì con Leia che fra loro c'era un traditore.</p>

    <h2>Kaddak</h2>
    <p>Terex tese una trappola. Fingendo di lasciare il Primo Ordine per riprendersi la sua vecchia banda su {pl('kaddak')}, fece arrivare alla Resistenza, tramite un droide spia catturato, la notizia che il droide aveva informazioni sul Leader Supremo Snoke. Poe, {nm('bb8','BB-8')}, Oddy e C-3PO andarono a prenderlo e caddero nell'agguato; scaricarono nel droide la personalità del vecchio droide da combattimento di Snap, Mr. Bones, che fece strage dei Ranc. Oddy, che intanto aveva ritrovato la moglie a bordo della <i>Carrion Spike</i>, prese il controllo della nave e la fece sparare contro ogni nave senza segnale della Resistenza; poi fuggì con Sowa e gli altri prigionieri. L'ulo morì proteggendo una delle capsule.</p>
    <p>Un incrociatore del Primo Ordine distrusse le navi dei Ranc e la <i>Carrion Spike</i>, e Terex fu fatto prigioniero dal suo stesso comando. Poe convinse il comandante {nm('malarus','Malarus')} a lasciarlo andare, mentre lo Squadrone Nero, in orbita, minacciava di trasmettere lo scontro alla Repubblica. Phasma punì Terex facendogli impiantare un congegno cibernetico che lo costringeva a obbedire. Su D'Qar la Resistenza celebrò un funerale per L'ulo con una bara vuota; Poe lo paragonò a un Jedi, la cui memoria resta anche quando il corpo scompare.</p>

    <h2>Spalex</h2>
    <p>Per far cambiare idea alla Repubblica servivano prove. Leia chiamò {nm('suralinda','Suralinda Javos')}, una ex giornalista, che propose di filmare i crimini del Primo Ordine. Sul pianeta {pl('spalex')} Suralinda, Karé e Jessika videro gli assaltatori sterminare un villaggio per prendersi dei cristalli; aprirono il fuoco e furono catturate. Oddy, intanto, era stato preso da Terex insieme alla moglie su {pl('abednedo')}; Poe e Snap, attirati da false informazioni, finirono prigionieri sull'incrociatore di Malarus. Terex, vincendo per un momento il suo impianto, fece fuggire Oddy, e Oddy liberò Poe e Snap. Sopra Spalex rubò un caccia TIE e lo lanciò contro l'incrociatore, morendo per distruggerlo: aveva tradito la causa per amore, ma morì da pilota. I droni di Suralinda colpirono i soldati a terra, e lo squadrone tornò a casa.</p>

    <h2>La corsa per San Tekka</h2>
    <p>Poe scoprì che il Primo Ordine spediva esplosivi su {pl('jaelen')} nascosti fra le merci civili. Lor San Tekka fu arrestato su {pl('cato-neimoidia','Cato Neimoidia')} mentre cercava di rubare un manufatto dal palazzo del barone Paw Maccon. Grazie alle informazioni di Grakkus, C-3PO lo seppe; Leia creò un diversivo fingendo di voler depositare nel caveau una collezione di abiti di Naboo, e Poe, nascosto fra gli abiti, liberò San Tekka. Terex lo catturò di nuovo e, superando il suo impianto, offrì al Primo Ordine il prigioniero in cambio della libertà; poi lo abbandonò in una tuta spaziale nella Grande Nebulosa di Forveen, lasciando che Primo Ordine e Resistenza se lo contendessero. Lo trovò lo Squadrone Nero. Leia lo mise subito al lavoro: con la sua esperienza di esploratore, poteva aiutare a ritrovare Luke.</p>
    <p>Prima che la guerra ricominciasse, Snap e Karé si sposarono, e Leia celebrò le nozze. Le sorelle {nm('tico','Paige e Rose Tico')} lasciarono Hays Minor, che il Primo Ordine stava devastando con bombardieri modificati in cerca di minerali, e raggiunsero la Resistenza, dove furono assegnate al bombardiere <i>Cobalt Hammer</i>. Poco dopo seppero che il loro pianeta era stato distrutto, con tutti quelli che conoscevano. Furono tentate da una missione suicida di vendetta; Leia le aiutò a rinunciarvi.</p>
''')

cap('nuova-colossus', 'Le spie della Resistenza', 'IX',
 "Su una stazione di rifornimento in mezzo all'oceano, un giovane pilota della Repubblica fa la spia per Poe. Su Parnassos un'altra agente scopre il passato di Phasma. Leia raccoglie prove su prove, ma il Senato continua a non ascoltare.",
 '34 ABY', 'Castilon, Parnassos, D\'Qar', 'TL#resistance-312',
 [['Star Wars Resistance', 'Star_Wars_Resistance'], ['Kazuda Xiono', 'Kazuda_Xiono'], ['Colossus', 'Colossus'], ['Vi Moradi', 'Vi_Moradi'], ['Phasma (novel)', 'Phasma_(novel)']],
 {'kaz': ['Kazuda Xiono', 'Pilota della Repubblica, figlio di un senatore, diventato spia della Resistenza.'],
  'colossus': ['Colossus', 'Una grande stazione di rifornimento sull\'oceano del pianeta Castilon.'],
  'assi': ['Assi', 'I piloti scelti che difendevano il Colossus.'],
  'doza': ['Doza', 'Capitano del Colossus, ex imperiale.'],
  'torra': ['Torra Doza', 'La figlia del capitano, pilota degli Assi.'],
  'pyre': ['Pyre', 'Comandante del Primo Ordine.'],
  'synara': ['Synara San', 'Pirata infiltrata sul Colossus.'],
  'vi': ['Vi Moradi', 'Spia della Resistenza, nome in codice Starlight.'],
  'cardinal': ['Cardinal', 'Capitano del Primo Ordine, rivale di Phasma.'],
  'jsquad': ['Squadriglia J', 'Un gruppo di allievi piloti della Resistenza.']},
 'castilon', ['castilon', 'tehar', 'parnassos', 'd-qar', 'atterra', 'refnu'],
 f'''
    <h2>Il Colossus</h2>
    <p class="first">Nel {dt('34 ABY')} un pilota della Repubblica, {nm('kaz','Kazuda Xiono')}, portò a Poe le prove che il Primo Ordine preparava un attacco alla Repubblica. Poe lo reclutò come spia e lo mandò, con BB-8, sul {nm('colossus','Colossus')}, una grande stazione di rifornimento sull'oceano di {pl('castilon')}, con il compito di scoprire chi vi collaborasse con il Primo Ordine. Kaz si fece assumere come meccanico da una squadra di corse, il Team Fireball, guidata da Jarek Yeager, un veterano della ribellione.</p>
    <p>La stazione era protetta dagli {nm('assi','Assi')}, piloti scelti al servizio del capitano {nm('doza','Doza')}, un ex imperiale, e di sua figlia {nm('torra','Torra')}. Gli attacchi dei pirati di Kragan Gorr, aiutati da una loro infiltrata, {nm('synara','Synara San')}, si facevano sempre più audaci; dietro c'era anche Phasma, che voleva rendere la stazione bisognosa di protezione. In una ricognizione nelle Regioni Ignote Kaz e Poe trovarono la Stazione Theta Black, una base abbandonata dove il Primo Ordine estraeva un minerale per i blaster; Phasma la distrusse con tutte le prove, e Kaz si salvò per poco.</p>
    <p>Quando gli Assi non bastarono più, Doza accettò di incontrare il comandante {nm('pyre','Pyre')} e chiese la protezione del Primo Ordine per salvare la figlia. Il Primo Ordine organizzò con i pirati il rapimento di Torra per poi «salvarla», e Doza dovette accettare i soldati dell'Ordine sulla stazione. Fu l'inizio dell'occupazione. Kaz rubò un'asta dati da un assaltatore, travestendosi con la sua armatura: conteneva la mappa di un sistema con le navi del Primo Ordine in assetto di guerra. Il Colossus sarebbe stato un perfetto porto di rifornimento per la loro flotta.</p>

    <h2>Starlight</h2>
    <p>Leia aveva altre spie. {nm('vi','Vi Moradi')}, nome in codice Starlight, doveva scoprire chi comandava davvero il Primo Ordine. Su Parnassos incontrò Siv, che aveva conosciuto Phasma e le raccontò il suo passato; promise di tornare a prendere lei e la sua bambina. In un sistema vicino Vi fu catturata dal capitano {nm('cardinal','Cardinal')}, che diffidava di Phasma e la interrogò di nascosto. In cambio della libertà Vi gli raccontò tutta la storia di Phasma, compresa la verità sulla morte di Brendol Hux, il mentore di Cardinal.</p>
    <p>Cardinal stordì Vi e andò da Armitage Hux per denunciare Phasma. Hux gli rivelò di essere stato lui a ordinarle di uccidere il padre, e lo minacciò. Cardinal affrontò Phasma e fu gravemente ferito; Vi lo salvò, sperando di convincerlo a disertare, e i due fuggirono insieme.</p>

    <h2>Le prove non bastano</h2>
    <p>La Resistenza cercava anche alleati. Il bombardiere <i>Cobalt Hammer</i> salvò dai caccia del Primo Ordine una piccola nave di profughi di {pl('atterra')}, che chiesero aiuto per il loro movimento di ribellione, Bravo Rising; con altri equipaggi distrusse la base dei pirati del settore Cassander. Su D'Qar un droide della {nm('jsquad','Squadriglia J')} scoprì che il pilota Jo Jerjerrod, capo degli allievi, parlava con i genitori, che erano del Primo Ordine; Jo, fedele alla Resistenza, gli fece cancellare la memoria. Leia temeva che la parola dei suoi agenti non sarebbe mai bastata a convincere il Senato della Repubblica ad agire.</p>
''')

cap('nuova-vigilia', 'La vigilia', 'IX',
 "Lor San Tekka trova la mappa per raggiungere Luke, e Leia manda Poe a prenderla. Il Primo Ordine, che ha ormai finito la sua arma, si prepara a colpire. Su un asteroide minerario un giovane assaltatore si rifiuta per la prima volta di sparare.",
 '34 ABY', 'Vodran, Pillio, Atterra, Pressy\'s Tumble', 'TL#phasma-314',
 [['Battlefront II: Resurrection', 'Star_Wars_Battlefront_II'], ['Del Meeko', 'Del_Meeko'], ['Strike at Pressy\'s Tumble', 'Strike_at_Pressy%27s_Tumble'], ['J-Squadron', 'J-Squadron']],
 {'jsquad': ['Squadriglia J', 'Un gruppo di allievi piloti della Resistenza.'],
  'meeko': ['Del Meeko', 'Ex pilota della Squadra Inferno, marito di Iden Versio.'],
  'hask': ['Gideon Hask', 'Ex pilota della Squadra Inferno, ora agente del Primo Ordine.'],
  'iden': ['Iden Versio', 'Ex comandante della Squadra Inferno, passata alla ribellione dopo Endor.'],
  'finn': ['FN-2187', 'Assaltatore del Primo Ordine, rapito da bambino.'],
  'tekka': ['Lor San Tekka', 'Esploratore devoto alla Forza, vecchio amico di Leia e di Luke.']},
 'pressylla', ['vodran', 'atterra', 'refnu', 'pressylla', 'd-qar', 'jakku'],
 f'''
    <h2>Rifornimenti per Atterra</h2>
    <p class="first">Nel {dt('34 ABY')} la Resistenza cominciò ad aiutare apertamente i ribelli di {pl('atterra')}. Leia approvò cinque lanci di rifornimenti con i bombardieri; le sorelle Tico e altri membri della Resistenza allestirono una base provvisoria sul pianeta {pl('refnu')}, e il primo lancio riuscì. In ricognizione nel sistema di Atterra, Rose e Paige videro il Primo Ordine gettare nel mare acido i corpi dei prigionieri, dopo averli lasciati soffocare nello spazio.</p>
    <p>Per punire gli errori della {nm('jsquad','Squadriglia J')}, l'ammiraglio Ackbar mandò gli allievi a cercare rifornimenti su {pl('vodran')}. Lì Mattis Banz e Lorica Demaris furono catturati dal Primo Ordine; Jo Jerjerrod e il droide AG-90 finsero di passare dalla parte dei loro carcerieri. Jo, rimasto fedele alla Resistenza, non diede al comandante Wanten nessuna informazione vera e lavorò con il droide per liberare i compagni.</p>

    <h2>Il progetto Resurrection</h2>
    <p>{nm('meeko','Del Meeko')}, che con la moglie {nm('iden','Iden Versio')} aveva lasciato l'Impero dopo Endor, indagava su un progetto segreto del Primo Ordine. Fu catturato sul pianeta Pillio dalle forze di sicurezza al servizio dell'Ordine. Kylo Ren lo torturò entrando nella sua mente per sapere dove fosse Lor San Tekka. Poi Meeko si trovò davanti un vecchio compagno della Squadra Inferno, {nm('hask','Gideon Hask')}, ora agente del Primo Ordine; lo implorò di lasciare in pace Iden, e Hask lo giustiziò.</p>

    <h2>La mappa</h2>
    <p>{nm('tekka','Lor San Tekka')} fece sapere a Leia di aver trovato una mappa che portava a Luke. Leia mandò Poe a prenderla. Poe passò dal Colossus a recuperare BB-8, e prima di partire per Jakku accompagnò Kaz nel sistema di Dassal, dove trovarono i resti di planetoidi svuotati e un sole spento; un droide sonda del Primo Ordine li scoprì, e fuggirono a stento.</p>
    <h2>Pressy's Tumble</h2>
    <p>Intanto, sull'asteroide minerario di {pl('pressylla','Pressy\'s Tumble')}, Phasma mandò la squadra di {nm('finn','FN-2187')} a uccidere degli agenti della Repubblica che, diceva, sabotavano le miniere. I soldati trovarono invece minatori affamati e feriti, in sciopero. Phasma ordinò di ucciderli tutti. FN-2187 non riuscì a premere il grilletto.</p>
''')
