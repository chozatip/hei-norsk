import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Aussagen ----------------
L = Lesson('B1-M09-L01', 'Hun sa at hun var syk: Aussagen wiedergeben',
           ['Aussagen indirekt mit «at» wiedergeben', 'Zeiten, Pronomen und Zeitangaben anpassen', 'Verschiedene Redeeinleitungen benutzen (påstå, forklare, innrømme)'], 'B1-M08-L03')
L.rule('B1-indirekte-utsagn', 'Indirekte Aussagen und Zeitverschiebung',
       ['Einleitung + at + Nebensatz: Hun sa at hun var syk. Im Nebensatz: Subjekt vor Verb, ikke vor dem Verb.',
        'Steht das Einleitungsverb im Präteritum, verschiebt sich die Zeit: Präsens → Präteritum (er → var), Präteritum/Perfekt → Plusquamperfekt (kom / har kommet → hadde kommet), skal → skulle, vil → ville, kan → kunne.',
        'Steht die Einleitung im Präsens (sier at), bleibt die Zeit: Hun sier at hun er syk.',
        'Pronomen und Orte anpassen: «Jeg bor her» → Han sa at han bodde der. Zeitangaben: i dag → den dagen, i går → dagen før, i morgen → dagen etter, nå → da.',
        'Kein Konjunktiv wie im Deutschen («sei», «habe») – einfach Indikativ mit Zeitverschiebung.'],
       table=(['Direkt', 'Indirekt (nach «sa»)'], [['«Jeg er trøtt.»', 'at hun var trøtt'], ['«Jeg har ringt.»', 'at hun hadde ringt'], ['«Jeg kan ikke komme.»', 'at hun ikke kunne komme'], ['«Vi skal reise i morgen.»', 'at de skulle reise dagen etter'], ['«Jeg bor her nå.»', 'at hun bodde der da']]),
       ex=[('Han sa at han ikke hadde tid.', 'Er sagte, er habe keine Zeit.'), ('Hun forklarte at toget hadde vært forsinket.', 'Sie erklärte, der Zug sei verspätet gewesen.'), ('Sjefen sier at vi kan gå hjem.', 'Der Chef sagt, wir können nach Hause gehen.')],
       mistakes=[('Han sa at han har ikke tid.', 'Han sa at han ikke hadde tid.', 'Zeitverschiebung und ikke vor dem Verb.'), ('Hun sa at jeg er syk. («Jeg er syk», sagte sie)', 'Hun sa at hun var syk.', 'Pronomen anpassen.'), ('Han sa, at han kommer.', 'Han sa at han kom / skulle komme.', 'Im Norwegischen kein Komma vor «at».')])
L.verb('påstå', 'behaupten', 'påstår', 'påsto', 'har påstått', 'Han påsto at han var uskyldig.', 'Er behauptete, er sei unschuldig.')
L.verb('forklare', 'erklären', 'forklarer', 'forklarte', 'har forklart', 'Hun forklarte hva som hadde skjedd.', 'Sie erklärte, was passiert war.')
L.verb('innrømme', 'zugeben', 'innrømmer', 'innrømmet', 'har innrømmet', 'Han innrømmet at han hadde løyet.', 'Er gab zu, dass er gelogen hatte.')
L.verb('nekte', 'leugnen; verweigern', 'nekter', 'nektet', 'har nektet', 'Hun nektet for at hun hadde tatt pengene.', 'Sie leugnete, das Geld genommen zu haben.')
L.verb('nevne', 'erwähnen', 'nevner', 'nevnte', 'har nevnt', 'Han nevnte at han skulle flytte.', 'Er erwähnte, dass er umziehen würde.')
L.verb('lyve', 'lügen', 'lyver', 'løy', 'har løyet', 'Jeg tror han lyver.', 'Ich glaube, er lügt.')
L.verb('fortelle', 'erzählen', 'forteller', 'fortalte', 'har fortalt', 'Hun fortalte at hun var gravid.', 'Sie erzählte, dass sie schwanger sei.')
L.adj('uskyldig', 'unschuldig', 'uskyldig', 'uskyldige', 'Han påstår at han er uskyldig.', 'Er behauptet, er sei unschuldig.')
L.adj('gravid', 'schwanger', 'gravid', 'gravide', 'Hun er gravid i fjerde måned.', 'Sie ist im vierten Monat schwanger.')
L.phrase('dagen før', 'am Tag davor', 'Han sa at han hadde kommet dagen før.', 'Er sagte, er sei am Tag davor gekommen.')
L.examples([('Hun fortalte at hun skulle begynne i ny jobb.', 'Sie erzählte, dass sie eine neue Stelle antreten werde.'), ('Mekanikeren sa at bilen ville være klar dagen etter.', 'Der Mechaniker sagte, das Auto würde am nächsten Tag fertig sein.'),
            ('Han innrømmet at han hadde glemt det.', 'Er gab zu, dass er es vergessen hatte.'), ('De påsto at de aldri hadde fått regningen.', 'Sie behaupteten, sie hätten die Rechnung nie bekommen.'), ('Legen sier at det ikke er noe alvorlig.', 'Der Arzt sagt, es sei nichts Ernstes.')])
L.dialog('Hva sa hun?', 'Tom erzählt seiner Mitbewohnerin von einem Anruf.', ('Ingrid', 'Tom'), [
    ('A', 'Hvem var det som ringte?', 'Wer hat angerufen?'),
    ('B', 'Det var Lise. Hun sa at hun ikke kunne komme på festen i morgen.', 'Das war Lise. Sie sagte, sie könne morgen nicht zur Party kommen.'),
    ('A', 'Å nei, hvorfor ikke?', 'Oh nein, warum nicht?'),
    ('B', 'Hun forklarte at moren hennes hadde blitt syk, og at hun måtte reise hjem til Trondheim.', 'Sie erklärte, ihre Mutter sei krank geworden und sie müsse nach Hause nach Trondheim fahren.'),
    ('A', 'Så leit. Sa hun noe mer?', 'Wie schade. Hat sie noch etwas gesagt?'),
    ('B', 'Ja, hun nevnte at hun hadde kjøpt en gave til deg, og at hun skulle sende den i posten.', 'Ja, sie erwähnte, dass sie ein Geschenk für dich gekauft habe und es per Post schicken werde.')])
L.cw('Hun sa at hun ___ syk.', 'Sie sagte, sie sei krank.', ['var', 'er', 'har vært'], 'var', 'B1-indirekte-utsagn')
L.cw('Han sa at han ___ hadde tid.', 'Er sagte, er habe keine Zeit.', ['ikke', 'hadde ikke', 'ikke har'], 'ikke', 'B1-indirekte-utsagn')
L.cw('De sa at de ___ reise dagen etter.', 'Sie sagten, sie würden am nächsten Tag abreisen.', ['skulle', 'skal', 'har'], 'skulle', 'B1-indirekte-utsagn')
L.cw('Hun forklarte at toget ___ vært forsinket.', 'Sie erklärte, der Zug sei verspätet gewesen.', ['hadde', 'har', 'var'], 'hadde', 'B1-indirekte-utsagn')
L.cw('Han ___ at han hadde løyet.', 'Er gab zu, dass er gelogen hatte.', ['innrømmet', 'påsto', 'nektet'], 'innrømmet', 'B1-indirekte-utsagn')
L.cw('Legen sier at det ikke ___ noe alvorlig.', 'Der Arzt sagt, es sei nichts Ernstes.', ['er', 'var', 'hadde vært'], 'er', 'B1-indirekte-utsagn')
L.fix('Hun sa at hun har ikke sett filmen.', 'Hun sa at hun ikke hadde sett filmen.', 'order', 'Zeitverschiebung und ikke vor dem Verb.', 'B1-indirekte-utsagn')
L.fix('Han sa at han skal komme i morgen. (letzte Woche gesagt)', 'Han sa at han skulle komme dagen etter.', 'form', 'skal → skulle, i morgen → dagen etter.', 'B1-indirekte-utsagn')
L.mq('Kari sa: «Jeg bor i Bergen.»', ['Kari sa at hun bodde i Bergen.'], 'Gib die Aussage indirekt wieder.', 'Indirekte Rede', 'B1-indirekte-utsagn')
L.mq('Per sa: «Jeg har mistet nøklene mine.»', ['Per sa at han hadde mistet nøklene sine.'], 'Gib die Aussage indirekt wieder.', 'Indirekte Rede', 'B1-indirekte-utsagn')
L.mq('Hun sa: «Jeg kan ikke komme i dag.»', ['Hun sa at hun ikke kunne komme den dagen.', 'Hun sa at hun ikke kunne komme.'], 'Gib die Aussage indirekt wieder.', 'Indirekte Rede', 'B1-indirekte-utsagn')
L.mq('De sa: «Vi skal flytte til Norge.»', ['De sa at de skulle flytte til Norge.'], 'Gib die Aussage indirekt wieder.', 'Indirekte Rede', 'B1-indirekte-utsagn')
L.tno('Er behauptete, er sei unschuldig.', ['Han påsto at han var uskyldig.'], 'B1-indirekte-utsagn')
L.tno('Sie erzählte, dass sie schwanger sei.', ['Hun fortalte at hun var gravid.'], 'B1-indirekte-utsagn')
L.tno('Er erwähnte, dass er umziehen würde.', ['Han nevnte at han skulle flytte.'], 'B1-indirekte-utsagn')
L.tde('De påsto at de aldri hadde fått regningen.', ['Sie behaupteten, sie hätten die Rechnung nie bekommen.', 'Sie behaupteten, dass sie die Rechnung nie bekommen hätten.'], 'B1-indirekte-utsagn')
L.vconj('lyve – Präteritum', 'unregelmäßig', ['løy'], 'B1-indirekte-utsagn')
L.word_in('behaupten', 'påstå', None, 'B1-indirekte-utsagn')
L.word_in('zugeben', 'innrømme', None, 'B1-indirekte-utsagn')
L.word_in('erwähnen', 'nevne', None, 'B1-indirekte-utsagn')
L.listen('Warum kann Lise nicht kommen?', 'Hun forklarte at moren hennes hadde blitt syk.', ['Ihre Mutter ist krank geworden.', 'Sie muss arbeiten.', 'Sie ist selbst krank.'], 'Ihre Mutter ist krank geworden.')
L.listen('Was will Lise mit dem Geschenk machen?', 'Hun nevnte at hun hadde kjøpt en gave til deg, og at hun skulle sende den i posten.', ['Es per Post schicken', 'Es später vorbeibringen', 'Es zurückgeben'], 'Es per Post schicken')
L.dict('Han sa at han ikke hadde tid.', 'Er sagte, er habe keine Zeit.')
L.dict('Hun fortalte at hun skulle begynne i ny jobb.', 'Sie erzählte, dass sie eine neue Stelle antreten werde.')
L.retell('Lies den Dialog «Hva sa hun?» noch einmal und schreibe eine kurze Nachricht an einen Freund, in der du erzählst, was Lise gesagt hat (indirekte Rede, 4–6 Sätze).',
         ['Lise ringte og sa at', 'hun forklarte at', 'hun nevnte at', 'dagen etter'],
         'Hei! Lise ringte i går. Hun sa at hun ikke kunne komme på festen dagen etter. Hun forklarte at moren hennes hadde blitt syk, og at hun måtte reise hjem til Trondheim. Hun nevnte også at hun hadde kjøpt en gave til Ingrid, og at hun skulle sende den i posten.',
         ['Zeitverschiebung.', 'Pronomen und Zeitangaben angepasst.'])
L.speak('Hun sa at hun ikke kunne komme, fordi moren var syk.', 'Sie sagte, sie könne nicht kommen, weil die Mutter krank sei.')
L.save()

# ---------------- L02 Fragen ----------------
L = Lesson('B1-M09-L02', 'Han spurte om jeg var gift: indirekte Fragen',
           ['Ja/Nein-Fragen indirekt mit «om» wiedergeben', 'W-Fragen indirekt wiedergeben (hvor, når, hvorfor …)', '«hvem som / hva som» bei Subjektfragen verwenden'], 'B1-M09-L01')
L.rule('B1-indirekte-sporsmal', 'Indirekte Fragen',
       ['Ja/Nein-Frage → om: «Er du gift?» → Han spurte om jeg var gift.',
        'W-Frage → Fragewort bleibt: «Hvor bor du?» → Hun spurte hvor jeg bodde.',
        'Wortstellung wie im Nebensatz: Subjekt vor Verb, «ikke» vor dem Verb: Hun lurte på hvorfor jeg ikke kom.',
        'Ist das Fragewort selbst Subjekt, kommt «som» dazu: «Hvem ringte?» → Han spurte hvem som hadde ringt. «Hva skjedde?» → Hun spurte hva som hadde skjedd.',
        'Einleitungen: spørre (om), lure på (om), ville vite (om), lure på hvorfor …, Jeg vet ikke om …'],
       table=(['Direkt', 'Indirekt'], [['«Kommer du?»', 'om du kom'], ['«Hvor bor du?»', 'hvor du bodde'], ['«Hvorfor kom du ikke?»', 'hvorfor du ikke kom'], ['«Hvem ringte?»', 'hvem som hadde ringt'], ['«Hva skjedde?»', 'hva som hadde skjedd']]),
       ex=[('Hun spurte om jeg ville ha kaffe.', 'Sie fragte, ob ich Kaffee wolle.'), ('Jeg lurer på hvorfor han ikke svarer.', 'Ich frage mich, warum er nicht antwortet.'), ('Politiet ville vite hvem som hadde sett ulykken.', 'Die Polizei wollte wissen, wer den Unfall gesehen hatte.')],
       mistakes=[('Han spurte hvor bodde jeg.', 'Han spurte hvor jeg bodde.', 'Keine Inversion in indirekten Fragen.'), ('Hun spurte hvem hadde ringt.', 'Hun spurte hvem som hadde ringt.', 'Subjektfrage: hvem som.'), ('Han spurte hvis jeg var gift.', 'Han spurte om jeg var gift.', 'ob = om (nicht hvis).')])
L.verb('spørre', 'fragen', 'spør', 'spurte', 'har spurt', 'Hun spurte om jeg var sulten.', 'Sie fragte, ob ich hungrig sei.')
L.verb('lure på', 'sich fragen', 'lurer på', 'lurte på', 'har lurt på', 'Jeg lurer på om det blir regn.', 'Ich frage mich, ob es regnen wird.')
L.phrase('ville vite', 'wissen wollen', 'Hun ville vite hva det kostet.', 'Sie wollte wissen, was es kostet.')
L.noun('intervju', 'n', 'Interview, Vorstellungsgespräch', 'intervjuet', 'intervjuer', 'intervjuene', 'Hvordan gikk intervjuet?', 'Wie lief das Vorstellungsgespräch?')
L.noun('arbeidsgiver', 'm', 'Arbeitgeber(in)', 'arbeidsgiveren', 'arbeidsgivere', 'arbeidsgiverne', 'Arbeidsgiveren spurte om erfaring.', 'Der Arbeitgeber fragte nach Erfahrung.')
L.noun('erfaring', 'm', 'Erfahrung', 'erfaringen', 'erfaringer', 'erfaringene', 'Har du erfaring med salg?', 'Hast du Erfahrung im Verkauf?')
L.noun('styrke', 'm', 'Stärke', 'styrken', 'styrker', 'styrkene', 'Hva er dine styrker?', 'Was sind deine Stärken?')
L.noun('svakhet', 'm', 'Schwäche', 'svakheten', 'svakheter', 'svakhetene', 'De spurte om svakhetene mine.', 'Sie fragten nach meinen Schwächen.')
L.examples([('De spurte hvor lenge jeg hadde bodd i Norge.', 'Sie fragten, wie lange ich schon in Norwegen wohne.'), ('Jeg vet ikke om jeg har tid i morgen.', 'Ich weiß nicht, ob ich morgen Zeit habe.'),
            ('Hun lurte på hva som var galt.', 'Sie fragte sich, was los sei.'), ('Kan du si meg hvor toalettet er?', 'Kannst du mir sagen, wo die Toilette ist?'), ('Han spurte hvorfor jeg ikke hadde søkt tidligere.', 'Er fragte, warum ich mich nicht früher beworben hätte.')])
L.reading('Jobbintervjuet', [('I går hadde Amira jobbintervju i en bank. Hun forteller:', 'Gestern hatte Amira ein Vorstellungsgespräch in einer Bank. Sie erzählt:'),
                             ('«Først spurte de hvor lenge jeg hadde bodd i Norge, og om jeg hadde norsk utdanning.»', '«Zuerst fragten sie, wie lange ich schon in Norwegen wohne und ob ich eine norwegische Ausbildung habe.»'),
                             ('«Så ville de vite hvorfor jeg hadde sluttet i forrige jobb.»', '«Dann wollten sie wissen, warum ich meine letzte Stelle gekündigt hatte.»'),
                             ('«Det vanskeligste spørsmålet var hva som var min største svakhet.»', '«Die schwierigste Frage war, was meine größte Schwäche sei.»'),
                             ('«Til slutt spurte jeg om jeg kunne jobbe hjemmefra noen dager i uka. De sa at det var mulig.»', '«Zum Schluss fragte ich, ob ich ein paar Tage pro Woche von zu Hause arbeiten könne. Sie sagten, das sei möglich.»')],
          [('Was fragten sie zuerst?', ['Wie lange sie in Norwegen wohnt', 'Was sie verdienen will', 'Wann sie anfangen kann'], 'Wie lange sie in Norwegen wohnt'),
           ('Was war die schwierigste Frage?', ['Nach ihrer größten Schwäche', 'Nach ihrer Ausbildung', 'Nach dem Gehalt'], 'Nach ihrer größten Schwäche'),
           ('Was fragte Amira selbst?', ['Ob sie teilweise von zu Hause arbeiten kann', 'Wie viel sie verdient', 'Wann sie Urlaub hat'], 'Ob sie teilweise von zu Hause arbeiten kann')])
L.cw('Han spurte ___ jeg var gift.', 'Er fragte, ob ich verheiratet sei.', ['om', 'hvis', 'at'], 'om', 'B1-indirekte-sporsmal')
L.cw('Hun spurte hvor jeg ___.', 'Sie fragte, wo ich wohne.', ['bodde', 'bodde jeg', 'bor jeg'], 'bodde', 'B1-indirekte-sporsmal')
L.cw('Politiet ville vite hvem ___ hadde sett ulykken.', 'Die Polizei wollte wissen, wer den Unfall gesehen hatte.', ['som', 'at', 'om'], 'som', 'B1-indirekte-sporsmal')
L.cw('Jeg lurer på hvorfor han ___ svarer.', 'Ich frage mich, warum er nicht antwortet.', ['ikke', 'svarer ikke', 'ikke ikke'], 'ikke', 'B1-indirekte-sporsmal')
L.cw('Hun lurte på hva ___ var galt.', 'Sie fragte sich, was los sei.', ['som', 'det', 'at'], 'som', 'B1-indirekte-sporsmal')
L.cw('Kan du si meg hvor toalettet ___?', 'Kannst du mir sagen, wo die Toilette ist?', ['er', 'er det', 'var'], 'er', 'B1-indirekte-sporsmal')
L.fix('Han spurte hvor bodde jeg.', 'Han spurte hvor jeg bodde.', 'order', 'Keine Inversion.', 'B1-indirekte-sporsmal')
L.fix('Hun spurte hvem hadde spist kaken.', 'Hun spurte hvem som hadde spist kaken.', 'missing', 'Subjektfrage: hvem som.', 'B1-indirekte-sporsmal')
L.fix('Jeg vet ikke hvis han kommer.', 'Jeg vet ikke om han kommer.', 'word', '«ob» = om.', 'B1-indirekte-sporsmal')
L.mq('Hun spurte: «Har du barn?»', ['Hun spurte om jeg hadde barn.'], 'Gib die Frage indirekt wieder.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.mq('Han spurte: «Når begynner kurset?»', ['Han spurte når kurset begynte.'], 'Gib die Frage indirekt wieder.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.mq('De spurte: «Hvem har skrevet brevet?»', ['De spurte hvem som hadde skrevet brevet.'], 'Gib die Frage indirekt wieder.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.mq('Jeg spurte: «Hvorfor kom du ikke?»', ['Jeg spurte hvorfor han ikke kom.', 'Jeg spurte hvorfor hun ikke kom.', 'Jeg spurte hvorfor du ikke kom.', 'Jeg spurte hvorfor han ikke hadde kommet.', 'Jeg spurte hvorfor hun ikke hadde kommet.'], 'Gib die Frage indirekt wieder.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.tno('Ich weiß nicht, ob ich morgen Zeit habe.', ['Jeg vet ikke om jeg har tid i morgen.'], 'B1-indirekte-sporsmal')
L.tno('Sie wollte wissen, was es kostet.', ['Hun ville vite hva det kostet.', 'Hun ville vite hva det koster.'], 'B1-indirekte-sporsmal')
L.tno('Kannst du mir sagen, wann der Zug fährt?', ['Kan du si meg når toget går?'], 'B1-indirekte-sporsmal')
L.tde('Han spurte hvorfor jeg ikke hadde søkt tidligere.', ['Er fragte, warum ich mich nicht früher beworben hätte.', 'Er fragte, warum ich mich nicht früher beworben hatte.'], 'B1-indirekte-sporsmal')
L.word_in('Erfahrung', 'erfaring', None, 'B1-indirekte-sporsmal')
L.word_in('Schwäche', 'svakhet', None, 'B1-indirekte-sporsmal')
L.word_in('Stärke', 'styrke', None, 'B1-indirekte-sporsmal')
L.listen('Was wollten sie über die letzte Stelle wissen?', 'Så ville de vite hvorfor jeg hadde sluttet i forrige jobb.', ['Warum sie gekündigt hatte', 'Was sie verdient hatte', 'Wo die Firma war'], 'Warum sie gekündigt hatte')
L.listen('Was antworteten sie auf Amiras Frage?', 'De sa at det var mulig.', ['Dass es möglich sei', 'Dass es nicht gehe', 'Dass sie es später entscheiden'], 'Dass es möglich sei')
L.dict('Hun spurte om jeg ville ha kaffe.', 'Sie fragte, ob ich Kaffee wolle.')
L.dict('Politiet ville vite hvem som hadde sett ulykken.', 'Die Polizei wollte wissen, wer den Unfall gesehen hatte.')
L.open('Du hattest ein Gespräch (Vorstellungsgespräch, Arzt, Behörde). Erzähle, welche fünf Fragen man dir gestellt hat – alle indirekt (om / hvor / hvorfor / hva som …).',
       ['de spurte om', 'hun ville vite', 'han lurte på', 'hva som', 'hvorfor jeg ikke'],
       'Hos legen i går spurte legen først hva som var problemet. Hun ville vite hvor lenge jeg hadde hatt vondt i ryggen. Så spurte hun om jeg trente regelmessig. Hun lurte også på hvorfor jeg ikke hadde kommet tidligere. Til slutt spurte hun om jeg tok noen medisiner.',
       ['Keine Inversion.', 'om / som korrekt.', 'Zeitverschiebung.'])
L.speak('De spurte hvor lenge jeg hadde bodd i Norge, og om jeg snakket norsk.', 'Sie fragten, wie lange ich schon in Norwegen wohne und ob ich Norwegisch spreche.')
L.save()

# ---------------- L03 Aufforderungen ----------------
L = Lesson('B1-M09-L03', 'Hun ba meg om å vente: Bitten und Aufforderungen',
           ['Bitten und Aufforderungen indirekt wiedergeben', '«be om å», «be … om å», «si at … skulle» verwenden', 'Vorschläge und Ratschläge indirekt wiedergeben'], 'B1-M09-L02')
L.rule('B1-indirekte-oppfordring', 'Indirekte Aufforderungen und Vorschläge',
       ['Bitte: be (noen) om å + Infinitiv: «Vent litt!» → Hun ba meg (om) å vente. – be om + Substantiv: Han ba om hjelp.',
        'Befehl/Anweisung: si at … skulle: «Ring meg!» → Hun sa at jeg skulle ringe henne. – auch: si til noen at …',
        'Vorschlag: foreslå at …: «Skal vi gå på kino?» → Han foreslo at vi skulle gå på kino. / Han foreslo å gå på kino.',
        'Rat: anbefale / råde noen til å: Legen rådet meg til å slutte å røyke.',
        'Verbot: be noen om ikke å / be noen la være å: Hun ba oss om ikke å forstyrre. (auch: Hun ba oss la være å forstyrre.)'],
       table=(['Direkt', 'Indirekt'], [['«Vent!»', 'Hun ba meg (om) å vente.'], ['«Ring meg!»', 'Hun sa at jeg skulle ringe henne.'], ['«Skal vi spise ute?»', 'Han foreslo at vi skulle spise ute.'], ['«Du bør trene mer.»', 'Legen rådet meg til å trene mer.'], ['«Ikke rør!»', 'Han ba meg om ikke å røre.']]),
       ex=[('Sjefen ba meg om å skrive en rapport.', 'Der Chef bat mich, einen Bericht zu schreiben.'), ('Hun foreslo at vi skulle ta toget.', 'Sie schlug vor, dass wir den Zug nehmen.'), ('Læreren sa at vi skulle lese kapittel fem.', 'Die Lehrerin sagte, wir sollten Kapitel fünf lesen.')],
       mistakes=[('Hun ba meg vente å.', 'Hun ba meg (om) å vente.', 'be (om) å + Infinitiv.'), ('Han spurte meg å hjelpe.', 'Han ba meg om å hjelpe.', 'Bitten = be, nicht spørre.'), ('Legen rådet meg å trene.', 'Legen rådet meg til å trene.', 'råde til å.')])
L.verb('be', 'bitten', 'ber', 'ba', 'har bedt', 'Hun ba meg om å vente.', 'Sie bat mich zu warten.')
L.verb('foreslå', 'vorschlagen', 'foreslår', 'foreslo', 'har foreslått', 'Han foreslo en pause.', 'Er schlug eine Pause vor.')
L.verb('råde', 'raten', 'råder', 'rådet', 'har rådet', 'Hun rådet meg til å søke.', 'Sie riet mir, mich zu bewerben.')
L.verb('oppfordre', 'auffordern', 'oppfordrer', 'oppfordret', 'har oppfordret', 'Politiet oppfordrer folk til å holde seg hjemme.', 'Die Polizei fordert die Leute auf, zu Hause zu bleiben.')
L.verb('advare', 'warnen', 'advarer', 'advarte', 'har advart', 'De advarte oss mot isen.', 'Sie warnten uns vor dem Eis.')
L.phrase('la være å', 'es lassen, nicht tun', 'La være å røre!', 'Lass das Anfassen!')
L.noun('forslag', 'n', 'Vorschlag', 'forslaget', 'forslag', 'forslagene', 'Har du et bedre forslag?', 'Hast du einen besseren Vorschlag?')
L.noun('oppfordring', 'm', 'Aufforderung, Appell', 'oppfordringen', 'oppfordringer', 'oppfordringene', 'Etter oppfordring fra politiet …', 'Auf Aufforderung der Polizei …')
L.examples([('Hun ba oss om ikke å forstyrre.', 'Sie bat uns, nicht zu stören.'), ('Legen rådet meg til å ta det med ro.', 'Der Arzt riet mir, es ruhig angehen zu lassen.'),
            ('Politiet oppfordrer bilister til å kjøre forsiktig.', 'Die Polizei fordert Autofahrer auf, vorsichtig zu fahren.'), ('Han foreslo å utsette møtet.', 'Er schlug vor, die Besprechung zu verschieben.'), ('Meteorologene advarer mot sterk vind.', 'Die Meteorologen warnen vor starkem Wind.')])
L.dialog('Beskjeder fra sjefen', 'Nina kommt aus einer Besprechung zurück.', ('Ole', 'Nina'), [
    ('A', 'Hva sa sjefen på møtet?', 'Was hat der Chef in der Besprechung gesagt?'),
    ('B', 'Hun ba oss om å levere rapportene innen fredag.', 'Sie bat uns, die Berichte bis Freitag abzugeben.'),
    ('A', 'Fredag? Det rekker jeg ikke.', 'Freitag? Das schaffe ich nicht.'),
    ('B', 'Hun sa at vi skulle si fra hvis det ble et problem. Og hun foreslo at vi skulle jobbe sammen på din.', 'Sie sagte, wir sollten Bescheid sagen, wenn es ein Problem gibt. Und sie schlug vor, dass wir zusammen an deinem arbeiten.'),
    ('A', 'Det er et godt forslag. Noe mer?', 'Das ist ein guter Vorschlag. Noch etwas?'),
    ('B', 'Ja, hun ba oss om ikke å parkere i gården lenger.', 'Ja, sie bat uns, nicht mehr im Hof zu parken.')])
L.cw('Hun ba meg om ___ vente.', 'Sie bat mich zu warten.', ['å', '–', 'at'], 'å', 'B1-indirekte-oppfordring')
L.cw('Han ___ at vi skulle ta toget.', 'Er schlug vor, dass wir den Zug nehmen.', ['foreslo', 'foreslår', 'ba'], 'foreslo', 'B1-indirekte-oppfordring')
L.cw('Læreren sa at vi ___ lese kapittel fem.', 'Die Lehrerin sagte, wir sollten Kapitel fünf lesen.', ['skulle', 'skal', 'måtte å'], 'skulle', 'B1-indirekte-oppfordring')
L.cw('Legen rådet meg ___ å slutte å røyke.', 'Der Arzt riet mir, mit dem Rauchen aufzuhören.', ['til', 'om', 'for'], 'til', 'B1-indirekte-oppfordring')
L.cw('Hun ba oss om ___ å forstyrre.', 'Sie bat uns, nicht zu stören.', ['ikke', 'ingen', 'ikke å ikke'], 'ikke', 'B1-indirekte-oppfordring')
L.cw('De advarte oss ___ isen.', 'Sie warnten uns vor dem Eis.', ['mot', 'for', 'om'], 'mot', 'B1-indirekte-oppfordring')
L.fix('Han spurte meg å hjelpe ham.', 'Han ba meg om å hjelpe ham.', 'word', 'Bitten = be (om).', 'B1-indirekte-oppfordring')
L.fix('Legen rådet meg å trene mer.', 'Legen rådet meg til å trene mer.', 'missing', 'råde til å.', 'B1-indirekte-oppfordring')
L.mq('Mamma sa: «Rydd rommet ditt!»', ['Mamma sa at jeg skulle rydde rommet mitt.', 'Mamma ba meg om å rydde rommet mitt.', 'Mamma ba meg rydde rommet mitt.'], 'Gib die Aufforderung indirekt wieder.', 'Indirekt', 'B1-indirekte-oppfordring')
L.mq('Kari sa: «Skal vi grille i kveld?»', ['Kari foreslo at vi skulle grille i kveld.', 'Kari foreslo å grille i kveld.'], 'Gib den Vorschlag indirekt wieder.', 'Indirekt', 'B1-indirekte-oppfordring')
L.mq('Vakten sa: «Ikke ta bilder!»', ['Vakten ba oss om ikke å ta bilder.', 'Vakten sa at vi ikke skulle ta bilder.', 'Vakten ba meg om ikke å ta bilder.', 'Vakten sa at jeg ikke skulle ta bilder.'], 'Gib das Verbot indirekt wieder.', 'Indirekt', 'B1-indirekte-oppfordring')
L.tno('Der Chef bat mich, einen Bericht zu schreiben.', ['Sjefen ba meg om å skrive en rapport.', 'Sjefen ba meg skrive en rapport.'], 'B1-indirekte-oppfordring')
L.tno('Er schlug vor, die Besprechung zu verschieben.', ['Han foreslo å utsette møtet.', 'Han foreslo at vi skulle utsette møtet.', 'Han foreslo å flytte møtet.'], 'B1-indirekte-oppfordring')
L.tno('Die Meteorologen warnen vor starkem Wind.', ['Meteorologene advarer mot sterk vind.'], 'B1-indirekte-oppfordring')
L.tde('Politiet oppfordrer bilister til å kjøre forsiktig.', ['Die Polizei fordert Autofahrer auf, vorsichtig zu fahren.'], 'B1-indirekte-oppfordring')
L.vconj('be – Perfekt', 'unregelmäßig', ['har bedt'], 'B1-indirekte-oppfordring')
L.word_in('Vorschlag', 'forslag', None, 'B1-indirekte-oppfordring')
L.word_in('warnen', 'advare', None, 'B1-indirekte-oppfordring')
L.word_in('vorschlagen', 'foreslå', None, 'B1-indirekte-oppfordring')
L.listen('Bis wann sollen die Berichte fertig sein?', 'Hun ba oss om å levere rapportene innen fredag.', ['Bis Freitag', 'Bis Montag', 'Bis morgen'], 'Bis Freitag')
L.listen('Was sollen sie nicht mehr tun?', 'Hun ba oss om ikke å parkere i gården lenger.', ['Im Hof parken', 'Zu spät kommen', 'Von zu Hause arbeiten'], 'Im Hof parken')
L.dict('Sjefen ba meg om å skrive en rapport.', 'Der Chef bat mich, einen Bericht zu schreiben.')
L.dict('Legen rådet meg til å ta det med ro.', 'Der Arzt riet mir, es ruhig angehen zu lassen.')
L.message('Du warst bei einer Elternversammlung, dein Partner nicht. Schreibe ihm/ihr eine Nachricht, was die Lehrerin gesagt, gefragt, vorgeschlagen und worum sie gebeten hat (indirekte Rede, 5–7 Sätze).',
          ['hun sa at', 'hun ba oss om å', 'hun foreslo at', 'hun spurte om', 'hun rådet'],
          'Hei! Møtet var nyttig. Læreren sa at Emil er flink i matte, men at han snakker for mye i timene. Hun ba oss om å lese med ham hver kveld. Hun foreslo at klassen skulle dra på tur til Bygdøy i mai, og hun spurte om noen foreldre kunne bli med. Jeg sa at jeg kunne. Til slutt rådet hun alle til å sende barna med varme klær. Klem',
          ['Verschiedene Redeeinleitungen.', 'Zeitverschiebung, Infinitiv mit å.'], minWords=50)
L.speak('Sjefen ba oss om å levere rapportene innen fredag.', 'Der Chef bat uns, die Berichte bis Freitag abzugeben.')
L.save()
