import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Grammatik-Wiederholung ----------------
L = Lesson('A1-M15-L01', 'Wiederholung: Grammatik A1',
           ['Die wichtigsten A1-Regeln wiederholen', 'Typische Fehler erkennen und korrigieren'], 'A1-M14-L04', kind='review')
L.text('Die A1-Grammatik auf einen Blick', [
    'Wortstellung: Das Verb steht an zweiter Stelle (V2). I dag jobber jeg. «ikke» und Adverbien wie «alltid» stehen nach dem Verb.',
    'Fragen: Verb zuerst (Snakker du norsk?) oder Fragewort + Verb (Hvor bor du?).',
    'Substantive: en/ei/et; bestimmte Form als Endung (bilen, boka, huset); Plural -er, bestimmter Plural -ene.',
    'Adjektive: stor – stort – store; liten – lita – lite – små.',
    'Pronomen: jeg/meg, du/deg, han/ham, hun/henne, vi/oss, de/dem; Possessiv: bilen min, huset mitt.',
    'Verben: Präsens auf -r (jobber), Präteritum -et/-te/-de/-dde oder unregelmäßig (var, hadde, gikk).',
    'Modalverben (kan, vil, skal, må, bør) + Infinitiv ohne «å»; andere Verben + «å» + Infinitiv.'],
       ex=[('I dag jobber jeg ikke.', 'Heute arbeite ich nicht.'), ('Hvor bor du?', 'Wo wohnst du?'), ('Huset mitt er stort.', 'Mein Haus ist groß.'),
           ('I går gikk vi på kino.', 'Gestern sind wir ins Kino gegangen.'), ('Jeg liker å lese, men jeg kan ikke synge.', 'Ich lese gern, aber ich kann nicht singen.')])
L.verb('repetere', 'wiederholen', 'repeterer', 'repeterte', 'har repetert', 'Vi repeterer grammatikken.', 'Wir wiederholen die Grammatik.')
L.pick('Heute arbeite ich nicht.', ['I dag jobber jeg ikke.', 'I dag jeg jobber ikke.', 'I dag ikke jobber jeg.'], 'I dag jobber jeg ikke.', rule='A1-ikke')
L.pick('Wo wohnst du?', ['Hvor bor du?', 'Hvor du bor?', 'Bor hvor du?'], 'Hvor bor du?', rule='A1-frageworte')
L.cw('Vi har et ___ hus.', 'Wir haben ein großes Haus.', ['stort', 'stor', 'store'], 'stort', 'A1-adj-samsvar')
L.cw('Huset ___ er gammelt.', 'Mein Haus ist alt.', ['mitt', 'min', 'mine'], 'mitt', 'A1-possessiv')
L.cw('Kan du hjelpe ___?', 'Kannst du mir helfen?', ['meg', 'jeg', 'min'], 'meg', 'A1-objekt')
L.cw('Jeg liker ___ lage mat.', 'Ich koche gern.', ['å', '–', 'og'], 'å', 'A1-aa-infinitiv')
L.cw('I går ___ vi på kino.', 'Gestern sind wir ins Kino gegangen.', ['gikk', 'går', 'gådde'], 'gikk', 'A1-pret-sterk')
L.nform('et barn', 'Bestimmte Form Plural', 'barna', 'A1-flertall-bestemt')
L.nform('ei bok', 'Plural unbestimmt', 'bøker', 'A1-uregelmessig')
L.vconj('å bo → i fjor', 'Präteritum', ['bodde', 'jeg bodde'], 'A1-pret-2')
L.fix('Jeg kan å snakke norsk.', 'Jeg kan snakke norsk.', 'grammar', 'Nach Modalverb ohne «å».', 'A1-modal')
L.fix('På mandag jeg har kurs.', 'På mandag har jeg kurs.', 'order', 'V2.', 'A1-v2')
L.fix('Det er et norskt ord.', 'Det er et norsk ord.', 'form', '-sk ohne t.', 'A1-adj-unntak')
L.fix('Vi har to huser.', 'Vi har to hus.', 'form', 'Einsilbiges et-Wort: Plural ohne Endung.', 'A1-flertall')
L.fix('Han ser ut trøtt.', 'Han ser trøtt ut.', 'order', '«ut» am Ende.', 'A1-beskrive')
L.fix('Du må ikke komme, det er frivillig.', ['Du trenger ikke å komme, det er frivillig.', 'Du trenger ikke komme, det er frivillig.'], 'meaning', '«nicht müssen» = trenger ikke.', 'A1-maa')
L.tno('Am Wochenende besuche ich meine Eltern.', ['I helga besøker jeg foreldrene mine.', 'Jeg besøker foreldrene mine i helga.'], 'A1-v2')
L.tno('Gestern war ich krank und bin zu Hause geblieben.', ['I går var jeg syk og ble hjemme.', 'Jeg var syk i går og ble hjemme.'], 'A1-pret-sterk')
L.tno('Wir müssen jetzt gehen.', 'Vi må gå nå.', 'A1-modal')
L.dict('I går gikk vi på kino.', 'Gestern sind wir ins Kino gegangen.')
L.speak('Jeg liker å lese, men jeg kan ikke synge.', 'Ich lese gern, aber ich kann nicht singen.')
L.save()

# ---------------- L02 Situationen ----------------
L = Lesson('A1-M15-L02', 'Wiederholung: Alltagssituationen',
           ['In typischen A1-Situationen sicher reagieren', 'Sich vorstellen, einkaufen, nach dem Weg fragen, Termine machen'], 'A1-M15-L01', kind='review')
L.text('Wichtige Redemittel A1', [
    'Kennenlernen: Hei, jeg heter … Jeg kommer fra … Jeg bor i … Jeg jobber som …',
    'Nachfragen: Unnskyld? Kan du gjenta? Kan du snakke saktere? Hva betyr …?',
    'Einkaufen: Hva koster …? Kan jeg få …? Jeg vil gjerne ha … Kan jeg betale med kort?',
    'Weg: Hvordan kommer jeg til …? Er det langt? Gå rett fram, ta til venstre.',
    'Termine: Skal vi møtes …? Passer det på …? Klokka … er fint.'],
       ex=[('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?'), ('Hva betyr «koselig»?', 'Was bedeutet «koselig»?'), ('Passer det på torsdag?', 'Passt es am Donnerstag?')])
L.word('koselig', 'gemütlich, nett', 'adjective', 'For en koselig kafé!', 'Was für ein gemütliches Café!')
L.verb('bety', 'bedeuten', 'betyr', 'betydde', 'har betydd', 'Hva betyr det?', 'Was bedeutet das?')
L.verb('gjenta', 'wiederholen', 'gjentar', 'gjentok', 'har gjentatt', 'Kan du gjenta?', 'Kannst du das wiederholen?')
L.verb('passe', 'passen', 'passer', 'passet', 'har passet', 'Passer det i morgen?', 'Passt es morgen?')
L.dialog('På språkkafé', 'Ein Abend im Sprachcafé.', ('Kristin', 'Tobias'), [
    ('A', 'Hei! Er du ny her? Jeg heter Kristin.', 'Hallo! Bist du neu hier? Ich heiße Kristin.'),
    ('B', 'Ja, jeg heter Tobias. Jeg kommer fra Østerrike.', 'Ja, ich heiße Tobias. Ich komme aus Österreich.'),
    ('A', 'Hvor lenge har du bodd i Norge?', 'Wie lange wohnst du schon in Norwegen?'),
    ('B', 'Unnskyld, kan du snakke litt saktere?', 'Entschuldigung, kannst du etwas langsamer sprechen?'),
    ('A', 'Selvfølgelig. Hvor – lenge – har du bodd her?', 'Natürlich. Wie – lange – wohnst du schon hier?'),
    ('B', 'Å, i seks måneder. Jeg jobber som ingeniør.', 'Ach, seit sechs Monaten. Ich arbeite als Ingenieur.'),
    ('A', 'Så bra! Skal vi ta en kaffe?', 'Wie schön! Wollen wir einen Kaffee trinken?')])
L.cont('Hei, jeg heter Kristin. Hva heter du?', 'Hallo, ich heiße Kristin. Wie heißt du?', ['Jeg heter Tobias.', 'Jeg er fra Tobias.', 'Hei, jeg bor Tobias.'], 'Jeg heter Tobias.')
L.cont('Hva koster kaffen?', 'Was kostet der Kaffee?', ['Førti kroner.', 'Klokka førti.', 'Ja, takk.'], 'Førti kroner.')
L.cont('Unnskyld, hvordan kommer jeg til stasjonen?', 'Entschuldigung, wie komme ich zum Bahnhof?', ['Gå rett fram og ta til høyre.', 'Jeg kommer fra stasjonen.', 'Klokka åtte.'], 'Gå rett fram og ta til høyre.')
L.cont('Skal vi møtes på fredag?', 'Wollen wir uns am Freitag treffen?', ['Ja, gjerne. Klokka sju?', 'Ja, jeg er fredag.', 'Nei, jeg liker ikke.'], 'Ja, gjerne. Klokka sju?')
L.cont('Vil du ha mer te?', 'Möchtest du mehr Tee?', ['Nei takk, det er nok.', 'Ja, jeg er te.', 'Nei, jeg kan ikke te.'], 'Nei takk, det er nok.')
L.cont('Hvordan har du det?', 'Wie geht es dir?', ['Bare bra, takk. Og du?', 'Jeg har en bil.', 'Det er tirsdag.'], 'Bare bra, takk. Og du?')
L.tno('Kannst du das wiederholen?', 'Kan du gjenta det?', 'A1-forstaa')
L.tno('Was bedeutet «koselig»?', 'Hva betyr «koselig»?')
L.tno('Kann ich mit Karte zahlen?', 'Kan jeg betale med kort?', 'A1-handle')
L.tno('Passt es am Donnerstag um sieben?', ['Passer det på torsdag klokka sju?', 'Passer det torsdag klokka sju?'])
L.listen('Woher kommt Tobias?', 'Ja, jeg heter Tobias. Jeg kommer fra Østerrike.', ['Aus Österreich', 'Aus Deutschland', 'Aus der Schweiz'], 'Aus Österreich')
L.listen('Was ist Tobias von Beruf?', 'Å, i seks måneder. Jeg jobber som ingeniør.', ['Ingenieur', 'Lehrer', 'Arzt'], 'Ingenieur')
L.dict('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.dbuild('Schreibe einen Dialog (8 Zeilen): Zwei Menschen lernen sich kennen und verabreden sich.',
         ['Jeg heter …', 'Jeg kommer fra …', 'Jeg bor i …', 'Jeg jobber som …', 'Skal vi …?', 'Passer det …?'],
         ['A: Hei! Jeg heter Lisa.', 'B: Hei, Lisa. Jeg heter Marco.', 'A: Hvor kommer du fra?', 'B: Jeg kommer fra Italia, men jeg bor i Oslo nå.', 'A: Hva jobber du med?', 'B: Jeg er kokk. Og du?', 'A: Jeg er student. Skal vi ta en kaffe på lørdag?', 'B: Gjerne! Passer det klokka to?'],
         ['Begrüßung, Name, Herkunft, Wohnort, Beruf.', 'Verabredung mit Tag und Uhrzeit.', 'V2 und Fragen richtig gebildet.'])
L.speak('Unnskyld, kan du snakke litt saktere?', 'Entschuldigung, kannst du etwas langsamer sprechen?')
L.save()

# ---------------- L03 Probeprüfung ----------------
L = Lesson('A1-M15-L03', 'Probeprüfung A1',
           ['Alle vier Fertigkeiten auf A1-Niveau prüfen: Lesen, Hören, Schreiben, Sprechen', 'Den eigenen Stand einschätzen'], 'A1-M15-L02', kind='review')
L.text('So funktioniert die Probeprüfung', [
    'Diese Lektion ist wie eine kleine Prüfung aufgebaut: Lesen, Hören, Grammatik und Wortschatz, Schreiben und Sprechen.',
    'Ziel: mindestens 80 % in der Lernkontrolle. Schreiben und Sprechen bewertest du selbst mit Musterantwort und Kriterien.',
    'Danach kannst du im Bereich «Kurs» den großen Niveautest A1 machen. Das ist eine Übung – kein offizielles GER-Zertifikat.'])
L.reading('Lesen 1: En e-post', [
    ('Hei Maria!', 'Hallo Maria!'),
    ('Takk for sist! Nå bor jeg i Tromsø.', 'Danke für das letzte Treffen! Jetzt wohne ich in Tromsø.'),
    ('Leiligheten min er liten, men den har en stor balkong.', 'Meine Wohnung ist klein, aber sie hat einen großen Balkon.'),
    ('Jeg jobber på et hotell i sentrum. Jeg begynner klokka sju om morgenen.', 'Ich arbeite in einem Hotel im Zentrum. Ich fange um sieben Uhr morgens an.'),
    ('Om vinteren er det mørkt her, men nordlyset er fantastisk.', 'Im Winter ist es hier dunkel, aber das Nordlicht ist fantastisch.'),
    ('Vil du besøke meg i mars? Hilsen Eva', 'Willst du mich im März besuchen? Grüße, Eva')],
    [('Wo wohnt Eva jetzt?', ['In Tromsø', 'In Oslo', 'In Bergen'], 'In Tromsø'),
     ('Wie ist ihre Wohnung?', ['Klein, mit großem Balkon', 'Groß, ohne Balkon', 'Klein und dunkel'], 'Klein, mit großem Balkon'),
     ('Wo arbeitet Eva?', ['In einem Hotel', 'In einem Laden', 'In einer Schule'], 'In einem Hotel'),
     ('Wann soll Maria kommen?', ['Im März', 'Im Mai', 'Im Winter'], 'Im März')])
L.reading('Lesen 2: Skilt og beskjeder', [
    ('Apoteket: Åpent mandag–fredag 9–18, lørdag 10–15. Søndag stengt.', 'Apotheke: Montag–Freitag 9–18, Samstag 10–15 Uhr geöffnet. Sonntag geschlossen.'),
    ('Bussen til flyplassen går hvert tjuende minutt fra holdeplass B.', 'Der Bus zum Flughafen fährt alle zwanzig Minuten von Haltestelle B.'),
    ('Norskkurset på torsdag er avlyst. Neste time er tirsdag klokka 18.', 'Der Norwegischkurs am Donnerstag fällt aus. Die nächste Stunde ist Dienstag um 18 Uhr.')],
    [('Kann man am Sonntag in die Apotheke?', ['Nein', 'Ja, 10–15 Uhr', 'Ja, 9–18 Uhr'], 'Nein'),
     ('Wie oft fährt der Flughafenbus?', ['Alle 20 Minuten', 'Jede Stunde', 'Alle 10 Minuten'], 'Alle 20 Minuten'),
     ('Wann ist die nächste Kursstunde?', ['Dienstag, 18 Uhr', 'Donnerstag, 18 Uhr', 'Dienstag, 8 Uhr'], 'Dienstag, 18 Uhr')])
L.listen('Hören 1: Wann kommt der Zug?', 'Toget til Bergen er forsinket. Det kommer klokka kvart over ni.', ['9:15', '9:45', '8:15'], '9:15')
L.listen('Hören 2: Was kauft die Person?', 'Jeg vil gjerne ha to kanelboller og en kopp kaffe.', ['Zwei Zimtschnecken und einen Kaffee', 'Einen Kuchen und Tee', 'Zwei Kaffee'], 'Zwei Zimtschnecken und einen Kaffee')
L.listen('Hören 3: Wo ist die Bank?', 'Banken ligger ved siden av posten, på hjørnet.', ['Neben der Post, an der Ecke', 'Hinter dem Bahnhof', 'Gegenüber der Kirche'], 'Neben der Post, an der Ecke')
L.listen('Hören 4: Was hat die Person gestern gemacht?', 'I går var jeg hjemme. Jeg leste og lagde middag.', ['Gelesen und gekocht', 'Gearbeitet', 'Eingekauft'], 'Gelesen und gekocht')
L.listen_in('Hören 5: Schreibe die Uhrzeit in Ziffern.', 'Møtet begynner klokka halv to.', ['1:30', '13:30', '13.30', '1.30'])
L.cw('Jeg ___ fra Tyskland.', 'Ich komme aus Deutschland.', ['kommer', 'er', 'bor'], 'kommer', 'A1-komme-fra')
L.cw('Om morgenen ___ jeg kaffe.', 'Morgens trinke ich Kaffee.', ['drikker', 'jeg drikker', 'drikke'], 'drikker', 'A1-v2')
L.cw('Barna ___ ute.', 'Die Kinder spielen draußen.', ['leker', 'leke', 'å leke'], 'leker', 'A1-presens')
L.cw('Det er ___ problem.', 'Das ist ein kleines Problem.', ['et lite', 'en liten', 'et liten'], 'et lite', 'A1-liten')
L.cw('Hun har ___ øyne.', 'Sie hat blaue Augen.', ['blå', 'blått', 'blåe'], 'blå', 'A1-farger')
L.cw('Vi ses ___ mandag.', 'Wir sehen uns am Montag.', ['på', 'i', 'om'], 'på', 'A1-ukedager')
L.tno('Ich habe zwei Kinder.', 'Jeg har to barn.', 'A1-flertall')
L.tno('Wie spät ist es?', ['Hva er klokka?', 'Hvor mye er klokka?'], 'A1-klokka')
L.dict('Jeg bor i en liten leilighet i sentrum.', 'Ich wohne in einer kleinen Wohnung im Zentrum.')
L.message('Schreiben: Antworte Eva auf ihre E-Mail (40–60 Wörter): Wie geht es dir, wo wohnst und arbeitest du, kannst du im März kommen?',
          ['Hei Eva!', 'Takk for e-posten.', 'Jeg bor …', 'Jeg jobber …', 'Jeg kan (ikke) komme …', 'Hilsen'],
          'Hei Eva! Takk for e-posten. Jeg har det bra. Jeg bor fortsatt i Hamburg, men jeg har en ny jobb. Nå jobber jeg på et kontor i sentrum. Jeg vil gjerne besøke deg i mars! Jeg vil se nordlyset. Passer det i uke elleve? Hilsen Maria',
          ['Anrede und Gruß.', 'Alle drei Fragen beantwortet.', 'V2, Modalverb ohne «å», Präsens richtig.'], minWords=40)
L.describe('Sprechen (nimm dich auf): Stell dich vor – Name, Herkunft, Wohnort, Familie, Arbeit, Hobbys, warum du Norwegisch lernst (1 Minute).',
           ['Jeg heter …', 'Jeg kommer fra …', 'Jeg bor …', 'Jeg har …', 'Jeg jobber …', 'Jeg liker å …', 'Jeg lærer norsk fordi …'],
           ['Hei! Jeg heter Daniel, og jeg er trettifire år.', 'Jeg kommer fra Tyskland, fra Köln.', 'Nå bor jeg i Stavanger med kona mi og to barn.', 'Jeg jobber som ingeniør.', 'På fritiden liker jeg å gå på tur og lage mat.', 'Jeg lærer norsk fordi jeg vil bo i Norge lenge.'],
           ['Mindestens 6 Informationen.', 'Deutlich und in ganzen Sätzen gesprochen.', 'V2 und «å» nach «liker».'])
L.speak('Hei! Jeg heter Daniel. Jeg kommer fra Tyskland, og nå bor jeg i Stavanger.', 'Hallo! Ich heiße Daniel. Ich komme aus Deutschland und wohne jetzt in Stavanger.')
L.save()
print('A1-M15 ok')
