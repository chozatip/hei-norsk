import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Tagesablauf ----------------
L = Lesson('A1-M08-L01', 'Mein Tagesablauf',
           ['Alltägliche Handlungen benennen', 'Den eigenen Tag in der richtigen Reihenfolge beschreiben', 'først, så, etterpå, til slutt benutzen'], 'A1-M07-L04')
L.rule('A1-dagen', 'Reihenfolge im Tagesablauf',
       ['Mit først (zuerst), så / deretter (dann), etterpå (danach) und til slutt (zum Schluss) ordnet man Handlungen.',
        'Steht eines dieser Wörter am Satzanfang, folgt das Verb (V2): Så spiser jeg frokost.',
        'Verben mit «på/til» + Ort: gå på jobb (zur Arbeit gehen), gå på skolen, dra hjem (nach Hause fahren).'],
       ex=[('Først står jeg opp, så dusjer jeg.', 'Zuerst stehe ich auf, dann dusche ich.'), ('Etterpå går jeg på jobb.', 'Danach gehe ich zur Arbeit.'),
           ('Til slutt ser jeg på TV.', 'Zum Schluss sehe ich fern.')],
       mistakes=[('Så jeg spiser frokost.', 'Så spiser jeg frokost.', 'V2: Nach «så» am Satzanfang kommt das Verb.'), ('gå til jobb', 'gå på jobb', 'Feste Wendung: på jobb.')])
L.verb('stå opp', 'aufstehen', 'står opp', 'sto opp', 'har stått opp', 'Jeg står opp klokka sju.', 'Ich stehe um sieben auf.')
L.verb('dusje', 'duschen', 'dusjer', 'dusjet', 'har dusjet', 'Jeg dusjer om morgenen.', 'Ich dusche morgens.')
L.verb('spise', 'essen', 'spiser', 'spiste', 'har spist', 'Vi spiser frokost sammen.', 'Wir frühstücken zusammen.')
L.verb('gå', 'gehen', 'går', 'gikk', 'har gått', 'Jeg går på jobb klokka åtte.', 'Ich gehe um acht zur Arbeit.')
L.verb('jobbe', 'arbeiten', 'jobber', 'jobbet', 'har jobbet', 'Hun jobber til klokka fire.', 'Sie arbeitet bis vier.')
L.verb('handle', 'einkaufen', 'handler', 'handlet', 'har handlet', 'Etter jobb handler jeg.', 'Nach der Arbeit kaufe ich ein.')
L.verb('lage', 'machen, zubereiten', 'lager', 'laget', 'har laget', 'Jeg lager middag.', 'Ich koche das Abendessen.')
L.verb('se på', 'ansehen, schauen', 'ser på', 'så på', 'har sett på', 'Vi ser på TV.', 'Wir sehen fern.')
L.verb('sove', 'schlafen', 'sover', 'sov', 'har sovet', 'Babyen sover.', 'Das Baby schläft.')
L.verb('komme hjem', 'nach Hause kommen', 'kommer hjem', 'kom hjem', 'har kommet hjem', 'Jeg kommer hjem klokka fem.', 'Ich komme um fünf nach Hause.')
L.noun('frokost', 'en', 'Frühstück', 'frokosten', 'frokoster', 'frokostene', 'Frokosten er klar.', 'Das Frühstück ist fertig.')
L.noun('lunsj', 'en', 'Mittagessen (leicht, mittags)', 'lunsjen', 'lunsjer', 'lunsjene', 'Vi spiser lunsj klokka elleve.', 'Wir essen um elf zu Mittag.')
L.noun('middag', 'en', 'Hauptmahlzeit (nachmittags/abends)', 'middagen', 'middager', 'middagene', 'Middagen er klokka fem.', 'Das Essen ist um fünf.')
L.word('først', 'zuerst', 'adverb', 'Først dusjer jeg.', 'Zuerst dusche ich.')
L.word('etterpå', 'danach', 'adverb', 'Etterpå drikker jeg kaffe.', 'Danach trinke ich Kaffee.')
L.word('til slutt', 'zum Schluss', 'adverb', 'Til slutt legger jeg meg.', 'Zum Schluss gehe ich ins Bett.')
L.text('Mahlzeiten in Norwegen', ['Norweger essen meist vier Mahlzeiten: frokost (Frühstück), lunsj (gegen 11–12 Uhr, oft belegte Brote = matpakke), middag (die warme Hauptmahlzeit, oft schon um 16–17 Uhr) und kveldsmat (kleines Abendbrot).',
        '«middag» ist also NICHT das deutsche Mittagessen, sondern das warme Essen am späten Nachmittag.'],
       ex=[('Vi spiser middag klokka fem.', 'Wir essen um fünf warm.'), ('Jeg har med matpakke på jobb.', 'Ich nehme belegte Brote mit zur Arbeit.')])
L.examples([('Jeg står opp klokka halv sju.', 'Ich stehe um halb sieben auf.'), ('Først dusjer jeg, så spiser jeg frokost.', 'Zuerst dusche ich, dann frühstücke ich.'),
            ('Jeg går på jobb klokka åtte.', 'Ich gehe um acht zur Arbeit.'), ('Etter jobb handler jeg og lager middag.', 'Nach der Arbeit kaufe ich ein und koche.'),
            ('Om kvelden ser jeg på TV.', 'Abends sehe ich fern.')])
L.dialog('En vanlig dag', 'Eine Kollegin fragt nach Thomas’ Alltag.', ('Eva', 'Thomas'), [
    ('A', 'Når står du opp om morgenen?', 'Wann stehst du morgens auf?'),
    ('B', 'Klokka seks. Først løper jeg en tur, så dusjer jeg.', 'Um sechs. Zuerst gehe ich laufen, dann dusche ich.'),
    ('A', 'Så tidlig! Spiser du frokost hjemme?', 'So früh! Frühstückst du zu Hause?'),
    ('B', 'Nei, jeg spiser på jobben. Etter jobb henter jeg barna.', 'Nein, ich esse bei der Arbeit. Nach der Arbeit hole ich die Kinder ab.'),
    ('A', 'Og om kvelden?', 'Und abends?'),
    ('B', 'Da lager vi middag, og så leser jeg litt.', 'Da kochen wir, und dann lese ich ein bisschen.')])
L.cw('Først dusjer jeg, ___ spiser jeg frokost.', 'Zuerst dusche ich, dann frühstücke ich.', ['så', 'og', 'til slutt'], 'så', 'A1-dagen')
L.cw('Jeg går ___ jobb klokka åtte.', 'Ich gehe um acht zur Arbeit.', ['på', 'til', 'i'], 'på', 'A1-dagen')
L.cw('Om morgenen spiser vi ___.', 'Morgens frühstücken wir.', ['frokost', 'middag', 'kveldsmat'], 'frokost', 'A1-dagen')
L.pick('Danach trinke ich Kaffee.', ['Etterpå drikker jeg kaffe.', 'Etterpå jeg drikker kaffe.', 'Etterpå drikker kaffe jeg.'], 'Etterpå drikker jeg kaffe.', rule='A1-dagen')
L.tno('Ich stehe um sieben Uhr auf.', ['Jeg står opp klokka sju.', 'Jeg står opp klokka syv.'], 'A1-dagen')
L.tno('Zuerst dusche ich, dann frühstücke ich.', ['Først dusjer jeg, så spiser jeg frokost.', 'Først dusjer jeg, og så spiser jeg frokost.'], 'A1-dagen', [('så jeg spiser', 'order', 'V2: så spiser jeg.')])
L.tno('Abends sehe ich fern.', ['Om kvelden ser jeg på TV.', 'Jeg ser på TV om kvelden.'], 'A1-dagen')
L.fix('Etterpå jeg handler.', 'Etterpå handler jeg.', 'order', 'V2 nach «etterpå».', 'A1-dagen')
L.fix('Vi spiser middag klokka tolv. (warmes Abendessen)', ['Vi spiser middag klokka fem.', 'Vi spiser middag klokka fem. (warmes Abendessen)'], 'meaning', '«middag» isst man in Norwegen meist am späten Nachmittag (16–17 Uhr). Setze «fem» ein.')
L.build('Nach der Arbeit kaufe ich ein.', 'Etter jobb handler jeg.', ['jeg', 'kjøper'], 'A1-dagen')
L.listen('Was macht Thomas zuerst am Morgen?', 'Klokka seks. Først løper jeg en tur, så dusjer jeg.', ['Er geht laufen.', 'Er duscht.', 'Er frühstückt.'], 'Er geht laufen.')
L.listen('Wo frühstückt Thomas?', 'Nei, jeg spiser på jobben.', ['Bei der Arbeit', 'Zu Hause', 'Im Café'], 'Bei der Arbeit')
L.dict('Jeg står opp klokka halv sju.', 'Ich stehe um halb sieben auf.')
L.dict('Etterpå går jeg på jobb.', 'Danach gehe ich zur Arbeit.')
L.describe('Beschreibe deinen normalen Tag in 6 Sätzen – mit Uhrzeiten und først, så, etterpå, til slutt.',
           ['Først …', 'Så …', 'Etterpå …', 'Til slutt …', 'står opp', 'dusjer', 'spiser frokost', 'går på jobb', 'kommer hjem', 'lager middag'],
           ['Jeg står opp klokka sju.', 'Først dusjer jeg.', 'Så spiser jeg frokost.', 'Klokka åtte går jeg på jobb.', 'Etterpå handler jeg og lager middag.', 'Til slutt ser jeg på TV.'],
           ['V2 nach først/så/etterpå/til slutt.', 'Uhrzeiten mit «klokka».', 'Logische Reihenfolge.'])
L.speak('Først dusjer jeg, så spiser jeg frokost.', 'Zuerst dusche ich, dann frühstücke ich.')
L.save()

# ---------------- L02 Reflexive Verben ----------------
L = Lesson('A1-M08-L02', 'Reflexive Verben: seg',
           ['Reflexivpronomen meg, deg, seg, oss, dere, seg benutzen', 'Häufige reflexive Verben kennen', 'Unterschiede zum Deutschen bemerken'], 'A1-M08-L01')
L.rule('A1-refleksiv', 'Sich waschen – å vaske seg',
       ['Reflexive Verben haben ein Pronomen, das sich auf das Subjekt bezieht: Jeg vasker meg. (Ich wasche mich.)',
        'In der 3. Person (han, hun, de) heißt es immer «seg»: Hun vasker seg. De vasker seg.',
        'Manche Verben sind nur im Norwegischen reflexiv: legge seg (ins Bett gehen), sette seg (sich setzen), glede seg til (sich freuen auf), kose seg (es sich gemütlich machen).',
        'Andere sind im Deutschen reflexiv, im Norwegischen nicht: sich erinnern = huske.'],
       table=(['Subjekt', 'Reflexiv', 'Beispiel'], [['jeg', 'meg', 'Jeg legger meg.'], ['du', 'deg', 'Du legger deg.'], ['han/hun/den/det', 'seg', 'Hun legger seg.'],
                                                   ['vi', 'oss', 'Vi legger oss.'], ['dere', 'dere', 'Dere legger dere.'], ['de', 'seg', 'De legger seg.']]),
       ex=[('Jeg legger meg klokka elleve.', 'Ich gehe um elf ins Bett.'), ('Barna kler på seg.', 'Die Kinder ziehen sich an.'),
           ('Vi gleder oss til ferien!', 'Wir freuen uns auf die Ferien!'), ('Sett deg!', 'Setz dich!')],
       mistakes=[('De vasker dem.', 'De vasker seg.', 'Reflexiv in der 3. Person Plural: seg. «dem» wären andere Personen.'), ('Jeg husker meg.', 'Jeg husker.', '«huske» (sich erinnern) ist nicht reflexiv.')])
L.verb('vaske seg', 'sich waschen', 'vasker seg', 'vasket seg', 'har vasket seg', 'Gutten vasker seg.', 'Der Junge wäscht sich.')
L.verb('kle på seg', 'sich anziehen', 'kler på seg', 'kledde på seg', 'har kledd på seg', 'Hun kler på seg.', 'Sie zieht sich an.')
L.verb('legge seg', 'ins Bett gehen, sich hinlegen', 'legger seg', 'la seg', 'har lagt seg', 'Jeg legger meg tidlig.', 'Ich gehe früh ins Bett.')
L.verb('sette seg', 'sich setzen', 'setter seg', 'satte seg', 'har satt seg', 'Sett deg her!', 'Setz dich hierher!')
L.verb('glede seg', 'sich freuen (auf: til)', 'gleder seg', 'gledet seg', 'har gledet seg', 'Vi gleder oss til sommeren.', 'Wir freuen uns auf den Sommer.')
L.verb('kose seg', 'es sich gemütlich machen, genießen', 'koser seg', 'koste seg', 'har kost seg', 'Kos deg!', 'Lass es dir gut gehen!')
L.verb('barbere seg', 'sich rasieren', 'barberer seg', 'barberte seg', 'har barbert seg', 'Han barberer seg hver dag.', 'Er rasiert sich jeden Tag.')
L.verb('skynde seg', 'sich beeilen', 'skynder seg', 'skyndte seg', 'har skyndt seg', 'Skynd deg!', 'Beeil dich!')
L.verb('huske', 'sich erinnern, nicht vergessen', 'husker', 'husket', 'har husket', 'Husker du meg?', 'Erinnerst du dich an mich?')
L.verb('føle seg', 'sich fühlen', 'føler seg', 'følte seg', 'har følt seg', 'Jeg føler meg bra.', 'Ich fühle mich gut.')
L.examples([('Jeg vasker meg og kler på meg.', 'Ich wasche mich und ziehe mich an.'), ('Skynd deg! Bussen går snart.', 'Beeil dich! Der Bus fährt gleich.'),
            ('Vi gleder oss til helga.', 'Wir freuen uns aufs Wochenende.'), ('Barna legger seg klokka åtte.', 'Die Kinder gehen um acht ins Bett.'),
            ('Kos dere!', 'Viel Spaß! / Macht es euch schön!')])
L.dialog('Morgenstress', 'Ein Vater weckt seine Kinder.', ('Pappa', 'Ella'), [
    ('A', 'God morgen! Dere må stå opp og kle på dere.', 'Guten Morgen! Ihr müsst aufstehen und euch anziehen.'),
    ('B', 'Å nei, jeg er så trøtt.', 'Oh nein, ich bin so müde.'),
    ('A', 'Du la deg for sent i går. Skynd deg nå!', 'Du bist gestern zu spät ins Bett gegangen. Beeil dich jetzt!'),
    ('B', 'Ok, ok. Jeg vasker meg først.', 'Okay, okay. Ich wasche mich zuerst.'),
    ('A', 'Bra. Og i dag er det fredag – gleder du deg til helga?', 'Gut. Und heute ist Freitag – freust du dich aufs Wochenende?'),
    ('B', 'Ja, veldig!', 'Ja, sehr!')])
L.cw('Jeg legger ___ klokka elleve.', 'Ich gehe um elf ins Bett.', ['meg', 'seg', 'deg'], 'meg', 'A1-refleksiv')
L.cw('Hun kler på ___.', 'Sie zieht sich an.', ['seg', 'henne', 'hun'], 'seg', 'A1-refleksiv')
L.cw('Vi gleder ___ til ferien.', 'Wir freuen uns auf die Ferien.', ['oss', 'seg', 'vi'], 'oss', 'A1-refleksiv')
L.cw('Barna vasker ___.', 'Die Kinder waschen sich.', ['seg', 'dem', 'de'], 'seg', 'A1-refleksiv', '3. Person Plural reflexiv: seg.')
L.cw('Skynd ___!', 'Beeil dich!', ['deg', 'du', 'meg'], 'deg', 'A1-refleksiv')
L.tno('Setz dich!', 'Sett deg!', 'A1-refleksiv')
L.tno('Ich freue mich auf den Sommer.', 'Jeg gleder meg til sommeren.', 'A1-refleksiv', [('gleder meg på', 'word', 'sich freuen auf = glede seg til.')])
L.tno('Er rasiert sich jeden Tag.', 'Han barberer seg hver dag.', 'A1-refleksiv', [('barberer ham', 'form', 'Reflexiv: seg.')])
L.tno('Erinnerst du dich an mich?', 'Husker du meg?', 'A1-refleksiv', [('husker du deg', 'form', '«huske» ist nicht reflexiv.')])
L.fix('De legger dem klokka ti.', 'De legger seg klokka ti.', 'form', 'Reflexiv 3. Person: seg.', 'A1-refleksiv')
L.fix('Jeg gleder meg på helga.', 'Jeg gleder meg til helga.', 'word', 'glede seg TIL noe.', 'A1-refleksiv')
L.listen('Warum ist Ella müde?', 'Du la deg for sent i går.', ['Sie ist gestern zu spät ins Bett gegangen.', 'Sie ist krank.', 'Sie hat schlecht geträumt.'], 'Sie ist gestern zu spät ins Bett gegangen.')
L.dict('Skynd deg! Bussen går snart.', 'Beeil dich! Der Bus fährt gleich.')
L.dict('Vi gleder oss til helga.', 'Wir freuen uns aufs Wochenende.')
L.describe('Was machst du morgens und abends? 4 Sätze mit reflexiven Verben.',
           ['vasker meg', 'kler på meg', 'barberer meg', 'legger meg', 'skynder meg', 'koser meg'],
           ['Om morgenen vasker jeg meg og kler på meg.', 'Ofte må jeg skynde meg.', 'Om kvelden koser jeg meg med en bok.', 'Jeg legger meg klokka elleve.'],
           ['Reflexivpronomen passt zum Subjekt (jeg – meg).', 'V2 nach Zeitangaben.', 'glede seg TIL.'])
L.speak('Jeg vasker meg og kler på meg.', 'Ich wasche mich und ziehe mich an.')
L.save()

# ---------------- L03 Häufigkeit ----------------
L = Lesson('A1-M08-L03', 'Wie oft? Häufigkeitsadverbien',
           ['Häufigkeitsadverbien kennen', 'Ihre Stellung im Satz beherrschen', 'Nach der Häufigkeit fragen'], 'A1-M08-L02')
L.rule('A1-frekvens', 'alltid, ofte, aldri …',
       ['Die Skala: alltid (immer) – vanligvis (normalerweise) – ofte (oft) – noen ganger (manchmal) – sjelden (selten) – aldri (nie).',
        'Kurze Adverbien stehen wie «ikke» direkt nach dem Verb: Jeg spiser alltid frokost. Bei Inversion nach dem Subjekt: Om morgenen spiser jeg alltid frokost.',
        '«noen ganger» und «vanligvis» stehen gern am Satzanfang – dann V2: Noen ganger går jeg til jobben.',
        'Frage: Hvor ofte …? (Wie oft …?) Antwort: hver dag (jeden Tag), en gang i uka (einmal pro Woche), to ganger i måneden.'],
       formula='Subjekt + Verb + alltid/ofte/aldri + Rest',
       ex=[('Jeg drikker ofte kaffe.', 'Ich trinke oft Kaffee.'), ('Hun kommer aldri for sent.', 'Sie kommt nie zu spät.'),
           ('Hvor ofte trener du? – Tre ganger i uka.', 'Wie oft trainierst du? – Dreimal pro Woche.')],
       mistakes=[('Jeg ofte drikker kaffe.', 'Jeg drikker ofte kaffe.', 'Das Adverb steht nach dem Verb.'), ('en gang per uke', 'en gang i uka', 'Norwegisch: i uka, i måneden, i året.')])
L.word('alltid', 'immer', 'adverb', 'Han er alltid blid.', 'Er ist immer gut gelaunt.')
L.word('vanligvis', 'normalerweise', 'adverb', 'Vanligvis tar jeg bussen.', 'Normalerweise nehme ich den Bus.')
L.word('ofte', 'oft', 'adverb', 'Vi spiser ofte fisk.', 'Wir essen oft Fisch.')
L.word('noen ganger', 'manchmal', 'adverb', 'Noen ganger sykler jeg.', 'Manchmal fahre ich Rad.')
L.word('sjelden', 'selten', 'adverb', 'Hun ser sjelden på TV.', 'Sie sieht selten fern.')
L.word('aldri', 'nie', 'adverb', 'Jeg røyker aldri.', 'Ich rauche nie.')
L.word('hver', 'jede(r), jedes', 'pronoun', 'Jeg trener hver dag.', 'Ich trainiere jeden Tag.', display='hver / hvert')
L.verb('trene', 'trainieren', 'trener', 'trente', 'har trent', 'Jeg trener tre ganger i uka.', 'Ich trainiere dreimal pro Woche.')
L.verb('sykle', 'Rad fahren', 'sykler', 'syklet', 'har syklet', 'Jeg sykler til jobben.', 'Ich fahre mit dem Rad zur Arbeit.')
L.verb('ta', 'nehmen', 'tar', 'tok', 'har tatt', 'Jeg tar bussen.', 'Ich nehme den Bus.')
L.adj('blid', 'fröhlich, gut gelaunt', 'blidt', 'blide', 'Hun er alltid blid.', 'Sie ist immer gut gelaunt.')
L.examples([('Jeg drikker alltid kaffe om morgenen.', 'Ich trinke morgens immer Kaffee.'), ('Vi spiser ofte fisk.', 'Wir essen oft Fisch.'),
            ('Noen ganger sykler jeg til jobben.', 'Manchmal fahre ich mit dem Rad zur Arbeit.'), ('Han ser sjelden på TV.', 'Er sieht selten fern.'),
            ('Hvor ofte trener du? – To ganger i uka.', 'Wie oft trainierst du? – Zweimal pro Woche.')])
L.dialog('På treningssenteret', 'Zwei Bekannte treffen sich im Fitnessstudio.', ('Kim', 'Lars'), [
    ('A', 'Hei! Trener du ofte her?', 'Hallo! Trainierst du oft hier?'),
    ('B', 'Ja, vanligvis tre ganger i uka. Og du?', 'Ja, normalerweise dreimal pro Woche. Und du?'),
    ('A', 'Bare en gang i uka. Jeg har sjelden tid.', 'Nur einmal pro Woche. Ich habe selten Zeit.'),
    ('B', 'Jeg løper også noen ganger, men aldri om vinteren.', 'Ich laufe auch manchmal, aber nie im Winter.'),
    ('A', 'Forståelig. Det er alltid så glatt!', 'Verständlich. Es ist immer so glatt!')])
L.pick('Ich trinke oft Tee.', ['Jeg drikker ofte te.', 'Jeg ofte drikker te.', 'Ofte jeg drikker te.'], 'Jeg drikker ofte te.', rule='A1-frekvens')
L.pick('Morgens trinke ich immer Kaffee.', ['Om morgenen drikker jeg alltid kaffe.', 'Om morgenen jeg drikker alltid kaffe.', 'Om morgenen drikker alltid jeg kaffe.'], 'Om morgenen drikker jeg alltid kaffe.', rule='A1-frekvens')
L.cw('Jeg trener tre ganger i ___.', 'Ich trainiere dreimal pro Woche.', ['uka', 'uke', 'per uke'], 'uka', 'A1-frekvens')
L.cw('Hun spiser ___ kjøtt. Hun er vegetarianer.', 'Sie isst nie Fleisch. Sie ist Vegetarierin.', ['aldri', 'ofte', 'alltid'], 'aldri', 'A1-frekvens')
L.tno('Ich rauche nie.', 'Jeg røyker aldri.', 'A1-frekvens', [('jeg aldri røyker', 'order', '«aldri» steht nach dem Verb.')])
L.tno('Wie oft trainierst du?', 'Hvor ofte trener du?', 'A1-frekvens')
L.tno('Normalerweise nehme ich den Bus.', ['Vanligvis tar jeg bussen.', 'Jeg tar vanligvis bussen.'], 'A1-frekvens', [('vanligvis jeg tar', 'order', 'V2: Vanligvis tar jeg …')])
L.tno('Wir essen oft Fisch.', 'Vi spiser ofte fisk.', 'A1-frekvens')
L.fix('Han alltid kommer for sent.', 'Han kommer alltid for sent.', 'order', '«alltid» nach dem Verb.', 'A1-frekvens')
L.fix('Noen ganger jeg sykler.', 'Noen ganger sykler jeg.', 'order', 'V2 nach «noen ganger».', 'A1-frekvens')
L.listen('Wie oft trainiert Lars?', 'Ja, vanligvis tre ganger i uka.', ['Dreimal pro Woche', 'Einmal pro Woche', 'Jeden Tag'], 'Dreimal pro Woche')
L.listen('Wann läuft Lars nie?', 'Jeg løper også noen ganger, men aldri om vinteren.', ['Im Winter', 'Im Sommer', 'Am Wochenende'], 'Im Winter')
L.dict('Jeg drikker alltid kaffe om morgenen.', 'Ich trinke morgens immer Kaffee.')
L.dict('Hvor ofte trener du?', 'Wie oft trainierst du?')
L.open('Was machst du immer, oft, manchmal, selten und nie? Schreibe 5 Sätze.',
       ['alltid', 'ofte', 'noen ganger', 'sjelden', 'aldri', 'hver dag', 'i uka'],
       ['Jeg spiser alltid frokost.', 'Jeg leser ofte om kvelden.', 'Noen ganger går jeg på kino.', 'Jeg drikker sjelden alkohol.', 'Jeg står aldri opp før klokka seks.'],
       ['Adverb nach dem Verb.', 'Nach «noen ganger» am Satzanfang: V2.', 'Fünf verschiedene Adverbien.'])
L.speak('Vanligvis trener jeg tre ganger i uka.', 'Normalerweise trainiere ich dreimal pro Woche.')
L.save()

# ---------------- L04 Präpositionen der Zeit ----------------
L = Lesson('A1-M08-L04', 'Zeitangaben: i, på, om, før, etter',
           ['Die wichtigsten Zeitpräpositionen unterscheiden', 'Zeiträume mit fra … til und i … ausdrücken', '«før» und «etter» benutzen'], 'A1-M08-L03')
L.rule('A1-tidsprep', 'Welche Präposition?',
       ['klokka + Uhrzeit: klokka tre (um drei).',
        'på + Wochentag (einmalig): på mandag. om + Tageszeit/Jahreszeit (regelmäßig): om morgenen, om vinteren.',
        'i + Monat, Jahreszeit (dieses Jahr), Feiertag: i mai, i sommer, i jula (an Weihnachten).',
        'om + Zeitraum in der Zukunft: om en time (in einer Stunde), om to dager.',
        'i + Dauer: Jeg har bodd her i tre år. (seit/für drei Jahre) – for … siden = vor: for to år siden (vor zwei Jahren).',
        'før (vor), etter (nach), fra … til (von … bis): før middag, etter jobb, fra ni til fire.'],
       table=(['Präposition', 'Beispiel', 'Deutsch'], [['klokka', 'klokka åtte', 'um acht'], ['på', 'på fredag', 'am Freitag'], ['om', 'om kvelden', 'abends'],
                                                      ['i', 'i juni', 'im Juni'], ['om', 'om ti minutter', 'in zehn Minuten'], ['for … siden', 'for en uke siden', 'vor einer Woche'],
                                                      ['før / etter', 'før jobb / etter jobb', 'vor / nach der Arbeit'], ['fra … til', 'fra ni til fire', 'von neun bis vier']]),
       ex=[('Jeg kommer om fem minutter.', 'Ich komme in fünf Minuten.'), ('Jeg flyttet hit for to år siden.', 'Ich bin vor zwei Jahren hierher gezogen.'),
           ('Butikken er åpen fra ni til åtte.', 'Der Laden hat von neun bis acht geöffnet.')],
       mistakes=[('i fem minutter (für «in fünf Minuten»)', 'om fem minutter', 'Zukunft: om + Zeitraum.'), ('før to år', 'for to år siden', '«vor zwei Jahren» = for to år siden.')])
L.word('før', 'vor (zeitlich); bevor', 'preposition', 'Jeg trener før jobb.', 'Ich trainiere vor der Arbeit.')
L.word('etter', 'nach', 'preposition', 'Etter middag går vi tur.', 'Nach dem Essen gehen wir spazieren.')
L.word('fra', 'von, aus', 'preposition', 'Jeg jobber fra ni til fire.', 'Ich arbeite von neun bis vier.')
L.word('til', 'bis; zu', 'preposition', 'Butikken er åpen til ti.', 'Der Laden hat bis zehn geöffnet.')
L.word('siden', 'her (vor … : for … siden)', 'adverb', 'Jeg kom for en uke siden.', 'Ich bin vor einer Woche gekommen.')
L.word('snart', 'bald, gleich', 'adverb', 'Bussen kommer snart.', 'Der Bus kommt gleich.')
L.word('nå', 'jetzt', 'adverb', 'Jeg må gå nå.', 'Ich muss jetzt gehen.')
L.adj('åpen', 'geöffnet, offen', 'åpent', 'åpne', 'Er butikken åpen på søndag?', 'Hat der Laden am Sonntag geöffnet?')
L.verb('flytte', 'umziehen', 'flytter', 'flyttet', 'har flyttet', 'Vi flyttet hit for et år siden.', 'Wir sind vor einem Jahr hierher gezogen.')
L.verb('åpne', 'öffnen', 'åpner', 'åpnet', 'har åpnet', 'Butikken åpner klokka ni.', 'Der Laden öffnet um neun.')
L.verb('stenge', 'schließen', 'stenger', 'stengte', 'har stengt', 'Banken stenger klokka tre.', 'Die Bank schließt um drei.')
L.examples([('Møtet begynner om ti minutter.', 'Das Treffen beginnt in zehn Minuten.'), ('Jeg kom til Norge for tre år siden.', 'Ich bin vor drei Jahren nach Norwegen gekommen.'),
            ('Etter jobb trener jeg.', 'Nach der Arbeit trainiere ich.'), ('Legekontoret er åpent fra åtte til fire.', 'Die Arztpraxis hat von acht bis vier geöffnet.'),
            ('I jula besøker vi familien.', 'An Weihnachten besuchen wir die Familie.')])
L.dialog('Åpningstider', 'Ein Kunde ruft beim Friseur an.', ('Kunde', 'Frisør'), [
    ('A', 'Hei! Når er dere åpne på lørdag?', 'Hallo! Wann habt ihr am Samstag geöffnet?'),
    ('B', 'På lørdag er vi åpne fra ti til tre.', 'Am Samstag haben wir von zehn bis drei geöffnet.'),
    ('A', 'Har dere en ledig time før lunsj?', 'Habt ihr vor dem Mittag einen freien Termin?'),
    ('B', 'Ja, klokka halv tolv.', 'Ja, um halb zwölf.'),
    ('A', 'Supert. Og jeg kan komme om en halv time i dag også?', 'Super. Und kann ich heute auch in einer halben Stunde kommen?'),
    ('B', 'Beklager, i dag stenger vi om tjue minutter.', 'Tut mir leid, heute schließen wir in zwanzig Minuten.')])
L.prep('Bussen kommer ___ fem minutter.', 'Der Bus kommt in fünf Minuten.', ['om', 'i', 'på'], 'om', 'A1-tidsprep')
L.prep('Jeg har ferie ___ juli.', 'Ich habe im Juli Urlaub.', ['i', 'på', 'om'], 'i', 'A1-tidsprep')
L.prep('Vi ses ___ fredag.', 'Wir sehen uns am Freitag.', ['på', 'i', 'om'], 'på', 'A1-tidsprep')
L.prep('Jeg trener ___ jobb, klokka seks om morgenen.', 'Ich trainiere vor der Arbeit, um sechs Uhr morgens.', ['før', 'etter', 'fra'], 'før', 'A1-tidsprep')
L.prep('Jeg flyttet hit ___ to år siden.', 'Ich bin vor zwei Jahren hierher gezogen.', ['for', 'før', 'i'], 'for', 'A1-tidsprep')
L.prep('Banken er åpen ___ ni til tre.', 'Die Bank hat von neun bis drei geöffnet.', ['fra', 'på', 'om'], 'fra', 'A1-tidsprep')
L.tno('Ich komme in zehn Minuten.', 'Jeg kommer om ti minutter.', 'A1-tidsprep', [('i ti minutter', 'word', 'Zukunft: om + Zeitraum.')])
L.tno('Ich bin vor einem Jahr nach Norwegen gekommen.', ['Jeg kom til Norge for et år siden.', 'For et år siden kom jeg til Norge.'], 'A1-tidsprep', [('før et år', 'word', 'vor = for … siden.')])
L.tno('Nach der Arbeit kaufe ich ein.', ['Etter jobb handler jeg.', 'Jeg handler etter jobb.'], 'A1-tidsprep')
L.fix('Vi spiser i fem minutter. (= in fünf Minuten)', ['Vi spiser om fem minutter.', 'Vi spiser om fem minutter. (= in fünf Minuten)'], 'word', 'Zukunft: om + Zeitraum.', 'A1-tidsprep')
L.fix('Jeg jobber på morgenen.', 'Jeg jobber om morgenen.', 'word', 'Tageszeiten regelmäßig: om morgenen.', 'A1-tidsprep')
L.listen('Wann hat der Friseur am Samstag geöffnet?', 'På lørdag er vi åpne fra ti til tre.', ['10–15 Uhr', '9–15 Uhr', '10–13 Uhr'], '10–15 Uhr')
L.listen('Wann schließt der Friseur heute?', 'Beklager, i dag stenger vi om tjue minutter.', ['In zwanzig Minuten', 'Um zwanzig Uhr', 'Vor zwanzig Minuten'], 'In zwanzig Minuten')
L.dict('Møtet begynner om ti minutter.', 'Das Treffen beginnt in zehn Minuten.')
L.dict('Jeg kom til Norge for tre år siden.', 'Ich bin vor drei Jahren nach Norwegen gekommen.')
L.open('Erzähle: Seit wann lernst du Norwegisch, wann hast du Kurs und was machst du vor und nach dem Lernen? (4–5 Sätze)',
       ['for … siden', 'på mandag', 'om kvelden', 'fra … til', 'før', 'etter', 'om'],
       ['Jeg begynte å lære norsk for et halvt år siden.', 'Jeg har kurs på tirsdag og torsdag.', 'Kurset er fra seks til åtte om kvelden.', 'Før kurset spiser jeg middag.', 'Etter kurset går jeg hjem.'],
       ['Richtige Präposition: på (Wochentag), om (Tageszeit, Zukunft), i (Monat).', '«vor … » mit for … siden.', 'V2 nach Zeitangabe am Satzanfang.'])
L.speak('Jeg kommer om fem minutter.', 'Ich komme in fünf Minuten.')
L.save()
print('A1-M08 ok')
