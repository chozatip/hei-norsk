import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Füllwörter und Diskursmarker ----------------
L = Lesson('B2-M12-L01', 'Altså, liksom, sånn: wie Norweger wirklich reden',
           ['Füllwörter und Diskursmarker der gesprochenen Sprache verstehen', 'Die Funktion von altså, liksom, sånn, ass, ikke sant erkennen', 'Füllwörter sparsam und natürlich einsetzen'], 'B2-M11-L03')
L.rule('B2-fyllord', 'Füllwörter und Diskursmarker',
       ['altså: 1. also, das heißt (Erklärung): Vi møtes klokka sju, altså om en time. 2. am Satzende (ugs. «ass») zur Verstärkung: Det var kaldt, altså! / Det var kaldt ass!',
        'liksom: 1. gleichsam, irgendwie (Abschwächung): Han var liksom litt rar. 2. Jugendsprache: Füllwort wie «halt», «so»: Hun bare, liksom, gikk.',
        'sånn: so, solch (Hinweis, Unschärfe): Det koster sånn hundre kroner. (so ungefähr) – Sånn er det bare.',
        'ikke sant? = nicht wahr? (Bestätigung): Du kommer i morgen, ikke sant? – Als Antwort: Ikke sant! = Genau!',
        'Andere: altså … – vel … – nei, men … (Überraschung) – ja vel (na gut) – akkurat (genau) – herregud (Mensch!, ugs.).',
        'Im Schriftlichen (außer Chat) lässt man Füllwörter weg. Zu viele wirken unsicher oder sehr jugendlich.'],
       table=(['Wort', 'Funktion', 'Beispiel'], [['altså', 'Erklärung / Verstärkung', 'Det var dyrt, altså!'], ['liksom', 'Abschwächung / Füllwort', 'Det var liksom ikke så farlig.'], ['sånn', 'ungefähr', 'sånn ti minutter'], ['ikke sant', 'Bestätigung', 'Du er fra Bergen, ikke sant?'], ['ja vel', 'Akzeptanz', 'Ja vel, da gjør vi det.'], ['akkurat', 'Zustimmung', '– Han var sen. – Akkurat.']]),
       ex=[('Det var en lang dag, altså.', 'Das war ein langer Tag, echt.'),
           ('Vi var der sånn halv åtte.', 'Wir waren so gegen halb acht da.'),
           ('Du har vært i Tromsø, ikke sant?', 'Du warst in Tromsø, nicht wahr?')],
       mistakes=[('Med vennlig hilsen, liksom, Anna (formelle E-Mail)', 'Med vennlig hilsen, Anna', 'Keine Füllwörter in formellen Texten.'), ('Ikke sant? (als Antwort auf eine Frage nach Informationen)', 'Ja. / Nei.', 'ikke sant bestätigt, beantwortet keine Frage.')])
L.word('altså', 'also; echt (ugs.)', 'adv', 'Det var morsomt, altså!', 'Das war echt lustig!')
L.word('liksom', 'irgendwie, sozusagen; halt (ugs.)', 'adv', 'Det var liksom ikke min greie.', 'Das war irgendwie nicht mein Ding.')
L.word('sånn', 'so, ungefähr', 'adv', 'Det tar sånn en time.', 'Es dauert so ungefähr eine Stunde.')
L.word('akkurat', 'genau', 'adv', '– Vi må gå nå. – Akkurat.', '– Wir müssen jetzt gehen. – Genau.')
L.phrase('ikke sant', 'nicht wahr; genau!', 'Det var en fin film, ikke sant?', 'Das war ein schöner Film, oder?')
L.phrase('ja vel', 'na gut, ach so', 'Ja vel, da tar vi bussen.', 'Na gut, dann nehmen wir den Bus.')
L.phrase('nei, men', 'ach, na so was', 'Nei, men hei! Lenge siden!', 'Ach, hallo! Lange nicht gesehen!')
L.phrase('greie', 'Ding, Sache (ugs.)', 'Golf er ikke min greie.', 'Golf ist nicht mein Ding.')
L.verb('nøle', 'zögern', 'nøler', 'nølte', 'har nølt', 'Hun nølte litt før hun svarte.', 'Sie zögerte etwas, bevor sie antwortete.')
L.noun('fyllord', 'n', 'Füllwort', 'fyllordet', 'fyllord', 'fyllordene', 'Han bruker mange fyllord.', 'Er benutzt viele Füllwörter.')
L.examples([('Nei, men hei! Er du her?', 'Ach, hallo! Bist du hier?'),
            ('Hun var liksom litt sur hele kvelden.', 'Sie war irgendwie den ganzen Abend etwas schlecht gelaunt.'),
            ('Det koster sånn tre hundre kroner.', 'Es kostet so ungefähr dreihundert Kronen.'),
            ('Vi drar i morgen, altså fredag.', 'Wir fahren morgen, also Freitag.'),
            ('– Bussen er alltid sen! – Ikke sant!', '– Der Bus ist immer spät! – Genau!')])
L.dialog('På bussen', 'Zwei Freundinnen erzählen von einer Party.', ('Ida', 'Malin'), [
    ('A', 'Nei, men hei! Hvordan var festen i går?', 'Ach, hallo! Wie war die Party gestern?'),
    ('B', 'Den var helt sånn … rar, altså.', 'Die war total so … seltsam, echt.'),
    ('A', 'Hva mener du?', 'Was meinst du?'),
    ('B', 'Det var liksom ingen musikk, og alle satt bare med mobilen.', 'Es gab irgendwie keine Musik, und alle saßen nur mit dem Handy da.'),
    ('A', 'Ikke sant, sånn er det på alle fester nå.', 'Genau, so ist es jetzt auf allen Partys.'),
    ('B', 'Akkurat. Neste gang har vi mobilforbud.', 'Genau. Nächstes Mal gibt es Handyverbot.'),
    ('A', 'Ja vel! Da kommer jeg.', 'Na gut! Dann komme ich.')])
L.cw('Det var kaldt, ___!', 'Das war echt kalt!', ['altså', 'liksom', 'sånn'], 'altså', 'B2-fyllord')
L.cw('Det koster ___ hundre kroner.', 'Es kostet so ungefähr hundert Kronen.', ['sånn', 'altså', 'akkurat'], 'sånn', 'B2-fyllord')
L.cw('Du kommer fra Bergen, ___?', 'Du kommst aus Bergen, nicht wahr?', ['ikke sant', 'ja vel', 'akkurat'], 'ikke sant', 'B2-fyllord')
L.cw('Han var ___ litt rar.', 'Er war irgendwie etwas seltsam.', ['liksom', 'altså', 'ikke sant'], 'liksom', 'B2-fyllord')
L.cw('___, da tar vi bussen.', 'Na gut, dann nehmen wir den Bus.', ['Ja vel', 'Ikke sant', 'Sånn'], 'Ja vel', 'B2-fyllord')
L.cw('Golf er ikke min ___.', 'Golf ist nicht mein Ding.', ['greie', 'grei', 'greit'], 'greie', 'B2-fyllord')
L.cont('Bussen er alltid forsinket!', 'Der Bus hat immer Verspätung!', ['Ikke sant!', 'Ja vel?', 'Sånn ti.'], 'Ikke sant!', rule='B2-fyllord')
L.cont('Vi må dessverre ta toget i stedet.', 'Wir müssen leider stattdessen den Zug nehmen.', ['Ja vel, det går fint.', 'Ikke sant?', 'Altså?'], 'Ja vel, det går fint.', rule='B2-fyllord')
L.pick('Wo passt «liksom» am wenigsten?', ['In einer Bewerbung', 'Im Gespräch mit Freunden', 'In einer SMS'], 'In einer Bewerbung', prompt='Register', rule='B2-fyllord')
L.pick('Was bedeutet «Vi drar i morgen, altså fredag»?', ['Wir fahren morgen, das heißt Freitag.', 'Wir fahren morgen, also echt Freitag!', 'Wir fahren morgen oder Freitag.'], 'Wir fahren morgen, das heißt Freitag.', prompt='Funktion', rule='B2-fyllord')
L.fix('Kjære kunde, vi har liksom mottatt klagen din, altså.', 'Kjære kunde, vi har mottatt klagen din.', 'style', 'Formell: ohne Füllwörter.', 'B2-fyllord')
L.fix('– Hvor gammel er du? – Ikke sant.', '– Hvor gammel er du? – Jeg er tretti.', 'meaning', 'ikke sant beantwortet keine Frage.', 'B2-fyllord')
L.tno('Das war irgendwie nicht mein Ding.', ['Det var liksom ikke min greie.'], 'B2-fyllord')
L.tno('Es dauert so ungefähr eine Stunde.', ['Det tar sånn en time.', 'Det tar sånn cirka en time.'], 'B2-fyllord')
L.tno('Ach, hallo! Lange nicht gesehen!', ['Nei, men hei! Lenge siden!'], 'B2-fyllord')
L.tde('Hun var liksom litt sur hele kvelden.', ['Sie war irgendwie den ganzen Abend etwas schlecht gelaunt.', 'Sie war irgendwie den ganzen Abend etwas sauer.'], 'B2-fyllord')
L.word_in('zögern', 'nøle', None, 'B2-fyllord')
L.word_in('Füllwort', 'fyllord', None, 'B2-fyllord')
L.word_in('genau (Zustimmung)', ['akkurat', 'ikke sant', 'nettopp'], None, 'B2-fyllord')
L.listen('Wie war die Party?', 'Den var helt sånn … rar, altså.', ['Seltsam', 'Toll', 'Langweilig und laut'], 'Seltsam')
L.listen('Was machten alle auf der Party?', 'Det var liksom ingen musikk, og alle satt bare med mobilen.', ['Sie saßen mit dem Handy da.', 'Sie tanzten.', 'Sie sangen.'], 'Sie saßen mit dem Handy da.')
L.dict('Det var en lang dag, altså.', 'Das war ein langer Tag, echt.')
L.dict('Du har vært i Tromsø, ikke sant?', 'Du warst in Tromsø, nicht wahr?')
L.dbuild('Schreibe einen kurzen, lockeren Dialog (8–10 Zeilen) zwischen zwei Freunden über ein Konzert, einen Film oder ein Spiel. Benutze mindestens fünf verschiedene Füllwörter und Diskursmarker natürlich.',
         ['altså', 'liksom', 'sånn', 'ikke sant', 'ja vel', 'akkurat', 'nei, men'],
         'A: Nei, men hei! Var du på konserten i går? B: Ja! Den var helt rå, altså. A: Hvor lenge spilte de? B: Sånn to timer, tror jeg. A: Og lyden? Den er liksom alltid dårlig i den hallen. B: Ikke sant! Men i går var den faktisk bra. A: Ja vel? Da må jeg kanskje gå neste gang. B: Akkurat. De kommer tilbake i mars.',
         ['Fünf Füllwörter natürlich eingesetzt.', 'Lockerer Ton.'])
L.speak('Nei, men hei! Det var en fin fest, ikke sant?', 'Ach, hallo! Das war eine schöne Party, oder?')
L.save()

# ---------------- L02 Jugendsprache und Slang ----------------
L = Lesson('B2-M12-L02', 'Digg, sykt, chille: Jugendsprache',
           ['Gängige Slangwörter der norwegischen Jugendsprache verstehen', 'Englische Einflüsse und ihre Anpassung erkennen', 'Einschätzen, wann Slang passt und wann nicht'], 'B2-M12-L01')
L.rule('B2-slang', 'Slang und Jugendsprache',
       ['Positiv: digg (lecker, toll), kult (cool), rå (krass gut), fett (geil, ugs.), nice (gesprochen wie im Englischen), sykt bra (krass gut).',
        'Verstärker: sykt (wörtl. krank) = extrem: sykt kaldt, sykt morsomt. – kjempe- (Kinder und Erwachsene): kjempegøy. – mega-: megakult.',
        'Verben: chille (chillen), digge (mögen, feiern: Jeg digger den sangen), kødde (veräppeln: Du kødder!), stresse (Stress machen), henge (abhängen: Vi henger hos Ola).',
        'Englische Wörter werden norwegisch gebeugt: chiller, chillet, har chillet – en crush, crushen – å date, datet.',
        'Register: Slang ist für Freunde, SMS und soziale Medien. In der Arbeit, bei Behörden oder mit älteren Unbekannten wirkt er unpassend.',
        'Slang ändert sich schnell. Was heute «sykt» ist, klingt in zehn Jahren vielleicht altmodisch.'],
       table=(['Slang', 'Standard', 'Deutsch'], [['digg', 'god, deilig', 'lecker, toll'], ['rå', 'veldig bra', 'krass gut'], ['sykt', 'veldig', 'extrem'], ['chille', 'slappe av', 'chillen'], ['kødde', 'tulle, spøke', 'veräppeln'], ['henge', 'være sammen', 'abhängen']]),
       ex=[('Den burgeren var sykt digg!', 'Der Burger war mega lecker!'),
           ('Vi bare chillet hjemme i helgen.', 'Wir haben am Wochenende nur zu Hause gechillt.'),
           ('Kødder du? Har du vunnet?', 'Veräppelst du mich? Hast du gewonnen?')],
       mistakes=[('Søknaden min: Jeg er en sykt rå medarbeider.', 'Søknaden min: Jeg er en svært dyktig medarbeider.', 'In der Bewerbung kein Slang.'), ('Vi chilla i går. (schriftlich, Standard)', 'Vi slappet av i går.', 'Standard: slappe av.')])
L.adj('digg', 'lecker, toll (ugs.)', 'digg', 'digge', 'Pizzaen var digg!', 'Die Pizza war lecker!')
L.adj('kul', 'cool', 'kult', 'kule', 'For en kul jakke!', 'Was für eine coole Jacke!')
L.adj('rå', 'krass gut (ugs.); roh', 'rått', 'rå', 'Konserten var rå!', 'Das Konzert war krass!')
L.word('sykt', 'extrem, krass (ugs.)', 'adv', 'Det var sykt morsomt.', 'Es war extrem lustig.')
L.verb('chille', 'chillen', 'chiller', 'chillet', 'har chillet', 'Vi chiller på stranda.', 'Wir chillen am Strand.')
L.verb('digge', 'mögen, feiern (ugs.)', 'digger', 'digget', 'har digget', 'Jeg digger den sangen.', 'Ich feiere das Lied.')
L.verb('kødde', 'veräppeln (ugs.)', 'kødder', 'køddet', 'har køddet', 'Slutt å kødde!', 'Hör auf, mich zu veräppeln!')
L.verb('henge', 'abhängen (ugs.)', 'henger', 'hang', 'har hengt', 'Vi henger hos Sara i kveld.', 'Wir hängen heute Abend bei Sara ab.')
L.verb('slappe av', 'sich entspannen', 'slapper av', 'slappet av', 'har slappet av', 'Jeg vil bare slappe av.', 'Ich will mich nur entspannen.')
L.noun('slang', 'm', 'Slang', 'slangen', 'slanger', 'slangene', 'Ungdomsslangen endrer seg raskt.', 'Die Jugendsprache ändert sich schnell.')
L.examples([('Den nye serien er helt rå!', 'Die neue Serie ist total krass!'),
            ('Jeg digger at du alltid er så positiv.', 'Ich finde es super, dass du immer so positiv bist.'),
            ('Vi henger på kjøpesenteret etter skolen.', 'Wir hängen nach der Schule im Einkaufszentrum ab.'),
            ('Ikke stress, vi rekker det.', 'Stress nicht, wir schaffen das.'),
            ('Det var sykt kaldt på fjellet.', 'Es war extrem kalt auf dem Berg.')])
L.reading('Ungdomsspråk – forfall eller fornyelse?', [('Mange voksne klager over at ungdom «ødelegger språket».', 'Viele Erwachsene klagen, dass die Jugend «die Sprache kaputt macht».'),
                                                     ('Ord som «sykt», «digg» og «chille» høres ut som forfall for noen.', 'Wörter wie «sykt», «digg» und «chille» klingen für manche nach Verfall.'),
                                                     ('Språkforskere er uenige. De mener at ungdomsspråk alltid har fornyet språket.', 'Sprachforscher sind anderer Meinung. Sie meinen, dass Jugendsprache die Sprache schon immer erneuert hat.'),
                                                     ('Ordet «kul» var for eksempel slang på 1960-tallet, men i dag bruker til og med besteforeldre det.', 'Das Wort «kul» war zum Beispiel in den 1960er Jahren Slang, aber heute benutzen es sogar Großeltern.'),
                                                     ('Dessuten kan de fleste unge veksle mellom slang og standardspråk når det trengs.', 'Außerdem können die meisten Jugendlichen zwischen Slang und Standardsprache wechseln, wenn es nötig ist.')],
          [('Was meinen viele Erwachsene?', ['Die Jugend macht die Sprache kaputt.', 'Jugendsprache ist schön.', 'Slang ist neu.'], 'Die Jugend macht die Sprache kaputt.'),
           ('Was sagen Sprachforscher?', ['Jugendsprache erneuert die Sprache.', 'Slang ist gefährlich.', 'Man sollte Slang verbieten.'], 'Jugendsprache erneuert die Sprache.'),
           ('Welches Wort war in den 1960ern Slang?', ['kul', 'sykt', 'digg'], 'kul')])
L.cw('Den burgeren var sykt ___!', 'Der Burger war mega lecker!', ['digg', 'diggen', 'digget'], 'digg', 'B2-slang')
L.cw('Vi bare ___ hjemme i helgen.', 'Wir haben am Wochenende nur gechillt.', ['chillet', 'chilla seg', 'chille'], 'chillet', 'B2-slang')
L.cw('___ du? Har du vunnet?', 'Veräppelst du mich? Hast du gewonnen?', ['Kødder', 'Chiller', 'Digger'], 'Kødder', 'B2-slang')
L.cw('Jeg ___ den sangen.', 'Ich feiere das Lied.', ['digger', 'digg', 'diggs'], 'digger', 'B2-slang')
L.cw('Vi ___ hos Sara i kveld.', 'Wir hängen heute Abend bei Sara ab.', ['henger', 'hengte', 'hang seg'], 'henger', 'B2-slang')
L.cw('For en ___ jakke!', 'Was für eine coole Jacke!', ['kul', 'kult', 'kule'], 'kul', 'B2-slang')
L.pick('Wo ist «sykt bra» unpassend?', ['In einem Arbeitszeugnis', 'In einer SMS an einen Freund', 'Auf Instagram'], 'In einem Arbeitszeugnis', prompt='Register', rule='B2-slang')
L.pick('Was ist die Standardform von «chille»?', ['slappe av', 'stresse', 'henge'], 'slappe av', prompt='Standard', rule='B2-slang')
L.fix('Kjære rektor, festen var sykt rå. (Brief an den Schulleiter)', ['Kjære rektor, festen var svært vellykket.', 'Kjære rektor, festen var veldig vellykket.'], 'style', 'Formell: kein Slang.', 'B2-slang')
L.fix('Vi har chilla hele dagen. (Standard)', ['Vi har slappet av hele dagen.', 'Vi har chillet hele dagen.'], 'form', 'Standard-Partizip: chillet / slappet av.', 'B2-slang')
L.fix('Den filmen var sykt bra film.', 'Den filmen var sykt bra.', 'extra', 'Doppeltes Substantiv.', 'B2-slang')
L.tno('Wir chillen am Strand.', ['Vi chiller på stranda.', 'Vi chiller på stranden.'], 'B2-slang')
L.tno('Das Konzert war krass!', ['Konserten var rå!', 'Konserten var sykt bra!'], 'B2-slang')
L.tno('Ich will mich nur entspannen.', ['Jeg vil bare slappe av.'], 'B2-slang')
L.tde('Ordet «kul» var slang på 1960-tallet, men i dag bruker til og med besteforeldre det.', ['Das Wort «kul» war in den 1960er Jahren Slang, aber heute benutzen es sogar Großeltern.'], 'B2-slang')
L.word_in('lecker (ugs.)', 'digg', None, 'B2-slang')
L.word_in('veräppeln', 'kødde', None, 'B2-slang')
L.word_in('sich entspannen', 'slappe av', None, 'B2-slang')
L.listen('Worüber klagen viele Erwachsene?', 'Mange voksne klager over at ungdom ødelegger språket.', ['Die Jugend macht die Sprache kaputt.', 'Die Jugend liest zu wenig.', 'Die Jugend ist zu laut.'], 'Die Jugend macht die Sprache kaputt.')
L.listen('Was können die meisten Jugendlichen?', 'De fleste unge kan veksle mellom slang og standardspråk.', ['Zwischen Slang und Standard wechseln', 'Nur Slang sprechen', 'Kein Englisch'], 'Zwischen Slang und Standard wechseln')
L.dict('Den burgeren var sykt digg!', 'Der Burger war mega lecker!')
L.dict('Vi bare chillet hjemme i helgen.', 'Wir haben am Wochenende nur zu Hause gechillt.')
L.open('Schreibe eine kurze Nachricht an einen Freund über dein Wochenende (4–5 Sätze, mit Slang). Schreibe dann dieselbe Information als kurze, neutrale E-Mail an eine Kollegin (4–5 Sätze, ohne Slang).',
       ['digg', 'sykt', 'chille', 'henge', 'slappe av', 'veldig'],
       'SMS: Helgen var sykt nice! Vi hang hos Kristian på lørdag og lagde digg taco. Søndag bare chillet jeg på sofaen. Du må bli med neste gang! – E-post: Hei Marit! Helgen var veldig fin. På lørdag var jeg hos noen venner og spiste taco. Søndag slappet jeg av hjemme. Håper du også hadde en god helg!',
       ['Zwei klar unterschiedliche Register.', 'Slang korrekt gebeugt.'])
L.speak('Det var sykt digg, og etterpå chillet vi på stranda.', 'Es war mega lecker, und danach chillten wir am Strand.')
L.save()

# ---------------- L03 Reduktionen und Chat-Sprache ----------------
L = Lesson('B2-M12-L03', 'Har\'kke tid, mvh: gesprochene Kurzformen und Chat',
           ['Typische Verkürzungen der gesprochenen Sprache verstehen', 'Gängige Abkürzungen in Chat und E-Mail kennen', 'Zwischen Chat-Stil und Standard bewusst wechseln'], 'B2-M12-L02')
L.rule('B2-muntlig-reduksjon', 'Reduktionen und Abkürzungen',
       ['Gesprochen wird «ikke» nach Verben oft zu \'kke: Jeg har\'kke tid. – Det er\'kke sant. – Vi kan\'kke komme.',
        'Pronomen verkürzt: hun → a (Jeg så\'a i går), han → n (Har du sett\'n?), det → d\'.',
        'Weitere Reduktionen: jeg → je/æ (Dialekt), meg/deg → mæ/dæ (Dialekt), hva → hæ (Wie bitte?), ikke noe → ikkeno.',
        'Chat-Abkürzungen: mvh = med vennlig hilsen; iaf = i hvert fall (jedenfalls); btw = übrigens; d = det; e = er; morra = i morgen; haha/hehe = Lachen.',
        'Häufig auch: åssen (hvordan), åffer (hvorfor), ka (hva, westnorwegisch).',
        'Im Schriftlichen außer Chat schreibt man immer die vollen Formen. «mvh» ist in E-Mails akzeptiert, aber in sehr formellen Briefen schreibt man aus: Med vennlig hilsen.'],
       table=(['gesprochen / Chat', 'Standard', 'Deutsch'], [['har\'kke', 'har ikke', 'habe nicht'], ['så\'a', 'så henne', 'sah sie'], ['hæ?', 'hva?', 'was? / wie bitte?'], ['åssen', 'hvordan', 'wie'], ['mvh', 'med vennlig hilsen', 'mit freundlichen Grüßen'], ['iaf', 'i hvert fall', 'jedenfalls']]),
       ex=[('– Kommer du? – Nei, har\'kke tid.', '– Kommst du? – Nein, hab keine Zeit.'),
           ('Åssen går det?', 'Wie geht\'s?'),
           ('Takk for møtet. Mvh Per', 'Danke für die Besprechung. MfG Per')],
       mistakes=[('Søknad: Jeg har\'kke erfaring med Excel, men lærer fort.', 'Søknad: Jeg har ikke erfaring med Excel, men lærer fort.', 'Schriftlich: volle Form.'), ('Hæ? (zum Chef in einer Besprechung)', 'Unnskyld, hva sa du?', 'Höflich nachfragen.')])
L.word('åssen', 'wie (ugs.)', 'adv', 'Åssen gikk eksamen?', 'Wie lief die Prüfung?')
L.word('åffer', 'warum (ugs.)', 'adv', 'Åffer kom du ikke?', 'Warum bist du nicht gekommen?')
L.word('i hvert fall', 'jedenfalls, zumindest', 'adv', 'Jeg kommer i hvert fall i morgen.', 'Ich komme jedenfalls morgen.')
L.word('forresten', 'übrigens', 'adv', 'Forresten, har du sett Ola?', 'Übrigens, hast du Ola gesehen?')
L.phrase('hæ?', 'was? wie bitte? (ugs.)', 'Hæ? Hva sa du?', 'Hä? Was hast du gesagt?')
L.phrase('mvh', 'MfG (med vennlig hilsen)', 'Takk for svar. Mvh Kari', 'Danke für die Antwort. MfG Kari')
L.phrase('unnskyld, hva sa du?', 'Entschuldigung, was hast du gesagt?', 'Unnskyld, hva sa du? Jeg hørte det ikke.', 'Entschuldigung, was hast du gesagt? Ich habe es nicht gehört.')
L.noun('forkortelse', 'm', 'Abkürzung', 'forkortelsen', 'forkortelser', 'forkortelsene', 'Hva betyr denne forkortelsen?', 'Was bedeutet diese Abkürzung?')
L.noun('melding', 'm', 'Nachricht', 'meldingen', 'meldinger', 'meldingene', 'Jeg sendte deg en melding.', 'Ich habe dir eine Nachricht geschickt.')
L.verb('forkorte', 'abkürzen', 'forkorter', 'forkortet', 'har forkortet', 'Mange forkorter ord i chat.', 'Viele kürzen Wörter im Chat ab.')
L.examples([('Har\'kke peiling.', 'Hab keine Ahnung.'),
            ('Så du\'n på festen?', 'Hast du ihn auf der Party gesehen?'),
            ('Åffer svarer du ikke på meldingene mine?', 'Warum antwortest du nicht auf meine Nachrichten?'),
            ('Btw, jeg kommer litt sent iaf.', 'Übrigens, ich komme jedenfalls etwas später.'),
            ('Forresten, takk for sist!', 'Übrigens, danke für das letzte Treffen!')])
L.dialog('Chat mellom venner', 'Zwei Freunde schreiben sich Nachrichten.', ('Emil', 'Sofie'), [
    ('A', 'hei! åssen går d?', 'Hey! Wie geht\'s?'),
    ('B', 'bra! har\'kke sett deg på lenge', 'Gut! Hab dich lange nicht gesehen.'),
    ('A', 'ikke sant. vil du ta en kaffe i morra?', 'Genau. Willst du morgen einen Kaffee trinken?'),
    ('B', 'kan\'kke i morra, men lørdag iaf', 'Morgen kann ich nicht, aber jedenfalls Samstag.'),
    ('A', 'nice! btw, har du sett ole? han svarer\'kke', 'Super! Übrigens, hast du Ole gesehen? Er antwortet nicht.'),
    ('B', 'hæ, vet du ikke? han er i thailand haha', 'Hä, weißt du das nicht? Er ist in Thailand, haha.')])
L.cw('Nei, jeg har\'___ tid.', 'Nein, ich habe keine Zeit.', ['kke', 'ke', 'ikk'], 'kke', 'B2-muntlig-reduksjon')
L.cw('___ går det? (ugs.)', 'Wie geht\'s?', ['Åssen', 'Åffer', 'Hæ'], 'Åssen', 'B2-muntlig-reduksjon')
L.cw('Takk for svar. ___ Kari', 'Danke für die Antwort. MfG Kari', ['Mvh', 'Btw', 'Iaf'], 'Mvh', 'B2-muntlig-reduksjon')
L.cw('Jeg kommer i hvert ___ i morgen.', 'Ich komme jedenfalls morgen.', ['fall', 'fal', 'falle'], 'fall', 'B2-muntlig-reduksjon')
L.cw('___, har du sett Ola?', 'Übrigens, hast du Ola gesehen?', ['Forresten', 'Forrest', 'Foran'], 'Forresten', 'B2-muntlig-reduksjon')
L.cw('Hva betyr denne ___?', 'Was bedeutet diese Abkürzung?', ['forkortelsen', 'forkortingen', 'forkortet'], 'forkortelsen', 'B2-muntlig-reduksjon')
L.mq('har\'kke peiling', ['Jeg har ikke peiling.', 'Jeg har ingen peiling.'], 'Schreibe in Standardsprache.', 'Standard', 'B2-muntlig-reduksjon')
L.mq('åffer kom du\'kke?', ['Hvorfor kom du ikke?'], 'Schreibe in Standardsprache.', 'Standard', 'B2-muntlig-reduksjon')
L.mq('så du\'a i går?', ['Så du henne i går?'], 'Schreibe in Standardsprache.', 'Standard', 'B2-muntlig-reduksjon')
L.fix('Hei Per! Jeg kan\'kke komme på møtet. Mvh Anna (E-Mail an den Chef)', 'Hei Per! Jeg kan ikke komme på møtet. Mvh Anna', 'style', 'Schriftlich: volle Form.', 'B2-muntlig-reduksjon')
L.fix('Hæ? Kan du gjenta det, herr direktør?', 'Unnskyld, kan du gjenta det?', 'style', 'Höflich nachfragen.', 'B2-muntlig-reduksjon')
L.fix('Åssen søker man om bostøtte? (Brief an die Gemeinde)', 'Hvordan søker man om bostøtte?', 'style', 'Standard: hvordan.', 'B2-muntlig-reduksjon')
L.tno('Hab keine Ahnung. (Standard)', ['Jeg har ikke peiling.', 'Jeg har ingen peiling.', 'Jeg aner ikke.'], 'B2-muntlig-reduksjon')
L.tno('Übrigens, danke für das letzte Treffen!', ['Forresten, takk for sist!'], 'B2-muntlig-reduksjon')
L.tno('Entschuldigung, was hast du gesagt?', ['Unnskyld, hva sa du?'], 'B2-muntlig-reduksjon')
L.tde('Btw, jeg kommer litt sent iaf.', ['Übrigens, ich komme jedenfalls etwas später.', 'Übrigens komme ich jedenfalls etwas später.'], 'B2-muntlig-reduksjon')
L.word_in('übrigens', ['forresten', 'btw'], None, 'B2-muntlig-reduksjon')
L.word_in('jedenfalls', 'i hvert fall', None, 'B2-muntlig-reduksjon')
L.word_in('Abkürzung', 'forkortelse', None, 'B2-muntlig-reduksjon')
L.listen('Wann kann Sofie sich treffen?', 'Jeg kan ikke i morgen, men lørdag i hvert fall.', ['Am Samstag', 'Morgen', 'Gar nicht'], 'Am Samstag')
L.listen('Wo ist Ole?', 'Han er i Thailand.', ['In Thailand', 'In Tromsø', 'Zu Hause'], 'In Thailand')
L.dict('Jeg har ikke tid i morgen, men lørdag i hvert fall.', 'Ich habe morgen keine Zeit, aber jedenfalls Samstag.')
L.dict('Forresten, takk for sist!', 'Übrigens, danke für das letzte Treffen!')
L.message('Übersetze diesen Chat in eine kurze, höfliche Standard-E-Mail an eine Kollegin (50–70 Wörter): «hei! kan\'kke komme på møtet i morra, er syk :( åssen blir d med presentasjonen? btw har\'kke fått tallene fra per. mvh tom»',
          ['kan ikke', 'hvordan', 'forresten', 'har ikke', 'Med vennlig hilsen'],
          'Hei Lise! Jeg kan dessverre ikke komme på møtet i morgen fordi jeg er syk. Hvordan gjør vi det med presentasjonen? Kan du eventuelt ta den alene, eller skal vi utsette den? Forresten har jeg ikke fått tallene fra Per ennå, så de mangler fortsatt. Jeg håper å være tilbake på torsdag. Med vennlig hilsen Tom',
          ['Alle Kurzformen aufgelöst.', 'Höflicher Ton.', 'Vollständig.'], minWords=50)
L.speak('Jeg har ikke tid i dag, men forresten, hvordan går det?', 'Ich habe heute keine Zeit, aber übrigens, wie geht es dir?')
L.save()
