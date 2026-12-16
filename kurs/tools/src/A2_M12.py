import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Doppelte Bestimmtheit ----------------
L = Lesson('A2-M12-L01', 'Doppelte Bestimmtheit: den store byen',
           ['Das Prinzip der doppelten Bestimmtheit verstehen', 'den/det/de nur mit Adjektiv benutzen', 'Typische Fehler deutscher Lernender vermeiden'], 'A2-M11-L03')
L.rule('A2-dobbel', 'Zweimal bestimmt: vorn und hinten',
       ['Ohne Adjektiv ist das Substantiv nur hinten bestimmt: bilen, huset, barna. Ein «den» davor ist dann falsch (außer als Zeigewort: «DEN bilen» = dieses Auto).',
        'Mit Adjektiv braucht man zusätzlich vorn den/det/de: den nye bilen, det store huset, de små barna. Darum heißt es «doppelte Bestimmtheit».',
        'den = Maskulin und Feminin Singular, det = Neutrum Singular, de = Plural.',
        'Im Deutschen gibt es nur einen Artikel (das große Haus). Im Norwegischen also: det store huset – nicht «det store hus» und nicht «store huset».'],
       formula='den/det/de + Adjektiv-e + Substantiv bestimmt',
       table=(['ohne Adjektiv', 'mit Adjektiv'], [['bilen', 'den nye bilen'], ['jakka', 'den varme jakka'], ['huset', 'det store huset'], ['barna', 'de små barna'], ['skoene', 'de gamle skoene']]),
       ex=[('Den lange vinteren er over.', 'Der lange Winter ist vorbei.'), ('Har du sett det nye kjøpesenteret?', 'Hast du das neue Einkaufszentrum gesehen?'), ('De norske barna går på ski.', 'Die norwegischen Kinder fahren Ski.')],
       mistakes=[('det store hus', 'det store huset', 'Substantiv auch bestimmt.'), ('store huset', 'det store huset', 'Mit Adjektiv: det vorne.'), ('Den bilen er ny (= das Auto)', 'Bilen er ny.', 'Ohne Adjektiv kein den.'), ('den store huset', 'det store huset', 'Neutrum: det.')])
L.noun('kjøpesenter', 'n', 'Einkaufszentrum', 'kjøpesenteret', 'kjøpesentre', 'kjøpesentrene', 'Det nye kjøpesenteret er stort.', 'Das neue Einkaufszentrum ist groß.')
L.noun('vinter', 'm', 'Winter', 'vinteren', 'vintrer', 'vintrene', 'Den lange vinteren er over.', 'Der lange Winter ist vorbei.')
L.noun('utsikt', 'm', 'Aussicht', 'utsikten', 'utsikter', 'utsiktene', 'Den flotte utsikten!', 'Die tolle Aussicht!')
L.noun('gate', 'f', 'Straße', 'gata', 'gater', 'gatene', 'Den smale gata er stengt.', 'Die schmale Straße ist gesperrt.')
L.adj('smal', 'schmal', 'smalt', 'smale', 'en smal gate', 'eine schmale Straße', definite='smale')
L.adj('flott', 'toll, prächtig', 'flott', 'flotte', 'en flott utsikt', 'eine tolle Aussicht', definite='flotte')
L.adj('norsk', 'norwegisch', 'norsk', 'norske', 'det norske flagget', 'die norwegische Flagge', definite='norske')
L.adj('mørk', 'dunkel', 'mørkt', 'mørke', 'de mørke kveldene', 'die dunklen Abende', definite='mørke')
L.examples([('Den smale gata er stengt i dag.', 'Die schmale Straße ist heute gesperrt.'), ('De mørke kveldene er koselige med stearinlys.', 'Die dunklen Abende sind mit Kerzen gemütlich.'),
            ('Det norske flagget er rødt, hvitt og blått.', 'Die norwegische Flagge ist rot, weiß und blau.'), ('Vi bodde i det gule huset ved kirken.', 'Wir wohnten in dem gelben Haus bei der Kirche.'), ('Barna er ute. – De små barna også?', 'Die Kinder sind draußen. – Die kleinen Kinder auch?')])
L.dialog('Byvandring', 'Eine Stadtführerin zeigt Touristen Bergen.', ('Guide', 'Turist'), [
    ('A', 'Her ser dere de gamle husene på Bryggen.', 'Hier seht ihr die alten Häuser auf Bryggen.'),
    ('B', 'Er det røde huset også fra middelalderen?', 'Ist das rote Haus auch aus dem Mittelalter?'),
    ('A', 'Nei, det røde huset er fra 1702, etter den store brannen.', 'Nein, das rote Haus ist von 1702, nach dem großen Brand.'),
    ('B', 'Og den smale gata der?', 'Und die schmale Gasse dort?'),
    ('A', 'Den går opp til det berømte fisketorget.', 'Sie führt hinauf zum berühmten Fischmarkt.'),
    ('B', 'For en flott utsikt!', 'Was für eine tolle Aussicht!')])
L.cw('Vi bor i ___ store huset.', 'Wir wohnen in dem großen Haus.', ['det', 'den', 'de'], 'det', 'A2-dobbel')
L.cw('___ små barna sover.', 'Die kleinen Kinder schlafen.', ['De', 'Den', 'Det'], 'De', 'A2-dobbel')
L.cw('Den lange ___ er over.', 'Der lange Winter ist vorbei.', ['vinteren', 'vinter', 'vintere'], 'vinteren', 'A2-dobbel')
L.cw('___ er ny.', 'Das Auto ist neu.', ['Bilen', 'Den bilen', 'Den nye bilen'], 'Bilen', 'A2-dobbel')
L.pick('das große Haus', ['det store huset', 'det store hus', 'store huset'], 'det store huset', rule='A2-dobbel')
L.pick('die schmale Straße', ['den smale gata', 'det smale gata', 'den smal gata'], 'den smale gata', rule='A2-dobbel')
for q, a in [('das neue Einkaufszentrum', 'det nye kjøpesenteret'), ('die dunklen Abende', 'de mørke kveldene'), ('die norwegische Flagge', 'det norske flagget'), ('die warme Jacke', ['den varme jakka', 'den varme jakken'])]:
    L.word_in(q, a, 'mit Adjektiv', 'A2-dobbel')
L.fix('Vi bodde i det gule hus.', 'Vi bodde i det gule huset.', 'form', 'Doppelte Bestimmtheit: huset.', 'A2-dobbel')
L.fix('Store byen er Oslo.', 'Den store byen er Oslo.', 'missing', 'Mit Adjektiv: den davor.', 'A2-dobbel')
L.fix('Den store huset er gult.', 'Det store huset er gult.', 'gender', '«hus» ist Neutrum: det.', 'A2-dobbel')
L.tno('Der lange Winter ist vorbei.', 'Den lange vinteren er over.', 'A2-dobbel')
L.tno('Hast du das neue Einkaufszentrum gesehen?', 'Har du sett det nye kjøpesenteret?', 'A2-dobbel')
L.tno('Die kleinen Kinder spielen draußen.', 'De små barna leker ute.', 'A2-dobbel')
L.tde('De mørke kveldene er koselige med stearinlys.', 'Die dunklen Abende sind mit Kerzen gemütlich.', 'A2-dobbel')
L.listen('Von wann ist das rote Haus?', 'Nei, det røde huset er fra 1702, etter den store brannen.', ['1702', 'Aus dem Mittelalter', '1902'], '1702')
L.dict('Den smale gata er stengt i dag.', 'Die schmale Straße ist heute gesperrt.')
L.dict('Det norske flagget er rødt, hvitt og blått.', 'Die norwegische Flagge ist rot, weiß und blau.')
L.describe('Beschreibe deine Straße oder dein Viertel in 5 Sätzen mit doppelter Bestimmtheit.',
           ['den gamle', 'det store', 'de små', 'den nye'],
           'I den lange gata min er det mange butikker. Det store kjøpesenteret ligger på hjørnet. De små kafeene er koselige. Den nye parken er fin om sommeren. Det gamle biblioteket er stengt på søndager.',
           ['den/det/de + Adjektiv-e + bestimmtes Substantiv.', 'Genus richtig.'])
L.speak('Her ser dere de gamle husene på Bryggen.', 'Hier seht ihr die alten Häuser auf Bryggen.')
L.save()

# ---------------- L02 denne, dette, disse ----------------
L = Lesson('A2-M12-L02', 'Denne, dette, disse: dieser und jener',
           ['Demonstrativpronomen denne/dette/disse benutzen', 'den/det/de … her/der als Zeigewort kennen', 'Demonstrativ + Adjektiv kombinieren'], 'A2-M12-L01')
L.rule('A2-demonstrativ', 'Zeigewörter',
       ['denne (m/f), dette (n), disse (Pl.) = dieser, diese, dieses (nah). Das Substantiv ist BESTIMMT: denne bilen, dette huset, disse skoene.',
        'den/det/de (betont) = jener, der da: den bilen, det huset. Oft mit her/der: den bilen her (dieses Auto hier), det huset der (das Haus dort).',
        'Mit Adjektiv: denne nye bilen, dette store huset, disse fine skoene (Adjektiv bestimmt, Substantiv bestimmt).',
        'Allein stehend: Hva er dette? (Was ist das?) – Dette er min bror.'],
       table=(['', 'nah', 'fern'], [['m/f', 'denne bilen', 'den bilen (der)'], ['n', 'dette huset', 'det huset (der)'], ['Pl.', 'disse skoene', 'de skoene (der)'], ['mit Adjektiv', 'denne røde jakka', 'den røde jakka der']]),
       ex=[('Denne jakka er for liten.', 'Diese Jacke ist zu klein.'), ('Kan jeg prøve de skoene der?', 'Kann ich die Schuhe dort anprobieren?'), ('Dette lille huset er til salgs.', 'Dieses kleine Haus steht zum Verkauf.')],
       mistakes=[('denne bil', 'denne bilen', 'Nach denne: bestimmtes Substantiv.'), ('denne huset', 'dette huset', 'Neutrum: dette.'), ('disse sko', 'disse skoene', 'Bestimmt.')])
L.word('denne', 'dieser, diese (m/f)', 'pronoun', 'Denne boka er god.', 'Dieses Buch ist gut.')
L.word('dette', 'dieses; das (Neutrum)', 'pronoun', 'Dette huset er gammelt.', 'Dieses Haus ist alt.')
L.word('disse', 'diese (Plural)', 'pronoun', 'Disse eplene er søte.', 'Diese Äpfel sind süß.')
L.noun('sko', 'm', 'Schuh', 'skoen', 'sko', 'skoene', 'Disse skoene er for små.', 'Diese Schuhe sind zu klein.')
L.noun('eple', 'n', 'Apfel', 'eplet', 'epler', 'eplene', 'Disse eplene er fra Hardanger.', 'Diese Äpfel sind aus Hardanger.')
L.noun('størrelse', 'm', 'Größe', 'størrelsen', 'størrelser', 'størrelsene', 'Har du denne i en annen størrelse?', 'Haben Sie das in einer anderen Größe?')
L.noun('kasse', 'm', 'Kasse', 'kassen', 'kasser', 'kassene', 'Du kan betale i kassen der borte.', 'Du kannst dort drüben an der Kasse zahlen.', defSgAlt='kassa')
L.adj('søt', 'süß', 'søtt', 'søte', 'søte epler', 'süße Äpfel', definite='søte')
L.adj('stilig', 'schick', 'stilig', 'stilige', 'en stilig kjole', 'ein schickes Kleid', definite='stilige')
L.verb('passe', 'passen', 'passer', 'passet', 'har passet', 'Passer denne jakka?', 'Passt diese Jacke?')
L.examples([('Denne kjolen er stilig, men den er for dyr.', 'Dieses Kleid ist schick, aber es ist zu teuer.'), ('Disse eplene er fra Hardanger.', 'Diese Äpfel sind aus Hardanger.'),
            ('Har du denne i en større størrelse?', 'Haben Sie das in einer größeren Größe?'), ('Det huset der er over hundre år gammelt.', 'Das Haus dort ist über hundert Jahre alt.'), ('Hva er dette?', 'Was ist das?')])
L.dialog('På markedet', 'Eine Kundin am Obststand.', ('Kunde', 'Selger'), [
    ('A', 'Hvor kommer disse eplene fra?', 'Woher kommen diese Äpfel?'),
    ('B', 'De er fra Hardanger. Disse røde er veldig søte.', 'Sie sind aus Hardanger. Diese roten sind sehr süß.'),
    ('A', 'Og de grønne der?', 'Und die grünen dort?'),
    ('B', 'De er litt sure, men de er perfekte til kake.', 'Sie sind etwas sauer, aber perfekt für Kuchen.'),
    ('A', 'Da tar jeg en kilo av disse og en halv kilo av de grønne.', 'Dann nehme ich ein Kilo von diesen und ein halbes Kilo von den grünen.'),
    ('B', 'Vær så god. Det blir åtti kroner.', 'Bitte schön. Das macht achtzig Kronen.')])
L.cw('___ jakka er for liten.', 'Diese Jacke ist zu klein.', ['Denne', 'Dette', 'Disse'], 'Denne', 'A2-demonstrativ')
L.cw('___ huset er til salgs.', 'Dieses Haus steht zum Verkauf.', ['Dette', 'Denne', 'Disse'], 'Dette', 'A2-demonstrativ')
L.cw('___ skoene passer ikke.', 'Diese Schuhe passen nicht.', ['Disse', 'Denne', 'Dette'], 'Disse', 'A2-demonstrativ')
L.cw('Kan jeg prøve den ___ der?', 'Kann ich die Jacke dort anprobieren?', ['jakka', 'jakke', 'jakkene'], 'jakka', 'A2-demonstrativ')
L.cw('Dette ___ huset er gammelt.', 'Dieses kleine Haus ist alt.', ['lille', 'lite', 'små'], 'lille', 'A2-demonstrativ')
for q, a in [('dieses Buch', ['denne boka', 'denne boken']), ('dieses Haus', 'dette huset'), ('diese Äpfel', 'disse eplene'), ('diese schicke Jacke', ['denne stilige jakka', 'denne stilige jakken'])]:
    L.word_in(q, a, None, 'A2-demonstrativ')
L.fix('Denne bil er rask.', 'Denne bilen er rask.', 'form', 'Nach denne: bestimmtes Substantiv.', 'A2-demonstrativ')
L.fix('Denne eplet er søtt.', 'Dette eplet er søtt.', 'gender', 'Neutrum: dette.', 'A2-demonstrativ')
L.tno('Diese Jacke ist zu klein.', ['Denne jakka er for liten.', 'Denne jakken er for liten.'], 'A2-demonstrativ')
L.tno('Haben Sie das in einer anderen Größe?', ['Har du denne i en annen størrelse?', 'Har dere denne i en annen størrelse?'], 'A2-demonstrativ')
L.tno('Das Haus dort ist alt.', 'Det huset der er gammelt.', 'A2-demonstrativ')
L.tde('Disse eplene er fra Hardanger.', 'Diese Äpfel sind aus Hardanger.', 'A2-demonstrativ')
L.listen('Wofür sind die grünen Äpfel gut?', 'De er litt sure, men de er perfekte til kake.', ['Für Kuchen', 'Zum Essen', 'Für Saft'], 'Für Kuchen')
L.listen('Wie viel kostet alles?', 'Vær så god. Det blir åtti kroner.', ['80 Kronen', '18 Kronen', '800 Kronen'], '80 Kronen')
L.dict('Denne kjolen er stilig, men den er for dyr.', 'Dieses Kleid ist schick, aber es ist zu teuer.')
L.dict('Har du denne i en større størrelse?', 'Haben Sie das in einer größeren Größe?')
L.dbuild('Schreibe einen Dialog im Kleidergeschäft (6 Zeilen) mit denne/dette/disse und den … der.',
         ['denne', 'dette', 'disse', 'den … der', 'passer', 'størrelse'],
         'A: Kan jeg prøve denne genseren?\nB: Ja, prøverommet er der borte.\nA: Den er for stor. Har du denne i small?\nB: Nei, men de blå genserne der er mindre.\nA: Disse er fine! Hva koster de?\nB: Fire hundre kroner.',
         ['denne/dette/disse + bestimmtes Substantiv.', 'Genus richtig.'])
L.speak('Hvor kommer disse eplene fra?', 'Woher kommen diese Äpfel?')
L.save()

# ---------------- L03 Ausnahmen ----------------
L = Lesson('A2-M12-L03', 'Ausnahmen: hele dagen, neste uke, samme sted',
           ['Wörter kennen, nach denen keine doppelte Bestimmtheit steht', 'hele, halve, neste, forrige, samme richtig benutzen', 'Feste Namen und Ausdrücke erkennen'], 'A2-M12-L02')
L.rule('A2-dobbel-unntak', 'Wann kein den/det/de?',
       ['hele / halve: ohne Artikel, Substantiv bestimmt: hele dagen, hele huset, halve året.',
        'neste / forrige: ohne Artikel, Substantiv unbestimmt: neste uke, forrige år, neste stasjon.',
        'samme: mit Artikel, Substantiv meist unbestimmt: den samme jobben / det samme stedet – oder kurz: samme sted, samme tid.',
        'første / siste: mit Artikel und bestimmtem Substantiv: den første dagen, det siste toget. In festen Ausdrücken auch ohne: første gang, siste gang.',
        'In Namen und festen Ausdrücken fällt «den/det» oft weg: Det hvite hus, Den norske kirke, Stortinget; Norske Skog.'],
       table=(['Wort', 'Beispiel'], [['hele', 'hele dagen, hele familien'], ['halve', 'halve kaka'], ['neste', 'neste uke, neste gang'], ['forrige', 'forrige måned'], ['samme', 'samme dag / den samme dagen'],
                                    ['første / siste', 'den første uka / første gang']]),
       ex=[('Det regnet hele dagen.', 'Es hat den ganzen Tag geregnet.'), ('Vi ses neste uke!', 'Wir sehen uns nächste Woche!'), ('Vi bor i samme gate.', 'Wir wohnen in derselben Straße.'), ('Det var første gang jeg så nordlyset.', 'Das war das erste Mal, dass ich das Nordlicht sah.')],
       mistakes=[('hele den dagen', 'hele dagen', 'hele ohne Artikel.'), ('den neste uka', 'neste uke', 'neste ohne Artikel, Substantiv unbestimmt.'), ('hele dag', 'hele dagen', 'Nach hele: bestimmt.')])
L.word('hele', 'ganz', 'adjective', 'Jeg har jobbet hele dagen.', 'Ich habe den ganzen Tag gearbeitet.')
L.word('halve', 'halb', 'adjective', 'Han spiste halve kaka.', 'Er hat den halben Kuchen gegessen.')
L.word('samme', 'derselbe, dieselbe, dasselbe', 'adjective', 'Vi har samme lærer.', 'Wir haben dieselbe Lehrerin.')
L.word('første', 'erste(r)', 'adjective', 'Den første dagen var vanskelig.', 'Der erste Tag war schwierig.')
L.word('siste', 'letzte(r)', 'adjective', 'Når går det siste toget?', 'Wann fährt der letzte Zug?')
L.noun('stasjon', 'm', 'Bahnhof, Station', 'stasjonen', 'stasjoner', 'stasjonene', 'Jeg går av på neste stasjon.', 'Ich steige an der nächsten Station aus.')
L.noun('sted', 'n', 'Ort, Stelle', 'stedet', 'steder', 'stedene', 'Vi møtes på samme sted.', 'Wir treffen uns am selben Ort.')
L.noun('uke', 'f', 'Woche', 'uka', 'uker', 'ukene', 'Neste uke har jeg ferie.', 'Nächste Woche habe ich Urlaub.')
L.examples([('Det regnet hele helga.', 'Es hat das ganze Wochenende geregnet.'), ('Neste gang tar vi toget.', 'Nächstes Mal nehmen wir den Zug.'), ('Den første uka i Norge var vanskelig.', 'Die erste Woche in Norwegen war schwierig.'),
            ('Vi jobber på samme sykehus.', 'Wir arbeiten im selben Krankenhaus.'), ('Når går siste buss?', 'Wann fährt der letzte Bus?')])
L.dialog('Bussen hjem', 'Spät abends an der Bushaltestelle.', ('Mann', 'Kvinne'), [
    ('A', 'Unnskyld, vet du når siste buss går?', 'Entschuldigung, wissen Sie, wann der letzte Bus fährt?'),
    ('B', 'Klokka 00.30, men den var forsinket hele forrige uke.', 'Um 00.30, aber er hatte die ganze letzte Woche Verspätung.'),
    ('A', 'Typisk. Tar du også bussen hver dag?', 'Typisch. Nimmst du auch jeden Tag den Bus?'),
    ('B', 'Ja, jeg tar den samme bussen hver morgen. Bor du på Sagene også?', 'Ja, ich nehme jeden Morgen denselben Bus. Wohnst du auch in Sagene?'),
    ('A', 'Ja, i samme gate som bakeriet.', 'Ja, in derselben Straße wie die Bäckerei.'),
    ('B', 'Da er vi naboer! Neste gang kan vi dele taxi.', 'Dann sind wir Nachbarn! Nächstes Mal können wir uns ein Taxi teilen.')])
L.cw('Det regnet ___ dagen.', 'Es hat den ganzen Tag geregnet.', ['hele', 'den hele', 'hel'], 'hele', 'A2-dobbel-unntak')
L.cw('Vi ses ___ uke!', 'Wir sehen uns nächste Woche!', ['neste', 'den neste', 'nest'], 'neste', 'A2-dobbel-unntak')
L.cw('Jeg går av på neste ___.', 'Ich steige an der nächsten Station aus.', ['stasjon', 'stasjonen', 'stasjoner'], 'stasjon', 'A2-dobbel-unntak')
L.cw('Han spiste halve ___.', 'Er hat den halben Kuchen gegessen.', ['kaka', 'kake', 'kaker'], 'kaka', 'A2-dobbel-unntak')
L.cw('___ første dagen var lang.', 'Der erste Tag war lang.', ['Den', 'Det', '–'], 'Den', 'A2-dobbel-unntak')
L.cw('Vi bor i ___ gate.', 'Wir wohnen in derselben Straße.', ['samme', 'den samme gata', 'det samme'], 'samme', 'A2-dobbel-unntak')
L.fix('Jeg har jobbet hele den dagen.', 'Jeg har jobbet hele dagen.', 'form', 'hele ohne Artikel.', 'A2-dobbel-unntak')
L.fix('Den neste uka har jeg ferie.', 'Neste uke har jeg ferie.', 'form', 'neste + unbestimmtes Substantiv, ohne Artikel.', 'A2-dobbel-unntak')
L.fix('Forrige måneden var travel.', 'Forrige måned var travel.', 'form', 'forrige + unbestimmt.', 'A2-dobbel-unntak')
L.tno('Es hat das ganze Wochenende geregnet.', ['Det regnet hele helga.', 'Det regnet hele helgen.'], 'A2-dobbel-unntak')
L.tno('Nächstes Mal nehmen wir den Zug.', 'Neste gang tar vi toget.', 'A2-dobbel-unntak')
L.tno('Die erste Woche war schwierig.', ['Den første uka var vanskelig.', 'Den første uken var vanskelig.'], 'A2-dobbel-unntak')
L.tno('Wann fährt der letzte Bus?', ['Når går siste buss?', 'Når går den siste bussen?'], 'A2-dobbel-unntak')
L.tde('Vi jobber på samme sykehus.', 'Wir arbeiten im selben Krankenhaus.', 'A2-dobbel-unntak')
L.listen('Wann fährt der letzte Bus?', 'Klokka 00.30, men den var forsinket hele forrige uke.', ['Um 00.30', 'Um 23.30', 'Um 0.13'], 'Um 00.30')
L.listen('Was schlägt die Frau vor?', 'Neste gang kan vi dele taxi.', ['Sich ein Taxi teilen', 'Zusammen laufen', 'Den Zug nehmen'], 'Sich ein Taxi teilen')
L.dict('Den første uka i Norge var vanskelig.', 'Die erste Woche in Norwegen war schwierig.')
L.dict('Neste gang tar vi toget.', 'Nächstes Mal nehmen wir den Zug.')
L.open('Schreibe 5 Sätze über deine erste Zeit in Norwegen oder in einer neuen Stadt mit hele, første, siste, neste und samme.',
       ['hele', 'den første', 'siste', 'neste', 'samme'],
       'Den første uka var veldig vanskelig. Det regnet nesten hele tida. Jeg bodde i samme leilighet som en student fra Spania. Den siste dagen i måneden fikk jeg jobb. Neste år vil jeg ta norskprøven.',
       ['hele/neste/forrige ohne Artikel.', 'den første/siste + bestimmtes Substantiv.'])
L.speak('Unnskyld, vet du når siste buss går?', 'Entschuldigung, wissen Sie, wann der letzte Bus fährt?')
L.save()
