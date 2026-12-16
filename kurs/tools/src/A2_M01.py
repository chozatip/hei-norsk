import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Hauptsatzkonjunktionen ----------------
L = Lesson('A2-M01-L01', 'Sätze verbinden: og, men, eller, for, så',
           ['Zwei Hauptsätze mit og, men, eller, for und så verbinden', 'Die Wortstellung nach diesen Konjunktionen sicher anwenden', 'Längere Sätze über den Alltag bilden'], 'A1-M15-L03')
L.rule('A2-konj-hoved', 'Nebenordnende Konjunktionen',
       ['og (und), men (aber), eller (oder), for (denn) und så (also, deshalb) verbinden zwei Hauptsätze.',
        'Die Konjunktion zählt nicht als Satzglied: Danach kommt ein normaler Hauptsatz mit Subjekt und Verb. Jeg er trøtt, for jeg sov dårlig.',
        'Vor men, for und så steht meistens ein Komma. Vor og und eller nur, wenn beide Sätze ein eigenes Subjekt haben und lang sind.',
        '«så» im Sinne von «deshalb» ist eine Konjunktion: Det regner, så vi blir hjemme. Wenn «så» «dann» bedeutet und am Satzanfang steht, ist es ein Adverb und braucht Inversion: Så gikk vi hjem.'],
       formula='Hauptsatz + (Komma) + og/men/eller/for/så + Subjekt + Verb …',
       table=(['Konjunktion', 'Bedeutung', 'Beispiel'], [['og', 'und', 'Jeg jobber, og hun studerer.'], ['men', 'aber', 'Det er kaldt, men sola skinner.'],
                                                       ['eller', 'oder', 'Vil du ha te, eller vil du ha kaffe?'], ['for', 'denn', 'Jeg blir hjemme, for jeg er syk.'], ['så', 'deshalb, also', 'Jeg er syk, så jeg blir hjemme.']]),
       ex=[('Jeg liker sommer, men jeg elsker vinter.', 'Ich mag den Sommer, aber ich liebe den Winter.'), ('Bussen var sen, så jeg kom for sent.', 'Der Bus war spät, deshalb bin ich zu spät gekommen.'),
           ('Hun tar ikke bilen, for hun liker å sykle.', 'Sie nimmt nicht das Auto, denn sie fährt gern Rad.')],
       mistakes=[('Jeg er sulten, for har jeg ikke spist.', 'Jeg er sulten, for jeg har ikke spist.', 'Nach «for» steht ein normaler Hauptsatz: Subjekt vor Verb.'),
                 ('Det regner, så blir vi hjemme.', 'Det regner, så vi blir hjemme.', '«så» = deshalb: keine Inversion.')])
L.word('men', 'aber', 'conjunction', 'Jeg vil, men jeg kan ikke.', 'Ich will, aber ich kann nicht.')
L.word('eller', 'oder', 'conjunction', 'Kommer du i dag eller i morgen?', 'Kommst du heute oder morgen?')
L.word('for', 'denn', 'conjunction', 'Vi går inn, for det er kaldt.', 'Wir gehen hinein, denn es ist kalt.')
L.word('så', 'deshalb, also', 'conjunction', 'Jeg var trøtt, så jeg la meg tidlig.', 'Ich war müde, deshalb bin ich früh ins Bett gegangen.')
L.word('likevel', 'trotzdem', 'adverb', 'Det regnet, men vi gikk likevel.', 'Es regnete, aber wir gingen trotzdem.')
L.word('dessuten', 'außerdem', 'adverb', 'Leiligheten er stor. Dessuten er den billig.', 'Die Wohnung ist groß. Außerdem ist sie billig.')
L.word('derfor', 'deshalb', 'adverb', 'Jeg er syk. Derfor blir jeg hjemme.', 'Ich bin krank. Deshalb bleibe ich zu Hause.')
L.adj('sliten', 'erschöpft, müde', 'slitent', 'slitne', 'Jeg er helt sliten i dag.', 'Ich bin heute völlig erschöpft.')
L.verb('bli', 'bleiben; werden', 'blir', 'ble', 'har blitt', 'Vi blir hjemme i kveld.', 'Wir bleiben heute Abend zu Hause.')
L.verb('rekke', 'schaffen, erreichen (rechtzeitig)', 'rekker', 'rakk', 'har rukket', 'Jeg rakk ikke bussen.', 'Ich habe den Bus nicht erwischt.')
L.rule('A2-derfor', 'derfor, likevel, dessuten: Adverbien mit Inversion',
       ['derfor (deshalb), likevel (trotzdem) und dessuten (außerdem) sind Adverbien, keine Konjunktionen.',
        'Stehen sie am Satzanfang, zählen sie als erstes Satzglied: Danach kommt sofort das Verb (V2). Derfor blir jeg hjemme.',
        'Vergleiche: …, så jeg blir hjemme (Konjunktion, keine Inversion) – Derfor blir jeg hjemme (Adverb, Inversion).'],
       ex=[('Jeg har ikke bil. Derfor tar jeg bussen.', 'Ich habe kein Auto. Deshalb nehme ich den Bus.'), ('Det var dyrt. Likevel kjøpte hun det.', 'Es war teuer. Trotzdem hat sie es gekauft.')],
       mistakes=[('Derfor jeg tar bussen.', 'Derfor tar jeg bussen.', 'Nach «derfor» am Anfang kommt das Verb.')])
L.examples([('Jeg jobber i Oslo, men jeg bor i Drammen.', 'Ich arbeite in Oslo, aber ich wohne in Drammen.'), ('Vil du gå på kino, eller skal vi se en film hjemme?', 'Willst du ins Kino gehen, oder sollen wir zu Hause einen Film sehen?'),
            ('Jeg tar paraply, for det skal regne.', 'Ich nehme einen Schirm, denn es soll regnen.'), ('Det var sent, så vi tok taxi.', 'Es war spät, also haben wir ein Taxi genommen.'),
            ('Han var syk. Likevel gikk han på jobb.', 'Er war krank. Trotzdem ist er zur Arbeit gegangen.')])
L.dialog('En lang dag', 'Zwei Freundinnen telefonieren am Abend.', ('Ingrid', 'Sara'), [
    ('A', 'Hei! Kommer du på trening i kveld?', 'Hallo! Kommst du heute Abend zum Training?'),
    ('B', 'Nei, jeg er helt sliten, for jeg har jobbet i ti timer.', 'Nein, ich bin völlig erschöpft, denn ich habe zehn Stunden gearbeitet.'),
    ('A', 'Stakkars! Skal vi heller ta en kaffe i morgen?', 'Du Arme! Sollen wir lieber morgen einen Kaffee trinken?'),
    ('B', 'Gjerne, men jeg slutter ikke før fire.', 'Gern, aber ich höre nicht vor vier auf.'),
    ('A', 'Det går bra. Jeg har fri i morgen, så jeg kan vente.', 'Das ist kein Problem. Ich habe morgen frei, also kann ich warten.'),
    ('B', 'Supert! Da ses vi i morgen.', 'Super! Dann sehen wir uns morgen.')])
L.cw('Jeg er sulten, ___ jeg har ikke spist frokost.', 'Ich habe Hunger, denn ich habe nicht gefrühstückt.', ['for', 'så', 'eller'], 'for', 'A2-konj-hoved')
L.cw('Det regner, ___ vi tar bussen.', 'Es regnet, deshalb nehmen wir den Bus.', ['så', 'for', 'men'], 'så', 'A2-konj-hoved')
L.cw('Hun er ung, ___ hun er veldig flink.', 'Sie ist jung, aber sie ist sehr tüchtig.', ['men', 'eller', 'så'], 'men', 'A2-konj-hoved')
L.cw('Vil du ha te, ___ vil du ha kaffe?', 'Möchtest du Tee, oder möchtest du Kaffee?', ['eller', 'og', 'for'], 'eller', 'A2-konj-hoved')
L.pick('Ich bin müde, deshalb gehe ich ins Bett.', ['Jeg er trøtt, så jeg legger meg.', 'Jeg er trøtt, så legger jeg meg.', 'Jeg er trøtt, for jeg legger meg.'], 'Jeg er trøtt, så jeg legger meg.', rule='A2-konj-hoved')
L.pick('Deshalb nehme ich den Bus.', ['Derfor tar jeg bussen.', 'Derfor jeg tar bussen.', 'Så tar jeg bussen derfor.'], 'Derfor tar jeg bussen.', rule='A2-derfor')
L.gap('Det var dyrt. ___ kjøpte vi det.', 'Es war teuer. Trotzdem haben wir es gekauft.', 'Likevel', 'A2-derfor')
L.gap('Jeg har ikke bil. ___ sykler jeg.', 'Ich habe kein Auto. Deshalb fahre ich Rad.', 'Derfor', 'A2-derfor')
L.build('Ich bleibe zu Hause, denn ich bin krank.', 'Jeg blir hjemme, for jeg er syk.', ['er', 'så'], 'A2-konj-hoved')
L.build('Es war kalt, aber die Sonne schien.', 'Det var kaldt, men sola skinte.', ['eller'], 'A2-konj-hoved')
L.tno('Ich wohne in Bergen, aber ich arbeite in Oslo.', ['Jeg bor i Bergen, men jeg jobber i Oslo.', 'Jeg bor i Bergen, men jobber i Oslo.'], 'A2-konj-hoved')
L.tno('Der Bus war spät, deshalb bin ich zu spät gekommen.', ['Bussen var sen, så jeg kom for sent.', 'Bussen var forsinket, så jeg kom for sent.'], 'A2-konj-hoved',
      [('så kom jeg', 'order', '«så» = deshalb: keine Inversion – så jeg kom.')])
L.tno('Er ist krank. Trotzdem arbeitet er.', ['Han er syk. Likevel jobber han.', 'Han er syk. Likevel arbeider han.'], 'A2-derfor', [('likevel han', 'order', 'Nach «likevel» am Anfang kommt das Verb.')])
L.fix('Jeg tar paraply, for skal det regne.', 'Jeg tar paraply, for det skal regne.', 'order', 'Nach «for» steht ein normaler Hauptsatz.', 'A2-konj-hoved')
L.fix('Derfor vi blir hjemme.', 'Derfor blir vi hjemme.', 'order', '«derfor» am Satzanfang → Verb an zweiter Stelle.', 'A2-derfor')
L.ct('Jeg rakk ikke bussen, så jeg gikk.', ['Ich habe den Bus nicht erwischt, also bin ich gelaufen.', 'Ich bin gelaufen, denn ich habe den Bus erwischt.', 'Ich habe den Bus erwischt und bin gelaufen.'],
     'Ich habe den Bus nicht erwischt, also bin ich gelaufen.', 'A2-konj-hoved')
L.tde('Leiligheten er liten, men den er billig.', ['Die Wohnung ist klein, aber sie ist billig.', 'Die Wohnung ist klein, aber billig.'], 'A2-konj-hoved')
L.listen('Warum kommt Sara nicht zum Training?', 'Nei, jeg er helt sliten, for jeg har jobbet i ti timer.', ['Sie hat zehn Stunden gearbeitet.', 'Sie ist krank.', 'Sie hat keine Zeit.'], 'Sie hat zehn Stunden gearbeitet.')
L.cont('Skal vi gå på tur i dag?', 'Sollen wir heute wandern gehen?', ['Gjerne, men ikke før klokka to.', 'Gjerne, men ikke før to klokka.', 'Ja, for vi er tur.'], 'Gjerne, men ikke før klokka to.')
L.dict('Det var sent, så vi tok taxi.', 'Es war spät, also haben wir ein Taxi genommen.')
L.dict('Han var syk. Likevel gikk han på jobb.', 'Er war krank. Trotzdem ist er zur Arbeit gegangen.')
L.open('Beschreibe deinen Tag gestern in 5 Sätzen. Verbinde die Sätze mit og, men, for, så und mindestens einmal derfor oder likevel.',
       ['og', 'men', 'for', 'så', 'derfor', 'likevel'],
       'I går sto jeg opp tidlig, for jeg skulle på jobb. Det regnet, så jeg tok bussen. Jeg jobbet hele dagen, men det var ikke så mye å gjøre. Etterpå var jeg sliten. Likevel gikk jeg på trening.',
       ['Nach og/men/for/så: Subjekt vor Verb.', 'Nach derfor/likevel am Satzanfang: Verb vor Subjekt.', 'Komma vor men, for und så.'])
L.speak('Jeg er sliten, for jeg har jobbet hele dagen.', 'Ich bin erschöpft, denn ich habe den ganzen Tag gearbeitet.')
L.save()

# ---------------- L02 Zusammengesetzte Wörter ----------------
L = Lesson('A2-M01-L02', 'Zusammengesetzte Wörter',
           ['Zusammengesetzte Substantive verstehen und bilden', 'Das Genus aus dem letzten Wortteil ableiten', 'Fugen-s und Fugen-e erkennen'], 'A2-M01-L01')
L.rule('A2-sammensatt', 'Zusammensetzungen: das letzte Wort bestimmt',
       ['Wie im Deutschen bildet man im Norwegischen viele neue Wörter, indem man zwei Substantive zusammenschreibt: kjøkken + bord = kjøkkenbord.',
        'Das letzte Wort bestimmt Genus und Formen: et bord → et kjøkkenbord, kjøkkenbordet, kjøkkenbord, kjøkkenbordene.',
        'Man schreibt zusammengesetzte Wörter immer zusammen, nie getrennt: «kjøkken bord» ist ein typischer Fehler (særskriving).',
        'Manchmal steht ein Fugen-s oder Fugen-e dazwischen: arbeidsdag, barnehage, juletre. Das muss man meistens lernen.'],
       formula='Bestimmungswort + Grundwort → Genus und Endungen vom Grundwort',
       table=(['Teile', 'Wort', 'Genus'], [['en buss + et kort', 'et busskort', 'Neutrum (kort)'], ['et hus + en nøkkel', 'en husnøkkel', 'Maskulin (nøkkel)'],
                                           ['en bok + ei hylle', 'ei bokhylle', 'Feminin (hylle)'], ['et arbeid + en dag', 'en arbeidsdag', 'Maskulin, Fugen-s'], ['et barn + en hage', 'en barnehage', 'Maskulin, Fugen-e']]),
       ex=[('Jeg har mistet husnøkkelen.', 'Ich habe den Hausschlüssel verloren.'), ('Busskortet ligger i lommeboka.', 'Die Buskarte liegt im Portemonnaie.'), ('Barnehagen åpner klokka sju.', 'Der Kindergarten öffnet um sieben.')],
       mistakes=[('en busskort', 'et busskort', 'Das Grundwort «kort» ist Neutrum.'), ('Vi har et nytt kjøkken bord.', 'Vi har et nytt kjøkkenbord.', 'Zusammengesetzte Wörter schreibt man zusammen.')])
L.noun('busskort', 'n', 'Buskarte, Busfahrkarte', 'busskortet', 'busskort', 'busskortene', 'Har du busskortet ditt?', 'Hast du deine Buskarte?')
L.noun('husnøkkel', 'm', 'Hausschlüssel', 'husnøkkelen', 'husnøkler', 'husnøklene', 'Hvor er husnøkkelen?', 'Wo ist der Hausschlüssel?')
L.noun('bokhylle', 'f', 'Bücherregal', 'bokhylla', 'bokhyller', 'bokhyllene', 'Bokhylla er full.', 'Das Bücherregal ist voll.')
L.noun('arbeidsdag', 'm', 'Arbeitstag', 'arbeidsdagen', 'arbeidsdager', 'arbeidsdagene', 'Arbeidsdagen begynner klokka åtte.', 'Der Arbeitstag beginnt um acht.')
L.noun('barnehage', 'm', 'Kindergarten', 'barnehagen', 'barnehager', 'barnehagene', 'Sønnen min går i barnehage.', 'Mein Sohn geht in den Kindergarten.')
L.noun('kjøleskap', 'n', 'Kühlschrank', 'kjøleskapet', 'kjøleskap', 'kjøleskapene', 'Melka står i kjøleskapet.', 'Die Milch steht im Kühlschrank.')
L.noun('lommebok', 'f', 'Portemonnaie, Geldbörse', 'lommeboka', 'lommebøker', 'lommebøkene', 'Jeg glemte lommeboka hjemme.', 'Ich habe das Portemonnaie zu Hause vergessen.')
L.noun('fotballkamp', 'm', 'Fußballspiel', 'fotballkampen', 'fotballkamper', 'fotballkampene', 'Vi så fotballkampen på TV.', 'Wir haben das Fußballspiel im Fernsehen gesehen.')
L.noun('sykehus', 'n', 'Krankenhaus', 'sykehuset', 'sykehus', 'sykehusene', 'Hun jobber på sykehuset.', 'Sie arbeitet im Krankenhaus.')
L.noun('tannlege', 'm', 'Zahnarzt, Zahnärztin', 'tannlegen', 'tannleger', 'tannlegene', 'Jeg skal til tannlegen i morgen.', 'Ich gehe morgen zum Zahnarzt.')
L.noun('juletre', 'n', 'Weihnachtsbaum', 'juletreet', 'juletrær', 'juletrærne', 'Vi pynter juletreet.', 'Wir schmücken den Weihnachtsbaum.', note='Plural unregelmäßig wie «tre – trær».')
L.examples([('Kjøleskapet er tomt.', 'Der Kühlschrank ist leer.'), ('Hun er tannlege på et sykehus.', 'Sie ist Zahnärztin in einem Krankenhaus.'),
            ('Jeg finner ikke busskortet mitt.', 'Ich finde meine Buskarte nicht.'), ('Vi kjøpte en ny bokhylle.', 'Wir haben ein neues Bücherregal gekauft.'),
            ('Barnehagen ligger ved siden av skolen.', 'Der Kindergarten liegt neben der Schule.')])
L.dialog('Hvor er nøklene?', 'Morgens in der Wohnung, alle haben es eilig.', ('Tor', 'Lene'), [
    ('A', 'Har du sett husnøkkelen min?', 'Hast du meinen Hausschlüssel gesehen?'),
    ('B', 'Den ligger på kjøkkenbordet, ved siden av lommeboka di.', 'Er liegt auf dem Küchentisch, neben deinem Portemonnaie.'),
    ('A', 'Takk! Og busskortet?', 'Danke! Und die Buskarte?'),
    ('B', 'Det er i jakkelomma, tror jeg.', 'Die ist in der Jackentasche, glaube ich.'),
    ('A', 'Supert. Kan du hente Ella i barnehagen i dag?', 'Super. Kannst du Ella heute vom Kindergarten abholen?'),
    ('B', 'Ja, arbeidsdagen min slutter tidlig.', 'Ja, mein Arbeitstag endet früh.')])
L.pick('Welches Genus hat «busskort»?', ['et busskort', 'en busskort', 'ei busskort'], 'et busskort', rule='A2-sammensatt', expl='«kort» ist Neutrum.')
L.pick('Welches Genus hat «husnøkkel»?', ['en husnøkkel', 'et husnøkkel', 'ei husnøkkel'], 'en husnøkkel', rule='A2-sammensatt')
L.pick('Welches Genus hat «kjøleskap»?', ['et kjøleskap', 'en kjøleskap', 'ei kjøleskap'], 'et kjøleskap', rule='A2-sammensatt')
L.nform('bokhylle', 'bestimmt Singular', ['bokhylla', 'bokhyllen'], 'A2-sammensatt')
L.nform('sykehus', 'bestimmt Singular', 'sykehuset', 'A2-sammensatt')
L.nform('arbeidsdag', 'unbestimmt Plural', 'arbeidsdager', 'A2-sammensatt')
L.nform('juletre', 'bestimmt Singular', 'juletreet', 'A2-sammensatt')
L.word_in('Kühlschrank', 'kjøleskap', 'ein Wort', 'A2-sammensatt')
L.word_in('Kindergarten', 'barnehage', 'ein Wort', 'A2-sammensatt')
L.word_in('Zahnarzt', 'tannlege', None, 'A2-sammensatt')
L.fix('Melka står i kjøle skapet.', 'Melka står i kjøleskapet.', 'spelling', 'Zusammengesetzte Wörter schreibt man zusammen.', 'A2-sammensatt')
L.fix('Jeg har en ny busskort.', 'Jeg har et nytt busskort.', 'gender', '«kort» ist Neutrum → et nytt busskort.', 'A2-sammensatt')
L.cw('Vi har ___ nytt kjøleskap.', 'Wir haben einen neuen Kühlschrank.', ['et', 'en', 'ei'], 'et', 'A2-sammensatt')
L.cw('Hvor er ___?', 'Wo ist das Bücherregal?', ['bokhylla', 'bokhyllet', 'bokhyllen'], 'bokhylla', 'A2-sammensatt')
L.tno('Die Buskarte liegt im Portemonnaie.', ['Busskortet ligger i lommeboka.', 'Busskortet ligger i lommeboken.'], 'A2-sammensatt')
L.tno('Ich gehe morgen zum Zahnarzt.', ['Jeg skal til tannlegen i morgen.', 'I morgen skal jeg til tannlegen.', 'Jeg går til tannlegen i morgen.'], 'A2-sammensatt')
L.tde('Barnehagen åpner klokka sju.', ['Der Kindergarten öffnet um sieben.', 'Der Kindergarten öffnet um sieben Uhr.'], 'A2-sammensatt')
L.listen('Wo liegt der Hausschlüssel?', 'Den ligger på kjøkkenbordet, ved siden av lommeboka di.', ['Auf dem Küchentisch', 'In der Jackentasche', 'Im Kindergarten'], 'Auf dem Küchentisch')
L.listen_in('Welches Wort hörst du?', 'arbeidsdag', 'arbeidsdag')
L.dict('Kjøleskapet er tomt.', 'Der Kühlschrank ist leer.')
L.dict('Hun jobber på sykehuset.', 'Sie arbeitet im Krankenhaus.')
L.open('Bilde aus den Wörtern zusammengesetzte Substantive und schreibe mit jedem einen Satz: sove + rom, sykkel + tur, kaffe + kopp, vinter + jakke.',
       ['soverom', 'sykkeltur', 'kaffekopp', 'vinterjakke'],
       'Soverommet mitt er lite. I helga tok vi en lang sykkeltur. Kaffekoppen står på bordet. Jeg trenger en ny vinterjakke.',
       ['Zusammen geschrieben.', 'Genus vom letzten Wort: et rom, en tur, en kopp, ei/en jakke.'])
L.speak('Har du sett husnøkkelen min?', 'Hast du meinen Hausschlüssel gesehen?')
L.save()

# ---------------- L03 Mengenpronomen ----------------
L = Lesson('A2-M01-L03', 'Alle, hver, ingen, begge',
           ['Die Pronomen alle, hver, ingen, noen, begge und andre benutzen', 'Den Unterschied zwischen hver und alle kennen', '«ingen» und «ikke noen» richtig einsetzen'], 'A2-M01-L02')
L.rule('A2-kvantor', 'Mengenpronomen',
       ['alle (alle): immer Plural. Alle barna, alle elevene. Mit bestimmter Form: alle barna = alle (bestimmten) Kinder.',
        'hver / hvert (jede, jeder, jedes): immer Singular, Neutrum hvert. Hver dag, hvert år, hver uke.',
        'begge (beide): Plural, mit bestimmter Form. Begge barna, begge to (alle beide).',
        'andre (andere): Plural. Andre land, de andre (die anderen). Singular: en annen bil, et annet hus.',
        'ingen (kein/keine/niemand) und noen (einige/jemand) kennst du schon. ingen steht nicht nach einem Hilfsverb, sondern wird zu «ikke noen»: Jeg har ikke sett noen (nicht: Jeg har sett ingen).'],
       table=(['Wort', 'Form', 'Beispiel'], [['alle', 'Plural', 'Alle var glade.'], ['hver / hvert', 'Singular', 'Hver dag, hvert år'], ['begge', 'Plural, bestimmt', 'begge barna'],
                                            ['en annen / et annet / andre', 'Sg. m/f, n, Pl.', 'en annen dag, et annet sted, andre folk'], ['ingen / ikke noen', 'kein, niemand', 'Ingen kom. / Jeg så ikke noen.']]),
       ex=[('Jeg trener hver dag.', 'Ich trainiere jeden Tag.'), ('Begge barna går på skolen.', 'Beide Kinder gehen zur Schule.'), ('Vi tar det en annen gang.', 'Wir machen das ein anderes Mal.'), ('Ingen svarte.', 'Niemand hat geantwortet.')],
       mistakes=[('hver dager', 'hver dag', '«hver» steht mit Singular.'), ('hver år', 'hvert år', 'Neutrum: hvert.'), ('Jeg har sett ingen.', 'Jeg har ikke sett noen.', 'Nach Hilfsverb: ikke … noen.'),
                 ('en annet dag', 'en annen dag', 'Maskulin: annen.')])
L.word('alle', 'alle', 'pronoun', 'Alle elsker sommeren.', 'Alle lieben den Sommer.')
L.word('hver', 'jeder, jede (Neutrum: hvert)', 'pronoun', 'Hver morgen drikker jeg kaffe.', 'Jeden Morgen trinke ich Kaffee.')
L.word('begge', 'beide', 'pronoun', 'Begge foreldrene mine jobber.', 'Meine Eltern arbeiten beide.')
L.word('annen', 'anderer, andere (Neutrum: annet, Plural: andre)', 'pronoun', 'Har du en annen størrelse?', 'Haben Sie eine andere Größe?')
L.word('ingen', 'kein, keine; niemand', 'pronoun', 'Det er ingen hjemme.', 'Es ist niemand zu Hause.')
L.word('ingenting', 'nichts', 'pronoun', 'Jeg har ingenting å gjøre.', 'Ich habe nichts zu tun.')
L.word('alt', 'alles', 'pronoun', 'Alt er klart.', 'Alles ist fertig.')
L.word('hverandre', 'einander, sich gegenseitig', 'pronoun', 'Vi ser hverandre i morgen.', 'Wir sehen uns morgen.')
L.word('noen ganger', 'manchmal', 'adverb', 'Noen ganger jobber jeg hjemme.', 'Manchmal arbeite ich zu Hause.')
L.noun('gang', 'm', 'Mal', 'gangen', 'ganger', 'gangene', 'Det var første gang.', 'Es war das erste Mal.')
L.examples([('Alle i klassen snakker norsk.', 'Alle in der Klasse sprechen Norwegisch.'), ('Hvert år reiser vi til Spania.', 'Jedes Jahr fahren wir nach Spanien.'),
            ('Begge to er fra Polen.', 'Beide sind aus Polen.'), ('Jeg forstår ingenting.', 'Ich verstehe nichts.'), ('De andre kommer senere.', 'Die anderen kommen später.')])
L.dialog('Klassefest', 'Die Lehrerin plant mit einem Kursteilnehmer das Abschlussfest.', ('Lærer', 'Ahmed'), [
    ('A', 'Kommer alle på festen på fredag?', 'Kommen alle zur Feier am Freitag?'),
    ('B', 'Nesten alle. Maria og Ivan kan ikke, for begge jobber.', 'Fast alle. Maria und Ivan können nicht, denn beide arbeiten.'),
    ('A', 'Synd. Skal hver person ta med noe?', 'Schade. Soll jede Person etwas mitbringen?'),
    ('B', 'Ja, hver tar med en rett fra hjemlandet sitt.', 'Ja, jede bringt ein Gericht aus ihrem Heimatland mit.'),
    ('A', 'Flott! Og drikke?', 'Toll! Und Getränke?'),
    ('B', 'Ikke noe problem. Det ordner de andre.', 'Kein Problem. Das organisieren die anderen.')])
L.cw('Jeg trener ___ dag.', 'Ich trainiere jeden Tag.', ['hver', 'hvert', 'alle'], 'hver', 'A2-kvantor')
L.cw('Vi reiser til Tromsø ___ år.', 'Wir fahren jedes Jahr nach Tromsø.', ['hvert', 'hver', 'alle'], 'hvert', 'A2-kvantor')
L.cw('___ barna er på skolen.', 'Beide Kinder sind in der Schule.', ['Begge', 'Hver', 'Hvert'], 'Begge', 'A2-kvantor')
L.cw('Har du en ___ farge?', 'Haben Sie eine andere Farbe?', ['annen', 'annet', 'andre'], 'annen', 'A2-kvantor')
L.cw('Vi bor i et ___ hus nå.', 'Wir wohnen jetzt in einem anderen Haus.', ['annet', 'annen', 'andre'], 'annet', 'A2-kvantor')
L.cw('___ studentene bestod eksamen.', 'Alle Studenten haben die Prüfung bestanden.', ['Alle', 'Hver', 'Ingen av'], 'Alle', 'A2-kvantor')
L.pick('Ich habe niemanden gesehen.', ['Jeg har ikke sett noen.', 'Jeg har sett ingen.', 'Jeg har ikke sett ingen.'], 'Jeg har ikke sett noen.', rule='A2-kvantor')
L.pick('Niemand war zu Hause.', ['Ingen var hjemme.', 'Ikke noen var hjemme.', 'Noen var ikke hjemme.'], 'Ingen var hjemme.', rule='A2-kvantor', expl='Am Satzanfang als Subjekt: ingen.')
L.gap('Jeg forstår ___.', 'Ich verstehe nichts.', 'ingenting', 'A2-kvantor')
L.gap('Vi ser ___ i morgen!', 'Wir sehen uns morgen!', 'hverandre', 'A2-kvantor')
L.fix('Hver dager står jeg opp klokka sju.', 'Hver dag står jeg opp klokka sju.', 'form', '«hver» + Singular.', 'A2-kvantor')
L.fix('Vi har kjøpt ingen melk.', 'Vi har ikke kjøpt noen melk.', 'form', 'Nach Hilfsverb: ikke … noen.', 'A2-kvantor')
L.tno('Jedes Jahr fahren wir nach Spanien.', ['Hvert år reiser vi til Spania.', 'Vi reiser til Spania hvert år.'], 'A2-kvantor', [('hver år', 'gender', '«år» ist Neutrum: hvert år.')])
L.tno('Beide Kinder gehen zur Schule.', ['Begge barna går på skolen.', 'Begge barna går på skole.'], 'A2-kvantor')
L.tno('Die anderen kommen später.', 'De andre kommer senere.', 'A2-kvantor')
L.tde('Jeg har ingenting å gjøre i dag.', ['Ich habe heute nichts zu tun.', 'Ich habe nichts zu tun heute.'], 'A2-kvantor')
L.build('Alle in der Klasse sprechen Norwegisch.', 'Alle i klassen snakker norsk.', ['hver'], 'A2-kvantor')
L.listen('Warum kommen Maria und Ivan nicht?', 'Maria og Ivan kan ikke, for begge jobber.', ['Beide arbeiten.', 'Beide sind krank.', 'Sie haben keine Lust.'], 'Beide arbeiten.')
L.dict('Hvert år reiser vi til Spania.', 'Jedes Jahr fahren wir nach Spanien.')
L.dict('Begge to er fra Polen.', 'Beide sind aus Polen.')
L.reading('Familien Berg', [('Familien Berg bor i et stort hus i Trondheim.', 'Die Familie Berg wohnt in einem großen Haus in Trondheim.'),
                           ('Begge foreldrene jobber, men på forskjellige steder.', 'Beide Eltern arbeiten, aber an verschiedenen Orten.'),
                           ('Hver morgen kjører faren barna til skolen.', 'Jeden Morgen fährt der Vater die Kinder zur Schule.'),
                           ('Alle tre barna spiller fotball, men ingen av dem liker å trene om vinteren.', 'Alle drei Kinder spielen Fußball, aber keines von ihnen trainiert gern im Winter.'),
                           ('Hvert år reiser familien til hytta i påsken.', 'Jedes Jahr fährt die Familie zu Ostern zur Hütte.')],
          [('Wer arbeitet?', ['Beide Eltern', 'Nur der Vater', 'Niemand'], 'Beide Eltern'),
           ('Wie viele Kinder hat die Familie?', ['Drei', 'Zwei', 'Vier'], 'Drei'),
           ('Was mögen die Kinder nicht?', ['Im Winter trainieren', 'Fußball spielen', 'Zur Hütte fahren'], 'Im Winter trainieren')])
L.open('Beschreibe deine Familie oder deinen Freundeskreis in 4–5 Sätzen mit alle, hver/hvert, begge, ingen und andre.',
       ['alle', 'hver', 'hvert', 'begge', 'ingen', 'andre'],
       'Jeg har to brødre. Begge bor i Tyskland. Hver søndag snakker vi sammen på telefon. Hvert år møtes alle i familien til jul. Ingen av oss liker å lage mat, så vi spiser ute.',
       ['hver/hvert + Singular.', 'alle/begge/andre + Plural.', 'ingen nicht nach Hilfsverb.'])
L.speak('Hver morgen drikker jeg kaffe, men ingen andre i familien gjør det.', 'Jeden Morgen trinke ich Kaffee, aber sonst niemand in der Familie.')
L.save()
