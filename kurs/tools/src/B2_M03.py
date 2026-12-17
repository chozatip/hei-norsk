import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Perfektum vs. preteritum im Text ----------------
L = Lesson('B2-M03-L01', 'Har skjedd eller skjedde? Zeiten in Nachrichten',
           ['Den Wechsel von Perfekt zu Präteritum in Nachrichtentexten verstehen', 'Perfekt für Ergebnis und Neuigkeit, Präteritum für abgeschlossene Ereignisse bewusst einsetzen', 'Typische Zeitfehler deutschsprachiger Lernender vermeiden'], 'B2-M02-L03')
L.rule('B2-perf-pret-stil', 'Perfekt und Präteritum stilistisch',
       ['Im Norwegischen ist der Unterschied strenger als im Deutschen: Präteritum, sobald ein Zeitpunkt in der Vergangenheit genannt oder mitgedacht wird (i går, i 2019, da jeg var liten).',
        'Perfekt, wenn das Ergebnis jetzt wichtig ist oder kein Zeitpunkt genannt wird: Det har skjedd en ulykke. – Jeg har mistet nøkkelen.',
        'Nachrichten beginnen typisch mit Perfekt (die Neuigkeit) und wechseln dann ins Präteritum (die Details): «Det har brent i Bergen sentrum. Brannen startet rundt klokka tre i natt.»',
        'Perfekt auch für Erfahrungen im Leben: Har du vært i Tromsø? – Ja, jeg var der i fjor.',
        'Mit «siden» (seit) und «i + Zeitraum» bis jetzt steht Perfekt: Jeg har bodd her i fem år (und wohne noch hier). Präteritum: Jeg bodde der i fem år (vorbei).',
        'Deutsche Lernende sagen oft «Jeg har vært der i går» – falsch: Jeg var der i går.'],
       table=(['Situation', 'Zeit', 'Beispiel'], [['Neuigkeit, Ergebnis', 'Perfekt', 'Regjeringen har gått av.'], ['Details, Zeitpunkt', 'Präteritum', 'Statsministeren ga beskjed i går kveld.'], ['Erfahrung', 'Perfekt', 'Jeg har aldri sett nordlys.'], ['bis jetzt', 'Perfekt', 'Vi har vært gift i ti år.'], ['abgeschlossen', 'Präteritum', 'Vi var gift i ti år.']]),
       ex=[('Det har vært et jordskjelv i Japan. Skjelvet skjedde like etter midnatt.', 'In Japan hat es ein Erdbeben gegeben. Das Beben ereignete sich kurz nach Mitternacht.'),
           ('Jeg har bodd i Norge siden 2020.', 'Ich wohne seit 2020 in Norwegen.'),
           ('Hun jobbet i banken i tolv år.', 'Sie hat zwölf Jahre in der Bank gearbeitet (jetzt nicht mehr).')],
       mistakes=[('Jeg har vært der i går.', 'Jeg var der i går.', 'Zeitpunkt → Präteritum.'), ('Jeg bor her siden 2020.', 'Jeg har bodd her siden 2020.', 'seit + bis jetzt → Perfekt.'), ('Brannen har startet klokka tre i natt.', 'Brannen startet klokka tre i natt.', 'Detail mit Zeitpunkt → Präteritum.')])
L.verb('brenne', 'brennen', 'brenner', 'brant', 'har brent', 'Det brant i et hus på Grünerløkka.', 'In einem Haus in Grünerløkka hat es gebrannt.')
L.verb('melde', 'melden', 'melder', 'meldte', 'har meldt', 'Politiet melder om glatte veier.', 'Die Polizei meldet glatte Straßen.')
L.verb('evakuere', 'evakuieren', 'evakuerer', 'evakuerte', 'har evakuert', 'Femti beboere ble evakuert.', 'Fünfzig Bewohner wurden evakuiert.')
L.verb('omkomme', 'ums Leben kommen', 'omkommer', 'omkom', 'har omkommet', 'Ingen omkom i ulykken.', 'Niemand kam bei dem Unfall ums Leben.')
L.verb('skade', 'verletzen, beschädigen', 'skader', 'skadet', 'har skadet', 'To personer ble lettere skadet.', 'Zwei Personen wurden leicht verletzt.')
L.noun('brann', 'm', 'Brand, Feuer', 'brannen', 'branner', 'brannene', 'Brannen ble slukket etter to timer.', 'Der Brand wurde nach zwei Stunden gelöscht.')
L.noun('beboer', 'm', 'Bewohner(in)', 'beboeren', 'beboere', 'beboerne', 'Beboerne fikk ikke dra hjem.', 'Die Bewohner durften nicht nach Hause.')
L.noun('jordskjelv', 'n', 'Erdbeben', 'jordskjelvet', 'jordskjelv', 'jordskjelvene', 'Jordskjelvet var kraftig.', 'Das Erdbeben war stark.')
L.noun('nødetat', 'm', 'Rettungsdienst (Polizei, Feuerwehr, Notarzt)', 'nødetaten', 'nødetater', 'nødetatene', 'Alle nødetatene rykket ut.', 'Alle Rettungsdienste rückten aus.')
L.phrase('rykke ut', 'ausrücken (Einsatzkräfte)', 'Brannvesenet rykket ut klokka 03.10.', 'Die Feuerwehr rückte um 03.10 Uhr aus.')
L.examples([('Det har gått et snøras i Lyngen. Raset gikk i tolvtiden.', 'In Lyngen ist eine Lawine abgegangen. Die Lawine ging gegen zwölf Uhr ab.'),
            ('Har du noen gang vært på Svalbard?', 'Warst du schon einmal auf Spitzbergen?'),
            ('Ja, jeg var der i 2018.', 'Ja, ich war 2018 dort.'),
            ('Vi har kjent hverandre i tjue år.', 'Wir kennen uns seit zwanzig Jahren.'),
            ('Han bodde i Paris i tre år før han flyttet hjem.', 'Er wohnte drei Jahre in Paris, bevor er nach Hause zog.')])
L.reading('Brann i sentrum', [('Det har brent i en bygård i Trondheim sentrum i natt.', 'In der Nacht hat es in einem Mietshaus in der Innenstadt von Trondheim gebrannt.'),
                              ('Nødetatene fikk melding om brannen klokka 02.40.', 'Die Rettungsdienste erhielten die Meldung über den Brand um 02.40 Uhr.'),
                              ('Femten beboere ble evakuert, og to personer ble sendt til legevakten med lettere skader.', 'Fünfzehn Bewohner wurden evakuiert, und zwei Personen wurden mit leichten Verletzungen in die Notaufnahme gebracht.'),
                              ('Brannvesenet hadde kontroll over brannen etter halvannen time.', 'Die Feuerwehr hatte den Brand nach anderthalb Stunden unter Kontrolle.'),
                              ('Politiet vet ennå ikke hva som har forårsaket brannen.', 'Die Polizei weiß noch nicht, was den Brand verursacht hat.')],
          [('Wann kam die Meldung?', ['Um 02.40 Uhr', 'Um 12.40 Uhr', 'Am Morgen'], 'Um 02.40 Uhr'),
           ('Wie viele Bewohner wurden evakuiert?', ['Fünfzehn', 'Fünfzig', 'Zwei'], 'Fünfzehn'),
           ('Warum steht im letzten Satz Perfekt (har forårsaket)?', ['Es gibt keinen Zeitpunkt; das Ergebnis ist jetzt wichtig.', 'Weil es die Zukunft ist.', 'Weil es ein Nebensatz ist.'], 'Es gibt keinen Zeitpunkt; das Ergebnis ist jetzt wichtig.')])
L.cw('Jeg ___ i Bergen i går.', 'Ich war gestern in Bergen.', ['var', 'har vært', 'er'], 'var', 'B2-perf-pret-stil')
L.cw('Vi ___ her siden 2015.', 'Wir wohnen seit 2015 hier.', ['har bodd', 'bor', 'bodde'], 'har bodd', 'B2-perf-pret-stil')
L.cw('Det ___ en ulykke på E39.', 'Auf der E39 hat sich ein Unfall ereignet.', ['har skjedd', 'skjer', 'skjedde i morgen'], 'har skjedd', 'B2-perf-pret-stil')
L.cw('Ulykken ___ like etter klokka sju.', 'Der Unfall passierte kurz nach sieben Uhr.', ['skjedde', 'har skjedd', 'skjer'], 'skjedde', 'B2-perf-pret-stil')
L.cw('___ du noen gang sett nordlys?', 'Hast du je Nordlicht gesehen?', ['Har', 'Så', 'Er'], 'Har', 'B2-perf-pret-stil')
L.cw('Hun ___ i banken i tolv år, men nå er hun pensjonist.', 'Sie arbeitete zwölf Jahre in der Bank, jetzt ist sie Rentnerin.', ['jobbet', 'har jobbet', 'jobber'], 'jobbet', 'B2-perf-pret-stil')
L.tense('Jeg mister nøkkelen. (Ergebnis jetzt wichtig)', 'Perfekt', ['Jeg har mistet nøkkelen.'], 'B2-perf-pret-stil')
L.tense('Vi flytter hit i 2019. (Zeitpunkt)', 'Präteritum', ['Vi flyttet hit i 2019.'], 'B2-perf-pret-stil')
L.tense('Brannvesenet rykker ut klokka tre. (Detail im Bericht)', 'Präteritum', ['Brannvesenet rykket ut klokka tre.'], 'B2-perf-pret-stil')
L.fix('Jeg har vært på kino i går.', 'Jeg var på kino i går.', 'form', 'i går → Präteritum.', 'B2-perf-pret-stil')
L.fix('Jeg kjenner ham siden skolen.', 'Jeg har kjent ham siden skolen.', 'form', 'siden + bis jetzt → Perfekt.', 'B2-perf-pret-stil')
L.fix('Da jeg har vært liten, bodde vi i Bodø.', 'Da jeg var liten, bodde vi i Bodø.', 'form', 'da + Vergangenheit → Präteritum.', 'B2-perf-pret-stil')
L.fix('Brannen har startet klokka tre i natt.', 'Brannen startet klokka tre i natt.', 'form', 'Detail mit Zeitpunkt → Präteritum.', 'B2-perf-pret-stil')
L.tno('Ich wohne seit drei Jahren in Oslo.', ['Jeg har bodd i Oslo i tre år.', 'Jeg har bodd i Oslo i tre år nå.'], 'B2-perf-pret-stil')
L.tno('Ich war letzten Sommer in Lofoten.', ['Jeg var i Lofoten i fjor sommer.', 'Jeg var i Lofoten forrige sommer.'], 'B2-perf-pret-stil')
L.tno('Niemand kam ums Leben.', ['Ingen omkom.'], 'B2-perf-pret-stil')
L.tde('Det har gått et snøras i Lyngen. Raset gikk i tolvtiden.', ['In Lyngen ist eine Lawine abgegangen. Die Lawine ging gegen zwölf Uhr ab.', 'In Lyngen ging eine Lawine ab. Die Lawine ging gegen zwölf Uhr ab.'], 'B2-perf-pret-stil')
L.word_in('Bewohner', 'beboer', None, 'B2-perf-pret-stil')
L.word_in('Erdbeben', 'jordskjelv', None, 'B2-perf-pret-stil')
L.word_in('ums Leben kommen', 'omkomme', None, 'B2-perf-pret-stil')
L.listen('Was ist passiert?', 'Det har brent i en bygård i Trondheim sentrum i natt.', ['Ein Brand in Trondheim', 'Ein Unfall in Bergen', 'Ein Erdbeben'], 'Ein Brand in Trondheim')
L.listen('Wie lange dauerte es, bis das Feuer unter Kontrolle war?', 'Brannvesenet hadde kontroll over brannen etter halvannen time.', ['Anderthalb Stunden', 'Eine halbe Stunde', 'Zwei Stunden'], 'Anderthalb Stunden')
L.dict('Jeg har bodd i Norge siden 2020.', 'Ich wohne seit 2020 in Norwegen.')
L.dict('Brannen startet rundt klokka tre i natt.', 'Der Brand brach gegen drei Uhr in der Nacht aus.')
L.message('Schreibe eine kurze Nachrichtenmeldung (60–80 Wörter) über ein erfundenes Ereignis (Unfall, Unwetter, Brand). Beginne mit einem Satz im Perfekt (die Neuigkeit) und gib die Details im Präteritum.',
          ['har skjedd', 'Perfekt am Anfang', 'Präteritum für Details', 'ble evakuert', 'skadet'],
          'Det har gått et jordras over riksvei 13 i Hardanger. Raset gikk like etter klokka sju i morges. En bil ble truffet av steiner, men sjåføren kom seg ut uten store skader. Vegvesenet stengte veien umiddelbart, og fire hus ble evakuert. Geologer var på stedet i hele dag. Det er ennå uklart når veien kan åpnes igjen.',
          ['Perfekt für die Neuigkeit.', 'Präteritum für die Details.', 'Nachrichtenstil.'], minWords=60)
L.speak('Det har skjedd en ulykke på E18. Ulykken skjedde like etter klokka sju.', 'Auf der E18 hat sich ein Unfall ereignet. Der Unfall passierte kurz nach sieben Uhr.')
L.save()

# ---------------- L02 Historisches Präsens und Präsens für Zukunft ----------------
L = Lesson('B2-M03-L02', 'Så kommer det en bjørn: lebendig erzählen',
           ['Das historische Präsens beim Erzählen erkennen und einsetzen', 'Präsens für Zukunft, Pläne und Fahrpläne verwenden', 'Zeitwechsel in Erzählungen bewusst steuern'], 'B2-M03-L01')
L.rule('B2-historisk-presens', 'Historisches Präsens und Präsens für Zukunft',
       ['Beim mündlichen Erzählen wechselt man oft vom Präteritum ins Präsens, um eine Szene lebendig zu machen: «Vi gikk i skogen, og plutselig – så står det en elg midt på stien!»',
        'Signalwörter für den Wechsel: plutselig, så, og da, med ett. Nach dem Höhepunkt kehrt man oft ins Präteritum zurück.',
        'Auch Zeitungsüberschriften, Bildunterschriften und Zusammenfassungen von Filmen und Büchern stehen im Präsens: «Filmen handler om en jente som flytter til Finnmark.»',
        'Präsens für die Zukunft: bei Plänen mit Zeitangabe und bei Fahrplänen: Toget går klokka 8.15. – Jeg begynner i ny jobb på mandag.',
        'Wichtig: Innerhalb einer Szene nicht wild hin und her springen. Ein Wechsel pro Abschnitt reicht.'],
       table=(['Verwendung', 'Beispiel'], [['Höhepunkt einer Erzählung', 'Og så ringer telefonen …'], ['Film-/Buchinhalt', 'Romanen handler om en familie i Bergen.'], ['Schlagzeile', 'Statsministeren går av'], ['Fahrplan', 'Ferja går hver time.'], ['Plan mit Zeit', 'Vi reiser til Spania i morgen.']]),
       ex=[('Vi satt og spiste, og så går plutselig lyset!', 'Wir saßen beim Essen, und dann geht plötzlich das Licht aus!'),
           ('Boka handler om en mann som mister hukommelsen.', 'Das Buch handelt von einem Mann, der sein Gedächtnis verliert.'),
           ('Flyet lander klokka 14.30.', 'Das Flugzeug landet um 14.30 Uhr.')],
       mistakes=[('Filmen handlet om en jente i Tromsø. (Inhaltsangabe)', 'Filmen handler om en jente i Tromsø.', 'Inhaltsangaben im Präsens.'), ('Toget skal gå klokka åtte. (Fahrplan)', 'Toget går klokka åtte.', 'Fahrplan: einfaches Präsens.')])
L.verb('handle om', 'handeln von', 'handler om', 'handlet om', 'har handlet om', 'Filmen handler om vennskap.', 'Der Film handelt von Freundschaft.')
L.verb('lande', 'landen', 'lander', 'landet', 'har landet', 'Flyet lander om en time.', 'Das Flugzeug landet in einer Stunde.')
L.verb('snu seg', 'sich umdrehen', 'snur seg', 'snudde seg', 'har snudd seg', 'Hun snudde seg og løp.', 'Sie drehte sich um und rannte.')
L.verb('fryse', 'frieren, erstarren', 'fryser', 'frøs', 'har frosset', 'Jeg frøs helt til.', 'Ich erstarrte völlig.')
L.verb('brøle', 'brüllen', 'brøler', 'brølte', 'har brølt', 'Bjørnen brøler.', 'Der Bär brüllt.')
L.noun('elg', 'm', 'Elch', 'elgen', 'elger', 'elgene', 'Det står en elg på veien.', 'Auf der Straße steht ein Elch.')
L.noun('sti', 'm', 'Pfad', 'stien', 'stier', 'stiene', 'Stien går langs elva.', 'Der Pfad führt am Fluss entlang.')
L.noun('høydepunkt', 'n', 'Höhepunkt', 'høydepunktet', 'høydepunkter', 'høydepunktene', 'Det var turens høydepunkt.', 'Das war der Höhepunkt der Tour.')
L.noun('handling', 'm', 'Handlung', 'handlingen', 'handlinger', 'handlingene', 'Handlingen foregår på 1800-tallet.', 'Die Handlung spielt im 19. Jahrhundert.')
L.word('med ett', 'auf einmal', 'adv', 'Med ett ble det helt stille.', 'Auf einmal wurde es ganz still.')
L.phrase('foregå', 'stattfinden, spielen (Handlung)', 'Romanen foregår i Lofoten.', 'Der Roman spielt in Lofoten.')
L.examples([('Jeg kom hjem sent, og hva ser jeg? Døra står åpen!', 'Ich kam spät nach Hause, und was sehe ich? Die Tür steht offen!'),
            ('Serien foregår i Oslo på 1990-tallet.', 'Die Serie spielt im Oslo der 1990er Jahre.'),
            ('Bussen går fra Nationaltheatret hvert tiende minutt.', 'Der Bus fährt alle zehn Minuten vom Nationaltheatret ab.'),
            ('Neste uke begynner jeg på norskkurs.', 'Nächste Woche fange ich mit dem Norwegischkurs an.'),
            ('Med ett snur han seg og løper.', 'Auf einmal dreht er sich um und rennt.')])
L.reading('Møtet i skogen', [('I fjor høst gikk jeg alene på tur i Femundsmarka.', 'Letzten Herbst wanderte ich allein in Femundsmarka.'),
                             ('Det var stille, og jeg tenkte ikke på noe spesielt.', 'Es war still, und ich dachte an nichts Besonderes.'),
                             ('Plutselig hører jeg en lyd bak meg. Jeg snur meg – og der står det en elg, fem meter unna!', 'Plötzlich höre ich ein Geräusch hinter mir. Ich drehe mich um – und da steht ein Elch, fünf Meter entfernt!'),
                             ('Jeg fryser helt til. Elgen ser på meg, og jeg ser på elgen.', 'Ich erstarre völlig. Der Elch sieht mich an, und ich sehe den Elch an.'),
                             ('Etter et halvt minutt gikk den rolig videre inn i skogen.', 'Nach einer halben Minute ging er ruhig weiter in den Wald.'),
                             ('Det var turens høydepunkt.', 'Das war der Höhepunkt der Tour.')],
          [('Wo wanderte die Person?', ['In Femundsmarka', 'In Lofoten', 'In Oslo'], 'In Femundsmarka'),
           ('Was stand hinter ihr?', ['Ein Elch', 'Ein Bär', 'Ein Mann'], 'Ein Elch'),
           ('Warum wechselt der Text ins Präsens?', ['Um den Höhepunkt lebendig zu machen', 'Weil es heute passiert', 'Weil es ein Plan ist'], 'Um den Höhepunkt lebendig zu machen')])
L.cw('Filmen ___ om en jente som flytter til Finnmark.', 'Der Film handelt von einem Mädchen, das nach Finnmark zieht.', ['handler', 'handlet', 'har handlet'], 'handler', 'B2-historisk-presens')
L.cw('Toget ___ klokka 8.15 i morgen.', 'Der Zug fährt morgen um 8.15 Uhr.', ['går', 'gikk', 'har gått'], 'går', 'B2-historisk-presens')
L.cw('Vi satt og spiste, og så ___ plutselig telefonen!', 'Wir saßen beim Essen, und dann klingelt plötzlich das Telefon!', ['ringer', 'ringte i morgen', 'har ringt'], 'ringer', 'B2-historisk-presens')
L.cw('Romanen ___ i Lofoten.', 'Der Roman spielt in Lofoten.', ['foregår', 'foregikk seg', 'går for'], 'foregår', 'B2-historisk-presens')
L.cw('___ ble det helt stille.', 'Auf einmal wurde es ganz still.', ['Med ett', 'Om ett', 'For ett'], 'Med ett', 'B2-historisk-presens')
L.cw('Flyet ___ klokka 14.30.', 'Das Flugzeug landet um 14.30 Uhr.', ['lander', 'landet', 'har landet'], 'lander', 'B2-historisk-presens')
L.pick('Welcher Satz ist eine typische Inhaltsangabe?', ['Boka handler om en mann som mister hukommelsen.', 'Boka handlet om en mann som mistet hukommelsen i går.', 'Boka har handlet om en mann.'], 'Boka handler om en mann som mister hukommelsen.', prompt='Stil', rule='B2-historisk-presens')
L.pick('Wo ist der Wechsel ins Präsens am natürlichsten?', ['Vi gikk på tur. Plutselig står det en bjørn foran oss!', 'Vi går på tur i fjor. Det sto en bjørn der.', 'Vi gikk på tur. Det står en bjørn i fjor.'], 'Vi gikk på tur. Plutselig står det en bjørn foran oss!', prompt='Erzählung', rule='B2-historisk-presens')
L.fix('Toget skal gå klokka åtte i henhold til ruteplanen.', 'Toget går klokka åtte i henhold til ruteplanen.', 'style', 'Fahrplan: einfaches Präsens.', 'B2-historisk-presens')
L.fix('Serien handlet om tre søsken som arver en gård. (Inhaltsangabe)', 'Serien handler om tre søsken som arver en gård.', 'form', 'Inhaltsangabe im Präsens.', 'B2-historisk-presens')
L.fix('Plutselig hører jeg en lyd, og jeg snudde meg, og der står en elg.', 'Plutselig hører jeg en lyd, og jeg snur meg, og der står en elg.', 'form', 'Innerhalb der Szene nicht springen.', 'B2-historisk-presens')
L.tno('Der Film handelt von Freundschaft.', ['Filmen handler om vennskap.'], 'B2-historisk-presens')
L.tno('Die Fähre fährt jede Stunde.', ['Ferja går hver time.', 'Fergen går hver time.'], 'B2-historisk-presens')
L.tno('Nächste Woche fange ich in einem neuen Job an.', ['Neste uke begynner jeg i ny jobb.', 'Jeg begynner i ny jobb neste uke.'], 'B2-historisk-presens')
L.tde('Jeg kom hjem sent, og hva ser jeg? Døra står åpen!', ['Ich kam spät nach Hause, und was sehe ich? Die Tür steht offen!'], 'B2-historisk-presens')
L.word_in('Elch', 'elg', None, 'B2-historisk-presens')
L.word_in('Höhepunkt', 'høydepunkt', None, 'B2-historisk-presens')
L.word_in('auf einmal', 'med ett', None, 'B2-historisk-presens')
L.listen('Was sieht die Person, als sie sich umdreht?', 'Jeg snur meg – og der står det en elg, fem meter unna!', ['Einen Elch', 'Einen Bären', 'Einen Wanderer'], 'Einen Elch')
L.listen('Wann fährt der Bus?', 'Bussen går fra Nationaltheatret hvert tiende minutt.', ['Alle zehn Minuten', 'Jede Stunde', 'Um zehn Uhr'], 'Alle zehn Minuten')
L.dict('Plutselig hører jeg en lyd bak meg.', 'Plötzlich höre ich ein Geräusch hinter mir.')
L.dict('Romanen foregår i Lofoten på 1800-tallet.', 'Der Roman spielt im 19. Jahrhundert in Lofoten.')
L.retell('Erzähle ein überraschendes Erlebnis (80–100 Wörter). Beginne im Präteritum, wechsle beim Höhepunkt ins Präsens (plutselig, og så …) und beende die Geschichte wieder im Präteritum.',
         ['plutselig', 'og så', 'med ett', 'Präteritum → Präsens → Präteritum'],
         'Forrige lørdag var jeg alene hjemme. Jeg lå på sofaen og så en film, og det var helt mørkt ute. Plutselig hører jeg at noen prøver å åpne ytterdøra! Jeg reiser meg, tar mobilen og går stille ut i gangen. Døra går opp – og der står broren min med en stor pizza. Han hadde glemt å si at han skulle komme. Vi lo lenge, og så spiste vi pizzaen sammen. Jeg ble ganske redd, men det endte godt.',
         ['Bewusster Zeitwechsel.', 'Spannender Aufbau.', 'Richtige Formen.'])
L.speak('Vi satt og spiste, og så går plutselig lyset!', 'Wir saßen beim Essen, und dann geht plötzlich das Licht aus!')
L.save()

# ---------------- L03 Präteritum der Höflichkeit und des Urteils ----------------
L = Lesson('B2-M03-L03', 'Det var hyggelig! Präteritum mit Gegenwartsbezug',
           ['Das «höfliche» Präteritum in Fragen und Bitten verstehen', 'Präteritum für spontane Bewertungen (Det var godt!) richtig verwenden', 'Distanz und Höflichkeit durch Zeitwahl ausdrücken'], 'B2-M03-L02')
L.rule('B2-preteritum-naatid', 'Präteritum mit Gegenwartsbezug',
       ['Norwegisch benutzt oft Präteritum, wo es um die Gegenwart geht. Das wirkt für Deutschsprachige überraschend.',
        '1. Spontane Bewertung von etwas, das man gerade erlebt: Det var godt! (beim Essen) – Det var et fint bilde! – Det var hyggelig å høre.',
        '2. Höfliche Fragen im Service: Var det noe mer? – Hva var navnet? – Skulle det være noe annet?',
        '3. Höfliche Wünsche mit Modalverb: Jeg skulle gjerne hatt … – Jeg ville gjerne snakke med sjefen. – Kunne du hjelpe meg?',
        '4. Gerade erkannte Tatsache: Å, var det deg! (Ach, du bist es!) – Det var synd! (Das ist schade!)',
        'Präsens klingt hier oft direkter oder sachlicher: «Det er godt» = es schmeckt (allgemein); «Det var godt!» = mmh, das hat gerade geschmeckt.'],
       table=(['Funktion', 'Präteritum', 'Deutsch'], [['Bewertung', 'Det var deilig!', 'Das ist ja lecker!'], ['Service', 'Var det noe mer?', 'Darf es noch etwas sein?'], ['Name', 'Hva var navnet?', 'Wie ist Ihr Name?'], ['Wunsch', 'Jeg skulle gjerne hatt to billetter.', 'Ich hätte gern zwei Karten.'], ['Erkenntnis', 'Å, var det deg?', 'Ach, du bist es?']]),
       ex=[('Det var hyggelig å møte deg!', 'Schön, dich kennenzulernen!'),
           ('Hva var navnet, sa du?', 'Wie war doch gleich der Name?'),
           ('Jeg skulle gjerne hatt en kaffe og en skolebolle.', 'Ich hätte gern einen Kaffee und eine Skolebolle.')],
       mistakes=[('Jeg vil ha to billetter.', 'Jeg skulle gjerne hatt to billetter.', 'Höflicher mit skulle gjerne hatt.'), ('Hva er ditt navn?', 'Hva var navnet?', 'Idiomatisch und höflich: Hva var navnet?')])
L.verb('smake', 'schmecken', 'smaker', 'smakte', 'har smakt', 'Det smakte nydelig!', 'Das hat herrlich geschmeckt!')
L.verb('bestille', 'bestellen', 'bestiller', 'bestilte', 'har bestilt', 'Jeg har bestilt bord til fire.', 'Ich habe einen Tisch für vier bestellt.')
L.verb('betjene', 'bedienen', 'betjener', 'betjente', 'har betjent', 'Blir du betjent?', 'Werden Sie schon bedient?')
L.adj('nydelig', 'herrlich, wunderschön', 'nydelig', 'nydelige', 'For en nydelig utsikt!', 'Was für eine herrliche Aussicht!')
L.adj('synd', 'schade', 'synd', 'synd', 'Det var synd at du ikke kom.', 'Schade, dass du nicht gekommen bist.')
L.noun('kvittering', 'm', 'Quittung', 'kvitteringen', 'kvitteringer', 'kvitteringene', 'Vil du ha kvittering?', 'Möchten Sie eine Quittung?')
L.noun('skolebolle', 'm', 'Hefeschnecke mit Vanillecreme und Kokos', 'skolebollen', 'skoleboller', 'skolebollene', 'En skolebolle, takk.', 'Eine Skolebolle, bitte.')
L.noun('ekspeditør', 'm', 'Verkäufer(in)', 'ekspeditøren', 'ekspeditører', 'ekspeditørene', 'Ekspeditøren var veldig hjelpsom.', 'Der Verkäufer war sehr hilfsbereit.')
L.phrase('Var det noe mer?', 'Darf es noch etwas sein?', '– To rundstykker. – Var det noe mer?', '– Zwei Brötchen. – Darf es noch etwas sein?')
L.phrase('Det var alt.', 'Das ist alles.', '– Var det noe mer? – Nei takk, det var alt.', '– Noch etwas? – Nein danke, das ist alles.')
L.phrase('jeg skulle gjerne hatt', 'ich hätte gern', 'Jeg skulle gjerne hatt et halvt kilo reker.', 'Ich hätte gern ein halbes Kilo Krabben.')
L.examples([('Mmm, det var godt!', 'Mmh, das ist (ja) lecker!'),
            ('Å, var det du som ringte?', 'Ach, du warst es, der angerufen hat?'),
            ('Det var synd å høre.', 'Das tut mir leid zu hören.'),
            ('Kunne du sende meg saltet?', 'Könntest du mir das Salz reichen?'),
            ('Jeg ville bare si takk for i går.', 'Ich wollte nur Danke für gestern sagen.')])
L.dialog('I bakeriet', 'Ein Kunde kauft am Samstagmorgen ein.', ('Ekspeditør', 'Kunde'), [
    ('A', 'Hei! Hva skulle det være?', 'Hallo! Was darf es sein?'),
    ('B', 'Jeg skulle gjerne hatt et grovbrød og to skoleboller.', 'Ich hätte gern ein Vollkornbrot und zwei Skoleboller.'),
    ('A', 'Skal brødet skjæres?', 'Soll das Brot geschnitten werden?'),
    ('B', 'Ja takk. Og kunne jeg fått en pose?', 'Ja, bitte. Und könnte ich eine Tüte bekommen?'),
    ('A', 'Selvfølgelig. Var det noe mer?', 'Natürlich. Darf es noch etwas sein?'),
    ('B', 'Nei takk, det var alt.', 'Nein danke, das ist alles.'),
    ('A', 'Det blir 89 kroner. Vil du ha kvittering?', 'Das macht 89 Kronen. Möchten Sie eine Quittung?'),
    ('B', 'Nei, det går fint. Takk skal du ha!', 'Nein, das ist in Ordnung. Vielen Dank!')])
L.cw('Mmm, det ___ godt!', 'Mmh, das ist ja lecker!', ['var', 'blir', 'har vært'], 'var', 'B2-preteritum-naatid')
L.cw('___ det noe mer?', 'Darf es noch etwas sein?', ['Var', 'Er', 'Blir'], 'Var', 'B2-preteritum-naatid')
L.cw('Hva ___ navnet?', 'Wie ist Ihr Name?', ['var', 'heter', 'blir'], 'var', 'B2-preteritum-naatid')
L.cw('Jeg ___ gjerne hatt to billetter.', 'Ich hätte gern zwei Karten.', ['skulle', 'skal', 'vil'], 'skulle', 'B2-preteritum-naatid')
L.cw('Å, ___ det deg!', 'Ach, du bist es!', ['var', 'er', 'blir'], 'var', 'B2-preteritum-naatid')
L.cw('Det var ___ at du ikke kunne komme.', 'Schade, dass du nicht kommen konntest.', ['synd', 'sint', 'sunt'], 'synd', 'B2-preteritum-naatid')
L.cont('Var det noe mer?', 'Darf es noch etwas sein?', ['Nei takk, det var alt.', 'Nei, det er ingenting.', 'Ja, det var.'], 'Nei takk, det var alt.', rule='B2-preteritum-naatid')
L.cont('Bestemoren min er dessverre syk.', 'Meine Großmutter ist leider krank.', ['Å, det var leit å høre.', 'Det var godt!', 'Var det noe mer?'], 'Å, det var leit å høre.', rule='B2-preteritum-naatid')
L.cont('Her er middagen. Velbekomme!', 'Hier ist das Abendessen. Guten Appetit!', ['Mmm, dette var godt!', 'Hva var navnet?', 'Det var alt.'], 'Mmm, dette var godt!', rule='B2-preteritum-naatid')
L.fix('Jeg vil ha en kaffe. (höflich im Café)', 'Jeg skulle gjerne hatt en kaffe.', 'style', 'Höflich: skulle gjerne hatt.', 'B2-preteritum-naatid')
L.fix('Hva er ditt navn? (am Empfang)', 'Hva var navnet?', 'style', 'Idiomatisch: Hva var navnet?', 'B2-preteritum-naatid')
L.fix('Er det noe mer? Nei, det er alt.', 'Var det noe mer? Nei, det var alt.', 'form', 'Feste Service-Formeln im Präteritum.', 'B2-preteritum-naatid')
L.tno('Ich hätte gern ein Vollkornbrot.', ['Jeg skulle gjerne hatt et grovbrød.'], 'B2-preteritum-naatid')
L.tno('Schön, dich kennenzulernen!', ['Det var hyggelig å møte deg!', 'Hyggelig å møte deg!'], 'B2-preteritum-naatid')
L.tno('Nein danke, das ist alles.', ['Nei takk, det var alt.'], 'B2-preteritum-naatid')
L.tde('Å, var det du som ringte?', ['Ach, du warst es, der angerufen hat?', 'Ach, warst du es, der angerufen hat?'], 'B2-preteritum-naatid')
L.word_in('Quittung', 'kvittering', None, 'B2-preteritum-naatid')
L.word_in('bedienen', 'betjene', None, 'B2-preteritum-naatid')
L.word_in('herrlich', 'nydelig', None, 'B2-preteritum-naatid')
L.listen('Was möchte der Kunde?', 'Jeg skulle gjerne hatt et grovbrød og to skoleboller.', ['Ein Brot und zwei Skoleboller', 'Zwei Brote', 'Kaffee und Kuchen'], 'Ein Brot und zwei Skoleboller')
L.listen('Wie viel kostet es?', 'Det blir 89 kroner. Vil du ha kvittering?', ['89 Kronen', '98 Kronen', '19 Kronen'], '89 Kronen')
L.dict('Var det noe mer? Nei takk, det var alt.', 'Darf es noch etwas sein? Nein danke, das ist alles.')
L.dict('Det var hyggelig å møte deg.', 'Schön, dich kennenzulernen.')
L.dbuild('Schreibe einen Dialog (8–10 Zeilen) in einem Café oder an einer Hotelrezeption. Benutze mindestens vier Wendungen mit Präteritum für die Gegenwart (Hva var navnet? Var det noe mer? Jeg skulle gjerne hatt … Det var hyggelig …).',
         ['Hva var navnet?', 'Var det noe mer?', 'skulle gjerne hatt', 'Det var …', 'Kunne jeg …'],
         'A: God kveld! Velkommen til Hotel Fjordgløtt. B: Takk. Jeg har bestilt et rom for to netter. A: Hva var navnet? B: Weber, Anna Weber. A: Ja, her er det. Et dobbeltrom med utsikt. Var det noe mer jeg kan hjelpe med? B: Jeg skulle gjerne hatt frokost på rommet i morgen. Kunne det ordnes? A: Selvfølgelig. Hvilket tidspunkt passer? B: Klokka åtte. A: Det noterer jeg. Her er nøkkelkortet. B: Tusen takk, det var hyggelig!',
         ['Mindestens vier Präteritum-Wendungen.', 'Höflicher Ton.'])
L.speak('Jeg skulle gjerne hatt et grovbrød. Nei takk, det var alt.', 'Ich hätte gern ein Vollkornbrot. Nein danke, das ist alles.')
L.save()
