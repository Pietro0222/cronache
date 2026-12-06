# Correzioni della revisione esterna (dicembre 2026) applicate al libro costruito
P='/home/claude/cronache/index.html'
s=open(P).read()
REV=[
('Molto prima della nascita della Repubblica <a class="pl" data-p="mustafar">Mustafar</a> era un pianeta verde','Prima del <span class="dt">1032 BBY</span>, molto prima dell\'età dell\'Impero Galattico, <a class="pl" data-p="mustafar">Mustafar</a> era un pianeta verde'),
('<span class="lgonly lgi"><span class="dt">7000 BBY</span></span> coloni coraggiosi','coloni coraggiosi'),
(' Altre fonti, più tarde, ne confermano gran parte.',' Altre fonti, più tarde e non archeologiche, riportano molti degli stessi fatti.'),
('Sy-O, nacque più di un miliardo di anni BBY','Sy-O, nacque più di un miliardo di anni prima della battaglia di Yavin'),
('come racconta il capitolo che segue, i Sith arrivarono a dominare la galassia','come racconta il capitolo che segue, i Sith arrivarono a conquistare la stessa Coruscant'),
("Dopo i Cent'anni di Oscurità i Sith tornarono e mossero guerra ai Jedi e alla Repubblica. Secoli più tardi, quando erano al massimo della loro potenza, conquistarono Coruscant.","Dopo i Cent'anni di Oscurità i Sith tornarono più volte a minacciare i Jedi e la Repubblica. In una di quelle guerre, che le fonti non permettono di datare con precisione, arrivarono a conquistare Coruscant."),
('fosse scomparso da quasi mille anni','fosse scomparso da più di tredici secoli'),
('un Impero Sith sopravvissuto per quasi mille anni','un Impero Sith sopravvissuto per più di mille anni'),
('decine di sistemi sotto il loro controllo','centinaia di sistemi sotto il loro controllo'),
("A quella data degli Architetti non c'era già più traccia","Poco dopo, degli Architetti non restò più traccia"),
('Ventimila anni dopo i Tolemiti Sophros','Ventimila anni dopo i Tolemiti, Sophros'),
('Aveva collegato gli Celanon Spur','Aveva collegato il Celanon Spur'),
('Le lame laser a doppia punta','Le spade laser a doppia lama'),
('cancellarono ogni traccia del nemico e, respinti i Sith, costruirono un santuario loro sopra le sue fondamenta','cancellarono ogni traccia del nemico e sulle sue fondamenta costruirono un loro tempio'),
('quando ormai pochi padawan si recavano su Zoph,','quando ormai pochi padawan si recavano su Zoph, un altro antico mondo di cristalli,'),
]
miss=[a for a,b in REV if a not in s]
REV+=[
('<p class="first"><span class="lgonly lgi">Spostiamoci ora ai margini della galassia. </span>Intorno al <span class="nolg"><span class="dt">9991 BBY</span></span>coloni coraggiosi','<p class="first"><span class="lgonly lgi">Spostiamoci ora ai margini della galassia. </span>Intorno al <span class="dt">9991 BBY</span> coloni coraggiosi'),
('<span class="nolg">Più tardi, raccontano le Epopee, Naga Sadow fece esplodere le stelle dell\'Ammasso di Cron, non lontano da Ossus: le supernove lasciarono Ossus bruciato e sterile.</span><span class="lgonly lgi">Molto più tardi, durante la Grande Guerra Sith, le stelle dell\'Ammasso di Cron, non lontano da Ossus, esplosero: le supernove lasciarono il pianeta bruciato e sterile.</span>','Più tardi, raccontano le Epopee, Naga Sadow fece esplodere le stelle dell\'Ammasso di Cron, non lontano da Ossus: le supernove lasciarono Ossus bruciato e sterile.'),
('Revan e Meetra avevano soltanto rimandato la guerra. Per quasi mille anni, su Dromund Kaas,','Revan e Meetra avevano soltanto rimandato la guerra. Da secoli, su Dromund Kaas,'),
('assaltavano le navi sulla Perlemiana e rapivano gli uomini.','assaltavano le navi sulla Perlemiana e rapivano le donne più belle dei mondi vicini.'),
('il <b>Clan Vizsla</b>, destinata a diventare una delle più potenti del suo popolo.','il <b>Clan Vizsla</b>, destinato a diventare uno dei più potenti del suo popolo.'),
('eletto nel 11.987 BBY.','eletto nell\'11.987 BBY.'),
('<p>Un altro mondo legato alle origini della Forza era','<p>Un mondo legato alle origini della Forza era'),
('<span class="nolg">Negli ultimi secoli della Vecchia Repubblica</span><span class="lgonly lgi">Nell\'antichità</span> gruppi di loro','Nei millenni della Vecchia Repubblica gruppi di loro'),
('su <a class="pl" data-p="ossus">Ossus</a>, dove i Jedi avevano già un loro centro di studio.','su <a class="pl" data-p="ossus">Ossus</a>, un mondo dell\'Orlo Esterno dove i Jedi avevano già un loro centro di studio.'),
('molte generazioni prima dell\'età d\'oro della Repubblica:','molte generazioni prima dell\'<span class="nm" data-n="g-alta-repubblica">età d\'oro della Repubblica</span>:'),
('<h2>Ai margini</h2>','<h2>Fra Nucleo e Orlo</h2>'),
('Due secoli dopo il fallimento dell\'Oligarchia,','Due secoli dopo la nascita dell\'Oligarchia,'),
('<p class="first">Fra i Jedi di Ossus c\'era <span class="nm" data-n="xendor">Xendor</span>','<p class="first">Nei primi secoli della Repubblica, intorno al <span class="dt">24.500 BBY</span>, fra i Jedi di Ossus c\'era <span class="nm" data-n="xendor">Xendor</span>'),
(', il motore che permette a qualunque nave di entrare nell\'iperspazio, e con essa',', e con essa'),
('<span class="lgonly lgi">L\'iperguida dei Rakata dipendeva invece dalla Forza e restava un loro segreto. </span>',''),
]

for a,b in REV: s=s.replace(a,b)
open(P,'w').write(s)
print('revisione:',len(REV)-len(miss),'applicate', ('mancanti: '+str([m[:40] for m in miss])) if miss else '')
