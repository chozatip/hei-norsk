import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Alltagswendungen ----------------
L = Lesson('B1-M13-L01', 'Ta det med ro! Alltagswendungen',
           ['Häufige feste Alltagswendungen verstehen und benutzen', 'Angemessen auf Situationen reagieren (beruhigen, zustimmen, Ungeduld zeigen)', 'Wendungen mit «det» richtig bilden'], 'B1-M12-L03')
L.rule('B1-faste-uttrykk', 'Feste Alltagswendungen',
       ['Viele Wendungen kann man nicht Wort für Wort übersetzen. Lerne sie als Ganzes.',
        'Beruhigen: Ta det med ro! (Immer mit der Ruhe!) Det er ikke så farlig. (Das ist nicht so schlimm.) Det ordner seg. (Das wird schon.)',
        'Zustimmen/kommentieren: Det sier du ikke! (Was du nicht sagst!) Ikke verst! (Nicht schlecht!) Det kan du banne på! (Darauf kannst du wetten!)',
        'Auffordern: Det er bare å … (Man muss nur …): Det er bare å spørre. – Sett i gang! (Fang an!) – Bare hyggelig! (Gern geschehen!)',
        'Ungeduld/Abschluss: Nå er det nok! (Jetzt reicht\'s!) Det får så være. (Dann eben nicht / So sei es.) Samme det. (Egal.)',
        'Zeit: ha det travelt (es eilig haben), i siste liten (in letzter Minute), med det samme (sofort), for all del (unbedingt / bloß nicht).'],
       table=(['Norwegisch', 'Deutsch'], [['Ta det med ro!', 'Immer mit der Ruhe!'], ['Det er bare å spørre.', 'Frag einfach.'], ['Ikke verst!', 'Nicht schlecht!'], ['Det ordner seg.', 'Das wird schon.'], ['ha det travelt', 'es eilig haben'], ['i siste liten', 'in letzter Minute'], ['for all del', 'unbedingt; bloß nicht']]),
       ex=[('Ta det med ro, vi rekker det!', 'Immer mit der Ruhe, wir schaffen das!'), ('Har du spørsmål, er det bare å ringe.', 'Wenn du Fragen hast, ruf einfach an.'), ('Jeg har det litt travelt nå.', 'Ich habe es gerade etwas eilig.')],
       mistakes=[('Ta det med rolig!', 'Ta det med ro!', 'Feste Form: med ro.'), ('Jeg er travel.', 'Jeg har det travelt.', 'ha det travelt.'), ('Det er bare spørre.', 'Det er bare å spørre.', 'bare å + Infinitiv.')])
L.phrase('ta det med ro', 'immer mit der Ruhe; sich entspannen', 'Ta det med ro i helgen!', 'Entspann dich am Wochenende!')
L.phrase('det er bare å', 'man muss nur; einfach', 'Det er bare å forsyne seg.', 'Bedient euch einfach.')
L.phrase('ikke verst', 'nicht schlecht', 'Ikke verst for en nybegynner!', 'Nicht schlecht für einen Anfänger!')
L.phrase('det ordner seg', 'das wird schon', 'Ikke stress, det ordner seg.', 'Kein Stress, das wird schon.')
L.phrase('ha det travelt', 'es eilig haben, viel zu tun haben', 'Vi har det travelt på jobben nå.', 'Wir haben gerade viel zu tun bei der Arbeit.')
L.phrase('i siste liten', 'in letzter Minute', 'Han kom i siste liten.', 'Er kam in letzter Minute.')
L.phrase('for all del', 'unbedingt; bloß nicht', 'For all del, bare ta en kake!', 'Aber bitte, nimm dir ruhig ein Stück Kuchen!')
L.phrase('det sier du ikke', 'was du nicht sagst', 'Har hun flyttet til Spania? Det sier du ikke!', 'Ist sie nach Spanien gezogen? Was du nicht sagst!')
L.phrase('nå er det nok', 'jetzt reicht es', 'Nå er det nok! Gå på rommet ditt!', 'Jetzt reicht es! Geh in dein Zimmer!')
L.phrase('bare hyggelig', 'gern geschehen', 'Takk for hjelpen! – Bare hyggelig!', 'Danke für die Hilfe! – Gern geschehen!')
L.examples([('Det ordner seg nok, du skal se.', 'Das wird schon, du wirst sehen.'), ('Vi leverte søknaden i siste liten.', 'Wir haben die Bewerbung in letzter Minute abgegeben.'),
            ('Ikke verst – du har lært mye!', 'Nicht schlecht – du hast viel gelernt!'), ('Det er bare å si fra hvis du trenger noe.', 'Sag einfach Bescheid, wenn du etwas brauchst.'), ('For all del, ikke fortell det til mamma!', 'Bloß nicht Mama erzählen!')])
L.dialog('Stress før eksamen', 'Zwei Studentinnen am Abend vor der Prüfung.', ('Hanne', 'Leila'), [
    ('A', 'Jeg har ikke lest halvparten av pensum! Jeg stryker garantert.', 'Ich habe nicht mal die Hälfte des Stoffs gelesen! Ich falle garantiert durch.'),
    ('B', 'Ta det med ro. Det ordner seg. Du klarte deg jo fint sist.', 'Immer mit der Ruhe. Das wird schon. Letztes Mal hast du es doch gut geschafft.'),
    ('A', 'Ja, men da leste jeg i siste liten også …', 'Ja, aber da habe ich auch in letzter Minute gelernt …'),
    ('B', 'Og du fikk B! Ikke verst. Hvis du har spørsmål, er det bare å spørre meg.', 'Und du hast eine B bekommen! Nicht schlecht. Wenn du Fragen hast, frag mich einfach.'),
    ('A', 'Tusen takk, du er en engel.', 'Tausend Dank, du bist ein Engel.'),
    ('B', 'Bare hyggelig! Men for all del – legg deg før midnatt.', 'Gern geschehen! Aber bitte – geh vor Mitternacht ins Bett.')])
L.cw('Ta det med ___!', 'Immer mit der Ruhe!', ['ro', 'rolig', 'roen'], 'ro', 'B1-faste-uttrykk')
L.cw('Det er bare ___ spørre.', 'Frag einfach.', ['å', '–', 'og'], 'å', 'B1-faste-uttrykk')
L.cw('Jeg har det ___ nå.', 'Ich habe es gerade eilig.', ['travelt', 'travel', 'travle'], 'travelt', 'B1-faste-uttrykk')
L.cw('Han kom i siste ___.', 'Er kam in letzter Minute.', ['liten', 'minutt', 'tid'], 'liten', 'B1-faste-uttrykk')
L.cw('Ikke stress, det ___ seg.', 'Kein Stress, das wird schon.', ['ordner', 'gjør', 'løser'], 'ordner', 'B1-faste-uttrykk')
L.cw('Takk for hjelpen! – Bare ___!', 'Danke für die Hilfe! – Gern geschehen!', ['hyggelig', 'takk', 'bra'], 'hyggelig', 'B1-faste-uttrykk')
L.fix('Ta det med rolig!', 'Ta det med ro!', 'form', 'Feste Wendung: med ro.', 'B1-faste-uttrykk')
L.fix('Jeg er veldig travel i dag.', 'Jeg har det veldig travelt i dag.', 'word', 'Feste Wendung: ha det travelt.', 'B1-faste-uttrykk')
L.cont('Jeg tror jeg mister toget!', 'Ich glaube, ich verpasse den Zug!', ['Ta det med ro, det går et nytt om ti minutter.', 'Bare hyggelig!', 'Det sier du ikke!'], 'Ta det med ro, det går et nytt om ti minutter.', rule='B1-faste-uttrykk')
L.cont('Tusen takk for at du hjalp meg å flytte!', 'Tausend Dank, dass du mir beim Umzug geholfen hast!', ['Bare hyggelig!', 'Nå er det nok!', 'Ikke verst!'], 'Bare hyggelig!', rule='B1-faste-uttrykk')
L.cont('Jeg løp maraton på under fire timer.', 'Ich bin den Marathon unter vier Stunden gelaufen.', ['Ikke verst!', 'Det ordner seg.', 'Ta det med ro!'], 'Ikke verst!', rule='B1-faste-uttrykk')
L.tno('Wir haben gerade viel zu tun.', ['Vi har det travelt nå.', 'Vi har det travelt for tiden.'], 'B1-faste-uttrykk')
L.tno('Sag einfach Bescheid, wenn du etwas brauchst.', ['Det er bare å si fra hvis du trenger noe.', 'Bare si fra hvis du trenger noe.'], 'B1-faste-uttrykk')
L.tno('Jetzt reicht es!', ['Nå er det nok!'], 'B1-faste-uttrykk')
L.tde('Vi leverte søknaden i siste liten.', ['Wir haben die Bewerbung in letzter Minute abgegeben.'], 'B1-faste-uttrykk')
L.word_in('in letzter Minute', 'i siste liten', None, 'B1-faste-uttrykk')
L.word_in('nicht schlecht', 'ikke verst', None, 'B1-faste-uttrykk')
L.word_in('gern geschehen', 'bare hyggelig', None, 'B1-faste-uttrykk')
L.listen('Was befürchtet Hanne?', 'Jeg har ikke lest halvparten av pensum! Jeg stryker garantert.', ['Durchzufallen', 'Zu spät zu kommen', 'Krank zu werden'], 'Durchzufallen')
L.listen('Was rät Leila am Ende?', 'Men for all del – legg deg før midnatt.', ['Vor Mitternacht ins Bett gehen', 'Die ganze Nacht lernen', 'Kaffee trinken'], 'Vor Mitternacht ins Bett gehen')
L.dict('Ta det med ro, vi rekker det!', 'Immer mit der Ruhe, wir schaffen das!')
L.dict('Har du spørsmål, er det bare å ringe.', 'Wenn du Fragen hast, ruf einfach an.')
L.dbuild('Schreibe einen kurzen Dialog (6–8 Zeilen): Ein Freund ist gestresst (Umzug, Prüfung, Arbeit). Du beruhigst ihn und bietest Hilfe an. Benutze mindestens fünf Wendungen der Lektion.',
         ['ta det med ro', 'det ordner seg', 'det er bare å', 'ha det travelt', 'bare hyggelig'],
         ['A: Jeg har det så travelt! Vi flytter på lørdag, og ingenting er pakket.', 'B: Ta det med ro. Det ordner seg.', 'A: Men jeg har ikke engang esker.', 'B: Jeg har mange i kjelleren. Det er bare å hente dem.', 'A: Er du sikker? Tusen takk!', 'B: Bare hyggelig. Og på lørdag kommer jeg og hjelper.', 'A: Ikke verst! Da spanderer jeg pizza.'],
         ['Wendungen passend eingesetzt.', 'Natürlicher Dialog.'])
L.speak('Ta det med ro, det ordner seg!', 'Immer mit der Ruhe, das wird schon!')
L.save()

# ---------------- L02 Kollokationen ----------------
L = Lesson('B1-M13-L02', 'Ta en beslutning: feste Verbindungen',
           ['Feste Verb-Substantiv-Verbindungen (Kollokationen) kennen', 'Typische Fehler durch wörtliche Übersetzung vermeiden', 'Kollokationen in formellen Texten einsetzen'], 'B1-M13-L01')
L.rule('B1-kollokasjoner', 'Kollokationen: welches Verb zu welchem Substantiv?',
       ['Im Deutschen «trifft» man eine Entscheidung – im Norwegischen «tar» man sie: ta en beslutning / ta en avgjørelse.',
        'Weitere: stille et spørsmål (eine Frage stellen), gjøre en feil (einen Fehler machen), holde et foredrag (einen Vortrag halten), føre en samtale (ein Gespräch führen), ta hensyn til (Rücksicht nehmen auf), legge vekt på (Wert legen auf), gjøre inntrykk på (Eindruck machen auf), ta ansvar for (Verantwortung übernehmen für), få lov til (dürfen), ha rett (recht haben), ta feil (sich irren), gjøre sitt beste (sein Bestes tun).',
        'Mit Präposition lernen: ta hensyn TIL, legge vekt PÅ, gjøre inntrykk PÅ, ta ansvar FOR.'],
       table=(['Deutsch', 'Norwegisch'], [['eine Entscheidung treffen', 'ta en beslutning'], ['eine Frage stellen', 'stille et spørsmål'], ['Rücksicht nehmen auf', 'ta hensyn til'], ['Wert legen auf', 'legge vekt på'], ['Eindruck machen auf', 'gjøre inntrykk på'], ['Verantwortung übernehmen', 'ta ansvar for'], ['recht haben / sich irren', 'ha rett / ta feil']]),
       ex=[('Vi må ta en beslutning i dag.', 'Wir müssen heute eine Entscheidung treffen.'), ('Arbeidsgiveren la vekt på erfaring.', 'Der Arbeitgeber legte Wert auf Erfahrung.'), ('Du må ta hensyn til naboene.', 'Du musst Rücksicht auf die Nachbarn nehmen.')],
       mistakes=[('treffe en beslutning', 'ta en beslutning', 'Kollokation: ta.'), ('gjøre et spørsmål', 'stille et spørsmål', 'Kollokation: stille.'), ('Du har rett med det.', 'Du har rett i det.', 'ha rett i noe.'), ('legge verdi på', 'legge vekt på', 'Kollokation: vekt.')])
L.noun('beslutning', 'm', 'Entscheidung, Beschluss', 'beslutningen', 'beslutninger', 'beslutningene', 'Det var en vanskelig beslutning.', 'Es war eine schwierige Entscheidung.')
L.mass('hensyn', 'n', 'Rücksicht', 'Ta hensyn til andre.', 'Nimm Rücksicht auf andere.')
L.mass('vekt', 'm', 'Gewicht; Wert', 'Vi legger vekt på samarbeid.', 'Wir legen Wert auf Zusammenarbeit.')
L.noun('inntrykk', 'n', 'Eindruck', 'inntrykket', 'inntrykk', 'inntrykkene', 'Hun gjorde et godt inntrykk.', 'Sie machte einen guten Eindruck.')
L.mass('ansvar', 'n', 'Verantwortung', 'Hvem har ansvar for dette?', 'Wer ist dafür verantwortlich?')
L.verb('stille', 'stellen', 'stiller', 'stilte', 'har stilt', 'Kan jeg stille et spørsmål?', 'Darf ich eine Frage stellen?')
L.verb('føre', 'führen', 'fører', 'førte', 'har ført', 'Vi førte en lang samtale.', 'Wir führten ein langes Gespräch.')
L.phrase('ha rett', 'recht haben', 'Du har helt rett.', 'Du hast völlig recht.')
L.phrase('gjøre sitt beste', 'sein Bestes tun', 'Jeg gjorde mitt beste.', 'Ich habe mein Bestes getan.')
L.examples([('Hvem tar ansvar for prosjektet?', 'Wer übernimmt die Verantwortung für das Projekt?'), ('Søkeren gjorde et svært godt inntrykk på oss.', 'Der Bewerber machte einen sehr guten Eindruck auf uns.'),
            ('Jeg innrømmer at jeg tok feil.', 'Ich gebe zu, dass ich mich geirrt habe.'), ('Professoren holdt et foredrag om klima.', 'Der Professor hielt einen Vortrag über das Klima.'), ('Vi legger stor vekt på punktlighet.', 'Wir legen großen Wert auf Pünktlichkeit.')])
L.reading('Fra en stillingsannonse', [('Vi søker en rådgiver som kan ta ansvar for egne prosjekter.', 'Wir suchen einen Berater, der Verantwortung für eigene Projekte übernehmen kann.'),
                                       ('Vi legger vekt på gode samarbeidsevner og evne til å ta raske beslutninger.', 'Wir legen Wert auf gute Teamfähigkeit und die Fähigkeit, schnelle Entscheidungen zu treffen.'),
                                       ('Du må kunne holde presentasjoner for kunder og føre samtaler på norsk og engelsk.', 'Du musst Präsentationen für Kunden halten und Gespräche auf Norwegisch und Englisch führen können.'),
                                       ('Vi tar hensyn til familiesituasjon og tilbyr fleksibel arbeidstid.', 'Wir nehmen Rücksicht auf die Familiensituation und bieten flexible Arbeitszeiten.'),
                                       ('Har du spørsmål, er det bare å ringe. Still gjerne mange spørsmål!', 'Wenn du Fragen hast, ruf einfach an. Stell gern viele Fragen!')],
          [('Worauf legt die Firma Wert?', ['Teamfähigkeit und schnelle Entscheidungen', 'Viele Sprachen', 'Lange Berufserfahrung'], 'Teamfähigkeit und schnelle Entscheidungen'),
           ('Welche Sprachen braucht man?', ['Norwegisch und Englisch', 'Nur Norwegisch', 'Deutsch und Englisch'], 'Norwegisch und Englisch'),
           ('Was bietet die Firma?', ['Flexible Arbeitszeiten', 'Ein Firmenauto', 'Kostenloses Essen'], 'Flexible Arbeitszeiten')])
L.cw('Vi må ___ en beslutning.', 'Wir müssen eine Entscheidung treffen.', ['ta', 'treffe', 'gjøre'], 'ta', 'B1-kollokasjoner')
L.cw('Kan jeg ___ et spørsmål?', 'Darf ich eine Frage stellen?', ['stille', 'gjøre', 'sette'], 'stille', 'B1-kollokasjoner')
L.cw('Du må ta hensyn ___ naboene.', 'Du musst auf die Nachbarn Rücksicht nehmen.', ['til', 'på', 'for'], 'til', 'B1-kollokasjoner')
L.cw('Vi legger vekt ___ erfaring.', 'Wir legen Wert auf Erfahrung.', ['på', 'til', 'om'], 'på', 'B1-kollokasjoner')
L.cw('Hun gjorde et godt ___ på oss.', 'Sie machte einen guten Eindruck auf uns.', ['inntrykk', 'uttrykk', 'trykk'], 'inntrykk', 'B1-kollokasjoner')
L.cw('Hvem tar ansvar ___ dette?', 'Wer übernimmt die Verantwortung dafür?', ['for', 'til', 'på'], 'for', 'B1-kollokasjoner')
L.cw('Professoren ___ et foredrag.', 'Der Professor hielt einen Vortrag.', ['holdt', 'ga', 'gjorde'], 'holdt', 'B1-kollokasjoner')
L.fix('Vi traff en beslutning i går.', 'Vi tok en beslutning i går.', 'word', 'Eine Entscheidung treffen = ta en beslutning.', 'B1-kollokasjoner')
L.fix('Kan jeg gjøre et spørsmål?', 'Kan jeg stille et spørsmål?', 'word', 'Eine Frage stellen = stille et spørsmål.', 'B1-kollokasjoner')
L.fix('Vi legger stor verdi på punktlighet.', 'Vi legger stor vekt på punktlighet.', 'word', 'Wert legen auf = legge vekt på.', 'B1-kollokasjoner')
L.tno('Du hast völlig recht.', ['Du har helt rett.'], 'B1-kollokasjoner')
L.tno('Ich habe mein Bestes getan.', ['Jeg gjorde mitt beste.', 'Jeg har gjort mitt beste.'], 'B1-kollokasjoner')
L.tno('Wir führten ein langes Gespräch.', ['Vi førte en lang samtale.', 'Vi hadde en lang samtale.'], 'B1-kollokasjoner')
L.tde('Søkeren gjorde et svært godt inntrykk på oss.', ['Der Bewerber machte einen sehr guten Eindruck auf uns.'], 'B1-kollokasjoner')
L.word_in('Verantwortung', 'ansvar', None, 'B1-kollokasjoner')
L.word_in('Eindruck', 'inntrykk', None, 'B1-kollokasjoner')
L.word_in('Entscheidung', 'beslutning', None, 'B1-kollokasjoner')
L.listen('Was sucht die Firma?', 'Vi søker en rådgiver som kan ta ansvar for egne prosjekter.', ['Einen Berater mit Verantwortung für Projekte', 'Einen Verkäufer', 'Einen Praktikanten'], 'Einen Berater mit Verantwortung für Projekte')
L.listen('Worauf nimmt die Firma Rücksicht?', 'Vi tar hensyn til familiesituasjon.', ['Auf die Familiensituation', 'Auf das Alter', 'Auf die Sprache'], 'Auf die Familiensituation')
L.dict('Vi må ta en beslutning i dag.', 'Wir müssen heute eine Entscheidung treffen.')
L.dict('Arbeidsgiveren la vekt på erfaring.', 'Der Arbeitgeber legte Wert auf Erfahrung.')
L.letter('Antworte auf die Stellenanzeige (Bewerbungsanschreiben, 80–100 Wörter). Benutze mindestens fünf Kollokationen der Lektion.',
         ['jeg viser til', 'ta ansvar for', 'legge vekt på', 'ta beslutninger', 'holde presentasjoner', 'med vennlig hilsen'],
         'Hei,\n\njeg viser til stillingsannonsen deres og søker herved på stillingen som rådgiver. I min nåværende jobb tar jeg ansvar for tre store kundeprosjekter, og jeg er vant til å ta raske beslutninger. Jeg holder jevnlig presentasjoner for kunder, både på norsk og engelsk. Jeg legger stor vekt på godt samarbeid og tar alltid hensyn til kollegene mine. Jeg tror jeg kan gjøre et godt inntrykk på kundene deres.\n\nJeg ser fram til å høre fra dere.\n\nMed vennlig hilsen\nMaria Schulz',
         ['Kollokationen korrekt.', 'Formeller Stil.'], minWords=80)
L.speak('Vi legger stor vekt på samarbeid og tar hensyn til hverandre.', 'Wir legen großen Wert auf Zusammenarbeit und nehmen Rücksicht aufeinander.')
L.save()

# ---------------- L03 Redewendungen und Sprichwörter ----------------
L = Lesson('B1-M13-L03', 'Ingen ko på isen: Redewendungen und Sprichwörter',
           ['Typisch norwegische Redewendungen verstehen', 'Bekannte Sprichwörter kennen und mit deutschen vergleichen', 'Redewendungen passend im Gespräch einsetzen'], 'B1-M13-L02')
L.rule('B1-idiomer', 'Bildhafte Redewendungen',
       ['Ingen ko på isen. (Keine Kuh auf dem Eis.) = Keine Gefahr, alles in Ordnung.',
        'Det er ugler i mosen. (Es sind Eulen im Moos.) = Da ist etwas faul.',
        'Snakk om sola! (Sprich von der Sonne!) = Wenn man vom Teufel spricht …',
        'Det koster skjorta. (Es kostet das Hemd.) = Es kostet ein Vermögen.',
        'å gå som hånd i hanske (wie Hand im Handschuh) = perfekt zusammenpassen / reibungslos laufen.',
        'å hoppe over der gjerdet er lavest (über den Zaun springen, wo er am niedrigsten ist) = sich den leichtesten Weg suchen.',
        'å skjære alle over én kam (alle über einen Kamm scheren) – wie im Deutschen.',
        'Sprichwörter: Borte bra, men hjemme best. (Daheim ist es am schönsten.) Ut på tur, aldri sur. Mange bekker små gjør en stor å. (Kleinvieh macht auch Mist.) Det er ikke gull alt som glimrer. (Es ist nicht alles Gold, was glänzt.)'],
       table=(['Norwegisch', 'Bedeutung', 'Deutsch'], [['Ingen ko på isen.', 'keine Gefahr', 'Alles im grünen Bereich.'], ['Det er ugler i mosen.', 'etwas stimmt nicht', 'Da ist etwas faul.'], ['Snakk om sola!', 'die Person kommt gerade', 'Wenn man vom Teufel spricht!'], ['Det koster skjorta.', 'sehr teuer', 'Das kostet ein Vermögen.'], ['Borte bra, men hjemme best.', 'Heimat', 'Daheim ist es am schönsten.']]),
       ex=[('Vi rekker flyet, det er ingen ko på isen.', 'Wir erreichen den Flug, kein Grund zur Sorge.'), ('Han svarer ikke på meldinger. Jeg tror det er ugler i mosen.', 'Er antwortet nicht auf Nachrichten. Ich glaube, da ist etwas faul.'), ('Snakk om sola – der kommer hun jo!', 'Wenn man vom Teufel spricht – da kommt sie ja!')],
       mistakes=[('Det er en ko på isen. (= alles ok)', 'Det er ingen ko på isen.', 'Verneint: ingen ko.'), ('Snakk om djevelen!', 'Snakk om sola!', 'Norwegisch: sola.')])
L.phrase('ingen ko på isen', 'keine Gefahr, alles in Ordnung', 'Slapp av, det er ingen ko på isen.', 'Entspann dich, es gibt keinen Grund zur Sorge.')
L.phrase('ugler i mosen', 'etwas ist faul', 'Jeg aner ugler i mosen.', 'Ich wittere, dass da etwas faul ist.')
L.phrase('snakk om sola', 'wenn man vom Teufel spricht', 'Snakk om sola, der er han!', 'Wenn man vom Teufel spricht, da ist er!')
L.phrase('koste skjorta', 'ein Vermögen kosten', 'Bryllupet kostet skjorta.', 'Die Hochzeit kostete ein Vermögen.')
L.phrase('gå som hånd i hanske', 'reibungslos laufen; perfekt passen', 'Samarbeidet gikk som hånd i hanske.', 'Die Zusammenarbeit lief reibungslos.')
L.phrase('hoppe over der gjerdet er lavest', 'den bequemsten Weg wählen', 'Han hopper alltid over der gjerdet er lavest.', 'Er macht es sich immer am einfachsten.')
L.phrase('borte bra, men hjemme best', 'daheim ist es am schönsten', 'Etter tre uker i Asia sa hun: «Borte bra, men hjemme best.»', 'Nach drei Wochen in Asien sagte sie: «Daheim ist es am schönsten.»')
L.noun('ordtak', 'n', 'Sprichwort', 'ordtaket', 'ordtak', 'ordtakene', 'Kjenner du dette ordtaket?', 'Kennst du dieses Sprichwort?')
L.noun('uttrykk', 'n', 'Ausdruck', 'uttrykket', 'uttrykk', 'uttrykkene', 'Hva betyr dette uttrykket?', 'Was bedeutet dieser Ausdruck?')
L.examples([('Det nye kjøkkenet kostet skjorta.', 'Die neue Küche hat ein Vermögen gekostet.'), ('Samarbeidet mellom avdelingene gikk som hånd i hanske.', 'Die Zusammenarbeit zwischen den Abteilungen lief reibungslos.'),
            ('Han gjorde bare det minste – han hopper alltid over der gjerdet er lavest.', 'Er hat nur das Nötigste getan – er macht es sich immer am einfachsten.'), ('Mange bekker små gjør en stor å – spar litt hver måned!', 'Kleinvieh macht auch Mist – spar jeden Monat ein bisschen!'), ('Det er ikke gull alt som glimrer.', 'Es ist nicht alles Gold, was glänzt.')])
L.dialog('På pauserommet', 'Kollegen in der Kaffeepause.', ('Jens', 'Mette'), [
    ('A', 'Har du hørt at Tore har kjøpt en ny Tesla?', 'Hast du gehört, dass Tore einen neuen Tesla gekauft hat?'),
    ('B', 'Den må ha kostet skjorta! Han som alltid klager over lønna …', 'Der muss ein Vermögen gekostet haben! Er, der sich immer übers Gehalt beschwert …'),
    ('A', 'Ja, jeg synes det er litt ugler i mosen.', 'Ja, ich finde, da ist etwas faul.'),
    ('B', 'Kanskje han har arvet penger? Man skal ikke skjære alle over én kam.', 'Vielleicht hat er Geld geerbt? Man soll nicht alle über einen Kamm scheren.'),
    ('A', 'Snakk om sola – der kommer han!', 'Wenn man vom Teufel spricht – da kommt er!'),
    ('B', 'Hei, Tore! Fin bil!', 'Hallo Tore! Schönes Auto!')])
L.cw('Slapp av, det er ingen ___ på isen.', 'Entspann dich, keine Gefahr.', ['ko', 'hest', 'katt'], 'ko', 'B1-idiomer')
L.cw('Jeg tror det er ___ i mosen.', 'Ich glaube, da ist etwas faul.', ['ugler', 'mus', 'fugler'], 'ugler', 'B1-idiomer')
L.cw('Snakk om ___ – der er hun!', 'Wenn man vom Teufel spricht – da ist sie!', ['sola', 'djevelen', 'månen'], 'sola', 'B1-idiomer')
L.cw('Huset kostet ___.', 'Das Haus kostete ein Vermögen.', ['skjorta', 'buksa', 'jakka'], 'skjorta', 'B1-idiomer')
L.cw('Borte bra, men hjemme ___.', 'Daheim ist es am schönsten.', ['best', 'bedre', 'bra'], 'best', 'B1-idiomer')
L.cw('Samarbeidet gikk som hånd i ___.', 'Die Zusammenarbeit lief reibungslos.', ['hanske', 'lomme', 'vott'], 'hanske', 'B1-idiomer')
L.pick('Was bedeutet «Det er ugler i mosen»?', ['Da stimmt etwas nicht.', 'Es ist sehr ruhig.', 'Es ist gefährlich draußen.'], 'Da stimmt etwas nicht.', prompt='Bedeutung', rule='B1-idiomer')
L.pick('Was bedeutet «hoppe over der gjerdet er lavest»?', ['Sich die Arbeit leicht machen', 'Mutig sein', 'Schnell laufen'], 'Sich die Arbeit leicht machen', prompt='Bedeutung', rule='B1-idiomer')
L.pick('Welches deutsche Sprichwort entspricht «Mange bekker små gjør en stor å»?', ['Kleinvieh macht auch Mist.', 'Stille Wasser sind tief.', 'Viele Köche verderben den Brei.'], 'Kleinvieh macht auch Mist.', prompt='Sprichwort', rule='B1-idiomer')
L.cont('Tror du vi rekker toget?', 'Glaubst du, wir schaffen den Zug?', ['Ja da, det er ingen ko på isen.', 'Snakk om sola!', 'Det koster skjorta.'], 'Ja da, det er ingen ko på isen.', rule='B1-idiomer')
L.fix('Det er en ko på isen, slapp av.', 'Det er ingen ko på isen, slapp av.', 'word', 'Alles ok = ingen ko på isen.', 'B1-idiomer')
L.tno('Wenn man vom Teufel spricht!', ['Snakk om sola!'], 'B1-idiomer')
L.tno('Die Hochzeit kostete ein Vermögen.', ['Bryllupet kostet skjorta.'], 'B1-idiomer')
L.tno('Es ist nicht alles Gold, was glänzt.', ['Det er ikke gull alt som glimrer.'], 'B1-idiomer')
L.tde('Ut på tur, aldri sur.', ['Raus in die Natur, nie schlecht gelaunt.', 'Wer wandert, ist nie schlecht gelaunt.'], 'B1-idiomer')
L.word_in('Sprichwort', 'ordtak', None, 'B1-idiomer')
L.word_in('Ausdruck', 'uttrykk', None, 'B1-idiomer')
L.listen('Was hat Tore gekauft?', 'Har du hørt at Tore har kjøpt en ny Tesla?', ['Einen neuen Tesla', 'Ein Haus', 'Ein Boot'], 'Einen neuen Tesla')
L.listen('Was vermutet Mette?', 'Kanskje han har arvet penger?', ['Er hat Geld geerbt.', 'Er hat im Lotto gewonnen.', 'Er hat einen Kredit.'], 'Er hat Geld geerbt.')
L.dict('Vi rekker flyet, det er ingen ko på isen.', 'Wir erreichen den Flug, kein Grund zur Sorge.')
L.dict('Snakk om sola – der kommer hun jo!', 'Wenn man vom Teufel spricht – da kommt sie ja!')
L.open('Wähle drei norwegische Redewendungen oder Sprichwörter aus der Lektion. Erkläre auf Norwegisch, was sie bedeuten, gib ein eigenes Beispiel und nenne – wenn es eins gibt – das deutsche Gegenstück.',
       ['uttrykket betyr at', 'for eksempel', 'på tysk sier man', 'ordtaket'],
       'Uttrykket «Det er ingen ko på isen» betyr at alt er i orden. For eksempel: Vi har god tid, det er ingen ko på isen. På tysk sier man «Alles im grünen Bereich». «Det koster skjorta» betyr at noe er veldig dyrt. Ordtaket «Borte bra, men hjemme best» betyr at det er fint å reise, men best å komme hjem. På tysk sier man «Daheim ist es am schönsten».',
       ['Korrekte Erklärungen.', 'Passende Beispiele.'])
L.speak('Snakk om sola! Vi snakket akkurat om deg.', 'Wenn man vom Teufel spricht! Wir haben gerade über dich gesprochen.')
L.save()
