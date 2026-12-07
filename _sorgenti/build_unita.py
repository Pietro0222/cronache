# Storia unica: canon + Legends senza ripetizioni (4 dicembre 2026)
import re,json
exec(open('/home/claude/build/gen.py').read())
exec(open('/home/claude/build/vol1_text.py').read())
exec(open('/home/claude/build/vol1_legends.py').read())
exec(open('/home/claude/build/vol1_kotor.py').read())
P='/home/claude/cronache/index.html'
s=open('/home/claude/build/index.pre-unita.html').read()

def bounds(sl):
    a=s.index(f'<section class="view" id="v-{sl}"'); b=s.index('</section>',a)+len('</section>'); return a,b
def sec_edit(sl,fn):
    global s
    a,b=bounds(sl); s=s[:a]+fn(s[a:b])+s[b:]
def rep_in(sl,old,new):
    def f(x):
        assert x.count(old)==1,(sl,old[:60],x.count(old)); return x.replace(old,new)
    sec_edit(sl,f)
def after_p(sl,anchor,html):
    def f(x):
        assert x.count(anchor)==1,(sl,anchor[:60],x.count(anchor))
        i=x.index(anchor); j=x.index('</p>',i)+4
        return x[:j]+'\n'+html+x[j:]
    sec_edit(sl,f)
def before(sl,anchor,html):
    def f(x):
        assert x.count(anchor)==1,(sl,anchor[:60]); i=x.index(anchor); return x[:i]+html+'\n    '+x[i:]
    sec_edit(sl,f)
LP=lambda t:f'    <p class="lgonly lgp">{t}</p>'
LI=lambda t:f'<span class="lgonly lgi">{t}</span>'
NM=lambda k,t:f'<span class="nm" data-n="{k}">{t}</span>'
PLK=lambda k,t:f'<a class="pl" data-p="{k}">{t}</a>'
LGSRC={}
def lgsrc(sl,pages): LGSRC.setdefault(sl,[]).extend(pages)

# ---------- PROLOGO ----------
after_p('forza-mondi','Su alcuni di quei mondi comparve la vita.',LP(f"Gli astronomi avrebbero calcolato che la galassia si era formata circa <span class=\"dt\">13 miliardi di anni</span> prima della Battaglia di Yavin, da una nube immensa di polvere e gas che, collassando, si era appiattita in un disco largo circa centomila anni luce. Il sistema di {PLK('yavin','Yavin')}, per esempio, era nato più di <span class=\"dt\">7,5 miliardi</span> di anni fa."))
lgsrc('forza-mondi',[('Galaxy','Galaxy/Legends')])
def f(x):
    a=x.index('    <h2>La galassia</h2>'); b=x.index('    <h2>La prima vita</h2>'); x=x[:a]+x[b:]
    x=x.replace('<h2>La prima vita</h2>\n    <p>','<h2>La prima vita</h2>\n    <p class="first">',1)
    x=x.replace('Miliardi di anni di stelle e pianeti, la prima vita, e le prime civiltà della galassia: tutte scomparse prima che qualcuno ne scrivesse la storia.','La prima vita e le prime civiltà della galassia: tutte scomparse prima che qualcuno ne scrivesse la storia.')
    x=re.sub(r'c\. 13 miliardi – 100\.000 BBY','c. 5 miliardi – 100.000 BBY',x)
    return x
sec_edit('origini',f)
def f(x):
    a=x.index('<p>Su un punto le fonti concordano'); b=x.index('</p>',a)+4
    p=x[a:b]; k=p.index('Un antico popolo umano')
    x=x[:a]+'<p>Il ricordo di Notron come patria dell\'umanità durò a lungo. '+p[k:].replace(': per loro Notron era la patria dell\'umanità.','.')+x[b:]
    return x.replace('<h2>La città</h2>','<h2>La patria</h2>')
sec_edit('notron',f)
# split primi-viaggiatori -> via-stelle
a,b=bounds('primi-viaggiatori'); sec=s[a:b]
i=sec.index('    <h2>La via dei purrgil</h2>'); j=sec.index('    <div class="oob">')
moved=sec[i:j]; sec=sec[:i]+sec[j:]
sec=sec.replace('Un popolo venuto da un\'altra galassia, le prime città, e l\'invenzione che aprì le stelle a tutti: l\'iperguida.','Un popolo venuto da un\'altra galassia e le prime città dei mondi abitati.')
sec=re.sub(r'c\. 100\.000 – 27\.000 BBY','c. 100.000 – 57.000 BBY',sec)
sec=sec.replace('<dd>4 minuti</dd>','<dd>2 minuti</dd>')
s=s[:a]+sec+s[b:]
moved=moved.replace('<h2>La via dei purrgil</h2>\n    <p>','<h2>La via dei purrgil</h2>\n    <p class="first">',1)
moved=moved.replace('Fra le stelle viaggiavano creature enormi',LI("L'iperguida dei Rakata dipendeva dalla Forza e restava un loro segreto. ")+'Fra le stelle viaggiavano creature enormi')
moved=moved.replace("dopo aver sviluppato da soli l'iperguida.","dopo aver sviluppato da soli l'iperguida."+LI(" Era un congegno rudimentale e instabile, il <em>tumbledrive</em>, che compiva salti di durata e lunghezza imprevedibili; con un congegno simile i Gossam avrebbero raggiunto Felucia."))
via=chap('via-stelle','Prologo · Capitolo 3','La via delle stelle',"Studiando i purrgil, un'antica specie apre a tutti la via delle stelle; i primi popoli partono alla scoperta della galassia.",'c. 30.000 – 27.000 BBY','Devaron, Felucia, Empress Teta',2,moved.rstrip()+'\n',[],[('Purrgil','Purrgil'),('Hyperdrive','Hyperdrive'),('Devaronian','Devaronian'),('Gossam','Gossam')],'',lg=False,era='#9fb7d6')
lgsrc('via-stelle',[('Tumble drive','Tumble_drive')])
a,b=bounds('impero-infinito'); s=s[:b]+via+s[b:]
# primi-voli: drop duplicated tumbledrive sentence
rep_in('primi-voli','Gli umani non erano soli. Le fonti Legends precisano che la prima iperguida dei Devaroniani e dei <span class="nm" data-n="gossam">Gossam</span> era un congegno rudimentale e instabile, il <em>tumbledrive</em>, che compiva salti di durata e lunghezza imprevedibili: fu con quello che i Gossam raggiunsero <a class="pl" data-p="felucia">Felucia</a>. ','Gli umani non erano soli. ')

# Essential Atlas (2009): passi aggiunti al Prologo
after_p('primi-voli','la nave <em>Kuat Explorer</em> colonizzò','    <p>Su Koros Major i coloni scoprirono che un viaggiatore poteva essere congelato nella <b>carbonite</b> per tutta la durata di un viaggio fra le stelle. Fu la fine dell\'età delle navi generazionali. I grandi giacimenti di carbonite fecero di Koros un mondo ricchissimo e una delle roccaforti della Gilda Mineraria, appena nata.</p>')
rep_in('primi-voli','In un piccolo tratto del Nucleo, il <span class="nm" data-n="tetraedro"><em>Tetraedro</em></span>, la colonizzazione fu tanto intensa da farne la culla della civiltà galattica.','In un piccolo tratto del Nucleo la colonizzazione fu così fitta da farne la culla della civiltà galattica: il <span class="nm" data-n="tetraedro"><em>Tetraedro</em></span>, come lo chiamò un fisico iperspaziale duros, che vedeva in Coruscant, Alderaan, Corellia e il Ginn Jump i quattro vertici di una piramide perfetta.')
rep_in('primi-voli','Le lingue di Coruscant e dei suoi vicini','Più lontano, gli esploratori dei mondi ricchi fondavano piccoli imperi coloniali, che di solito si sfaldavano nel giro di poche generazioni: Balmorra e Commenor si dichiararono indipendenti da Humbarine, Byblos e Loronar ruppero con Corellia. Le lingue di Coruscant e dei suoi vicini')
rep_in('primi-voli','sarebbero rimasti vicini e divisi.','sarebbero rimasti vicini e divisi; le prime rotte stabili, come la <b>Linea Principale di Koros</b> fra Koros e Coruscant, sarebbero state aperte solo alla vigilia della Repubblica.')
rep_in('primi-voli','<a href="https://starwars.fandom.com/wiki/Sleeper_ship" target="_blank" rel="noopener">Sleeper ship</a>','<a href="https://starwars.fandom.com/wiki/Sleeper_ship" target="_blank" rel="noopener">Sleeper ship</a>, <a href="https://starwars.fandom.com/wiki/Koros_Trunk_Line" target="_blank" rel="noopener">Koros Trunk Line</a>, <a href="https://starwars.fandom.com/wiki/Tetrahedron" target="_blank" rel="noopener">Tetrahedron</a>, <a href="https://starwars.fandom.com/wiki/Carbonite/Legends" target="_blank" rel="noopener">Carbonite</a>')

# Essential Atlas (2009), pagine 20-35: altri passi del Prologo
rep_in('origini','avevano lasciato piramidi indistruttibili su mondi come <span class="nm" data-n="aargau">Aargau</span>.','avevano lasciato piramidi indistruttibili su mondi come <span class="nm" data-n="aargau">Aargau</span>, dove la Piramide dell\'Alba, di una plastica iridescente quasi impossibile da scalfire, avrebbe ispirato l\'architettura del pianeta.')
rep_in('architetti','e le anomalie iperspaziali a ovest del Nucleo.','e le anomalie iperspaziali a ovest del Nucleo; secondo un\'altra ipotesi quelle anomalie sono ciò che resta di una barricata eretta nella guerra fra gli Architetti e i Rakata.')
rep_in('notron','Notron restò agli umani, e da allora fu la loro casa.','Notron restò agli umani, e da allora fu la loro casa. I capi delle tredici nazioni furono sepolti in cripte di ghiaccio, vicino al polo sud del pianeta.')
rep_in('primi-voli','e la nave <em>Kuat Explorer</em> colonizzò <a class="pl" data-p="alsakan">Alsakan</a>.','e la nave <em>Kuat Explorer</em> colonizzò <a class="pl" data-p="alsakan">Alsakan</a>. Su Axum, si racconta, i coloni trovarono trentacinquemila guerrieri d\'ottone, immobili in pose di dolore e di terrore: secondo la leggenda erano un antico esercito trasformato dalla magia.')
rep_in('primi-voli','Era cominciata la vera colonizzazione della galassia.</p>','Era cominciata la vera colonizzazione della galassia.</p>\n    <p>Per orientarsi servivano i <b>fari iperspaziali</b>. Uno dei primi lo fece costruire intorno al <span class="dt">25.100 BBY</span> Borte Belgoth, lungo quella che sarebbe diventata la Perlemian: un satellite scolpito con i volti di un Columi, di un cacodemone e di un molator di Alderaan.</p>')
rep_in('xim','su Raxus, Argai e Amarin sorsero i suoi palazzi.','su Raxus, Argai e Amarin sorsero i suoi palazzi. Su <a class="pl" data-p="desevro">Desevro</a> una sua statua di metallo e pietra, alta forse cento metri, nascondeva camere del tesoro piene di trappole; un terremoto la abbatté negli ultimi anni del suo regno. Nel cratere di un vulcano spento, a Nuswatta, i suoi Giardini Proibiti potevano essere visti soltanto dalla corte: chiunque altro li scorgesse veniva messo a morte.')
def _f(x):
    j=x.index('<h2>Le guerre con gli Hutt</h2>')+len('<h2>Le guerre con gli Hutt</h2>')
    return x[:j]+'\n    <p>Anche Varl, il mondo degli Hutt, era stato conquistato dai Rakata; ma quando l\'Impero Infinito cominciò a declinare, signori della guerra come Ardustagg l\'Assoluto guidarono le rivolte che li cacciarono, e si presero le loro navi e le loro armi. Con quelle Voromuzz il Tenebroso e i suoi successori portarono il dominio hutt su più di cento sistemi.</p>\n    <p>Gli Hutt erano partiti da Varl, il loro mondo, come guerrieri: colonizzavano i pianeti adatti e riducevano in schiavitù ogni specie che incontravano, alcune fino a farle estinguere. Quando incontrarono Xim, videro in lui soprattutto uno schiavo di gran pregio.</p>'+x[j:]
sec_edit('xim',_f)
def _f(x):
    i=x.index('<b>Trattato di Vontor</b>'); j=x.index('</p>',i)
    return x[:j]+' Xim morì prigioniero, nelle segrete di un palazzo hutt su Varl.'+x[j:]
sec_edit('xim',_f)
for _sl in ['origini','notron','primi-voli','xim']:
    def _f(x):
        i=x.index('(CC BY-SA 3.0).</p>')
        return x[:i]+', <a href="https://starwars.fandom.com/wiki/Twenty_Wonders_of_the_Galaxy" target="_blank" rel="noopener">Twenty Wonders of the Galaxy</a>; The Essential Atlas (2009) '+x[i:]
    sec_edit(_sl,_f)

# ---------- VOLUME I ----------
# remove all old lgb blocks in canon chapters
s=re.sub(r'\n    <div class="lgb lgonly">.*?\n    </div>\n','\n',s,flags=re.S)
# primo-tempio: Je'daii
a,b=bounds('primo-tempio'); sec=s[a:b]
i=sec.index('</p>',sec.index('<p class="first"'))+4
sec=sec[:i]+'\n'+LP(f"Gli archivi di {PLK('tython','Tython')} conservavano una memoria ancora più antica. Intorno al <span class=\"dt\">36.453 BBY</span> misteriose astronavi, i <em>Tho Yor</em>, raccolsero esseri sensibili alla Forza da tutta la galassia e li portarono su Tython, nel Nucleo Profondo. Lì nacquero i <b>Je'daii</b>, che non servivano né la luce né l'oscurità ma l'equilibrio fra le due, simboleggiate dalle lune del pianeta, Ashla e Bogan. Millenni dopo le <b>Guerre della Forza</b> spaccarono l'ordine; fra quelli che scelsero la luce c'erano gli antenati dei Jedi. Per l'Ordine nascente contò molto anche Phateem, dove le Sale della Conoscenza custodivano la più grande raccolta di manufatti intrisi di Forza; quasi tutti, più tardi, sarebbero finiti su Ossus, Coruscant, Dantooine, Ilum e Kamparas.")+sec[i:]
s=s[:a]+sec+s[b:]
lgsrc('primo-tempio',[("Je'daii Order",'Je%27daii_Order')])
# mondi-fondatori
rep_in('mondi-fondatori','i <b>Rakata</b>, una specie anfibia del pianeta Lehon che governava il cosiddetto Impero Infinito e che, secondo la leggenda, era stata la prima a viaggiare nell\'iperspazio.',
 '<span class="nolg">i <b>Rakata</b>, una specie anfibia del pianeta Lehon che governava il cosiddetto Impero Infinito e che, secondo la leggenda, era stata la prima a viaggiare nell\'iperspazio.</span>'+LI("i <b>Rakata</b>. Il loro Impero Infinito era crollato, ma bande di predoni rakata continuavano a colpire i mondi che avevano dominato."))
after_p('mondi-fondatori','ventidue mondi del Nucleo si unirono',LP("A rendere possibile l'unione era stata un'invenzione: alcuni scienziati corelliani erano riusciti a riprodurre l'iperguida dei Rakata senza bisogno della Forza. Con un mezzo finalmente affidabile per viaggiare fra le stelle, i mondi del Nucleo poterono governarsi insieme."))
after_p('mondi-fondatori','La Repubblica e l\'Ordine Jedi crebbero insieme.',LP(f"Fu il Maestro {NM('haune','Haune Tiar')} a legare l'Ordine alla Repubblica. I primi esploratori lo avevano incontrato su {PLK('ossus','Ossus')}, dove allora i Jedi avevano la loro sede; tornato con loro nel Nucleo, dopo alcune settimane di consultazioni ottenne che i Jedi si impegnassero a servire la Repubblica."))
lgsrc('mondi-fondatori',[('Expansionist Period','Expansionist_Period/Legends'),('Galactic Republic','Galactic_Republic/Legends')])
# iperspazio
rep_in('iperspazio',"si spingeva in un'altra direzione;","si spingeva in un'altra direzione"+LI(", fino a Ossus e all'Ammasso di Tion")+";")
rep_in('iperspazio',"Anche i Duros partirono dal loro mondo, Duro, in quell'età di esplorazioni.","Anche i Duros partirono dal loro mondo, Duro, in quell'età di esplorazioni."+LI(f" La regina {NM('rana','Rana Mas Trehalt')} autorizzò un'ondata di colonie; il gruppo che raggiunse Neimoidia era guidato da Chla C'cHaan."))
lgsrc('iperspazio',[('Rana Mas Trehalt','Rana_Mas_Trehalt'),('Perlemian Trade Route','Perlemian_Trade_Route/Legends')])
# grande-manifesto
after_p('grande-manifesto','sperando di rafforzare il suo regno',LP("Furono secoli di crescita. La Repubblica si allargò nella Fetta e fondò la Regione d'Espansione; il limite di cinquanta sistemi per settore, fissato agli inizi, veniva ignorato, e i nuovi settori diventavano quasi ingovernabili. Verso ovest fu aperta la rotta di Metellos, e per regolare i trasporti di tutta la galassia nacque l'<b>Ufficio Navi e Servizi</b>. Coloni e grandi compagnie di Alsakan si spinsero nella futura Regione d'Espansione; le gilde industriali, quasi tutte corelliane o legate alle colonie neimoidiane dei Duros, spogliarono intere regioni lungo la Corellian Run, tanto che i coloni dell'Orlo Interno ripiegarono verso la Perlemian. Da quella migrazione nacque il «rigonfiamento» che il confine dell'Orlo Interno conserva ancora.")+'\n'+LP("Fuori dalla Repubblica i mondi cambiavano per conto loro: su Kamino cominciarono a sciogliersi i ghiacci, su Neona un mutamento del clima sommerse il pianeta e ne estinse i nativi. Intorno al <span class=\"dt\">18.780 BBY</span> crollò la Guglia di Shawken, una torre così alta da toccare l'orbita."))
lgsrc('grande-manifesto',[('Great Manifest Period','Great_Manifest_Period/Legends'),('Bureau of Ships and Services','Bureau_of_Ships_and_Services')])
# mandalore-grande
rep_in('mandalore-grande','coloni coraggiosi si stabilirono','coloni coraggiosi'+LI(f", i Taung cacciati da {PLK('coruscant','Notron')},")+' si stabilirono')
rep_in('mandalore-grande','fu <span class="nm" data-n="mandgrande">Mandalore il Grande</span>.','fu <span class="nm" data-n="mandgrande">Mandalore il Grande</span>'+LI(", chiamato anche Mandalore il Primo: era stato lui a guidare i Taung fino al nuovo mondo, che da lui prese il nome")+'.')
def f(x):
    i=x.index('<h2>La prima guerra</h2>'); j=x.index('</p>',i)+4
    return x
sec_edit('mandalore-grande',f)
after_p('crociate-mandaloriane','gli ubduriani',LP("Gli archivi ricordano molte di quelle imprese: lo sterminio dei Fenelar, la devastazione di Tlön e, nel <span class=\"dt\">5451 BBY</span>, l'assalto alle colonie della Repubblica nella Furia di Pathandr, seguito dalle Incursioni di Nakat."))
lgsrc('mandalore-grande',[('Taung','Taung'),('Mandalore the First','Mandalore_the_First/Legends'),('Manderon Period','Manderon_Period')])
# centanni-oscurita
after_p('centanni-oscurita',"rimase neutrale.",LP(f"A guidare i rinnegati in battaglia c'era {NM('ajunta','Ajunta Pall')}. Avevano scoperto che il lato oscuro poteva piegare la vita stessa, e la Jedi oscura Sorzus Syn creò per loro bestie sempre più terribili, fino ai Leviatani, che risucchiavano l'essenza vitale dei nemici. I Jedi costruirono una prigione segreta, il Prisma, nota soltanto al Consiglio. L'ultima resistenza dei rinnegati fu su {PLK('corbos','Corbos')}, e le loro lotte interne fecero il resto."))
after_p('centanni-oscurita',"I Sith furono sconfitti ed esiliati",LP("Gli esiliati erano stati disarmati, privati degli strumenti di navigazione e caricati su galeoni senza armi. Su Korriban trovarono la specie sith e il suo re, Hakagram Graush, che li accolse, colpito dai loro poteri. Fu la sua rovina: la sua Mano dell'Ombra lo tradì, e Ajunta Pall lo decapitò con la Forza. I Sith presero gli esiliati per dei e li fecero loro signori; Ajunta Pall fu il primo <b>Signore Oscuro dei Sith</b>. Con l'alchimia esiliati e nativi si mescolarono fino a diventare un solo popolo, e il loro impero pose la capitale sul mondo ghiacciato di "+PLK('ziost','Ziost')+"."))
lgsrc('centanni-oscurita',[('Hundred-Year Darkness','Hundred-Year_Darkness/Legends'),('Ajunta Pall','Ajunta_Pall'),('Hakagram Graush','Hakagram_Graush')])
# qel-droma
before('qel-droma','<p>Mentre l\'imperatrice ricostruiva il suo regno',LP(f"Tutto era cominciato per caso. Due giovani esploratori iperspaziali, i fratelli {NM('daragon','Gav e Jori Daragon')}, pieni di debiti, saltarono nell'iperspazio a caso e atterrarono su {PLK('moraband','Korriban')} mentre si celebravano i funerali del Signore Oscuro Marka Ragnos. Due pretendenti si contendevano il trono, Naga Sadow e Ludo Kressh. Kressh voleva i fratelli morti come spie; Sadow, che sognava nuovi mondi da conquistare, ne organizzò la fuga, fece credere che li avessero liberati agenti della Repubblica e con quella paura si fece nominare Signore Oscuro. Poi sconfisse Kressh e seguì il segnale nascosto sulla nave di Jori fino alla Repubblica.").strip())
after_p('qel-droma','Mentre l\'imperatrice ricostruiva il suo regno',LP("Jori aveva avvertito l'imperatrice, ma pochi su Coruscant le avevano creduto. Dalla sua sfera di meditazione presso la stella gigante Primus Goluud, Sadow guidava le flotte con la meditazione di battaglia, e le sue truppe arrivarono fino alla sala del Senato. Fu Gav, che Sadow aveva iniziato alla stregoneria, a spezzare l'incantesimo: pentito, aprì il fuoco sulla sfera e ruppe la concentrazione del suo maestro. La Repubblica portò poi la guerra fino a Korriban, e il Cancelliere Pultimo ordinò di cancellare ogni traccia dei Sith: i centri del loro potere furono distrutti, i loro manufatti bruciati, i templi di Korriban sepolti sotto le macerie. Un Signore dei Sith, però, sfuggì con pochi seguaci verso le Regioni Ignote."))
def f(x):
    i=x.index('<h2>La crociata dei Krath</h2>')+len('<h2>La crociata dei Krath</h2>')
    return x[:i]+'\n'+LP(f"Per quasi mille anni la galassia conobbe una pace relativa. Intorno al <span class=\"dt\">4400 BBY</span> un giovane Jedi, {NM('nadd','Freedon Nadd')}, cominciò a cadere nel lato oscuro; si fece re di {PLK('onderon','Onderon')} e vi lasciò un'influenza sith che, secoli dopo, i Jedi dovettero ancora combattere. Fu dai suoi seguaci che il sapere sith arrivò ai nobili di Empress Teta.")+x[i:]
sec_edit('qel-droma',f)
after_p('qel-droma','Fu redento solo quando',LP(f"Prima della redenzione, la loro guerra aveva toccato mezza galassia. Ulic sconfisse in duello su Kuar il capo dei Mandaloriani, Mandalore l'Indomito, e ne ottenne la fedeltà. Intorno al <span class=\"dt\">3996 BBY</span> i Sith attaccarono la Repubblica fino a Coruscant, poi assaltarono {PLK('ossus','Ossus')} per impadronirsi dei suoi manufatti Jedi. Lì furono fermati: Ulic fu catturato, e Kun, ritiratosi su {PLK('yavin','Yavin 4')}, fu sconfitto dai Jedi. Mandalore l'Indomito morì sulla luna di Dxun, e la sua maschera passò a un nuovo capo."))
lgsrc('qel-droma',[('Great Hyperspace War','Great_Hyperspace_War/Legends'),('Gav Daragon','Gav_Daragon'),('Freedon Nadd','Freedon_Nadd'),('Great Sith War','Great_Sith_War/Legends')])
# hydian
after_p('hydian','unì molte rotte minori',LP(f"Prima di riuscirci aveva cercato per anni una rotta che attraversasse l'intera galassia. Aveva collegato la Diramazione di Celanon, a {PLK('serenno','Serenno')}, con la Pista Morelliana, a Telos IV, e la sua nave esploratrice, la <em>Hope</em>, era rimasta in avaria ed era precipitata sul remoto pianeta Nuvar."))
lgsrc('hydian',[('Freia Kallea','Freia_Kallea/Legends')])
# caduta-coruscant
after_p('caduta-coruscant','roccaforte del lato oscuro',LP(f"La Confraternita era opera del Signore Oscuro {NM('kaan','Skere Kaan')}, che aveva riunito i Sith dispersi sotto una regola nuova: ogni membro era un Signore Oscuro. A guidare l'Esercito della Luce era il Jedi Lord Hoth. La Confraternita riprese Korriban e vi aprì una nuova accademia; altre scuole sorsero su Ryloth, Umbara, Nar Shaddaa, Dathomir e Iridonia. Nel <span class=\"dt\">1004 BBY</span> la guerra cominciò sul serio: respinti a Dromund Kaas e su Malrev IV, i Sith travolsero Kashyyyk, inseguirono i Jedi fino a Trandosha e ne sterminarono gli ultimi nella città di Hsskhor, poi colpirono Phaseera, Harpori, Ambria, Taanab, Bespin e Sullust, finché Lord Hoth accettò lo scontro decisivo su Ruusan."))
lgsrc('caduta-coruscant',[('Brotherhood of Darkness','Brotherhood_of_Darkness/Legends'),('Skere Kaan','Skere_Kaan')])
# ultimo-sith
after_p('ultimo-sith','che tutti credettero lo sterminio',LP("Su Ruusan si combatterono sette battaglie. La prima fu un massacro per la Repubblica, ma il conto finale andò ai Jedi. Bane, che aveva già capito che la Confraternita era destinata a fallire, convinse Kaan a usare l'ultima arma, la <em>bomba mentale</em>: Kaan la fece esplodere nelle caverne di Ruusan, e con sé distrusse tutti i Signori dei Sith e gli ultimi cento Jedi di Hoth."))
lgsrc('ultimo-sith',[('Ruusan campaign','Ruusan_campaign')])
# rinascita
after_p('rinascita','Dalle sue rovine nacque',LP("Fu la <b>Riforma di Ruusan</b>, e cambiò quasi tutto. I milioni di settori della Repubblica furono riorganizzati in 1024, ciascuno con un senatore, e ogni sistema divenne responsabile della propria difesa. I Jedi abbandonarono armature e gradi militari, sciolsero i loro eserciti e si posero sotto la supervisione del Cancelliere; cominciarono ad addestrare i bambini fin dalla nascita e accentrarono la formazione dei Padawan su Coruscant."))
lgsrc('rinascita',[('Ruusan Reformation','Ruusan_Reformation')])

# ---------- Timelines (DK 2023): correzioni ----------
TL_NOTE='Date verificate anche su Star Wars: Timelines (DK, 2023). '
rep_in('mondi-fondatori','<dd><span class="yr">c. 25.000 BBY</span></dd>','<dd><span class="yr">c. 25.000 – 20.000 BBY</span></dd>')
rep_in('mondi-fondatori','Intorno al <span class="dt">25.000 BBY</span> ventidue mondi','Fra il <span class="dt">25.000</span> e il <span class="dt">20.000 BBY</span> circa (le stime degli storici non concordano) ventidue mondi')
rep_in('rinascita','<dd><span class="yr">1032 BBY</span></dd>','<dd><span class="yr">1032 – 1000 BBY</span></dd>')
rep_in('rinascita','<p>Dalle sue rovine nacque la <b>Repubblica Galattica</b> moderna.','<p>Dalle sue rovine nacque la <b>Repubblica Galattica</b> moderna; gli storici ne collocano la rifondazione fra il <span class="dt">1032</span> e il <span class="dt">1000 BBY</span>.')
rep_in('rinascita','Intorno al <span class="dt">1000 BBY</span> i Massassi si estinsero','Intorno al <span class="dt">1022 BBY</span> gli antichi guerrieri Amaxine erano scomparsi dalla galassia conosciuta, lasciando una cultura di tecnologie avanzate e una fama di combattenti. Intorno al <span class="dt">1000 BBY</span> i Massassi si estinsero')
after_p('guerre-jedi-sith','tutti i Drengir della galassia caddero in letargo','    <p>Intorno al <span class="dt">1300 BBY</span>, sulla stessa Coruscant, il Cancelliere Supremo Chasen Pian fece costruire nell\'emisfero occidentale del pianeta il <b>Rifugio di B\'ankora</b>, per accogliere i sopravvissuti di una collisione catastrofica.</p>')
after_p('ultimo-sith','Prese come apprendista <span class="nm" data-n="zannah">',LP("Bane cercò per anni il sapere degli antichi Signori: su "+PLK('tython','Tython')+" trovò l'olocron di Belia Darzu, poi quello di Darth Andeddu."))
rep_in('ultimo-sith','<p>Dopo la sconfitta di Bane, la sua apprendista portò avanti la Regola,','<p>Si racconta che fu Zannah a sconfiggerlo in duello, su '+PLK('ambria','Ambria')+'; l\'ultimo Sith fu sepolto nella Valle dei Signori Oscuri di Moraband. La sua apprendista portò avanti la Regola'+LI(' e scelse a sua volta un apprendista, Darth Cognus')+',')
lgsrc('ultimo-sith',[('Darth Bane','Darth_Bane/Legends'),('Darth Zannah','Darth_Zannah/Legends')])
for _sl in ['mondi-fondatori','rinascita','guerre-jedi-sith']:
    def _f(x):
        i=x.index('<p class="src">')+len('<p class="src">'); return x[:i]+TL_NOTE+x[i:]
    sec_edit(_sl,_f)

# ---------- Canon: completamento dalla cronologia Wookieepedia ----------
rep_in('guerre-jedi-sith','per poi ritirarsi','per poi ritirarsi intorno al <span class="dt">3450 BBY</span>')
after_p('guerre-jedi-sith','I Jedi attaccarono le forze di una strega sith','    <p>Non tutto fu pietrificato. In un olocron sith custodito nel tempio sopravvisse un\'entità che le cronache chiamano soltanto la Presenza, in attesa che qualcuno tornasse a cercarla.</p>')
rep_in('rinascita','affidando ai Jedi la difesa della pace e della giustizia.','affidando ai Jedi la difesa della pace e della giustizia. Fino ad allora ogni regione aveva contato gli anni a modo suo, dal calcolo coruscanti introdotto nel <span class="dt">7977 BBY</span> al calendario di Lothal, nato nel <span class="dt">3277 BBY</span>.')
rep_in('hydian',"dal Nucleo all'Orlo Esterno.</p>","dal Nucleo all'Orlo Esterno. Non era la prima rotta di questo genere: già nel <span class=\"dt\">5500 BBY</span> era stata aperta la <b>Rimma Trade Route</b>"+LI(", tracciata da Herglic e Givin")+".</p>")
def _f(x):
    i=x.index('    <div class="oob">')
    sec='''    <h2>I mondi di frontiera</h2>
    <p>Lungo le nuove rotte la galassia continuò a popolarsi. Nel <span class="dt">2320 BBY</span> coloni portarono su <a class="pl" data-p="taanab">Taanab</a> bestiame e coltivazioni da altri mondi e ne fecero un avamposto agricolo. Intorno al <span class="dt">2200 BBY</span> nel sistema di Aakaash cominciò a crescere Fire, una stazione spaziale interamente artificiale che in duemila anni sarebbe arrivata a ospitare milioni di abitanti. Iktotch entrò nella Repubblica; su Boothi XII si stabilirono contadini dalla vita semplice.</p>
    <p>Su Bardotta regnava da millenni il culto militante dei Frangawl. Intorno al <span class="dt">2000 BBY</span>, dopo una serie di piccole guerre ben calcolate, il potere passò all\'Ordine Dagoyan, e i Frangawl entrarono in clandestinità.</p>
'''
    return x[:i]+sec+'\n'+x[i:]
FR_SEC=_f('    <div class="oob">').replace('    <div class="oob">','').replace('    <h2>I mondi di frontiera</h2>\n    <p>Lungo','    <h2>Lungo le nuove rotte</h2>\n    <p class="first">Lungo')
rep_in('hydian','<dd><span class="yr">3705 BBY</span></dd>','<dd><span class="yr">c. 5500 – 3705 BBY</span></dd>')

# ---------- Essential Atlas (2009): passi Legends nel Volume I ----------
def addsrc(sl,pages):
    def _f(x):
        i=x.index('(CC BY-SA 3.0).</p>')
        return x[:i]+', '+src(pages).replace('Testo originale basato su Wookieepedia: ','')+'; The Essential Atlas (2009) '+x[i:]
    sec_edit(sl,_f)
# cataclismi-hutt: niente ripetizioni del Prologo, piu Ootmian Pabol
def _f(x):
    a=x.index('<p>Molto prima, gli Hutt avevano costruito'); b=x.index('</p>',x.index('<p>Eliminato Xim',a))+4
    return x[:a]+'<p>Dopo la vittoria su Xim l\'impero hutt continuò a crescere per millenni: decine di sistemi sotto il loro controllo, e affari criminali che arrivavano fin dentro lo spazio della Repubblica.</p>'+x[b:]
sec_edit('cataclismi-hutt',_f)
after_p('cataclismi-hutt','quello che restava dell\'impero divenne lo <b>Spazio Hutt</b>','    <p>Mercanti intraprendenti aprirono attraverso lo spazio inesplorato una nuova rotta fino a Nal Hutta, la <em>Ootmian Pabol</em>; altri seguivano la vecchia via tionese dalla Perlemian a Sleheyron. Nar Shaddaa e Sleheyron diventarono mondi ricchissimi, e nel giro di pochi millenni gli Hutt si insinuarono non solo nella malavita della Repubblica ma anche nelle sue grandi compagnie: uno di loro, Blotus, divenne perfino Cancelliere. Poi una supernova distrusse il sistema di Kyyr e spezzò la Ootmian Pabol; la nebulosa che ne nacque, Thornhedge, costrinse gli esploratori a cercare nuove rotte, e con l\'ascesa della Corellian Run Nar Shaddaa decadde fino a diventare la Luna dei Contrabbandieri.</p>')
addsrc('cataclismi-hutt',[('Ootmian Pabol','Ootmian_Pabol'),('Blotus','Blotus')])
# hydian: colonizzazione dell'Orlo Esterno
after_p('hydian','Non era la prima rotta di questo genere',LP("Lungo quelle rotte, fra il <span class=\"dt\">5500</span> e il <span class=\"dt\">3000 BBY</span>, l'Orlo Esterno visse la sua grande colonizzazione: i coloni scesero lungo le rotte del sud, la Spina Commerciale Corelliana, la Rimma e il ramo meridionale della Hydian; a nord l'espansione fu più lenta, frenata dalle convulsioni dei Sith, dalle incursioni mandaloriane e dagli orrori dei Disordini di Kanz. Nell'Orlo Intermedio vecchi avamposti come Malastare e colonie perdute come Naboo si ritrovarono in mezzo a distretti di insediamento tracciati dai burocrati del Nucleo."))
lgsrc('hydian',[('Outer Rim Territories','Outer_Rim_Territories/Legends'),('Mid Rim','Mid_Rim/Legends')])
# crociate-mandaloriane: Nouane
after_p('crociate-mandaloriane','seguito dalle Incursioni di Nakat',LP("Fu per difendersi dai clan mandaloriani che Nouane, un piccolo impero dell'Orlo Interno famoso per le sue biblioteche e per la filosofia politica dei Quattro Saggi di Dwartii, chiese la protezione della Repubblica, diventandone una Regione Alleata di duecentododici sistemi."))
lgsrc('crociate-mandaloriane',[('Nouane','Nouane')])
# iperspazio: Valle dei Re
rep_in('iperspazio','il gruppo che raggiunse Neimoidia era guidato da Chla C\'cHaan.','il gruppo che raggiunse Neimoidia era guidato da Chla C\'cHaan. Su Duro la Valle dei Re si riempì di monumenti ai sovrani che avevano voluto l\'esplorazione.')

# Legends sources box in canon chapters
for sl,pages in LGSRC.items():
    def f(x):
        x=re.sub(r'\n      <div class="lgsrc lgonly">.*?</div>','',x,flags=re.S)
        i=x.index('    <div class="pager">')
        box=f'''      <div class="lgsrc lgonly">
      <h3>Fonte Legends</h3>
      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): {src(pages)} (CC BY-SA 3.0).</p>
      </div>
'''
        j=x.rindex('</div>',0,i)
        return x[:j]+box.lstrip(' ').rstrip('\n')+'\n    '+x[j:]
    sec_edit(sl,f)

# ---------- frontiera (canon, nuovo capitolo) ----------
T['frontiera']={'title':'I mondi di frontiera'}
_fr=chap('frontiera','Volume I · Parte IV · Capitolo 17','I mondi di frontiera',"Mentre le grandi rotte si allungano, coloni e culti trasformano i mondi ai margini della Repubblica.",'c. 2320 – 2000 BBY','Taanab, Fire, Bardotta',2,FR_SEC,[],[('Taanab','Taanab'),('Fire (city)','Fire_(city)'),('Iktotch','Iktotch'),('Boothi XII','Boothi_XII'),('Bardotta','Bardotta'),('Dagoyan Order','Dagoyan_Order'),('Frangawl Cult','Frangawl_Cult')],'',lg=False,era='#8D79C6')
if 'id="v-frontiera"' in s:
    a,b=bounds('frontiera'); s=s[:a]+s[b:]
a,b=bounds('hydian'); s=s[:b]+_fr+s[b:]
# ---------- LG chapter sections (Vol I) ----------
PARTS=[('I',['primo-tempio','mondo-cristalli']),('II',['mondi-fondatori','iperspazio','mondi-forza','ordu-aspectu','schiavisti','grande-manifesto']),
 ('III',['mandalore-grande','crociate-mandaloriane','ascendenza','centanni-oscurita','tempio-coruscant','qel-droma','guerre-jedi-sith']),('IV',['naboo','hydian','frontiera']),
 ('V',['spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace'])]
PTIT={'I':("Le origini dei Jedi",'c. 25.000 BBY'),'II':('La nascita della Repubblica','c. 25.000 – 7300 BBY'),'III':('Guerrieri e Sith','c. 7000 – 3950 BBY'),'IV':('Nuovi mondi','c. 4000 – 2000 BBY'),'V':("Dall'età oscura alla Grande Pace",'c. 1100 – 501 BBY')}
LGC['mondi-fondatori']=LGC.pop('iperspazio'); LGC['mondi-fondatori'][0]['num']='L3.1'  # periodi in sequenza: lo scisma (24.500-23.900) prima delle grandi rotte
LGC['frontiera']=[c for c in LGC['hydian'] if c['slug']=='nuove-guerre-sith']; LGC['hydian']=[c for c in LGC['hydian'] if c['slug']!='nuove-guerre-sith']
LGC['frontiera'][0]['num']='L17.1'
LGC['grande-manifesto'].insert(1,{'num':'L8.2','slug':'cataclismi-hutt','title':'I Cataclismi Hutt','old':True})
for _i,_c in enumerate(LGC['grande-manifesto']): _c['num']='L8.%d'%(_i+1)
for sl in ['repubblica-fondatori','scisma-tion','alsakan','pius-dea','tapani','signori-sith','iperspazio-guerra','guerra-sith','revan','grande-guerra','nuove-guerre-sith','cataclismi-hutt','restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','pace-fredda','guerra-galattica','impero-eterno','terza-guerra']:
    if f'id="v-{sl}"' in s:
        a,b=bounds(sl)
        if sl=='cataclismi-hutt': cat=s[a:b]
        s=s[:a]+s[b:]
for pn,sl in PARTS:
    for x in sl:
        html=''
        for c in LGC.get(x,[]):
            k=f"Volume I · Parte {pn} · Capitolo {c['num']} · Legends"
            if c.get('old'): o=re.sub(r'<div class="k">Volume I · Parte [IV]+ · Capitolo (?:<data[^>]*>)?L?[\d.]+(?:</data>)? · Legends</div>',f'<div class="k">{k}</div>',cat)
            else: o=chap(c['slug'],k,c['title'],c['pres'],c['data'],c['luogo'],c['mins'],c['body'],c['works'],c['pages'],'',lg=True,era='#7ee0b5')
            html+=o
        if html:
            a,b=bounds(x); s=s[:b]+html+s[b:]

exec(open('/home/claude/build/c23.py').read())
T['grande-pace']={'title':'La Grande Pace'}
_c23=chap('grande-pace','Volume I · Parte VI · Capitolo 23','La Grande Pace',"Cinque secoli di pace: le regole della guerra, la nascita di Yoda, Naboo nella Repubblica, e una galassia che si prepara all'Alta Repubblica.",'c. 1000 – 501 BBY','Naboo, Takodana, Lola Sayu',4,C23_BODY,[],C23_PAGES,'',lg=False,era='#8D79C6')
_c23=_c23.replace('<p class="src">','<p class="src">'+TL_NOTE,1)
if 'id="v-grande-pace"' in s:
    a,b=bounds('grande-pace'); s=s[:a]+s[b:]
a,b=bounds('rinascita'); s=s[:b]+_c23+s[b:]
LGSRC2={'grande-pace':C23_LGPAGES}
for sl,pages in LGSRC2.items():
    def f(x):
        i=x.index('    <div class="pager">')
        box=f'''<div class="lgsrc lgonly">
      <h3>Fonte Legends</h3>
      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): {src(pages)} (CC BY-SA 3.0).</p>
      </div>'''
        j=x.rindex('</div>',0,i)
        return x[:j]+box+'\n    '+x[j:]
    sec_edit(sl,f)

# alsakan
rep_in('alsakan','Fu l\'inizio di quattordici secoli di conflitti fra i due mondi.','Fu l\'inizio di quattordici millenni di conflitti fra i due mondi.')
after_p('alsakan','aprì la <b>Prima Guerra di Alsakan</b>','    <p>La guerra cambiò anche il Senato. Per rendere governabile un\'assemblea di milioni di settori, la Repubblica distinse fra senatori con seggio, che avevano pieno diritto di parola, e senatori senza seggio, che dovevano chiederlo. I dibattiti tornarono gestibili, ma nacque la corruzione: per farsi ascoltare, chi non aveva un seggio scambiava i propri voti.</p>\n    <p>Le Guerre di Alsakan furono diciassette, e l\'ultima finì soltanto nel <span class="dt">3017 BBY</span>. Molte si combatterono nella Regione d\'Espansione: cancellarono colonie alsakani e ne sfregiarono altre, mentre schiavisti hutt, trandoshani e bothan arrivavano dall\'Orlo a predare i sopravvissuti. I mondi della Corellian Run, difesi gelosamente dalle navi corelliane, ne restarono quasi fuori, e i coloni cercarono scampo a ovest della rotta: nacquero così i <b>Settori di Coda</b>. Fra le vittime ci furono anche due delle Meraviglie della galassia: il Faro di Belgoth fu distrutto nella seconda guerra, i Mosaici di Alsakan nella terza.</p>')
before('alsakan','<h2>I Draghi delle Stelle</h2>','<p>Le guerre non fermarono il sapere. Nel <span class="dt">16.782 BBY</span> su Obroa-skai fu fondato l\'<b>Archivio Celebratus</b>, che avrebbe raccolto i dati di più di trecentomila specie e fatto di quel pianeta il mondo-biblioteca della galassia.</p>\n')
addsrc('alsakan',[('Alsakan Conflicts','Alsakan_Conflicts/Legends'),('Trailing Sectors','Trailing_Sectors'),('Celebratus Archive','Celebratus_Archive')])
# pius-dea
rep_in('pius-dea','Intorno al <span class="dt">13.000 BBY</span> l\'Impero commerciale herglic entrò nella Repubblica;','Intorno al <span class="dt">13.000 BBY</span> Giju, il mondo degli Herglic, si alleò ufficialmente con la Repubblica, mille anni dopo il crollo del loro antico impero commerciale;')
after_p('pius-dea','lanciò la prima crociata contro lo Spazio Hutt','    <p>Fu in quei secoli che la Repubblica fondò i suoi Depositi Ordinanza/Regionali, abbreviati in «Ord»: basi militari per proteggere i coloni umani dai pericoli dello spazio profondo, nate dentro la politica di Contispex. Molti pianeti ne portano ancora il prefisso. Durante le crociate l\'esploratore Hicco scoprì su Vortex la <b>Cattedrale dei Venti</b>, sulla quale i nativi suonavano la loro musica aprendo e chiudendo le porte al vento.</p>')
addsrc('pius-dea',[('Ord','Ord'),('Cathedral of Winds','Cathedral_of_Winds')])

# ---------- Canon: ultimi eventi dalla cronologia Wookieepedia ----------
rep_in('guerre-jedi-sith','Chasen Pian','Chasen Piian')
rep_in('guerre-jedi-sith','vinse la battaglia degli Anni Perduti','vinse la battaglia degli Anni Perduti, domò la Congiunzione dell\'Incubo')
after_p('primi-viaggiatori','dei coloni si stabilirono su','    <p>Su Utapau la luna ghiacciata Mesula era già andata in frantumi da tempo, e la storia del pianeta ricorda la morte del primo Gran Zigoth, Krynbalt Kyr. Altrove, in un tempo che gli archivi non sanno datare, un sibettano costruì un varco che apriva un passaggio fra le pieghe del tempo e dello spazio, e il suo popolo lo attraversò per lasciare la galassia.</p>')
after_p('frontiera','i Frangawl entrarono in clandestinità','    <p>In quegli stessi anni i monaci arakein incastonarono nella pietra un orologio in cima al monte Arakeirkos. Secondo la leggenda, chi ne osserva per un giorno intero ogni oscillazione del pendolo vede rivelata la durata dell\'universo.</p>')
after_p('rinascita','elesse come primo Cancelliere Supremo','    <p>La nuova Repubblica si diede anche un emblema, il Grande Sigillo Galattico. Alla Convenzione di Yavin fu stabilito il Codice di Yavin, che imponeva di bendare i prigionieri prima dell\'esecuzione. E qualcuno annotò le lezioni della guerra appena finita: il Jedi Cervil l\'Insolito lasciò scritto che le fruste laser erano efficaci contro le Forme Proibite dei Sith.</p>')
before('grande-pace','<p>Nei suoi ultimi decenni la Grande Pace','<p>Intanto la galassia continuava a crescere. Nel <span class="dt">719 BBY</span> su Ryloth fu costruito il Campidoglio di Lessu, nel distretto dell\'Ottagono; intorno al <span class="dt">682 BBY</span> il pianeta Thelj fu colonizzato come possibile colonia della Repubblica.</p>')
after_p('grande-pace','partì da Coruscant con una squadra','    <p>Intorno al <span class="dt">520 BBY</span> il Consiglio per la Ricerca Archeologica di Kallidah, convinto che il suo popolo discendesse dagli estinti Eellayin, aprì una base di ricerca su uno dei grandi asteroidi di Polis Massa. Intorno al <span class="dt">511 BBY</span> il pianeta Jelucan fu colonizzato da esuli cacciati dal loro mondo perché non avevano rinnegato la fedeltà al loro re.</p>')
# ---------- The Old Republic Encyclopedia (2012) ----------
rep_in('xim','<span class="nm" data-n="nikto">Nikto</span>.','<span class="nm" data-n="nikto">Nikto</span>, ai quali il signore della guerra Kossak l\'Astuto promise la protezione hutt in cambio dei loro guerrieri: fu il <b>Trattato di Vontor</b>.')
rep_in('cataclismi-hutt',"affari criminali che arrivavano fin dentro lo spazio della Repubblica.</p>","affari criminali che arrivavano fin dentro lo spazio della Repubblica. Al loro apice, però, i signori hutt smisero di conquistare e si dedicarono a spremere i mondi che già possedevano: per un millennio interi pianeti furono svuotati di ogni ricchezza, e i mondi schiavi morirono di fame mentre i padroni si abbandonavano a banchetti che duravano anni.</p>")
rep_in('cataclismi-hutt',"Su molti mondi hutt furono scatenate armi devastanti.","Su molti mondi hutt furono scatenate armi devastanti; gli studiosi pensano che i clan abbiano usato gli uni contro gli altri le antiche superarmi dei Rakata.")
rep_in('impero-infinito',"Dell'Impero Infinito restò soltanto la tecnologia.</p>","Dell'Impero Infinito restò soltanto la tecnologia.</p>\n    <p>E restò una prigione. Sotto i ghiacci di Belsavis, un mondo dell'Orlo Esterno, i Rakata avevano scavato con il calore del pianeta un carcere per i nemici che non potevano distruggere e un deposito per armi capaci di cambiare la galassia; prigionieri e armi vi dormivano in stasi. Millenni dopo, quando dei Rakata nessuno ricordava più nulla, esploratori della Repubblica ne aprirono per caso una delle volte.</p>")
after_p('primo-tempio',"Gli archivi di <a class=\"pl\" data-p=\"tython\">Tython</a> conservavano",LP("Neppure fra i primi Jedi la pace fu completa. Il Maestro Rajivari, uno dei fondatori, si oppose all'Ordine e fu esiliato; tornò con un esercito di apprendisti fanatici e di creature mostruose per distruggerne i capi, e morì nell'ultima battaglia, al Tempio della Conoscenza di Kaleth. Temendo che fosse il pianeta stesso ad alimentare quei conflitti, i Jedi lasciarono Tython per Ossus. Più tardi le rotte instabili che lo collegavano al resto della galassia crollarono, e Tython restò soltanto un nome negli archivi per più di ventimila anni."))
rep_in('pius-dea',"Molti pianeti ne portano ancora il prefisso.","Molti pianeti ne portano ancora il prefisso; il più famoso è Ord Mantell, il deposito fondato dai coloni corelliani.")

# ---------- The Essential Atlas (2009), pp. 147-172 ----------
def lgbox(sl,pages):
    def f(x):
        if '<div class="lgsrc lgonly">' in x:
            i=x.index('<div class="lgsrc lgonly">'); j=x.index(' (CC BY-SA 3.0)',i)
            return x[:j]+', '+src(pages)+x[j:]
        i=x.index('    <div class="pager">'); j=x.rindex('</div>',0,i)
        box='<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(pages)+' (CC BY-SA 3.0).</p>\n      </div>'
        return x[:j]+box+'\n    '+x[j:]
    sec_edit(sl,f)
after_p('naboo','I Gungan si ritirarono',LP("Grizmallt era allora una piccola potenza in espansione: nel <span class=\"dt\">3950 BBY</span> la sua regina, Tasia, finanziò quattordici colonie, alcune fino ai margini della galassia, dove il mondo di Renatasia porta ancora il suo nome."))
lgbox('naboo',[('Renatasia','Renatasia'),('Grizmallt','Grizmallt')])
after_p('hydian','Non era la prima rotta di questo genere',LP("La Hydian aprì anche regioni rimaste ai margini. I primi esploratori avevano raggiunto il futuro Settore Corporativo già prima del <span class=\"dt\">4500 BBY</span>, ma solo la nuova rotta lo rese frequentato. E lungo la Hydian i coloni ritrovarono Yavin, che i Jedi, dopo la sconfitta di Exar Kun, avevano cancellato dai loro archivi; da lì una nuova rotta, il Gordian Reach, collegò la Hydian alla Perlemian."))
lgbox('hydian',[('Corporate Sector','Corporate_Sector'),('Gordian Reach','Gordian_Reach')])
after_p('frontiera','Lungo le nuove rotte la galassia continuò a popolarsi',LP("Oltre lo Spazio Hutt, già nel <span class=\"dt\">3350 BBY</span>, era nata la Centralità: una lunga striscia di spazio quasi vuoto che si proclamò territorio indipendente. In realtà rispondeva ai kajidic hutt, che non si curarono mai di annetterla ma ne tiravano i fili, e incassavano i profitti dei suoi cristalli di vita e dei suoi narcotici."))
lgbox('frontiera',[('Centrality','Centrality')])
rep_in('cataclismi-hutt',"Poi una supernova distrusse il sistema di Kyyr","Molto più tardi, intorno al <span class=\"dt\">4000 BBY</span>, una supernova distrusse il sistema di Kyyr")
after_p('grande-pace',"l'Oligarchia Espansionista",LP("Una generazione dopo, intorno al <span class=\"dt\">500 BBY</span>, l'esperimento fu ripetuto con più cautela e molto più lontano: nacque il primo <b>Settore Corporativo</b>, alcune centinaia di sistemi disabitati in fondo a un braccio della galassia, dove la Repubblica mandò navi a proteggere i diritti dei lavoratori. Funzionò, ma era troppo remoto e piccolo per prosperare davvero."))
lgbox('grande-pace',[('Corporate Sector','Corporate_Sector')])
after_p('naboo','Grizmallt era allora una piccola potenza',LP("Più verso il Nucleo, dal <span class=\"dt\">4200 BBY</span> l'Ammasso di Hapes era il covo dei Predoni di Lorell, che assaltavano le navi sulla Perlemian e rapivano gli uomini. Quando i Jedi li sconfissero nella battaglia di Lorell, le donne di Hapes fondarono una società matriarcale, segnata da intrighi di palazzo e assassinii. Intorno al <span class=\"dt\">3100 BBY</span> gli Hapani chiusero i loro confini e diventarono una leggenda: gli spaziali raccontavano della loro bellezza e delle loro ricchezze."))
lgbox('naboo',[('Hapes Consortium','Hapes_Consortium'),('Lorell Raiders','Lorell_Raiders')])
# ---------- sequence, pagers ----------
PRO=[('forza-mondi','La Forza e i mondi',0),('origini','La prima vita',1),('notron','La guerra di Notron',1),('primi-viaggiatori','I primi viaggiatori',0),('architetti','Gli Architetti',1),('impero-infinito',"L'Impero Infinito",1),('via-stelle','La via delle stelle',0),('primi-voli','I primi voli',1),('xim','Xim il Despota',1)]
SEQ=[];vol_of={}
for sl,t,lg in PRO: SEQ.append((sl,f"Prologo · Capitolo {'L' if lg else ''}0"+(' · Legends' if lg else ''),t,bool(lg))); vol_of[sl]='Prologo'
for pn,sl in PARTS:
    for x in sl:
        SEQ.append((x,'Volume I · Capitolo 0',T[x]['title'],False)); vol_of[x]='Volume I'
        for c in LGC.get(x,[]): SEQ.append((c['slug'],'Volume I · Capitolo L0 · Legends',c['title'],True)); vol_of[c['slug']]='Volume I'
SEQ.append(('crisi-di-jedha','Volume II · Capitolo 4','La crisi di Jedha',False))
idx={x[0]:i for i,x in enumerate(SEQ)}
for sl,_,_,_ in SEQ[:-1]:
    a,b=bounds(sl); sec=s[a:b]
    i=sec.index('<div class="pager">')+len('<div class="pager">'); j=sec.index('</div>',i)
    pg=pager(SEQ,idx[sl]).replace(vol_of[sl]+' · ','')
    # real numbers placeholder 0 -> data spans filled by JS
    pg=re.sub(r'href="#([a-z0-9-]+)">([^<]*?)Capitolo (L?)0',lambda m:f'href="#{m.group(1)}">{m.group(2)}Capitolo <data class="cn" data-s="{m.group(1)}">{m.group(3)}</data>',pg)
    sec=sec[:i]+'\n      '+pg+'\n    '+sec[j:]
    s=s[:a]+sec+s[b:]

# ---------- capitoli espansi (livello universitario) ----------
import glob as _glob,os as _os
for _f in sorted(_glob.glob('/home/claude/build/espansi/*.html')):
    _sl=_os.path.basename(_f)[:-5]; _t=open(_f).read()
    _src=re.search(r'<!--src:(.*?)-->',_t); _lsrc=re.search(r'<!--lgsrc:(.*?)-->',_t)
    _t=re.sub(r'<!--.*?-->\n?','',_t,flags=re.S)
    def _f2(x,_t=_t,_src=_src,_lsrc=_lsrc,_sl=_sl):
        b=x.index(f'<div class="body" data-ch="{_sl}">')+len(f'<div class="body" data-ch="{_sl}">'); o=x.index('<div class="oob">',b)
        x=x[:b]+'\n'+_t.rstrip()+'\n\n    '+x[o:]
        w=len(re.sub(r'<[^>]+>',' ',_t).split()); m=max(2,round(w/200))
        x=re.sub(r'(<dt>Lettura</dt><dd>)\d+ minuti',r'\g<1>%d minuti'%m,x,count=1)
        def pages(sp): return [tuple(p.strip().split('|')) for p in sp.split(';') if p.strip()]
        if _src:
            i=x.index('<p class="src">'); j=x.index(' (CC BY-SA 3.0)',i); x=x[:j]+', '+src(pages(_src.group(1)))+x[j:]
        if _lsrc:
            _k='<div class="lgsrc lgonly">' if '<div class="lgsrc lgonly">' in x else ('Fonte Legends' if 'Fonte Legends' in x else None)
            if _k:
                i=x.index(_k); j=x.index(' (CC BY-SA 3.0)',i); x=x[:j]+', '+src(pages(_lsrc.group(1)))+x[j:]
        return x
    sec_edit(_sl,_f2)
# ---------- VOLS ----------
a=s.index("{id:'prologo'"); b=s.index("\n {id:'vecchia'")
pv=s[a:b]
m=re.search(r"ch:\[.*?\]\}\]\}",pv,re.S)
n=0;items=[]
for sl,t,lg in PRO:
    if lg: items.append(f"['L',{t!r},'{sl}',1]")
    else: n+=1; items.append(f"[{n},{t!r},'{sl}']")
pv=pv[:m.start()]+"ch:["+','.join(items)+"]}]}"+pv[m.end():]
s=s[:a]+pv+s[b:]
a=s.index(" {id:'vecchia'"); b=s.index("\n {id:'alta'"); vb=s[a:b]
num={};k=0
for pn,sl in PARTS:
    for x in sl: k+=1; num[x]=k
for pn,sl in PARTS:
    it=[]
    for x in sl:
        it.append(f"[{num[x]},{T[x]['title']!r},'{x}']")
        for c in LGC.get(x,[]): it.append(f"['L',{c['title']!r},'{c['slug']}',1]")
    m=re.search(r"\{n:'%s',(t:.*?),ch:\[.*?\]\}"%pn,vb)
    vb=vb[:m.start()]+"{n:'%s',%s,ch:[%s]}"%(pn,m.group(1),','.join(it))+vb[m.end():]
vb=re.sub(r"(\{n:'II',t:'[^']*',a:)'[^']*'",r"\1'c. 25.000 – 10.000 BBY'",vb); vb=re.sub(r"(\{n:'IV',t:'[^']*',a:)'[^']*'",r"\1'c. 5500 – 2000 BBY'",vb)
vb=vb.replace("a:'Dalle origini al 1032 BBY'","a:'Dalle origini al 501 BBY'").replace("a:'Fino al 1032 BBY'","a:'Fino al 501 BBY'")
s=s[:a]+vb+s[b:]
_a=s.index(" {id:'vecchia'"); _b=s.index("\n {id:'alta'")
_vb=s[_a:_b]; _p0=_vb.index('parts:[')+len('parts:[')
_items=[]
for pn,sl in PARTS:
    it=[]
    for x in sl:
        it.append(f"[{num[x]},{T[x]['title']!r},'{x}']")
        for c in LGC.get(x,[]): it.append(f"['L',{c['title']!r},'{c['slug']}',1]")
    _items.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(pn,PTIT[pn][0],PTIT[pn][1],','.join(it)))
_vb=_vb[:_p0]+','.join(_items)+']},'
s=s[:_a]+_vb+s[_b:]
# Parte nelle intestazioni dei capitoli
_part={}
for pn,sl in PARTS:
    for x in sl:
        _part[x]=pn
        for c in LGC.get(x,[]): _part[c['slug']]=pn
for _x,_pn in _part.items():
    def _f(x,_pn=_pn): return re.sub(r'Volume I · Parte [IVX]+ ·','Volume I · Parte %s ·'%_pn,x,count=1)
    sec_edit(_x,_f)
# titoli e date
rep_in('origini','<h1>Prima della storia</h1>','<h1>La prima vita</h1>')
rep_in('origini','<div class="aur">Prima della storia</div>','<div class="aur">La prima vita</div>')
rep_in('hydian','c. 5500 – 3705 BBY','3705 BBY')
s=s.replace("'origini':{v:'prologo',p:'',n:'L1.1',t:'Prima della storia',lg:1}","'origini':{v:'prologo',p:'',n:'L1.1',t:'La prima vita',lg:1}")
# ---------- CH ----------
a=s.index('const CH={'); b=s.index('\n};',a); cb=s[a:b]
cb=re.sub(r"\n '[^']+':\{v:'vecchia'[^\n]*lg:1\},?",'',cb)
cb=re.sub(r"\n 'primi-viaggiatori':\{[^\n]*",'',cb)
add=f"\n 'primi-viaggiatori':{{v:'prologo',p:'',n:'2',t:'I primi viaggiatori'}},\n 'via-stelle':{{v:'prologo',p:'',n:'3',t:'La via delle stelle'}},"
part={x:pn for pn,sl in PARTS for x in sl}
add+=''.join(f"\n '{c['slug']}':{{v:'vecchia',p:'{part[x]}',n:'{c['num']}',t:{c['title']!r},lg:1}}," for x,v in LGC.items() for c in v)
add+="\n 'frontiera':{v:'vecchia',p:'IV',n:17,t:'I mondi di frontiera'},\n 'grande-pace':{v:'vecchia',p:'VI',n:'23',t:'La Grande Pace'},"
cb=re.sub(r"\n 'frontiera':\{[^\n]*",'',cb)
cb=re.sub(r"\n 'grande-pace':\{[^\n]*",'',cb)
cb=cb.replace('const CH={','const CH={'+add,1)
for _pn,_sl in PARTS:
    for _x in _sl: cb=re.sub(r"(\n '%s':\{v:'vecchia',p:)'[^']*',n:'?\d+'?"%_x,r"\1'%s',n:%d"%(_pn,num[_x]),cb)
s=s[:a]+cb+s[b:]
# ---------- MAPS ----------
a=s.index('const MAPS={'); b=s.index('\n};',a); mb=s[a:b]
for k in list(LMAPS)+['repubblica-fondatori','signori-sith','iperspazio-guerra','guerra-sith','via-stelle','revan']:
    mb=re.sub(r"\n '%s':\{[^\n]*"%k,'',mb)
mb=re.sub(r"(\n 'primi-viaggiatori':\{c:'coruscant',col:'#9fb7d6',pts:)\[[^\]]*\]",r"\1['coruscant','dathomir','seatos','arcana','utapau','batuu'],lab:{},lv:0,lgm:{ar:['gree','kwa']}},",mb)
mb=re.sub(r"(\n 'primi-viaggiatori':\{c:'coruscant'[^\n]*?lgm:\{ar:\['gree','kwa'\]\}\},)[^\n]*",r"\1",mb)
LMAPS['grande-pace']=C23_MAP
LMAPS['frontiera']="{c:'taanab',col:'#8D79C6',pts:['taanab','aakaash','iktotch','boothi','bardotta'],lab:{},lv:7}"
LMAPS['via-stelle']="{c:'devaron',col:'#9fb7d6',pts:['devaron','felucia','empress-teta'],lab:{},lv:0,lgm:{ar:['gree','kwa'],dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'}}"
for k,v in LMAPS.items(): mb=mb.replace('const MAPS={',f"const MAPS={{\n '{k}':{v},",1)

# Legends: prima dei Cataclismi niente Spazio Hutt, ma l'Impero Hutt
def _lgm_hutt(mb,k):
    m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(k),mb)
    if not m or 'lgm:' in m.group(2): return mb
    ar=re.search(r"ar:\[([^\]]*)\]",m.group(2))
    arl=(ar.group(1)+',' if ar and ar.group(1) else '')+"'huttemp'"
    return mb[:m.start()]+m.group(1)+m.group(2)+",lgm:{hu:0,ar:["+arl+"]}},"+mb[m.end():]
for _k in ['primo-tempio','mondo-cristalli','mondi-fondatori','iperspazio','scisma-tion','mondi-forza','schiavisti','grande-manifesto','ordu-aspectu','alsakan']:
    mb=_lgm_hutt(mb,_k)
# dopo il 24.000 BBY lo Spazio Hutt ricalcato dalla carta dell'Atlas (c. 22.000 BBY)
for _k in ['iperspazio','scisma-tion','mondi-forza','schiavisti','grande-manifesto','ordu-aspectu','alsakan','cataclismi-hutt']:
    _m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(_k),mb)
    if _m:
        _b=_m.group(2).replace("'huttemp'","'hutt1'")
        if "'hutt1'" not in _b and 'lgm:{' in _b: _b=re.sub(r"(lgm:\{[^{}]*?ar:\[)",r"\1'hutt1',",_b,1)
        mb=mb[:_m.start()]+_m.group(1)+_b+'},'+mb[_m.end():]
# Rotte con un ruolo nella storia
_RT={'Rotta Commerciale Perlemiana':'#f4a261','Via Hydiana':'#e9c46a','Rotta Commerciale di Rimma':'#c39bd3','Ootmian Pabol':'#9ccc65','Pabol Sleheyron':'#7fc8b8','Linea Principale di Koros':'#90caf9','Rotta Corelliana':'#ef8a80','Spina Commerciale Corelliana':'#f6bd60','Diramazione di Celanon':'#b0bec5','Rotta Commerciale di Tion':'#80cbc4','Rotta Commerciale Metellos':'#a5d6a7','Rotta di Kessel':'#ffd166','Rotta di Nexus':'#b39ddb'}
_cr={r['name']:r for r in json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))['routes']}
for _n in _RT: assert _n in _cr,_n
RTMAP={'iperspazio':['Rotta Commerciale Perlemiana','Rotta Corelliana','Spina Commerciale Corelliana'],'hydian':['Via Hydiana','Rotta Commerciale di Rimma','Rotta Corelliana','Spina Commerciale Corelliana','Diramazione di Celanon'],'scisma-tion':['Rotta Commerciale Perlemiana'],'cataclismi-hutt':['Ootmian Pabol','Pabol Sleheyron','Rotta Corelliana','Rotta Commerciale Perlemiana'],'primi-voli':['Rotta Commerciale Perlemiana','Linea Principale di Koros'],'via-stelle':['Linea Principale di Koros'],'grande-guerra':['Via Hydiana'],'grande-manifesto':['Rotta Commerciale Perlemiana','Rotta Corelliana','Rotta Commerciale Metellos'],'alsakan':['Rotta Corelliana'],'pius-dea':['Ootmian Pabol'],'frontiera':['Rotta Commerciale Perlemiana'],'architetti':['Rotta Commerciale Perlemiana'],'mondi-forza':['Rotta Commerciale Perlemiana'],'guerra-civile-jedi':['Rotta Commerciale Perlemiana']}
for _k,_v in RTMAP.items():
    _m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(_k),mb)
    assert _m,_k
    _b=_m.group(2)
    _r=re.search(r"rt:\[([^\]]*)\]",_b.split('lgm:')[0])
    if _r:
        _ex=re.findall(r"'([^']+)'",_r.group(1)); _v=[x for x in _v if x not in _ex]
        _b=_b.replace(_r.group(0),'rt:['+_r.group(1)+(','+','.join(repr(x) for x in _v) if _v else '')+']',1)
    else: _b=_b.replace('lab:{}','lab:{},rt:['+','.join(repr(x) for x in _v)+']',1) if 'lab:{}' in _b else _b+',rt:['+','.join(repr(x) for x in _v)+']'
    mb=mb[:_m.start()]+_m.group(1)+_b+'},'+mb[_m.end():]
_m=re.search(r"(\n '?ascendenza'?:\{)([^\n]*)\},",mb); _b=_m.group(2)
if 'ar:[' not in _b.split('lgm:')[0]: _b=_b.replace('lab:{}',"lab:{},ar:['chiss']",1)

mb=mb[:_m.start()]+_m.group(1)+_b+'},'+mb[_m.end():]
# Legends: estensione della galassia esplorata e imperi (The Essential Atlas)
_NSW=['nsw1','nswx']
LGAR={'mondi-fondatori':['rep1'],'iperspazio':['rep2'],'scisma-tion':['rep2','tion'],'grande-manifesto':['rep3'],'ordu-aspectu':['rep3'],'alsakan':['rep3'],'cataclismi-hutt':['rep3'],
 'pius-dea':['rep4'],'tapani':['rep4'],'mandalore-grande':['rep4'],'centanni-oscurita':['rep5','sithemp'],'tempio-coruscant':['rep5'],'qel-droma':['rep5','sithemp'],'ascendenza':['rep5'],
 'guerre-jedi-sith':['rep6'],'restaurazione':['rep6'],'guerre-mandaloriane':['rep6','mandcon'],'guerra-civile-jedi':['rep6','revan'],'purga-jedi':['rep6'],'naboo':['rep6'],'hydian':['rep6'],
 'grande-guerra':['rep6','sithemp'],'pace-fredda':['rep6','sithemp'],'guerra-galattica':['rep6','sithemp'],'impero-eterno':['rep6','sithemp'],'terza-guerra':['rep6','sithemp'],
 'frontiera':['rep6'],'nuove-guerre-sith':['rep7']+_NSW,'crociate-mandaloriane':['rep5'],'spada-oscura':['rep7'],'sacco-tempio':['rep7'],'caduta-coruscant':['rep7']+_NSW,'ultimo-sith':['rep7'],'rinascita':['rep7'],'grande-pace':['rep7']}
def _lgar(mb,k,extra):
    m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(k),mb)
    if not m: print('nomap',k); return mb
    body=m.group(2)
    car=re.search(r"(?<!lgm:\{)(?<![\w])ar:\[([^\]]*)\]",body.split('lgm:')[0])
    base=[x for x in re.findall(r"'([\w-]+)'",car.group(1)) if x not in('proto','vecchia','cw1h','hr0h') and not x.startswith('crep')] if car else []
    lm=re.search(r"lgm:\{([^{}]*)\}",body)
    if lm:
        la=re.search(r"ar:\[([^\]]*)\]",lm.group(1)); old=re.findall(r"'([\w-]+)'",la.group(1)) if la else []
        arl=extra+[x for x in base+old if x not in extra and x not in('proto','vecchia','cw1h','hr0h') and not x.startswith('crep')]
        inner=re.sub(r"ar:\[[^\]]*\]","",lm.group(1)).strip(',')
        new=body[:lm.start()]+"lgm:{"+(inner+',' if inner else '')+"ar:["+','.join(repr(x) for x in dict.fromkeys(arl))+"]}"+body[lm.end():]
    else:
        new=body+",lgm:{ar:["+','.join(repr(x) for x in dict.fromkeys(extra+base))+"]}"
    return mb[:m.start()]+m.group(1)+new+"},"+mb[m.end():]
# Repubblica Galattica: stima canon (Legends spento) e confini da The Essential Atlas (Legends acceso); Spazio Hutt per epoca
_CREP={'crep1':['iperspazio','mondi-forza','schiavisti','grande-manifesto','ordu-aspectu'],
 'crep2':['mandalore-grande','crociate-mandaloriane','ascendenza','centanni-oscurita','tempio-coruscant','qel-droma','guerre-jedi-sith','naboo','hydian','frontiera'],
 'crep3':['spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace']}
def _car(mb,k,a):
    m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(k),mb)
    if not m: print('nomap',k); return mb
    body=m.group(2); head=body.split('lgm:')[0]; tail=body[len(head):]
    car=re.search(r"(?<![\w])ar:\[([^\]]*)\]",head)
    head=head.replace(car.group(0),"ar:['%s'%s]"%(a,(','+car.group(1)) if car.group(1) else ''),1) if car else head.rstrip(',')+",ar:['%s']"%a+(',' if tail else '')
    return mb[:m.start()]+m.group(1)+head+tail+'},'+mb[m.end():]
for _a,_l in _CREP.items():
    for _k in _l: mb=_car(mb,_k,_a)
# Spazio Hutt canon (HOLOMAP: stessi confini dell'Alta Repubblica) nei capitoli intorno al 1000 BBY
# Spazio Hutt anche in canon, con la forma dell'Essential Atlas per epoca (il canon non la contraddice)
for _a,_h in [('crep1','hutt1'),('crep2','hutt2'),('crep3','hutt3')]:
    for _k in _CREP[_a]:
        mb=_car(mb,_k,_h)
        _m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(_k),mb); _hd=_m.group(2).split('lgm:')[0]
        if 'hu:' in _hd: _b=_m.group(2).replace(re.search(r'hu:\d',_hd).group(0),'hu:0',1)
        else: _b=_m.group(2).replace('lab:{}','lab:{},hu:0',1) if 'lab:{}' in _hd else _m.group(2)+',hu:0'
        mb=mb[:_m.start()]+_m.group(1)+_b+'},'+mb[_m.end():]
_REPL={'rep1':'lgr1','rep2':'lgr1','rep3':'lgr1','rep4':'lgr2','rep5':'lgr2','rep6':'lgr2','rep7':'lgr3','rep8':'lgr3'}
_HUL={'rep4':'hutt2','rep5':'hutt2','rep6':'hutt2','rep7':'hutt3','rep8':'hutt3'}
_HUK=[]
for _k,_v in LGAR.items():
    _r=[x for x in _v if x in _REPL]
    if _r:
        _i=_v.index(_r[0]); _v.insert(_i+1,_REPL[_r[0]])
        if _r[0] in _HUL: _v.append(_HUL[_r[0]]); _HUK.append(_k)
for _k,_v in LGAR.items(): mb=_lgar(mb,_k,_v)
for _k in _HUK:
    _m=re.search(r"(\n '?%s'?:\{[^\n]*?lgm:\{)([^\n]*)"%re.escape(_k),mb)
    if 'hu:' not in _m.group(2).split('}')[0]: mb=mb[:_m.end(1)]+'hu:0,'+mb[_m.end(1):]
# Luoghi citati nel testo e mancanti sulla carta (controllo generale)
PTC={'primi-viaggiatori': ['zeffo', 'bogano', 'kashyyyk', 'dathomir', 'koboh'], 'hydian': ['bonadan', 'imynusoph', 'abregado', 'kal-shebbol'], 'tapani': ['procopia'], 'ordu-aspectu': ['garn', 'entruvia'], 'ascendenza': ['avidich', 'rentor', 'sarvchi'], 'pius-dea': ['caamas', 'uquine'], 'scisma-tion': ['ossus', 'columus'], 'via-stelle': ['castell'], 'nuove-guerre-sith': ['mizra', 'uba', 'malrev'], 'grande-guerra': ['rhen-var', 'bothawui', 'hoth'], 'impero-infinito': ['belsavis', 'manaan'], 'grande-manifesto': ['alsakan'], 'ultimo-sith': ['ambria'], 'primi-voli': ['kuat', 'alderaan', 'alsakan'], 'xim': ['chandaar', 'desevro'], 'origini': ['kashyyyk', 'moraband'], 'frontiera': ['aubadas', 'ledalau'], 'guerre-jedi-sith': ['angcord'], 'centanni-oscurita': ['tund'], 'grande-pace': ['eiram'], 'primo-tempio': ['tython'], 'cataclismi-hutt': ['nal-hutta', 'sleheyron'], 'iperspazio': ['duro', 'naos', 'lamaredd']}
PTL={'frontiera': ['hapes'], 'qel-droma': ['moraband', 'onderon'], 'ultimo-sith': ['tython'], 'centanni-oscurita': ['corbos', 'ziost'], 'primo-tempio': ['tython'], 'mondi-fondatori': ['ossus'], 'forza-mondi': ['yavin'], 'hydian': ['serenno'], 'iperspazio': ['ossus', 'tion']}
def _pts(mb,k,add,lg):
    m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(k),mb); assert m,k
    body=m.group(2); base=re.search(r"pts:\[([^\]]*)\]",body.split('lgm:')[0])
    cur=re.findall(r"'([\w-]+)'",base.group(1))
    if not lg:
        new=body.replace(base.group(0),'pts:['+','.join(repr(x) for x in dict.fromkeys(cur+add))+']',1)
    else:
        lm=re.search(r"lgm:\{",body)
        lp=re.search(r"lgm:\{[^{}]*?pts:\[([^\]]*)\]",body)
        if lp: cur=re.findall(r"'([\w-]+)'",lp.group(1)); new=body.replace(lp.group(0),lp.group(0).split('pts:[')[0]+'pts:['+','.join(repr(x) for x in dict.fromkeys(cur+add))+']',1)
        elif lm: new=body[:lm.end()]+'pts:['+','.join(repr(x) for x in dict.fromkeys(cur+add))+'],'+body[lm.end():]
        else: new=body+',lgm:{pts:['+','.join(repr(x) for x in dict.fromkeys(cur+add))+']}'
    return mb[:m.start()]+m.group(1)+new+'},'+mb[m.end():]
for _k,_v in PTC.items(): mb=_pts(mb,_k,_v,0)
for _k,_v in PTL.items(): mb=_pts(mb,_k,_v,1)
PTR={'grande-pace':['tatooine'],'primi-voli':['felucia'],'cataclismi-hutt':['vontor','coruscant'],'hydian':['coruscant'],'spada-oscura':['coruscant'],'grande-guerra':['tython'],'nuove-guerre-sith':['moraband','coruscant'],'guerre-mandaloriane':['mandalore']}
for _k,_v in PTR.items():
    _m=re.search(r"(\n '?%s'?:\{)([^\n]*)\},"%re.escape(_k),mb); assert _m,_k
    _b=_m.group(2)
    def _rm(m):
        s_=m.group(1)
        for _x in _v: s_=re.sub(r"'%s',?"%re.escape(_x),'',s_)
        return 'pts:['+s_.rstrip(',')+']'
    _b=re.sub(r"pts:\[([^\]]*)\]",_rm,_b)
    mb=mb[:_m.start()]+_m.group(1)+_b+'},'+mb[_m.end():]
mb=_pts(mb,'grande-pace',['tatooine'],1)
s=s[:a]+mb+s[b:]
_LA=json.load(open('/home/claude/build/lg_areas.json')); _LA.update(json.load(open('/home/claude/build/atlas/rep_areas.json'))); _LA.update(json.load(open('/home/claude/build/atlas/retrace.json')))
_ri=s.index('const ROUTES={')+len('const ROUTES={')
RTN={}
s=s[:_ri]+''.join(json.dumps(RTN.get(_n,_n),ensure_ascii=False)+':'+json.dumps({'col':_c,'lines':_cr[_n]['lines']},separators=(',',':'))+',' for _n,_c in _RT.items() if '"'+_n+'":' not in s[_ri:_ri+3000000])+s[_ri:]
_i=s.index('const AREAS={')+len('const AREAS={')
_ia=s.index('const AREAS=')+len('const AREAS='); _AA,_la=json.JSONDecoder().raw_decode(s[_ia:])
for _k in _LA: _AA.pop(_k,None)
s=s[:_ia]+json.dumps(_AA,ensure_ascii=False,separators=(',',':'))+s[_ia+_la:]
s=s[:_i]+''.join(f'"{k}":'+json.dumps(v,ensure_ascii=False,separators=(',',':'))+',' for k,v in _LA.items())+s[_i:]
# le stesse aree definite anche nel blocco Object.assign(AREAS,...) del modello lo sovrascriverebbero: si tolgono da lì
for _mm in list(re.finditer(r'Object\.assign\(AREAS,',s))[::-1]:
    _o,_ln=json.JSONDecoder().raw_decode(s[_mm.end():])
    _o={k:v for k,v in _o.items() if k not in _LA}
    s=s[:_mm.end()]+json.dumps(_o,ensure_ascii=False,separators=(',',':'))+s[_mm.end()+_ln:]
rep("...(M.ar||[]).map(k=>`<li><i style=\"background:${AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}\"></i>${esc(AREAS[k].name)}</li>`)","...[...new Set((M.ar||[]).map(k=>`<li><i style=\"background:${AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}\"></i>${esc(AREAS[k].name)}</li>`))]") if False else None
# ---------- NOTE ----------
a=s.index('const NOTE={'); b=s.index('\n};',a); nb=s[a:b]
def addnote(nb,k,v):
    m=re.search(r"\n '%s':(\{.*\}),?"%re.escape(k),nb)
    if m:
        cur=json.loads(m.group(1)); cur.update(v)
        return nb[:m.start()]+f"\n '{k}':"+json.dumps(cur,ensure_ascii=False)+','+nb[m.end():]
    return nb.replace('const NOTE={','const NOTE={'+f"\n '{k}':"+json.dumps(v,ensure_ascii=False)+',',1)
for k in ['repubblica-fondatori','signori-sith','iperspazio-guerra','guerra-sith','revan']+list(LNOTE):
    nb=re.sub(r"\n '%s':\{[^\n]*"%k,'',nb)
for k,v in LNOTE.items(): nb=addnote(nb,k,v)
EXTRA={'mondi-fondatori':{"haune":["Haune Tiar","Maestro Jedi che legò l'Ordine alla Repubblica."]},
 'iperspazio':{"rana":["Rana Mas Trehalt","Regina dei Duros all'epoca della fondazione della Repubblica."]},
 'centanni-oscurita':{"ajunta":["Ajunta Pall","Capo dei Jedi oscuri esiliati e primo Signore Oscuro dei Sith."]},
 'qel-droma':{"daragon":["Gav e Jori Daragon","Fratelli esploratori della Repubblica."],"nadd":["Freedon Nadd","Jedi caduto, poi re di Onderon."]},
 'caduta-coruscant':{"kaan":["Skere Kaan","Signore Oscuro della Confraternita dell'Oscurità."]}}
# move primi-viaggiatori notes used in via-stelle
m=re.search(r"\n 'primi-viaggiatori':(\{.*\}),?",nb); pv=json.loads(m.group(1))
mv={k:pv[k] for k in list(pv) if f'data-n="{k}"' in via}
EXTRA['via-stelle']=mv
EXTRA['grande-pace']=C23_NOTE
for k,v in EXTRA.items(): nb=addnote(nb,k,v)
s=s[:a]+nb+s[b:]
# ---------- WATCH ----------
a=s.index('const WATCH={'); b=s.index('\n};',a); wb=s[a:b]
wb=re.sub(r"\n 'primi-viaggiatori':\[[^\n]*",'',wb); wb=re.sub(r"\n 'via-stelle':\[[^\n]*",'',wb)
wb=wb.replace('const WATCH={','const WATCH={'+'\n \'primi-viaggiatori\':[["ahsoka-291","Ahsoka",""]],\n \'via-stelle\':[["star-wars-rebels-271","Star Wars Rebels – Stagione 2",""]],',1)
_WA=json.load(open('/home/claude/build/watch_add.json'))
for _k,_v in _WA.items():
    _m=re.search(r"\n '%s':(\[[^\n]*\]),"%re.escape(_k),wb)
    _cur=json.loads(_m.group(1).replace("'",'"')) if _m and "'" not in _m.group(1).replace("\\'","") else (json.loads(_m.group(1)) if _m else [])
    _ids={x[0] for x in _cur}; _cur+= [x for x in _v if x[0] not in _ids]
    _ln="\n '%s':%s,"%(_k,json.dumps(_cur,ensure_ascii=False))
    wb=wb.replace(_m.group(0),_ln,1) if _m else wb.replace('const WATCH={','const WATCH={'+_ln,1)
s=s[:a]+wb+s[b:]
# ---------- PL ----------
_core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'));_ids={x['id']:x for x in _core['systems']}
_used=set(re.findall(r'class="pl" data-p="([a-z0-9-]+)"',s))
_mb=s[s.index('const MAPS={'):s.index('\n};',s.index('const MAPS={'))]
_used|=set(x for m in re.findall(r"pts:\[([^\]]*)\]",_mb) for x in re.findall(r"'([a-z0-9-]+)'",m))
_keys=set(re.findall(r"'([a-z0-9-]+)':\['",s))|set(re.findall(r"[{,]([a-z0-9]+):\['",s))
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{json.dumps(_ids[k]['name'],ensure_ascii=False)},{_ids[k]['x']},{_ids[k]['y']},'hr']," for k in sorted(_used-_keys) if k in _ids),1)
# corpi celesti che in HOLOMAP stanno dentro un sistema: stessa posizione del sistema
_BODY={'nar-shaddaa':('Nar Shaddaa','nal-hutta'),'raxus-secundus':('Raxus','raxus-prime'),'nur':('Nur','mustafar'),'mimban':('Mimban','circarpous'),'tanalorr':('Tanalorr','koboh'),'pasaana':('Pasaana','middian'),'kalevala':('Kalevala','mandalore'),'starkiller':('Base Starkiller','ilum'),'kef-bir':('Kef Bir','endor'),'ajan-kloss':('Ajan Kloss','ajara')}
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{json.dumps(n,ensure_ascii=False)},{_ids[par]['x']},{_ids[par]['y']},'hr','{par}']," for k,(n,par) in _BODY.items() if par in _ids),1)
# ---------- JS + CSS ----------
def rep(a_,b_):
    global s
    if b_ in s: return
    assert s.count(a_)==1,(a_[:60],s.count(a_)); s=s.replace(a_,b_)
rep("n.innerHTML=`<b>${esc(N[k][0])}</b>${esc(N[k][1])}`;","n.innerHTML=`<b>${esc(N[k][0])}</b>${esc(N[k][1])}`;if(s.closest('.lgonly'))n.classList.add('lgonly');")
rep("const nomi={};Object.entries(NOTE).forEach(([ch,N])=>Object.values(N).forEach(x=>{if(x[2]==='x')return;(nomi[x[0]]=nomi[x[0]]||[]).push([ch,0])}));",
    "const nomi={};Object.entries(NOTE).forEach(([ch,N])=>Object.entries(N).forEach(([k,x])=>{if(x[2]==='x')return;const e=document.querySelector(`.body[data-ch=\"${ch}\"] .nm[data-n=\"${k}\"]`);(nomi[x[0]]=nomi[x[0]]||[]).push([ch,e&&e.closest('.lgonly')?1:0])}));")
rep("...(M.ar||[]).map(k=>`<li><i style=\"background:${AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}\"></i>${esc(AREAS[k].name)}</li>`)","...[...new Set((M.ar||[]).map(k=>`<li><i style=\"background:${AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}\"></i>${esc(AREAS[k].name)}</li>`))]")
rep("ul.className='leg';fig.appendChild(ul)}ul.innerHTML=leg}","ul.className='leg';fig.appendChild(ul)}ul.innerHTML=leg}else if(ul)ul.remove();")
rep('fill="${A.col}" fill-opacity=".16" stroke="${A.col}" stroke-opacity=".9" stroke-width="1.4" stroke-linejoin="round"/>`','fill="${A.col}" fill-opacity="${/^rep\\d/.test(k)?.06:.2}" stroke="${A.col}" stroke-opacity="${/^rep\\d/.test(k)?.7:.95}" stroke-width="${/^rep\\d/.test(k)?1.2:1.5}"${/^rep\\d/.test(k)?\' stroke-dasharray="5 4"\':\'\'} stroke-linejoin="round"/>`')
rep('fill="${c}" fill-opacity=".13" stroke="${c}" stroke-opacity=".55" stroke-width="1" stroke-linejoin="round"/>`','fill="${c}" fill-opacity="${(M.ar||[]).length?0:.13}" stroke="${(M.ar||[]).length?\'#9fb0c8\':c}" stroke-opacity="${(M.ar||[]).length?.22:.55}" stroke-width="1" stroke-linejoin="round"/>`')
rep(".lgb .lgn,.lgnote{",".lgp{color:color-mix(in srgb,var(--lg) 30%,var(--ink));border-left:2px solid color-mix(in srgb,var(--lg) 55%,transparent);padding-left:14px;margin-left:-16px}\n.lgi{color:color-mix(in srgb,var(--lg) 45%,var(--ink))}\n.lgb .lgn,.lgnote{")
rep("const P=M.pts.map(k=>({k,n:PL[k][0],c:k===M.c,xy:gp(PL[k][1],PL[k][2])}));","const AL={banchii:'Banchii','kur-nebula':'Nebulosa di Kur',ilum:'Ilum',sedri:'Sedri Minor',corellia:'Corellia',dalna:'Dalna','nal-hutta':'Nal Hutta','mon-cala':'Mon Cala',caamas:'Caamas',abregado:'Abregado-rae',boothi:'Boothi XII',coruscant:'Notron',moraband:'Korriban',yavin:'Yavin 4',malachor:'Malachor V','empress-teta':'Koros Major'},bd=svg.closest('.view')?.querySelector('.body');const tx=bd?(()=>{const c=bd.cloneNode(true);if(!LG())c.querySelectorAll('.lgonly').forEach(e=>e.remove());return [...c.querySelectorAll('p,li,h2,h3')].map(x=>x.textContent).join(' ')})():'';const nm=k=>AL[k]&&tx.includes(AL[k])?AL[k]:PL[k][0];const P=M.pts.map(k=>({k,n:nm(k),c:k===M.c,xy:gp(PL[k][1],PL[k][2])}));")
GLOSS=json.load(open('/home/claude/build/glossario.json'))
rep("/* note a margine: alla prima comparsa di ogni nome, per capitolo */","const GLOSS="+json.dumps(GLOSS,ensure_ascii=False)+";\n/* note a margine: alla prima comparsa di ogni nome, per capitolo */")
rep("const N=NOTE[b.dataset.ch]||{},seen=new Set();","const N=Object.assign({},GLOSS,NOTE[b.dataset.ch]||{}),seen=new Set();")
rep("if(s.closest('.lgonly'))n.classList.add('lgonly');const box","if(s.closest('.lgonly'))n.classList.add('lgonly');if(k.startsWith('g-'))n.classList.add('gl');const box")
rep(".lgb .lgn,.lgnote{",".note.gl b{color:var(--holo,#9fe7ff)}\n.lgb .lgn,.lgnote{")

def _lgonly(s,k,pts=(),rt=(),addrt=()):
    m=re.search(r"(\n '?%s'?:\{)(c:[^\n]*)\},"%re.escape(k),s); assert m,k
    body=m.group(2); base,_,lgp=body.partition('lgm:{')
    for key,rem,add in (('pts',pts,()),('rt',rt,addrt)):
        if not rem and not add: continue
        bm=re.search(key+r":\[([^\]]*)\]",base); cur=re.findall(r"'([^']+)'",bm.group(1)) if bm else []
        lm=re.search(key+r":\[([^\]]*)\]",lgp)
        lcur=re.findall(r"'([^']+)'",lm.group(1)) if lm else cur
        lnew=key+':['+','.join(repr(x) for x in dict.fromkeys(lcur+list(add)))+']'
        lgp=lgp.replace(lm.group(0),lnew,1) if lm else lnew+','+lgp
        if bm: base=base.replace(bm.group(0),key+':['+','.join(repr(x) for x in cur if x not in rem)+']',1)
    return s[:m.start()]+m.group(1)+base+'lgm:{'+lgp+'},'+s[m.end():]
s=_lgonly(s,'grande-manifesto',rt=['Rotta Commerciale Perlemiana','Rotta Corelliana','Rotta Commerciale Metellos'])
s=_lgonly(s,'hydian',rt=['Spina Commerciale Corelliana','Diramazione di Celanon'],addrt=['Rotta Commerciale Perlemiana'])
s=_lgonly(s,'ultimo-sith',pts=['ambria'])
s=s.replace(",dots2:SITHD,dl2:'Colonie sith',dc2:'#ff8a7a'}","}",1)
for _k in ['centanni-oscurita','restaurazione','tapani','guerra-galattica','impero-eterno']:
    _m=re.search(r"(\n '?%s'?:\{)(c:[^\n]*)\},"%re.escape(_k),s); _b=re.sub(r"'coruscant',?","",_m.group(2)).replace(",]","]")
    s=s[:_m.start()]+_m.group(1)+_b+'},'+s[_m.end():]
s=s.replace('"name":"Impero Gree"','"name":"Enclave Gree"')
s=s.replace('<h1>La Hydian Way','<h1>La Via Hydiana').replace('tracciò la Hydian Way','tracciò la Via Hydiana')
exec(open('/home/claude/build/v2/build_v2.py').read())
exec(open('/home/claude/build/v3/build_v3.py').read())
exec(open('/home/claude/build/v4/build_v4.py').read())
exec(open('/home/claude/build/v5/build_v5.py').read())
exec(open('/home/claude/build/v6/build_v6.py').read())
exec(open('/home/claude/build/v7/build_v7.py').read())
exec(open('/home/claude/build/v8/build_v8.py').read())
exec(open('/home/claude/build/map_cont.py').read())
open(P,'w').write(s); print('ok',len(SEQ))
