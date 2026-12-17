import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Komposita ----------------
L = Lesson('B1-M14-L01', 'Barnehage og arbeidsplass: Komposita',
           ['Zusammengesetzte Wörter bilden und verstehen', 'Das Genus eines Kompositums bestimmen', 'Fugenelemente (-s-, -e-) und Zusammenschreibung beachten'], 'B1-M13-L03')
L.rule('B1-sammensetning', 'Komposita',
       ['Wie im Deutschen: Bestimmungswort + Grundwort: barn + hage = barnehage (Kindergarten), sykkel + vei = sykkelvei.',
        'Das Genus richtet sich nach dem LETZTEN Teil: et hus → et sykehus; ei bok → ei lærebok; en plass → en arbeidsplass.',
        'Fugen: oft -s- (arbeidsplass, fødselsdag), manchmal -e- (barnehage, juletre, gravemaskin), oft nichts (bokhylle, kjøleskap). Es gibt keine sichere Regel – lerne Wörter mit Fuge.',
        'Komposita werden ZUSAMMEN geschrieben! Getrennt ändert sich die Bedeutung: røykfritt (rauchfrei) – røyk fritt (rauch frei = Rauchen erlaubt!). Dieser Fehler heißt «særskriving».',
        'Mehrteilig: sykehus + parkering + plass = sykehusparkeringsplass.'],
       table=(['Teile', 'Kompositum', 'Genus'], [['barn + hage', 'en barnehage', 'm (hage)'], ['arbeid + plass', 'en arbeidsplass', 'm (plass)'], ['lære + bok', 'ei lærebok', 'f (bok)'], ['syk(e) + hus', 'et sykehus', 'n (hus)'], ['kjøle + skap', 'et kjøleskap', 'n (skap)']]),
       ex=[('Barna går i barnehagen til klokka fire.', 'Die Kinder gehen bis vier Uhr in den Kindergarten.'), ('Vi har fått ny arbeidsplass i sentrum.', 'Wir haben einen neuen Arbeitsplatz im Zentrum.'), ('Her er det røykfritt.', 'Hier ist Rauchen verboten.')],
       mistakes=[('en sykehus', 'et sykehus', 'Genus nach dem letzten Teil (et hus).'), ('barne hage', 'barnehage', 'Komposita zusammenschreiben.'), ('arbeidplass', 'arbeidsplass', 'Fugen-s.')])
L.noun('barnehage', 'm', 'Kindergarten', 'barnehagen', 'barnehager', 'barnehagene', 'Hun jobber i en barnehage.', 'Sie arbeitet in einem Kindergarten.')
L.noun('arbeidsplass', 'm', 'Arbeitsplatz', 'arbeidsplassen', 'arbeidsplasser', 'arbeidsplassene', 'Fabrikken gir 200 arbeidsplasser.', 'Die Fabrik schafft 200 Arbeitsplätze.')
L.noun('sykehus', 'n', 'Krankenhaus', 'sykehuset', 'sykehus', 'sykehusene', 'Hun ligger på sykehuset.', 'Sie liegt im Krankenhaus.')
L.noun('fødselsdag', 'm', 'Geburtstag', 'fødselsdagen', 'fødselsdager', 'fødselsdagene', 'Gratulerer med fødselsdagen!', 'Herzlichen Glückwunsch zum Geburtstag!')
L.noun('kjøleskap', 'n', 'Kühlschrank', 'kjøleskapet', 'kjøleskap', 'kjøleskapene', 'Melka står i kjøleskapet.', 'Die Milch steht im Kühlschrank.')
L.noun('lærebok', 'f', 'Lehrbuch', 'læreboka', 'lærebøker', 'lærebøkene', 'Ta med læreboka i morgen.', 'Bring morgen das Lehrbuch mit.', defSgAlt='læreboken')
L.noun('juletre', 'n', 'Weihnachtsbaum', 'juletreet', 'juletrær', 'juletrærne', 'Vi pynter juletreet lille julaften.', 'Wir schmücken den Weihnachtsbaum am 23. Dezember.')
L.noun('sykkelvei', 'm', 'Radweg', 'sykkelveien', 'sykkelveier', 'sykkelveiene', 'Det er en ny sykkelvei langs fjorden.', 'Es gibt einen neuen Radweg am Fjord entlang.')
L.adj('røykfri', 'rauchfrei', 'røykfritt', 'røykfrie', 'Hotellet er helt røykfritt.', 'Das Hotel ist komplett rauchfrei.')
L.noun('særskriving', 'm', 'Getrenntschreibung (Fehler)', 'særskrivingen', 'særskrivinger', 'særskrivingene', 'Særskriving er en vanlig feil.', 'Getrenntschreibung ist ein häufiger Fehler.')
L.examples([('Kjøleskapet er tomt – vi må handle.', 'Der Kühlschrank ist leer – wir müssen einkaufen.'), ('Sykkelveien går helt til sentrum.', 'Der Radweg führt bis ins Zentrum.'),
            ('Vi feiret fødselsdagen hennes med bløtkake.', 'Wir feierten ihren Geburtstag mit Sahnetorte.'), ('Lærebøkene er dyre i år.', 'Die Lehrbücher sind dieses Jahr teuer.'), ('Pass på særskriving: «lammelår» og «lamme lår» er ikke det samme!', 'Achte auf Getrenntschreibung: «Lammkeule» und «gelähmte Oberschenkel» sind nicht dasselbe!')])
L.reading('Særskriving kan være morsomt', [('På norsk skriver man sammensatte ord i ett ord, akkurat som på tysk.', 'Im Norwegischen schreibt man zusammengesetzte Wörter in einem Wort, genau wie im Deutschen.'),
                                         ('Hvis man skriver dem hver for seg, kan betydningen endre seg helt.', 'Wenn man sie getrennt schreibt, kann sich die Bedeutung völlig ändern.'),
                                         ('Et kjent eksempel er et skilt på en restaurant: «Røyk fritt». Det betyr at man kan røyke – men de mente det motsatte!', 'Ein bekanntes Beispiel ist ein Schild in einem Restaurant: «Røyk fritt». Das bedeutet, man darf rauchen – aber sie meinten das Gegenteil!'),
                                         ('Et annet eksempel er «lammelår» (kjøtt) og «lamme lår» (bein som ikke kan bevege seg).', 'Ein anderes Beispiel ist «lammelår» (Fleisch) und «lamme lår» (Beine, die sich nicht bewegen können).'),
                                         ('Språkrådet har til og med laget en kampanje mot særskriving.', 'Der Sprachrat hat sogar eine Kampagne gegen Getrenntschreibung gemacht.')],
          [('Was bedeutet «Røyk fritt» wirklich?', ['Rauchen erlaubt', 'Rauchfrei', 'Rauchen kostenlos'], 'Rauchen erlaubt'),
           ('Was ist «lammelår»?', ['Lammkeule (Fleisch)', 'Gelähmte Beine', 'Ein Lammfell'], 'Lammkeule (Fleisch)'),
           ('Wer hat eine Kampagne gemacht?', ['Der Sprachrat', 'Die Restaurants', 'Die Schulen'], 'Der Sprachrat')])
L.cw('Barna går i ___.', 'Die Kinder gehen in den Kindergarten.', ['barnehagen', 'barne hagen', 'barnshagen'], 'barnehagen', 'B1-sammensetning')
L.cw('Hun ligger på ___.', 'Sie liegt im Krankenhaus.', ['sykehuset', 'sykehusen', 'syke huset'], 'sykehuset', 'B1-sammensetning')
L.cw('Fabrikken gir mange ___.', 'Die Fabrik schafft viele Arbeitsplätze.', ['arbeidsplasser', 'arbeidplasser', 'arbeids plasser'], 'arbeidsplasser', 'B1-sammensetning')
L.cw('Gratulerer med ___!', 'Herzlichen Glückwunsch zum Geburtstag!', ['fødselsdagen', 'fødseldagen', 'fødsels dagen'], 'fødselsdagen', 'B1-sammensetning')
L.cw('Melka står i ___.', 'Die Milch steht im Kühlschrank.', ['kjøleskapet', 'kjøleskapen', 'kjøle skapet'], 'kjøleskapet', 'B1-sammensetning')
L.pick('Welches Genus hat «sykehus»?', ['et (Neutrum)', 'en (Maskulinum)', 'ei (Femininum)'], 'et (Neutrum)', prompt='Genus', rule='B1-sammensetning')
L.pick('Welches Genus hat «lærebok»?', ['ei / en (Femininum)', 'et (Neutrum)', 'Es gibt keins.'], 'ei / en (Femininum)', prompt='Genus', rule='B1-sammensetning')
L.fix('Hotellet er røyk fritt.', 'Hotellet er røykfritt.', 'spelling', 'Komposita zusammenschreiben.', 'B1-sammensetning')
L.fix('Vi har en ny sykehus i byen.', 'Vi har et nytt sykehus i byen.', 'gender', 'Genus nach dem letzten Teil: et hus.', 'B1-sammensetning')
L.fix('Han har mistet arbeidplassen sin.', 'Han har mistet arbeidsplassen sin.', 'spelling', 'Fugen-s: arbeidsplass.', 'B1-sammensetning')
L.nform('juletre', 'unbestimmt Plural', ['juletrær'], 'B1-sammensetning')
L.nform('lærebok', 'unbestimmt Plural', ['lærebøker'], 'B1-sammensetning')
L.tno('Der Kühlschrank ist leer.', ['Kjøleskapet er tomt.'], 'B1-sammensetning')
L.tno('Es gibt einen neuen Radweg.', ['Det er en ny sykkelvei.', 'Det finnes en ny sykkelvei.'], 'B1-sammensetning')
L.tno('Wir schmücken den Weihnachtsbaum.', ['Vi pynter juletreet.'], 'B1-sammensetning')
L.tde('Pass på særskriving!', ['Achte auf Getrenntschreibung!', 'Pass auf, dass du nicht getrennt schreibst!'], 'B1-sammensetning')
L.word_in('Kindergarten', 'barnehage', None, 'B1-sammensetning')
L.word_in('Arbeitsplatz', 'arbeidsplass', None, 'B1-sammensetning')
L.word_in('Krankenhaus', 'sykehus', None, 'B1-sammensetning')
L.listen('Wie schreibt man Komposita?', 'På norsk skriver man sammensatte ord i ett ord.', ['In einem Wort', 'Mit Bindestrich', 'Getrennt'], 'In einem Wort')
L.listen('Was meinte das Restaurant mit seinem Schild?', 'Det betyr at man kan røyke – men de mente det motsatte!', ['Rauchen verboten', 'Rauchen erlaubt', 'Nur draußen rauchen'], 'Rauchen verboten')
L.dict('Barna går i barnehagen til klokka fire.', 'Die Kinder gehen bis vier Uhr in den Kindergarten.')
L.dict('Kjøleskapet er tomt, vi må handle.', 'Der Kühlschrank ist leer, wir müssen einkaufen.')
L.open('Bilde aus den Wörtern zehn Komposita und schreibe zu fünf davon einen Satz: arbeid, plass, bok, hylle, sykkel, vei, barn, hage, jul, tre, sko, butikk, kjøkken, bord, tog, stasjon.',
       ['bokhylle', 'kjøkkenbord', 'togstasjon', 'skobutikk', 'barnehage'],
       'bokhylle, kjøkkenbord, togstasjon, skobutikk, barnehage, sykkelvei, arbeidsplass, juletre, barnebok, hagebord. – Bokhylla mi er full av norske romaner. Vi spiser frokost ved kjøkkenbordet. Togstasjonen ligger fem minutter unna. Jeg kjøpte nye vintersko i skobutikken. Datteren min begynner i barnehagen i august.',
       ['Komposita zusammengeschrieben.', 'Genus richtig.'])
L.speak('Barna går i barnehagen, og jeg sykler til arbeidsplassen min.', 'Die Kinder gehen in den Kindergarten, und ich fahre mit dem Rad zu meinem Arbeitsplatz.')
L.save()

# ---------------- L02 Suffixe ----------------
L = Lesson('B1-M14-L02', 'Frihet, opplevelse, åpning: Suffixe',
           ['Substantive mit Suffixen (-het, -else, -ing, -sjon) bilden', 'Adjektive mit Suffixen (-lig, -som, -bar, -sk) erkennen', 'Das Genus aus dem Suffix ableiten'], 'B1-M14-L01')
L.rule('B1-suffiks', 'Suffixe für Substantive und Adjektive',
       ['-het (-heit/-keit): fri → frihet, sann → sannhet, ny → nyhet. Immer Maskulinum (en): en nyhet.',
        '-else: oppleve → opplevelse, bevege → bevegelse; Maskulinum: en opplevelse. Aber Achtung: forklare → forklaring, betale → betaling (nicht *-else).',
        '-ing / -ning (-ung): åpne → åpning, øve → øving, løse → løsning. Maskulinum/Femininum: en/ei løsning.',
        '-sjon (-tion): informasjon, situasjon, diskusjon – Maskulinum: en situasjon.',
        '-er (Person): lære → lærer, selge → selger, bake → baker. Plural -ere: lærere.',
        'Adjektive: -lig (vennlig, farlig), -som (morsom, sparsom), -bar (brukbar = brauchbar, lesbar), -sk (norsk, praktisk), -løs (arbeidsløs, håpløs = hoffnungslos).'],
       table=(['Suffix', 'Beispiel', 'Deutsch'], [['-het', 'frihet', 'Freiheit'], ['-else', 'opplevelse', 'Erlebnis'], ['-ing/-ning', 'løsning', 'Lösung'], ['-sjon', 'informasjon', 'Information'], ['-er', 'selger', 'Verkäufer'], ['-lig', 'farlig', 'gefährlich'], ['-bar', 'brukbar', 'brauchbar'], ['-løs', 'håpløs', 'hoffnungslos']]),
       ex=[('Har du hørt nyheten?', 'Hast du die Neuigkeit gehört?'), ('Vi fant en god løsning.', 'Wir fanden eine gute Lösung.'), ('Situasjonen er håpløs.', 'Die Situation ist hoffnungslos.')],
       mistakes=[('et nyhet', 'en nyhet', '-het ist immer Maskulinum.'), ('en forklarelse', 'en forklaring', 'forklare → forklaring.'), ('farlik', 'farlig', 'Suffix -lig.')])
L.noun('frihet', 'm', 'Freiheit', 'friheten', 'friheter', 'frihetene', 'Ytringsfrihet er viktig.', 'Meinungsfreiheit ist wichtig.')
L.noun('sannhet', 'm', 'Wahrheit', 'sannheten', 'sannheter', 'sannhetene', 'Fortell meg sannheten.', 'Sag mir die Wahrheit.')
L.noun('nyhet', 'm', 'Neuigkeit, Nachricht', 'nyheten', 'nyheter', 'nyhetene', 'Har du sett nyhetene?', 'Hast du die Nachrichten gesehen?')
L.noun('løsning', 'm', 'Lösung', 'løsningen', 'løsninger', 'løsningene', 'Det finnes alltid en løsning.', 'Es gibt immer eine Lösung.')
L.noun('åpning', 'm', 'Eröffnung; Öffnung', 'åpningen', 'åpninger', 'åpningene', 'Åpningen av museet er i mai.', 'Die Eröffnung des Museums ist im Mai.')
L.noun('betaling', 'm', 'Bezahlung', 'betalingen', 'betalinger', 'betalingene', 'Betaling skjer med kort.', 'Die Bezahlung erfolgt mit Karte.')
L.noun('selger', 'm', 'Verkäufer(in)', 'selgeren', 'selgere', 'selgerne', 'Selgeren var veldig hjelpsom.', 'Der Verkäufer war sehr hilfsbereit.')
L.adj('håpløs', 'hoffnungslos', 'håpløst', 'håpløse', 'Det er ikke håpløst.', 'Es ist nicht hoffnungslos.')
L.adj('brukbar', 'brauchbar', 'brukbart', 'brukbare', 'Sykkelen er gammel, men brukbar.', 'Das Fahrrad ist alt, aber brauchbar.')
L.adj('sparsom', 'sparsam', 'sparsomt', 'sparsomme', 'Hun er veldig sparsom.', 'Sie ist sehr sparsam.')
L.examples([('Ingen har fortalt meg sannheten.', 'Niemand hat mir die Wahrheit gesagt.'), ('Vi må finne en løsning før fredag.', 'Wir müssen bis Freitag eine Lösung finden.'),
            ('Åpningen av den nye broa ble feiret.', 'Die Eröffnung der neuen Brücke wurde gefeiert.'), ('Mange er arbeidsløse etter at fabrikken stengte.', 'Viele sind arbeitslos, nachdem die Fabrik geschlossen hat.'), ('Informasjonen finner du på nettsiden.', 'Die Informationen findest du auf der Webseite.')])
L.dialog('Problem på jobben', 'Zwei Kolleginnen besprechen eine schwierige Situation.', ('Tone', 'Ewa'), [
    ('A', 'Har du hørt nyheten? Kantina stenger på grunn av sparetiltak.', 'Hast du die Neuigkeit gehört? Die Kantine schließt wegen Sparmaßnahmen.'),
    ('B', 'Nei! Det er jo håpløst. Hvor skal vi spise?', 'Nein! Das ist ja hoffnungslos. Wo sollen wir essen?'),
    ('A', 'Ledelsen sier at de jobber med en løsning.', 'Die Leitung sagt, dass sie an einer Lösung arbeiten.'),
    ('B', 'Kanskje en matbil? Det ville vært en morsom opplevelse.', 'Vielleicht ein Foodtruck? Das wäre ein lustiges Erlebnis.'),
    ('A', 'God idé! Vi kan foreslå det på neste møte.', 'Gute Idee! Wir können es in der nächsten Besprechung vorschlagen.'),
    ('B', 'Ja, og vi trenger mer informasjon om budsjettet.', 'Ja, und wir brauchen mehr Informationen über das Budget.')])
L.cw('Har du hørt ___?', 'Hast du die Neuigkeit gehört?', ['nyheten', 'nyhetet', 'nyhet'], 'nyheten', 'B1-suffiks')
L.cw('Vi fant en god ___.', 'Wir fanden eine gute Lösung.', ['løsning', 'løselse', 'løshet'], 'løsning', 'B1-suffiks')
L.cw('Det var en fantastisk ___.', 'Es war ein fantastisches Erlebnis.', ['opplevelse', 'opplevning', 'opplevhet'], 'opplevelse', 'B1-suffiks')
L.cw('Situasjonen er ___.', 'Die Situation ist hoffnungslos.', ['håpløs', 'håplig', 'håpbar'], 'håpløs', 'B1-suffiks')
L.cw('Fortell meg ___!', 'Sag mir die Wahrheit!', ['sannheten', 'sanningen', 'sannelsen'], 'sannheten', 'B1-suffiks')
L.cw('Kan du gi meg en ___?', 'Kannst du mir eine Erklärung geben?', ['forklaring', 'forklarelse', 'forklarhet'], 'forklaring', 'B1-suffiks')
L.fix('Det er et god nyhet.', 'Det er en god nyhet.', 'gender', '-het ist Maskulinum.', 'B1-suffiks')
L.fix('Hun er veldig vennlik.', 'Hun er veldig vennlig.', 'spelling', 'Suffix -lig.', 'B1-suffiks')
L.mq('fri (Substantiv)', ['frihet', 'friheten', 'en frihet'], 'Bilde das Substantiv mit -het.', 'Wortbildung', 'B1-suffiks')
L.mq('åpne (Substantiv)', ['åpning', 'en åpning'], 'Bilde das Substantiv mit -ning.', 'Wortbildung', 'B1-suffiks')
L.mq('selge (Person)', ['selger', 'en selger'], 'Bilde die Personenbezeichnung.', 'Wortbildung', 'B1-suffiks')
L.mq('oppleve (Substantiv)', ['opplevelse', 'en opplevelse'], 'Bilde das Substantiv mit -else.', 'Wortbildung', 'B1-suffiks')
L.tno('Es gibt immer eine Lösung.', ['Det finnes alltid en løsning.', 'Det er alltid en løsning.'], 'B1-suffiks')
L.tno('Die Eröffnung ist im Mai.', ['Åpningen er i mai.'], 'B1-suffiks')
L.tno('Das Fahrrad ist alt, aber brauchbar.', ['Sykkelen er gammel, men brukbar.'], 'B1-suffiks')
L.tde('Mange er arbeidsløse etter at fabrikken stengte.', ['Viele sind arbeitslos, nachdem die Fabrik geschlossen hat.', 'Viele sind arbeitslos, seit die Fabrik geschlossen hat.'], 'B1-suffiks')
L.word_in('Freiheit', 'frihet', None, 'B1-suffiks')
L.word_in('Wahrheit', 'sannhet', None, 'B1-suffiks')
L.word_in('sparsam', 'sparsom', None, 'B1-suffiks')
L.listen('Warum schließt die Kantine?', 'Kantina stenger på grunn av sparetiltak.', ['Wegen Sparmaßnahmen', 'Wegen Renovierung', 'Wegen Personalmangel'], 'Wegen Sparmaßnahmen')
L.listen('Was schlägt Ewa vor?', 'Kanskje en matbil?', ['Einen Foodtruck', 'Ein Restaurant', 'Selbst kochen'], 'Einen Foodtruck')
L.dict('Vi må finne en løsning før fredag.', 'Wir müssen bis Freitag eine Lösung finden.')
L.dict('Informasjonen finner du på nettsiden.', 'Die Informationen findest du auf der Webseite.')
L.open('Bilde aus diesen Verben und Adjektiven Substantive und schreibe mit fünf davon je einen Satz: betale, løse, oppleve, åpne, forklare, sann, fri, ny, mulig, trygg.',
       ['betaling', 'løsning', 'opplevelse', 'frihet', 'trygghet'],
       'betaling, løsning, opplevelse, åpning, forklaring, sannhet, frihet, nyhet, mulighet, trygghet. – Betalingen må skje innen fredag. Turen til Lofoten var en fantastisk opplevelse. For meg betyr Norge frihet og natur. Det er en stor mulighet å få jobbe her. Barn trenger trygghet.',
       ['Suffixe richtig.', 'Genus richtig.'])
L.speak('Det var en fantastisk opplevelse, og vi fant en god løsning.', 'Es war ein fantastisches Erlebnis, und wir fanden eine gute Lösung.')
L.save()

# ---------------- L03 Präfixe ----------------
L = Lesson('B1-M14-L03', 'Uhøflig og misforstått: Präfixe',
           ['Negative Präfixe (u-, mis-, van-) benutzen', 'Präfixe wie gjen-, sam-, selv- verstehen', 'Gegenteile mit Präfixen bilden'], 'B1-M14-L02')
L.rule('B1-prefiks', 'Präfixe',
       ['u- (un-): høflig → uhøflig, vanlig → uvanlig, mulig → umulig, rettferdig → urettferdig, enig → uenig.',
        'mis- (miss-): forstå → misforstå (missverstehen), fornøyd → misfornøyd, bruke → misbruke.',
        'van- (abwertend, «schlecht», selten): vanskjøtte (vernachlässigen), vanry (schlechter Ruf).',
        'gjen- (wieder): gjenbruk (Wiederverwendung), gjenta (wiederholen), gjenkjenne (wiedererkennen).',
        'sam- (zusammen): samarbeid (Zusammenarbeit), samfunn (Gesellschaft), samboer (Lebenspartner).',
        'selv- (selbst): selvstendig (selbstständig), selvtillit (Selbstvertrauen), selvfølgelig.',
        'for- (oft ver-): forklare, forsvinne, forandre, forby.'],
       table=(['Wort', 'Gegenteil', 'Deutsch'], [['høflig', 'uhøflig', 'unhöflich'], ['mulig', 'umulig', 'unmöglich'], ['enig', 'uenig', 'uneinig'], ['forstå', 'misforstå', 'missverstehen'], ['fornøyd', 'misfornøyd', 'unzufrieden'], ['avhengig', 'uavhengig', 'unabhängig']]),
       ex=[('Det var uhøflig å ikke svare.', 'Es war unhöflich, nicht zu antworten.'), ('Jeg tror du har misforstått meg.', 'Ich glaube, du hast mich missverstanden.'), ('Vi er opptatt av gjenbruk.', 'Uns ist Wiederverwendung wichtig.')],
       mistakes=[('ikkehøflig', 'uhøflig', 'Präfix u-.'), ('Jeg forstod deg mis.', 'Jeg misforsto deg.', 'Präfix gehört zum Verb.'), ('unmulig', 'umulig', 'Präfix u-, nicht un-.')])
L.adj('uhøflig', 'unhöflich', 'uhøflig', 'uhøflige', 'Det er uhøflig å avbryte.', 'Es ist unhöflich zu unterbrechen.')
L.adj('umulig', 'unmöglich', 'umulig', 'umulige', 'Det er umulig å få billetter.', 'Es ist unmöglich, Karten zu bekommen.')
L.adj('uenig', 'anderer Meinung', 'uenig', 'uenige', 'Jeg er uenig med deg.', 'Ich bin anderer Meinung als du.')
L.adj('urettferdig', 'ungerecht', 'urettferdig', 'urettferdige', 'Det er urettferdig!', 'Das ist ungerecht!')
L.adj('misfornøyd', 'unzufrieden', 'misfornøyd', 'misfornøyde', 'Kundene var misfornøyde.', 'Die Kunden waren unzufrieden.')
L.adj('selvstendig', 'selbstständig', 'selvstendig', 'selvstendige', 'Hun er veldig selvstendig.', 'Sie ist sehr selbstständig.')
L.adj('uavhengig', 'unabhängig', 'uavhengig', 'uavhengige', 'Norge ble uavhengig i 1905.', 'Norwegen wurde 1905 unabhängig.')
L.verb('misforstå', 'missverstehen', 'misforstår', 'misforsto', 'har misforstått', 'Ikke misforstå meg!', 'Versteh mich nicht falsch!')
L.mass('gjenbruk', 'm', 'Wiederverwendung, Recycling', 'Gjenbruk er bra for miljøet.', 'Wiederverwendung ist gut für die Umwelt.')
L.noun('samboer', 'm', 'Lebenspartner(in)', 'samboeren', 'samboere', 'samboerne', 'Samboeren min heter Lars.', 'Mein Lebenspartner heißt Lars.')
L.mass('selvtillit', 'm', 'Selbstvertrauen', 'Hun har god selvtillit.', 'Sie hat ein gutes Selbstvertrauen.')
L.examples([('Det er helt umulig å parkere i sentrum.', 'Es ist völlig unmöglich, im Zentrum zu parken.'), ('Vi er uenige om mye, men vi er gode venner.', 'Wir sind uns in vielem uneinig, aber wir sind gute Freunde.'),
            ('Mange er misfornøyde med de nye reglene.', 'Viele sind mit den neuen Regeln unzufrieden.'), ('Jeg kjøper nesten alle klærne mine på gjenbruk.', 'Ich kaufe fast alle meine Kleider secondhand.'), ('Samboeren min og jeg har bodd sammen i fem år.', 'Mein Lebenspartner und ich wohnen seit fünf Jahren zusammen.')])
L.reading('Samboerskap i Norge', [('I Norge er det svært vanlig å bo sammen uten å være gift.', 'In Norwegen ist es sehr üblich, zusammenzuleben, ohne verheiratet zu sein.'),
                                  ('Over halvparten av alle barn blir født av foreldre som er samboere.', 'Über die Hälfte aller Kinder wird von Eltern geboren, die unverheiratet zusammenleben.'),
                                  ('Mange synes det er unødvendig å gifte seg, og det er ikke uvanlig å være samboere i tjue år.', 'Viele finden es unnötig zu heiraten, und es ist nicht ungewöhnlich, zwanzig Jahre unverheiratet zusammenzuleben.'),
                                  ('Men samboere har ikke de samme rettighetene som ektefeller, for eksempel når det gjelder arv.', 'Aber unverheiratete Paare haben nicht dieselben Rechte wie Ehepartner, zum Beispiel beim Erbe.'),
                                  ('Det er derfor lurt å skrive en samboeravtale – selv om mange synes det er uromantisk.', 'Deshalb ist es klug, einen Partnerschaftsvertrag zu schreiben – auch wenn viele das unromantisch finden.')],
          [('Wie viele Kinder haben unverheiratete Eltern?', ['Über die Hälfte', 'Etwa ein Viertel', 'Fast keine'], 'Über die Hälfte'),
           ('Wo haben samboere weniger Rechte?', ['Beim Erbe', 'Bei der Steuer', 'Beim Wohnen'], 'Beim Erbe'),
           ('Was wird empfohlen?', ['Einen Partnerschaftsvertrag', 'Schnell zu heiraten', 'Getrennt zu wohnen'], 'Einen Partnerschaftsvertrag')])
L.cw('Det er ___ å avbryte.', 'Es ist unhöflich zu unterbrechen.', ['uhøflig', 'ikke høflig', 'mishøflig'], 'uhøflig', 'B1-prefiks')
L.cw('Jeg tror du har ___ meg.', 'Ich glaube, du hast mich missverstanden.', ['misforstått', 'uforstått', 'forstått mis'], 'misforstått', 'B1-prefiks')
L.cw('Det er ___ å få billetter.', 'Es ist unmöglich, Karten zu bekommen.', ['umulig', 'unmulig', 'mismulig'], 'umulig', 'B1-prefiks')
L.cw('Kundene var ___.', 'Die Kunden waren unzufrieden.', ['misfornøyde', 'ufornøyde', 'misfornøyd'], 'misfornøyde', 'B1-prefiks')
L.cw('Jeg er ___ med deg.', 'Ich bin anderer Meinung als du.', ['uenig', 'misenig', 'ikke enig ikke'], 'uenig', 'B1-prefiks')
L.cw('Norge ble ___ i 1905.', 'Norwegen wurde 1905 unabhängig.', ['uavhengig', 'avhengig', 'misavhengig'], 'uavhengig', 'B1-prefiks')
L.fix('Det er unmulig.', 'Det er umulig.', 'spelling', 'Präfix u-.', 'B1-prefiks')
L.fix('Han var veldig ikke høflig.', 'Han var veldig uhøflig.', 'word', 'Gegenteil mit u-.', 'B1-prefiks')
L.mq('vanlig (Gegenteil)', ['uvanlig'], 'Bilde das Gegenteil.', 'Gegenteil', 'B1-prefiks')
L.mq('rettferdig (Gegenteil)', ['urettferdig'], 'Bilde das Gegenteil.', 'Gegenteil', 'B1-prefiks')
L.mq('forstå (falsch verstehen)', ['misforstå'], 'Bilde das Verb mit Präfix.', 'Präfix', 'B1-prefiks')
L.tno('Versteh mich nicht falsch!', ['Ikke misforstå meg!'], 'B1-prefiks')
L.tno('Das ist ungerecht!', ['Det er urettferdig!'], 'B1-prefiks')
L.tno('Sie hat ein gutes Selbstvertrauen.', ['Hun har god selvtillit.'], 'B1-prefiks')
L.tde('Jeg kjøper nesten alle klærne mine på gjenbruk.', ['Ich kaufe fast alle meine Kleider secondhand.', 'Ich kaufe fast alle meine Kleider gebraucht.'], 'B1-prefiks')
L.word_in('selbstständig', 'selvstendig', None, 'B1-prefiks')
L.word_in('Lebenspartner', 'samboer', None, 'B1-prefiks')
L.word_in('unabhängig', 'uavhengig', None, 'B1-prefiks')
L.listen('Was ist in Norwegen üblich?', 'I Norge er det svært vanlig å bo sammen uten å være gift.', ['Unverheiratet zusammenzuleben', 'Früh zu heiraten', 'Allein zu wohnen'], 'Unverheiratet zusammenzuleben')
L.listen('Wie finden viele einen Partnerschaftsvertrag?', 'Selv om mange synes det er uromantisk.', ['Unromantisch', 'Notwendig', 'Teuer'], 'Unromantisch')
L.dict('Det var uhøflig å ikke svare.', 'Es war unhöflich, nicht zu antworten.')
L.dict('Mange er misfornøyde med de nye reglene.', 'Viele sind mit den neuen Regeln unzufrieden.')
L.essay('Was findest du in deinem Alltag oder in Norwegen ungewöhnlich, unhöflich, ungerecht oder unmöglich? Schreibe 80–100 Wörter mit mindestens sechs Wörtern mit Präfix (u-, mis-, sam-, selv-, gjen-).',
        ['uvanlig', 'uhøflig', 'urettferdig', 'umulig', 'misforstått', 'selvfølgelig'],
        'Da jeg kom til Norge, var mye uvanlig for meg. For eksempel syntes jeg det var uhøflig at folk ikke sa «unnskyld» når de gikk forbi meg på bussen. Senere forsto jeg at jeg hadde misforstått: Nordmenn er ikke uhøflige, de er bare stille. Det jeg synes er urettferdig, er at det er nesten umulig å finne en leilighet uten å ha fast jobb. Men jeg elsker gjenbruksbutikkene, og samarbeidet på jobben fungerer veldig bra. Selvfølgelig savner jeg brødet hjemmefra!',
        ['Präfixwörter korrekt.', 'Zusammenhängender Text.'], minWords=80)
L.speak('Det er ikke uhøflig, du har bare misforstått.', 'Das ist nicht unhöflich, du hast es nur missverstanden.')
L.save()
