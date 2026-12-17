import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Absätze, Verweise ----------------
L = Lesson('B1-M28-L01', 'Innledning, hoveddel, avslutning',
           ['Einen Text sinnvoll in Absätze gliedern', 'Mit Verweiswörtern (dette, denne, slike) Wiederholungen vermeiden', 'Einleitung und Schluss formulieren'], 'B1-M27-L03')
L.rule('B1-avsnitt', 'Textaufbau und Verweise',
       ['Aufbau: Innledning (Thema vorstellen, Frage stellen) – hoveddel (ein Gedanke pro Absatz, beginnt mit einem Themensatz) – avslutning (zusammenfassen, Meinung, Ausblick).',
        'Verweis auf einen ganzen Gedanken: dette / det: Mange flytter fra bygdene. Dette er et stort problem.',
        'denne/dette/disse + Substantiv (diese/r/s): Denne utviklingen … – Dette problemet … – Disse tallene …',
        'slik/sånn + Substantiv (solche): Slike problemer finnes overalt.',
        'Synonyme statt Wiederholung: bilen → kjøretøyet; Oslo → hovedstaden; Ibsen → forfatteren.',
        'Einleitungsformeln: I dag er … et aktuelt tema. – Mange lurer på om … Schluss: Til slutt vil jeg si at … – Alt i alt … – Kort sagt …'],
       table=(['Funktion', 'Ausdruck'], [['Einleitung', 'I dag er … et aktuelt tema.'], ['Verweis', 'Dette betyr at …'], ['Verweis + Nomen', 'Denne utviklingen …'], ['solche', 'Slike tiltak …'], ['Schluss', 'Kort sagt / Alt i alt …']]),
       ex=[('Stadig flere jobber hjemmefra. Dette har både fordeler og ulemper.', 'Immer mehr Menschen arbeiten von zu Hause. Das hat sowohl Vor- als auch Nachteile.'), ('Denne utviklingen startet under pandemien.', 'Diese Entwicklung begann während der Pandemie.'), ('Kort sagt: Vi må finne en balanse.', 'Kurz gesagt: Wir müssen ein Gleichgewicht finden.')],
       mistakes=[('Denne problemet …', 'Dette problemet …', 'Neutrum: dette.'), ('Disse tall …', 'Disse tallene …', 'Nach denne/dette/disse: bestimmte Form.'), ('Dette problem er stort.', 'Dette problemet er stort.', 'Bestimmte Form nach dette.')])
L.noun('innledning', 'm', 'Einleitung', 'innledningen', 'innledninger', 'innledningene', 'Innledningen skal vekke interesse.', 'Die Einleitung soll Interesse wecken.')
L.noun('hoveddel', 'm', 'Hauptteil', 'hoveddelen', 'hoveddeler', 'hoveddelene', 'Hoveddelen har tre avsnitt.', 'Der Hauptteil hat drei Absätze.')
L.noun('avslutning', 'm', 'Schluss', 'avslutningen', 'avslutninger', 'avslutningene', 'Avslutningen oppsummerer teksten.', 'Der Schluss fasst den Text zusammen.')
L.noun('avsnitt', 'n', 'Absatz', 'avsnittet', 'avsnitt', 'avsnittene', 'Skriv et nytt avsnitt for hver idé.', 'Schreib für jede Idee einen neuen Absatz.')
L.noun('utvikling', 'm', 'Entwicklung', 'utviklingen', 'utviklinger', 'utviklingene', 'Denne utviklingen er bekymringsfull.', 'Diese Entwicklung ist besorgniserregend.')
L.noun('tiltak', 'n', 'Maßnahme', 'tiltaket', 'tiltak', 'tiltakene', 'Slike tiltak koster penger.', 'Solche Maßnahmen kosten Geld.')
L.adj('aktuell', 'aktuell', 'aktuelt', 'aktuelle', 'Det er et aktuelt tema.', 'Das ist ein aktuelles Thema.')
L.adj('bekymringsfull', 'besorgniserregend', 'bekymringsfullt', 'bekymringsfulle', 'Situasjonen er bekymringsfull.', 'Die Situation ist besorgniserregend.')
L.phrase('kort sagt', 'kurz gesagt', 'Kort sagt: Det fungerer ikke.', 'Kurz gesagt: Es funktioniert nicht.')
L.phrase('til slutt vil jeg si', 'zum Schluss möchte ich sagen', 'Til slutt vil jeg si at jeg er optimistisk.', 'Zum Schluss möchte ich sagen, dass ich optimistisch bin.')
L.examples([('I dag er klimaendringer et svært aktuelt tema.', 'Heute ist der Klimawandel ein sehr aktuelles Thema.'), ('Mange unge flytter til byene. Dette fører til at bygdene blir tomme.', 'Viele junge Menschen ziehen in die Städte. Das führt dazu, dass die Dörfer leer werden.'),
            ('Disse tallene viser en klar tendens.', 'Diese Zahlen zeigen eine klare Tendenz.'), ('Slike problemer kan løses med bedre planlegging.', 'Solche Probleme können mit besserer Planung gelöst werden.'), ('Skriv et nytt avsnitt når du begynner på en ny idé.', 'Beginne einen neuen Absatz, wenn du mit einer neuen Idee anfängst.')])
L.reading('Fraflytting fra bygdene (elevtekst)', [('Mange norske bygder har færre innbyggere i dag enn for tretti år siden.', 'Viele norwegische Dörfer haben heute weniger Einwohner als vor dreißig Jahren.'),
                                                 ('Denne utviklingen har flere årsaker. For det første finnes det få jobber for høyt utdannede på landet.', 'Diese Entwicklung hat mehrere Ursachen. Erstens gibt es auf dem Land wenige Jobs für Hochqualifizierte.'),
                                                 ('For det andre ønsker mange unge å bo der det skjer noe. Dette gjelder særlig kultur og utdanning.', 'Zweitens wollen viele junge Menschen dort wohnen, wo etwas los ist. Das gilt besonders für Kultur und Bildung.'),
                                                 ('Konsekvensene er tydelige: Skoler blir lagt ned, og butikker stenger.', 'Die Folgen sind deutlich: Schulen werden geschlossen, und Geschäfte machen zu.'),
                                                 ('Noen kommuner prøver å snu trenden med billige tomter og gratis barnehage. Slike tiltak har hatt en viss effekt.', 'Einige Gemeinden versuchen, den Trend mit billigen Grundstücken und kostenlosem Kindergarten umzukehren. Solche Maßnahmen hatten eine gewisse Wirkung.'),
                                                 ('Kort sagt er fraflytting et stort problem, men det finnes løsninger.', 'Kurz gesagt ist Abwanderung ein großes Problem, aber es gibt Lösungen.')],
          [('Was ist die erste Ursache?', ['Wenige Jobs für Hochqualifizierte', 'Schlechtes Wetter', 'Hohe Mieten'], 'Wenige Jobs für Hochqualifizierte'),
           ('Welche Maßnahme wird genannt?', ['Billige Grundstücke', 'Höhere Steuern', 'Neue Autobahnen'], 'Billige Grundstücke'),
           ('Wie ist der Schluss?', ['Großes Problem, aber es gibt Lösungen', 'Es gibt keine Lösung', 'Kein Problem'], 'Großes Problem, aber es gibt Lösungen')])
L.cw('Mange jobber hjemme. ___ har fordeler og ulemper.', 'Viele arbeiten zu Hause. Das hat Vor- und Nachteile.', ['Dette', 'Denne', 'Disse'], 'Dette', 'B1-avsnitt')
L.cw('___ utviklingen startet i 2020.', 'Diese Entwicklung begann 2020.', ['Denne', 'Dette', 'Disse'], 'Denne', 'B1-avsnitt')
L.cw('___ tallene viser en klar tendens.', 'Diese Zahlen zeigen eine klare Tendenz.', ['Disse', 'Denne', 'Dette'], 'Disse', 'B1-avsnitt')
L.cw('___ tiltak koster mye penger.', 'Solche Maßnahmen kosten viel Geld.', ['Slike', 'Slik', 'Sånt'], 'Slike', 'B1-avsnitt')
L.cw('Dette ___ er vanskelig å løse.', 'Dieses Problem ist schwer zu lösen.', ['problemet', 'problem', 'problemer'], 'problemet', 'B1-avsnitt')
L.cw('___ sagt: Vi trenger flere lærere.', 'Kurz gesagt: Wir brauchen mehr Lehrer.', ['Kort', 'Kortere', 'Snart'], 'Kort', 'B1-avsnitt')
L.pick('Was gehört in die Einleitung?', ['Das Thema vorstellen und Interesse wecken', 'Alle Details und Zahlen', 'Eine Zusammenfassung'], 'Das Thema vorstellen und Interesse wecken', prompt='Textaufbau', rule='B1-avsnitt')
L.pick('Wann beginnt man einen neuen Absatz?', ['Bei einem neuen Gedanken', 'Nach jedem Satz', 'Nie'], 'Bei einem neuen Gedanken', prompt='Textaufbau', rule='B1-avsnitt')
L.fix('Denne problemet er stort.', 'Dette problemet er stort.', 'gender', 'Neutrum: dette.', 'B1-avsnitt')
L.fix('Disse tall er interessante.', 'Disse tallene er interessante.', 'form', 'Nach disse: bestimmte Form.', 'B1-avsnitt')
L.fix('Dette utvikling er bra.', 'Denne utviklingen er bra.', 'form', 'Maskulin: denne + bestimmte Form.', 'B1-avsnitt')
L.tno('Diese Entwicklung ist besorgniserregend.', ['Denne utviklingen er bekymringsfull.'], 'B1-avsnitt')
L.tno('Das ist ein aktuelles Thema.', ['Det er et aktuelt tema.', 'Dette er et aktuelt tema.'], 'B1-avsnitt')
L.tno('Schreib für jede Idee einen neuen Absatz.', ['Skriv et nytt avsnitt for hver idé.'], 'B1-avsnitt')
L.tde('Mange unge flytter til byene. Dette fører til at bygdene blir tomme.', ['Viele junge Menschen ziehen in die Städte. Das führt dazu, dass die Dörfer leer werden.'], 'B1-avsnitt')
L.word_in('Absatz', 'avsnitt', None, 'B1-avsnitt')
L.word_in('Maßnahme', 'tiltak', None, 'B1-avsnitt')
L.word_in('Einleitung', 'innledning', None, 'B1-avsnitt')
L.listen('Was versuchen einige Gemeinden?', 'Noen kommuner prøver å snu trenden med billige tomter og gratis barnehage.', ['Den Trend umzukehren', 'Mehr Steuern einzunehmen', 'Schulen zu schließen'], 'Den Trend umzukehren')
L.listen('Was gilt besonders?', 'Dette gjelder særlig kultur og utdanning.', ['Kultur und Bildung', 'Sport und Natur', 'Arbeit und Geld'], 'Kultur und Bildung')
L.dict('Denne utviklingen har flere årsaker.', 'Diese Entwicklung hat mehrere Ursachen.')
L.dict('Slike problemer kan løses med bedre planlegging.', 'Solche Probleme können mit besserer Planung gelöst werden.')
L.essay('Schreibe einen gegliederten Text (120–150 Wörter, drei Teile: Einleitung, Hauptteil mit zwei Absätzen, Schluss) zum Thema «Sollten Handys in der Schule verboten sein?». Benutze dette, denne/disse, slike und eine Einleitungs- und Schlussformel.',
        ['i dag er … et aktuelt tema', 'dette', 'denne', 'slike', 'kort sagt'],
        'I dag er mobilbruk i skolen et svært aktuelt tema. Mange skoler har allerede forbudt mobiler i timene. Er dette en god idé?\n\nPå den ene siden forstyrrer mobilen konsentrasjonen. Elevene sjekker meldinger og sosiale medier i stedet for å følge med. Denne distraksjonen kan gi dårligere resultater. Dessuten blir det mindre kontakt mellom elevene i friminuttene.\n\nPå den andre siden er mobilen et nyttig verktøy. Elevene kan søke informasjon, bruke ordbøker og lære å bruke teknologi på en fornuftig måte. Slike ferdigheter trenger de i arbeidslivet.\n\nKort sagt mener jeg at et totalforbud er for strengt. Skolen bør heller lage tydelige regler for når mobilen kan brukes.',
        ['Klare Gliederung.', 'Verweiswörter korrekt.', 'Kohärenz.'], minWords=120)
L.speak('Dette er et aktuelt tema. Denne utviklingen har flere årsaker.', 'Das ist ein aktuelles Thema. Diese Entwicklung hat mehrere Ursachen.')
L.save()

# ---------------- L02 Abwechslung im Satzbau ----------------
L = Lesson('B1-M28-L02', 'Variert språk: lebendig erzählen',
           ['Satzanfänge abwechslungsreich gestalten (Zeit, Ort, Nebensatz, Adverb)', 'Die Inversion nach jedem Satzanfang sicher anwenden', 'Kurze Sätze sinnvoll verbinden'], 'B1-M28-L01')
L.rule('B1-variasjon', 'Abwechslung im Satzbau',
       ['Nicht jeden Satz mit «Jeg …» oder «Vi …» beginnen! Abwechslung durch: Zeit (Neste morgen …), Ort (Utenfor huset …), Adverb (Heldigvis …, Plutselig …), Nebensatz (Da vi kom fram, …), Objekt (Den dagen glemmer jeg aldri.).',
        'Immer V2: Wenn etwas anderes als das Subjekt zuerst steht, kommt das Verb an zweite Stelle: Heldigvis HADDE vi regntøy. – Den dagen GLEMMER jeg aldri.',
        'Kurze Sätze verbinden: Vi gikk ut. Det regnet. → Vi gikk ut selv om det regnet. / Da vi gikk ut, begynte det å regne.',
        'Lebendige Verben statt «gå/være/ha»: gå → spasere, løpe, rusle (schlendern), skynde seg; si → rope, hviske, svare, spørre.',
        'Adverbien für Gefühl und Spannung: heldigvis (zum Glück), dessverre, plutselig, endelig, til alt hell (glücklicherweise), til vår overraskelse.'],
       table=(['Satzanfang', 'Beispiel (Verb an 2. Stelle)'], [['Zeit', 'Neste morgen våknet vi tidlig.'], ['Ort', 'På toppen satt en gammel mann.'], ['Adverb', 'Heldigvis hadde vi kart.'], ['Nebensatz', 'Da vi kom hjem, var det mørkt.'], ['Objekt', 'Den turen glemmer jeg aldri.']]),
       ex=[('Plutselig hørte vi en lyd bak oss.', 'Plötzlich hörten wir ein Geräusch hinter uns.'), ('Til vår overraskelse var hytta allerede varm.', 'Zu unserer Überraschung war die Hütte schon warm.'), ('Den kvelden glemmer jeg aldri.', 'Diesen Abend vergesse ich nie.')],
       mistakes=[('Heldigvis vi hadde kart.', 'Heldigvis hadde vi kart.', 'V2.'), ('Den dagen jeg glemmer aldri.', 'Den dagen glemmer jeg aldri.', 'V2 nach Objekt.'), ('Jeg gikk. Jeg så. Jeg kom.', 'Jeg gikk ut, og da jeg så …', 'Sätze verbinden.')])
L.verb('rusle', 'schlendern', 'rusler', 'ruslet', 'har ruslet', 'Vi ruslet langs stranda.', 'Wir schlenderten am Strand entlang.')
L.verb('skynde seg', 'sich beeilen', 'skynder seg', 'skyndte seg', 'har skyndt seg', 'Vi måtte skynde oss.', 'Wir mussten uns beeilen.')
L.verb('hviske', 'flüstern', 'hvisker', 'hvisket', 'har hvisket', 'Hun hvisket noe til meg.', 'Sie flüsterte mir etwas zu.')
L.verb('rope', 'rufen', 'roper', 'ropte', 'har ropt', 'Han ropte på hjelp.', 'Er rief um Hilfe.')
L.verb('våkne', 'aufwachen', 'våkner', 'våknet', 'har våknet', 'Jeg våknet av lyden.', 'Ich wachte von dem Geräusch auf.')
L.word('heldigvis', 'zum Glück', 'adv', 'Heldigvis gikk alt bra.', 'Zum Glück ging alles gut.')
L.word('endelig', 'endlich', 'adv', 'Endelig kom vi fram.', 'Endlich kamen wir an.')
L.phrase('til vår overraskelse', 'zu unserer Überraschung', 'Til vår overraskelse var butikken åpen.', 'Zu unserer Überraschung war der Laden offen.')
L.phrase('til alt hell', 'glücklicherweise', 'Til alt hell hadde vi med lommelykt.', 'Glücklicherweise hatten wir eine Taschenlampe dabei.')
L.noun('lyd', 'm', 'Geräusch, Laut', 'lyden', 'lyder', 'lydene', 'Hva var den lyden?', 'Was war das für ein Geräusch?')
L.examples([('Neste morgen våknet vi av at det regnet på taket.', 'Am nächsten Morgen wachten wir davon auf, dass es aufs Dach regnete.'), ('Ute i skogen hørte vi en ugle.', 'Draußen im Wald hörten wir eine Eule.'),
            ('Endelig var vi på toppen.', 'Endlich waren wir auf dem Gipfel.'), ('Mens vi spiste, begynte det å snø.', 'Während wir aßen, fing es an zu schneien.'), ('Det synet glemmer jeg aldri.', 'Diesen Anblick vergesse ich nie.')])
L.reading('Natta på hytta', [('Det var vår første tur til hytta i Jotunheimen.', 'Es war unser erster Ausflug zur Hütte in Jotunheimen.'),
                             ('Etter fem timers gåing kom vi endelig fram, slitne og våte.', 'Nach fünf Stunden Gehen kamen wir endlich an, müde und nass.'),
                             ('Til vår overraskelse var det allerede fyr i peisen.', 'Zu unserer Überraschung brannte schon ein Feuer im Kamin.'),
                             ('Midt på natta våknet jeg av en lyd utenfor.', 'Mitten in der Nacht wachte ich von einem Geräusch draußen auf.'),
                             ('Forsiktig gikk jeg bort til vinduet og så ut.', 'Vorsichtig ging ich zum Fenster und schaute hinaus.'),
                             ('Der, i månelyset, sto en stor reinsdyrflokk. Det synet glemmer jeg aldri.', 'Dort, im Mondlicht, stand eine große Rentierherde. Diesen Anblick vergesse ich nie.')],
          [('Wie lange gingen sie?', ['Fünf Stunden', 'Zwei Stunden', 'Einen Tag'], 'Fünf Stunden'),
           ('Was überraschte sie?', ['Es brannte schon ein Feuer.', 'Die Hütte war kaputt.', 'Es gab kein Wasser.'], 'Es brannte schon ein Feuer.'),
           ('Was sah die Person in der Nacht?', ['Rentiere', 'Einen Bären', 'Andere Wanderer'], 'Rentiere')])
L.cw('Heldigvis ___ vi regntøy.', 'Zum Glück hatten wir Regenkleidung.', ['hadde', 'vi hadde', 'har hatt vi'], 'hadde', 'B1-variasjon')
L.cw('Den dagen ___ jeg aldri.', 'Diesen Tag vergesse ich nie.', ['glemmer', 'jeg glemmer', 'glemte jeg'], 'glemmer', 'B1-variasjon')
L.cw('Plutselig ___ vi en lyd.', 'Plötzlich hörten wir ein Geräusch.', ['hørte', 'vi hørte', 'har hørt'], 'hørte', 'B1-variasjon')
L.cw('Vi ___ langs stranda i solnedgangen.', 'Wir schlenderten im Sonnenuntergang am Strand entlang.', ['ruslet', 'ropte', 'hvisket'], 'ruslet', 'B1-variasjon')
L.cw('Hun ___ noe i øret mitt.', 'Sie flüsterte mir etwas ins Ohr.', ['hvisket', 'ropte', 'ruslet'], 'hvisket', 'B1-variasjon')
L.cw('Vi måtte ___ oss for å rekke toget.', 'Wir mussten uns beeilen, um den Zug zu erreichen.', ['skynde', 'skynder', 'skyndte'], 'skynde', 'B1-variasjon')
L.build('Am nächsten Morgen wachten wir früh auf.', 'Neste morgen våknet vi tidlig .', ['vi våknet'], 'B1-variasjon')
L.build('Zum Glück hatten wir eine Karte.', 'Heldigvis hadde vi kart .', ['vi hadde'], 'B1-variasjon')
L.build('Als wir nach Hause kamen, war es dunkel.', 'Da vi kom hjem , var det mørkt .', ['det var'], 'B1-variasjon')
L.fix('Endelig vi kom fram.', 'Endelig kom vi fram.', 'order', 'V2.', 'B1-variasjon')
L.fix('Midt på natta jeg våknet.', 'Midt på natta våknet jeg.', 'order', 'V2.', 'B1-variasjon')
L.fix('Det synet jeg glemmer aldri.', 'Det synet glemmer jeg aldri.', 'order', 'V2 nach Objekt.', 'B1-variasjon')
L.mq('Vi gikk ut. Det regnet.', ['Vi gikk ut selv om det regnet.', 'Da vi gikk ut, regnet det.', 'Vi gikk ut, og det regnet.', 'Vi gikk ut mens det regnet.'], 'Verbinde die Sätze zu einem.', 'Satzverbindung', 'B1-variasjon')
L.mq('Jeg hadde kart. Det var heldig.', ['Heldigvis hadde jeg kart.'], 'Beginne mit «Heldigvis».', 'Satzanfang', 'B1-variasjon')
L.tno('Endlich waren wir auf dem Gipfel.', ['Endelig var vi på toppen.'], 'B1-variasjon')
L.tno('Zu unserer Überraschung war der Laden offen.', ['Til vår overraskelse var butikken åpen.'], 'B1-variasjon')
L.tno('Er rief um Hilfe.', ['Han ropte på hjelp.', 'Han ropte om hjelp.'], 'B1-variasjon')
L.tde('Mens vi spiste, begynte det å snø.', ['Während wir aßen, fing es an zu schneien.', 'Während wir aßen, begann es zu schneien.'], 'B1-variasjon')
L.word_in('flüstern', 'hviske', None, 'B1-variasjon')
L.word_in('schlendern', 'rusle', None, 'B1-variasjon')
L.word_in('aufwachen', 'våkne', None, 'B1-variasjon')
L.listen('Wie kamen sie an der Hütte an?', 'Vi kom endelig fram, slitne og våte.', ['Müde und nass', 'Fröhlich und trocken', 'Hungrig und kalt'], 'Müde und nass')
L.listen('Wann wachte die Person auf?', 'Midt på natta våknet jeg av en lyd utenfor.', ['Mitten in der Nacht', 'Am frühen Morgen', 'Am Abend'], 'Mitten in der Nacht')
L.dict('Til vår overraskelse var hytta allerede varm.', 'Zu unserer Überraschung war die Hütte schon warm.')
L.dict('Den kvelden glemmer jeg aldri.', 'Diesen Abend vergesse ich nie.')
L.essay('Schreibe eine Erzählung (120–150 Wörter) über einen unvergesslichen Tag (Reise, Ausflug, Fest). Beginne höchstens zwei Sätze mit «Jeg» oder «Vi». Benutze mindestens fünf verschiedene Satzanfänge (Zeit, Ort, Adverb, Nebensatz, Objekt) und drei lebendige Verben.',
        ['neste morgen', 'plutselig', 'heldigvis', 'da …', 'det … glemmer jeg aldri', 'rusle/rope/hviske'],
        'Det var en kald lørdag i februar. Klokka seks om morgenen ringte vekkerklokka, og en time senere satt vi på toget til Geilo. Ute var alt hvitt. Da vi kom fram, skinte sola fra en knallblå himmel. Hele dagen gikk vi på ski i fjellet. Midt på dagen tok vi pause ved et vann og grillet pølser. Plutselig begynte det å blåse kraftig. Heldigvis var det bare en kilometer igjen til hytta. Der satt vi foran peisen og spilte kort til langt på natt. Neste morgen ruslet vi rundt i landsbyen før vi tok toget hjem. Den helgen glemmer jeg aldri.',
        ['Variierte Satzanfänge.', 'V2 überall korrekt.', 'Lebendige Erzählung.'], minWords=120)
L.speak('Plutselig hørte vi en lyd. Heldigvis var det bare en elg.', 'Plötzlich hörten wir ein Geräusch. Zum Glück war es nur ein Elch.')
L.save()

# ---------------- L03 Zahlen und Statistik beschreiben ----------------
L = Lesson('B1-M28-L03', 'Tall og statistikk: en rapport',
           ['Diagramme und Statistiken auf Norwegisch beschreiben', 'Veränderungen ausdrücken (øke, synke, flere, færre)', 'Einen kurzen sachlichen Bericht schreiben'], 'B1-M28-L02')
L.rule('B1-statistikk', 'Statistiken beschreiben',
       ['Steigen: øke (økte), stige (steg), gå opp. Sinken: synke (sank), falle (falt), gå ned, minke. Gleich bleiben: holde seg stabil.',
        'Um wie viel: med: Prisen økte MED 10 prosent. Auf welchen Wert: til: Prisen økte TIL 50 kroner.',
        'flere/færre (zählbar) – mer/mindre (nicht zählbar): flere biler, færre elever; mer strøm, mindre vann.',
        'Anteil: andelen (der Anteil), halvparten, to av tre, hver tredje (jeder Dritte), et flertall (eine Mehrheit), et mindretall.',
        'Diagramm: Grafen viser … – Ifølge tabellen … – Fra 2010 til 2020 … – en kraftig/svak økning (starker/leichter Anstieg), en nedgang (Rückgang).',
        'Sachlich: keine Ich-Meinung im Hauptteil; Passiv und man sind häufig.'],
       table=(['Bewegung', 'Verb', 'Substantiv'], [['steigen', 'øke / stige', 'en økning'], ['sinken', 'synke / falle', 'en nedgang'], ['stabil', 'holde seg stabil', 'stabilitet'], ['Verdopplung', 'doble seg', 'en dobling'], ['Halbierung', 'halveres', 'en halvering']]),
       ex=[('Antall elbiler økte med 30 prosent fra 2022 til 2023.', 'Die Zahl der E-Autos stieg von 2022 bis 2023 um 30 Prozent.'), ('Hver tredje nordmann trener minst tre ganger i uka.', 'Jeder dritte Norweger trainiert mindestens dreimal pro Woche.'), ('Det er færre som røyker i dag enn før.', 'Es rauchen heute weniger Menschen als früher.')],
       mistakes=[('Prisen økte på 10 prosent.', 'Prisen økte med 10 prosent.', 'Um wie viel: med.'), ('mindre biler', 'færre biler', 'zählbar → færre.'), ('flere vann', 'mer vann', 'nicht zählbar → mer.')])
L.verb('øke', 'steigen, erhöhen', 'øker', 'økte', 'har økt', 'Prisene har økt mye.', 'Die Preise sind stark gestiegen.')
L.verb('synke', 'sinken', 'synker', 'sank', 'har sunket', 'Temperaturen sank til minus tjue.', 'Die Temperatur sank auf minus zwanzig.')
L.verb('minke', 'abnehmen, weniger werden', 'minker', 'minket', 'har minket', 'Antall fugler minker.', 'Die Zahl der Vögel nimmt ab.')
L.noun('økning', 'm', 'Anstieg, Zunahme', 'økningen', 'økninger', 'økningene', 'Det var en kraftig økning.', 'Es gab einen starken Anstieg.')
L.noun('nedgang', 'm', 'Rückgang', 'nedgangen', 'nedganger', 'nedgangene', 'Vi ser en nedgang i salget.', 'Wir sehen einen Rückgang beim Verkauf.')
L.noun('andel', 'm', 'Anteil', 'andelen', 'andeler', 'andelene', 'Andelen kvinner i ledelsen er 40 prosent.', 'Der Frauenanteil in der Führung beträgt 40 Prozent.')
L.noun('antall', 'n', 'Anzahl', 'antallet', 'antall', 'antallene', 'Antallet turister har doblet seg.', 'Die Zahl der Touristen hat sich verdoppelt.')
L.noun('flertall', 'n', 'Mehrheit', 'flertallet', 'flertall', 'flertallene', 'Et flertall stemte ja.', 'Eine Mehrheit stimmte mit Ja.')
L.noun('graf', 'm', 'Graph, Diagramm', 'grafen', 'grafer', 'grafene', 'Grafen viser utviklingen.', 'Der Graph zeigt die Entwicklung.')
L.word('færre', 'weniger (zählbar)', 'adj', 'Det er færre barn i klassen nå.', 'Es sind jetzt weniger Kinder in der Klasse.')
L.examples([('Grafen viser at antall turister har økt jevnt siden 2015.', 'Der Graph zeigt, dass die Zahl der Touristen seit 2015 gleichmäßig gestiegen ist.'), ('I 2020 var det en kraftig nedgang på grunn av pandemien.', '2020 gab es wegen der Pandemie einen starken Rückgang.'),
            ('Andelen som sykler til jobben, har holdt seg stabil.', 'Der Anteil derer, die mit dem Rad zur Arbeit fahren, ist stabil geblieben.'), ('To av tre spurte er fornøyde med kollektivtrafikken.', 'Zwei von drei Befragten sind mit dem öffentlichen Verkehr zufrieden.'), ('Strømprisen sank til 80 øre per kilowattime.', 'Der Strompreis sank auf 80 Øre pro Kilowattstunde.')])
L.reading('Rapport: Fritidsvaner blant unge', [('Ungdata-undersøkelsen viser hvordan norske ungdommer bruker fritiden sin.', 'Die Ungdata-Umfrage zeigt, wie norwegische Jugendliche ihre Freizeit verbringen.'),
                                               ('Andelen som bruker mer enn tre timer på skjerm hver dag, har økt fra 40 til 60 prosent på ti år.', 'Der Anteil derer, die täglich mehr als drei Stunden am Bildschirm verbringen, ist in zehn Jahren von 40 auf 60 Prozent gestiegen.'),
                                               ('Samtidig er det færre som drikker alkohol. Her ser vi en nedgang på nesten 20 prosentpoeng.', 'Gleichzeitig trinken weniger Alkohol. Hier sehen wir einen Rückgang um fast 20 Prozentpunkte.'),
                                               ('Antall unge som driver med organisert idrett, har holdt seg stabilt.', 'Die Zahl der Jugendlichen, die organisierten Sport treiben, ist stabil geblieben.'),
                                               ('Et flertall, to av tre, sier at de er fornøyde med livet sitt.', 'Eine Mehrheit, zwei von drei, sagt, dass sie mit ihrem Leben zufrieden ist.')],
          [('Wie hat sich die Bildschirmzeit entwickelt?', ['Von 40 auf 60 %', 'Von 60 auf 40 %', 'Unverändert'], 'Von 40 auf 60 %'),
           ('Was ist gesunken?', ['Alkoholkonsum', 'Sport', 'Zufriedenheit'], 'Alkoholkonsum'),
           ('Wie viele sind zufrieden?', ['Zwei von drei', 'Jeder Zehnte', 'Alle'], 'Zwei von drei')])
L.cw('Prisen økte ___ 10 prosent.', 'Der Preis stieg um 10 Prozent.', ['med', 'på', 'til'], 'med', 'B1-statistikk')
L.cw('Prisen økte ___ 50 kroner.', 'Der Preis stieg auf 50 Kronen.', ['til', 'med', 'på'], 'til', 'B1-statistikk')
L.cw('Det er ___ biler i sentrum nå.', 'Es sind jetzt weniger Autos im Zentrum.', ['færre', 'mindre', 'flere mindre'], 'færre', 'B1-statistikk')
L.cw('Vi bruker ___ strøm enn før.', 'Wir verbrauchen weniger Strom als früher.', ['mindre', 'færre', 'mindst'], 'mindre', 'B1-statistikk')
L.cw('Temperaturen ___ til minus tjue i natt.', 'Die Temperatur sank heute Nacht auf minus zwanzig.', ['sank', 'synket', 'sunket'], 'sank', 'B1-statistikk')
L.cw('Et ___ stemte ja.', 'Eine Mehrheit stimmte mit Ja.', ['flertall', 'flere', 'andel'], 'flertall', 'B1-statistikk')
L.vconj('synke – Präteritum', 'unregelmäßig', ['sank'], 'B1-statistikk')
L.vconj('synke – Perfekt', 'unregelmäßig', ['har sunket'], 'B1-statistikk')
L.vconj('øke – Perfekt', 'regelmäßig', ['har økt'], 'B1-statistikk')
L.fix('Antallet økte på 20 prosent.', 'Antallet økte med 20 prosent.', 'preposition', 'Um wie viel: med.', 'B1-statistikk')
L.fix('Det er mindre elever i år.', 'Det er færre elever i år.', 'word', 'Zählbar → færre.', 'B1-statistikk')
L.fix('Vi trenger flere vann.', 'Vi trenger mer vann.', 'word', 'Nicht zählbar → mer.', 'B1-statistikk')
L.mq('Prisene gikk opp.', ['Prisene økte.', 'Prisene steg.'], 'Ersetze «gikk opp» durch ein Verb.', 'Wortschatz', 'B1-statistikk')
L.mq('Salget gikk ned.', ['Salget sank.', 'Salget falt.', 'Salget minket.'], 'Ersetze «gikk ned» durch ein Verb.', 'Wortschatz', 'B1-statistikk')
L.tno('Jeder dritte Norweger fährt Ski.', ['Hver tredje nordmann går på ski.', 'Hver tredje nordmann står på ski.'], 'B1-statistikk')
L.tno('Es gab einen starken Anstieg.', ['Det var en kraftig økning.'], 'B1-statistikk')
L.tno('Der Graph zeigt die Entwicklung.', ['Grafen viser utviklingen.'], 'B1-statistikk')
L.tde('Andelen som sykler til jobben, har holdt seg stabil.', ['Der Anteil derer, die mit dem Rad zur Arbeit fahren, ist stabil geblieben.'], 'B1-statistikk')
L.word_in('Anteil', 'andel', None, 'B1-statistikk')
L.word_in('Rückgang', 'nedgang', None, 'B1-statistikk')
L.word_in('Anzahl', 'antall', None, 'B1-statistikk')
L.listen_in('Auf wie viel Prozent stieg der Anteil? (nur Zahl)', 'Andelen har økt fra 40 til 60 prosent.', ['60', '60 %', '60 prosent'])
L.listen('Was ist stabil geblieben?', 'Antall unge som driver med organisert idrett, har holdt seg stabilt.', ['Organisierter Sport', 'Bildschirmzeit', 'Alkoholkonsum'], 'Organisierter Sport')
L.dict('Antall elbiler økte med tretti prosent.', 'Die Zahl der E-Autos stieg um dreißig Prozent.')
L.dict('Det er færre som røyker i dag enn før.', 'Es rauchen heute weniger Menschen als früher.')
L.essay('Beschreibe diese (erfundene) Statistik in einem sachlichen Bericht (100–120 Wörter): «Fahrradfahrer in Oslo pro Tag: 2015 – 8 000; 2018 – 12 000; 2020 – 9 000; 2023 – 18 000. Anteil Frauen: konstant ca. 40 %.» Beschreibe die Entwicklung und nenne mögliche Gründe.',
        ['økte med', 'økte til', 'nedgang', 'holdt seg stabil', 'andelen', 'flere'],
        'Tabellen viser hvor mange som syklet i Oslo per dag mellom 2015 og 2023. I 2015 var det omtrent 8 000 syklister daglig. Fram til 2018 økte antallet med 50 prosent til 12 000. I 2020 var det en nedgang til 9 000. Dette skyldes sannsynligvis pandemien, da mange jobbet hjemmefra. Etter 2020 ser vi en kraftig økning: I 2023 syklet hele 18 000 personer hver dag, altså dobbelt så mange som i 2020. Mulige årsaker er nye sykkelveier og flere elsykler. Andelen kvinner har holdt seg stabil på rundt 40 prosent. Alt i alt viser tallene at sykkelen er blitt et viktig transportmiddel i Oslo.',
        ['Sachlicher Stil.', 'Präpositionen med/til korrekt.', 'Entwicklung vollständig beschrieben.'], minWords=100)
L.speak('Antallet økte med femti prosent, men andelen kvinner holdt seg stabil.', 'Die Anzahl stieg um fünfzig Prozent, aber der Frauenanteil blieb stabil.')
L.save()
