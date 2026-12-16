import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Zahlen 0–20 ----------------
L = Lesson('A1-M06-L01', 'Zahlen von 0 bis 20',
           ['Die Zahlen von 0 bis 20 sagen und verstehen', 'Telefonnummern verstehen', 'Nach der Anzahl fragen'], 'A1-M05-L05')
L.rule('A1-tall-1', 'Die Zahlen 0–20',
       ['Die Zahlen 13–19 enden auf -ten (wie im Deutschen -zehn): tretten, fjorten, femten …',
        '«sju» und «syv» bedeuten beide 7. «sju» ist häufiger.',
        'Aussprache: «to» wie [tu], «fire» mit kurzem i, «tjue» wie [kjü-e] oder [kjuu-e].',
        '«en/ei/ett» heißt «eins». Beim Zählen sagt man «en»; vor et-Wörtern «ett»: ett hus.'],
       table=(['Zahl', 'Norwegisch', 'Zahl', 'Norwegisch'],
              [['0', 'null', '11', 'elleve'], ['1', 'en / ett', '12', 'tolv'], ['2', 'to', '13', 'tretten'], ['3', 'tre', '14', 'fjorten'],
               ['4', 'fire', '15', 'femten'], ['5', 'fem', '16', 'seksten'], ['6', 'seks', '17', 'sytten'], ['7', 'sju / syv', '18', 'atten'],
               ['8', 'åtte', '19', 'nitten'], ['9', 'ni', '20', 'tjue'], ['10', 'ti', '', '']]),
       ex=[('Jeg har to barn.', 'Ich habe zwei Kinder.'), ('Bussen kommer om fem minutter.', 'Der Bus kommt in fünf Minuten.'),
           ('Hvor mange er dere? – Vi er fire.', 'Wie viele seid ihr? – Wir sind vier.')],
       mistakes=[('to hus (gesprochen [to:])', 'to [tu:]', 'Das o in «to» klingt wie u.'), ('sexten', 'seksten', 'Norwegisch schreibt ks statt x.')])
L.word('null', 'null', 'numeral', 'Det er null grader.', 'Es sind null Grad.')
L.word('to', 'zwei', 'numeral', 'Jeg har to katter.', 'Ich habe zwei Katzen.')
L.word('tre', 'drei', 'numeral', 'Vi er tre.', 'Wir sind drei.')
L.word('fire', 'vier', 'numeral', 'Hun har fire søsken.', 'Sie hat vier Geschwister.')
L.word('fem', 'fünf', 'numeral', 'Bussen kommer om fem minutter.', 'Der Bus kommt in fünf Minuten.')
L.word('seks', 'sechs', 'numeral', 'Jenta er seks år.', 'Das Mädchen ist sechs Jahre alt.')
L.word('sju', 'sieben', 'numeral', 'En uke har sju dager.', 'Eine Woche hat sieben Tage.')
L.word('åtte', 'acht', 'numeral', 'Jeg står opp klokka åtte.', 'Ich stehe um acht Uhr auf.')
L.word('ni', 'neun', 'numeral', 'Butikken åpner klokka ni.', 'Der Laden öffnet um neun Uhr.')
L.word('ti', 'zehn', 'numeral', 'Det koster ti kroner.', 'Das kostet zehn Kronen.')
L.word('elleve', 'elf', 'numeral', 'Fotballaget har elleve spillere.', 'Die Fußballmannschaft hat elf Spieler.')
L.word('tolv', 'zwölf', 'numeral', 'Et år har tolv måneder.', 'Ein Jahr hat zwölf Monate.')
L.word('femten', 'fünfzehn', 'numeral', 'Han er femten år.', 'Er ist fünfzehn Jahre alt.')
L.word('tjue', 'zwanzig', 'numeral', 'Klassen har tjue elever.', 'Die Klasse hat zwanzig Schüler.')
L.noun('minutt', 'et', 'Minute', 'minuttet', 'minutter', 'minuttene', 'Vent fem minutter!', 'Warte fünf Minuten!')
L.noun('nummer', 'et', 'Nummer', 'nummeret', 'numre', 'numrene', 'Hva er nummeret ditt?', 'Wie ist deine Nummer?')
L.verb('telle', 'zählen', 'teller', 'talte', 'har talt', 'Barnet teller til ti.', 'Das Kind zählt bis zehn.')
L.examples([('Jeg teller til ti: en, to, tre, fire, fem, seks, sju, åtte, ni, ti.', 'Ich zähle bis zehn.'),
            ('Hva er telefonnummeret ditt?', 'Wie ist deine Telefonnummer?'),
            ('Det er fire-ni-to, tolv, åtte-null.', 'Das ist vier-neun-zwei, zwölf, acht-null.'),
            ('Vi er tolv personer.', 'Wir sind zwölf Personen.')])
L.dialog('Telefonnummeret', 'Zwei neue Kollegen tauschen Nummern.', ('Mia', 'Leon'), [
    ('A', 'Hva er telefonnummeret ditt?', 'Wie ist deine Telefonnummer?'),
    ('B', 'Det er fire-sju-fem, tolv, nitten, åtte.', 'Das ist vier-sieben-fünf, zwölf, neunzehn, acht.'),
    ('A', 'Fire-sju-fem, tolv, nitten, åtte. Riktig?', 'Vier-sieben-fünf, zwölf, neunzehn, acht. Richtig?'),
    ('B', 'Ja, det stemmer. Og ditt?', 'Ja, das stimmt. Und deine?'),
    ('A', 'Jeg sender deg en melding.', 'Ich schicke dir eine Nachricht.')])
for audio, acc in [('sju', '7'), ('tolv', '12'), ('femten', '15'), ('atten', '18'), ('tretten', '13'), ('tjue', '20')]:
    L.listen_in('Hör zu und schreibe die Zahl als Ziffer.', audio, acc)
L.cw('En uke har ___ dager.', 'Eine Woche hat sieben Tage.', ['sju', 'seks', 'ni'], 'sju', 'A1-tall-1')
L.cw('Et år har ___ måneder.', 'Ein Jahr hat zwölf Monate.', ['tolv', 'tjue', 'elleve'], 'tolv', 'A1-tall-1')
L.word_in('16 (als Wort)', 'seksten', rule='A1-tall-1')
L.word_in('14 (als Wort)', 'fjorten', rule='A1-tall-1')
L.word_in('19 (als Wort)', 'nitten', rule='A1-tall-1')
L.tno('Ich habe zwei Katzen.', 'Jeg har to katter.', 'A1-tall-1')
L.tno('Der Bus kommt in fünf Minuten.', 'Bussen kommer om fem minutter.', 'A1-tall-1')
L.fix('Han er sexten år.', 'Han er seksten år.', 'spelling', 'Norwegisch schreibt «ks»: seksten.', 'A1-tall-1')
L.listen('Wie ist Leons Nummer?', 'Det er fire-sju-fem, tolv, nitten, åtte.', ['475 12 19 8', '475 20 19 8', '465 12 90 8'], '475 12 19 8')
L.dict('Vi er tolv personer.', 'Wir sind zwölf Personen.')
L.open('Schreibe deine (oder eine ausgedachte) Telefonnummer in Worten und zähle von 10 bis 20.',
       ['null', 'en', 'to', '…', 'tjue'],
       ['Nummeret mitt er fire-null-sju, elleve, fjorten, to.', 'ti, elleve, tolv, tretten, fjorten, femten, seksten, sytten, atten, nitten, tjue'],
       ['Alle Zahlwörter sind richtig geschrieben.', '13–19 enden auf -ten.', 'ks statt x (seks, seksten).'])
L.speak('Det er fire-sju-fem, tolv, nitten, åtte.', 'Das ist vier-sieben-fünf, zwölf, neunzehn, acht.')
L.save()

# ---------------- L02 Zahlen bis 1000, Alter ----------------
L = Lesson('A1-M06-L02', 'Große Zahlen und das Alter',
           ['Zahlen bis 1000 bilden', 'Nach dem Alter fragen und es nennen', 'Preise verstehen'], 'A1-M06-L01')
L.rule('A1-tall-2', 'Zehner und zusammengesetzte Zahlen',
       ['Die Zehner: tjue (20), tretti (30), førti (40), femti (50), seksti (60), sytti (70), åtti (80), nitti (90), hundre (100), tusen (1000).',
        'Anders als im Deutschen kommt der Zehner zuerst: 21 = tjueen, 35 = trettifem, 99 = nittini. Man schreibt sie zusammen.',
        'Nach «hundre» steht «og»: 105 = hundre og fem, 250 = to hundre og femti.',
        'Ältere Zählweise «en og tjue» (21) hört man manchmal noch bei älteren Menschen.'],
       table=(['Zahl', 'Norwegisch'], [['21', 'tjueen'], ['34', 'trettifire'], ['47', 'førtisju'], ['58', 'femtiåtte'], ['66', 'sekstiseks'],
                                      ['72', 'syttito'], ['85', 'åttifem'], ['99', 'nittini'], ['100', 'hundre'], ['150', 'hundre og femti'], ['1000', 'tusen']]),
       ex=[('Jeg er trettifem år.', 'Ich bin fünfunddreißig Jahre alt.'), ('Det koster hundre og femti kroner.', 'Das kostet hundertfünfzig Kronen.')],
       mistakes=[('fem og tretti', 'trettifem', 'Heute sagt man den Zehner zuerst: trettifem.'), ('fjørti', 'førti', '40 schreibt man «førti».')])
L.rule('A1-alder', 'Das Alter',
       ['Frage: Hvor gammel er du? (Wie alt bist du?)', 'Antwort: Jeg er tretti år (gammel). «gammel» kann man weglassen.',
        'Für Babys: Hun er seks måneder.'],
       ex=[('Hvor gammel er du? – Jeg er førtito.', 'Wie alt bist du? – Ich bin zweiundvierzig.'), ('Sønnen min er tre år.', 'Mein Sohn ist drei Jahre alt.')],
       mistakes=[('Jeg har tretti år.', 'Jeg er tretti år.', 'Beim Alter benutzt man «være»: Jeg er …')])
L.word('tretti', 'dreißig', 'numeral', 'Hun er tretti år.', 'Sie ist dreißig.')
L.word('førti', 'vierzig', 'numeral', 'Det koster førti kroner.', 'Das kostet vierzig Kronen.')
L.word('femti', 'fünfzig', 'numeral', 'Far er femti år.', 'Vater ist fünfzig.')
L.word('seksti', 'sechzig', 'numeral', 'En time har seksti minutter.', 'Eine Stunde hat sechzig Minuten.')
L.word('sytti', 'siebzig', 'numeral', 'Bestemor er sytti.', 'Oma ist siebzig.')
L.word('åtti', 'achtzig', 'numeral', 'Han er åtti år.', 'Er ist achtzig.')
L.word('nitti', 'neunzig', 'numeral', 'Det koster nitti kroner.', 'Das kostet neunzig Kronen.')
L.word('hundre', 'hundert', 'numeral', 'Det koster hundre kroner.', 'Das kostet hundert Kronen.')
L.word('tusen', 'tausend', 'numeral', 'Tusen takk!', 'Tausend Dank!')
L.noun('krone', 'ei', 'Krone (Währung)', 'krona', 'kroner', 'kronene', 'Det koster femti kroner.', 'Das kostet fünfzig Kronen.')
L.noun('år', 'et', 'Jahr', 'året', 'år', 'årene', 'Jeg er tjuefem år.', 'Ich bin fünfundzwanzig Jahre alt.')
L.noun('bursdag', 'en', 'Geburtstag', 'bursdagen', 'bursdager', 'bursdagene', 'Gratulerer med dagen!', 'Herzlichen Glückwunsch zum Geburtstag!')
L.phrase('Gratulerer med dagen!', 'Herzlichen Glückwunsch (zum Geburtstag)!', 'Gratulerer med dagen, Kari!', 'Alles Gute zum Geburtstag, Kari!')
L.examples([('Hvor gammel er du?', 'Wie alt bist du?'), ('Jeg er trettifem år.', 'Ich bin fünfunddreißig Jahre alt.'),
            ('Mormor blir åttifire i dag.', 'Oma wird heute vierundachtzig.'), ('Det koster to hundre og femti kroner.', 'Das kostet zweihundertfünfzig Kronen.'),
            ('En time har seksti minutter.', 'Eine Stunde hat sechzig Minuten.')])
L.dialog('Bursdag', 'Kari hat Geburtstag.', ('Ole', 'Kari'), [
    ('A', 'Gratulerer med dagen, Kari!', 'Alles Gute zum Geburtstag, Kari!'),
    ('B', 'Tusen takk!', 'Tausend Dank!'),
    ('A', 'Hvor gammel blir du?', 'Wie alt wirst du?'),
    ('B', 'Jeg blir trettitre.', 'Ich werde dreiunddreißig.'),
    ('A', 'Og når er festen?', 'Und wann ist die Feier?'),
    ('B', 'På lørdag. Du kommer, ikke sant?', 'Am Samstag. Du kommst doch, oder?')])
for audio, acc in [('trettifem', '35'), ('førtisju', '47'), ('syttito', '72'), ('nittini', '99'), ('hundre og femti', '150'), ('sekstiåtte', '68')]:
    L.listen_in('Hör zu und schreibe die Zahl als Ziffer.', audio, acc)
L.word_in('21 (als Wort)', 'tjueen', rule='A1-tall-2')
L.word_in('56 (als Wort)', 'femtiseks', rule='A1-tall-2')
L.word_in('83 (als Wort)', 'åttitre', rule='A1-tall-2')
L.tno('Wie alt bist du?', 'Hvor gammel er du?', 'A1-alder')
L.tno('Ich bin vierzig Jahre alt.', ['Jeg er førti år.', 'Jeg er førti år gammel.', 'Jeg er førti.'], 'A1-alder', [('jeg har', 'word', 'Alter mit «være»: Jeg er …')])
L.tno('Das kostet hundertfünfzig Kronen.', 'Det koster hundre og femti kroner.', 'A1-tall-2')
L.fix('Jeg har tjuefem år.', 'Jeg er tjuefem år.', 'word', 'Alter: Jeg er … år.', 'A1-alder')
L.fix('Hun er fem og tretti.', 'Hun er trettifem.', 'order', 'Zehner zuerst: trettifem.', 'A1-tall-2')
L.listen('Wie alt wird Kari?', 'Jeg blir trettitre.', ['33', '23', '43'], '33')
L.cont('Gratulerer med dagen!', 'Alles Gute zum Geburtstag!', ['Tusen takk!', 'Vær så god!', 'Unnskyld!'], 'Tusen takk!')
L.dict('Jeg er trettifem år.', 'Ich bin fünfunddreißig Jahre alt.')
L.open('Stelle dich und zwei Familienmitglieder mit Alter vor (3 Sätze).',
       ['Jeg er … år.', 'Broren min er …', 'Mora mi er …', 'Hun/Han blir … i år.'],
       ['Jeg er trettiåtte år.', 'Søstera mi er førtien.', 'Faren min blir sytti i år.'],
       ['Alter mit «er» (nicht «har»).', 'Zahlen: Zehner zuerst, zusammengeschrieben.', 'Jeder Satz: Subjekt – Verb – Rest.'])
L.speak('Gratulerer med dagen! Hvor gammel blir du?', 'Alles Gute zum Geburtstag! Wie alt wirst du?')
L.save()

# ---------------- L03 Uhrzeit ----------------
L = Lesson('A1-M06-L03', 'Die Uhrzeit',
           ['Nach der Uhrzeit fragen', 'Volle, halbe und Viertelstunden sagen', 'Die Formen «ti på halv», «fem over halv» verstehen'], 'A1-M06-L02')
L.rule('A1-klokka', 'Wie spät ist es?',
       ['Frage: Hva er klokka? / Hvor mye er klokka? Antwort: Klokka er tre. (Es ist drei Uhr.)',
        '«halv» bezieht sich wie im Deutschen auf die nächste Stunde: halv fire = 3:30.',
        'kvart over tre = 3:15 · kvart på fire = 3:45 · ti over tre = 3:10.',
        'Wie in manchen deutschen Regionen: ti på halv fire = 3:20, fem over halv fire = 3:35.',
        '«um … Uhr» heißt «klokka …»: Jeg kommer klokka sju. Im Alltag nutzt man die 12-Stunden-Uhr; Fahrpläne nutzen 24 Stunden.'],
       table=(['Uhr', 'Norwegisch'], [['3:00', 'klokka tre'], ['3:05', 'fem over tre'], ['3:15', 'kvart over tre'], ['3:20', 'ti på halv fire'],
                                      ['3:30', 'halv fire'], ['3:35', 'fem over halv fire'], ['3:45', 'kvart på fire'], ['3:50', 'ti på fire']]),
       ex=[('Hva er klokka? – Den er halv ni.', 'Wie spät ist es? – Es ist halb neun.'), ('Toget går klokka kvart over sju.', 'Der Zug fährt um Viertel nach sieben.')],
       mistakes=[('halv tre (für 3:30)', 'halv fire', '«halv» bezieht sich auf die nächste Stunde.'), ('Jeg kommer på sju.', 'Jeg kommer klokka sju.', '«um … Uhr» = klokka …')])
L.noun('klokke', 'ei', 'Uhr', 'klokka', 'klokker', 'klokkene', 'Hva er klokka?', 'Wie spät ist es?')
L.noun('time', 'en', 'Stunde; Termin', 'timen', 'timer', 'timene', 'Filmen varer to timer.', 'Der Film dauert zwei Stunden.')
L.noun('tog', 'et', 'Zug', 'toget', 'tog', 'togene', 'Toget går klokka sju.', 'Der Zug fährt um sieben.')
L.word('halv', 'halb', 'adjective', 'Klokka er halv ni.', 'Es ist halb neun.')
L.word('kvart', 'Viertel (Uhrzeit)', 'phrase', 'Klokka er kvart over to.', 'Es ist Viertel nach zwei.')
L.word('over', 'nach (Uhrzeit); über', 'preposition', 'ti over fem', 'zehn nach fünf')
L.word('på', 'vor (Uhrzeit); auf', 'preposition', 'ti på fem', 'zehn vor fünf')
L.verb('begynne', 'anfangen, beginnen', 'begynner', 'begynte', 'har begynt', 'Filmen begynner klokka åtte.', 'Der Film beginnt um acht.')
L.verb('vare', 'dauern', 'varer', 'varte', 'har vart', 'Møtet varer en time.', 'Das Treffen dauert eine Stunde.')
L.adj('sen', 'spät', 'sent', 'sene', 'Det er sent.', 'Es ist spät.')
L.adj('tidlig', 'früh', 'tidlig', 'tidlige', 'Jeg står opp tidlig.', 'Ich stehe früh auf.')
L.examples([('Hva er klokka?', 'Wie spät ist es?'), ('Klokka er kvart over tre.', 'Es ist Viertel nach drei.'),
            ('Filmen begynner klokka halv ni.', 'Der Film beginnt um halb neun.'), ('Toget går ti på sju.', 'Der Zug fährt um zehn vor sieben.'),
            ('Det er sent. Jeg går hjem.', 'Es ist spät. Ich gehe nach Hause.')])
L.dialog('På stasjonen', 'Eine Touristin fragt nach dem Zug.', ('Turist', 'Konduktør'), [
    ('A', 'Unnskyld, når går toget til Bergen?', 'Entschuldigung, wann fährt der Zug nach Bergen?'),
    ('B', 'Det går klokka kvart over åtte.', 'Er fährt um Viertel nach acht.'),
    ('A', 'Og hva er klokka nå?', 'Und wie spät ist es jetzt?'),
    ('B', 'Den er fem over halv åtte.', 'Es ist fünf nach halb acht.'),
    ('A', 'Da har jeg god tid. Takk!', 'Dann habe ich viel Zeit. Danke!')])
L.ct('Klokka er halv fem.', ['Es ist halb fünf.', 'Es ist halb sechs.', 'Es ist fünf nach halb.'], 'Es ist halb fünf.', 'A1-klokka')
L.ct('Klokka er kvart på ti.', ['Es ist Viertel vor zehn.', 'Es ist Viertel nach zehn.', 'Es ist Viertel vor neun.'], 'Es ist Viertel vor zehn.', 'A1-klokka')
L.ct('Klokka er ti på halv sju.', ['Es ist 6:20.', 'Es ist 6:40.', 'Es ist 5:50.'], 'Es ist 6:20.', 'A1-klokka')
L.word_in('7:30', ['halv åtte', 'klokka er halv åtte'], 'Schreibe die Uhrzeit auf Norwegisch.', 'A1-klokka')
L.word_in('2:15', ['kvart over to', 'klokka er kvart over to'], 'Schreibe die Uhrzeit auf Norwegisch.', 'A1-klokka')
L.word_in('9:45', ['kvart på ti', 'klokka er kvart på ti'], 'Schreibe die Uhrzeit auf Norwegisch.', 'A1-klokka')
L.word_in('4:10', ['ti over fire', 'klokka er ti over fire'], 'Schreibe die Uhrzeit auf Norwegisch.', 'A1-klokka')
L.tno('Wie spät ist es?', ['Hva er klokka?', 'Hvor mye er klokka?'], 'A1-klokka')
L.tno('Der Film beginnt um acht Uhr.', 'Filmen begynner klokka åtte.', 'A1-klokka', [('på åtte', 'word', '«um … Uhr» = klokka …')])
L.fix('Klokka er halv tre. (= 3:30)', ['Klokka er halv fire.', 'Klokka er halv fire. (= 3:30)'], 'meaning', '3:30 = halv fire, «halv» bezieht sich auf die nächste Stunde.', 'A1-klokka')
L.listen('Wann fährt der Zug nach Bergen?', 'Det går klokka kvart over åtte.', ['8:15', '7:45', '8:45'], '8:15')
L.listen('Wie spät ist es?', 'Den er fem over halv åtte.', ['7:35', '8:35', '7:05'], '7:35')
L.dict('Filmen begynner klokka halv ni.', 'Der Film beginnt um halb neun.')
L.open('Schreibe deinen Tagesplan für morgen mit 4 Uhrzeiten.',
       ['klokka …', 'halv', 'kvart over', 'kvart på', 'står opp', 'jobber', 'spiser', 'legger meg'],
       ['Jeg står opp klokka halv sju.', 'Jeg begynner å jobbe klokka åtte.', 'Jeg spiser lunsj klokka halv tolv.', 'Jeg legger meg klokka elleve.'],
       ['Jede Uhrzeit mit «klokka».', '«halv» = 30 Minuten vor der nächsten Stunde.', 'Verb an zweiter Stelle.'])
L.speak('Unnskyld, når går toget til Bergen?', 'Entschuldigung, wann fährt der Zug nach Bergen?')
L.save()

# ---------------- L04 Wochentage und Tageszeiten ----------------
L = Lesson('A1-M06-L04', 'Wochentage und Tageszeiten',
           ['Die Wochentage kennen', 'Den Unterschied zwischen «på mandag» und «om mandagen» verstehen', 'Tageszeiten benutzen'], 'A1-M06-L03')
L.rule('A1-ukedager', 'Die Wochentage',
       ['mandag, tirsdag, onsdag, torsdag, fredag, lørdag, søndag – kleingeschrieben!',
        '«på mandag» = am (nächsten oder letzten) Montag, einmalig.',
        '«om mandagen» / «på mandager» = montags, jeden Montag.',
        '«i helga» = am Wochenende.'],
       table=(['Deutsch', 'Norwegisch', 'jeden …'], [['Montag', 'mandag', 'om mandagen'], ['Dienstag', 'tirsdag', 'om tirsdagen'],
                                                   ['Mittwoch', 'onsdag', 'om onsdagen'], ['Donnerstag', 'torsdag', 'om torsdagen'],
                                                   ['Freitag', 'fredag', 'om fredagen'], ['Samstag', 'lørdag', 'om lørdagen'], ['Sonntag', 'søndag', 'om søndagen']]),
       ex=[('Jeg jobber på mandag.', 'Ich arbeite (diesen) Montag.'), ('Om søndagen går vi tur.', 'Sonntags gehen wir spazieren.')],
       mistakes=[('Mandag', 'mandag', 'Wochentage werden kleingeschrieben.'), ('i mandag (für «am Montag»)', 'på mandag', 'Wochentage mit «på».')])
L.rule('A1-dagtid', 'Tageszeiten',
       ['om morgenen (morgens), om formiddagen (vormittags), om ettermiddagen (nachmittags), om kvelden (abends), om natta (nachts).',
        'Heute: i morges (heute Morgen, vorbei), i dag, i ettermiddag, i kveld (heute Abend), i natt. Morgen: i morgen, gestern: i går.'],
       ex=[('Jeg trener om kvelden.', 'Ich trainiere abends.'), ('Hva gjør du i kveld?', 'Was machst du heute Abend?'), ('I går var jeg hjemme.', 'Gestern war ich zu Hause.')])
for d, de, ex, exde in [('mandag', 'Montag', 'Jeg begynner på jobb på mandag.', 'Am Montag fange ich bei der Arbeit an.'),
                        ('tirsdag', 'Dienstag', 'På tirsdag har jeg norskkurs.', 'Am Dienstag habe ich Norwegischkurs.'),
                        ('onsdag', 'Mittwoch', 'Vi ses på onsdag!', 'Wir sehen uns am Mittwoch!'),
                        ('torsdag', 'Donnerstag', 'Om torsdagen spiller jeg fotball.', 'Donnerstags spiele ich Fußball.'),
                        ('fredag', 'Freitag', 'Fredag er min favorittdag.', 'Freitag ist mein Lieblingstag.'),
                        ('lørdag', 'Samstag', 'På lørdag har Kari fest.', 'Am Samstag feiert Kari.'),
                        ('søndag', 'Sonntag', 'Om søndagen går vi tur.', 'Sonntags gehen wir spazieren.')]:
    L.noun(d, 'en', de, d + 'en', d + 'er', d + 'ene', ex, exde, drill=False)
L.noun('uke', 'ei', 'Woche', 'uka', 'uker', 'ukene', 'Neste uke er jeg i Oslo.', 'Nächste Woche bin ich in Oslo.')
L.noun('helg', 'ei', 'Wochenende', 'helga', 'helger', 'helgene', 'God helg!', 'Schönes Wochenende!')
L.noun('kveld', 'en', 'Abend', 'kvelden', 'kvelder', 'kveldene', 'Hva gjør du i kveld?', 'Was machst du heute Abend?')
L.word('i går', 'gestern', 'adverb', 'I går var det fint vær.', 'Gestern war schönes Wetter.')
L.word('i morgen', 'morgen', 'adverb', 'Vi ses i morgen.', 'Wir sehen uns morgen.')
L.word('neste', 'nächste(r)', 'adjective', 'Neste uke har jeg ferie.', 'Nächste Woche habe ich Urlaub.')
L.examples([('Hvilken dag er det i dag? – Det er onsdag.', 'Welcher Tag ist heute? – Es ist Mittwoch.'),
            ('På fredag skal vi på kino.', 'Am Freitag gehen wir ins Kino.'), ('Om søndagen sover jeg lenge.', 'Sonntags schlafe ich lange.'),
            ('Hva gjør du i helga?', 'Was machst du am Wochenende?'), ('Jeg trener om kvelden.', 'Ich trainiere abends.')])
L.dialog('Når har du tid?', 'Zwei Freunde suchen einen Termin.', ('Nora', 'Emil'), [
    ('A', 'Skal vi spise middag sammen denne uka?', 'Wollen wir diese Woche zusammen zu Abend essen?'),
    ('B', 'Gjerne! Passer det på torsdag?', 'Gern! Passt es am Donnerstag?'),
    ('A', 'Nei, om torsdagen har jeg norskkurs. Hva med fredag?', 'Nein, donnerstags habe ich Norwegischkurs. Wie wäre es mit Freitag?'),
    ('B', 'Fredag passer fint. Klokka sju?', 'Freitag passt gut. Um sieben?'),
    ('A', 'Perfekt. Vi ses på fredag!', 'Perfekt. Wir sehen uns am Freitag!')])
L.cw('Jeg har norskkurs ___ tirsdag.', 'Ich habe am Dienstag Norwegischkurs.', ['på', 'i', 'om'], 'på', 'A1-ukedager')
L.cw('___ søndagen går vi tur.', 'Sonntags gehen wir spazieren.', ['Om', 'På', 'I'], 'Om', 'A1-ukedager')
L.cw('Hva gjør du i ___?', 'Was machst du heute Abend?', ['kveld', 'kvelden', 'kvelder'], 'kveld', 'A1-dagtid')
L.cw('Dagen etter mandag er ___.', 'Der Tag nach Montag ist Dienstag.', ['tirsdag', 'torsdag', 'onsdag'], 'tirsdag', 'A1-ukedager')
L.tno('Wir sehen uns am Freitag!', 'Vi ses på fredag!', 'A1-ukedager')
L.tno('Samstags schlafe ich lange.', ['Om lørdagen sover jeg lenge.', 'På lørdager sover jeg lenge.', 'Jeg sover lenge om lørdagen.'], 'A1-ukedager')
L.tno('Was machst du am Wochenende?', 'Hva gjør du i helga?', 'A1-ukedager')
L.fix('Vi ses på Mandag.', 'Vi ses på mandag.', 'spelling', 'Wochentage klein schreiben.', 'A1-ukedager')
L.fix('Om søndagen jeg sover lenge.', 'Om søndagen sover jeg lenge.', 'order', 'V2: Nach «Om søndagen» kommt das Verb.', 'A1-ukedager')
L.listen('Warum passt Donnerstag nicht?', 'Nei, om torsdagen har jeg norskkurs. Hva med fredag?', ['Sie hat donnerstags Norwegischkurs.', 'Sie arbeitet donnerstags.', 'Sie ist am Donnerstag verreist.'], 'Sie hat donnerstags Norwegischkurs.')
L.dict('Hva gjør du i helga?', 'Was machst du am Wochenende?')
L.dict('Om søndagen går vi tur.', 'Sonntags gehen wir spazieren.')
L.describe('Beschreibe deine Woche: Was machst du an welchen Tagen? (5 Sätze)',
           ['om mandagen', 'på fredag', 'i helga', 'jobber', 'trener', 'handler', 'besøker'],
           ['Om mandagen jobber jeg lenge.', 'Om tirsdagen og torsdagen har jeg norskkurs.', 'Om onsdagen trener jeg.', 'På fredag skal jeg på kino.', 'I helga besøker jeg familien.'],
           ['Wochentage kleingeschrieben.', '«om …en» für regelmäßig, «på …» für einmalig.', 'V2: Beginnt der Satz mit der Zeit, folgt das Verb.'])
L.speak('Fredag passer fint. Vi ses på fredag!', 'Freitag passt gut. Wir sehen uns am Freitag!')
L.save()

# ---------------- L05 Ordnungszahlen und Datum ----------------
L = Lesson('A1-M06-L05', 'Ordnungszahlen und Datum',
           ['Ordnungszahlen bilden', 'Das Datum sagen und schreiben', 'Nach dem Geburtstag fragen'], 'A1-M06-L04')
L.rule('A1-ordenstall', 'Ordnungszahlen',
       ['1.–12. muss man lernen: første, andre, tredje, fjerde, femte, sjette, sjuende, åttende, niende, tiende, ellevte, tolvte.',
        'Ab 13 kommt meist -de oder -ende dazu: trettende, tjuende, tjueførste, trettiende.',
        'Man schreibt sie mit Punkt wie im Deutschen: 17. mai.'],
       table=(['Zahl', 'Norwegisch', 'Zahl', 'Norwegisch'], [['1.', 'første', '7.', 'sjuende'], ['2.', 'andre', '8.', 'åttende'], ['3.', 'tredje', '10.', 'tiende'],
                                                       ['4.', 'fjerde', '12.', 'tolvte'], ['5.', 'femte', '20.', 'tjuende'], ['6.', 'sjette', '31.', 'trettiførste']]),
       ex=[('Jeg bor i andre etasje.', 'Ich wohne im zweiten Stock.'), ('Det er første gang jeg er i Norge.', 'Es ist das erste Mal, dass ich in Norwegen bin.')],
       mistakes=[('toende', 'andre', '«der zweite» heißt «andre».'), ('treende', 'tredje', '«der dritte» heißt «tredje».')])
L.rule('A1-dato', 'Das Datum',
       ['Frage: Hvilken dato er det i dag? Antwort: Det er tolvte mars. (geschrieben: 12. mars)',
        '«am 3. Mai» = den tredje mai. Monate werden kleingeschrieben.',
        'Geburtstag: Når har du bursdag? – Jeg har bursdag fjortende juli.',
        'Jahreszahlen: 1990 = nitten nitti, 2025 = to tusen og tjuefem (oder tjue tjuefem).'],
       ex=[('17. mai er Norges nasjonaldag.', 'Der 17. Mai ist Norwegens Nationalfeiertag.'), ('Jeg er født i nitten åttifem.', 'Ich bin 1985 geboren.')])
L.word('første', 'erste(r)', 'numeral', 'Det er første gang jeg er her.', 'Ich bin das erste Mal hier.')
L.word('andre', 'zweite(r); andere', 'numeral', 'Vi bor i andre etasje.', 'Wir wohnen im zweiten Stock.')
L.word('tredje', 'dritte(r)', 'numeral', 'Hun er den tredje i køen.', 'Sie ist die Dritte in der Schlange.')
L.word('fjerde', 'vierte(r)', 'numeral', 'Det er den fjerde mai i dag.', 'Heute ist der vierte Mai.')
L.word('tiende', 'zehnte(r)', 'numeral', 'Jeg har bursdag tiende juni.', 'Ich habe am zehnten Juni Geburtstag.')
L.word('tjuende', 'zwanzigste(r)', 'numeral', 'Den tjuende april er det ferie.', 'Am zwanzigsten April sind Ferien.')
L.noun('dato', 'en', 'Datum', 'datoen', 'datoer', 'datoene', 'Hvilken dato er det i dag?', 'Welches Datum ist heute?')
L.noun('etasje', 'en', 'Stockwerk, Etage', 'etasjen', 'etasjer', 'etasjene', 'Jeg bor i tredje etasje.', 'Ich wohne im dritten Stock.')
L.noun('gang', 'en', 'Mal; Flur', 'gangen', 'ganger', 'gangene', 'Det er første gang.', 'Es ist das erste Mal.')
L.adj('født', 'geboren', 'født', 'fødte', 'Jeg er født i Hamburg.', 'Ich bin in Hamburg geboren.')
L.examples([('Hvilken dato er det i dag?', 'Welches Datum ist heute?'), ('Det er tjuende oktober.', 'Es ist der zwanzigste Oktober.'),
            ('Når har du bursdag?', 'Wann hast du Geburtstag?'), ('Jeg har bursdag fjortende juli.', 'Ich habe am vierzehnten Juli Geburtstag.'),
            ('Jeg er født i nitten nittito.', 'Ich bin 1992 geboren.')])
L.dialog('Et skjema', 'Anmeldung beim Arzt: Die Sekretärin fragt nach den Daten.', ('Sekretær', 'Lukas'), [
    ('A', 'Hva er fødselsdatoen din?', 'Wie ist dein Geburtsdatum?'),
    ('B', 'Tredje februar nitten åttiåtte.', 'Dritter Februar 1988.'),
    ('A', 'Og hvor bor du?', 'Und wo wohnst du?'),
    ('B', 'I Storgata ti, i andre etasje.', 'In der Storgata 10, im zweiten Stock.'),
    ('A', 'Takk. Timen din er tolvte mars klokka ti.', 'Danke. Dein Termin ist am zwölften März um zehn Uhr.')])
for q, acc in [('1.', 'første'), ('2.', 'andre'), ('3.', 'tredje'), ('5.', 'femte'), ('12.', 'tolvte'), ('20.', 'tjuende')]:
    L.word_in(q + ' (Ordnungszahl als Wort)', acc, rule='A1-ordenstall')
L.cw('Jeg bor i ___ etasje (2.).', 'Ich wohne im zweiten Stock.', ['andre', 'toende', 'to'], 'andre', 'A1-ordenstall')
L.cw('Det er ___ gang jeg er i Norge.', 'Ich bin das erste Mal in Norwegen.', ['første', 'en', 'ene'], 'første', 'A1-ordenstall')
L.tno('Wann hast du Geburtstag?', 'Når har du bursdag?', 'A1-dato')
L.tno('Heute ist der dritte Mai.', ['I dag er det tredje mai.', 'Det er tredje mai i dag.', 'I dag er det den tredje mai.'], 'A1-dato', [('i dag det er', 'order', 'V2: I dag er det …')])
L.fix('Jeg har bursdag tolvte Mars.', 'Jeg har bursdag tolvte mars.', 'spelling', 'Monate werden kleingeschrieben.', 'A1-dato')
L.listen('Wann ist Lukas geboren?', 'Tredje februar nitten åttiåtte.', ['3. Februar 1988', '13. Februar 1988', '3. Februar 1998'], '3. Februar 1988')
L.listen('Wann ist der Termin?', 'Timen din er tolvte mars klokka ti.', ['12. März, 10 Uhr', '2. März, 10 Uhr', '12. Mai, 2 Uhr'], '12. März, 10 Uhr')
L.dict('Hvilken dato er det i dag?', 'Welches Datum ist heute?')
L.message('Schreibe einer Freundin, wann du Geburtstag hast und wann die Feier ist (Datum und Uhrzeit).',
          ['Jeg har bursdag …', 'Festen er …', 'klokka …', 'Kommer du?'],
          'Hei Lise! Jeg har bursdag tjueandre juni. Festen er lørdag tjuefemte juni klokka sju. Kommer du?',
          ['Datum mit Ordnungszahl (tjueandre juni).', 'Monat kleingeschrieben.', 'Uhrzeit mit «klokka».'], minWords=15)
L.speak('Jeg har bursdag fjortende juli.', 'Ich habe am vierzehnten Juli Geburtstag.')
L.save()

# ---------------- L06 Monate und Jahreszeiten ----------------
L = Lesson('A1-M06-L06', 'Monate und Jahreszeiten',
           ['Die Monate und Jahreszeiten kennen', '«i juli», «om sommeren», «i sommer» richtig benutzen', 'Über das Wetter in den Jahreszeiten sprechen'], 'A1-M06-L05')
L.rule('A1-maaneder', 'Monate',
       ['januar, februar, mars, april, mai, juni, juli, august, september, oktober, november, desember – kleingeschrieben.',
        '«im Juli» = i juli.'],
       ex=[('I juli er det sommerferie.', 'Im Juli sind Sommerferien.'), ('Jeg er født i mars.', 'Ich bin im März geboren.')],
       mistakes=[('Mars', 'mars', 'Monate klein schreiben.'), ('Mai (für «Mai»)', 'mai', 'Klein: mai.')])
L.rule('A1-aarstider', 'Jahreszeiten',
       ['vår (Frühling), sommer (Sommer), høst (Herbst), vinter (Winter).',
        'Regelmäßig/allgemein: om våren, om sommeren, om høsten, om vinteren.',
        'Dieses Jahr (jetzt, bald, gerade vorbei): i vår, i sommer, i høst, i vinter.'],
       table=(['Jahreszeit', 'allgemein', 'diese/n …'], [['våren', 'om våren', 'i vår'], ['sommeren', 'om sommeren', 'i sommer'],
                                                      ['høsten', 'om høsten', 'i høst'], ['vinteren', 'om vinteren', 'i vinter']]),
       ex=[('Om vinteren er det kaldt og mørkt.', 'Im Winter ist es kalt und dunkel.'), ('I sommer reiser vi til Nord-Norge.', 'Diesen Sommer reisen wir nach Nordnorwegen.')],
       mistakes=[('i vinteren', 'om vinteren', 'Allgemein: «om vinteren».')])
L.noun('måned', 'en', 'Monat', 'måneden', 'måneder', 'månedene', 'Et år har tolv måneder.', 'Ein Jahr hat zwölf Monate.')
L.noun('vår', 'en', 'Frühling', 'våren', 'vårer', 'vårene', 'Om våren blir det lyst.', 'Im Frühling wird es hell.')
L.noun('sommer', 'en', 'Sommer', 'sommeren', 'somrer', 'somrene', 'Om sommeren er det varmt.', 'Im Sommer ist es warm.')
L.noun('høst', 'en', 'Herbst', 'høsten', 'høster', 'høstene', 'Om høsten regner det mye.', 'Im Herbst regnet es viel.')
L.noun('vinter', 'en', 'Winter', 'vinteren', 'vintrer', 'vintrene', 'Om vinteren går vi på ski.', 'Im Winter fahren wir Ski.')
L.noun('ferie', 'en', 'Ferien, Urlaub', 'ferien', 'ferier', 'feriene', 'Jeg har ferie i juli.', 'Ich habe im Juli Urlaub.')
L.mass('snø', 'en', 'Schnee', 'Det er mye snø i januar.', 'Im Januar liegt viel Schnee.')
L.adj('kald', 'kalt', 'kaldt', 'kalde', 'Det er kaldt i dag.', 'Heute ist es kalt.')
L.adj('varm', 'warm', 'varmt', 'varme', 'Det er varmt om sommeren.', 'Im Sommer ist es warm.')
L.adj('mørk', 'dunkel', 'mørkt', 'mørke', 'Om vinteren er det mørkt.', 'Im Winter ist es dunkel.')
L.adj('lys', 'hell', 'lyst', 'lyse', 'Om sommeren er det lyst hele natta.', 'Im Sommer ist es die ganze Nacht hell.')
L.verb('regne', 'regnen', 'regner', 'regnet', 'har regnet', 'Det regner i Bergen.', 'In Bergen regnet es.')
L.examples([('Hvilken måned er det nå? – Det er november.', 'Welcher Monat ist jetzt? – Es ist November.'),
            ('Om vinteren er det kaldt og mørkt.', 'Im Winter ist es kalt und dunkel.'), ('Om sommeren er det lyst hele natta i Nord-Norge.', 'Im Sommer ist es in Nordnorwegen die ganze Nacht hell.'),
            ('I sommer reiser vi til Lofoten.', 'Diesen Sommer reisen wir zu den Lofoten.'), ('Jeg liker høsten best.', 'Den Herbst mag ich am liebsten.')])
L.dialog('Favorittårstid', 'Zwei Kollegen in der Pause sprechen über Jahreszeiten.', ('Ingrid', 'Paul'), [
    ('A', 'Hvilken årstid liker du best?', 'Welche Jahreszeit magst du am liebsten?'),
    ('B', 'Jeg liker vinteren. Jeg elsker å gå på ski.', 'Ich mag den Winter. Ich liebe Skifahren.'),
    ('A', 'Men det er så mørkt om vinteren!', 'Aber im Winter ist es so dunkel!'),
    ('B', 'Ja, men snøen er fin. Og du?', 'Ja, aber der Schnee ist schön. Und du?'),
    ('A', 'Jeg liker sommeren. Da er det lyst hele natta.', 'Ich mag den Sommer. Da ist es die ganze Nacht hell.')])
L.cw('___ vinteren går vi på ski.', 'Im Winter fahren wir Ski.', ['Om', 'I', 'På'], 'Om', 'A1-aarstider')
L.cw('___ sommer reiser vi til Lofoten.', 'Diesen Sommer reisen wir zu den Lofoten.', ['I', 'Om', 'På'], 'I', 'A1-aarstider')
L.cw('Jeg har bursdag ___ mai.', 'Ich habe im Mai Geburtstag.', ['i', 'om', 'på'], 'i', 'A1-maaneder')
L.cw('Måneden etter juni er ___.', 'Der Monat nach Juni ist Juli.', ['juli', 'mai', 'august'], 'juli', 'A1-maaneder')
L.tno('Im Winter ist es kalt.', ['Om vinteren er det kaldt.', 'Det er kaldt om vinteren.'], 'A1-aarstider', [('i vinteren', 'word', 'Allgemein: «om vinteren».'), ('om vinteren det er', 'order', 'V2: Om vinteren er det …')])
L.tno('Ich habe im Juli Urlaub.', 'Jeg har ferie i juli.', 'A1-maaneder')
L.tno('Diesen Herbst lerne ich Norwegisch.', ['I høst lærer jeg norsk.', 'Jeg lærer norsk i høst.'], 'A1-aarstider')
L.fix('I sommeren er det varmt.', 'Om sommeren er det varmt.', 'word', 'Allgemein: «om sommeren».', 'A1-aarstider')
L.fix('Jeg er født i Desember.', 'Jeg er født i desember.', 'spelling', 'Monate klein.', 'A1-maaneder')
L.listen('Warum mag Paul den Winter?', 'Jeg liker vinteren. Jeg elsker å gå på ski.', ['Er fährt gern Ski.', 'Es ist dunkel.', 'Er hat Urlaub.'], 'Er fährt gern Ski.')
L.listen('Welcher Monat?', 'september', ['September', 'November', 'Dezember'], 'September')
L.dict('Om vinteren er det kaldt og mørkt.', 'Im Winter ist es kalt und dunkel.')
L.reading('Årstider i Norge', [
    ('Norge har fire årstider.', 'Norwegen hat vier Jahreszeiten.'),
    ('Om vinteren er det kaldt, og det er mye snø.', 'Im Winter ist es kalt, und es liegt viel Schnee.'),
    ('I desember er det mørkt nesten hele dagen i nord.', 'Im Dezember ist es im Norden fast den ganzen Tag dunkel.'),
    ('Om våren blir det lyst og varmere.', 'Im Frühling wird es hell und wärmer.'),
    ('Om sommeren er det lyst hele natta. Mange har ferie i juli.', 'Im Sommer ist es die ganze Nacht hell. Viele haben im Juli Urlaub.'),
    ('Om høsten regner det mye, særlig i Bergen.', 'Im Herbst regnet es viel, besonders in Bergen.')],
    [('Wann haben viele Norweger Urlaub?', ['Im Juli', 'Im Dezember', 'Im Oktober'], 'Im Juli'),
     ('Wie ist es im Dezember im Norden?', ['Fast den ganzen Tag dunkel', 'Die ganze Nacht hell', 'Sehr warm'], 'Fast den ganzen Tag dunkel'),
     ('Wo regnet es im Herbst besonders viel?', ['In Bergen', 'In Oslo', 'In Tromsø'], 'In Bergen')])
L.open('Welche Jahreszeit magst du am liebsten und warum? Schreibe 3–4 Sätze.',
       ['Jeg liker … best.', 'om sommeren / om vinteren', 'Da er det …', 'kaldt', 'varmt', 'lyst', 'mørkt', 'snø'],
       ['Jeg liker våren best.', 'Om våren blir det lyst og varmt.', 'Da går jeg mye tur.', 'I mai har jeg også bursdag.'],
       ['Jahreszeiten mit «om …en» (allgemein).', 'Monate mit «i», kleingeschrieben.', 'Adjektiv nach «det er» mit -t: kaldt, varmt, lyst.'])
L.speak('Om sommeren er det lyst hele natta.', 'Im Sommer ist es die ganze Nacht hell.')
L.save()
print('A1-M06 ok')
