import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Smalltalk, Rückfragen ----------------
L = Lesson('B1-M27-L01', 'Småprat: …, gjør du ikke?',
           ['Smalltalk beginnen und am Laufen halten', 'Bestätigungsfragen (…, er det ikke? / …, gjør du?) bilden', 'Gegenfragen stellen und Interesse zeigen'], 'B1-M26-L03')
L.rule('B1-halesporsmal', 'Bestätigungsfragen (Anhängsel-Fragen)',
       ['Am Satzende wiederholt man das Verb (oder «gjøre») mit Pronomen: Det er kaldt i dag, er det ikke? – Du bor i Oslo, gjør du ikke?',
        'Positiver Satz → verneinte Frage: Du kan svømme, kan du ikke? – Verneinter Satz → positive Frage: Du har ikke bil, har du?',
        'Vollverb (bor, liker, jobber) → «gjør»: Du liker kaffe, gjør du ikke? Hilfs-/Modalverb bleibt: Hun har vært her, har hun ikke?',
        'Einfacher und sehr häufig: …, ikke sant? / …, eller?',
        'Gegenfragen: Og du? – Hva med deg? – Enn du? (Und du?)',
        'Smalltalk-Themen: været, helga, ferie, jobb, hytta, sport. Tabu bei Fremden: Gehalt, Religion, sehr persönliche Fragen.'],
       table=(['Satz', 'Anhängsel'], [['Det er kaldt,', 'er det ikke?'], ['Du bor her,', 'gjør du ikke?'], ['Hun kan kjøre bil,', 'kan hun ikke?'], ['Du har ikke barn,', 'har du?'], ['Vi var der i fjor,', 'var vi ikke?']]),
       ex=[('Det er et fint vær i dag, er det ikke?', 'Schönes Wetter heute, nicht wahr?'), ('Du jobber på sykehuset, gjør du ikke?', 'Du arbeitest im Krankenhaus, oder nicht?'), ('Du har ikke sett filmen, har du?', 'Du hast den Film nicht gesehen, oder?')],
       mistakes=[('Du bor her, bor du ikke?', 'Du bor her, gjør du ikke?', 'Vollverb → gjør.'), ('Du har ikke bil, har du ikke?', 'Du har ikke bil, har du?', 'Verneinter Satz → positive Frage.'), ('Det er kaldt, ikke det er?', 'Det er kaldt, er det ikke?', 'Verb – Pronomen – ikke.')])
L.noun('småprat', 'm', 'Smalltalk', 'småpraten', 'småprater', 'småpratene', 'Nordmenn er ikke så glad i småprat.', 'Norweger mögen Smalltalk nicht so sehr.')
L.noun('samtale', 'm', 'Gespräch', 'samtalen', 'samtaler', 'samtalene', 'Det var en hyggelig samtale.', 'Das war ein nettes Gespräch.')
L.noun('tema', 'n', 'Thema', 'temaet', 'temaer', 'temaene', 'Været er et trygt tema.', 'Das Wetter ist ein sicheres Thema.')
L.phrase('enn du?', 'und du?', 'Jeg kommer fra Polen. Enn du?', 'Ich komme aus Polen. Und du?')
L.phrase('hva med deg?', 'und was ist mit dir?', 'Jeg har ferie neste uke. Hva med deg?', 'Ich habe nächste Woche Urlaub. Und du?')
L.phrase('er det ikke?', 'nicht wahr? (bei er)', 'Det er fint her, er det ikke?', 'Es ist schön hier, nicht wahr?')
L.phrase('gjør du ikke?', 'oder nicht? (bei Vollverben)', 'Du liker fisk, gjør du ikke?', 'Du magst Fisch, oder nicht?')
L.adj('pinlig', 'peinlich', 'pinlig', 'pinlige', 'Det var litt pinlig.', 'Das war etwas peinlich.')
L.adj('trygg', 'sicher', 'trygt', 'trygge', 'Det er et trygt tema.', 'Das ist ein sicheres Thema.')
L.noun('stillhet', 'm', 'Stille', 'stillheten', 'stillheter', 'stillhetene', 'Stillhet er ikke pinlig i Norge.', 'Stille ist in Norwegen nicht peinlich.')
L.examples([('Det har vært en lang vinter, har det ikke?', 'Es war ein langer Winter, nicht wahr?'), ('Du har vært i Lofoten, har du ikke?', 'Du warst schon auf den Lofoten, oder nicht?'),
            ('Du spiser ikke kjøtt, gjør du?', 'Du isst kein Fleisch, oder?'), ('Jeg skal på hytta i helga. Enn du?', 'Ich fahre am Wochenende auf die Hütte. Und du?'), ('I Norge er stillhet i en samtale ikke pinlig.', 'In Norwegen ist Stille in einem Gespräch nicht peinlich.')])
L.dialog('Ved kaffemaskinen', 'Zwei Kollegen aus verschiedenen Abteilungen.', ('Bjørn', 'Amira'), [
    ('A', 'For et vær, da! Det har regnet hele uka, har det ikke?', 'Was für ein Wetter! Es hat die ganze Woche geregnet, nicht wahr?'),
    ('B', 'Jo, det er typisk Bergen. Du er ikke herfra, er du?', 'Ja, das ist typisch Bergen. Du bist nicht von hier, oder?'),
    ('A', 'Nei, jeg kommer fra Trondheim. Enn du?', 'Nein, ich komme aus Trondheim. Und du?'),
    ('B', 'Jeg er fra Kairo, men har bodd her i seks år. Du jobber på IT, gjør du ikke?', 'Ich bin aus Kairo, wohne aber seit sechs Jahren hier. Du arbeitest in der IT, oder?'),
    ('A', 'Stemmer. Skal du gjøre noe spesielt i helga?', 'Stimmt. Machst du am Wochenende etwas Besonderes?'),
    ('B', 'Vi skal på konsert. Hva med deg?', 'Wir gehen auf ein Konzert. Und du?')])
L.cw('Det er kaldt i dag, ___ det ikke?', 'Es ist kalt heute, nicht wahr?', ['er', 'gjør', 'har'], 'er', 'B1-halesporsmal')
L.cw('Du bor i Oslo, ___ du ikke?', 'Du wohnst in Oslo, oder nicht?', ['gjør', 'bor', 'er'], 'gjør', 'B1-halesporsmal')
L.cw('Du har ikke bil, ___ du?', 'Du hast kein Auto, oder?', ['har', 'gjør', 'er'], 'har', 'B1-halesporsmal')
L.cw('Hun kan kjøre bil, kan hun ___?', 'Sie kann Auto fahren, oder nicht?', ['ikke', 'da', 'jo'], 'ikke', 'B1-halesporsmal')
L.cw('Jeg kommer fra Polen. ___ du?', 'Ich komme aus Polen. Und du?', ['Enn', 'Men', 'Og hva'], 'Enn', 'B1-halesporsmal')
L.cw('Været er et trygt ___.', 'Das Wetter ist ein sicheres Thema.', ['tema', 'samtale', 'småprat'], 'tema', 'B1-halesporsmal')
L.gap('Du liker kaffe, ___ du ikke?', 'Du magst Kaffee, oder nicht?', 'gjør', 'B1-halesporsmal')
L.gap('Dere har vært i Bergen, ___ dere ikke?', 'Ihr wart schon in Bergen, oder nicht?', 'har', 'B1-halesporsmal')
L.gap('Han spiser ikke fisk, ___ han?', 'Er isst keinen Fisch, oder?', 'gjør', 'B1-halesporsmal')
L.gap('Det var en fin fest, ___ det ikke?', 'Das war ein schönes Fest, nicht wahr?', 'var', 'B1-halesporsmal')
L.fix('Du jobber her, jobber du ikke?', 'Du jobber her, gjør du ikke?', 'word', 'Vollverb → gjør.', 'B1-halesporsmal')
L.fix('Du har ikke tid, har du ikke?', 'Du har ikke tid, har du?', 'extra', 'Verneinter Satz → positive Frage.', 'B1-halesporsmal')
L.tno('Du warst schon in Tromsø, oder nicht?', ['Du har vært i Tromsø, har du ikke?'], 'B1-halesporsmal')
L.tno('Schönes Wetter heute, nicht wahr?', ['Det er fint vær i dag, er det ikke?', 'Det er et fint vær i dag, er det ikke?', 'Fint vær i dag, ikke sant?'], 'B1-halesporsmal')
L.tno('Ich fahre auf die Hütte. Und du?', ['Jeg skal på hytta. Enn du?', 'Jeg skal på hytta. Hva med deg?', 'Jeg drar på hytta. Enn du?'], 'B1-halesporsmal')
L.tde('I Norge er stillhet i en samtale ikke pinlig.', ['In Norwegen ist Stille in einem Gespräch nicht peinlich.'], 'B1-halesporsmal')
L.word_in('Gespräch', 'samtale', None, 'B1-halesporsmal')
L.word_in('peinlich', 'pinlig', None, 'B1-halesporsmal')
L.word_in('Smalltalk', 'småprat', None, 'B1-halesporsmal')
L.listen('Woher kommt Bjørn?', 'Nei, jeg kommer fra Trondheim. Enn du?', ['Aus Trondheim', 'Aus Bergen', 'Aus Kairo'], 'Aus Trondheim')
L.listen('Was macht Amira am Wochenende?', 'Vi skal på konsert.', ['Ein Konzert besuchen', 'Wandern', 'Arbeiten'], 'Ein Konzert besuchen')
L.dict('Det er et fint vær i dag, er det ikke?', 'Schönes Wetter heute, nicht wahr?')
L.dict('Du jobber på sykehuset, gjør du ikke?', 'Du arbeitest im Krankenhaus, oder nicht?')
L.dbuild('Schreibe einen Smalltalk (8 Zeilen) zwischen zwei Eltern beim Abholen im Kindergarten. Benutze mindestens drei Bestätigungsfragen (er det ikke?, gjør du ikke?, har du?) und zwei Gegenfragen.',
          ['er det ikke?', 'gjør du ikke?', 'har du?', 'enn du?', 'hva med deg?'],
          'A: Så kaldt det har blitt, er det ikke?\nB: Ja, minus ti i morges! Du er mora til Emil, er du ikke?\nA: Jo, det stemmer. Og du er faren til Ida?\nB: Ja. Du bor i Storgata, gjør du ikke?\nA: Nei, vi har flyttet til Lia. Enn du?\nB: Vi bor fortsatt i sentrum. Dere har ikke vært på foreldremøtet ennå, har dere?\nA: Nei, ikke ennå. Skal du gå på torsdag?\nB: Ja, det tror jeg. Hva med deg?',
          ['Anhängsel-Fragen korrekt.', 'Natürlicher Gesprächsfluss.'])
L.speak('Det er kaldt i dag, er det ikke? Du bor her, gjør du ikke?', 'Es ist kalt heute, nicht wahr? Du wohnst hier, oder nicht?')
L.save()

# ---------------- L02 aktiv zuhören, reagieren ----------------
L = Lesson('B1-M27-L02', 'Så kjekt! Det mener du ikke!',
           ['Aktiv zuhören und passend reagieren', 'Überraschung, Mitgefühl, Freude und Zweifel ausdrücken', 'Ausrufe mit «så», «for en» und «hvor» bilden'], 'B1-M27-L01')
L.rule('B1-utrop', 'Reagieren und Ausrufe',
       ['Freude: Så kjekt! (Westen) / Så gøy! / Så fint! – Det var godt å høre!',
        'Überraschung: Det mener du ikke! (Das ist nicht dein Ernst!) – Seriøst? – Er det sant? – Nei, nå tuller du! (Du machst Witze!)',
        'Mitgefühl: Å nei! – Så kjipt! (So doof!) – Det var leit å høre. – Stakkars deg! (Du Armer!)',
        'Zweifel: Tror du det? – Jeg vet ikke jeg … – Hmm, det høres litt rart ut.',
        'Ausrufe: Så + Adjektiv: Så flott! – For en/et + Substantiv: For en dag! For et vær! – Hvor + Adjektiv + Satz: Hvor flink du er! (Wie tüchtig du bist!)',
        'Zuhörsignale: Mm. – Ja vel? – Akkurat. – Å ja? – Og så? (Und dann?)'],
       table=(['Gefühl', 'Reaktion'], [['Freude', 'Så kjekt! / Så gøy!'], ['Überraschung', 'Det mener du ikke!'], ['Mitgefühl', 'Det var leit å høre.'], ['Ärger', 'Så kjipt!'], ['Interesse', 'Og så? / Å ja?'], ['Bewunderung', 'Hvor flink du er!']]),
       ex=[('– Jeg har fått jobben! – Så kjekt! Gratulerer!', '– Ich habe die Stelle bekommen! – Wie toll! Glückwunsch!'), ('– Vi skal flytte til Svalbard. – Det mener du ikke!', '– Wir ziehen nach Spitzbergen. – Das ist nicht dein Ernst!'), ('For en utsikt!', 'Was für eine Aussicht!')],
       mistakes=[('For en vær!', 'For et vær!', 'vær ist Neutrum → for et.'), ('Hvor flink er du!', 'Hvor flink du er!', 'Ausruf mit hvor: Nebensatzstellung.'), ('Det er leit å høre. (Vergangenes)', 'Det var leit å høre.', 'Feste Form mit var.')])
L.phrase('så kjekt', 'wie schön, toll', 'Så kjekt at du kom!', 'Wie schön, dass du gekommen bist!')
L.phrase('det mener du ikke', 'das ist nicht dein Ernst', '– Jeg har vunnet! – Det mener du ikke!', '– Ich habe gewonnen! – Das ist nicht dein Ernst!')
L.phrase('det var leit å høre', 'das tut mir leid zu hören', 'Det var leit å høre at du er syk.', 'Es tut mir leid zu hören, dass du krank bist.')
L.phrase('stakkars deg', 'du Arme(r)', 'Stakkars deg, det høres vondt ut.', 'Du Arme, das klingt schmerzhaft.')
L.phrase('nå tuller du', 'du machst Witze', 'Nå tuller du! Har du virkelig gjort det?', 'Du machst Witze! Hast du das wirklich gemacht?')
L.adj('kjip', 'doof, blöd', 'kjipt', 'kjipe', 'Så kjipt at det regner.', 'So blöd, dass es regnet.')
L.adj('gøy', 'lustig, toll', 'gøy', 'gøye', 'Det var kjempegøy!', 'Das war total lustig!')
L.adj('leit', 'schade, traurig', 'leit', 'leite', 'Det er leit at du må gå.', 'Es ist schade, dass du gehen musst.')
L.verb('tulle', 'scherzen, Unsinn machen', 'tuller', 'tullet', 'har tullet', 'Jeg bare tuller!', 'Ich mache nur Spaß!')
L.verb('vinne', 'gewinnen', 'vinner', 'vant', 'har vunnet', 'Hvem vant kampen?', 'Wer hat das Spiel gewonnen?')
L.examples([('Hvor fint dere har det her!', 'Wie schön ihr es hier habt!'), ('For en overraskelse!', 'Was für eine Überraschung!'),
            ('– Bilen min ble stjålet. – Å nei, så kjipt!', '– Mein Auto wurde gestohlen. – Oh nein, wie blöd!'), ('– Og så? Hva sa hun da?', '– Und dann? Was hat sie dann gesagt?'), ('Det var leit å høre at bestemoren din er syk.', 'Es tut mir leid zu hören, dass deine Großmutter krank ist.')])
L.dialog('Nyheter fra helga', 'Zwei Freundinnen treffen sich am Montag.', ('Siri', 'Hanne'), [
    ('A', 'Du, jeg må fortelle deg noe. Jeg har vunnet 50 000 kroner i Lotto!', 'Du, ich muss dir was erzählen. Ich habe 50 000 Kronen im Lotto gewonnen!'),
    ('B', 'Nei, nå tuller du! Det mener du ikke!', 'Nein, du machst Witze! Das ist nicht dein Ernst!'),
    ('A', 'Jo, seriøst! Men samme dag ble sykkelen min stjålet.', 'Doch, ehrlich! Aber am selben Tag wurde mein Fahrrad gestohlen.'),
    ('B', 'Å nei, så kjipt! Og så?', 'Oh nein, wie blöd! Und dann?'),
    ('A', 'Så kjøpte jeg en ny el-sykkel for gevinsten.', 'Dann habe ich mir von dem Gewinn ein neues E-Bike gekauft.'),
    ('B', 'For en helg! Hvor heldig du er!', 'Was für ein Wochenende! Was für ein Glück du hast!')])
L.cw('For ___ vær!', 'Was für ein Wetter!', ['et', 'en', 'ei'], 'et', 'B1-utrop')
L.cw('For ___ dag!', 'Was für ein Tag!', ['en', 'et', 'ei'], 'en', 'B1-utrop')
L.cw('Hvor flink du ___!', 'Wie tüchtig du bist!', ['er', 'være', 'ble'], 'er', 'B1-utrop')
L.cw('Det var ___ å høre.', 'Das tut mir leid zu hören.', ['leit', 'kjekt', 'gøy'], 'leit', 'B1-utrop')
L.cw('Nå ___ du!', 'Du machst Witze!', ['tuller', 'mener', 'tenker'], 'tuller', 'B1-utrop')
L.cw('Hvem ___ kampen i går?', 'Wer hat gestern das Spiel gewonnen?', ['vant', 'vinnet', 'vunnet'], 'vant', 'B1-utrop')
L.cont('Jeg har fått fast jobb!', 'Ich habe eine feste Stelle bekommen!', ['Så kjekt! Gratulerer!', 'Stakkars deg!', 'Det var leit å høre.'], 'Så kjekt! Gratulerer!', rule='B1-utrop')
L.cont('Jeg brakk foten på skitur.', 'Ich habe mir beim Skifahren den Fuß gebrochen.', ['Å nei, stakkars deg!', 'Så gøy!', 'For en utsikt!'], 'Å nei, stakkars deg!', rule='B1-utrop')
L.cont('Vi skal gifte oss i Las Vegas i morgen!', 'Wir heiraten morgen in Las Vegas!', ['Det mener du ikke!', 'Det var leit å høre.', 'Så kjipt!'], 'Det mener du ikke!', rule='B1-utrop')
L.fix('For en vær det er i dag!', 'For et vær det er i dag!', 'gender', 'et vær.', 'B1-utrop')
L.fix('Hvor fin er utsikten!', 'Hvor fin utsikten er!', 'order', 'Ausruf mit hvor: Subjekt vor Verb.', 'B1-utrop')
L.vconj('vinne – Präteritum', 'unregelmäßig', ['vant'], 'B1-utrop')
L.vconj('vinne – Perfekt', 'unregelmäßig', ['har vunnet'], 'B1-utrop')
L.tno('Was für eine Überraschung!', ['For en overraskelse!'], 'B1-utrop')
L.tno('Wie schön ihr es habt!', ['Hvor fint dere har det!', 'Så fint dere har det!'], 'B1-utrop')
L.tno('Ich mache nur Spaß!', ['Jeg bare tuller!', 'Jeg tuller bare!'], 'B1-utrop')
L.tde('Det var leit å høre at bestemoren din er syk.', ['Es tut mir leid zu hören, dass deine Großmutter krank ist.'], 'B1-utrop')
L.word_in('doof, blöd', 'kjip', None, 'B1-utrop')
L.word_in('gewinnen', 'vinne', None, 'B1-utrop')
L.listen('Was hat Siri gewonnen?', 'Jeg har vunnet 50 000 kroner i Lotto!', ['50 000 Kronen', '5 000 Kronen', 'Ein Fahrrad'], '50 000 Kronen')
L.listen('Was hat sie gekauft?', 'Så kjøpte jeg en ny el-sykkel for gevinsten.', ['Ein E-Bike', 'Ein Auto', 'Eine Reise'], 'Ein E-Bike')
L.dict('For en overraskelse!', 'Was für eine Überraschung!')
L.dict('Det var leit å høre at du er syk.', 'Es tut mir leid zu hören, dass du krank bist.')
L.open('Reagiere auf jede Nachricht mit einer passenden Reaktion und einer Nachfrage: 1. «Vi skal ha baby i mai!» 2. «Jeg mistet lommeboka på bussen.» 3. «Jeg har sagt opp jobben og skal seile jorda rundt.» 4. «Jeg bestod førerprøven!»',
       ['så kjekt', 'å nei', 'det mener du ikke', 'og så?', 'hvor …!'],
       '1. Så kjekt! Gratulerer! Vet dere om det blir gutt eller jente? 2. Å nei, så kjipt! Har du ringt til busselskapet? 3. Det mener du ikke! Hvor lenge skal du være borte? 4. Så flott! Hvor flink du er! Skal du kjøpe bil nå?',
       ['Passende Reaktionen.', 'Nachfragen.'])
L.speak('Det mener du ikke! For en overraskelse!', 'Das ist nicht dein Ernst! Was für eine Überraschung!')
L.save()

# ---------------- L03 Gespräch steuern ----------------
L = Lesson('B1-M27-L03', 'Apropos …: ein Gespräch lenken',
           ['Das Thema wechseln und zum Thema zurückkehren', 'Ein Gespräch höflich beenden', 'Sich verabreden und verabschieden'], 'B1-M27-L02')
L.rule('B1-samtalestyring', 'Gespräche lenken',
       ['Themenwechsel: Apropos … (Apropos …) – Forresten … (Übrigens …) – Det minner meg om … (Das erinnert mich an …) – Noe helt annet: …',
        'Zurück zum Thema: For å komme tilbake til … – Hvor var vi? – Som jeg sa …',
        'Beenden: Nei, nå må jeg komme meg av gårde. – Jeg må dessverre stikke. – Det var hyggelig å prate med deg! – Vi snakkes!',
        'Verabreden: Skal vi ta en kaffe en dag? – Vi får ta det en annen gang. – Jeg sender deg en melding.',
        'Wortstellung: forresten und apropos am Satzanfang → Inversion: Forresten HAR jeg fått ny jobb.'],
       table=(['Funktion', 'Ausdruck'], [['Themenwechsel', 'Forresten … / Apropos …'], ['Assoziation', 'Det minner meg om …'], ['Zurück', 'For å komme tilbake til …'], ['Beenden', 'Nå må jeg komme meg av gårde.'], ['Verabschieden', 'Det var hyggelig å prate med deg!'], ['Später', 'Vi får ta det en annen gang.']]),
       ex=[('Forresten, har du hørt at Kari skal flytte?', 'Übrigens, hast du gehört, dass Kari umzieht?'), ('Apropos ferie – hvor skal dere i sommer?', 'Apropos Urlaub – wohin fahrt ihr im Sommer?'), ('Nei, nå må jeg komme meg av gårde. Vi snakkes!', 'So, jetzt muss ich los. Bis bald!')],
       mistakes=[('Forresten jeg har fått ny jobb.', 'Forresten har jeg fått ny jobb.', 'Inversion nach forresten.'), ('Jeg må gå av gårde.', 'Jeg må komme meg av gårde.', 'Feste Wendung.'), ('Det minner meg av …', 'Det minner meg om …', 'minne om.')])
L.word('forresten', 'übrigens', 'adv', 'Forresten, jeg så broren din i går.', 'Übrigens, ich habe gestern deinen Bruder gesehen.')
L.word('apropos', 'apropos, was … betrifft', 'adv', 'Apropos mat – har du spist?', 'Apropos Essen – hast du gegessen?')
L.verb('minne om', 'erinnern an', 'minner om', 'minnet om', 'har minnet om', 'Det minner meg om barndommen.', 'Das erinnert mich an meine Kindheit.')
L.verb('prate', 'plaudern', 'prater', 'pratet', 'har pratet', 'Vi pratet i flere timer.', 'Wir plauderten mehrere Stunden.')
L.verb('stikke', 'abhauen, schnell gehen (ugs.)', 'stikker', 'stakk', 'har stukket', 'Jeg må stikke nå.', 'Ich muss jetzt los.')
L.phrase('komme seg av gårde', 'losgehen, sich auf den Weg machen', 'Nå må vi komme oss av gårde.', 'Jetzt müssen wir los.')
L.phrase('vi snakkes', 'bis bald, wir hören voneinander', 'Ha det, vi snakkes!', 'Tschüss, bis bald!')
L.phrase('en annen gang', 'ein andermal', 'Vi får ta det en annen gang.', 'Das machen wir ein andermal.')
L.phrase('hvor var vi', 'wo waren wir', 'Unnskyld, hvor var vi?', 'Entschuldigung, wo waren wir?')
L.noun('avtale', 'm', 'Verabredung, Vereinbarung', 'avtalen', 'avtaler', 'avtalene', 'Da er det en avtale!', 'Dann ist das abgemacht!')
L.examples([('Det minner meg om da vi var på Kreta.', 'Das erinnert mich an damals, als wir auf Kreta waren.'), ('For å komme tilbake til det du sa om jobben …', 'Um auf das zurückzukommen, was du über die Arbeit gesagt hast …'),
            ('Skal vi ta en kaffe en dag?', 'Sollen wir mal einen Kaffee trinken?'), ('Jeg må dessverre stikke, bussen går snart.', 'Ich muss leider los, der Bus fährt gleich.'), ('Det var hyggelig å prate med deg!', 'Es war schön, mit dir zu plaudern!')])
L.dialog('Møtet på butikken', 'Zwei alte Bekannte treffen sich zufällig.', ('Geir', 'Marta'), [
    ('A', 'Nei, er det deg, Marta! Lenge siden!', 'Nein, bist du es, Marta! Lange nicht gesehen!'),
    ('B', 'Hei, Geir! Ja, det må være to år siden. Hvordan går det med jobben?', 'Hallo, Geir! Ja, das muss zwei Jahre her sein. Wie läuft es mit der Arbeit?'),
    ('A', 'Bra, jeg har begynt i et nytt firma. Forresten, har du hørt at Lise skal gifte seg?', 'Gut, ich habe in einer neuen Firma angefangen. Übrigens, hast du gehört, dass Lise heiratet?'),
    ('B', 'Nei! Apropos bryllup – vi var i et bryllup i Hellas i sommer. Det minner meg om at jeg må vise deg bildene.', 'Nein! Apropos Hochzeit – wir waren im Sommer auf einer Hochzeit in Griechenland. Da fällt mir ein, dass ich dir die Bilder zeigen muss.'),
    ('A', 'Gjerne! Men nå må jeg dessverre komme meg av gårde. Skal vi ta en kaffe en dag?', 'Gern! Aber jetzt muss ich leider los. Sollen wir mal einen Kaffee trinken?'),
    ('B', 'Ja, gjerne! Jeg sender deg en melding. Det var hyggelig å prate med deg. Vi snakkes!', 'Ja, gern! Ich schicke dir eine Nachricht. Es war schön, mit dir zu plaudern. Bis bald!')])
L.cw('___, har du hørt at Kari skal flytte?', 'Übrigens, hast du gehört, dass Kari umzieht?', ['Forresten', 'Apropos at', 'Dessuten'], 'Forresten', 'B1-samtalestyring')
L.cw('Det minner meg ___ barndommen.', 'Das erinnert mich an die Kindheit.', ['om', 'på', 'av'], 'om', 'B1-samtalestyring')
L.cw('Nå må jeg komme meg av ___.', 'Jetzt muss ich los.', ['gårde', 'garde', 'gang'], 'gårde', 'B1-samtalestyring')
L.cw('Vi får ta det en annen ___.', 'Das machen wir ein andermal.', ['gang', 'tid', 'dag'], 'gang', 'B1-samtalestyring')
L.cw('Det var hyggelig å ___ med deg!', 'Es war schön, mit dir zu plaudern!', ['prate', 'tulle', 'stikke'], 'prate', 'B1-samtalestyring')
L.cw('Ha det, vi ___!', 'Tschüss, bis bald!', ['snakkes', 'snakker', 'snakket'], 'snakkes', 'B1-samtalestyring')
L.build('Übrigens habe ich eine neue Stelle bekommen.', 'Forresten har jeg fått ny jobb .', ['jeg har'], 'B1-samtalestyring')
L.build('Das erinnert mich an den Urlaub.', 'Det minner meg om ferien .', ['på'], 'B1-samtalestyring')
L.fix('Forresten jeg så Per i går.', 'Forresten så jeg Per i går.', 'order', 'Inversion nach forresten.', 'B1-samtalestyring')
L.fix('Det minner meg på sommeren.', 'Det minner meg om sommeren.', 'preposition', 'minne om.', 'B1-samtalestyring')
L.fix('Nå må jeg gå meg av gårde.', 'Nå må jeg komme meg av gårde.', 'word', 'komme seg av gårde.', 'B1-samtalestyring')
L.vconj('stikke – Präteritum', 'unregelmäßig', ['stakk'], 'B1-samtalestyring')
L.tno('Sollen wir mal einen Kaffee trinken?', ['Skal vi ta en kaffe en dag?', 'Skal vi ta en kaffe snart?'], 'B1-samtalestyring')
L.tno('Entschuldigung, wo waren wir?', ['Unnskyld, hvor var vi?'], 'B1-samtalestyring')
L.tno('Ich muss leider los.', ['Jeg må dessverre stikke.', 'Jeg må dessverre gå.', 'Jeg må dessverre komme meg av gårde.'], 'B1-samtalestyring')
L.tde('For å komme tilbake til det du sa om jobben …', ['Um auf das zurückzukommen, was du über die Arbeit gesagt hast …'], 'B1-samtalestyring')
L.word_in('übrigens', 'forresten', None, 'B1-samtalestyring')
L.word_in('plaudern', 'prate', None, 'B1-samtalestyring')
L.word_in('Verabredung', 'avtale', None, 'B1-samtalestyring')
L.listen('Wie lange haben sich Geir und Marta nicht gesehen?', 'Ja, det må være to år siden.', ['Etwa zwei Jahre', 'Zwei Monate', 'Zehn Jahre'], 'Etwa zwei Jahre')
L.listen('Wo war Marta auf einer Hochzeit?', 'Vi var i et bryllup i Hellas i sommer.', ['In Griechenland', 'In Italien', 'In Norwegen'], 'In Griechenland')
L.dict('Forresten, har du hørt at Kari skal flytte?', 'Übrigens, hast du gehört, dass Kari umzieht?')
L.dict('Nei, nå må jeg komme meg av gårde. Vi snakkes!', 'So, jetzt muss ich los. Bis bald!')
L.dbuild('Schreibe ein Gespräch (8–10 Zeilen) zwischen zwei Nachbarn im Treppenhaus. Es soll begrüßen, Smalltalk, einen Themenwechsel mit «forresten» oder «apropos», eine Verabredung und einen höflichen Abschluss enthalten.',
          ['forresten', 'apropos', 'det minner meg om', 'skal vi …', 'nå må jeg komme meg av gårde', 'vi snakkes'],
          'A: Hei, Tor! Fint å se deg.\nB: Hei! Så varmt det er i dag, er det ikke?\nA: Jo, endelig sommer. Skal dere noe i ferien?\nB: Vi skal til Lofoten. Det minner meg om at jeg må kjøpe nytt telt.\nA: Apropos telt – vi har et som vi ikke bruker. Du kan låne det.\nB: Så snilt! Forresten, kommer du på grillfesten i gården på lørdag?\nA: Ja, gjerne. Skal vi ta med salat?\nB: Supert. Nei, nå må jeg komme meg av gårde. Vi snakkes!\nA: Ha det bra!',
          ['Themenwechsel.', 'Höflicher Abschluss.', 'Inversion korrekt.'])
L.speak('Forresten har jeg fått ny jobb. Nå må jeg komme meg av gårde – vi snakkes!', 'Übrigens habe ich eine neue Stelle. Jetzt muss ich los – bis bald!')
L.save()
