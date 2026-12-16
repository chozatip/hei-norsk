import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 sin oder hans ----------------
L = Lesson('A2-M13-L01', 'Sin oder hans? Das reflexive Possessiv',
           ['Den Unterschied zwischen sin/sitt/sine und hans/hennes/deres verstehen', 'Das reflexive Possessiv in der 3. Person richtig benutzen', 'Missverständnisse vermeiden'], 'A2-M12-L03')
L.rule('A2-sin', 'sin / sitt / sine',
       ['In der 3. Person (han, hun, de, Namen) unterscheidet das Norwegische: Gehört etwas dem Subjekt desselben Satzes, sagt man sin/sitt/sine. Gehört es jemand anderem, sagt man hans/hennes/deres.',
        'Ola vasker bilen sin. = Ola wäscht sein (eigenes) Auto. – Ola vasker bilen hans. = Ola wäscht sein Auto (das eines anderen Mannes).',
        'sin, sitt, sine richten sich nach dem Besitz (wie min/mitt/mine): bilen sin, huset sitt, barna sine, kona si (feminin: si).',
        'sin steht nie im Subjekt selbst: «Sin bil er rød» ist falsch → Bilen hans er rød.',
        'In der 1. und 2. Person gibt es das nicht: Jeg vasker bilen min. Du vasker bilen din.'],
       table=(['', 'm', 'f', 'n', 'Pl.'], [['reflexiv (eigenes)', 'sin', 'si / sin', 'sitt', 'sine'], ['nicht reflexiv', 'hans / hennes / deres', '', '', '']]),
       ex=[('Kari ringer moren sin.', 'Kari ruft ihre (eigene) Mutter an.'), ('Kari ringer moren hennes.', 'Kari ruft ihre Mutter an (die einer anderen Frau).'), ('De selger huset sitt.', 'Sie verkaufen ihr (eigenes) Haus.')],
       mistakes=[('Per elsker kona hans. (seine eigene)', 'Per elsker kona si.', 'Eigene Frau → si.'), ('Sin bil er ny.', 'Bilen hans er ny.', 'sin nie im Subjekt.'), ('Jeg vasker bilen sin.', 'Jeg vasker bilen min.', '1. Person: min.')])
L.word('sin', 'sein, ihr (eigener; m)', 'pronoun', 'Han tar jakka si og bilnøkkelen sin.', 'Er nimmt seine Jacke und seinen Autoschlüssel.')
L.word('si', 'seine, ihre (eigene; f)', 'pronoun', 'Hun ringer datteren si.', 'Sie ruft ihre Tochter an.')
L.word('sitt', 'sein, ihr (eigenes; n)', 'pronoun', 'De selger huset sitt.', 'Sie verkaufen ihr Haus.')
L.word('sine', 'seine, ihre (eigenen; Pl.)', 'pronoun', 'Hun besøker foreldrene sine.', 'Sie besucht ihre Eltern.')
L.word('hans', 'sein (eines anderen)', 'pronoun', 'Jeg kjenner søsteren hans.', 'Ich kenne seine Schwester.')
L.word('hennes', 'ihr (einer anderen)', 'pronoun', 'Mannen hennes er lærer.', 'Ihr Mann ist Lehrer.')
L.word('deres', 'ihr (mehrerer)', 'pronoun', 'Huset deres er stort.', 'Ihr Haus ist groß.')
L.noun('kone', 'f', 'Ehefrau', 'kona', 'koner', 'konene', 'Han elsker kona si.', 'Er liebt seine Frau.')
L.noun('ektemann', 'm', 'Ehemann', 'ektemannen', 'ektemenn', 'ektemennene', 'Hun reiser med ektemannen sin.', 'Sie reist mit ihrem Ehemann.')
L.verb('besøke', 'besuchen', 'besøker', 'besøkte', 'har besøkt', 'Hun besøker foreldrene sine hver søndag.', 'Sie besucht jeden Sonntag ihre Eltern.')
L.examples([('Lars hjelper sønnen sin med leksene.', 'Lars hilft seinem Sohn bei den Hausaufgaben.'), ('Anna og Tom feirer bryllupsdagen sin.', 'Anna und Tom feiern ihren Hochzeitstag.'),
            ('Mona låner bilen til Per. Bilen hans er ny.', 'Mona leiht sich Pers Auto. Sein Auto ist neu.'), ('Barna rydder rommene sine.', 'Die Kinder räumen ihre Zimmer auf.'), ('Hun liker ikke kjæresten hans.', 'Sie mag seine Freundin nicht.')])
L.dialog('Sladder i kantina', 'Zwei Kolleginnen in der Mittagspause.', ('Turid', 'Berit'), [
    ('A', 'Visste du at Jon selger huset sitt?', 'Wusstest du, dass Jon sein Haus verkauft?'),
    ('B', 'Nei! Flytter han sammen med kjæresten sin?', 'Nein! Zieht er mit seiner Freundin zusammen?'),
    ('A', 'Ja, han flytter inn i leiligheten hennes i sentrum.', 'Ja, er zieht in ihre Wohnung im Zentrum.'),
    ('B', 'Og hunden hans? Leiligheten hennes er jo liten.', 'Und sein Hund? Ihre Wohnung ist doch klein.'),
    ('A', 'Hunden får bo hos foreldrene sine på landet.', 'Der Hund darf bei seinen Eltern auf dem Land wohnen.'),
    ('B', 'Stakkars hund!', 'Armer Hund!')])
L.cw('Ola vasker bilen ___ (seine eigene).', 'Ola wäscht sein eigenes Auto.', ['sin', 'hans', 'sitt'], 'sin', 'A2-sin')
L.cw('Kari ringer moren ___ (Karis Mutter).', 'Kari ruft ihre Mutter an.', ['sin', 'hennes', 'si'], 'sin', 'A2-sin', 'moren (m) → sin; mora → si.')
L.cw('De selger huset ___.', 'Sie verkaufen ihr Haus.', ['sitt', 'sin', 'sine'], 'sitt', 'A2-sin')
L.cw('Hun besøker foreldrene ___.', 'Sie besucht ihre Eltern.', ['sine', 'sin', 'hennes'], 'sine', 'A2-sin')
L.cw('Per er syk. Kona ___ er hjemme hos ham.', 'Per ist krank. Seine Frau ist bei ihm zu Hause.', ['hans', 'si', 'sin'], 'hans', 'A2-sin', 'Kona ist Subjekt → nicht reflexiv.')
L.cw('Jeg ringer moren ___.', 'Ich rufe meine Mutter an.', ['min', 'sin', 'hans'], 'min', 'A2-sin')
L.pick('Er liebt seine (eigene) Frau.', ['Han elsker kona si.', 'Han elsker kona hans.', 'Han elsker si kona.'], 'Han elsker kona si.', rule='A2-sin')
L.pick('Sein Auto ist neu.', ['Bilen hans er ny.', 'Bilen sin er ny.', 'Sin bil er ny.'], 'Bilen hans er ny.', rule='A2-sin')
L.ct('Mona tar jakka hennes.', ['Mona nimmt die Jacke einer anderen Frau.', 'Mona nimmt ihre eigene Jacke.', 'Mona nimmt seine Jacke.'], 'Mona nimmt die Jacke einer anderen Frau.', 'A2-sin')
L.fix('Barna rydder rommene deres. (ihre eigenen)', 'Barna rydder rommene sine.', 'word', 'Eigenes → sine.', 'A2-sin')
L.fix('Sin hund er stor.', 'Hunden hans er stor.', 'word', 'sin nie im Subjekt.', 'A2-sin')
L.tno('Lars hilft seinem Sohn.', 'Lars hjelper sønnen sin.', 'A2-sin', [('sønnen hans', 'word', 'Eigener Sohn → sin.')])
L.tno('Sie besucht jeden Sonntag ihre Eltern.', 'Hun besøker foreldrene sine hver søndag.', 'A2-sin')
L.tno('Ihr Mann ist Lehrer.', 'Mannen hennes er lærer.', 'A2-sin', [('mannen sin', 'word', 'Subjekt → hennes.')])
L.tno('Sie verkaufen ihr Haus.', 'De selger huset sitt.', 'A2-sin')
L.listen('Wo wohnt der Hund in Zukunft?', 'Hunden får bo hos foreldrene sine på landet.', ['Bei Jons Eltern', 'Bei der Freundin', 'Im Zentrum'], 'Bei Jons Eltern')
L.dict('Lars hjelper sønnen sin med leksene.', 'Lars hilft seinem Sohn bei den Hausaufgaben.')
L.dict('Mannen hennes er lærer.', 'Ihr Mann ist Lehrer.')
L.open('Beschreibe eine Person aus deiner Familie in 5 Sätzen: was sie mit ihren Sachen und Menschen macht (sin/sitt/sine) und wie diese sind (hans/hennes).',
       ['sin', 'si', 'sitt', 'sine', 'hans', 'hennes'],
       'Søsteren min heter Laura. Hun bor i Hamburg med mannen sin og barna sine. Mannen hennes er kokk. Hver dag sykler hun til kontoret sitt. Barna hennes går på samme skole.',
       ['Eigenes im selben Satz → sin/si/sitt/sine.', 'Als Subjekt → hans/hennes.'])
L.speak('Visste du at Jon selger huset sitt?', 'Wusstest du, dass Jon sein Haus verkauft?')
L.save()

# ---------------- L02 sin in Nebensätzen ----------------
L = Lesson('A2-M13-L02', 'Sin im Haupt- und Nebensatz',
           ['sin im Nebensatz richtig beziehen', 'Possessive in langen Sätzen sicher wählen', 'Alle Possessivformen wiederholen'], 'A2-M13-L01')
L.rule('A2-sin-ledd', 'sin bezieht sich auf das Subjekt seines eigenen Satzes',
       ['Jeder Satz (auch Nebensatz) hat sein eigenes Subjekt. sin bezieht sich nur darauf.',
        'Per sier at Kari har mistet nøklene sine. = Kari hat ihre eigenen Schlüssel verloren (Subjekt im Nebensatz: Kari).',
        'Per sier at Kari har mistet nøklene hans. = Kari hat Pers Schlüssel verloren.',
        'Übersicht aller Possessive: min/mi/mitt/mine · din/di/ditt/dine · hans/hennes · sin/si/sitt/sine · vår/vårt/våre · deres.'],
       table=(['Person', 'm', 'f', 'n', 'Pl.'], [['jeg', 'min', 'mi', 'mitt', 'mine'], ['du', 'din', 'di', 'ditt', 'dine'], ['han/hun (fremd)', 'hans / hennes', 'hans / hennes', 'hans / hennes', 'hans / hennes'],
                                               ['han/hun/de (eigen)', 'sin', 'si', 'sitt', 'sine'], ['vi', 'vår', 'vår', 'vårt', 'våre'], ['dere / de (fremd)', 'deres', 'deres', 'deres', 'deres']]),
       ex=[('Mamma sier at Emil må rydde rommet sitt.', 'Mama sagt, dass Emil sein Zimmer aufräumen muss.'), ('Han vet ikke hvor hun har lagt telefonen sin.', 'Er weiß nicht, wo sie ihr Handy hingelegt hat.')],
       mistakes=[('Ola sier at Kari har glemt vesken sin (Olas Tasche).', 'Ola sier at Kari har glemt vesken hans.', 'Im Nebensatz ist Kari Subjekt.')])
L.noun('veske', 'f', 'Tasche, Handtasche', 'veska', 'vesker', 'veskene', 'Hun har glemt veska si.', 'Sie hat ihre Tasche vergessen.')
L.noun('lekse', 'f', 'Hausaufgabe', 'leksa', 'lekser', 'leksene', 'Har du gjort leksene dine?', 'Hast du deine Hausaufgaben gemacht?')
L.noun('naboer', 'm', 'Nachbarn (Plural)', 'naboen', 'naboer', 'naboene', 'Naboene våre er hyggelige.', 'Unsere Nachbarn sind nett.', note='Singular: en nabo, naboen.')
L.verb('legge', 'legen', 'legger', 'la', 'har lagt', 'Hvor har du lagt telefonen din?', 'Wo hast du dein Handy hingelegt?')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Hun glemte veska si på toget.', 'Sie hat ihre Tasche im Zug vergessen.')
L.verb('passe på', 'aufpassen auf', 'passer på', 'passet på', 'har passet på', 'Kan du passe på hunden vår?', 'Kannst du auf unseren Hund aufpassen?')
L.examples([('Mamma sier at Emil må gjøre leksene sine.', 'Mama sagt, dass Emil seine Hausaufgaben machen muss.'), ('Kari ble glad da Per ga henne blomstene sine.', 'Kari freute sich, als Per ihr seine Blumen gab.'),
            ('Naboene våre passer på katten vår når vi er borte.', 'Unsere Nachbarn passen auf unsere Katze auf, wenn wir weg sind.'), ('Han lurer på om hun har glemt veska si.', 'Er fragt sich, ob sie ihre Tasche vergessen hat.'), ('Dere må ta med passene deres.', 'Ihr müsst eure Pässe mitnehmen.')])
L.dialog('Glemt på toget', 'Ein Mann ruft beim Fundbüro an.', ('Mann', 'Hittegods'), [
    ('A', 'Hei, kona mi har glemt veska si på toget fra Bergen.', 'Hallo, meine Frau hat ihre Tasche im Zug aus Bergen vergessen.'),
    ('B', 'Hvordan ser veska hennes ut?', 'Wie sieht ihre Tasche aus?'),
    ('A', 'Den er brun. Lommeboka hennes og passet mitt er i den.', 'Sie ist braun. Ihr Portemonnaie und mein Pass sind darin.'),
    ('B', 'Ditt pass? Hvorfor er passet ditt i veska hennes?', 'Dein Pass? Warum ist dein Pass in ihrer Tasche?'),
    ('A', 'Hun passer alltid på papirene våre.', 'Sie passt immer auf unsere Papiere auf.'),
    ('B', 'Jeg sjekker. … Ja, vi har en brun veske. Hun kan hente den i morgen.', 'Ich schaue nach. … Ja, wir haben eine braune Tasche. Sie kann sie morgen abholen.')])
L.cw('Mamma sier at Emil må rydde rommet ___.', 'Mama sagt, dass Emil sein Zimmer aufräumen muss.', ['sitt', 'hans', 'sin'], 'sitt', 'A2-sin-ledd')
L.cw('Kona mi har glemt veska ___.', 'Meine Frau hat ihre Tasche vergessen.', ['si', 'hennes', 'mi'], 'si', 'A2-sin-ledd')
L.cw('Har du gjort leksene ___?', 'Hast du deine Hausaufgaben gemacht?', ['dine', 'sine', 'din'], 'dine', 'A2-sin-ledd')
L.cw('Naboene ___ er hyggelige.', 'Unsere Nachbarn sind nett.', ['våre', 'vår', 'sine'], 'våre', 'A2-sin-ledd')
L.cw('Dere må ta med passene ___.', 'Ihr müsst eure Pässe mitnehmen.', ['deres', 'sine', 'dine'], 'deres', 'A2-sin-ledd')
L.cw('Hvordan ser veska ___ ut?', 'Wie sieht ihre Tasche aus?', ['hennes', 'si', 'sin'], 'hennes', 'A2-sin-ledd')
L.fix('Han vet ikke hvor hun har lagt telefonen hennes (ihr eigenes Handy).', 'Han vet ikke hvor hun har lagt telefonen sin.', 'word', 'Subjekt des Nebensatzes ist «hun» → sin.', 'A2-sin-ledd')
L.fix('Vi besøker foreldrene sine.', 'Vi besøker foreldrene våre.', 'word', '1. Person Plural: våre.', 'A2-sin-ledd')
L.tno('Mama sagt, dass Emil seine Hausaufgaben machen muss.', 'Mamma sier at Emil må gjøre leksene sine.', 'A2-sin-ledd')
L.tno('Kannst du auf unseren Hund aufpassen?', 'Kan du passe på hunden vår?', 'A2-sin-ledd')
L.tno('Sie hat ihre Tasche im Zug vergessen.', ['Hun glemte veska si på toget.', 'Hun har glemt veska si på toget.', 'Hun glemte vesken sin på toget.'], 'A2-sin-ledd')
L.tde('Kari ble glad da Per ga henne blomstene sine.', ['Kari freute sich, als Per ihr seine Blumen gab.', 'Kari hat sich gefreut, als Per ihr seine Blumen gegeben hat.'], 'A2-sin-ledd')
L.listen('Was ist in der Tasche?', 'Lommeboka hennes og passet mitt er i den.', ['Ihr Portemonnaie und sein Pass', 'Ihr Pass und sein Portemonnaie', 'Nur ihr Handy'], 'Ihr Portemonnaie und sein Pass')
L.listen('Wann kann sie die Tasche abholen?', 'Hun kan hente den i morgen.', ['Morgen', 'Heute', 'Nächste Woche'], 'Morgen')
L.dict('Naboene våre passer på katten vår når vi er borte.', 'Unsere Nachbarn passen auf unsere Katze auf, wenn wir weg sind.')
L.dict('Dere må ta med passene deres.', 'Ihr müsst eure Pässe mitnehmen.')
L.message('Du verreist. Schreibe deiner Nachbarin eine Nachricht: Sie soll auf deine Katze und deine Pflanzen aufpassen. Erwähne auch, was dein Partner oder deine Partnerin mitnimmt (sin/si/sitt/sine).',
          ['katten min', 'plantene mine', 'sin', 'sine', 'vår', 'nøkkelen'],
          'Hei Gunn! Vi reiser til Spania på lørdag. Kan du passe på katten vår og vanne plantene mine? Nøkkelen ligger under matta. Tom tar med seg katten sin? Nei, han tar med seg gitaren sin og bøkene sine. Tusen takk! Hilsen Lisa',
          ['Possessive passend zur Person.', 'sin/si/sitt/sine für das Eigene des Subjekts.'], minWords=35)
L.speak('Kona mi har glemt veska si på toget.', 'Meine Frau hat ihre Tasche im Zug vergessen.')
L.save()

# ---------------- L03 Familienrollen ----------------
L = Lesson('A2-M13-L03', 'Hvem sin? Besitz erfragen und erklären',
           ['Nach dem Besitzer fragen (Hvem sin …? Hvem eier …?)', 'Besitz mit eie, tilhøre und være … sin ausdrücken', 'Possessive im Alltag sicher anwenden'], 'A2-M13-L02')
L.rule('A2-hvem-sin', 'Hvem sin er det?',
       ['Nach dem Besitzer fragt man: Hvem sin jakke er dette? (Wessen Jacke ist das?) – im Neutrum: Hvem sitt …? im Plural: Hvem sine …? Formeller: Hvem eier …? / Hvem tilhører …?',
        'Antwort: Den er min. Det er Olas. Den er hans.',
        'Umgangssprachlich hört man oft «Ola sin bil» statt «Olas bil». Das ist im Gespräch normal, in Texten schreibt man besser Olas bil oder bilen til Ola.',
        'Possessiv allein (ohne Substantiv): Er dette din? – Nei, den er ikke min, den er hennes.'],
       ex=[('Hvem sin sykkel står her?', 'Wessen Fahrrad steht hier?'), ('Hvem sitt glass er dette? – Det er mitt.', 'Wessen Glas ist das? – Das ist meins.'), ('Bilen tilhører firmaet.', 'Das Auto gehört der Firma.')],
       mistakes=[('Hvem sin glass?', 'Hvem sitt glass?', 'Neutrum: sitt.'), ('Den er mine.', 'Den er min.', 'Eine Sache: min.')])
L.verb('eie', 'besitzen', 'eier', 'eide', 'har eid', 'Hvem eier denne bilen?', 'Wem gehört dieses Auto?')
L.verb('tilhøre', 'gehören', 'tilhører', 'tilhørte', 'har tilhørt', 'Bilen tilhører firmaet.', 'Das Auto gehört der Firma.')
L.verb('dele', 'teilen', 'deler', 'delte', 'har delt', 'Vi deler kjøleskapet.', 'Wir teilen uns den Kühlschrank.')
L.verb('merke', 'beschriften, markieren; merken', 'merker', 'merket', 'har merket', 'Merk maten din med navn.', 'Beschrifte dein Essen mit Namen.')
L.noun('glass', 'n', 'Glas', 'glasset', 'glass', 'glassene', 'Hvem sitt glass er dette?', 'Wessen Glas ist das?')
L.noun('kollektiv', 'n', 'Wohngemeinschaft', 'kollektivet', 'kollektiv', 'kollektivene', 'Jeg bor i et kollektiv med tre andre.', 'Ich wohne in einer WG mit drei anderen.')
L.noun('hylle', 'f', 'Regal, Fach', 'hylla', 'hyller', 'hyllene', 'Dette er hylla mi.', 'Das ist mein Fach.')
L.noun('eier', 'm', 'Besitzer', 'eieren', 'eiere', 'eierne', 'Eieren av hunden kom.', 'Der Besitzer des Hundes kam.')
L.examples([('Hvem sin jakke henger her?', 'Wessen Jacke hängt hier?'), ('Er denne paraplyen din? – Nei, den er Annas.', 'Ist dieser Schirm deiner? – Nein, er gehört Anna.'),
            ('I kollektivet har alle sin egen hylle i kjøleskapet.', 'In der WG hat jeder sein eigenes Fach im Kühlschrank.'), ('Huset tilhører kommunen.', 'Das Haus gehört der Gemeinde.'), ('Hvem sine sko er dette?', 'Wessen Schuhe sind das?')])
L.dialog('I kollektivet', 'WG-Besprechung in der Küche.', ('Mia', 'Jonas'), [
    ('A', 'Hvem sin ost er dette? Den har ligget her i tre uker.', 'Wessen Käse ist das? Er liegt hier seit drei Wochen.'),
    ('B', 'Ikke min. Kanskje den er Sondres?', 'Nicht meiner. Vielleicht ist er Sondres?'),
    ('A', 'Og hvem sine kopper står i vasken?', 'Und wessen Tassen stehen in der Spüle?'),
    ('B', 'De blå er mine, beklager. Jeg vasker dem nå.', 'Die blauen sind meine, Entschuldigung. Ich spüle sie jetzt.'),
    ('A', 'Takk. Fra nå av merker alle maten sin med navn.', 'Danke. Ab jetzt beschriftet jeder sein Essen mit Namen.'),
    ('B', 'God idé. Og hver person har sin egen hylle.', 'Gute Idee. Und jede Person hat ihr eigenes Fach.')])
L.cw('Hvem ___ jakke er dette?', 'Wessen Jacke ist das?', ['sin', 'sitt', 'sine'], 'sin', 'A2-hvem-sin')
L.cw('Hvem ___ glass er dette?', 'Wessen Glas ist das?', ['sitt', 'sin', 'sine'], 'sitt', 'A2-hvem-sin')
L.cw('Hvem ___ sko er dette?', 'Wessen Schuhe sind das?', ['sine', 'sin', 'sitt'], 'sine', 'A2-hvem-sin')
L.cw('Er denne paraplyen din? – Ja, den er ___.', 'Ist das dein Schirm? – Ja, er ist meiner.', ['min', 'mitt', 'mine'], 'min', 'A2-hvem-sin')
L.cw('Er dette glasset ditt? – Nei, det er ikke ___.', 'Ist das dein Glas? – Nein, es ist nicht meins.', ['mitt', 'min', 'mine'], 'mitt', 'A2-hvem-sin')
L.cw('Alle merker maten ___ med navn.', 'Alle beschriften ihr Essen mit Namen.', ['sin', 'deres', 'hans'], 'sin', 'A2-hvem-sin')
L.mq('Denne sykkelen er Olas.', 'Hvem sin sykkel er dette?', 'Frage nach dem Besitzer', rule='A2-hvem-sin')
L.mq('Glasset er mitt.', 'Hvem sitt glass er dette?', 'Frage nach dem Besitzer', rule='A2-hvem-sin')
L.fix('Hvem sine glass er dette? (ein Glas)', 'Hvem sitt glass er dette?', 'form', 'Ein Glas (Neutrum): sitt.', 'A2-hvem-sin')
L.fix('Den kopper er mine.', 'De koppene er mine.', 'form', 'Plural: de koppene.', 'A2-hvem-sin')
L.tno('Wessen Fahrrad steht hier?', 'Hvem sin sykkel står her?', 'A2-hvem-sin')
L.tno('Das Auto gehört der Firma.', ['Bilen tilhører firmaet.', 'Firmaet eier bilen.'], 'A2-hvem-sin')
L.tno('Ist das deine Jacke? – Nein, sie gehört Anna.', ['Er dette jakka di? – Nei, den er Annas.', 'Er dette jakken din? – Nei, den er Annas.'], 'A2-hvem-sin')
L.tde('I kollektivet har alle sin egen hylle i kjøleskapet.', 'In der WG hat jeder sein eigenes Fach im Kühlschrank.', 'A2-hvem-sin')
L.listen('Wie lange liegt der Käse schon da?', 'Den har ligget her i tre uker.', ['Drei Wochen', 'Drei Tage', 'Zwei Wochen'], 'Drei Wochen')
L.listen('Welche Tassen gehören Jonas?', 'De blå er mine, beklager.', ['Die blauen', 'Die roten', 'Keine'], 'Die blauen')
L.dict('Hvem sin jakke henger her?', 'Wessen Jacke hängt hier?')
L.dict('Huset tilhører kommunen.', 'Das Haus gehört der Gemeinde.')
L.dbuild('Ihr räumt nach einer Party auf. Schreibe einen Dialog (6 Zeilen): Wem gehören die vergessenen Sachen?',
         ['Hvem sin …?', 'Hvem sitt …?', 'Hvem sine …?', 'min', 'hans', 'hennes'],
         'A: Hvem sin jakke er dette?\nB: Den er Tobias sin, tror jeg.\nA: Og hvem sitt skjerf ligger på sofaen?\nB: Det er mitt! Takk.\nA: Hvem sine nøkler er dette?\nB: De er hennes. Jeg ringer henne.',
         ['sin/sitt/sine passend zum Substantiv.', 'Possessiv allein richtig.'])
L.speak('Hvem sin ost er dette? Den har ligget her i tre uker.', 'Wessen Käse ist das? Er liegt hier seit drei Wochen.')
L.save()
