# Correzioni della revisione esterna (dicembre 2026) applicate al libro costruito
P='/home/claude/cronache/index.html'
s=open(P).read()
REV=[
('Molto prima della nascita della Repubblica <a class="pl" data-p="mustafar">Mustafar</a> era un pianeta verde','Prima del <span class="dt">1032 BBY</span>, molto prima della nascita dell\'Impero, <a class="pl" data-p="mustafar">Mustafar</a> era un pianeta verde'),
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
for a,b in REV: s=s.replace(a,b)
open(P,'w').write(s)
print('revisione:',len(REV)-len(miss),'applicate', ('mancanti: '+str([m[:40] for m in miss])) if miss else '')
