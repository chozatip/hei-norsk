import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Reise planen ----------------
L = Lesson('A2-M18-L01', 'En tur til Nord-Norge: eine Reise planen',
           ['Verkehrsmittel vergleichen und Fahrkarten kaufen', 'Reisezeiten und Verbindungen erfragen', 'Reisepläne beschreiben'], 'A2-M17-L03')
L.rule('A2-reise', 'Reisen: Wörter und Wendungen',
       ['Mit Verkehrsmittel: ta toget / bussen / ferja / fly; reise med tog / med fly / med bil. Fliegen: fly til Tromsø.',
        'Fahrkarte: en enkeltbillett (einfach), en tur-retur(-billett) (hin und zurück), en månedsbillett. Kaufen: kjøpe billett på nett / i appen.',
        'Fragen: Når går neste tog til …? Hvor lang tid tar det? Må jeg bytte? (umsteigen) Fra hvilket spor / hvilken gate går det?',
        'Hinkommen: komme fram (ankommen), være framme klokka … ; dra/reise fra … klokka …'],
       table=(['Frage', 'Antwort'], [['Hvor lang tid tar det?', 'Det tar sju timer.'], ['Må jeg bytte?', 'Ja, du må bytte i Trondheim.'], ['Når er toget framme?', 'Det er framme 16.40.'], ['Hva koster en tur-retur?', 'Den koster 1 200 kroner.']]),
       ex=[('Vi tar nattoget til Bodø.', 'Wir nehmen den Nachtzug nach Bodø.'), ('Hvor lang tid tar ferja?', 'Wie lange dauert die Fähre?'), ('Jeg kjøpte billetten i appen.', 'Ich habe die Fahrkarte in der App gekauft.')],
       mistakes=[('Vi kjører med fly.', 'Vi flyr. / Vi reiser med fly.', '«kjøre» nur mit Auto/Bus als Fahrer.'), ('Hvor lang tid trenger det?', 'Hvor lang tid tar det?', 'Dauer: ta tid.')])
L.noun('billett', 'm', 'Fahrkarte, Ticket', 'billetten', 'billetter', 'billettene', 'Har du kjøpt billett?', 'Hast du ein Ticket gekauft?')
L.noun('ferje', 'f', 'Fähre', 'ferja', 'ferjer', 'ferjene', 'Ferja går hver time.', 'Die Fähre fährt jede Stunde.')
L.noun('fly', 'n', 'Flugzeug', 'flyet', 'fly', 'flyene', 'Flyet går klokka sju.', 'Das Flugzeug geht um sieben.')
L.noun('spor', 'n', 'Gleis', 'sporet', 'spor', 'sporene', 'Toget går fra spor 3.', 'Der Zug fährt von Gleis 3.')
L.noun('flyplass', 'm', 'Flughafen', 'flyplassen', 'flyplasser', 'flyplassene', 'Vi tar flytoget til flyplassen.', 'Wir nehmen den Flughafenzug zum Flughafen.')
L.noun('reise', 'f', 'Reise', 'reisa', 'reiser', 'reisene', 'God reise!', 'Gute Reise!', defSgAlt='reisen')
L.phrase('tur-retur', 'hin und zurück', 'En tur-retur til Bergen, takk.', 'Einmal hin und zurück nach Bergen, bitte.')
L.verb('bytte', 'umsteigen; tauschen', 'bytter', 'byttet', 'har byttet', 'Du må bytte i Trondheim.', 'Du musst in Trondheim umsteigen.')
L.verb('fly', 'fliegen', 'flyr', 'fløy', 'har fløyet', 'Vi flyr til Tromsø i morgen.', 'Wir fliegen morgen nach Tromsø.')
L.verb('dra', 'fahren, aufbrechen', 'drar', 'dro', 'har dratt', 'Vi drar klokka seks.', 'Wir brechen um sechs auf.')
L.examples([('Hvor lang tid tar det med tog fra Oslo til Bergen?', 'Wie lange dauert es mit dem Zug von Oslo nach Bergen?'), ('Det tar omtrent sju timer.', 'Es dauert ungefähr sieben Stunden.'),
            ('Vi flyr til Tromsø og tar Hurtigruten tilbake.', 'Wir fliegen nach Tromsø und nehmen die Hurtigruten zurück.'), ('Du må bytte buss i sentrum.', 'Du musst im Zentrum den Bus wechseln.'), ('Toget er framme klokka halv fem.', 'Der Zug kommt um halb fünf an.')])
L.dialog('På Oslo S', 'Am Fahrkartenschalter.', ('Reisende', 'Billettselger'), [
    ('A', 'Hei, jeg skal til Trondheim i morgen. Når går togene?', 'Hallo, ich fahre morgen nach Trondheim. Wann fahren die Züge?'),
    ('B', 'Det går et tog klokka 8.05 og et klokka 14.05.', 'Es fährt ein Zug um 8.05 und einer um 14.05.'),
    ('A', 'Hvor lang tid tar det?', 'Wie lange dauert es?'),
    ('B', 'Litt under sju timer. Du trenger ikke å bytte.', 'Knapp sieben Stunden. Du musst nicht umsteigen.'),
    ('A', 'Fint. Én tur-retur med det første toget, takk. Jeg kommer tilbake på søndag.', 'Gut. Einmal hin und zurück mit dem ersten Zug, bitte. Ich komme am Sonntag zurück.'),
    ('B', 'Det blir 1 400 kroner. Toget går fra spor 4.', 'Das macht 1 400 Kronen. Der Zug fährt von Gleis 4.')])
L.cw('Hvor lang tid ___ det?', 'Wie lange dauert es?', ['tar', 'trenger', 'varer seg'], 'tar', 'A2-reise')
L.cw('Du må ___ i Trondheim.', 'Du musst in Trondheim umsteigen.', ['bytte', 'stige', 'skifte om'], 'bytte', 'A2-reise')
L.cw('Toget går fra ___ 4.', 'Der Zug fährt von Gleis 4.', ['spor', 'gate', 'perrongen'], 'spor', 'A2-reise')
L.cw('En ___ til Bergen, takk.', 'Einmal hin und zurück nach Bergen, bitte.', ['tur-retur', 'enkel', 'retur-tur'], 'tur-retur', 'A2-reise')
L.cw('Vi ___ til Tromsø i morgen.', 'Wir fliegen morgen nach Tromsø.', ['flyr', 'kjører med fly', 'flyger'], 'flyr', 'A2-reise')
L.mq('Det tar sju timer.', 'Hvor lang tid tar det?', 'Frage nach der Dauer', rule='A2-reise')
L.mq('Toget går klokka 8.05.', 'Når går toget?', 'Frage nach der Zeit', rule='A2-reise')
L.fix('Hvor lang tid trenger toget?', 'Hvor lang tid tar toget?', 'word', 'Dauer: ta.', 'A2-reise')
L.tno('Wie lange dauert die Fähre?', 'Hvor lang tid tar ferja?', 'A2-reise')
L.tno('Muss ich umsteigen?', 'Må jeg bytte?', 'A2-reise')
L.tno('Wir nehmen den Nachtzug nach Bodø.', 'Vi tar nattoget til Bodø.', 'A2-reise')
L.tno('Der Zug kommt um halb fünf an.', ['Toget er framme klokka halv fem.', 'Toget kommer fram klokka halv fem.'], 'A2-reise')
L.tde('Jeg kjøpte billetten i appen.', 'Ich habe die Fahrkarte in der App gekauft.', 'A2-reise')
L.listen('Wann fährt der erste Zug?', 'Det går et tog klokka 8.05 og et klokka 14.05.', ['8.05', '14.05', '8.50'], '8.05')
L.listen('Von welchem Gleis fährt der Zug?', 'Toget går fra spor 4.', ['Gleis 4', 'Gleis 14', 'Gleis 5'], 'Gleis 4')
L.listen_in('Wie viel kostet die Fahrkarte? (Zahl)', 'Det blir 1 400 kroner.', ['1400', '1 400', 'tusen fire hundre'])
L.dict('Hvor lang tid tar det med tog fra Oslo til Bergen?', 'Wie lange dauert es mit dem Zug von Oslo nach Bergen?')
L.dict('Du må bytte buss i sentrum.', 'Du musst im Zentrum den Bus wechseln.')
L.open('Plane eine Reise in Norwegen (5–6 Sätze): wohin, mit welchem Verkehrsmittel, wie lange es dauert, ob man umsteigen muss, was du dort machen willst.',
       ['vi skal reise til', 'vi tar', 'det tar', 'vi må bytte', 'vi er framme', 'vi har tenkt å'],
       'I påsken skal vi reise til Lofoten. Vi flyr fra Oslo til Bodø. Det tar halvannen time. I Bodø må vi bytte til ferja. Vi er framme i Moskenes om kvelden. Vi har tenkt å gå på tur og fiske.',
       ['Verkehrsmittel richtig (ta, fly, reise med).', 'Zukunft mit skal / Präsens.'])
L.speak('Hvor lang tid tar det, og må jeg bytte?', 'Wie lange dauert es, und muss ich umsteigen?')
L.save()

# ---------------- L02 Hotel ----------------
L = Lesson('A2-M18-L02', 'På hotellet: einchecken, fragen, reklamieren',
           ['Ein Hotelzimmer reservieren', 'An der Rezeption einchecken und Fragen stellen', 'Höflich ein Problem melden'], 'A2-M18-L01')
L.rule('A2-hotell', 'Im Hotel',
       ['Reservieren: Jeg vil gjerne bestille et dobbeltrom / enkeltrom fra … til … Er frokost inkludert?',
        'Ankommen: Jeg har en reservasjon på navnet … Jeg vil sjekke inn. Når må jeg sjekke ut?',
        'Höflich fragen: Kunne jeg få …? (Könnte ich … bekommen?) Er det mulig å …? (Ist es möglich, …?)',
        'Problem: Dessverre fungerer ikke … (… funktioniert leider nicht). Det er for kaldt / bråkete på rommet. Kunne jeg få et annet rom?'],
       ex=[('Jeg har en reservasjon på navnet Weber.', 'Ich habe eine Reservierung auf den Namen Weber.'), ('Er frokost inkludert i prisen?', 'Ist das Frühstück im Preis inbegriffen?'), ('Dusjen fungerer dessverre ikke.', 'Die Dusche funktioniert leider nicht.')],
       mistakes=[('Jeg har en reservasjon for navnet …', 'Jeg har en reservasjon på navnet …', 'på navnet.'), ('Kan jeg få et annet rom, takk?', 'Kunne jeg få et annet rom?', 'Höflicher: kunne.')])
L.noun('enkeltrom', 'n', 'Einzelzimmer', 'enkeltrommet', 'enkeltrom', 'enkeltrommene', 'Et enkeltrom koster 900 kroner.', 'Ein Einzelzimmer kostet 900 Kronen.')
L.noun('dobbeltrom', 'n', 'Doppelzimmer', 'dobbeltrommet', 'dobbeltrom', 'dobbeltrommene', 'Vi har bestilt et dobbeltrom.', 'Wir haben ein Doppelzimmer gebucht.')
L.noun('reservasjon', 'm', 'Reservierung', 'reservasjonen', 'reservasjoner', 'reservasjonene', 'Har du en reservasjon?', 'Hast du eine Reservierung?')
L.noun('resepsjon', 'm', 'Rezeption', 'resepsjonen', 'resepsjoner', 'resepsjonene', 'Spør i resepsjonen.', 'Frag an der Rezeption.')
L.noun('nøkkelkort', 'n', 'Schlüsselkarte', 'nøkkelkortet', 'nøkkelkort', 'nøkkelkortene', 'Nøkkelkortet virker ikke.', 'Die Schlüsselkarte funktioniert nicht.')
L.noun('utsikt', 'm', 'Aussicht', 'utsikten', 'utsikter', 'utsiktene', 'Rom med utsikt over fjorden.', 'Zimmer mit Blick auf den Fjord.')
L.adj('inkludert', 'inbegriffen', 'inkludert', 'inkluderte', 'Frokost er inkludert.', 'Frühstück ist inbegriffen.')
L.adj('bråkete', 'laut', 'bråkete', 'bråkete', 'Rommet er bråkete.', 'Das Zimmer ist laut.')
L.verb('sjekke inn', 'einchecken', 'sjekker inn', 'sjekket inn', 'har sjekket inn', 'Du kan sjekke inn fra klokka tre.', 'Du kannst ab drei Uhr einchecken.')
L.verb('sjekke ut', 'auschecken', 'sjekker ut', 'sjekket ut', 'har sjekket ut', 'Vi må sjekke ut før tolv.', 'Wir müssen vor zwölf auschecken.')
L.verb('fungere', 'funktionieren', 'fungerer', 'fungerte', 'har fungert', 'Wifi-en fungerer ikke.', 'Das WLAN funktioniert nicht.')
L.examples([('Jeg vil gjerne bestille et dobbeltrom for to netter.', 'Ich möchte gern ein Doppelzimmer für zwei Nächte buchen.'), ('Når serveres frokosten?', 'Wann wird das Frühstück serviert?'),
            ('Kunne jeg få et rom med utsikt over fjorden?', 'Könnte ich ein Zimmer mit Blick auf den Fjord bekommen?'), ('Nøkkelkortet mitt virker ikke.', 'Meine Schlüsselkarte funktioniert nicht.'), ('Er det mulig å sjekke ut litt senere?', 'Ist es möglich, etwas später auszuchecken?')])
L.dialog('I resepsjonen', 'Eine Reisende kommt im Hotel an.', ('Gjest', 'Resepsjonist'), [
    ('A', 'God kveld. Jeg har en reservasjon på navnet Fischer.', 'Guten Abend. Ich habe eine Reservierung auf den Namen Fischer.'),
    ('B', 'Velkommen! Et enkeltrom i tre netter. Her er nøkkelkortet ditt, rom 412.', 'Willkommen! Ein Einzelzimmer für drei Nächte. Hier ist deine Schlüsselkarte, Zimmer 412.'),
    ('A', 'Takk. Er frokost inkludert?', 'Danke. Ist das Frühstück inbegriffen?'),
    ('B', 'Ja, den serveres fra sju til ti i første etasje.', 'Ja, es wird von sieben bis zehn im Erdgeschoss serviert.'),
    ('A', 'Og når må jeg sjekke ut?', 'Und wann muss ich auschecken?'),
    ('B', 'Før klokka tolv. Si fra hvis det er noe!', 'Vor zwölf Uhr. Sag Bescheid, wenn etwas ist!')])
L.dialog('Et problem', 'Später ruft die Gästin an der Rezeption an.', ('Gjest', 'Resepsjonist'), [
    ('A', 'Hei, det er rom 412. Dessverre fungerer ikke dusjen. Det kommer ikke varmt vann.', 'Hallo, hier ist Zimmer 412. Leider funktioniert die Dusche nicht. Es kommt kein warmes Wasser.'),
    ('B', 'Å, beklager! Jeg sender en tekniker med en gang.', 'Oh, Entschuldigung! Ich schicke sofort einen Techniker.'),
    ('A', 'Og rommet er ganske bråkete. Kunne jeg få et annet rom?', 'Und das Zimmer ist ziemlich laut. Könnte ich ein anderes Zimmer bekommen?'),
    ('B', 'Selvfølgelig. Jeg kan gi deg et rom mot fjorden i femte etasje.', 'Natürlich. Ich kann dir ein Zimmer zum Fjord im vierten Stock geben.')])
L.cw('Jeg har en reservasjon ___ navnet Weber.', 'Ich habe eine Reservierung auf den Namen Weber.', ['på', 'for', 'til'], 'på', 'A2-hotell')
L.cw('Er frokost ___?', 'Ist Frühstück inbegriffen?', ['inkludert', 'inkluderer', 'med inn'], 'inkludert', 'A2-hotell')
L.cw('Dusjen ___ dessverre ikke.', 'Die Dusche funktioniert leider nicht.', ['fungerer', 'går ikke på', 'arbeider'], 'fungerer', 'A2-hotell')
L.cw('___ jeg få et annet rom?', 'Könnte ich ein anderes Zimmer bekommen?', ['Kunne', 'Kan ikke', 'Skulle'], 'Kunne', 'A2-hotell')
L.cw('Vi må sjekke ___ før tolv.', 'Wir müssen vor zwölf auschecken.', ['ut', 'inn', 'av'], 'ut', 'A2-hotell')
L.cont('God kveld, hva kan jeg hjelpe deg med?', 'Guten Abend, wie kann ich dir helfen?', ['Jeg har en reservasjon på navnet Berg.', 'Jeg er en reservasjon Berg.', 'Jeg vil reservere meg.'], 'Jeg har en reservasjon på navnet Berg.', rule='A2-hotell')
L.cont('Hvor lenge blir du?', 'Wie lange bleibst du?', ['I tre netter.', 'For tre netter siden.', 'Om tre netter.'], 'I tre netter.')
L.fix('Kan du gi meg et annet rom!', 'Kunne jeg få et annet rom?', 'style', 'Höflicher: Kunne jeg få …?', 'A2-hotell')
L.tno('Ich möchte ein Doppelzimmer für zwei Nächte buchen.', ['Jeg vil gjerne bestille et dobbeltrom for to netter.', 'Jeg vil bestille et dobbeltrom i to netter.', 'Jeg vil gjerne bestille et dobbeltrom i to netter.'], 'A2-hotell')
L.tno('Ist es möglich, später auszuchecken?', 'Er det mulig å sjekke ut senere?', 'A2-hotell')
L.tno('Das WLAN funktioniert nicht.', ['Wifi-en fungerer ikke.', 'Det trådløse nettet fungerer ikke.', 'Nettet fungerer ikke.'], 'A2-hotell')
L.tde('Kunne jeg få et rom med utsikt over fjorden?', ['Könnte ich ein Zimmer mit Blick auf den Fjord bekommen?', 'Könnte ich ein Zimmer mit Fjordblick bekommen?'], 'A2-hotell')
L.listen('Welche Zimmernummer hat die Gästin?', 'Her er nøkkelkortet ditt, rom 412.', ['412', '214', '421'], '412')
L.listen('Was funktioniert nicht?', 'Dessverre fungerer ikke dusjen. Det kommer ikke varmt vann.', ['Die Dusche', 'Das WLAN', 'Die Schlüsselkarte'], 'Die Dusche')
L.dict('Er det mulig å sjekke ut litt senere?', 'Ist es möglich, etwas später auszuchecken?')
L.dict('Nøkkelkortet mitt virker ikke.', 'Meine Schlüsselkarte funktioniert nicht.')
L.letter('Schreibe eine E-Mail an ein Hotel (50–70 Wörter): Du möchtest ein Zimmer buchen. Nenne Daten, Zimmerart, frage nach Frühstück und Parkplatz.',
         ['Jeg vil gjerne bestille', 'fra … til', 'Er frokost inkludert?', 'Er det mulig å', 'Med vennlig hilsen'],
         'Hei!\nJeg vil gjerne bestille et dobbeltrom fra 12. til 15. juli. Vi er to voksne. Er frokost inkludert i prisen? Er det mulig å parkere ved hotellet? Vi kommer med bil og er framme sent på kvelden, rundt klokka ti. Er det et problem?\nMed vennlig hilsen\nMarkus Weber',
         ['Daten und Zimmerart.', 'Höfliche Fragen.', 'Anrede und Gruß.'], minWords=50)
L.speak('Jeg har en reservasjon på navnet Fischer. Er frokost inkludert?', 'Ich habe eine Reservierung auf den Namen Fischer. Ist das Frühstück inbegriffen?')
L.save()

# ---------------- L03 Probleme unterwegs ----------------
L = Lesson('A2-M18-L03', 'Forsinket og kansellert: Probleme unterwegs',
           ['Durchsagen und Meldungen über Verspätungen verstehen', 'Verlorenes Gepäck melden', 'Um Hilfe bitten und Alternativen erfragen'], 'A2-M18-L02')
L.rule('A2-reiseproblem', 'Wenn etwas schiefgeht',
       ['Meldungen: Toget er forsinket med 20 minutter. Avgangen er innstilt / kansellert. Flyet er utsatt til 18.30. Sporendring: Toget går fra spor 2.',
        'Gepäck: Bagasjen min har ikke kommet. Kofferten min er borte. Jeg vil melde fra om … (melden).',
        'Hilfe: Kan du hjelpe meg? Hva skal jeg gjøre nå? Finnes det en annen forbindelse? Får jeg pengene tilbake?'],
       ex=[('Flyet til Bergen er kansellert på grunn av tåke.', 'Der Flug nach Bergen ist wegen Nebel gestrichen.'), ('Bagasjen min har ikke kommet.', 'Mein Gepäck ist nicht angekommen.'), ('Finnes det en annen buss?', 'Gibt es einen anderen Bus?')],
       mistakes=[('Toget er forsinket på 20 minutter.', 'Toget er forsinket med 20 minutter.', 'forsinket MED.'), ('på grunn av tåken', 'på grunn av tåke', 'Hier meist ohne Artikel.')])
L.adj('forsinket', 'verspätet', 'forsinket', 'forsinkede', 'Toget er forsinket.', 'Der Zug hat Verspätung.')
L.adj('kansellert', 'gestrichen, abgesagt', 'kansellert', 'kansellerte', 'Flyet er kansellert.', 'Der Flug ist gestrichen.')
L.adj('innstilt', 'ausgefallen (Verkehr)', 'innstilt', 'innstilte', 'Avgangen er innstilt.', 'Die Abfahrt fällt aus.')
L.mass('bagasje', 'm', 'Gepäck', 'Bagasjen min er borte.', 'Mein Gepäck ist weg.')
L.noun('koffert', 'm', 'Koffer', 'kofferten', 'kofferter', 'koffertene', 'Kofferten er blå.', 'Der Koffer ist blau.')
L.noun('forbindelse', 'm', 'Verbindung', 'forbindelsen', 'forbindelser', 'forbindelsene', 'Finnes det en annen forbindelse?', 'Gibt es eine andere Verbindung?')
L.mass('tåke', 'm', 'Nebel', 'Det er tåke på flyplassen.', 'Am Flughafen ist Nebel.')
L.word('på grunn av', 'wegen', 'preposition', 'Bussen er sen på grunn av snø.', 'Der Bus ist wegen Schnee spät.')
L.verb('melde fra', 'melden, Bescheid sagen', 'melder fra', 'meldte fra', 'har meldt fra', 'Du må melde fra i skranken.', 'Du musst es am Schalter melden.')
L.verb('utsette', 'verschieben', 'utsetter', 'utsatte', 'har utsatt', 'Avgangen er utsatt.', 'Die Abfahrt ist verschoben.')
L.examples([('Flyet er forsinket med to timer på grunn av snø.', 'Der Flug hat wegen Schnee zwei Stunden Verspätung.'), ('Vi beklager forsinkelsen.', 'Wir entschuldigen uns für die Verspätung.'),
            ('Kofferten min er svart med et rødt bånd.', 'Mein Koffer ist schwarz mit einem roten Band.'), ('Får jeg pengene tilbake?', 'Bekomme ich das Geld zurück?'), ('Det går en buss for tog fra Drammen.', 'Ab Drammen fährt ein Schienenersatzbus.')])
L.dialog('Bagasjen er borte', 'Am Gepäckschalter am Flughafen.', ('Reisende', 'Ansatt'), [
    ('A', 'Hei, kofferten min har ikke kommet. Jeg kom med flyet fra München.', 'Hallo, mein Koffer ist nicht angekommen. Ich bin mit dem Flug aus München gekommen.'),
    ('B', 'Beklager. Hvordan ser kofferten ut?', 'Das tut mir leid. Wie sieht der Koffer aus?'),
    ('A', 'Den er stor og svart, med et rødt bånd på håndtaket.', 'Er ist groß und schwarz, mit einem roten Band am Griff.'),
    ('B', 'Den kom sannsynligvis ikke med i München. Den kommer med neste fly i kveld.', 'Er ist wahrscheinlich in München nicht mitgekommen. Er kommt heute Abend mit dem nächsten Flug.'),
    ('A', 'Kan dere sende den til hotellet mitt?', 'Könnt ihr ihn zu meinem Hotel schicken?'),
    ('B', 'Ja, fyll ut dette skjemaet, så sender vi den i morgen tidlig.', 'Ja, füll dieses Formular aus, dann schicken wir ihn morgen früh.')])
L.cw('Toget er forsinket ___ 20 minutter.', 'Der Zug hat 20 Minuten Verspätung.', ['med', 'på', 'i'], 'med', 'A2-reiseproblem')
L.cw('Flyet er kansellert ___ tåke.', 'Der Flug ist wegen Nebel gestrichen.', ['på grunn av', 'fordi', 'for'], 'på grunn av', 'A2-reiseproblem')
L.cw('___ det en annen forbindelse?', 'Gibt es eine andere Verbindung?', ['Finnes', 'Er det', 'Gir'], 'Finnes', 'A2-reiseproblem')
L.cw('Du må melde ___ i skranken.', 'Du musst es am Schalter melden.', ['fra', 'til', 'om'], 'fra', 'A2-reiseproblem')
L.pick('Was bedeutet «Avgangen er innstilt»?', ['Die Abfahrt fällt aus.', 'Die Abfahrt ist pünktlich.', 'Die Abfahrt ist eingestellt auf später.'], 'Die Abfahrt fällt aus.', prompt='Wortschatz', rule='A2-reiseproblem')
L.fix('Toget er forsinket på en time.', 'Toget er forsinket med en time.', 'preposition', 'forsinket MED.', 'A2-reiseproblem')
L.tno('Mein Gepäck ist nicht angekommen.', 'Bagasjen min har ikke kommet.', 'A2-reiseproblem')
L.tno('Der Flug hat wegen Schnee zwei Stunden Verspätung.', 'Flyet er forsinket med to timer på grunn av snø.', 'A2-reiseproblem')
L.tno('Bekomme ich das Geld zurück?', 'Får jeg pengene tilbake?', 'A2-reiseproblem')
L.tno('Was soll ich jetzt tun?', 'Hva skal jeg gjøre nå?', 'A2-reiseproblem')
L.tde('Vi beklager forsinkelsen.', ['Wir entschuldigen uns für die Verspätung.', 'Wir bedauern die Verspätung.'], 'A2-reiseproblem')
L.listen('Wie sieht der Koffer aus?', 'Den er stor og svart, med et rødt bånd på håndtaket.', ['Groß und schwarz mit rotem Band', 'Klein und rot', 'Blau mit schwarzem Band'], 'Groß und schwarz mit rotem Band')
L.listen('Wann kommt der Koffer?', 'Den kommer med neste fly i kveld.', ['Heute Abend', 'Morgen Abend', 'Nächste Woche'], 'Heute Abend')
L.listen('Durchsage: Wie viel Verspätung hat der Zug?', 'Toget til Lillehammer er forsinket med femten minutter.', ['15 Minuten', '50 Minuten', '5 Minuten'], '15 Minuten')
L.dict('Flyet er forsinket med to timer på grunn av snø.', 'Der Flug hat wegen Schnee zwei Stunden Verspätung.')
L.dict('Får jeg pengene tilbake?', 'Bekomme ich das Geld zurück?')
L.message('Dein Flug ist gestrichen. Schreibe deinem Gastgeber in Bergen eine Nachricht: was passiert ist, warum, wann du jetzt ankommst.',
          ['flyet er kansellert', 'på grunn av', 'jeg tar', 'jeg er framme', 'beklager'],
          'Hei Tor! Flyet mitt er dessverre kansellert på grunn av tåke i Oslo. Jeg har fått plass på et fly i morgen tidlig, så jeg er framme i Bergen klokka ti. Beklager! Vi ses i morgen. Hilsen Sabine',
          ['på grunn av + Substantiv.', 'Zeiten richtig.'], minWords=30)
L.speak('Kofferten min har ikke kommet. Hva skal jeg gjøre nå?', 'Mein Koffer ist nicht angekommen. Was soll ich jetzt tun?')
L.save()
