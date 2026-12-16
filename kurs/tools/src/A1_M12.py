import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 In der Stadt ----------------
L = Lesson('A1-M12-L01', 'Orte in der Stadt',
           ['Wichtige Gebäude und Orte benennen', '«på» und «i» bei Orten richtig benutzen', 'Sagen, wohin man geht'], 'A1-M11-L04')
L.rule('A1-paa-i-sted', 'på oder i?',
       ['Viele öffentliche Orte stehen mit «på»: på posten, på banken, på biblioteket, på apoteket, på kino, på stasjonen, på sykehuset, på skolen, på jobb.',
        'Mit «i» stehen Länder, Städte und geschlossene Räume: i Oslo, i byen, i butikken, i parken, i kirka.',
        'Wohin? Meist «til»: Jeg går til banken. Feste Ausdrücke: gå på kino, gå på butikken (umgangssprachlich).',
        'Diese Verbindungen muss man lernen – es gibt keine feste Regel.'],
       table=(['på', 'i'], [['på posten', 'i Bergen'], ['på banken', 'i butikken'], ['på biblioteket', 'i parken'], ['på apoteket', 'i sentrum'], ['på stasjonen', 'i kirka']]),
       ex=[('Jeg er på biblioteket.', 'Ich bin in der Bibliothek.'), ('Vi møtes i parken.', 'Wir treffen uns im Park.'), ('Hun går til apoteket.', 'Sie geht zur Apotheke.')],
       mistakes=[('i banken (meist)', 'på banken', 'Bank: på.'), ('på Oslo', 'i Oslo', 'Städte: i.')])
L.noun('by', 'en', 'Stadt', 'byen', 'byer', 'byene', 'Byen er liten.', 'Die Stadt ist klein.')
L.noun('sentrum', 'et', 'Zentrum, Innenstadt', 'sentrum', 'sentre', 'sentrene', 'Jeg jobber i sentrum.', 'Ich arbeite in der Innenstadt.', note='Meist ohne Endung: i sentrum.')
L.noun('bank', 'en', 'Bank', 'banken', 'banker', 'bankene', 'Banken stenger klokka tre.', 'Die Bank schließt um drei.')
L.noun('post', 'en', 'Post', 'posten', 'poster', 'postene', 'Jeg henter en pakke på posten.', 'Ich hole ein Paket bei der Post ab.')
L.noun('bibliotek', 'et', 'Bibliothek', 'biblioteket', 'bibliotek', 'bibliotekene', 'Jeg låner bøker på biblioteket.', 'Ich leihe Bücher in der Bibliothek aus.')
L.noun('apotek', 'et', 'Apotheke', 'apoteket', 'apotek', 'apotekene', 'Apoteket er åpent til ni.', 'Die Apotheke hat bis neun geöffnet.')
L.noun('sykehus', 'et', 'Krankenhaus', 'sykehuset', 'sykehus', 'sykehusene', 'Hun jobber på sykehuset.', 'Sie arbeitet im Krankenhaus.')
L.noun('kirke', 'ei', 'Kirche', 'kirka', 'kirker', 'kirkene', 'Kirka er gammel.', 'Die Kirche ist alt.')
L.noun('kino', 'en', 'Kino', 'kinoen', 'kinoer', 'kinoene', 'Vi går på kino i kveld.', 'Wir gehen heute Abend ins Kino.')
L.noun('stasjon', 'en', 'Bahnhof, Station', 'stasjonen', 'stasjoner', 'stasjonene', 'Stasjonen ligger i sentrum.', 'Der Bahnhof liegt in der Innenstadt.')
L.noun('torg', 'et', 'Marktplatz', 'torget', 'torg', 'torgene', 'Vi møtes på torget.', 'Wir treffen uns auf dem Marktplatz.')
L.noun('museum', 'et', 'Museum', 'museet', 'museer', 'museene', 'Museet er gratis på søndag.', 'Das Museum ist sonntags kostenlos.')
L.verb('møtes', 'sich treffen', 'møtes', 'møttes', 'har møttes', 'Skal vi møtes på torget?', 'Treffen wir uns auf dem Marktplatz?')
L.verb('låne', 'leihen, ausleihen', 'låner', 'lånte', 'har lånt', 'Jeg låner ei bok.', 'Ich leihe ein Buch aus.')
L.verb('hente', 'abholen, holen', 'henter', 'hentet', 'har hentet', 'Jeg henter barna.', 'Ich hole die Kinder ab.')
L.examples([('Jeg går på posten og så til banken.', 'Ich gehe zur Post und dann zur Bank.'), ('Vi bor i sentrum.', 'Wir wohnen in der Innenstadt.'),
            ('Hun låner bøker på biblioteket.', 'Sie leiht Bücher in der Bibliothek aus.'), ('Skal vi gå på kino i kveld?', 'Wollen wir heute Abend ins Kino gehen?'),
            ('Museet ligger ved torget.', 'Das Museum liegt am Marktplatz.')])
L.dialog('Ærend i byen', 'Zwei Freundinnen erledigen Besorgungen.', ('Lene', 'Karin'), [
    ('A', 'Hva skal du gjøre i byen?', 'Was machst du in der Stadt?'),
    ('B', 'Først må jeg på apoteket, og så på posten.', 'Zuerst muss ich zur Apotheke und dann zur Post.'),
    ('A', 'Jeg skal på biblioteket. Skal vi møtes etterpå?', 'Ich gehe in die Bibliothek. Treffen wir uns danach?'),
    ('B', 'Gjerne! På kafeen ved torget?', 'Gern! Im Café am Marktplatz?'),
    ('A', 'Perfekt. Klokka to?', 'Perfekt. Um zwei?')])
L.prep('Jeg låner bøker ___ biblioteket.', 'Ich leihe Bücher in der Bibliothek aus.', ['på', 'i', 'til'], 'på', 'A1-paa-i-sted')
L.prep('Vi bor ___ Trondheim.', 'Wir wohnen in Trondheim.', ['i', 'på', 'til'], 'i', 'A1-paa-i-sted')
L.prep('Hun jobber ___ sykehuset.', 'Sie arbeitet im Krankenhaus.', ['på', 'i', 'ved'], 'på', 'A1-paa-i-sted')
L.prep('Barna leker ___ parken.', 'Die Kinder spielen im Park.', ['i', 'på', 'til'], 'i', 'A1-paa-i-sted')
L.prep('Jeg går ___ banken nå.', 'Ich gehe jetzt zur Bank.', ['til', 'i', 'fra'], 'til', 'A1-paa-i-sted')
L.tno('Wir gehen heute Abend ins Kino.', 'Vi går på kino i kveld.', 'A1-paa-i-sted', [('i kino', 'word', 'ins Kino = på kino.')])
L.tno('Ich hole ein Paket bei der Post ab.', 'Jeg henter en pakke på posten.', 'A1-paa-i-sted')
L.tno('Treffen wir uns auf dem Marktplatz?', 'Skal vi møtes på torget?', 'A1-paa-i-sted')
L.fix('Hun er i banken.', 'Hun er på banken.', 'word', 'Bank: på.', 'A1-paa-i-sted')
L.fix('Jeg bor på Bergen.', 'Jeg bor i Bergen.', 'word', 'Städte: i.', 'A1-paa-i-sted')
L.listen('Wohin muss Karin zuerst?', 'Først må jeg på apoteket, og så på posten.', ['Zur Apotheke', 'Zur Post', 'Zur Bibliothek'], 'Zur Apotheke')
L.listen('Wo treffen sie sich?', 'På kafeen ved torget?', ['Im Café am Marktplatz', 'In der Bibliothek', 'Am Bahnhof'], 'Im Café am Marktplatz')
L.dict('Jeg går på posten og så til banken.', 'Ich gehe zur Post und dann zur Bank.')
L.describe('Was gibt es in deiner Stadt und wohin gehst du oft? (5 Sätze)',
           ['I byen min er det …', 'Jeg går ofte på / til …', 'biblioteket', 'kino', 'parken', 'stasjonen', 'torget'],
           ['Jeg bor i en liten by.', 'I sentrum er det et torg og en gammel kirke.', 'Jeg går ofte på biblioteket.', 'I helga går vi i parken.', 'Stasjonen ligger ved sjøen.'],
           ['på/i richtig gewählt.', 'Wohin mit «til» oder festen Ausdrücken.', 'V2 bei Ortsangabe vorn.'])
L.speak('Først må jeg på apoteket, og så på posten.', 'Zuerst muss ich zur Apotheke und dann zur Post.')
L.save()

# ---------------- L02 Wegbeschreibung ----------------
L = Lesson('A1-M12-L02', 'Nach dem Weg fragen',
           ['Nach dem Weg fragen', 'Wegbeschreibungen verstehen und geben', 'Den Imperativ für Anweisungen benutzen'], 'A1-M12-L01')
L.rule('A1-imperativ', 'Der Imperativ',
       ['Der Imperativ ist der Infinitiv ohne -e: gå! ta! kjør! sving! Bei einsilbigen Verben bleibt alles: gå, ta, se.',
        'Endet der Infinitiv auf Doppelkonsonant + e, fällt das e weg: komme → kom!, glemme → glem!',
        'Höflicher mit «bare» oder «vær så snill»: Bare gå rett fram. / Vent litt, er du snill.'],
       table=(['Infinitiv', 'Imperativ'], [['å gå', 'Gå!'], ['å ta', 'Ta!'], ['å svinge', 'Sving!'], ['å komme', 'Kom!'], ['å følge', 'Følg!'], ['å krysse', 'Kryss!']]),
       ex=[('Gå rett fram!', 'Geh geradeaus!'), ('Ta til venstre ved kirka.', 'Bieg an der Kirche links ab.'), ('Kom hit!', 'Komm her!')],
       mistakes=[('Gåe rett fram!', 'Gå rett fram!', 'Einsilbig: gå.'), ('Komme hit!', 'Kom hit!', 'Imperativ ohne -e, Doppel-m wird einfach.')])
L.rule('A1-vei', 'Wegbeschreibung',
       ['Fragen: Unnskyld, hvordan kommer jeg til stasjonen? / Hvor ligger museet? / Er det langt?',
        'Antworten: rett fram (geradeaus), til venstre (nach links), til høyre (nach rechts), forbi (vorbei an), over gata (über die Straße), i krysset (an der Kreuzung).',
        'Entfernung: Det er ikke langt. Det tar fem minutter å gå.'],
       ex=[('Gå rett fram og ta andre gate til høyre.', 'Geh geradeaus und nimm die zweite Straße rechts.'), ('Det er rett ved siden av banken.', 'Es ist direkt neben der Bank.'),
           ('Det tar ti minutter å gå.', 'Zu Fuß dauert es zehn Minuten.')],
       mistakes=[('på venstre', 'til venstre', 'Richtung: til venstre/høyre.')])
L.noun('gate', 'ei', 'Straße', 'gata', 'gater', 'gatene', 'Gå over gata.', 'Geh über die Straße.')
L.noun('kryss', 'et', 'Kreuzung', 'krysset', 'kryss', 'kryssene', 'Ta til høyre i krysset.', 'Bieg an der Kreuzung rechts ab.')
L.noun('lyskryss', 'et', 'Ampelkreuzung', 'lyskrysset', 'lyskryss', 'lyskryssene', 'Ved lyskrysset går du til venstre.', 'An der Ampel gehst du nach links.')
L.noun('hjørne', 'et', 'Ecke', 'hjørnet', 'hjørner', 'hjørnene', 'Banken er på hjørnet.', 'Die Bank ist an der Ecke.')
L.noun('vei', 'en', 'Weg, Straße', 'veien', 'veier', 'veiene', 'Kan du vise meg veien?', 'Kannst du mir den Weg zeigen?')
L.word('rett fram', 'geradeaus', 'adverb', 'Gå rett fram.', 'Geh geradeaus.')
L.word('til venstre', 'nach links', 'adverb', 'Ta til venstre.', 'Bieg links ab.')
L.word('til høyre', 'nach rechts', 'adverb', 'Sving til høyre.', 'Bieg rechts ab.')
L.word('forbi', 'vorbei (an)', 'preposition', 'Gå forbi kirka.', 'Geh an der Kirche vorbei.')
L.adj('langt', 'weit (Entfernung)', 'langt', 'lange', 'Er det langt herfra?', 'Ist es weit von hier?', note='Grundform: lang; «langt» als Adverb: weit.')
L.word('nær', 'nah', 'adjective', 'Stasjonen er nær.', 'Der Bahnhof ist nah.')
L.verb('svinge', 'abbiegen', 'svinger', 'svingte', 'har svingt', 'Sving til høyre!', 'Bieg rechts ab!')
L.verb('krysse', 'überqueren', 'krysser', 'krysset', 'har krysset', 'Kryss gata ved lyskrysset.', 'Überquere die Straße an der Ampel.')
L.verb('vise', 'zeigen', 'viser', 'viste', 'har vist', 'Kan du vise meg veien?', 'Kannst du mir den Weg zeigen?')
L.examples([('Unnskyld, hvordan kommer jeg til stasjonen?', 'Entschuldigung, wie komme ich zum Bahnhof?'), ('Gå rett fram og ta til venstre ved kirka.', 'Geh geradeaus und bieg an der Kirche links ab.'),
            ('Er det langt? – Nei, det tar fem minutter.', 'Ist es weit? – Nein, es dauert fünf Minuten.'), ('Banken er på hjørnet.', 'Die Bank ist an der Ecke.')])
L.dialog('Veien til museet', 'Ein Tourist fragt nach dem Weg.', ('Turist', 'Kvinne'), [
    ('A', 'Unnskyld, hvordan kommer jeg til museet?', 'Entschuldigung, wie komme ich zum Museum?'),
    ('B', 'Gå rett fram til lyskrysset.', 'Geh geradeaus bis zur Ampel.'),
    ('A', 'Til lyskrysset, ja.', 'Bis zur Ampel, ja.'),
    ('B', 'Der tar du til høyre. Gå forbi kirka. Museet ligger på venstre side.', 'Dort biegst du rechts ab. Geh an der Kirche vorbei. Das Museum liegt auf der linken Seite.'),
    ('A', 'Er det langt?', 'Ist es weit?'),
    ('B', 'Nei, bare ti minutter å gå.', 'Nein, nur zehn Minuten zu Fuß.')])
L.vconj('å gå → Imperativ', 'Imperativ', ['gå', 'gå!'], 'A1-imperativ')
L.vconj('å komme → Imperativ', 'Imperativ', ['kom', 'kom!'], 'A1-imperativ')
L.vconj('å svinge → Imperativ', 'Imperativ', ['sving', 'sving!'], 'A1-imperativ')
L.vconj('å vente → Imperativ', 'Imperativ', ['vent', 'vent!'], 'A1-imperativ')
L.cw('Ta ___ venstre ved kirka.', 'Bieg an der Kirche links ab.', ['til', 'på', 'i'], 'til', 'A1-vei')
L.cw('Gå ___ fram.', 'Geh geradeaus.', ['rett', 'riktig', 'retten'], 'rett', 'A1-vei')
L.cw('Banken er på ___.', 'Die Bank ist an der Ecke.', ['hjørnet', 'krysset', 'veien'], 'hjørnet', 'A1-vei')
L.tno('Wie komme ich zum Bahnhof?', 'Hvordan kommer jeg til stasjonen?', 'A1-vei')
L.tno('Geh geradeaus und bieg rechts ab.', ['Gå rett fram og ta til høyre.', 'Gå rett fram og sving til høyre.'], 'A1-vei')
L.tno('Ist es weit?', ['Er det langt?', 'Er det langt herfra?'], 'A1-vei')
L.fix('Komme hit!', 'Kom hit!', 'form', 'Imperativ: kom.', 'A1-imperativ')
L.fix('Ta på høyre i krysset.', 'Ta til høyre i krysset.', 'word', 'Richtung: til høyre.', 'A1-vei')
L.listen('Wo liegt das Museum?', 'Der tar du til høyre. Gå forbi kirka. Museet ligger på venstre side.', ['Rechts abbiegen, an der Kirche vorbei, links', 'Links abbiegen, dann rechts', 'Geradeaus, an der Ampel'], 'Rechts abbiegen, an der Kirche vorbei, links')
L.listen('Wie weit ist es?', 'Nei, bare ti minutter å gå.', ['Zehn Minuten zu Fuß', 'Zwei Minuten', 'Eine Stunde'], 'Zehn Minuten zu Fuß')
L.dict('Gå rett fram og ta til venstre.', 'Geh geradeaus und bieg links ab.')
L.describe('Beschreibe den Weg von deiner Wohnung zum nächsten Laden oder zur Haltestelle (4–5 Sätze mit Imperativ).',
           ['Gå …', 'Ta til venstre / høyre', 'rett fram', 'forbi', 'i krysset', 'Det tar … minutter.'],
           ['Gå ut av huset og ta til venstre.', 'Gå rett fram til krysset.', 'Kryss gata ved lyskrysset.', 'Gå forbi skolen.', 'Butikken ligger på høyre side. Det tar fem minutter.'],
           ['Imperativ richtig (gå, ta, kryss).', 'til venstre / til høyre.', 'Logische Reihenfolge.'])
L.speak('Unnskyld, hvordan kommer jeg til museet?', 'Entschuldigung, wie komme ich zum Museum?')
L.save()

# ---------------- L03 Öffentlicher Verkehr ----------------
L = Lesson('A1-M12-L03', 'Mit Bus, Bahn und Fähre',
           ['Verkehrsmittel benennen', '«ta bussen», «med bussen» und «kjøre/reise» richtig benutzen', 'Fahrkarten kaufen und nach Abfahrtszeiten fragen'], 'A1-M12-L02')
L.rule('A1-transport', 'Wie fährst du?',
       ['Ein Verkehrsmittel nehmen: ta bussen / toget / trikken / ferja / fly.',
        'Mit dem …: med bussen, med tog, med bil. Jeg reiser med tog til Bergen.',
        'Zu Fuß: gå (å gå = gehen). Mit dem Rad: sykle. Selbst Auto fahren: kjøre.',
        '«fahren» als Reise: reise / dra. Jeg drar til Oslo i morgen.'],
       ex=[('Jeg tar bussen til jobben.', 'Ich nehme den Bus zur Arbeit.'), ('Vi reiser med tog.', 'Wir fahren mit dem Zug.'), ('Hun kjører bil.', 'Sie fährt Auto.')],
       mistakes=[('Jeg fahrer med bussen.', 'Jeg tar bussen.', '«fahren» im Bus = ta bussen / reise med bussen.'), ('Jeg kjører med bussen.', 'Jeg tar bussen.', '«kjøre» = selbst lenken.')])
L.noun('buss', 'en', 'Bus', 'bussen', 'busser', 'bussene', 'Bussen er sen.', 'Der Bus ist spät.')
L.noun('trikk', 'en', 'Straßenbahn', 'trikken', 'trikker', 'trikkene', 'Jeg tar trikken til sentrum.', 'Ich nehme die Straßenbahn ins Zentrum.')
L.noun('ferje', 'ei', 'Fähre', 'ferja', 'ferjer', 'ferjene', 'Ferja går hver time.', 'Die Fähre fährt jede Stunde.')
L.noun('fly', 'et', 'Flugzeug', 'flyet', 'fly', 'flyene', 'Flyet går klokka seks.', 'Das Flugzeug fliegt um sechs.')
L.noun('billett', 'en', 'Fahrkarte, Ticket', 'billetten', 'billetter', 'billettene', 'Jeg kjøper billett i appen.', 'Ich kaufe das Ticket in der App.')
L.noun('holdeplass', 'en', 'Haltestelle', 'holdeplassen', 'holdeplasser', 'holdeplassene', 'Holdeplassen er foran skolen.', 'Die Haltestelle ist vor der Schule.')
L.noun('perrong', 'en', 'Bahnsteig', 'perrongen', 'perronger', 'perrongene', 'Toget går fra perrong tre.', 'Der Zug fährt von Gleis drei.')
L.noun('flyplass', 'en', 'Flughafen', 'flyplassen', 'flyplasser', 'flyplassene', 'Hvordan kommer jeg til flyplassen?', 'Wie komme ich zum Flughafen?')
L.verb('kjøre', 'fahren (selbst lenken)', 'kjører', 'kjørte', 'har kjørt', 'Hun kjører bil til jobben.', 'Sie fährt mit dem Auto zur Arbeit.')
L.verb('reise', 'reisen, fahren', 'reiser', 'reiste', 'har reist', 'Vi reiser med tog.', 'Wir fahren mit dem Zug.')
L.verb('bytte', 'umsteigen; tauschen', 'bytter', 'byttet', 'har byttet', 'Du må bytte i Drammen.', 'Du musst in Drammen umsteigen.')
L.verb('gå av', 'aussteigen', 'går av', 'gikk av', 'har gått av', 'Jeg går av ved neste holdeplass.', 'Ich steige an der nächsten Haltestelle aus.')
L.verb('gå på', 'einsteigen', 'går på', 'gikk på', 'har gått på', 'Vi går på bussen her.', 'Wir steigen hier in den Bus ein.')
L.adj('forsinket', 'verspätet', 'forsinket', 'forsinkede', 'Toget er forsinket.', 'Der Zug hat Verspätung.')
L.examples([('Jeg tar bussen til jobben hver dag.', 'Ich nehme jeden Tag den Bus zur Arbeit.'), ('Når går neste tog til Bergen?', 'Wann fährt der nächste Zug nach Bergen?'),
            ('Du må bytte i Drammen.', 'Du musst in Drammen umsteigen.'), ('Toget er forsinket.', 'Der Zug hat Verspätung.'),
            ('Jeg går av ved neste holdeplass.', 'Ich steige an der nächsten Haltestelle aus.')])
L.dialog('På stasjonen', 'Am Fahrkartenschalter.', ('Reisende', 'Billettselger'), [
    ('A', 'Hei! En billett til Lillehammer, takk.', 'Hallo! Eine Fahrkarte nach Lillehammer, bitte.'),
    ('B', 'En vei eller tur-retur?', 'Einfach oder hin und zurück?'),
    ('A', 'Tur-retur. Når går neste tog?', 'Hin und zurück. Wann fährt der nächste Zug?'),
    ('B', 'Klokka 10.15 fra perrong to. Du må ikke bytte.', 'Um 10.15 Uhr von Gleis zwei. Du musst nicht umsteigen.'),
    ('A', 'Flott. Hvor lang tid tar det?', 'Toll. Wie lange dauert es?'),
    ('B', 'Omtrent to timer.', 'Ungefähr zwei Stunden.')])
L.cw('Jeg ___ bussen til jobben.', 'Ich nehme den Bus zur Arbeit.', ['tar', 'kjører', 'går'], 'tar', 'A1-transport')
L.cw('Vi reiser ___ tog til Oslo.', 'Wir fahren mit dem Zug nach Oslo.', ['med', 'på', 'i'], 'med', 'A1-transport')
L.cw('Hun ___ bil til jobben.', 'Sie fährt mit dem Auto zur Arbeit.', ['kjører', 'tar', 'reiser'], 'kjører', 'A1-transport')
L.cw('Du må ___ i Drammen.', 'Du musst in Drammen umsteigen.', ['bytte', 'gå av', 'reise'], 'bytte', 'A1-transport')
L.tno('Wann fährt der nächste Bus?', ['Når går neste buss?', 'Når går den neste bussen?'], 'A1-transport')
L.tno('Eine Fahrkarte nach Bergen, bitte.', 'En billett til Bergen, takk.', 'A1-transport')
L.tno('Der Zug hat Verspätung.', 'Toget er forsinket.', 'A1-transport')
L.tno('Ich steige an der nächsten Haltestelle aus.', 'Jeg går av ved neste holdeplass.', 'A1-transport')
L.fix('Jeg kjører med bussen.', ['Jeg tar bussen.', 'Jeg reiser med bussen.'], 'word', '«kjøre» = selbst lenken.', 'A1-transport')
L.listen('Wann fährt der Zug?', 'Klokka 10.15 fra perrong to.', ['10:15 von Gleis 2', '10:50 von Gleis 2', '10:15 von Gleis 3'], '10:15 von Gleis 2')
L.listen('Wie lange dauert die Fahrt?', 'Omtrent to timer.', ['Etwa zwei Stunden', 'Zwanzig Minuten', 'Drei Stunden'], 'Etwa zwei Stunden')
L.dict('Når går neste tog til Bergen?', 'Wann fährt der nächste Zug nach Bergen?')
L.dict('Du må bytte i Drammen.', 'Du musst in Drammen umsteigen.')
L.open('Wie kommst du zur Arbeit oder zum Kurs? Beschreibe deinen Weg (4 Sätze).',
       ['tar bussen / trikken', 'går', 'sykler', 'kjører', 'bytter', 'går av', 'Det tar …'],
       ['Jeg går til holdeplassen.', 'Der tar jeg bussen til sentrum.', 'I sentrum bytter jeg til trikken.', 'Det tar omtrent tretti minutter.'],
       ['ta + Verkehrsmittel / med + Verkehrsmittel.', 'kjøre nur für selbst fahren.', 'Zeitangabe mit «Det tar …».'])
L.speak('En billett til Lillehammer, takk.', 'Eine Fahrkarte nach Lillehammer, bitte.')
L.save()

# ---------------- L04 Ortsfragen ----------------
L = Lesson('A1-M12-L04', 'Wo ist …? Orte erfragen und beschreiben',
           ['Hvor? und Hvor … hen? unterscheiden', 'her/der, hit/dit benutzen', 'Lage in der Stadt beschreiben'], 'A1-M12-L03')
L.rule('A1-her-hit', 'her – hit, der – dit, hjemme – hjem',
       ['Norwegisch unterscheidet Ort (wo?) und Richtung (wohin?) wie das Deutsche «hier/hierher»:',
        'her (hier) – hit (hierher) · der (dort) – dit (dorthin) · hjemme (zu Hause) – hjem (nach Hause) · ute (draußen) – ut (hinaus) · inne (drinnen) – inn (hinein).',
        'Wo? = Hvor? · Wohin? = Hvor … hen? / Hvor skal du?'],
       table=(['Wo? (Ort)', 'Wohin? (Richtung)'], [['her', 'hit'], ['der', 'dit'], ['hjemme', 'hjem'], ['ute', 'ut'], ['inne', 'inn'], ['oppe', 'opp'], ['nede', 'ned']]),
       ex=[('Jeg er hjemme.', 'Ich bin zu Hause.'), ('Jeg går hjem.', 'Ich gehe nach Hause.'), ('Kom hit!', 'Komm her!'), ('Hvor skal du hen?', 'Wohin gehst du?')],
       mistakes=[('Jeg går hjemme.', 'Jeg går hjem.', 'Richtung: hjem.'), ('Kom her!', 'Kom hit!', 'Richtung: hit.')])
L.word('her', 'hier', 'adverb', 'Jeg bor her.', 'Ich wohne hier.')
L.word('hit', 'hierher', 'adverb', 'Kom hit!', 'Komm hierher!')
L.word('der', 'dort', 'adverb', 'Butikken er der.', 'Der Laden ist dort.')
L.word('dit', 'dorthin', 'adverb', 'Vi går dit nå.', 'Wir gehen jetzt dorthin.')
L.word('hjemme', 'zu Hause', 'adverb', 'Er du hjemme?', 'Bist du zu Hause?')
L.word('hjem', 'nach Hause', 'adverb', 'Jeg går hjem.', 'Ich gehe nach Hause.')
L.word('ut', 'hinaus, raus', 'adverb', 'Vi går ut i kveld.', 'Wir gehen heute Abend aus.')
L.word('inne', 'drinnen', 'adverb', 'Barna er inne.', 'Die Kinder sind drinnen.')
L.word('inn', 'hinein, rein', 'adverb', 'Kom inn!', 'Komm rein!')
L.word('borte', 'weg; drüben', 'adverb', 'Stasjonen er der borte.', 'Der Bahnhof ist dort drüben.')
L.word('langt unna', 'weit weg', 'adverb', 'Flyplassen er langt unna.', 'Der Flughafen ist weit weg.')
L.verb('dra', 'fahren, gehen (weg)', 'drar', 'dro', 'har dratt', 'Jeg drar hjem nå.', 'Ich fahre jetzt nach Hause.')
L.examples([('Hvor er du? – Jeg er hjemme.', 'Wo bist du? – Ich bin zu Hause.'), ('Hvor skal du hen? – Jeg skal hjem.', 'Wohin gehst du? – Ich gehe nach Hause.'),
            ('Kom inn! Det er kaldt ute.', 'Komm rein! Draußen ist es kalt.'), ('Stasjonen er der borte.', 'Der Bahnhof ist dort drüben.'),
            ('Vi drar dit i morgen.', 'Wir fahren morgen dorthin.')])
L.dialog('Hvor er du?', 'Ein Telefonat zwischen Geschwistern.', ('Ida', 'Ole'), [
    ('A', 'Hei, hvor er du?', 'Hallo, wo bist du?'),
    ('B', 'Jeg er i byen. Jeg går hjem snart.', 'Ich bin in der Stadt. Ich gehe bald nach Hause.'),
    ('A', 'Er det langt unna?', 'Ist das weit weg?'),
    ('B', 'Nei, jeg er ved stasjonen. Er du hjemme?', 'Nein, ich bin am Bahnhof. Bist du zu Hause?'),
    ('A', 'Ja. Kom hit før seks, mamma lager middag.', 'Ja. Komm vor sechs her, Mama kocht.'),
    ('B', 'Ok, jeg kommer!', 'Okay, ich komme!')])
L.cw('Jeg er ___. (zu Hause)', 'Ich bin zu Hause.', ['hjemme', 'hjem'], 'hjemme', 'A1-her-hit')
L.cw('Jeg går ___ nå.', 'Ich gehe jetzt nach Hause.', ['hjem', 'hjemme'], 'hjem', 'A1-her-hit')
L.cw('Kom ___!', 'Komm hierher!', ['hit', 'her'], 'hit', 'A1-her-hit')
L.cw('Barna leker ___. (draußen)', 'Die Kinder spielen draußen.', ['ute', 'ut'], 'ute', 'A1-her-hit')
L.cw('Kom ___! Det er kaldt.', 'Komm rein! Es ist kalt.', ['inn', 'inne'], 'inn', 'A1-her-hit')
L.cw('Vi bor ___.', 'Wir wohnen hier.', ['her', 'hit'], 'her', 'A1-her-hit')
L.tno('Wohin gehst du?', ['Hvor skal du hen?', 'Hvor skal du?', 'Hvor går du?'], 'A1-her-hit')
L.tno('Ich bin zu Hause.', 'Jeg er hjemme.', 'A1-her-hit')
L.tno('Wir gehen heute Abend aus.', 'Vi går ut i kveld.', 'A1-her-hit')
L.fix('Jeg kommer hjemme klokka fem.', 'Jeg kommer hjem klokka fem.', 'word', 'Richtung: hjem.', 'A1-her-hit')
L.fix('Kan du komme her?', 'Kan du komme hit?', 'word', 'Richtung: hit.', 'A1-her-hit')
L.listen('Wo ist Ole?', 'Nei, jeg er ved stasjonen.', ['Am Bahnhof', 'Zu Hause', 'Im Laden'], 'Am Bahnhof')
L.dict('Hvor skal du hen?', 'Wohin gehst du?')
L.dict('Kom inn! Det er kaldt ute.', 'Komm rein! Draußen ist es kalt.')
L.message('Schreibe eine SMS: Wo bist du jetzt, wohin gehst du, wann kommst du nach Hause?',
          ['Jeg er …', 'Jeg skal …', 'Jeg kommer hjem …', 'her', 'dit', 'hjem'],
          'Hei! Jeg er på biblioteket nå. Etterpå skal jeg på butikken. Jeg kommer hjem klokka seks. Trenger du noe?',
          ['Ort (hjemme, her) und Richtung (hjem, hit) unterschieden.', 'Uhrzeit mit klokka.', 'V2 in jedem Satz.'], minWords=15)
L.speak('Jeg er i byen. Jeg går hjem snart.', 'Ich bin in der Stadt. Ich gehe bald nach Hause.')
L.save()
print('A1-M12 ok')
