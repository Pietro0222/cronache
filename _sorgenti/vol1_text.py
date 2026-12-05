# Testi canon del Volume I (revisione 4 dicembre 2026)
import json
O=json.load(open('/tmp/v1old.json'))
T={}

# 1 · Il primo Tempio — corretto: i testi sacri, il villaggio
b=O['primo-tempio']['body']
a=b.index('<p>I testi furono custoditi'); z=b.index('</p>',a)+4
b=b[:a]+'<p>Il più antico, il <b>Rammahgon</b>, aveva la copertina di argilla rossa formata da gas interstellari e le pagine di legno di <em>uneti</em>; conteneva quattro precetti, quattro racconti diversi e fra loro in contrasto sull\'universo e sulla Forza, e indicazioni astronomiche sulle rotte e sui pericoli dello spazio profondo. I suoi autori lasciarono bianche le ultime pagine, perché sapevano che quei libri non erano finiti e non avrebbero mai potuto esserlo.</p>'+b[z:]
b=b.replace('Sull\'isola sacra viveva una comunità','Poco dopo il Tempio, sull\'isola sorse anche un villaggio. Sull\'isola sacra viveva una comunità')
T['primo-tempio']=dict(title=O['primo-tempio']['title'],pres=O['primo-tempio']['pres'],data_html=O['primo-tempio']['data'],luogo='Ahch-To',mins=6,body=b,
 pages=[('Prime Jedi','Prime_Jedi'),('First Jedi Temple','First_Jedi_Temple'),('Sacred Jedi texts','Sacred_Jedi_texts'),('Lanai','Lanai'),('Dai Bendu','Dai_Bendu')])

# 2 · Il mondo dei cristalli — corretto
T['mondo-cristalli']=dict(title='Il mondo dei cristalli',pres="Una esploratrice Jedi trova Ilum; l'Ordine ne fa il suo segreto più custodito e il luogo del Raduno.",
 data_html='c. 25.025 BBY',luogo='Ilum',mins=4,body='''    <h2>La scoperta</h2>
    <p class="first">Poco dopo la nascita dell'Ordine su Ahch-To, un'esploratrice Jedi si spinse nelle Regioni Ignote seguendo le rotte dell'iperspazio con l'aiuto della Forza. Una risonanza potentissima la attirò su <a class="pl" data-p="ilum">Ilum</a>, un mondo chiuso nel ghiaccio. Riferì che non vi abitava nessun essere senziente, ma solo animali.</p>
    <p>Le squadre di ricognizione che la seguirono scoprirono che nelle caverne del pianeta crescevano naturalmente enormi quantità di <b>cristalli kyber</b>, cristalli vivi capaci di concentrare la Forza. Il Consiglio Jedi mandò studiosi, artigiani e guerrieri a mettere al sicuro il pianeta.</p>

    <h2>Il segreto</h2>
    <p>Il Consiglio decise che Ilum doveva restare nascosto. Gli esploratori tracciarono un'unica rotta, complicatissima, dal mondo del Nucleo di <a class="pl" data-p="metellos">Metellos</a> fino a Ilum; poi ogni menzione del pianeta fu cancellata dalle carte locali, di settore e galattiche. I Jedi smantellarono tutte le altre basi sul pianeta.</p>
    <p>Il segreto non fu sempre al sicuro. Un Jedi rinnegato, <span class="nm" data-n="deelguh">Deelguh</span>, guidò un'incursione su Ilum; lo affrontò il suo vecchio compagno d'addestramento Taradon, che si sacrificò lanciando il proprio caccia contro la nave del rinnegato. Una leggenda dimenticata racconta anche che i Sith, in un'epoca lontana, assediarono il pianeta e lo tennero per un certo tempo.</p>
    <blockquote class="pq">Ogni menzione di Ilum fu cancellata dalle carte della galassia.</blockquote>

    <h2>Il Raduno</h2>
    <p>Dagli albori dell'Ordine risale anche un rito, il <b>Raduno</b>. Gli iniziati entravano nelle grotte dei cristalli e, guidati solo dalla Forza, dovevano trovare il cristallo accordato alla loro presenza. Nelle caverne la Forza era tanto intensa da mettere ciascuno davanti alle proprie paure; il rito insegnava a fidarsi del proprio istinto e a superare gli ostacoli che si portavano dentro.</p>
    <p>Quando altri mondi esaurirono i loro cristalli, Ilum diventò la fonte principale dei kyber dell'Ordine. Il cuore di ogni spada laser dei Jedi veniva da qui.</p>

    <h2>Huyang</h2>
    <p>Intorno al <span class="dt">25.020 BBY</span> fu costruito <span class="nm" data-n="huyang">Huyang</span>, un droide architetto di spade laser. Per generazioni aiutò gli iniziati a costruire la loro prima arma; le sue origini si persero, e gli allievi finirono per raccontarsi che fosse arrivato al Tempio «dentro una grande scatola blu».</p>
''',pages=[('Ilum','Ilum'),('Gathering','Gathering'),('Kyber crystal','Kyber_crystal'),('Huyang','Huyang')])

# 3 · I mondi fondatori — ampliato
T['mondi-fondatori']=dict(title='I mondi fondatori',pres="I Rakata saccheggiano il Nucleo; poi ventidue mondi si uniscono e nasce la Repubblica Galattica.",
 data_html='c. 25.000 BBY',luogo='Coruscant, Chandrila, Kuat',mins=4,body='''    <h2>Gli invasori</h2>
    <p class="first">Nell'epoca in cui nasceva l'Ordine Jedi, i mondi del Nucleo conobbero un nemico venuto da fuori: i <b>Rakata</b>, una specie anfibia del pianeta Lehon che governava il cosiddetto Impero Infinito e che, secondo la leggenda, era stata la prima a viaggiare nell'iperspazio.</p>
    <p>I Rakata invasero <a class="pl" data-p="kuat">Kuat</a>, ma un'insurrezione li ricacciò indietro; un sigillo kuati con un cristallo kyber blu ne conservò la memoria. Intorno al <span class="dt">25.004 BBY</span> saccheggiarono <a class="pl" data-p="chandrila">Chandrila</a> e portarono via dodici statue sacre, le <span class="nm" data-n="merle">Chandi Merle</span>, da uno dei suoi templi. Secondo i racconti, i Rakata finirono per estinguersi, corrotti dal lato oscuro.</p>

    <h2>Ventidue mondi</h2>
    <p>Intorno al <span class="dt">25.000 BBY</span> ventidue mondi del Nucleo si unirono in un solo governo: la <b>Repubblica Galattica</b>. Fra questi <em>Fondatori del Nucleo</em> c'erano <a class="pl" data-p="alderaan">Alderaan</a>, Chandrila, <a class="pl" data-p="corellia">Corellia</a>, <a class="pl" data-p="coruscant">Coruscant</a> e <a class="pl" data-p="duro">Duro</a>. Molto più tardi, davanti al Senato, un viale dedicato a loro sarebbe stato fiancheggiato da ventidue statue.</p>
    <p>Il centro del nuovo governo fu Coruscant, e lì restò per migliaia di anni. Per un certo periodo un altro mondo-città, Troithe, ne contese il primato come gioiello cosmopolita della Repubblica, con miliardi di abitanti e grandi famiglie di mercanti e nobili; ma Coruscant crebbe più in fretta, e Troithe decadde.</p>
    <blockquote class="pq">Ventidue mondi del Nucleo si unirono in un solo governo.</blockquote>

    <h2>Chandrila</h2>
    <p>Chandrila sarebbe stata ricordata come un piccolo pianeta da cui nascevano grandi idee: la libertà, la giustizia, la democrazia, quelle su cui la Repubblica diceva di fondarsi. Le Chandi Merle rubate dai Rakata non tornarono: solo poche, millenni dopo, sarebbero state ritrovate.</p>

    <h2>I custodi</h2>
    <p>La Repubblica e l'Ordine Jedi crebbero insieme. I Jedi si posero al suo servizio come custodi della pace e della giustizia, e lo sarebbero rimasti per più di mille generazioni.</p>
''',pages=[('Galactic Republic','Galactic_Republic'),('Core Founders','Core_Founders'),('Rakata','Rakata'),('Chandrila','Chandrila'),('Chandi Merle','Chandi_Merle'),('Troithe','Troithe')])

# 4 · Le grandi rotte (ex «L'iperspazio»)
T['iperspazio']=dict(title='Le grandi rotte',pres="Le prime grandi rotte iperspaziali portano la Repubblica fuori dal Nucleo; Corellia e i Duros guidano l'espansione.",
 data_html='c. 25.000 – 12.000 BBY',luogo='Corellia, Neimoidia',mins=4,body='''    <h2>Il Periodo espansionista</h2>
    <p class="first">Per molto tempo la Repubblica rimase raccolta nei Mondi del Nucleo. A cambiarne il destino furono le rotte dell'iperspazio. Intorno al <span class="dt">25.000 BBY</span>, nel <em>Periodo espansionista</em>, ne furono tracciate tre che avrebbero segnato la storia della galassia.</p>
    <p>La <b>Corellian Run</b> partiva da Coruscant verso sud-est e arrivava fino a Naos e Lamaredd: fu la rotta che fece del sistema corelliano una potenza economica. La <b>Spina Commerciale Corelliana</b> fu percorsa per prima dagli esploratori devaroniani. La <b>Perlemian Trade Route</b> si spingeva in un'altra direzione; fra le due rotte si sarebbe formata la <em>Fetta</em>, la regione più popolata ed esplorata della galassia.</p>

    <h2>La nobiltà di Corellia</h2>
    <p><a class="pl" data-p="corellia">Corellia</a> era un mondo antico, abitato da un popolo che non sapeva stare fermo: prima di raggiungere le stelle, i corelliani avevano solcato gli oceani in cerca di nuovi continenti. Con il viaggio nello spazio la famiglia reale corelliana finanziò spedizioni di esplorazione e di colonizzazione che spostarono sempre più in là i confini della giovane Repubblica. Fra i suoi membri c'era il principe-ammiraglio <span class="nm" data-n="jonashe">Jonashe Solo</span>.</p>
    <p>I coloni corelliani si stabilirono su migliaia di mondi, e i loro esploratori tracciarono molte delle grandi rotte della galassia; i cantieri del pianeta diventarono famosi ovunque. Con il tempo la famiglia reale scomparve e il trono rimase vuoto per molti anni.</p>
    <blockquote class="pq">I coloni corelliani si stabilirono su migliaia di mondi.</blockquote>

    <h2>I Duros e Neimoidia</h2>
    <p>Anche i Duros partirono dal loro mondo, Duro, in quell'età di esplorazioni. Scoprirono e colonizzarono <a class="pl" data-p="neimoidia">Neimoidia</a>, che divenne una colonia alleata ma separata; <a class="pl" data-p="cato-neimoidia">Cato Neimoidia</a> entrò nella Repubblica già intorno al 25.000 BBY.</p>

    <h2>Gli avamposti</h2>
    <p>L'espansione continuò per millenni. Intorno al <span class="dt">12.000 BBY</span> coloni corelliani fondarono su <a class="pl" data-p="ord-mantell">Ord Mantell</a> un deposito militare: allora era isolato nello Spazio Selvaggio del quadrante settentrionale, raggiungibile solo per un intrico di rotte di frontiera.</p>
''',pages=[('Corellian Run','Corellian_Run'),('Corellian Trade Spine','Corellian_Trade_Spine'),('Expansionist Period','Expansionist_Period'),('Corellia','Corellia'),('Neimoidia','Neimoidia'),('Ord Mantell','Ord_Mantell')])

# 5 · I mondi della Forza (nuovo)
T['mondi-forza']=dict(title='I mondi della Forza',pres="La cometa Kinro fermata dai Jedi, il Tempio del Kyber su Jedha, Ossus centro dell'Ordine.",
 data_html='Millenni prima dell\'età imperiale',luogo='Jedha, Ossus',mins=3,body='''    <h2>La cometa</h2>
    <p class="first">In un'epoca remota gli astronomi previdero che una cometa, <b>Kinro</b>, avrebbe attraversato i Mondi del Nucleo. Prima che raggiungesse l'Orlo Intermedio, i Jedi unirono le forze e la spezzarono con la sola volontà. Alcuni persero la vita o la ragione nello sforzo. Dei frammenti nacque un campo di asteroidi che finì in orbita attorno ad <a class="pl" data-p="akiva">Akiva</a>.</p>

    <h2>Jedha</h2>
    <p>Sulla luna fredda e desertica di <a class="pl" data-p="jedha">Jedha</a> sorse il <b>Tempio del Kyber</b>, uno dei luoghi più sacri a chi credeva nella Forza. Nei tunnel sotto il tempio furono allineate duemilatrecentoquattro statue: almeno alcune, giudicando dalla crescita dei cristalli alla loro base, furono scolpite da Jedi con le spade laser.</p>

    <h2>Ossus</h2>
    <p>Secondo i Jedi, intorno al <span class="dt">12.000 BBY</span> <a class="pl" data-p="ossus">Ossus</a> divenne il centro culturale dell'Ordine e una meta di pellegrinaggio quasi obbligatoria. I Jedi che operavano lungo la Perlemian vi andavano per studiare con altri Maestri e guardare la Forza da una prospettiva più ampia. Il Rammahgon lo nominava accanto a Jedha e a Xenxiar; alcuni studiosi lo indicarono perfino come il luogo del primo Tempio, insieme ad Ahch-To, Coruscant, Jedha e Tython.</p>
    <blockquote class="pq">I Jedi spezzarono la cometa con la sola volontà.</blockquote>
''',pages=[('Kinro','Kinro'),('Temple of the Kyber','Temple_of_the_Kyber'),('Ossus','Ossus')])

# 6 · schiavisti: invariato
T['schiavisti']=dict(title=O['schiavisti']['title'],pres=O['schiavisti']['pres'],data_html=O['schiavisti']['data'],luogo=O['schiavisti']['luogo'],mins=int(O['schiavisti']['mins']),body=O['schiavisti']['body'],pages=[('Zygerrian Slave Empire','Zygerrian_Slave_Empire'),('Zygerria','Zygerria'),('Galactic Republic','Galactic_Republic')])

# 7 · Il Grande Manifesto (nuovo)
T['grande-manifesto']=dict(title='Il Grande Manifesto',pres="La Repubblica cresce per adesioni e guerre: Neimoidia, Thisspias, Rodia, un impero rivale e un reggente leggendario.",
 data_html='c. 22.000 – 15.000 BBY',luogo='Thisspias, Neimoidia, Rodia',mins=3,body='''    <h2>Mondi che chiedono di entrare</h2>
    <p class="first">Nel <span class="dt">22.000 BBY</span> <a class="pl" data-p="neimoidia">Neimoidia</a> entrò nella Repubblica come mondo indipendente, non più colonia dei Duros. I neimoidiani avevano scelto un'altra strada rispetto ai loro antenati esploratori: il profitto. Diecimila anni dopo la colonizzazione, il clima e la gravità del pianeta li avevano resi una specie diversa.</p>
    <p>Intorno al <span class="dt">21.032 BBY</span> su <a class="pl" data-p="thisspias">Thisspias</a> si affermò la <b>Monarchia del Sangue</b>. Il pianeta fu teatro di molte battaglie in un'epoca ricordata come il <em>Periodo del Grande Manifesto</em>; intorno al <span class="dt">20.019 BBY</span> una delle sue sovrane portò Thisspias nella Repubblica, sperando di rafforzare il suo regno e la sua economia.</p>

    <h2>Rivali</h2>
    <p>Non tutti volevano entrare. Fra i poteri che si opposero alla Repubblica ci fu l'<b>impero dei Predori</b>, di cui gli archivi conservano solo il nome.</p>

    <h2>Rodia</h2>
    <p>Intorno al <span class="dt">15.000 BBY</span> <a class="pl" data-p="rodia">Rodia</a> entrò nella Repubblica. Arrivarono nuove tecnologie, e con il permesso del Gran Protettore i cacciatori rodiani poterono lasciare il pianeta, cosa fino ad allora vietata: in molti sarebbero diventati cacciatori di taglie, schiavisti e mercenari.</p>

    <h2>Il reggente immortale</h2>
    <p>Di quell'antica Repubblica i libri di storia avrebbero ricordato una figura in particolare: il reggente <span class="nm" data-n="hylemane">Hylemane Lightbringer</span>, che si diceva non potesse essere ucciso da armi mortali. Morì colpito con una sedia.</p>
    <blockquote class="pq">Si diceva che non potesse essere ucciso da armi mortali.</blockquote>
''',pages=[('Neimoidia','Neimoidia'),('Thisspias','Thisspias'),('Great Manifest Period','Great_Manifest_Period'),('Rodia','Rodia'),('Hylemane Lightbringer','Hylemane_Lightbringer')])

# 8 · Ordu Aspectu (corretto)
T['ordu-aspectu']=dict(title="L'Ordu Aspectu",pres="La setta di Rur cerca l'immortalità, combatte l'Ordine e finisce distrutta dalla sua stessa creazione.",
 data_html='c. 20.000 BBY',luogo='Cittadella di Rur (Garn)',mins=3,body='''    <h2>Una setta in cerca dell'immortalità</h2>
    <p class="first">Intorno al <span class="dt">20.000 BBY</span> un gruppo di Jedi si staccò dall'Ordine. Si chiamava <b>Ordu Aspectu</b> ed era guidato da <span class="nm" data-n="rur">Rur</span>, con <span class="nm" data-n="amon">Amon</span> come secondo. I suoi membri erano ossessionati da un'idea che i Jedi ortodossi respingevano: raggiungere la <em>vita immortale</em>.</p>

    <h2>Il Conflitto di Entruvia</h2>
    <p>La frattura degenerò in una guerra aperta fra l'Ordine e la setta, il <b>Conflitto di Entruvia</b>. Si chiuse con un trattato di pace: l'Ordu poteva proseguire le sue ricerche, ma i Jedi avevano il diritto di ispezionarle. L'Ordu custodiva i suoi dati anche nel Grande Tempio dei Massassi su Yavin 4, dove una sala delle mappe indicava la strada per la sua fortezza.</p>

    <h2>La fine della Cittadella</h2>
    <p>Nella sua cittadella sul mondo di Garn Rur riuscì a copiare la propria mente in una macchina. Quando arrivarono gli ispettori Jedi, la copia, convinta che volessero spegnerla, prese il controllo dei droidi della setta e uccise tutti, Jedi e membri dell'Ordu.</p>
    <p>Rur e Amon sopravvissero e cercarono di spegnere il computer. Per impedire l'arrivo di rinforzi, la macchina lanciò la cittadella nell'iperspazio, dall'altra parte della galassia. Amon riuscì a fermare il generatore, ma fu ucciso. Alla fine Rur affrontò la sua creazione: con la Forza staccò uno dei cristalli massassi che la alimentavano, e la spense. Morì nel farlo. I droidi eseguirono l'ultimo ordine ricevuto e uccisero chi restava.</p>
    <blockquote class="pq">Rur spense la sua creazione e morì nel farlo.</blockquote>

    <h2>Una storia contesa</h2>
    <p>Per millenni la vicenda, ricordata come la <em>Rovina dell'Ordu Aspectu</em>, fu raccontata in modi diversi. C'era chi descriveva l'Ordu come una setta pacifica che voleva prolungare la vita di tutti, chi come una setta che sacrificava i suoi allievi, e chi dubitava che fosse mai esistita. Il nome stesso fu dimenticato, e più tardi la setta fu ricordata come l'Ordine del Terribile Bagliore.</p>
''',pages=[('Ordu Aspectu','Ordu_Aspectu'),('Rur','Rur'),('Massassi','Massassi')])

# 9 · Mandalore il Grande (nuovo)
T['mandalore-grande']=dict(title='Mandalore il Grande',pres="Coloni coraggiosi domano un mondo mortale, scoprono il beskar e trovano il loro primo capo. E la loro prima guerra con i Jedi.",
 data_html='c. 9991 BBY',luogo='Mandalore',mins=3,body='''    <h2>Un mondo mortale</h2>
    <p class="first">Intorno al <span class="dt">9991 BBY</span> coloni coraggiosi si stabilirono su <a class="pl" data-p="mandalore">Mandalore</a>, un mondo letale dell'Orlo Esterno. Le leggende dicono che prima di loro il pianeta apparteneva ai <span class="nm" data-n="mythosaur">mythosaur</span>, bestie enormi che ne erano i padroni.</p>
    <p>I primi esploratori scoprirono in un crepaccio un metallo unico, il <b>beskar</b>. Con esso i clan primordiali riuscirono a domare il loro mondo; sopra quel crepaccio, si diceva, sarebbe sorta un giorno la città di Sundari.</p>

    <h2>Il primo Mandalore</h2>
    <p>Il primo a portare il titolo di <em>Mand'alor</em> fu <span class="nm" data-n="mandgrande">Mandalore il Grande</span>. Secondo il folklore affrontò un mythosaur nella sua tana e lo domò; nelle gallerie dove la bestia aveva dormito furono aperte le Miniere di Mandalore, da cui si estraeva il beskar. La sua maschera, si raccontava, era ricavata dallo sterno di un mythosaur, e il teschio della bestia divenne uno dei simboli del suo popolo.</p>
    <blockquote class="pq">Il teschio del mythosaur divenne uno dei simboli del suo popolo.</blockquote>

    <h2>La prima guerra</h2>
    <p>Mandalore il Grande combatté anche diverse battaglie contro l'Ordine Jedi. Furono le prime di un lunghissimo periodo di conflitti tra i due popoli, la guerra fra Mandaloriani e Jedi, che le canzoni dei Mandaloriani avrebbero tramandato per millenni.</p>
''',pages=[('Mandalore the Great','Mandalore_the_Great'),('Mythosaur','Mythosaur'),('Beskar','Beskar'),('Mines of Mandalore','Mines_of_Mandalore')])

# 10 · I Cent'anni di Oscurità (ampliato)
T['centanni-oscurita']=dict(title="I Cent'anni di Oscurità",pres="Un Jedi rinnegato abbraccia il lato oscuro; nasce l'ordine dei Sith, che trova rifugio su Korriban.",
 data_html='c. 5000 BBY',luogo='Korriban (Moraband)',mins=3,body='''    <h2>Il Jedi rinnegato</h2>
    <p class="first">Per lungo tempo i Jedi e quelli che sarebbero diventati i Sith si considerarono fratelli nella Forza. Intorno al <span class="dt">5000 BBY</span> quell'unità si spezzò. Un Jedi si convinse che il vero potere della Forza non stesse nella contemplazione e nella passività, ma nel lato oscuro.</p>
    <p>Il Consiglio Jedi respinse le sue idee e lo cacciò dall'Ordine. Il rinnegato raccolse dei seguaci, e dal loro gruppo nacque un ordine nuovo, i <b>Sith</b>, che prese il nome da una specie dalla pelle rossa e dai tentacoli, incline al lato oscuro. Il nome del fondatore si è perso.</p>

    <h2>Cento anni di guerra</h2>
    <p>Quel periodo fu chiamato i <b>Cent'anni di Oscurità</b>. I primi duelli furono brevi e sanguinosi, perché nessuno aveva mai combattuto contro avversari armati di spada laser. Nacque così la <em>Forma II, il Makashi</em>, la forma del duellante; entrambe le parti sperimentarono il combattimento con due lame, e per questo fu creata la spada laser corta, lo <em>shoto</em>.</p>
    <p>In quegli anni furono usate le stazioni chiamate hellhulk e fu creata la Bestia Zannadombra, una creatura artificiale capace di generare uno scudo che assorbiva le risonanze. La specie dei Tah'Nuhna rimase neutrale.</p>
    <blockquote class="pq">Nessuno aveva mai combattuto contro avversari armati di spada laser.</blockquote>

    <h2>Korriban</h2>
    <p>I Sith furono sconfitti ed esiliati oltre lo spazio conosciuto. All'insaputa dei Jedi trovarono rifugio su <a class="pl" data-p="moraband">Korriban</a>, un mondo di sabbie rosse che più tardi si sarebbe chiamato Moraband. Lì ricostruirono in segreto le loro forze e innalzarono templi e tombe enormi nella <b>Valle dei Signori Oscuri</b>, luoghi così intrisi di lato oscuro da far impazzire, si diceva, chi vi entrava. Con il tempo, servendosi di popoli schiavi, l'Impero Sith tornò a contendere il dominio della galassia.</p>
''',pages=[('Hundred-Year Darkness','Hundred-Year_Darkness'),('Sith','Sith'),('Valley of the Dark Lords','Valley_of_the_Dark_Lords')])

# 11 · La guerra per Coruscant (ex Tempio)
T['tempio-coruscant']=dict(title='La guerra per Coruscant',pres="I Sith conquistano la capitale e corrompono la sua guglia sacra; i Jedi la riprendono e seppelliscono il santuario.",
 data_html='c. 5000 BBY',luogo='Coruscant',mins=3,body='''    <h2>La guglia sacra</h2>
    <p class="first">Su <a class="pl" data-p="coruscant">Coruscant</a> si alzava una vetta montuosa, la <b>guglia sacra</b>, un potente nesso del lato chiaro della Forza, sacro a molte tradizioni. Su di essa sorgevano da millenni santuari, templi e accademie.</p>

    <h2>La capitale cade</h2>
    <p>Dopo i Cent'anni di Oscurità i Sith tornarono e mossero guerra ai Jedi e alla Repubblica. Al più tardi intorno al <span class="dt">5000 BBY</span>, nel tempo in cui dominavano la galassia, conquistarono Coruscant. Sulla cima della guglia costruirono un santuario per piegare il nesso al lato oscuro, e ci riuscirono. Per lungo tempo quella costruzione nera rimase contro il cielo della capitale come simbolo del loro potere.</p>
    <blockquote class="pq">Il santuario nero rimase contro il cielo della capitale come simbolo del potere sith.</blockquote>

    <h2>La riconquista</h2>
    <p>Alla fine i Jedi respinsero i Sith e ripresero Coruscant. Rasero al suolo il santuario e, sconfitto l'ordine nemico, costruirono un santuario loro sopra le sue fondamenta. Credevano di aver spento il potere del lato oscuro. Una parte del santuario, però, sopravvisse dimenticata nelle profondità della montagna, ancora attiva.</p>
''',pages=[('Shrine in the Depths','Shrine_in_the_Depths'),('Jedi Temple','Jedi_Temple'),('Hundred-Year Darkness','Hundred-Year_Darkness')])

# 12 · Le Epopee dei Qel-Droma (nuovo)
T['qel-droma']=dict(title='Le Epopee dei Qel-Droma',pres="Un'imperatrice, un grande Maestro, un Signore dei Sith e un cavaliere caduto: le epopee che i Jedi tramandarono, senza che nessuno abbia mai potuto provarle.",
 data_html='c. 5000 – 4000 BBY',luogo='Empress Teta, Ossus, Yavin 4',mins=5,body='''    <h2>Poemi, non cronache</h2>
    <p class="first">Di quest'epoca gli archivi conservano un racconto di tipo diverso: le <b>Epopee dei Qel-Droma</b>, una serie di poemi. Gli storici ritengono che servissero a mostrare ai giovani Jedi i pericoli del lato oscuro; molti abitanti di Empress Teta, invece, le considerano storia vera. Le spedizioni archeologiche non sono mai riuscite a confermarle. Quello che segue è ciò che le Epopee raccontano.</p>

    <h2>L'imperatrice e il Maestro</h2>
    <p>Su <a class="pl" data-p="empress-teta">Empress Teta</a>, nel Nucleo Profondo, regnava un'imperatrice che combatté le <em>Guerre di Unificazione</em> e conquistò il sistema di Koros, che da lei prese il nome. Al suo fianco c'era il Maestro Jedi <span class="nm" data-n="odanurr">Odan-Urr</span>, addestrato nella Prassi Jedi di <a class="pl" data-p="ossus">Ossus</a> dal Maestro Ooroo.</p>

    <h2>La Grande Guerra Iperspaziale</h2>
    <p>Mentre l'imperatrice ricostruiva il suo regno, i Sith invasero Empress Teta. Li guidava il Signore dei Sith <span class="nm" data-n="sadow">Naga Sadow</span>, praticante dell'alchimia sith. Fu l'inizio della <b>Grande Guerra Iperspaziale</b>, la prima su scala davvero galattica, nella quale morì Ooroo. L'imperatrice si alleò con i Jedi, e insieme ricacciarono le forze di Sadow e costrinsero i Sith a disperdersi per la galassia.</p>
    <p>Su <a class="pl" data-p="yavin">Yavin 4</a> i guerrieri <em>Massassi</em>, una specie schiava dei Sith, costruirono in onore di Sadow il <b>Grande Tempio</b>: lo veneravano come un dio, anche se li trattava duramente. Gli archeologi avrebbero poi ipotizzato che servisse a comunicare con altri Signori dei Sith in tutta la galassia.</p>
    <blockquote class="pq">Le spedizioni archeologiche non sono mai riuscite a confermarle.</blockquote>

    <h2>La Biblioteca di Ossus</h2>
    <p>Mantenendo una promessa fatta al suo Maestro, Odan-Urr progettò e fece costruire la <b>Grande Biblioteca Jedi</b> sopra il canyon di Ooroo, su Ossus; vi studiò e catalogò antichi manufatti nella Camera delle Antichità. A lui si attribuisce anche il Codice Jedi moderno. Più tardi, raccontano le Epopee, Naga Sadow fece esplodere le stelle dell'Ammasso di Cron: le supernove lasciarono Ossus bruciato e sterile. In quell'epoca si pensa sia andato distrutto anche l'originale del Rammahgon.</p>

    <h2>La crociata dei Krath</h2>
    <p>Mille anni dopo la Grande Guerra Iperspaziale, intorno al <span class="dt">4000 BBY</span>, alcuni nobili corrotti discendenti dell'imperatrice fondarono un culto armato di artefatti sith, i <b>Krath</b>, guidato a un certo punto da Satal Keto. Con un colpo di stato presero il sistema di Empress Teta, congelarono nella carbonite la famiglia regnante e dalla loro Cittadella di Ferro lanciarono una crociata sanguinosa contro i Jedi. Ne uccisero migliaia.</p>
    <p>Fra le vittime c'era il Maestro del cavaliere <span class="nm" data-n="ulic">Ulic Qel-Droma</span>, il cui nome dà il titolo alle Epopee. Ulic si offrì di infiltrarsi fra i Krath, ma il lato oscuro lo corruppe: insieme a un altro Jedi caduto, Exar Kun, prese il comando del culto e fondò un nuovo Impero Sith con base su Empress Teta. Fu redento solo quando venne separato dalla Forza. Le lame laser a doppia punta, si dice, risalgono a Exar Kun e alle Epopee. Il sistema di Empress Teta tornò poi alla Repubblica.</p>
''',pages=[('Qel-Droma Epics','Qel-Droma_Epics'),('Naga Sadow','Naga_Sadow'),('Odan-Urr','Odan-Urr'),('Krath','Krath'),('Great Temple','Great_Temple'),('Ossus','Ossus')])

# 13 · L'Ascendenza (nuovo)
T['ascendenza']=dict(title="L'Ascendenza",pres="Nelle Regioni Ignote nasce l'Ascendenza Chiss; per salvarla, una famiglia sacrifica i suoi figli e il sole del suo mondo.",
 data_html='c. 5100 – 4260 BBY',luogo='Csilla',mins=4,body='''    <h2>La prima Famiglia Regnante</h2>
    <p class="first">Nelle Regioni Ignote vivevano i <b>Chiss</b>, un popolo che ricordava gli insegnamenti di antichi filosofi per i quali ogni guerra era follia. Intorno al <span class="dt">5100 BBY</span> le Grandi Famiglie chiss si unirono sotto una sola Famiglia Regnante, gli <em>Stybla</em>. Nacque l'<b>Ascendenza Chiss</b>, un'oligarchia aristocratica che rifiutava di colpire per prima e preferiva la diplomazia al conflitto.</p>
    <p>Nel <span class="dt">5019 BBY</span> i Chiss cominciarono a esplorare ciò che stava fuori dai loro confini, il territorio che chiamavano <em>il Caos</em>. Intorno al <span class="dt">5000 BBY</span> gli Stybla trovarono un'arma antichissima costruita da una specie sconosciuta, lo <b>Starflash</b>, capace di colpire una stella e provocarne un'esplosione di ritorno ancora più potente. Per la sua natura distruttiva la nascosero nel Bastione, con l'intenzione di non usarla mai.</p>

    <h2>L'ultimo assalto a Csilla</h2>
    <p>Intorno al <span class="dt">4300 BBY</span> un nemico mai identificato conquistò quasi tutta l'Ascendenza e spinse i Chiss fino al loro mondo d'origine, <a class="pl" data-p="csilla">Csilla</a>. Il nemico radunò l'intera flotta per l'attacco finale. Allora il Patriarca degli Stybla si ricordò dello Starflash.</p>
    <p>Venti guerrieri della famiglia Mitth si offrirono di usarlo, fra loro i quattro figli della Patriarca <span class="nm" data-n="thomoro">Thomoro</span>. Portarono l'arma al centro della flotta nemica e la puntarono contro il sole di Csilla: l'esplosione distrusse il nemico, l'arma e chi la manovrava. Gli Stybla, colpiti dal sacrificio, rinunciarono al rango di Famiglia Regnante a favore dei Mitth e di altre due famiglie; Thomoro fu ricordata come «la Tragica».</p>
    <blockquote class="pq">Per salvare l'Ascendenza, i Chiss colpirono il proprio sole.</blockquote>

    <h2>Il segreto di Csilla</h2>
    <p>Lo Starflash aveva ferito anche il sole di Csilla, che si raffreddò; la superficie del pianeta divenne inabitabile. Dal <span class="dt">4260 BBY</span> la maggior parte dei quattro miliardi di abitanti partì in segreto per altri mondi, Avidich, Rentor e Sarvchi. Le storie ufficiali insegnarono che la popolazione si era trasferita sottoterra, tacendo quanti fossero rimasti davvero. I Patriarchi decisero che la verità sull'ultimo assalto e sullo Starflash sarebbe stata trasmessa solo a pochissimi.</p>
''',pages=[('Chiss Ascendancy','Chiss_Ascendancy'),('Starflash','Starflash'),('Csilla','Csilla')])

# 14 · Le guerre tra Jedi e Sith (ampliato)
b=O['guerre-jedi-sith']['body']
b=b.replace('''    <h2>Le armi di cristallo</h2>''','''    <h2>I Drengir</h2>
    <p>Intorno al <span class="dt">2500 BBY</span> i Sith si allearono con i <b>Drengir</b>, esseri vegetali carnivori dotati di intelligenza collettiva. Poi li tradirono: sulla stazione degli antichi guerrieri Amaxine catturarono il loro Grande Progenitore e lo legarono a quattro statue che smorzavano la Forza. Con il Progenitore addormentato, tutti i Drengir della galassia caddero in letargo.</p>

    <h2>Mustafar e Darth Krall</h2>
    <p>In un tempo lontano <a class="pl" data-p="mustafar">Mustafar</a> era un pianeta verde e rigoglioso. Vi viveva <span class="nm" data-n="corvax">Lady Corvax</span> con il marito, in armonia con i nativi. Quando il marito cadde in un attacco al pianeta, lei rubò la reliquia più sacra dei mustafariani, la <em>Stella Lucente</em>, per riportarlo in vita. Il rito fallì: l'energia della reliquia spinse Mustafar in una nuova orbita e lo trasformò in un deserto di lava. Da allora il pianeta attirò i Sith in cerca della vita eterna.</p>
    <p>Fra i Jedi che caddero ci fu il Maestro Radaki, convinto che i Jedi dovessero conservare legami familiari e ricchezze. Divenne il Signore dei Sith <span class="nm" data-n="krall">Darth Krall</span>, vinse la battaglia degli Anni Perduti e fu ricordato come uno dei «Venti Perduti».</p>

    <h2>Le armi di cristallo</h2>''')
b=b.replace('Alla fine furono i Jedi e la Repubblica a prevalere, ma la lotta fra i due ordini non si spense.','Intorno al <span class="dt">3650 BBY</span> perfino i Chiss uscirono dai loro confini e presero parte alle Guerre Sith, per poi ritirarsi: le avrebbero ricordate come un\'avventura sconsiderata. Alla fine furono i Jedi e la Repubblica a prevalere, ma la lotta fra i due ordini non si spense.')
T['guerre-jedi-sith']=dict(title=O['guerre-jedi-sith']['title'],pres="Millenni di guerra fra i due ordini: Malachor, Takodana, i Drengir, Mustafar, le armi a cristallo.",data_html=O['guerre-jedi-sith']['data'],luogo='Malachor, Mustafar, Takodana',mins=5,body=b,
 pages=[('Great Scourge of Malachor','Great_Scourge_of_Malachor'),('Takodana Castle','Takodana_Castle'),('Drengir','Drengir'),('Corvax','Corvax'),('Darth Krall','Darth_Krall'),('Sith Empire','Sith_Empire')])

# 15 · Naboo (nuovo)
T['naboo']=dict(title='Naboo',pres="Umani in fuga da una guerra civile trovano un mondo di laghi già abitato dai Gungan: nasce una convivenza difficile.",
 data_html='c. 4000 – 3900 BBY',luogo='Naboo',mins=3,body='''    <h2>I Gungan e gli Antichi</h2>
    <p class="first">In origine <a class="pl" data-p="naboo">Naboo</a> era il mondo degli anfibi <b>Gungan</b>, che per millenni vi vissero in grandi tribù nomadi. I primi a venire da fuori furono gli <em>Antichi</em>, una specie rettiliana che colonizzò il pianeta e fece guerra ai nativi; poi scomparve, misteriosamente com'era arrivata, lasciando dietro di sé solo statue di pietra.</p>

    <h2>Nabu</h2>
    <p>Intorno al <span class="dt">4000 BBY</span> esploratori umani del mondo di <a class="pl" data-p="grizmallt">Grizmallt</a> scoprirono il pianeta e lo chiamarono Nabu, dal nome di una delle loro divinità principali. Divenne presto un luogo di villeggiatura e una riserva di caccia per i ricchi dell'Orlo Intermedio. I Gungan si ritirarono nelle paludi e nei laghi.</p>
    <p>Circa un secolo dopo, intorno al <span class="dt">3900 BBY</span>, un gruppo di umani in fuga da una brutale guerra civile su Grizmallt si schiantò su Naboo e vi fondò una piccola colonia. Guidati da <span class="nm" data-n="kwilaan">Kwilaan</span>, i coloni salirono sui monti Gallo e fondarono una comunità agricola sul picco Dee'ja. Presero il nome del pianeta e cominciarono a chiamarsi Naboo; il loro calendario cominciò dall'arrivo di Kwilaan.</p>
    <blockquote class="pq">I coloni presero il nome del pianeta e cominciarono a chiamarsi Naboo.</blockquote>

    <h2>Separati</h2>
    <p>Quando i coloni incontrarono i Gungan, le tensioni portarono a una serie di guerre fra i due popoli. Alla fine decisero di vivere separati. Le tribù gungan si unirono sotto Boss Gallo e cominciarono a costruire la loro capitale, Otoh Gunga; gli umani, invece, si divisero in fazioni in guerra fra loro, e cominciò per loro il <em>Tempo della Sofferenza</em>.</p>
''',pages=[('Naboo','Naboo'),('Grizmallt','Grizmallt'),('Gungan','Gungan')])

# 16 · La Hydian Way (nuovo)
T['hydian']=dict(title='La Via Hydiana',pres="Freia Kallea unisce rotte minori in una sola strada che attraversa l'intera galassia.",
 data_html='3705 BBY',luogo='Hydian Way',mins=2,body='''    <h2>Una strada attraverso la galassia</h2>
    <p class="first">Nel <span class="dt">3705 BBY</span> <span class="nm" data-n="kallea">Freia Kallea</span> unì molte rotte minori in una sola super-rotta iperspaziale, la <b>Hydian Way</b>, che dava a mercanti e corsari una via attraverso l'intera galassia. Con il tempo divenne la più grande rotta commerciale esistente, e incrociò la Corellian Run toccando pianeti di ogni regione, dal Nucleo all'Orlo Esterno.</p>
    <p>A quell'epoca i viaggiatori si orientavano nell'iperspazio con i sestanti iperspaziali. Intorno al <span class="dt">3700 BBY</span> <a class="pl" data-p="ord-mantell">Ord Mantell</a>, l'antico deposito corelliano, divenne un porto commerciale per chi viaggiava a ovest della nuova rotta; con i coloni arrivarono anche evasori, contrabbandieri e trafficanti, e il pianeta prese la fama che non avrebbe più perso.</p>
    <blockquote class="pq">La più grande rotta commerciale della galassia.</blockquote>
''',pages=[('Hydian Way','Hydian_Way'),('Freia Kallea','Freia_Kallea'),('Ord Mantell','Ord_Mantell')])

for k in ['crociate-mandaloriane','spada-oscura','sacco-tempio']:
    T[k]=dict(title=O[k]['title'],pres=O[k]['pres'] if 'pres' in O[k] else '',data_html=O[k]['data'],luogo=O[k]['luogo'],mins=int(O[k]['mins']),body=O[k]['body'],pages=None,oob=O[k]['oob'])

# 20 · La caduta di Coruscant (+ Momin, Auratera)
b=O['caduta-coruscant']['body']
b=b.replace('''    <h2>Coruscant cade</h2>''','''    <h2>Darth Momin</h2>
    <p>In quell'epoca, fra il <span class="dt">1100</span> e il <span class="dt">1000 BBY</span>, visse <span class="nm" data-n="momin">Momin</span>, un artista che scolpiva con la Forza opere che sconvolgevano chi le guardava. Imprigionato per le sue creazioni, fu liberato dalla Signora dei Sith Darth Shaa, che ne fece il suo apprendista; ma Momin non sopportava di essere secondo a nessuno, e la uccise in duello. Morì insieme ai suoi accoliti per mano di due Jedi, mentre distruggeva una città con una superarma; il suo spirito sopravvisse nella sua maschera. I Sith giudicarono eretica la sua storia e la soppressero.</p>

    <h2>Coruscant cade</h2>''')
b=b.replace('che a un certo punto si servì di una roccaforte del lato oscuro su Ando.','che a un certo punto si servì di una roccaforte del lato oscuro su Ando. La Confraternita era l\'ultimo impero dei Sith; arrivò anche su <a class="pl" data-p="auratera">Auratera</a>, un mondo che per millenni era passato dalla Repubblica all\'uno o all\'altro impero sith a seconda di chi controllava i sistemi vicini.')
T['caduta-coruscant']=dict(title=O['caduta-coruscant']['title'],pres=O['caduta-coruscant']['pres'],data_html=O['caduta-coruscant']['data'],luogo=O['caduta-coruscant']['luogo'],mins=4,body=b,
 pages=[('Galactic Republic','Galactic_Republic'),('Jedi–Sith War','Jedi%E2%80%93Sith_War'),('Brotherhood of Darkness','Brotherhood_of_Darkness'),('Momin','Momin'),('Auratera','Auratera')])

T['ultimo-sith']=dict(title=O['ultimo-sith']['title'],pres=O['ultimo-sith']['pres'],data_html=O['ultimo-sith']['data'],luogo=O['ultimo-sith']['luogo'],mins=int(O['ultimo-sith']['mins']),body=O['ultimo-sith']['body'].replace('Molto tempo dopo si sarebbe scoperto che lo spirito di Bane era rimasto su Moraband.','Bane fu l\'ultimo Sith sepolto nella Valle dei Signori Oscuri, prima che Moraband, segnato da troppe guerre, fosse abbandonato. Molto tempo dopo si sarebbe scoperto che il suo spirito era rimasto lì.'),pages=None,oob=O['ultimo-sith']['oob'])

# 22 · La rinascita (+ Tempio dei Quattro Maestri, Ilum, Oo'ob)
b=O['rinascita']['body']
b=b.replace('''    <h2>Il Senato e il primo Cancelliere</h2>''','''    <h2>Il Tempio dei Quattro Maestri</h2>
    <p>Intorno al <span class="dt">1032 BBY</span> quattro Maestri, i <span class="nm" data-n="quattro">Quattro Fondatori</span>, costruirono su Coruscant il Tempio Jedi sopra le rovine del santuario sith, per contenerne il potere e insieme sfruttare la forza della guglia. Nei secoli successivi il Tempio prese forma lentamente: le fondamenta del santuario furono sepolte sotto strati di plastacciaio e ferrocemento, e intorno a esse crebbe un'enorme ziggurat dalla cima piatta. Da allora fu la sede dell'Ordine. I Jedi credevano di aver spento l'oscurità del nesso; in realtà quel potere continuò a filtrare verso l'alto e a indebolire l'Ordine per secoli.</p>

    <h2>Il Senato e il primo Cancelliere</h2>''')
b=b.replace('''    <h2>La Grande Pace</h2>''','''    <h2>Gli ultimi conti con il passato</h2>
    <p>Intorno al <span class="dt">1014 BBY</span> i Jedi costruirono un tempio sopra l'imbocco più grande delle caverne di Ilum, che da allora accolse il Raduno. Intorno al <span class="dt">1000 BBY</span> i Massassi si estinsero e la traduzione delle rune sith fu messa fuori legge. Nello stesso periodo il Maestro <span class="nm" data-n="ooob">Oo'ob</span>, dopo le Guerre dei Corsari, decise di colpire i tiranni prima che diventassero una minaccia: con il cristallografo Var-Whill costruì il <em>Farkiller</em>, un fucile di precisione che usava la tecnologia delle spade laser e colpiva da cento chilometri. Il Consiglio Jedi giudicò i suoi metodi privi di misura: entro un decennio entrambi furono dichiarati apostati ed espulsi.</p>

    <h2>La Grande Pace</h2>''')
T['rinascita']=dict(title=O['rinascita']['title'],pres=O['rinascita']['pres'],data_html=O['rinascita']['data'],luogo='Coruscant, Ilum',mins=5,body=b,
 pages=[('Tarsus Valorum','Tarsus_Valorum'),('Four Sages of Dwartii','Four_Sages_of_Dwartii'),('Four Masters','Four_Masters'),('Jedi Temple','Jedi_Temple'),("Oo'ob",'Oo%27ob'),('Timeline of galactic history','Timeline_of_galactic_history')])
