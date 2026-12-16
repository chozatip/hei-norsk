import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Komparativ ----------------
L = Lesson('A2-M10-L01', 'Komparativ: større, billigere, mer interessant',
           ['Den Komparativ mit -ere bilden', 'Vergleiche mit enn und like … som ausdrücken', 'mer + Adjektiv bei langen Wörtern benutzen'], 'A2-M09-L03')
L.rule('A2-komparativ', 'Komparativ',
       ['Regelmäßig: Adjektiv + -ere: billig → billigere, varm → varmere, lang → lengre? Nein: lang ist unregelmäßig (lengre). Regelmäßig sind z. B. billig, varm, kald, rik, fin, sterk, svak, rask.',
        'Adjektive auf -el, -en, -er verlieren das e: enkel → enklere, vakker → vakrere, sulten → sultnere.',
        'Lange Adjektive (oft auf -isk, -ende, -et und Partizipien) bilden den Komparativ mit «mer»: mer interessant, mer praktisk, mer spennende.',
        'Der Komparativ ändert sich nie (kein -t, kein -e): en billigere bil, et billigere hus, billigere sko.',
        'Vergleich: enn = als: Oslo er større enn Bergen. Gleichheit: like … som = so … wie: Hun er like høy som broren.'],
       formula='Adjektiv + -ere + enn  |  like + Adjektiv + som',
       table=(['Grundform', 'Komparativ', 'Beispiel'], [['billig', 'billigere', 'Bussen er billigere enn toget.'], ['varm', 'varmere', 'I dag er det varmere enn i går.'], ['enkel', 'enklere', 'Det er enklere enn du tror.'],
                                                       ['interessant', 'mer interessant', 'Boka er mer interessant enn filmen.'], ['praktisk', 'mer praktisk', 'Sykkel er mer praktisk i byen.']]),
       ex=[('Leiligheten er billigere enn huset.', 'Die Wohnung ist billiger als das Haus.'), ('Norsk er enklere enn jeg trodde.', 'Norwegisch ist einfacher, als ich dachte.'), ('Hun er like gammel som meg.', 'Sie ist so alt wie ich.')],
       mistakes=[('billigere som', 'billigere enn', '«als» = enn.'), ('like stor enn', 'like stor som', '«so … wie» = like … som.'), ('mer billig', 'billigere', 'Kurze Adjektive: -ere.'), ('en billigerer bil', 'en billigere bil', 'Komparativ bleibt unverändert.')])
L.adj('billig', 'billig', 'billig', 'billige', 'Bussen er billig.', 'Der Bus ist billig.', comparative='billigere', superlative='billigst')
L.adj('dyr', 'teuer', 'dyrt', 'dyre', 'Norge er et dyrt land.', 'Norwegen ist ein teures Land.', comparative='dyrere', superlative='dyrest')
L.adj('varm', 'warm', 'varmt', 'varme', 'Det er varmt i dag.', 'Es ist warm heute.', comparative='varmere', superlative='varmest')
L.adj('kald', 'kalt', 'kaldt', 'kalde', 'Vannet er kaldt.', 'Das Wasser ist kalt.', comparative='kaldere', superlative='kaldest')
L.adj('enkel', 'einfach', 'enkelt', 'enkle', 'Oppgaven er enkel.', 'Die Aufgabe ist einfach.', comparative='enklere', superlative='enklest')
L.adj('rask', 'schnell', 'raskt', 'raske', 'Toget er raskt.', 'Der Zug ist schnell.', comparative='raskere', superlative='raskest')
L.adj('interessant', 'interessant', 'interessant', 'interessante', 'Et interessant foredrag.', 'Ein interessanter Vortrag.', comparative='mer interessant', superlative='mest interessant')
L.adj('praktisk', 'praktisch', 'praktisk', 'praktiske', 'Sykkel er praktisk.', 'Ein Fahrrad ist praktisch.', comparative='mer praktisk', superlative='mest praktisk')
L.adj('vanskelig', 'schwierig', 'vanskelig', 'vanskelige', 'Grammatikken er vanskelig.', 'Die Grammatik ist schwierig.', comparative='vanskeligere', superlative='vanskeligst')
L.word('enn', 'als (Vergleich)', 'conjunction', 'Han er eldre enn meg.', 'Er ist älter als ich.')
L.word('like … som', 'so … wie', 'phrase', 'Hun er like flink som deg.', 'Sie ist so tüchtig wie du.')
L.word('mye', 'viel (vor Komparativ: viel)', 'adverb', 'Det er mye billigere på nett.', 'Im Internet ist es viel billiger.')
L.examples([('Toget er raskere enn bussen, men bussen er billigere.', 'Der Zug ist schneller als der Bus, aber der Bus ist billiger.'), ('Bergen er mye våtere enn Oslo.', 'Bergen ist viel nasser als Oslo.'),
            ('Det nye kurset er mer interessant enn det gamle.', 'Der neue Kurs ist interessanter als der alte.'), ('Han er ikke like rask som før.', 'Er ist nicht so schnell wie früher.'), ('Det er enklere å sykle enn å kjøre bil i byen.', 'Es ist einfacher, in der Stadt Rad zu fahren als Auto.')])
L.dialog('Tog eller fly?', 'Zwei Kolleginnen planen eine Dienstreise nach Bergen.', ('Anne', 'Lise'), [
    ('A', 'Skal vi ta tog eller fly til Bergen?', 'Sollen wir mit dem Zug oder dem Flugzeug nach Bergen?'),
    ('B', 'Flyet er raskere, men toget er mye billigere.', 'Das Flugzeug ist schneller, aber der Zug ist viel billiger.'),
    ('A', 'Og toget er mer miljøvennlig.', 'Und der Zug ist umweltfreundlicher.'),
    ('B', 'Ja, og Bergensbanen er vakrere enn alle flyturer!', 'Ja, und die Bergenbahn ist schöner als alle Flüge!'),
    ('A', 'Men sju timer er lengre enn en time …', 'Aber sieben Stunden sind länger als eine Stunde …'),
    ('B', 'Vi kan jobbe på toget. Det er like effektivt som på kontoret.', 'Wir können im Zug arbeiten. Das ist so effektiv wie im Büro.')])
for a, c in [('billig', 'billigere'), ('varm', 'varmere'), ('kald', 'kaldere'), ('rask', 'raskere'), ('dyr', 'dyrere'), ('enkel', 'enklere'), ('vakker', 'vakrere'), ('interessant', 'mer interessant'), ('praktisk', 'mer praktisk')]:
    L.adjf(a, 'Komparativ', c, 'A2-komparativ')
L.cw('Bussen er billigere ___ toget.', 'Der Bus ist billiger als der Zug.', ['enn', 'som', 'like'], 'enn', 'A2-komparativ')
L.cw('Hun er like høy ___ broren.', 'Sie ist so groß wie ihr Bruder.', ['som', 'enn', 'at'], 'som', 'A2-komparativ')
L.cw('Denne boka er ___ enn den andre.', 'Dieses Buch ist interessanter als das andere.', ['mer interessant', 'interessantere', 'mest interessant'], 'mer interessant', 'A2-komparativ')
L.cw('Vi trenger en ___ leilighet.', 'Wir brauchen eine billigere Wohnung.', ['billigere', 'billigerer', 'billigste'], 'billigere', 'A2-komparativ')
L.fix('Oslo er dyrere som Berlin.', 'Oslo er dyrere enn Berlin.', 'word', '«als» = enn.', 'A2-komparativ')
L.fix('Toget er mer rask enn bussen.', 'Toget er raskere enn bussen.', 'form', 'Kurzes Adjektiv: -ere.', 'A2-komparativ')
L.tno('Norwegisch ist einfacher, als ich dachte.', 'Norsk er enklere enn jeg trodde.', 'A2-komparativ')
L.tno('Der Zug ist viel billiger als das Flugzeug.', 'Toget er mye billigere enn flyet.', 'A2-komparativ')
L.tno('Er ist so alt wie ich.', ['Han er like gammel som meg.', 'Han er like gammel som jeg.'], 'A2-komparativ')
L.tno('Der neue Kurs ist interessanter als der alte.', 'Det nye kurset er mer interessant enn det gamle.', 'A2-komparativ')
L.tde('Bergen er mye våtere enn Oslo.', 'Bergen ist viel nasser als Oslo.', 'A2-komparativ')
L.listen('Was ist laut Lise der Vorteil des Zuges?', 'Flyet er raskere, men toget er mye billigere.', ['Er ist billiger.', 'Er ist schneller.', 'Er ist bequemer.'], 'Er ist billiger.')
L.dict('Toget er raskere enn bussen, men bussen er billigere.', 'Der Zug ist schneller als der Bus, aber der Bus ist billiger.')
L.dict('Han er ikke like rask som før.', 'Er ist nicht so schnell wie früher.')
L.open('Vergleiche dein Heimatland oder deine Heimatstadt mit Norwegen in 5 Sätzen (enn, like … som, mer).',
       ['enn', 'like … som', 'mer', 'billigere', 'kaldere', 'mye'],
       'Norge er mye dyrere enn Tyskland. Vinteren er kaldere og mørkere her. Naturen i Norge er vakrere, synes jeg. Folk i Norge er like hyggelige som i Tyskland. Kollektivtransporten er mer praktisk i Berlin enn i Oslo.',
       ['-ere bei kurzen, mer bei langen Adjektiven.', 'enn = als, like … som = so … wie.', 'Komparativ unverändert.'])
L.speak('Flyet er raskere, men toget er mye billigere.', 'Das Flugzeug ist schneller, aber der Zug ist viel billiger.')
L.save()

# ---------------- L02 Superlativ ----------------
L = Lesson('A2-M10-L02', 'Superlativ: billigst, den største',
           ['Den Superlativ mit -est und -st bilden', 'Den Superlativ prädikativ und attributiv benutzen', 'mest bei langen Adjektiven einsetzen'], 'A2-M10-L01')
L.rule('A2-superlativ', 'Superlativ',
       ['Regelmäßig: -est: billig → billigst? Nein: Adjektive auf -ig und -som bekommen nur -st (billigst, vanskeligst, morsomst). Alle anderen: -est (varmest, kaldest, raskest).',
        'Nach dem Verb (prädikativ): Denne bilen er billigst. Hvem er eldst?',
        'Vor einem Substantiv (attributiv): den/det/de + Superlativ + -e + bestimmtes Substantiv: den billigste bilen, det varmeste rommet, de raskeste løperne. (Doppelte Bestimmtheit!)',
        'Lange Adjektive: mest: mest interessant → den mest interessante boka.'],
       table=(['Grundform', 'Superlativ', 'attributiv'], [['varm', 'varmest', 'den varmeste dagen'], ['billig', 'billigst', 'det billigste hotellet'], ['morsom', 'morsomst', 'den morsomste filmen'],
                                                         ['interessant', 'mest interessant', 'den mest interessante boka']]),
       ex=[('Juli er den varmeste måneden.', 'Juli ist der wärmste Monat.'), ('Hvilken telefon er billigst?', 'Welches Handy ist am billigsten?'), ('Det er det mest spennende jeg har gjort.', 'Das ist das Spannendste, was ich je gemacht habe.')],
       mistakes=[('den billigst bilen', 'den billigste bilen', 'Attributiv: -e.'), ('den billigste bil', 'den billigste bilen', 'Substantiv bestimmt.'), ('billigest', 'billigst', '-ig → nur -st.')])
L.adj('morsom', 'lustig', 'morsomt', 'morsomme', 'En morsom film.', 'Ein lustiger Film.', comparative='morsommere', superlative='morsomst')
L.adj('kjedelig', 'langweilig', 'kjedelig', 'kjedelige', 'Møtet var kjedelig.', 'Die Besprechung war langweilig.', comparative='kjedeligere', superlative='kjedeligst')
L.adj('høy', 'hoch, groß', 'høyt', 'høye', 'Fjellet er høyt.', 'Der Berg ist hoch.', comparative='høyere', superlative='høyest')
L.adj('lav', 'niedrig', 'lavt', 'lave', 'Prisene er lave.', 'Die Preise sind niedrig.', comparative='lavere', superlative='lavest')
L.adj('populær', 'beliebt', 'populært', 'populære', 'En populær restaurant.', 'Ein beliebtes Restaurant.', comparative='mer populær', superlative='mest populær')
L.adj('kjent', 'bekannt', 'kjent', 'kjente', 'Han er kjent i Norge.', 'Er ist in Norwegen bekannt.', comparative='mer kjent', superlative='mest kjent')
L.noun('innsjø', 'm', 'See', 'innsjøen', 'innsjøer', 'innsjøene', 'Mjøsa er Norges største innsjø.', 'Der Mjøsa ist Norwegens größter See.')
L.noun('fjell', 'n', 'Berg', 'fjellet', 'fjell', 'fjellene', 'Galdhøpiggen er det høyeste fjellet.', 'Der Galdhøpiggen ist der höchste Berg.')
L.noun('by', 'm', 'Stadt', 'byen', 'byer', 'byene', 'Oslo er den største byen.', 'Oslo ist die größte Stadt.')
L.examples([('Galdhøpiggen er det høyeste fjellet i Norge.', 'Der Galdhøpiggen ist der höchste Berg Norwegens.'), ('Mjøsa er Norges største innsjø.', 'Der Mjøsa ist Norwegens größter See.'),
            ('Det billigste hotellet ligger ved stasjonen.', 'Das billigste Hotel liegt am Bahnhof.'), ('Hvem i familien er eldst?', 'Wer in der Familie ist am ältesten?'), ('Det var den morsomste filmen jeg har sett.', 'Das war der lustigste Film, den ich gesehen habe.')])
L.reading('Norge på topp', [('Norges største by er Oslo, med omtrent 700 000 innbyggere.', 'Norwegens größte Stadt ist Oslo, mit etwa 700 000 Einwohnern.'),
                           ('Det høyeste fjellet er Galdhøpiggen, som er 2469 meter høyt.', 'Der höchste Berg ist der Galdhøpiggen, der 2469 Meter hoch ist.'),
                           ('Den lengste fjorden er Sognefjorden.', 'Der längste Fjord ist der Sognefjord.'),
                           ('Bergen er kanskje den våteste byen i Europa.', 'Bergen ist vielleicht die nasseste Stadt Europas.'),
                           ('Den mest populære turistattraksjonen er Preikestolen.', 'Die beliebteste Touristenattraktion ist der Preikestolen.')],
          [('Wie hoch ist der Galdhøpiggen?', ['2469 Meter', '700 Meter', '1469 Meter'], '2469 Meter'),
           ('Welcher Fjord ist der längste?', ['Der Sognefjord', 'Der Oslofjord', 'Der Geirangerfjord'], 'Der Sognefjord'),
           ('Was ist die beliebteste Attraktion?', ['Der Preikestolen', 'Die Bergenbahn', 'Oslo'], 'Der Preikestolen')])
for a, s in [('varm', 'varmest'), ('billig', 'billigst'), ('høy', 'høyest'), ('kald', 'kaldest'), ('morsom', 'morsomst'), ('vanskelig', 'vanskeligst'), ('populær', 'mest populær')]:
    L.adjf(a, 'Superlativ', s, 'A2-superlativ')
L.adjf('den (billig) bilen', 'Superlativ attributiv', ['den billigste bilen', 'billigste'], 'A2-superlativ')
L.adjf('det (høy) fjellet', 'Superlativ attributiv', ['det høyeste fjellet', 'høyeste'], 'A2-superlativ')
L.cw('Juli er den ___ måneden.', 'Juli ist der wärmste Monat.', ['varmeste', 'varmest', 'varmere'], 'varmeste', 'A2-superlativ')
L.cw('Hvilket hotell er ___?', 'Welches Hotel ist am billigsten?', ['billigst', 'billigste', 'billigest'], 'billigst', 'A2-superlativ')
L.cw('Det var den ___ boka jeg har lest.', 'Das war das interessanteste Buch, das ich gelesen habe.', ['mest interessante', 'interessanteste', 'mest interessant'], 'mest interessante', 'A2-superlativ')
L.fix('Det er den største by i Norge.', 'Det er den største byen i Norge.', 'form', 'Doppelte Bestimmtheit: den største byen.', 'A2-superlativ')
L.fix('Hun er den eldst i klassen.', 'Hun er eldst i klassen.', 'form', 'Prädikativ ohne Artikel: er eldst.', 'A2-superlativ')
L.tno('Der Galdhøpiggen ist der höchste Berg Norwegens.', ['Galdhøpiggen er det høyeste fjellet i Norge.', 'Galdhøpiggen er Norges høyeste fjell.'], 'A2-superlativ')
L.tno('Das billigste Hotel liegt am Bahnhof.', 'Det billigste hotellet ligger ved stasjonen.', 'A2-superlativ')
L.tno('Das war der lustigste Film, den ich gesehen habe.', ['Det var den morsomste filmen jeg har sett.', 'Det var den morsomste filmen som jeg har sett.'], 'A2-superlativ')
L.tde('Hvem i familien er eldst?', 'Wer in der Familie ist am ältesten?', 'A2-superlativ')
L.listen('Welche Stadt ist vielleicht die nasseste in Europa?', 'Bergen er kanskje den våteste byen i Europa.', ['Bergen', 'Oslo', 'Tromsø'], 'Bergen')
L.dict('Det billigste hotellet ligger ved stasjonen.', 'Das billigste Hotel liegt am Bahnhof.')
L.dict('Juli er den varmeste måneden.', 'Juli ist der wärmste Monat.')
L.open('Schreibe 5 Sätze über dein Land: die größte Stadt, der höchste Berg, das beliebteste Essen, der kälteste Monat, der schönste Ort.',
       ['den største', 'det høyeste', 'den mest populære', 'den kaldeste', 'det vakreste'],
       'Den største byen i Østerrike er Wien. Det høyeste fjellet er Großglockner. Den mest populære maten er wienerschnitzel. Den kaldeste måneden er januar. Det vakreste stedet er Hallstatt, synes jeg.',
       ['den/det + Superlativ-e + bestimmtes Substantiv.', 'mest bei langen Adjektiven.'])
L.speak('Galdhøpiggen er det høyeste fjellet i Norge.', 'Der Galdhøpiggen ist der höchste Berg Norwegens.')
L.save()

# ---------------- L03 Unregelmäßige Steigerung ----------------
L = Lesson('A2-M10-L03', 'God – bedre – best: unregelmäßige Steigerung',
           ['Die wichtigsten unregelmäßigen Steigerungen kennen', 'Mengen vergleichen: mer, mest, færre, minst', 'Vorlieben mit heller und helst ausdrücken'], 'A2-M10-L02')
L.rule('A2-komp-uregelmessig', 'Unregelmäßige Formen',
       ['Wie im Deutschen (gut – besser – am besten) sind die häufigsten Adjektive unregelmäßig:',
        'god – bedre – best · dårlig – verre – verst · stor – større – størst · liten – mindre – minst · gammel – eldre – eldst · ung – yngre – yngst · lang – lengre – lengst · mange – flere – flest · mye – mer – mest · få – færre – færrest.',
        'gjerne – heller – helst (gern – lieber – am liebsten): Jeg drikker helst te.',
        'Achtung: flere (mehr, zählbar: flere bøker) – mer (mehr, unzählbar: mer melk).'],
       table=(['Grundform', 'Komparativ', 'Superlativ', 'Deutsch'], [['god', 'bedre', 'best', 'gut'], ['dårlig', 'verre', 'verst', 'schlecht'], ['stor', 'større', 'størst', 'groß'], ['liten', 'mindre', 'minst', 'klein'],
                                                                ['gammel', 'eldre', 'eldst', 'alt'], ['ung', 'yngre', 'yngst', 'jung'], ['lang', 'lengre', 'lengst', 'lang'], ['mange', 'flere', 'flest', 'viele'],
                                                                ['mye', 'mer', 'mest', 'viel'], ['gjerne', 'heller', 'helst', 'gern']]),
       ex=[('Det går bedre nå.', 'Es geht jetzt besser.'), ('Broren min er to år eldre enn meg.', 'Mein Bruder ist zwei Jahre älter als ich.'), ('Jeg vil heller gå enn å kjøre.', 'Ich gehe lieber, als dass ich fahre.')],
       mistakes=[('godere', 'bedre', 'god → bedre.'), ('mer bøker', 'flere bøker', 'Zählbar: flere.'), ('gammelere', 'eldre', 'gammel → eldre.')])
L.adj('god', 'gut', 'godt', 'gode', 'Maten er god.', 'Das Essen ist gut.', comparative='bedre', superlative='best')
L.adj('dårlig', 'schlecht', 'dårlig', 'dårlige', 'Været er dårlig.', 'Das Wetter ist schlecht.', comparative='verre', superlative='verst')
L.adj('gammel', 'alt', 'gammelt', 'gamle', 'Huset er gammelt.', 'Das Haus ist alt.', comparative='eldre', superlative='eldst')
L.adj('ung', 'jung', 'ungt', 'unge', 'Hun er ung.', 'Sie ist jung.', comparative='yngre', superlative='yngst')
L.adj('lang', 'lang', 'langt', 'lange', 'En lang dag.', 'Ein langer Tag.', comparative='lengre', superlative='lengst')
L.adj('stor', 'groß', 'stort', 'store', 'Et stort hus.', 'Ein großes Haus.', comparative='større', superlative='størst')
L.word('flere', 'mehr (zählbar)', 'adjective', 'Vi trenger flere stoler.', 'Wir brauchen mehr Stühle.')
L.word('færre', 'weniger (zählbar)', 'adjective', 'Det er færre turister om vinteren.', 'Im Winter gibt es weniger Touristen.')
L.word('mindre', 'kleiner; weniger', 'adjective', 'Jeg vil ha mindre sukker.', 'Ich möchte weniger Zucker.')
L.word('heller', 'lieber', 'adverb', 'Jeg tar heller te.', 'Ich nehme lieber Tee.')
L.word('helst', 'am liebsten', 'adverb', 'Hva vil du helst gjøre?', 'Was möchtest du am liebsten tun?')
L.examples([('Det går bedre med norsken nå.', 'Es geht jetzt besser mit dem Norwegisch.'), ('I dag er været enda verre enn i går.', 'Heute ist das Wetter noch schlechter als gestern.'),
            ('Søsteren min er yngst i familien.', 'Meine Schwester ist die Jüngste in der Familie.'), ('Flere og flere lærer norsk.', 'Immer mehr Leute lernen Norwegisch.'), ('Jeg vil helst bo nær sjøen.', 'Am liebsten möchte ich in der Nähe des Meeres wohnen.')])
L.dialog('Hos legen', 'Ein Patient kommt zur Kontrolle.', ('Lege', 'Pasient'), [
    ('A', 'Hvordan går det med ryggen?', 'Wie geht es dem Rücken?'),
    ('B', 'Det går bedre enn forrige uke, men om morgenen er det verst.', 'Es geht besser als letzte Woche, aber morgens ist es am schlimmsten.'),
    ('A', 'Har du gjort øvelsene?', 'Hast du die Übungen gemacht?'),
    ('B', 'Ja, men jeg vil helst ikke løpe.', 'Ja, aber ich möchte lieber nicht laufen.'),
    ('A', 'Da kan du heller gå lange turer. Det er det beste for ryggen.', 'Dann kannst du lieber lange Spaziergänge machen. Das ist das Beste für den Rücken.'),
    ('B', 'Det gjør jeg gjerne.', 'Das mache ich gern.')])
for a, c in [('god → Komparativ', 'bedre'), ('god → Superlativ', 'best'), ('dårlig → Komparativ', 'verre'), ('gammel → Komparativ', 'eldre'), ('ung → Superlativ', 'yngst'),
             ('liten → Komparativ', 'mindre'), ('lang → Komparativ', 'lengre'), ('mange → Komparativ', 'flere'), ('gjerne → Komparativ', 'heller')]:
    L.adjf(a.split(' → ')[0], a.split(' → ')[1], c, 'A2-komp-uregelmessig')
L.cw('Vi trenger ___ stoler.', 'Wir brauchen mehr Stühle.', ['flere', 'mer', 'mest'], 'flere', 'A2-komp-uregelmessig')
L.cw('Kan jeg få ___ kaffe?', 'Kann ich mehr Kaffee bekommen?', ['mer', 'flere', 'bedre'], 'mer', 'A2-komp-uregelmessig')
L.cw('Jeg tar ___ te enn kaffe.', 'Ich nehme lieber Tee als Kaffee.', ['heller', 'helst', 'gjerne'], 'heller', 'A2-komp-uregelmessig')
L.cw('Broren min er to år ___ enn meg.', 'Mein Bruder ist zwei Jahre älter als ich.', ['eldre', 'gammelere', 'eldst'], 'eldre', 'A2-komp-uregelmessig')
L.cw('Det er det ___ jeg vet!', 'Das ist das Beste, was ich kenne!', ['beste', 'bedre', 'godeste'], 'beste', 'A2-komp-uregelmessig')
L.fix('Været er godere i dag.', 'Været er bedre i dag.', 'form', 'god → bedre.', 'A2-komp-uregelmessig')
L.fix('Det er mer turister om sommeren.', 'Det er flere turister om sommeren.', 'word', 'Zählbar: flere.', 'A2-komp-uregelmessig')
L.tno('Es geht besser als letzte Woche.', 'Det går bedre enn forrige uke.', 'A2-komp-uregelmessig')
L.tno('Meine Schwester ist die Jüngste.', ['Søsteren min er yngst.', 'Søstera mi er yngst.'], 'A2-komp-uregelmessig')
L.tno('Was möchtest du am liebsten tun?', 'Hva vil du helst gjøre?', 'A2-komp-uregelmessig')
L.tno('Immer mehr Leute lernen Norwegisch.', ['Flere og flere lærer norsk.', 'Stadig flere lærer norsk.'], 'A2-komp-uregelmessig')
L.tde('I dag er været enda verre enn i går.', 'Heute ist das Wetter noch schlechter als gestern.', 'A2-komp-uregelmessig')
L.listen('Wann sind die Rückenschmerzen am schlimmsten?', 'Det går bedre enn forrige uke, men om morgenen er det verst.', ['Morgens', 'Abends', 'Nachts'], 'Morgens')
L.listen('Was soll der Patient lieber machen?', 'Da kan du heller gå lange turer.', ['Lange Spaziergänge', 'Laufen', 'Schwimmen'], 'Lange Spaziergänge')
L.dict('Det går bedre med norsken nå.', 'Es geht jetzt besser mit dem Norwegisch.')
L.dict('Jeg vil helst bo nær sjøen.', 'Am liebsten möchte ich in der Nähe des Meeres wohnen.')
L.open('Was magst du gern, lieber, am liebsten? Schreibe 4–5 Sätze mit gjerne, heller, helst, bedre, best.',
       ['gjerne', 'heller', 'helst', 'bedre enn', 'best'],
       'Jeg drikker gjerne kaffe, men om kvelden drikker jeg heller te. Helst drikker jeg kakao med krem. Jeg liker sommer bedre enn vinter. Den beste årstida er likevel høsten.',
       ['gjerne – heller – helst.', 'god – bedre – best.', 'enn beim Vergleich.'])
L.speak('Det går bedre enn forrige uke, men om morgenen er det verst.', 'Es geht besser als letzte Woche, aber morgens ist es am schlimmsten.')
L.save()
