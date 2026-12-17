import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Telefonieren ----------------
L = Lesson('A2-M20-L01', 'I telefonen: Telefonieren',
           ['Ein Telefongespräch beginnen und beenden', 'Nach einer Person fragen und eine Nachricht hinterlassen', 'Um Wiederholung bitten und buchstabieren'], 'A2-M19-L03')
L.rule('A2-telefon', 'Am Telefon',
       ['Sich melden: Hei, det er Anna (Müller). / Hallo, du snakker med Anna. In Firmen: Firmanavn, Anna Müller.',
        'Nach jemandem fragen: Kan jeg få snakke med …? Er … der? – Et øyeblikk, jeg skal sette deg over. (Einen Moment, ich verbinde.)',
        'Nicht da: Hun er dessverre ikke til stede / i et møte. Vil du legge igjen en beskjed? (Möchtest du eine Nachricht hinterlassen?) Kan hun ringe deg tilbake?',
        'Verständnis: Unnskyld, hva sa du? Kan du gjenta det? Kan du snakke litt saktere? Kan du stave det? (buchstabieren)',
        'Beenden: Takk for samtalen! Ha det bra! Vi snakkes!'],
       ex=[('Kan jeg få snakke med Per Olsen?', 'Kann ich bitte mit Per Olsen sprechen?'), ('Vil du legge igjen en beskjed?', 'Möchtest du eine Nachricht hinterlassen?'), ('Kan du stave etternavnet ditt?', 'Kannst du deinen Nachnamen buchstabieren?')],
       mistakes=[('Jeg er Anna. (am Telefon)', 'Det er Anna. / Du snakker med Anna.', 'Am Telefon meldet man sich mit «Det er …».'), ('Kan du ringe meg tilbake? → Kan du ringe tilbake meg?', 'Kan du ringe meg tilbake?', 'Pronomen steht vor der Partikel.')])
L.noun('samtale', 'm', 'Gespräch, Anruf', 'samtalen', 'samtaler', 'samtalene', 'Takk for samtalen!', 'Danke für das Gespräch!')
L.noun('beskjed', 'm', 'Nachricht, Bescheid', 'beskjeden', 'beskjeder', 'beskjedene', 'Kan jeg legge igjen en beskjed?', 'Kann ich eine Nachricht hinterlassen?')
L.noun('telefonsvarer', 'm', 'Anrufbeantworter, Mailbox', 'telefonsvareren', 'telefonsvarere', 'telefonsvarerne', 'Jeg la igjen en beskjed på telefonsvareren.', 'Ich habe eine Nachricht auf der Mailbox hinterlassen.')
L.noun('møte', 'n', 'Besprechung, Treffen', 'møtet', 'møter', 'møtene', 'Hun sitter i et møte.', 'Sie ist in einer Besprechung.')
L.verb('ringe tilbake', 'zurückrufen', 'ringer tilbake', 'ringte tilbake', 'har ringt tilbake', 'Kan du ringe meg tilbake i morgen?', 'Kannst du mich morgen zurückrufen?')
L.verb('legge igjen', 'hinterlassen', 'legger igjen', 'la igjen', 'har lagt igjen', 'Han la igjen en beskjed.', 'Er hat eine Nachricht hinterlassen.')
L.verb('stave', 'buchstabieren', 'staver', 'stavet', 'har stavet', 'Hvordan staver du det?', 'Wie buchstabierst du das?')
L.verb('gjenta', 'wiederholen', 'gjentar', 'gjentok', 'har gjentatt', 'Kan du gjenta nummeret?', 'Kannst du die Nummer wiederholen?')
L.verb('sette over', 'verbinden, durchstellen', 'setter over', 'satte over', 'har satt over', 'Jeg setter deg over til kundeservice.', 'Ich verbinde dich mit dem Kundenservice.')
L.phrase('et øyeblikk', 'einen Moment', 'Et øyeblikk, så skal jeg se.', 'Einen Moment, ich schaue nach.')
L.phrase('til stede', 'anwesend', 'Han er ikke til stede i dag.', 'Er ist heute nicht da.')
L.examples([('Hei, det er Anna Müller. Kan jeg få snakke med Per?', 'Hallo, hier ist Anna Müller. Kann ich mit Per sprechen?'), ('Han er dessverre opptatt akkurat nå.', 'Er ist leider gerade beschäftigt.'),
            ('Unnskyld, linja er dårlig. Kan du gjenta det?', 'Entschuldigung, die Verbindung ist schlecht. Kannst du das wiederholen?'), ('Jeg ringer angående annonsen.', 'Ich rufe wegen der Anzeige an.'), ('Hvilket nummer kan han nå deg på?', 'Unter welcher Nummer kann er dich erreichen?')])
L.dialog('Til et firma', 'Ein Anruf in einer Baufirma.', ('Innringer', 'Resepsjonist'), [
    ('B', 'Byggmester Hansen, du snakker med Kari.', 'Baumeister Hansen, Sie sprechen mit Kari.'),
    ('A', 'Hei, det er Jonas Weber. Kan jeg få snakke med Tor Hansen?', 'Hallo, hier ist Jonas Weber. Kann ich mit Tor Hansen sprechen?'),
    ('B', 'Han sitter dessverre i et møte. Vil du legge igjen en beskjed?', 'Er ist leider in einer Besprechung. Möchtest du eine Nachricht hinterlassen?'),
    ('A', 'Ja takk. Kan han ringe meg tilbake i dag? Det gjelder tilbudet på badet.', 'Ja, danke. Kann er mich heute zurückrufen? Es geht um das Angebot für das Bad.'),
    ('B', 'Selvfølgelig. Kan du stave etternavnet ditt?', 'Natürlich. Kannst du deinen Nachnamen buchstabieren?'),
    ('A', 'W-E-B-E-R. Nummeret er 924 55 310.', 'W-E-B-E-R. Die Nummer ist 924 55 310.'),
    ('B', 'Takk, jeg skal gi ham beskjed.', 'Danke, ich gebe ihm Bescheid.')])
L.cw('Kan jeg få ___ med Per?', 'Kann ich mit Per sprechen?', ['snakke', 'snakker', 'si'], 'snakke', 'A2-telefon')
L.cw('Vil du legge ___ en beskjed?', 'Möchtest du eine Nachricht hinterlassen?', ['igjen', 'ut', 'ved'], 'igjen', 'A2-telefon')
L.cw('Kan du ringe meg ___?', 'Kannst du mich zurückrufen?', ['tilbake', 'igjen', 'over'], 'tilbake', 'A2-telefon')
L.cw('Han er ikke til ___ i dag.', 'Er ist heute nicht da.', ['stede', 'sted', 'steds'], 'stede', 'A2-telefon')
L.cw('Unnskyld, kan du ___ det?', 'Entschuldigung, kannst du das wiederholen?', ['gjenta', 'gjentar', 'gjentok'], 'gjenta', 'A2-telefon')
L.cont('Han sitter i et møte. Vil du legge igjen en beskjed?', 'Er ist in einer Besprechung. Möchtest du eine Nachricht hinterlassen?',
       ['Ja takk, kan han ringe meg tilbake?', 'Ja takk, jeg sitter også i et møte.', 'Nei, jeg er Jonas.'], 'Ja takk, kan han ringe meg tilbake?', rule='A2-telefon')
L.fix('Kan du ringe tilbake meg?', 'Kan du ringe meg tilbake?', 'order', 'Das Pronomen steht vor «tilbake».', 'A2-telefon')
L.build('Kann er mich zurückrufen?', 'Kan han ringe meg tilbake ?', ['igjen'], 'A2-telefon')
L.tno('Kannst du deinen Nachnamen buchstabieren?', 'Kan du stave etternavnet ditt?', 'A2-telefon')
L.tno('Ich rufe wegen der Anzeige an.', ['Jeg ringer angående annonsen.', 'Jeg ringer om annonsen.', 'Jeg ringer på grunn av annonsen.'], 'A2-telefon')
L.tno('Einen Moment, ich verbinde dich.', ['Et øyeblikk, jeg setter deg over.', 'Et øyeblikk, jeg skal sette deg over.'], 'A2-telefon')
L.tde('Han er dessverre opptatt akkurat nå.', ['Er ist leider gerade beschäftigt.', 'Er ist leider gerade nicht frei.', 'Er ist leider im Moment beschäftigt.'], 'A2-telefon')
L.word_in('Nachricht, Bescheid', 'beskjed', None, 'A2-telefon')
L.word_in('buchstabieren', 'stave', None, 'A2-telefon')
L.listen('Worum geht es bei dem Anruf?', 'Det gjelder tilbudet på badet.', ['Um das Angebot für das Bad', 'Um eine Rechnung', 'Um einen Termin beim Zahnarzt'], 'Um das Angebot für das Bad')
L.listen_in('Schreibe die Telefonnummer (nur Ziffern, mit Leerzeichen wie gehört).', 'Nummeret er 924 55 310.', ['924 55 310', '92455310'])
L.dict('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.dict('Jeg skal gi ham beskjed.', 'Ich werde ihm Bescheid geben.')
L.dbuild('Du rufst bei einer Arztpraxis an und möchtest Dr. Lie sprechen. Sie ist nicht da. Hinterlasse eine Nachricht mit Name und Nummer. Schreibe das ganze Gespräch (beide Rollen).',
         ['det er', 'kan jeg få snakke med', 'legge igjen en beskjed', 'ringe meg tilbake', 'nummeret mitt er'],
         'A: Legekontoret, god morgen.\nB: God morgen, det er Elena Rossi. Kan jeg få snakke med doktor Lie?\nA: Hun er dessverre ikke til stede i dag. Vil du legge igjen en beskjed?\nB: Ja takk. Kan hun ringe meg tilbake i morgen? Nummeret mitt er 913 20 456.\nA: Kan du gjenta nummeret?\nB: 913 20 456.\nA: Takk, jeg skal gi henne beskjed.',
         ['Begrüßung und Abschluss.', 'Telefonformeln der Lektion.'])
L.speak('Hei, det er Anna. Kan jeg få snakke med Per?', 'Hallo, hier ist Anna. Kann ich mit Per sprechen?')
L.save()

# ---------------- L02 E-Mails und Briefe ----------------
L = Lesson('A2-M20-L02', 'E-post og brev',
           ['Formelle und informelle E-Mails unterscheiden', 'Anrede und Grußformeln richtig verwenden', 'Eine kurze Anfrage oder Beschwerde schreiben'], 'A2-M20-L01')
L.rule('A2-epost', 'E-Mails schreiben',
       ['Anrede: informell Hei Kari! / Hallo! – formell Hei, / God dag, / Til … (Norwegisch ist auch formell oft «Hei» + Name). «Kjære» nur für sehr persönliche Briefe.',
        'Einleitung: Jeg skriver til deg/dere fordi … / Jeg viser til … (Ich beziehe mich auf …) / Takk for e-posten din.',
        'Bitte: Jeg lurer på om … (Ich frage mich, ob …) / Kunne du sende meg …? / Jeg ber om … (Ich bitte um …)',
        'Schluss: Jeg ser fram til å høre fra deg. (Ich freue mich auf deine Antwort.) Med vennlig hilsen (formell), Hilsen / Klem (informell).',
        'Norweger duzen fast immer: du, deg, din. «De» als Höflichkeitsform ist sehr selten.'],
       table=(['Teil', 'Formell', 'Informell'], [['Anrede', 'Hei, / God dag,', 'Hei Kari!'], ['Bitte', 'Jeg ber om …', 'Kan du …?'], ['Gruß', 'Med vennlig hilsen', 'Hilsen / Klem']]),
       ex=[('Jeg viser til samtalen vår i går.', 'Ich beziehe mich auf unser gestriges Gespräch.'), ('Jeg lurer på om kurset fortsatt har ledige plasser.', 'Ich frage mich, ob der Kurs noch freie Plätze hat.'), ('Jeg ser fram til å høre fra deg.', 'Ich freue mich auf deine Antwort.')],
       mistakes=[('Jeg ser fram til å høre fra deg. → Jeg ser fram til høre fra deg.', 'Jeg ser fram til å høre fra deg.', 'til + å + Infinitiv.'), ('Med vennlige hilsener', 'Med vennlig hilsen', 'Feste Formel im Singular.')])
L.noun('e-post', 'm', 'E-Mail', 'e-posten', 'e-poster', 'e-postene', 'Takk for e-posten din.', 'Danke für deine E-Mail.')
L.noun('emne', 'n', 'Betreff, Thema', 'emnet', 'emner', 'emnene', 'Skriv et kort emne.', 'Schreib einen kurzen Betreff.')
L.noun('vedlegg', 'n', 'Anhang', 'vedlegget', 'vedlegg', 'vedleggene', 'Se vedlegget.', 'Siehe Anhang.')
L.noun('svar', 'n', 'Antwort', 'svaret', 'svar', 'svarene', 'Jeg venter på svar.', 'Ich warte auf Antwort.')
L.noun('klage', 'm', 'Beschwerde', 'klagen', 'klager', 'klagene', 'Jeg vil sende en klage.', 'Ich möchte eine Beschwerde schicken.')
L.verb('lure på', 'sich fragen, überlegen', 'lurer på', 'lurte på', 'har lurt på', 'Jeg lurer på om du kan hjelpe meg.', 'Ich frage mich, ob du mir helfen kannst.')
L.verb('vise til', 'sich beziehen auf', 'viser til', 'viste til', 'har vist til', 'Jeg viser til e-posten din.', 'Ich beziehe mich auf deine E-Mail.')
L.verb('be om', 'bitten um', 'ber om', 'ba om', 'har bedt om', 'Jeg ber om svar innen fredag.', 'Ich bitte um Antwort bis Freitag.')
L.verb('svare', 'antworten', 'svarer', 'svarte', 'har svart', 'Hun har ikke svart ennå.', 'Sie hat noch nicht geantwortet.')
L.phrase('med vennlig hilsen', 'mit freundlichen Grüßen', 'Med vennlig hilsen, Thomas Berg', 'Mit freundlichen Grüßen, Thomas Berg')
L.phrase('se fram til', 'sich freuen auf', 'Vi ser fram til ferien.', 'Wir freuen uns auf die Ferien.')
L.examples([('Emne: Spørsmål om norskkurs', 'Betreff: Frage zum Norwegischkurs'), ('Jeg skriver fordi jeg har et spørsmål om fakturaen.', 'Ich schreibe, weil ich eine Frage zur Rechnung habe.'),
            ('Vedlagt finner du CV-en min.', 'Im Anhang findest du meinen Lebenslauf.'), ('Beklager sent svar.', 'Entschuldige die späte Antwort.'), ('Gi meg gjerne beskjed hvis du har spørsmål.', 'Sag mir gern Bescheid, wenn du Fragen hast.')])
L.reading('En e-post til språkskolen', [('Emne: Spørsmål om kveldskurs', 'Betreff: Frage zum Abendkurs'),
                                        ('Hei! Jeg viser til annonsen deres på nettsiden.', 'Hallo! Ich beziehe mich auf eure Anzeige auf der Webseite.'),
                                        ('Jeg lurer på om kveldskurset på nivå A2 fortsatt har ledige plasser.', 'Ich frage mich, ob der Abendkurs auf Niveau A2 noch freie Plätze hat.'),
                                        ('Jeg jobber til klokka fire, så jeg kan bare komme etter klokka fem.', 'Ich arbeite bis vier Uhr, deshalb kann ich nur nach fünf Uhr kommen.'),
                                        ('Kunne dere også sende meg informasjon om prisen?', 'Könntet ihr mir auch Informationen zum Preis schicken?'),
                                        ('Jeg ser fram til å høre fra dere. Med vennlig hilsen, Marta Nowak', 'Ich freue mich auf eure Antwort. Mit freundlichen Grüßen, Marta Nowak')],
          [('Warum schreibt Marta?', ['Sie möchte wissen, ob es freie Plätze gibt.', 'Sie möchte sich beschweren.', 'Sie möchte den Kurs absagen.'], 'Sie möchte wissen, ob es freie Plätze gibt.'),
           ('Wann kann Marta zum Kurs kommen?', ['Nach 17 Uhr', 'Vor 16 Uhr', 'Am Wochenende'], 'Nach 17 Uhr'),
           ('Worum bittet sie außerdem?', ['Informationen zum Preis', 'Einen Rückruf', 'Ein Lehrbuch'], 'Informationen zum Preis')])
L.cw('Jeg ser fram til ___ høre fra deg.', 'Ich freue mich auf deine Antwort.', ['å', '–', 'at'], 'å', 'A2-epost')
L.cw('Jeg ___ til e-posten din fra i går.', 'Ich beziehe mich auf deine gestrige E-Mail.', ['viser', 'ser', 'sier'], 'viser', 'A2-epost')
L.cw('Jeg ___ på om du har tid i morgen.', 'Ich frage mich, ob du morgen Zeit hast.', ['lurer', 'spør', 'tenker'], 'lurer', 'A2-epost')
L.cw('Med ___ hilsen', 'Mit freundlichen Grüßen', ['vennlig', 'vennlige', 'venn'], 'vennlig', 'A2-epost')
L.cw('Vedlagt ___ du søknaden min.', 'Im Anhang findest du meine Bewerbung.', ['finner', 'finne', 'fant'], 'finner', 'A2-epost')
L.pick('Welcher Schluss passt zu einer E-Mail an die Gemeinde?', ['Med vennlig hilsen', 'Klem', 'Ha det!'], 'Med vennlig hilsen', prompt='Formell oder informell?', rule='A2-epost')
L.pick('Welcher Schluss passt zu einer Nachricht an eine gute Freundin?', ['Klem', 'Med vennlig hilsen', 'Jeg ber om svar'], 'Klem', prompt='Formell oder informell?', rule='A2-epost')
L.fix('Jeg ser fram til høre fra deg.', 'Jeg ser fram til å høre fra deg.', 'missing', 'Nach «til» braucht der Infinitiv «å».', 'A2-epost')
L.fix('Med vennlige hilsener', 'Med vennlig hilsen', 'form', 'Feste Grußformel im Singular.', 'A2-epost')
L.tno('Danke für deine E-Mail.', 'Takk for e-posten din.', 'A2-epost')
L.tno('Ich bitte um Antwort bis Freitag.', ['Jeg ber om svar innen fredag.', 'Jeg ber om svar før fredag.'], 'A2-epost')
L.tno('Entschuldige die späte Antwort.', ['Beklager sent svar.', 'Beklager at jeg svarer sent.'], 'A2-epost')
L.tde('Gi meg gjerne beskjed hvis du har spørsmål.', ['Sag mir gern Bescheid, wenn du Fragen hast.', 'Gib mir gern Bescheid, wenn du Fragen hast.'], 'A2-epost')
L.word_in('Anhang', 'vedlegg', None, 'A2-epost')
L.word_in('Betreff', 'emne', None, 'A2-epost')
L.dict('Jeg viser til samtalen vår i går.', 'Ich beziehe mich auf unser gestriges Gespräch.')
L.dict('Kunne dere sende meg informasjon om prisen?', 'Könntet ihr mir Informationen zum Preis schicken?')
L.letter('Du hast im Internet einen Fernseher bestellt. Er ist kaputt angekommen. Schreibe eine formelle E-Mail an den Kundenservice: Bestellnummer, Problem, was du möchtest (neues Gerät oder Geld zurück).',
         ['jeg viser til', 'dessverre', 'jeg ber om', 'jeg ser fram til å', 'med vennlig hilsen'],
         'Emne: Ødelagt TV – ordre 48213\n\nHei,\n\njeg viser til bestillingen min fra 3. mars, ordrenummer 48213. TV-en kom i går, men dessverre er skjermen knust. Jeg har lagt ved to bilder. Jeg ber om å få en ny TV så snart som mulig. Hvis det ikke er mulig, vil jeg gjerne ha pengene tilbake.\n\nJeg ser fram til å høre fra dere.\n\nMed vennlig hilsen\nSofia Lindqvist',
         ['Betreff, Anrede, Schluss.', 'Problem klar beschrieben.', 'Formeln der Lektion.'], minWords=50)
L.speak('Jeg ser fram til å høre fra deg. Med vennlig hilsen, Anna.', 'Ich freue mich auf deine Antwort. Mit freundlichen Grüßen, Anna.')
L.save()

# ---------------- L03 Termine vereinbaren, verschieben, absagen ----------------
L = Lesson('A2-M20-L03', 'Avtaler: flytte og avlyse',
           ['Einen Termin vereinbaren', 'Einen Termin verschieben oder absagen', 'Kurze SMS und Nachrichten schreiben'], 'A2-M20-L02')
L.rule('A2-avtale', 'Termine vereinbaren und ändern',
       ['vereinbaren: avtale en time (beim Arzt, Friseur), avtale et møte. Passer det på tirsdag? (Passt es am Dienstag?) – Det passer fint / dårlig.',
        'verschieben: flytte timen / møtet (til torsdag). Kan vi flytte det til neste uke?',
        'absagen: avlyse (eine Veranstaltung, ein Treffen), avbestille (eine Buchung, einen Termin stornieren).',
        'Gründe: Jeg har dessverre fått forfall. (Mir ist leider etwas dazwischengekommen.) Jeg er syk. Det har kommet noe i veien.'],
       table=(['Deutsch', 'Norwegisch'], [['vereinbaren', 'avtale'], ['verschieben', 'flytte'], ['absagen (Treffen)', 'avlyse'], ['stornieren (Buchung)', 'avbestille'], ['passen', 'passe']]),
       ex=[('Kan vi flytte møtet til torsdag?', 'Können wir die Besprechung auf Donnerstag verschieben?'), ('Konserten er avlyst.', 'Das Konzert ist abgesagt.'), ('Jeg må dessverre avbestille timen min.', 'Ich muss leider meinen Termin absagen.')],
       mistakes=[('Kan vi skyve møtet?', 'Kan vi flytte møtet?', 'Termin verschieben = flytte.'), ('Det passer meg ikke godt. → Det passer ikke så bra for meg.', 'Det passer dårlig for meg.', 'Idiomatisch: Det passer dårlig.')])
L.noun('avtale', 'm', 'Verabredung, Vereinbarung', 'avtalen', 'avtaler', 'avtalene', 'Vi har en avtale klokka tre.', 'Wir haben um drei Uhr eine Verabredung.')
L.noun('time', 'm', 'Termin (Arzt, Friseur); Stunde', 'timen', 'timer', 'timene', 'Jeg har time hos frisøren.', 'Ich habe einen Friseurtermin.')
L.mass('forfall', 'n', 'Verhinderung', 'Jeg har dessverre fått forfall.', 'Mir ist leider etwas dazwischengekommen.')
L.verb('avtale', 'vereinbaren', 'avtaler', 'avtalte', 'har avtalt', 'Vi avtalte å møtes klokka sju.', 'Wir haben vereinbart, uns um sieben zu treffen.')
L.verb('flytte', 'verschieben; umziehen', 'flytter', 'flyttet', 'har flyttet', 'Kan vi flytte timen?', 'Können wir den Termin verschieben?')
L.verb('avlyse', 'absagen', 'avlyser', 'avlyste', 'har avlyst', 'Kampen ble avlyst på grunn av været.', 'Das Spiel wurde wegen des Wetters abgesagt.')
L.verb('avbestille', 'stornieren, absagen', 'avbestiller', 'avbestilte', 'har avbestilt', 'Jeg vil avbestille rommet.', 'Ich möchte das Zimmer stornieren.')
L.verb('passe', 'passen', 'passer', 'passet', 'har passet', 'Passer det på fredag?', 'Passt es am Freitag?')
L.verb('bekrefte', 'bestätigen', 'bekrefter', 'bekreftet', 'har bekreftet', 'Kan du bekrefte timen?', 'Kannst du den Termin bestätigen?')
L.examples([('Hvilken dag passer best for deg?', 'Welcher Tag passt dir am besten?'), ('Torsdag passer dårlig, men fredag går fint.', 'Donnerstag passt schlecht, aber Freitag geht gut.'),
            ('Beklager kort varsel, men jeg må avlyse i kveld.', 'Entschuldige die kurzfristige Absage, aber ich muss heute Abend absagen.'), ('Du har time hos tannlegen tirsdag 4. mai kl. 10.15.', 'Du hast am Dienstag, 4. Mai, um 10.15 Uhr einen Termin beim Zahnarzt.'), ('Svar JA for å bekrefte.', 'Antworte JA zur Bestätigung.')])
L.dialog('Flytte en time', 'Telefonat mit der Zahnarztpraxis.', ('Pasient', 'Tannlegekontor'), [
    ('B', 'Tannlegene i Storgata, god morgen.', 'Zahnärzte in der Storgata, guten Morgen.'),
    ('A', 'God morgen. Jeg har time på torsdag klokka ni, men jeg må dessverre flytte den.', 'Guten Morgen. Ich habe am Donnerstag um neun einen Termin, muss ihn aber leider verschieben.'),
    ('B', 'Det går fint. Passer det mandag klokka to?', 'Kein Problem. Passt es Montag um zwei?'),
    ('A', 'Mandag passer dårlig. Har dere noe på tirsdag?', 'Montag passt schlecht. Habt ihr etwas am Dienstag?'),
    ('B', 'Tirsdag klokka åtte er ledig.', 'Dienstag um acht ist frei.'),
    ('A', 'Perfekt, den tar jeg.', 'Perfekt, den nehme ich.'),
    ('B', 'Da har du time tirsdag klokka åtte. Du får en SMS som bekreftelse.', 'Dann hast du Dienstag um acht einen Termin. Du bekommst eine SMS zur Bestätigung.')])
L.cw('Kan vi ___ møtet til fredag?', 'Können wir die Besprechung auf Freitag verschieben?', ['flytte', 'avlyse', 'passe'], 'flytte', 'A2-avtale')
L.cw('Konserten er ___ på grunn av sykdom.', 'Das Konzert ist wegen Krankheit abgesagt.', ['avlyst', 'avbestilt', 'flyttet'], 'avlyst', 'A2-avtale')
L.cw('Jeg vil ___ hotellrommet.', 'Ich möchte das Hotelzimmer stornieren.', ['avbestille', 'avlyse', 'flytte'], 'avbestille', 'A2-avtale')
L.cw('Torsdag passer ___ for meg.', 'Donnerstag passt mir schlecht.', ['dårlig', 'ikke godt', 'vondt'], 'dårlig', 'A2-avtale')
L.cw('Jeg har ___ hos legen klokka tre.', 'Ich habe um drei einen Arzttermin.', ['time', 'tid', 'avtale'], 'time', 'A2-avtale')
L.cont('Passer det på mandag?', 'Passt es am Montag?', ['Mandag passer dårlig. Hva med tirsdag?', 'Mandag passer vondt.', 'Ja, jeg har avlyst mandag.'], 'Mandag passer dårlig. Hva med tirsdag?', rule='A2-avtale')
L.fix('Kan vi skyve timen min?', 'Kan vi flytte timen min?', 'word', 'Einen Termin verschieben = flytte.', 'A2-avtale')
L.tno('Mir ist leider etwas dazwischengekommen.', ['Jeg har dessverre fått forfall.', 'Det har dessverre kommet noe i veien.'], 'A2-avtale')
L.tno('Welcher Tag passt dir am besten?', ['Hvilken dag passer best for deg?', 'Hvilken dag passer deg best?'], 'A2-avtale')
L.tno('Ich muss leider meinen Termin absagen.', ['Jeg må dessverre avbestille timen min.', 'Jeg må dessverre avlyse timen min.'], 'A2-avtale')
L.tde('Beklager kort varsel, men jeg må avlyse i kveld.', ['Entschuldige die kurzfristige Absage, aber ich muss heute Abend absagen.', 'Sorry für die kurzfristige Nachricht, aber ich muss heute Abend absagen.'], 'A2-avtale')
L.tense('Vi avtaler å møtes klokka sju.', 'Preteritum', ['Vi avtalte å møtes klokka sju.'], 'A2-avtale')
L.word_in('bestätigen', 'bekrefte', None, 'A2-avtale')
L.listen('Welcher Termin wird am Ende vereinbart?', 'Da har du time tirsdag klokka åtte.', ['Dienstag, 8 Uhr', 'Montag, 14 Uhr', 'Donnerstag, 9 Uhr'], 'Dienstag, 8 Uhr')
L.listen('Warum passt Montag nicht?', 'Mandag passer dårlig. Har dere noe på tirsdag?', ['Montag passt schlecht.', 'Die Praxis ist geschlossen.', 'Der Patient ist krank.'], 'Montag passt schlecht.')
L.dict('Kan vi flytte møtet til neste uke?', 'Können wir die Besprechung auf nächste Woche verschieben?')
L.dict('Jeg har dessverre fått forfall.', 'Mir ist leider etwas dazwischengekommen.')
L.message('Schreibe eine SMS an eine Freundin: Ihr wolltet heute Abend ins Kino. Sage ab, nenne einen Grund und schlage einen neuen Tag vor.',
          ['beklager', 'jeg må dessverre avlyse', 'passer det', 'hva med'],
          'Hei Ida! Beklager kort varsel, men jeg må dessverre avlyse kinoen i kveld. Sønnen min er syk, og jeg må være hjemme med ham. Passer det på lørdag i stedet? Eller hva med søndag ettermiddag? Klem, Maria',
          ['Grund genannt.', 'Neuer Vorschlag.', 'Lockerer Ton.'], minWords=30)
L.speak('Jeg har time på torsdag, men jeg må dessverre flytte den.', 'Ich habe am Donnerstag einen Termin, muss ihn aber leider verschieben.')
L.save()
