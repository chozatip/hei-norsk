import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Umgangssprache, Füllwörter ----------------
L = Lesson('B1-M25-L01', 'Liksom, altså, sånn: Umgangssprache',
           ['Typische Füllwörter der gesprochenen Sprache erkennen', 'Umgangssprachliche Kurzformen verstehen', 'Zwischen geschriebener und gesprochener Sprache unterscheiden'], 'B1-M24-L03')
L.rule('B1-muntlig', 'Gesprochenes Norwegisch',
       ['Füllwörter: liksom (irgendwie, sozusagen), altså (also), sånn (so), ass (= altså, Oslo-Jugend), egentlig, på en måte, typ (so etwa, jugendlich).',
        '«sånn» ersetzt oft «slik»: Sånn er det. – en sånn bil (so ein Auto). – sånn ca. (so ungefähr).',
        'Kurzformen beim Sprechen: ikke → «ikke/ikkje/’kke», hva er det → «hæ ’re», det er → «de’ e», jeg har → «jeg ha», har du → «ha’ru».',
        'In vielen Dialekten: ikke → ikkje, jeg → eg/æ/je, hva → ka/kva, hvordan → koss/korleis.',
        'Bestätigungsfragen am Satzende: …, ikke sant? / …, eller? / …, da?',
        'Diese Wörter benutzt man NUR gesprochen oder in Chats, nicht in formellen Texten.'],
       table=(['Gesprochen', 'Geschrieben/Standard', 'Deutsch'], [['liksom', '(ohne)', 'irgendwie, so'], ['sånn', 'slik', 'so'], ['typ', 'omtrent / for eksempel', 'so etwa'], ['ass', 'altså', 'echt, also'], ['ka / kva', 'hva', 'was'], ['eg / æ', 'jeg', 'ich']]),
       ex=[('Det var liksom ikke så morsomt.', 'Es war irgendwie nicht so lustig.'), ('Vi kommer sånn ca. klokka åtte.', 'Wir kommen so ungefähr um acht.'), ('Det var kjempebra, ass!', 'Das war echt super!')],
       mistakes=[('(Bewerbung) Jeg er liksom flink med tall.', 'Jeg er flink med tall.', 'Füllwörter nicht in formellen Texten.'), ('en slik bil (im Gespräch steif)', 'en sånn bil', 'Gesprochen: sånn.'), ('Ka heiter du? (im Bokmål-Text)', 'Hva heter du?', 'Dialekt verstehen, Bokmål schreiben.')])
L.word('liksom', 'irgendwie, sozusagen', 'adv', 'Hun var liksom litt sur.', 'Sie war irgendwie ein bisschen schlecht gelaunt.')
L.word('sånn', 'so, solch', 'adv', 'Sånn er det bare.', 'So ist es eben.')
L.word('typ', 'so etwa, quasi (jugendlich)', 'adv', 'Det tok typ to timer.', 'Es dauerte so etwa zwei Stunden.')
L.word('ass', 'echt, also (jugendlich, Oslo)', 'adv', 'Den filmen var bra, ass.', 'Der Film war echt gut.')
L.phrase('sånn ca.', 'so ungefähr', 'Det koster sånn ca. hundre kroner.', 'Es kostet so ungefähr hundert Kronen.')
L.phrase('på en måte', 'irgendwie, in gewisser Weise', 'Det er på en måte forståelig.', 'Das ist irgendwie verständlich.')
L.phrase('eller?', 'oder? (Bestätigungsfrage)', 'Du kommer i kveld, eller?', 'Du kommst heute Abend, oder?')
L.word('ikkje', 'nicht (Nynorsk/Westnorwegen)', 'adv', 'Eg veit ikkje.', 'Ich weiß nicht.')
L.word('kva', 'was (Nynorsk/Dialekt)', 'pron', 'Kva gjer du?', 'Was machst du?')
L.word('eg', 'ich (Nynorsk/Dialekt)', 'pron', 'Eg kjem frå Bergen.', 'Ich komme aus Bergen.')
L.examples([('Jeg var liksom helt ferdig etter turen.', 'Ich war nach der Tour irgendwie völlig fertig.'), ('Har du sett en sånn jakke før?', 'Hast du so eine Jacke schon mal gesehen?'),
            ('Det var typ hundre folk der.', 'Da waren so etwa hundert Leute.'), ('Eg veit ikkje kva eg skal gjere.', 'Ich weiß nicht, was ich machen soll.'), ('Vi ses i morgen, eller?', 'Wir sehen uns morgen, oder?')])
L.dialog('På bussen', 'Zwei Jugendliche unterhalten sich.', ('Emma', 'Sofie'), [
    ('A', 'Har du sett den nye serien på NRK?', 'Hast du die neue Serie auf NRK gesehen?'),
    ('B', 'Ja, den var liksom helt sjukt bra, ass!', 'Ja, die war irgendwie total krass gut, echt!'),
    ('A', 'Ikke sant? Jeg så typ fem episoder i går.', 'Nicht wahr? Ich habe gestern so etwa fünf Folgen gesehen.'),
    ('B', 'Fem? Sånn på én kveld?', 'Fünf? So an einem Abend?'),
    ('A', 'Ja, altså, jeg hadde ikke noe lekser, så …', 'Ja, also, ich hatte keine Hausaufgaben, also …'),
    ('B', 'Du er så heldig. Vi ses på trening i kveld, eller?', 'Du hast so ein Glück. Wir sehen uns heute Abend beim Training, oder?')])
L.cw('Det tok ___ to timer.', 'Es dauerte so etwa zwei Stunden.', ['typ', 'type', 'typisk'], 'typ', 'B1-muntlig')
L.cw('Vi kommer ___ ca. klokka åtte.', 'Wir kommen so ungefähr um acht.', ['sånn', 'slik at', 'som'], 'sånn', 'B1-muntlig')
L.cw('Du kommer i kveld, ___?', 'Du kommst heute Abend, oder?', ['eller', 'ikke', 'da sant'], 'eller', 'B1-muntlig')
L.cw('Har du sett en ___ bil før?', 'Hast du so ein Auto schon mal gesehen?', ['sånn', 'sånt', 'sånne'], 'sånn', 'B1-muntlig')
L.pick('Was bedeutet «Eg veit ikkje»?', ['Ich weiß nicht.', 'Ich will nicht.', 'Ich gehe nicht.'], 'Ich weiß nicht.', prompt='Dialekt', rule='B1-muntlig')
L.pick('Was bedeutet «Kva gjer du?»', ['Was machst du?', 'Wann kommst du?', 'Wie geht es dir?'], 'Was machst du?', prompt='Dialekt', rule='B1-muntlig')
L.pick('Wo passt «liksom» NICHT?', ['In einem Bewerbungsschreiben', 'Im Gespräch mit Freunden', 'In einer Chatnachricht'], 'In einem Bewerbungsschreiben', prompt='Register', rule='B1-muntlig')
L.mq('Eg kjem frå Bergen.', ['Jeg kommer fra Bergen.'], 'Schreibe in Standard-Bokmål.', 'Bokmål', 'B1-muntlig')
L.mq('Kva heiter du?', ['Hva heter du?'], 'Schreibe in Standard-Bokmål.', 'Bokmål', 'B1-muntlig')
L.mq('Den var liksom sjukt bra, ass.', ['Den var veldig bra.', 'Den var kjempebra.', 'Den var svært god.'], 'Formuliere neutral ohne Jugendsprache.', 'Register', 'B1-muntlig')
L.fix('Jeg er liksom veldig strukturert. (Bewerbung)', 'Jeg er veldig strukturert.', 'style', 'Kein Füllwort in formellen Texten.', 'B1-muntlig')
L.tno('So ist es eben.', ['Sånn er det bare.', 'Slik er det bare.'], 'B1-muntlig')
L.tno('Es kostet so ungefähr hundert Kronen.', ['Det koster sånn ca. hundre kroner.', 'Det koster cirka hundre kroner.', 'Det koster omtrent hundre kroner.'], 'B1-muntlig')
L.tde('Det var liksom ikke så morsomt.', ['Es war irgendwie nicht so lustig.'], 'B1-muntlig')
L.tde('Vi ses i morgen, eller?', ['Wir sehen uns morgen, oder?'], 'B1-muntlig')
L.word_in('irgendwie (Füllwort)', 'liksom', None, 'B1-muntlig')
L.word_in('so ungefähr', 'sånn ca.', None, 'B1-muntlig')
L.listen('Wie viele Folgen hat Emma gesehen?', 'Jeg så typ fem episoder i går.', ['Etwa fünf', 'Eine', 'Zehn'], 'Etwa fünf')
L.listen('Wo sehen sie sich heute Abend?', 'Vi ses på trening i kveld, eller?', ['Beim Training', 'In der Schule', 'Im Kino'], 'Beim Training')
L.listen('Was sagt die Person?', 'Eg veit ikkje kva eg skal gjere.', ['Ich weiß nicht, was ich machen soll.', 'Ich weiß, was ich machen soll.', 'Ich will nichts machen.'], 'Ich weiß nicht, was ich machen soll.')
L.dict('Vi kommer sånn ca. klokka åtte.', 'Wir kommen so ungefähr um acht.')
L.dict('Har du sett en sånn jakke før?', 'Hast du so eine Jacke schon mal gesehen?')
L.open('Schreibe den Dialog «På bussen» in neutrales, schriftliches Norwegisch um (ohne liksom, ass, typ, sjukt), so als würdest du ihn für ein Lehrbuch schreiben.',
       ['veldig', 'omtrent', 'altså → derfor', 'ikke sant → ja'],
       'A: Har du sett den nye serien på NRK?\nB: Ja, den var veldig god!\nA: Ja, jeg er enig. Jeg så omtrent fem episoder i går.\nB: Fem episoder på én kveld?\nA: Ja, jeg hadde ingen lekser, så jeg hadde god tid.\nB: Så heldig du er. Ses vi på treningen i kveld?',
       ['Neutrales Register.', 'Inhalt erhalten.'])
L.speak('Det var liksom helt sjukt bra, ass!', 'Das war irgendwie total krass gut, echt!')
L.save()

# ---------------- L02 Modalpartikeln ----------------
L = Lesson('B1-M25-L02', 'Da, jo, vel, nå: kleine Wörter',
           ['Die Modalpartikeln da, jo, vel und nå verstehen', 'Mit Partikeln freundlicher und natürlicher klingen', 'Die Bedeutungsnuancen im Kontext erkennen'], 'B1-M25-L01')
L.rule('B1-partikler', 'Modalpartikeln',
       ['jo = doch, ja (bekannt): Det vet du jo. (Das weißt du doch.)',
        'vel = wohl, doch (Vermutung, Bitte um Bestätigung): Du kommer vel? (Du kommst doch, oder?) – Det går vel bra. (Das wird schon gut gehen.)',
        'da = am Satzende: macht Fragen/Aufforderungen weicher oder drückt Ungeduld aus: Kom igjen, da! (Na komm schon!) – Hva skal vi gjøre, da? (Was machen wir denn?) – Takk, da! (Na dann danke!)',
        'nå = verstärkt, oft am Anfang: Nå må du slutte! – Det er nå engang sånn. (So ist es nun mal.)',
        'altså = also, nämlich (Erklärung, Betonung): Jeg mener altså at … – Nei, altså!',
        'Stellung im Hauptsatz: jo, vel nach dem Verb (vor ikke): Det er jo ikke sant. – Du har vel ikke glemt det?'],
       table=(['Partikel', 'Funktion', 'Beispiel'], [['jo', 'bekannt, «doch»', 'Vi har jo tid.'], ['vel', 'Vermutung, «wohl»', 'Hun er vel hjemme nå.'], ['da (Ende)', 'weicher / ungeduldig', 'Kom igjen, da!'], ['nå', 'Betonung', 'Nå holder det!'], ['altså', 'Erklärung', 'Det er altså ikke så lett.']]),
       ex=[('Du har jo nøkkel, har du ikke?', 'Du hast doch einen Schlüssel, oder nicht?'), ('Det går vel bra.', 'Das wird schon gut gehen.'), ('Hva gjør vi nå, da?', 'Was machen wir denn jetzt?')],
       mistakes=[('Det er ikke jo sant.', 'Det er jo ikke sant.', 'jo vor ikke.'), ('Vel du kommer?', 'Du kommer vel?', 'vel nach dem Verb.'), ('Da kom igjen!', 'Kom igjen, da!', 'da als Partikel am Ende.')])
L.word('jo', 'doch, ja (Partikel)', 'adv', 'Vi har jo god tid.', 'Wir haben doch viel Zeit.')
L.word('vel', 'wohl, doch (Partikel)', 'adv', 'Du har vel spist?', 'Du hast doch gegessen, oder?')
L.word('altså', 'also, nämlich', 'adv', 'Nei, altså, det går ikke.', 'Nein, also, das geht nicht.')
L.phrase('kom igjen', 'komm schon, los', 'Kom igjen, vi er sent ute!', 'Komm schon, wir sind spät dran!')
L.phrase('det er nå engang sånn', 'so ist es nun mal', 'Det er nå engang sånn i Norge.', 'So ist es in Norwegen nun mal.')
L.phrase('det går vel bra', 'das wird schon gut gehen', 'Ikke vær nervøs, det går vel bra.', 'Sei nicht nervös, das wird schon gut gehen.')
L.phrase('nå holder det', 'jetzt reicht es', 'Nå holder det! Slutt å krangle!', 'Jetzt reicht es! Hört auf zu streiten!')
L.verb('krangle', 'streiten', 'krangler', 'kranglet', 'har kranglet', 'Barna krangler hele tiden.', 'Die Kinder streiten die ganze Zeit.')
L.verb('mase', 'nerven, quengeln', 'maser', 'maset', 'har maset', 'Ikke mas!', 'Quengel nicht!')
L.adj('nervøs', 'nervös', 'nervøst', 'nervøse', 'Jeg er så nervøs før eksamen.', 'Ich bin vor der Prüfung so nervös.')
L.examples([('Du kommer vel på festen?', 'Du kommst doch zur Party, oder?'), ('Det sa jeg jo!', 'Das habe ich doch gesagt!'),
            ('Slutt å mase, da!', 'Hör doch auf zu quengeln!'), ('Det er nå engang sånn.', 'So ist es nun mal.'), ('Jeg mener altså ikke at det er feil.', 'Ich meine also nicht, dass es falsch ist.')])
L.dialog('Før eksamen', 'Ein Vater spricht mit seiner Tochter.', ('Far', 'Nora'), [
    ('A', 'Er du klar? Du har vel pakket sekken?', 'Bist du bereit? Du hast doch den Rucksack gepackt?'),
    ('B', 'Ja da. Men jeg er så nervøs.', 'Ja, ja. Aber ich bin so nervös.'),
    ('A', 'Du har jo lest masse. Det går vel bra.', 'Du hast doch viel gelernt. Das wird schon gut gehen.'),
    ('B', 'Hva om jeg glemmer alt, da?', 'Und was, wenn ich alles vergesse?'),
    ('A', 'Det gjør du ikke. Kom igjen, da, bussen går om fem minutter!', 'Das tust du nicht. Komm schon, der Bus fährt in fünf Minuten!'),
    ('B', 'Ok, ok, ikke mas! Ha det!', 'Okay, okay, nerv nicht! Tschüss!')])
L.cw('Det vet du ___!', 'Das weißt du doch!', ['jo', 'da', 'vel at'], 'jo', 'B1-partikler')
L.cw('Du kommer ___? (Vermutung)', 'Du kommst doch, oder?', ['vel', 'jo', 'altså'], 'vel', 'B1-partikler')
L.cw('Kom igjen, ___!', 'Na komm schon!', ['da', 'jo', 'vel'], 'da', 'B1-partikler')
L.cw('___ holder det!', 'Jetzt reicht es!', ['Nå', 'Da', 'Jo'], 'Nå', 'B1-partikler')
L.cw('Det er ___ ikke sant!', 'Das ist doch nicht wahr!', ['jo', 'vel da', 'altså at'], 'jo', 'B1-partikler')
L.cw('Barna ___ hele tiden.', 'Die Kinder streiten die ganze Zeit.', ['krangler', 'maser seg', 'kranglet seg'], 'krangler', 'B1-partikler')
L.pick('Was drückt «Det går vel bra» aus?', ['Beruhigung: Das wird schon gut gehen.', 'Sicherheit: Das geht garantiert gut.', 'Angst: Das geht schief.'], 'Beruhigung: Das wird schon gut gehen.', prompt='Bedeutung', rule='B1-partikler')
L.pick('Wie klingt «Hva skal vi gjøre, da?»', ['Weicher, wie «Was machen wir denn?»', 'Sehr formell', 'Wie ein Befehl'], 'Weicher, wie «Was machen wir denn?»', prompt='Bedeutung', rule='B1-partikler')
L.build('Das ist doch nicht wahr.', 'Det er jo ikke sant .', ['ikke jo'], 'B1-partikler')
L.build('Du hast es doch nicht vergessen?', 'Du har vel ikke glemt det ?', ['ikke vel'], 'B1-partikler')
L.fix('Det er ikke jo så farlig.', 'Det er jo ikke så farlig.', 'order', 'jo vor ikke.', 'B1-partikler')
L.fix('Vel du har spist?', 'Du har vel spist?', 'order', 'vel nach dem Verb.', 'B1-partikler')
L.tno('Das habe ich doch gesagt!', ['Det sa jeg jo!', 'Jeg sa jo det!'], 'B1-partikler')
L.tno('So ist es nun mal.', ['Det er nå engang sånn.', 'Sånn er det nå engang.'], 'B1-partikler')
L.tno('Ich bin so nervös.', ['Jeg er så nervøs.'], 'B1-partikler')
L.tde('Slutt å mase, da!', ['Hör doch auf zu quengeln!', 'Hör doch auf zu nerven!'], 'B1-partikler')
L.word_in('streiten', 'krangle', None, 'B1-partikler')
L.word_in('nervös', 'nervøs', None, 'B1-partikler')
L.listen('Was glaubt der Vater?', 'Du har jo lest masse. Det går vel bra.', ['Es wird gut gehen.', 'Sie hat zu wenig gelernt.', 'Sie sollte zu Hause bleiben.'], 'Es wird gut gehen.')
L.listen('Wann fährt der Bus?', 'Bussen går om fem minutter!', ['In fünf Minuten', 'In fünfzehn Minuten', 'Jetzt'], 'In fünf Minuten')
L.dict('Du har jo nøkkel, har du ikke?', 'Du hast doch einen Schlüssel, oder nicht?')
L.dict('Det går vel bra.', 'Das wird schon gut gehen.')
L.dbuild('Schreibe einen kurzen Alltagsdialog (6–8 Zeilen), z. B. zwei Mitbewohner, die zu spät zum Konzert kommen. Benutze jo, vel, da und nå mindestens je einmal.',
          ['jo', 'vel', 'da', 'nå', 'kom igjen'],
          'A: Er du ferdig snart? Konserten starter jo klokka åtte!\nB: Ja da, jeg må bare finne skoene.\nA: Du har vel ikke mistet billettene også?\nB: Nei, de er på mobilen. Slapp av, da!\nA: Nå er klokka halv åtte. Kom igjen!\nB: Ok, ok. Vi rekker det vel, det er jo bare ti minutter å gå.',
          ['Partikeln natürlich eingesetzt.', 'Stellung korrekt.'])
L.speak('Du har jo lest masse, det går vel bra. Kom igjen, da!', 'Du hast doch viel gelernt, das wird schon gut gehen. Komm schon!')
L.save()

# ---------------- L03 Nachfragen, schnelles Sprechen ----------------
L = Lesson('B1-M25-L03', 'Hæ? Unnskyld, hva sa du?',
           ['Bei schnellem Sprechen höflich nachfragen', 'Typische Zusammenziehungen im gesprochenen Norwegisch verstehen', 'Zeit gewinnen und das Gespräch aufrechterhalten'], 'B1-M25-L02')
L.rule('B1-oppklaring', 'Nachfragen und Zeit gewinnen',
       ['Nachfragen: Unnskyld, hva sa du? – Kan du gjenta det? – Kan du snakke litt saktere? – Hva betyr «…»? – Hæ? (sehr informell)',
        'Verständnis prüfen: Mener du at …? – Så du sier at …? – Har jeg forstått det riktig?',
        'Zeit gewinnen: Hmm, la meg se … – Hva skal jeg si … – Det er et godt spørsmål. – Vent litt …',
        'Wort fehlt: Hva heter det igjen …? – Jeg kommer ikke på ordet. – Det er sånn … som man bruker til å …',
        'Schnelles Sprechen: «har du» → «ha’ru», «skal vi» → «ska’vi», «hva er det» → «hæ’re», «vet du» → «veit’u», «ikke sant» → «ikke sant / kesant».'],
       table=(['Situation', 'Ausdruck'], [['nicht verstanden', 'Unnskyld, hva sa du?'], ['zu schnell', 'Kan du snakke litt saktere?'], ['Wort unbekannt', 'Hva betyr «dugnad»?'], ['prüfen', 'Mener du at …?'], ['Zeit gewinnen', 'La meg se …'], ['Wort fehlt', 'Jeg kommer ikke på ordet.']]),
       ex=[('Unnskyld, kan du snakke litt saktere?', 'Entschuldigung, kannst du etwas langsamer sprechen?'), ('Mener du at vi skal møtes i morgen i stedet?', 'Meinst du, dass wir uns stattdessen morgen treffen sollen?'), ('Jeg kommer ikke på ordet – det er sånn man åpner flasker med.', 'Mir fällt das Wort nicht ein – das ist so ein Ding, mit dem man Flaschen öffnet.')],
       mistakes=[('Kan du snakke mer sakte?', 'Kan du snakke litt saktere?', 'Üblich: litt saktere.'), ('Hva mener «dugnad»?', 'Hva betyr «dugnad»?', 'Wort → betyr; Person → mener.'), ('Jeg kommer ikke til ordet.', 'Jeg kommer ikke på ordet.', 'komme på = einfallen.')])
L.phrase('hva sa du', 'was hast du gesagt', 'Unnskyld, hva sa du?', 'Entschuldigung, was hast du gesagt?')
L.phrase('litt saktere', 'etwas langsamer', 'Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.verb('gjenta', 'wiederholen', 'gjentar', 'gjentok', 'har gjentatt', 'Kan du gjenta spørsmålet?', 'Kannst du die Frage wiederholen?')
L.verb('komme på', 'einfallen; sich erinnern', 'kommer på', 'kom på', 'har kommet på', 'Jeg kommer ikke på navnet hennes.', 'Mir fällt ihr Name nicht ein.')
L.verb('bety', 'bedeuten', 'betyr', 'betydde', 'har betydd', 'Hva betyr dette ordet?', 'Was bedeutet dieses Wort?')
L.phrase('la meg se', 'lass mich sehen / mal sehen', 'La meg se … jeg tror det var i mai.', 'Lass mich überlegen … ich glaube, es war im Mai.')
L.phrase('hæ', 'hä? (sehr informell)', 'Hæ? Hva sa du?', 'Hä? Was hast du gesagt?')
L.noun('uttale', 'm', 'Aussprache', 'uttalen', 'uttaler', 'uttalene', 'Uttalen er det vanskeligste.', 'Die Aussprache ist das Schwierigste.')
L.noun('misforståelse', 'm', 'Missverständnis', 'misforståelsen', 'misforståelser', 'misforståelsene', 'Det må være en misforståelse.', 'Das muss ein Missverständnis sein.')
L.noun('korketrekker', 'm', 'Korkenzieher', 'korketrekkeren', 'korketrekkere', 'korketrekkerne', 'Har du en korketrekker?', 'Hast du einen Korkenzieher?')
L.examples([('Har jeg forstått det riktig at butikken er stengt?', 'Habe ich richtig verstanden, dass das Geschäft geschlossen ist?'), ('Det er et godt spørsmål. La meg tenke litt.', 'Das ist eine gute Frage. Lass mich kurz nachdenken.'),
            ('Hva heter det igjen … korketrekker!', 'Wie heißt das noch mal … Korkenzieher!'), ('Det var nok en misforståelse.', 'Das war wohl ein Missverständnis.'), ('Han snakket så fort at jeg ikke forsto noe.', 'Er sprach so schnell, dass ich nichts verstand.')])
L.dialog('Telefonen fra legekontoret', 'Ein Patient versteht die Sekretärin nicht sofort.', ('Sekretær', 'Ali'), [
    ('A', 'Hei, det er fra legekontoret – vi må dessverre flytte timen din til torsdag kvart over ni.', 'Hallo, hier ist die Arztpraxis – wir müssen deinen Termin leider auf Donnerstag Viertel nach neun verlegen.'),
    ('B', 'Unnskyld, kan du snakke litt saktere? Hvilken dag sa du?', 'Entschuldigung, kannst du etwas langsamer sprechen? Welchen Tag hast du gesagt?'),
    ('A', 'Torsdag. Kvart over ni.', 'Donnerstag. Viertel nach neun.'),
    ('B', 'Så du mener at timen på tirsdag er avlyst?', 'Du meinst also, dass der Termin am Dienstag abgesagt ist?'),
    ('A', 'Ja, legen er dessverre syk på tirsdag.', 'Ja, der Arzt ist am Dienstag leider krank.'),
    ('B', 'Greit, da har jeg forstått det riktig. Torsdag passer fint.', 'In Ordnung, dann habe ich es richtig verstanden. Donnerstag passt gut.')])
L.cw('Unnskyld, hva ___ du?', 'Entschuldigung, was hast du gesagt?', ['sa', 'sier', 'sagt'], 'sa', 'B1-oppklaring')
L.cw('Kan du snakke litt ___?', 'Kannst du etwas langsamer sprechen?', ['saktere', 'sakte', 'saktest'], 'saktere', 'B1-oppklaring')
L.cw('Hva ___ «dugnad»?', 'Was bedeutet «dugnad»?', ['betyr', 'mener', 'sier'], 'betyr', 'B1-oppklaring')
L.cw('Jeg kommer ikke ___ ordet.', 'Mir fällt das Wort nicht ein.', ['på', 'til', 'fra'], 'på', 'B1-oppklaring')
L.cw('Kan du ___ spørsmålet?', 'Kannst du die Frage wiederholen?', ['gjenta', 'gjør', 'svare'], 'gjenta', 'B1-oppklaring')
L.cw('Det må være en ___.', 'Das muss ein Missverständnis sein.', ['misforståelse', 'misforstått', 'feilforståelse'], 'misforståelse', 'B1-oppklaring')
L.cont('Vi må flytte timen din til torsdag kvart over ni.', 'Wir müssen deinen Termin auf Donnerstag Viertel nach neun verlegen.', ['Unnskyld, hvilken dag sa du?', 'Hva betyr du?', 'Jeg kommer ikke til.'], 'Unnskyld, hvilken dag sa du?', rule='B1-oppklaring')
L.cont('Vi har dugnad på lørdag.', 'Wir haben am Samstag Arbeitseinsatz.', ['Hva betyr «dugnad»?', 'Hva mener «dugnad»?', 'Gjenta, da!'], 'Hva betyr «dugnad»?', rule='B1-oppklaring')
L.fix('Hva mener dette ordet?', 'Hva betyr dette ordet?', 'word', 'Wort → betyr.', 'B1-oppklaring')
L.fix('Jeg kommer ikke til navnet.', 'Jeg kommer ikke på navnet.', 'preposition', 'komme på = einfallen.', 'B1-oppklaring')
L.fix('Kan du snakke mer sakte?', 'Kan du snakke litt saktere?', 'style', 'Üblich: litt saktere.', 'B1-oppklaring')
L.vconj('gjenta – Präteritum', 'unregelmäßig', ['gjentok'], 'B1-oppklaring')
L.tno('Habe ich das richtig verstanden?', ['Har jeg forstått det riktig?'], 'B1-oppklaring')
L.tno('Mir fällt ihr Name nicht ein.', ['Jeg kommer ikke på navnet hennes.'], 'B1-oppklaring')
L.tno('Das ist eine gute Frage.', ['Det er et godt spørsmål.'], 'B1-oppklaring')
L.tde('Han snakket så fort at jeg ikke forsto noe.', ['Er sprach so schnell, dass ich nichts verstand.'], 'B1-oppklaring')
L.word_in('Aussprache', 'uttale', None, 'B1-oppklaring')
L.word_in('wiederholen', 'gjenta', None, 'B1-oppklaring')
L.word_in('Korkenzieher', 'korketrekker', None, 'B1-oppklaring')
L.listen('Auf welchen Tag wird der Termin verlegt?', 'Vi må dessverre flytte timen din til torsdag kvart over ni.', ['Donnerstag', 'Dienstag', 'Dienstag und Donnerstag'], 'Donnerstag')
L.listen('Warum wird verlegt?', 'Legen er dessverre syk på tirsdag.', ['Der Arzt ist krank.', 'Die Praxis ist voll.', 'Ali hat abgesagt.'], 'Der Arzt ist krank.')
L.listen('Was fragt die Person?', 'Hæ? Hva sa du?', ['Was hast du gesagt?', 'Wie spät ist es?', 'Wer bist du?'], 'Was hast du gesagt?')
L.dict('Unnskyld, kan du snakke litt saktere?', 'Entschuldigung, kannst du etwas langsamer sprechen?')
L.dict('Har jeg forstått det riktig at butikken er stengt?', 'Habe ich richtig verstanden, dass das Geschäft geschlossen ist?')
L.open('Was sagst du in diesen Situationen? Schreibe je einen Satz: 1. Der Busfahrer sagt etwas, du hast es nicht gehört. 2. Deine Kollegin benutzt das Wort «sjefsjef». 3. Du willst prüfen, ob das Treffen verschoben ist. 4. Dir fällt das Wort «Dosenöffner» nicht ein. 5. Jemand stellt dir eine schwierige Frage.',
       ['hva sa du', 'hva betyr', 'mener du at', 'jeg kommer ikke på ordet', 'la meg se'],
       '1. Unnskyld, hva sa du? 2. Hva betyr «sjefsjef»? 3. Mener du at møtet er flyttet til i morgen? 4. Jeg kommer ikke på ordet – det er sånn man åpner bokser med. 5. Det er et godt spørsmål. La meg tenke litt.',
       ['Passende Redemittel.', 'Korrekte Präpositionen.'])
L.speak('Unnskyld, kan du gjenta det? Jeg kommer ikke på ordet.', 'Entschuldigung, kannst du das wiederholen? Mir fällt das Wort nicht ein.')
L.save()
