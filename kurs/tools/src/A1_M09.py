import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Kongruenz ----------------
L = Lesson('A1-M09-L01', 'Adjektive: stor, stort, store',
           ['Adjektive an Geschlecht und Zahl anpassen', 'Adjektive vor dem Substantiv und nach «er» benutzen'], 'A1-M08-L04')
L.rule('A1-adj-samsvar', 'Die drei Formen',
       ['Das Adjektiv richtet sich nach dem Substantiv – in der unbestimmten Form gilt:',
        'en- und ei-Wörter: Grundform (en stor bil, ei stor dør). et-Wörter: + t (et stort hus). Plural: + e (store biler, store hus).',
        'Das gilt auch nach «er»: Bilen er stor. Huset er stort. Bilene er store.',
        'Nach «det er» steht oft die t-Form: Det er kaldt. Det er fint.'],
       formula='en stor bil · et stort hus · store biler',
       table=(['', 'en/ei', 'et', 'Plural'], [['groß', 'stor', 'stort', 'store'], ['neu', 'ny', 'nytt', 'nye'], ['schön', 'fin', 'fint', 'fine'],
                                             ['billig', 'billig', 'billig', 'billige'], ['teuer', 'dyr', 'dyrt', 'dyre']]),
       ex=[('Vi har en stor hage.', 'Wir haben einen großen Garten.'), ('Huset er stort.', 'Das Haus ist groß.'), ('Bøkene er nye.', 'Die Bücher sind neu.')],
       mistakes=[('et stor hus', 'et stort hus', 'et-Wort: Adjektiv + t.'), ('Bilene er stor.', 'Bilene er store.', 'Plural: + e.')])
L.rule('A1-adj-unntak', 'Ausnahmen bei -t',
       ['Adjektive auf -ig und -sk bekommen kein -t: et billig hus, et norsk ord.',
        'Endet das Adjektiv auf Vokal, wird oft -tt angehängt: ny → nytt, blå → blått.',
        'Endet es auf -t, ändert sich nichts: et kort brev, et søtt barn (søt → søtt).'],
       ex=[('et norsk ord', 'ein norwegisches Wort'), ('et nytt år', 'ein neues Jahr'), ('Godt nytt år!', 'Frohes neues Jahr!')],
       mistakes=[('et norskt ord', 'et norsk ord', 'Adjektive auf -sk: kein -t.'), ('et nyt år', 'et nytt år', 'Nach Vokal: -tt.')])
L.adj('stor', 'groß', 'stort', 'store', 'Vi har en stor hage.', 'Wir haben einen großen Garten.')
L.adj('ny', 'neu', 'nytt', 'nye', 'Jeg har en ny telefon.', 'Ich habe ein neues Handy.')
L.adj('fin', 'schön, fein', 'fint', 'fine', 'Det er et fint hus.', 'Das ist ein schönes Haus.')
L.adj('dyr', 'teuer', 'dyrt', 'dyre', 'Norge er et dyrt land.', 'Norwegen ist ein teures Land.')
L.adj('billig', 'billig', 'billig', 'billige', 'Bussen er billig.', 'Der Bus ist billig.')
L.adj('norsk', 'norwegisch', 'norsk', 'norske', 'Det er et norsk ord.', 'Das ist ein norwegisches Wort.')
L.adj('god', 'gut', 'godt', 'gode', 'Det er et godt eple.', 'Das ist ein guter Apfel.')
L.adj('dårlig', 'schlecht', 'dårlig', 'dårlige', 'Været er dårlig.', 'Das Wetter ist schlecht.')
L.adj('lett', 'leicht', 'lett', 'lette', 'Oppgaven er lett.', 'Die Aufgabe ist leicht.')
L.adj('vanskelig', 'schwierig', 'vanskelig', 'vanskelige', 'Norsk er ikke vanskelig.', 'Norwegisch ist nicht schwierig.')
L.adj('interessant', 'interessant', 'interessant', 'interessante', 'Det er en interessant bok.', 'Das ist ein interessantes Buch.')
L.mass('vær', 'et', 'Wetter', 'Været er fint i dag.', 'Das Wetter ist heute schön.')
L.examples([('Jeg har en ny jobb.', 'Ich habe eine neue Arbeit.'), ('Det er et stort og fint hus.', 'Das ist ein großes und schönes Haus.'),
            ('Bilene er dyre i Norge.', 'Autos sind in Norwegen teuer.'), ('Det er et norsk ord.', 'Das ist ein norwegisches Wort.'),
            ('Godt nytt år!', 'Frohes neues Jahr!')])
L.dialog('Den nye leiligheten', 'Nina zeigt ihrer Mutter die neue Wohnung.', ('Mor', 'Nina'), [
    ('A', 'Så fin leilighet! Er den ny?', 'Was für eine schöne Wohnung! Ist sie neu?'),
    ('B', 'Ja, huset er helt nytt.', 'Ja, das Haus ist ganz neu.'),
    ('A', 'Og stua er stor. Er den dyr?', 'Und das Wohnzimmer ist groß. Ist sie teuer?'),
    ('B', 'Litt dyr, men kjøkkenet er moderne og vinduene er store.', 'Etwas teuer, aber die Küche ist modern und die Fenster sind groß.'),
    ('A', 'Det er et godt kjøp!', 'Das ist ein guter Kauf!')])
L.cw('Vi har et ___ hus.', 'Wir haben ein großes Haus.', ['stort', 'stor', 'store'], 'stort', 'A1-adj-samsvar')
L.cw('Bilene er ___.', 'Die Autos sind neu.', ['nye', 'ny', 'nytt'], 'nye', 'A1-adj-samsvar')
L.cw('Det er et ___ ord.', 'Das ist ein norwegisches Wort.', ['norsk', 'norskt', 'norske'], 'norsk', 'A1-adj-unntak', 'Adjektive auf -sk bekommen kein -t.')
L.cw('Godt ___ år!', 'Frohes neues Jahr!', ['nytt', 'nyt', 'ny'], 'nytt', 'A1-adj-unntak')
L.cw('Oppgavene er ___.', 'Die Aufgaben sind schwierig.', ['vanskelige', 'vanskelig', 'vanskeligt'], 'vanskelige', 'A1-adj-samsvar')
L.adjf('et (dyr) hotell', 'Setze das Adjektiv in die richtige Form.', ['et dyrt hotell', 'dyrt'], 'A1-adj-samsvar')
L.adjf('to (fin) dager', 'Setze das Adjektiv in die richtige Form.', ['to fine dager', 'fine'], 'A1-adj-samsvar')
L.adjf('en (billig) jakke', 'Setze das Adjektiv in die richtige Form.', ['en billig jakke', 'billig'], 'A1-adj-samsvar')
L.adjf('et (god) spørsmål', 'Setze das Adjektiv in die richtige Form.', ['et godt spørsmål', 'godt'], 'A1-adj-samsvar')
L.tno('Das ist ein gutes Buch.', ['Det er ei god bok.', 'Det er en god bok.'], 'A1-adj-samsvar', [('godt bok', 'form', '«bok» ist ein ei-Wort: god bok.')])
L.tno('Das Haus ist groß.', 'Huset er stort.', 'A1-adj-samsvar', [('huset er stor', 'form', 'et-Wort: stort.')])
L.tno('Die Fenster sind groß.', 'Vinduene er store.', 'A1-adj-samsvar')
L.fix('Det er et norskt ord.', 'Det er et norsk ord.', 'form', 'Adjektive auf -sk: kein -t.', 'A1-adj-unntak')
L.fix('Barna er glad.', 'Barna er glade.', 'form', 'Plural: + e.', 'A1-adj-samsvar')
L.listen('Wie ist die Wohnung?', 'Litt dyr, men kjøkkenet er moderne og vinduene er store.', ['Etwas teuer, mit großen Fenstern', 'Billig und klein', 'Alt und dunkel'], 'Etwas teuer, mit großen Fenstern')
L.dict('Det er et stort og fint hus.', 'Das ist ein großes und schönes Haus.')
L.dict('Bilene er dyre i Norge.', 'Autos sind in Norwegen teuer.')
L.describe('Beschreibe deine Wohnung oder dein Haus mit mindestens 5 Adjektiven.',
           ['stor', 'liten', 'ny', 'gammel', 'fin', 'lys', 'mørk', 'billig', 'dyr'],
           ['Jeg bor i en liten leilighet.', 'Leiligheten er ny og lys.', 'Kjøkkenet er lite, men fint.', 'Vinduene er store.', 'Husleia er ikke billig.'],
           ['et-Wort: Adjektiv + t.', 'Plural: Adjektiv + e.', '-ig/-sk ohne t.'])
L.speak('Så fin leilighet! Er den ny?', 'Was für eine schöne Wohnung! Ist sie neu?')
L.save()

# ---------------- L02 Farben ----------------
L = Lesson('A1-M09-L02', 'Farben',
           ['Die Farben kennen', 'Farben an das Substantiv anpassen', 'Nach der Farbe fragen'], 'A1-M09-L01')
L.rule('A1-farger', 'Farben als Adjektive',
       ['Frage: Hvilken farge har bilen? (Welche Farbe hat das Auto?) – Den er rød.',
        'Farben verhalten sich wie andere Adjektive: en rød bil, et rødt hus, røde biler.',
        'Besonders: blå, grå: et blått hus, grå biler (Plural ohne -e). rosa, lilla, oransje ändern sich nie.',
        '«lys-» und «mørk-» vorn: lyseblå (hellblau), mørkegrønn (dunkelgrün).'],
       table=(['', 'en/ei', 'et', 'Plural'], [['rot', 'rød', 'rødt', 'røde'], ['grün', 'grønn', 'grønt', 'grønne'], ['gelb', 'gul', 'gult', 'gule'],
                                             ['blau', 'blå', 'blått', 'blå'], ['grau', 'grå', 'grått', 'grå'], ['schwarz', 'svart', 'svart', 'svarte'],
                                             ['weiß', 'hvit', 'hvitt', 'hvite'], ['rosa', 'rosa', 'rosa', 'rosa']]),
       ex=[('Huset vårt er rødt.', 'Unser Haus ist rot.'), ('Hun har en grønn jakke.', 'Sie hat eine grüne Jacke.'), ('Himmelen er blå.', 'Der Himmel ist blau.')],
       mistakes=[('et rød hus', 'et rødt hus', 'et-Wort: rødt.'), ('grønne (für et grønn hus)', 'et grønt hus', 'Doppel-n fällt vor -t weg: grønt.')])
L.noun('farge', 'en', 'Farbe', 'fargen', 'farger', 'fargene', 'Hvilken farge liker du?', 'Welche Farbe magst du?')
L.adj('rød', 'rot', 'rødt', 'røde', 'Mange hus i Norge er røde.', 'Viele Häuser in Norwegen sind rot.')
L.adj('grønn', 'grün', 'grønt', 'grønne', 'Gresset er grønt.', 'Das Gras ist grün.')
L.adj('gul', 'gelb', 'gult', 'gule', 'Hun har en gul kjole.', 'Sie hat ein gelbes Kleid.')
L.adj('grå', 'grau', 'grått', 'grå', 'Himmelen er grå i dag.', 'Der Himmel ist heute grau.')
L.adj('svart', 'schwarz', 'svart', 'svarte', 'Katten er svart.', 'Die Katze ist schwarz.')
L.adj('hvit', 'weiß', 'hvitt', 'hvite', 'Snøen er hvit.', 'Der Schnee ist weiß.')
L.word('rosa', 'rosa', 'adjective', 'Hun har en rosa sykkel.', 'Sie hat ein rosa Fahrrad.')
L.word('oransje', 'orange', 'adjective', 'Appelsinen er oransje.', 'Die Orange ist orange.')
L.noun('kjole', 'en', 'Kleid', 'kjolen', 'kjoler', 'kjolene', 'Kjolen er rød.', 'Das Kleid ist rot.')
L.noun('genser', 'en', 'Pullover', 'genseren', 'gensere', 'genserne', 'Jeg har en blå genser.', 'Ich habe einen blauen Pullover.')
L.noun('himmel', 'en', 'Himmel', 'himmelen', 'himler', 'himlene', 'Himmelen er blå.', 'Der Himmel ist blau.')
L.mass('gress', 'et', 'Gras', 'Gresset er grønt.', 'Das Gras ist grün.')
L.examples([('Hvilken farge har bilen din? – Den er svart.', 'Welche Farbe hat dein Auto? – Es ist schwarz.'), ('Jeg har en blå genser og et hvitt skjerf.', 'Ich habe einen blauen Pullover und einen weißen Schal.'),
            ('Mange hus i Norge er røde eller gule.', 'Viele Häuser in Norwegen sind rot oder gelb.'), ('Hun liker grønne farger.', 'Sie mag grüne Farben.')])
L.dialog('I klesbutikken', 'Elin sucht einen Pullover.', ('Selger', 'Elin'), [
    ('A', 'Kan jeg hjelpe deg?', 'Kann ich dir helfen?'),
    ('B', 'Ja, jeg ser etter en genser.', 'Ja, ich suche einen Pullover.'),
    ('A', 'Hvilken farge liker du?', 'Welche Farbe magst du?'),
    ('B', 'Blå eller grønn. Ikke svart.', 'Blau oder grün. Nicht schwarz.'),
    ('A', 'Hva med denne? Den er mørkeblå.', 'Wie wäre es mit diesem? Er ist dunkelblau.'),
    ('B', 'Den er fin! Har dere den i medium?', 'Der ist schön! Habt ihr ihn in Medium?')])
L.cw('Huset vårt er ___.', 'Unser Haus ist rot.', ['rødt', 'rød', 'røde'], 'rødt', 'A1-farger')
L.cw('Jeg har en ___ jakke.', 'Ich habe eine grüne Jacke.', ['grønn', 'grønt', 'grønne'], 'grønn', 'A1-farger')
L.cw('Bilene er ___.', 'Die Autos sind grau.', ['grå', 'gråe', 'grått'], 'grå', 'A1-farger', 'blå und grå bleiben im Plural gleich.')
L.cw('Snøen er ___.', 'Der Schnee ist weiß.', ['hvit', 'hvitt', 'hvite'], 'hvit', 'A1-farger')
L.adjf('et (blå) hus', 'Setze die Farbe in die richtige Form.', ['et blått hus', 'blått'], 'A1-farger')
L.adjf('(svart) sko', 'Plural', ['svarte sko', 'svarte'], 'A1-farger')
L.adjf('et (gul) eple', 'Setze die Farbe in die richtige Form.', ['et gult eple', 'gult'], 'A1-farger')
L.tno('Welche Farbe hat dein Auto?', ['Hvilken farge har bilen din?', 'Hvilken farge er bilen din?'], 'A1-farger')
L.tno('Die Katze ist schwarz und weiß.', 'Katten er svart og hvit.', 'A1-farger')
L.tno('Ich habe einen gelben Pullover.', 'Jeg har en gul genser.', 'A1-farger')
L.fix('Han har et grønn skjerf.', 'Han har et grønt skjerf.', 'form', 'et-Wort: grønt (ein n fällt weg).', 'A1-farger')
L.listen('Welche Farben mag Elin?', 'Blå eller grønn. Ikke svart.', ['Blau oder grün', 'Schwarz', 'Rot oder gelb'], 'Blau oder grün')
L.listen('Welche Farbe hört du?', 'oransje', ['Orange', 'Rosa', 'Grau'], 'Orange')
L.dict('Mange hus i Norge er røde.', 'Viele Häuser in Norwegen sind rot.')
L.describe('Was trägst du heute? Beschreibe deine Kleidung mit Farben (3–4 Sätze).',
           ['Jeg har på meg …', 'en genser', 'en jakke', 'et skjerf', 'sko', 'bukse'],
           ['I dag har jeg på meg en blå genser.', 'Buksa er svart.', 'Skoene mine er hvite.', 'Jakka er grønn.'],
           ['Farbe passt zum Substantiv (et blått skjerf, hvite sko).', 'blå/grå im Plural ohne -e.', 'Sätze mit Verb an zweiter Stelle.'])
L.speak('Hvilken farge har bilen din?', 'Welche Farbe hat dein Auto?')
L.save()

# ---------------- L03 Größe und Gegenstände beschreiben ----------------
L = Lesson('A1-M09-L03', 'Größe, Form und Material',
           ['Gegenstände genau beschreiben', 'liten / lita / lite / små benutzen', 'Mehrere Adjektive kombinieren'], 'A1-M09-L02')
L.rule('A1-liten', 'Das unregelmäßige «liten»',
       ['«liten» (klein) hat vier Formen: en liten bil, ei lita bok (auch: en liten bok), et lite hus, små hus.',
        'Im Plural heißt es «små» – ein ganz anderes Wort.'],
       table=(['en', 'ei', 'et', 'Plural'], [['liten', 'lita', 'lite', 'små']]),
       ex=[('Vi har en liten leilighet.', 'Wir haben eine kleine Wohnung.'), ('Det er et lite problem.', 'Das ist ein kleines Problem.'), ('Barna er små.', 'Die Kinder sind klein.')],
       mistakes=[('et liten hus', 'et lite hus', 'et-Wort: lite.'), ('litene barn', 'små barn', 'Plural: små.')])
L.rule('A1-beskrive-ting', 'Form, Material, Zustand',
       ['Form: rund (rund), firkantet (eckig), lang, kort, bred (breit), smal (schmal).',
        'Material oft mit «av»: et bord av tre (ein Tisch aus Holz), en ring av gull.',
        'Mehrere Adjektive bekommen alle dieselbe Endung: et stort, rundt bord.'],
       ex=[('Bordet er rundt og laget av tre.', 'Der Tisch ist rund und aus Holz.'), ('Jeg leter etter en liten, svart veske.', 'Ich suche eine kleine, schwarze Tasche.')])
L.adj('liten', 'klein', 'lite', 'små', 'Vi har en liten hund.', 'Wir haben einen kleinen Hund.', fem='lita', definite='lille')
L.adj('rund', 'rund', 'rundt', 'runde', 'Bordet er rundt.', 'Der Tisch ist rund.')
L.adj('tung', 'schwer', 'tungt', 'tunge', 'Kofferten er tung.', 'Der Koffer ist schwer.')
L.adj('bred', 'breit', 'bredt', 'brede', 'Senga er bred.', 'Das Bett ist breit.')
L.adj('smal', 'schmal', 'smalt', 'smale', 'Gata er smal.', 'Die Straße ist schmal.')
L.adj('myk', 'weich', 'mykt', 'myke', 'Puta er myk.', 'Das Kissen ist weich.')
L.adj('hard', 'hart', 'hardt', 'harde', 'Stolen er hard.', 'Der Stuhl ist hart.')
L.adj('gammel', 'alt', 'gammelt', 'gamle', 'Huset er gammelt.', 'Das Haus ist alt.')
L.mass('tre', 'et', 'Holz', 'Bordet er av tre.', 'Der Tisch ist aus Holz.', note='et tre = auch «Baum» (Plural trær).')
L.mass('plast', 'en', 'Plastik', 'Koppen er av plast.', 'Der Becher ist aus Plastik.')
L.noun('koffert', 'en', 'Koffer', 'kofferten', 'kofferter', 'koffertene', 'Kofferten min er blå.', 'Mein Koffer ist blau.')
L.noun('seng', 'ei', 'Bett', 'senga', 'senger', 'sengene', 'Senga er stor.', 'Das Bett ist groß.')
L.noun('ting', 'en', 'Ding, Sache', 'tingen', 'ting', 'tingene', 'Jeg har mange ting.', 'Ich habe viele Sachen.')
L.verb('lete etter', 'suchen', 'leter etter', 'lette etter', 'har lett etter', 'Jeg leter etter nøkkelen.', 'Ich suche den Schlüssel.')
L.verb('miste', 'verlieren', 'mister', 'mistet', 'har mistet', 'Jeg har mistet kofferten min.', 'Ich habe meinen Koffer verloren.')
L.examples([('Vi har en liten, gammel bil.', 'Wir haben ein kleines, altes Auto.'), ('Det er et lite problem.', 'Das ist ein kleines Problem.'),
            ('Barna er små.', 'Die Kinder sind klein.'), ('Bordet er rundt og laget av tre.', 'Der Tisch ist rund und aus Holz.'),
            ('Kofferten er stor og tung.', 'Der Koffer ist groß und schwer.')])
L.dialog('Hittegods', 'Ein Reisender sucht seinen Koffer am Flughafen.', ('Reisende', 'Ansatt'), [
    ('A', 'Hei. Jeg har mistet kofferten min.', 'Hallo. Ich habe meinen Koffer verloren.'),
    ('B', 'Hvordan ser den ut?', 'Wie sieht er aus?'),
    ('A', 'Den er stor og svart, med et lite, rødt merke.', 'Er ist groß und schwarz, mit einem kleinen, roten Anhänger.'),
    ('B', 'Er den av plast?', 'Ist er aus Plastik?'),
    ('A', 'Ja, og den er ganske tung.', 'Ja, und er ist ziemlich schwer.'),
    ('B', 'Et øyeblikk … Er det denne?', 'Einen Moment … Ist es dieser?')])
L.cw('Vi har et ___ hus.', 'Wir haben ein kleines Haus.', ['lite', 'liten', 'små'], 'lite', 'A1-liten')
L.cw('Barna er ___.', 'Die Kinder sind klein.', ['små', 'lite', 'litene'], 'små', 'A1-liten')
L.cw('Det er en ___ hund.', 'Das ist ein kleiner Hund.', ['liten', 'lite', 'små'], 'liten', 'A1-liten')
L.cw('Bordet er ___.', 'Der Tisch ist rund.', ['rundt', 'rund', 'runde'], 'rundt', 'A1-beskrive-ting')
L.adjf('et (gammel) hus', 'Richtige Form', ['et gammelt hus', 'gammelt'], 'A1-beskrive-ting')
L.adjf('(gammel) bøker', 'Plural', ['gamle bøker', 'gamle'], 'A1-beskrive-ting')
L.tno('Das ist ein kleines Problem.', 'Det er et lite problem.', 'A1-liten', [('et liten', 'form', 'et-Wort: lite.')])
L.tno('Der Koffer ist groß und schwer.', 'Kofferten er stor og tung.', 'A1-beskrive-ting')
L.tno('Der Tisch ist aus Holz.', ['Bordet er av tre.', 'Bordet er laget av tre.'], 'A1-beskrive-ting')
L.fix('Vi har to liten barn.', 'Vi har to små barn.', 'form', 'Plural von liten: små.', 'A1-liten')
L.fix('Huset er gammel.', 'Huset er gammelt.', 'form', 'et-Wort: gammelt.', 'A1-beskrive-ting')
L.listen('Wie sieht der Koffer aus?', 'Den er stor og svart, med et lite, rødt merke.', ['Groß, schwarz, kleiner roter Anhänger', 'Klein, rot', 'Groß, blau, ohne Anhänger'], 'Groß, schwarz, kleiner roter Anhänger')
L.dict('Det er et lite problem.', 'Das ist ein kleines Problem.')
L.dict('Kofferten er stor og tung.', 'Der Koffer ist groß und schwer.')
L.describe('Du hast etwas verloren (Tasche, Schlüssel, Jacke …). Beschreibe es genau für das Fundbüro (4 Sätze).',
           ['Jeg har mistet …', 'Den/Det er …', 'liten / lite', 'av', 'farge', 'gammel'],
           ['Jeg har mistet veska mi.', 'Den er lita og brun.', 'Den er av skinn og ganske gammel.', 'I veska er det en svart lommebok.'],
           ['Adjektive passen zum Geschlecht.', 'liten / lita / lite / små richtig.', 'Material mit «av».'])
L.speak('Jeg har mistet kofferten min.', 'Ich habe meinen Koffer verloren.')
L.save()

# ---------------- L04 Adjektive nach Verben, Steigerung vorbereitet ----------------
L = Lesson('A1-M09-L04', 'Adjektive im Satz: Gefühle und Meinungen',
           ['Gefühle mit Adjektiven ausdrücken', 'Meinungen sagen: Jeg synes …', 'Adjektive mit «veldig, ganske, litt, for» verstärken'], 'A1-M09-L03')
L.rule('A1-synes', 'Meinungen: Jeg synes at …',
       ['«å synes» (finden, meinen) für persönliche Meinungen: Jeg synes filmen er bra.',
        '«å tro» heißt glauben/vermuten: Jeg tror det regner i morgen.',
        'Verstärker stehen vor dem Adjektiv: veldig (sehr), ganske (ziemlich), litt (ein bisschen), for (zu), ikke så (nicht so).'],
       ex=[('Jeg synes norsk er gøy.', 'Ich finde Norwegisch macht Spaß.'), ('Filmen var veldig bra.', 'Der Film war sehr gut.'), ('Det er for dyrt.', 'Das ist zu teuer.')],
       mistakes=[('Jeg tenker filmen er bra.', 'Jeg synes filmen er bra.', 'Meinung = synes. «tenke» = nachdenken.'), ('veldig mye bra', 'veldig bra', '«sehr gut» = veldig bra.')])
L.rule('A1-folelser', 'Wie fühlst du dich?',
       ['Hvordan har du det? / Hvordan føler du deg? – Jeg er glad / lei meg / sint / redd / sliten.',
        '«lei meg» (traurig) ist eine feste Wendung: Jeg er lei meg. Han er lei seg.',
        'Gefühle mit Plural: Vi er glade. Barna er redde.'],
       ex=[('Hun er lei seg i dag.', 'Sie ist heute traurig.'), ('Jeg er redd for hunder.', 'Ich habe Angst vor Hunden.'), ('Vi er så glade!', 'Wir sind so froh!')],
       mistakes=[('Jeg er lei.', 'Jeg er lei meg.', 'traurig = lei meg (mit Pronomen).')])
L.verb('synes', 'finden, meinen', 'synes', 'syntes', 'har syntes', 'Hva synes du?', 'Was meinst du?')
L.verb('tro', 'glauben', 'tror', 'trodde', 'har trodd', 'Jeg tror det blir sol.', 'Ich glaube, es wird sonnig.')
L.adj('glad', 'froh', 'glad', 'glade', 'Jeg er glad i dag.', 'Ich bin heute froh.')
L.adj('sint', 'wütend', 'sint', 'sinte', 'Hvorfor er du sint?', 'Warum bist du wütend?')
L.adj('redd', 'ängstlich (redd for = Angst vor)', 'redd', 'redde', 'Jeg er redd for edderkopper.', 'Ich habe Angst vor Spinnen.')
L.adj('sliten', 'erschöpft, müde', 'slitent', 'slitne', 'Jeg er så sliten.', 'Ich bin so erschöpft.')
L.adj('fornøyd', 'zufrieden', 'fornøyd', 'fornøyde', 'Vi er fornøyde med hotellet.', 'Wir sind mit dem Hotel zufrieden.')
L.adj('kjedelig', 'langweilig', 'kjedelig', 'kjedelige', 'Filmen er kjedelig.', 'Der Film ist langweilig.')
L.adj('spennende', 'spannend', 'spennende', 'spennende', 'Boka er spennende.', 'Das Buch ist spannend.')
L.word('lei meg', 'traurig (jeg er lei meg)', 'phrase', 'Hun er lei seg.', 'Sie ist traurig.')
L.word('gøy', 'lustig, macht Spaß', 'adjective', 'Det er gøy å lære norsk.', 'Es macht Spaß, Norwegisch zu lernen.')
L.word('veldig', 'sehr', 'adverb', 'Det er veldig kaldt.', 'Es ist sehr kalt.')
L.word('ganske', 'ziemlich', 'adverb', 'Det er ganske dyrt.', 'Das ist ziemlich teuer.')
L.word('for', 'zu (zu viel)', 'adverb', 'Det er for varmt.', 'Es ist zu warm.')
L.examples([('Hva synes du om filmen?', 'Was hältst du von dem Film?'), ('Jeg synes den er veldig spennende.', 'Ich finde ihn sehr spannend.'),
            ('Hun er lei seg fordi katten er syk.', 'Sie ist traurig, weil die Katze krank ist.'), ('Jeg er redd for hunder.', 'Ich habe Angst vor Hunden.'),
            ('Skoene er for små.', 'Die Schuhe sind zu klein.')])
L.dialog('Etter kinoen', 'Zwei Freundinnen kommen aus dem Kino.', ('Mia', 'Julie'), [
    ('A', 'Hva synes du om filmen?', 'Was hältst du von dem Film?'),
    ('B', 'Jeg synes den var litt kjedelig. Og du?', 'Ich fand ihn ein bisschen langweilig. Und du?'),
    ('A', 'Nei, jeg synes den var spennende! Men den var for lang.', 'Nein, ich fand ihn spannend! Aber er war zu lang.'),
    ('B', 'Ja, og jeg er så sliten nå.', 'Ja, und ich bin jetzt so müde.'),
    ('A', 'Jeg tror vi trenger en kopp te.', 'Ich glaube, wir brauchen eine Tasse Tee.')])
L.cw('Jeg ___ filmen er bra.', 'Ich finde, der Film ist gut.', ['synes', 'tenker', 'ser'], 'synes', 'A1-synes')
L.cw('Barna er ___ i dag.', 'Die Kinder sind heute froh.', ['glade', 'glad', 'gladt'], 'glade', 'A1-folelser')
L.cw('Hun er lei ___ i dag.', 'Sie ist heute traurig.', ['seg', 'henne', 'meg'], 'seg', 'A1-folelser')
L.cw('Skoene er ___ små. Jeg trenger størrelse 42.', 'Die Schuhe sind zu klein. Ich brauche Größe 42.', ['for', 'veldig', 'ganske'], 'for', 'A1-synes')
L.tno('Was meinst du?', 'Hva synes du?', 'A1-synes', [('hva tenker du', 'word', 'Meinung: synes.')])
L.tno('Ich habe Angst vor Hunden.', 'Jeg er redd for hunder.', 'A1-folelser', [('jeg har angst', 'word', 'Angst haben vor = være redd for.')])
L.tno('Das ist zu teuer.', 'Det er for dyrt.', 'A1-synes')
L.tno('Ich bin traurig.', 'Jeg er lei meg.', 'A1-folelser', [('jeg er lei.', 'form', 'Mit Pronomen: lei meg.')])
L.fix('Jeg tenker norsk er lett.', 'Jeg synes norsk er lett.', 'word', 'Meinung: synes.', 'A1-synes')
L.fix('Vi er veldig glad.', 'Vi er veldig glade.', 'form', 'Plural: glade.', 'A1-folelser')
L.listen('Was fand Julie an dem Film?', 'Jeg synes den var litt kjedelig.', ['Etwas langweilig', 'Sehr spannend', 'Zu kurz'], 'Etwas langweilig')
L.cont('Hvordan har du det?', 'Wie geht es dir?', ['Jeg er litt sliten, men glad.', 'Jeg synes filmen.', 'Det er for dyrt.'], 'Jeg er litt sliten, men glad.')
L.dict('Jeg synes norsk er gøy.', 'Ich finde, Norwegisch macht Spaß.')
L.dict('Hun er lei seg i dag.', 'Sie ist heute traurig.')
L.open('Was hältst du von deinem Wohnort, deiner Arbeit und vom Norwegischlernen? 4 Sätze mit «Jeg synes …».',
       ['Jeg synes …', 'veldig', 'ganske', 'litt', 'for', 'spennende', 'kjedelig', 'vanskelig', 'gøy'],
       ['Jeg synes byen min er ganske fin.', 'Jeg synes jobben min er litt kjedelig.', 'Jeg synes norsk er vanskelig, men gøy.', 'Jeg tror jeg blir bedre hver dag.'],
       ['«synes» für Meinungen.', 'Verstärker vor dem Adjektiv.', 'Adjektivendung passt.'])
L.speak('Jeg synes den var spennende, men for lang.', 'Ich fand ihn spannend, aber zu lang.')
L.save()
print('A1-M09 ok')
