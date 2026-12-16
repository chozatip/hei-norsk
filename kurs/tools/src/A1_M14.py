import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Präteritum -et / -te ----------------
L = Lesson('A1-M14-L01', 'Präteritum: jobbet, spiste',
           ['Die Präteritumformen auf -et und -te bilden', 'Über gestern sprechen', 'Zeitangaben der Vergangenheit benutzen'], 'A1-M13-L05')
L.rule('A1-pret-1', 'Regelmäßige Verben: -et und -te',
       ['Das Präteritum ist für alle Personen gleich: jeg jobbet, du jobbet, de jobbet.',
        'Gruppe 1: -et. Meist Verben mit zwei Konsonanten vor dem -e: jobbe → jobbet, snakke → snakket, vaske → vasket, hente → hentet.',
        'Gruppe 2: -te. Meist Verben mit einem Konsonanten vor dem -e: spise → spiste, lese → leste, kjøpe → kjøpte, lære → lærte.',
        'Die Gruppen sind nicht ganz sicher – im Wörterbuch stehen die Formen. In dieser App sind sie bei jedem Verb angegeben.'],
       table=(['Infinitiv', 'Präsens', 'Präteritum'], [['jobbe', 'jobber', 'jobbet'], ['snakke', 'snakker', 'snakket'], ['vaske', 'vasker', 'vasket'],
                                                     ['spise', 'spiser', 'spiste'], ['lese', 'leser', 'leste'], ['kjøpe', 'kjøper', 'kjøpte']]),
       ex=[('I går jobbet jeg til fem.', 'Gestern habe ich bis fünf gearbeitet.'), ('Vi spiste pizza.', 'Wir haben Pizza gegessen.'), ('Hun kjøpte en ny jakke.', 'Sie hat eine neue Jacke gekauft.')],
       mistakes=[('Jeg jobbete.', 'Jeg jobbet.', 'Endung -et.'), ('Jeg spiset.', 'Jeg spiste.', '«spise» gehört zur -te-Gruppe.')])
L.rule('A1-fortid-tid', 'Zeitangaben der Vergangenheit',
       ['i går (gestern), i forgårs (vorgestern), i går kveld (gestern Abend), i morges (heute Morgen), i helga (am letzten Wochenende), forrige uke (letzte Woche), i fjor (letztes Jahr), for … siden (vor …).',
        'Das Präteritum benutzt man für abgeschlossene Ereignisse mit Zeitangabe: I går spiste vi fisk.',
        'Steht die Zeitangabe vorn: V2 – I går jobbet jeg.'],
       ex=[('Forrige uke var jeg i Oslo.', 'Letzte Woche war ich in Oslo.'), ('I fjor lærte jeg å svømme.', 'Letztes Jahr habe ich schwimmen gelernt.')])
L.verb('snakke', 'sprechen', 'snakker', 'snakket', 'har snakket', 'Vi snakket lenge.', 'Wir haben lange geredet.')
L.verb('kjøpe', 'kaufen', 'kjøper', 'kjøpte', 'har kjøpt', 'Jeg kjøpte brød.', 'Ich habe Brot gekauft.')
L.verb('lese', 'lesen', 'leser', 'leste', 'har lest', 'Hun leste en bok.', 'Sie hat ein Buch gelesen.')
L.verb('vaske', 'waschen, putzen', 'vasker', 'vasket', 'har vasket', 'Jeg vasket kjøkkenet.', 'Ich habe die Küche geputzt.')
L.verb('ringe', 'anrufen', 'ringer', 'ringte', 'har ringt', 'Mamma ringte i går.', 'Mama hat gestern angerufen.')
L.verb('reise', 'reisen', 'reiser', 'reiste', 'har reist', 'Vi reiste til Bergen.', 'Wir sind nach Bergen gefahren.')
L.verb('lage', 'machen', 'lager', 'laget', 'har laget', 'Han laget middag.', 'Er hat das Essen gekocht.')
L.verb('hjelpe', 'helfen', 'hjelper', 'hjalp', 'har hjulpet', 'Hun hjalp meg.', 'Sie hat mir geholfen.')
L.word('i går', 'gestern', 'adverb', 'I går regnet det.', 'Gestern hat es geregnet.')
L.word('forrige', 'letzte(r), vorige(r)', 'adjective', 'Forrige uke var jeg syk.', 'Letzte Woche war ich krank.')
L.word('i fjor', 'letztes Jahr', 'adverb', 'I fjor flyttet vi.', 'Letztes Jahr sind wir umgezogen.')
L.examples([('I går jobbet jeg til fem.', 'Gestern habe ich bis fünf gearbeitet.'), ('Etterpå kjøpte jeg mat og laget middag.', 'Danach habe ich Essen gekauft und gekocht.'),
            ('Om kvelden leste jeg en bok.', 'Abends habe ich ein Buch gelesen.'), ('Mamma ringte i går kveld.', 'Mama hat gestern Abend angerufen.'),
            ('I fjor reiste vi til Lofoten.', 'Letztes Jahr sind wir zu den Lofoten gefahren.')])
L.dialog('Hva gjorde du i går?', 'Zwei Kollegen am Montagmorgen.', ('Kari', 'Jens'), [
    ('A', 'God morgen! Hadde du en fin helg?', 'Guten Morgen! Hattest du ein schönes Wochenende?'),
    ('B', 'Ja, takk. På lørdag vasket jeg leiligheten.', 'Ja, danke. Am Samstag habe ich die Wohnung geputzt.'),
    ('A', 'Kjedelig! Og på søndag?', 'Langweilig! Und am Sonntag?'),
    ('B', 'Da reiste vi til hytta. Vi laget mat ute og snakket med naboene.', 'Da sind wir zur Hütte gefahren. Wir haben draußen gekocht und mit den Nachbarn geredet.'),
    ('A', 'Høres hyggelig ut!', 'Klingt gemütlich!')])
for inf, acc in [('jobbe', 'jobbet'), ('spise', 'spiste'), ('snakke', 'snakket'), ('kjøpe', 'kjøpte'), ('lese', 'leste'), ('vaske', 'vasket')]:
    L.vconj(f'å {inf} → i går', 'Präteritum', [acc, 'jeg ' + acc], 'A1-pret-1')
L.cw('I går ___ jeg pizza.', 'Gestern habe ich Pizza gegessen.', ['spiste', 'spiser', 'spiset'], 'spiste', 'A1-pret-1')
L.cw('Hun ___ en ny jakke i fjor.', 'Sie hat letztes Jahr eine neue Jacke gekauft.', ['kjøpte', 'kjøpet', 'kjøper'], 'kjøpte', 'A1-pret-1')
L.tense('Jeg jobber til fem.', 'Präteritum (i går)', ['Jeg jobbet til fem.', 'I går jobbet jeg til fem.'], 'A1-pret-1')
L.tense('Vi snakker lenge.', 'Präteritum', 'Vi snakket lenge.', 'A1-pret-1')
L.tno('Gestern habe ich gearbeitet.', ['I går jobbet jeg.', 'Jeg jobbet i går.'], 'A1-pret-1', [('i går jeg jobbet', 'order', 'V2: I går jobbet jeg.')])
L.tno('Wir haben Pizza gegessen.', 'Vi spiste pizza.', 'A1-pret-1')
L.tno('Letztes Jahr sind wir nach Bergen gefahren.', ['I fjor reiste vi til Bergen.', 'Vi reiste til Bergen i fjor.'], 'A1-fortid-tid')
L.fix('I går jeg leste en bok.', 'I går leste jeg en bok.', 'order', 'V2: I går leste jeg …', 'A1-fortid-tid')
L.fix('Hun snakkte med meg.', 'Hun snakket med meg.', 'form', '«snakke» → snakket.', 'A1-pret-1')
L.listen('Was hat Jens am Samstag gemacht?', 'På lørdag vasket jeg leiligheten.', ['Die Wohnung geputzt', 'Zur Hütte gefahren', 'Gekocht'], 'Die Wohnung geputzt')
L.listen('Präsens oder Präteritum?', 'Vi laget mat ute.', ['Präteritum', 'Präsens'], 'Präteritum')
L.dict('I går jobbet jeg til fem.', 'Gestern habe ich bis fünf gearbeitet.')
L.dict('Mamma ringte i går kveld.', 'Mama hat gestern Abend angerufen.')
L.open('Was hast du gestern gemacht? (5 Sätze im Präteritum mit -et/-te-Verben)',
       ['I går …', 'jobbet', 'spiste', 'kjøpte', 'leste', 'ringte', 'snakket', 'vasket'],
       ['I går jobbet jeg til fire.', 'Etterpå kjøpte jeg mat.', 'Jeg laget middag og spiste med familien.', 'Om kvelden ringte jeg til en venn.', 'Til slutt leste jeg litt.'],
       ['Präteritum für alle Personen gleich.', 'V2 nach «I går».', '-et oder -te richtig.'])
L.speak('I går jobbet jeg, og etterpå kjøpte jeg mat.', 'Gestern habe ich gearbeitet, und danach habe ich Essen gekauft.')
L.save()

# ---------------- L02 Präteritum -de / -dde ----------------
L = Lesson('A1-M14-L02', 'Präteritum: prøvde, bodde',
           ['Die Präteritumformen auf -de und -dde bilden', 'Alle vier regelmäßigen Gruppen kennen'], 'A1-M14-L01')
L.rule('A1-pret-2', 'Gruppen 3 und 4: -de und -dde',
       ['Gruppe 3: -de. Verben, deren Stamm auf -v, -g oder Diphthong endet: prøve → prøvde, leve → levde, eie → eide, leie → leide.',
        'Gruppe 4: -dde. Kurze Verben, die auf betonten Vokal enden: bo → bodde, tro → trodde, nå → nådde, sy → sydde.',
        'Übersicht: -et (jobbet), -te (spiste), -de (prøvde), -dde (bodde).'],
       table=(['Gruppe', 'Infinitiv', 'Präteritum'], [['1 -et', 'jobbe', 'jobbet'], ['2 -te', 'spise', 'spiste'], ['3 -de', 'prøve', 'prøvde'], ['4 -dde', 'bo', 'bodde']]),
       ex=[('Jeg bodde i Berlin i ti år.', 'Ich habe zehn Jahre in Berlin gewohnt.'), ('Vi prøvde brunost.', 'Wir haben Braunkäse probiert.'), ('Jeg trodde det var søndag.', 'Ich dachte, es sei Sonntag.')],
       mistakes=[('Jeg boet i Berlin.', 'Jeg bodde i Berlin.', '«bo» → bodde.'), ('Hun prøvet.', 'Hun prøvde.', '«prøve» → prøvde.')])
L.verb('prøve', 'versuchen, probieren', 'prøver', 'prøvde', 'har prøvd', 'Vi prøvde fiskesuppe.', 'Wir haben Fischsuppe probiert.')
L.verb('bo', 'wohnen', 'bor', 'bodde', 'har bodd', 'Han bodde i Paris.', 'Er hat in Paris gewohnt.')
L.verb('tro', 'glauben', 'tror', 'trodde', 'har trodd', 'Jeg trodde du var hjemme.', 'Ich dachte, du wärst zu Hause.')
L.verb('leve', 'leben', 'lever', 'levde', 'har levd', 'Bestefar levde til han var nitti.', 'Opa lebte, bis er neunzig war.')
L.verb('leie', 'mieten', 'leier', 'leide', 'har leid', 'Vi leide en bil.', 'Wir haben ein Auto gemietet.')
L.verb('nå', 'erreichen, schaffen', 'når', 'nådde', 'har nådd', 'Vi nådde bussen.', 'Wir haben den Bus erwischt.')
L.verb('greie', 'schaffen', 'greier', 'greide', 'har greid', 'Jeg greide testen!', 'Ich habe den Test geschafft!')
L.verb('like', 'mögen', 'liker', 'likte', 'har likt', 'Jeg likte filmen.', 'Ich mochte den Film.')
L.verb('høre', 'hören', 'hører', 'hørte', 'har hørt', 'Jeg hørte ikke klokka.', 'Ich habe den Wecker nicht gehört.')
L.examples([('Før bodde jeg i München.', 'Früher habe ich in München gewohnt.'), ('I sommer leide vi en hytte.', 'Diesen Sommer haben wir eine Hütte gemietet.'),
            ('Jeg prøvde å ringe deg.', 'Ich habe versucht, dich anzurufen.'), ('Vi nådde toget i siste øyeblikk.', 'Wir haben den Zug im letzten Moment erwischt.'),
            ('Jeg trodde det var lørdag.', 'Ich dachte, es sei Samstag.')])
L.dialog('Ferieminner', 'Zwei Freunde sprechen über den letzten Urlaub.', ('Hanne', 'Tim'), [
    ('A', 'Hvor var du i ferien?', 'Wo warst du in den Ferien?'),
    ('B', 'Vi leide en hytte på Lofoten.', 'Wir haben eine Hütte auf den Lofoten gemietet.'),
    ('A', 'Så fint! Likte dere det?', 'Wie schön! Hat es euch gefallen?'),
    ('B', 'Ja, veldig. Vi prøvde å fiske, og jeg greide å få en torsk!', 'Ja, sehr. Wir haben versucht zu angeln, und ich habe es geschafft, einen Dorsch zu fangen!'),
    ('A', 'Wow! Jeg trodde du ikke likte fisk.', 'Wow! Ich dachte, du magst keinen Fisch.'),
    ('B', 'Nå gjør jeg det!', 'Jetzt schon!')])
for inf, acc in [('bo', 'bodde'), ('prøve', 'prøvde'), ('tro', 'trodde'), ('leie', 'leide'), ('like', 'likte'), ('høre', 'hørte')]:
    L.vconj(f'å {inf} → i går', 'Präteritum', [acc, 'jeg ' + acc], 'A1-pret-2')
L.cw('Før ___ jeg i Hamburg.', 'Früher habe ich in Hamburg gewohnt.', ['bodde', 'boet', 'bor'], 'bodde', 'A1-pret-2')
L.cw('Vi ___ en bil i ferien.', 'Wir haben im Urlaub ein Auto gemietet.', ['leide', 'leiet', 'leier'], 'leide', 'A1-pret-2')
L.cw('Jeg ___ ikke klokka i morges.', 'Ich habe heute Morgen den Wecker nicht gehört.', ['hørte', 'hørde', 'hører'], 'hørte', 'A1-pret-2')
L.tense('Jeg bor i Bergen.', 'Präteritum (i fjor)', ['Jeg bodde i Bergen.', 'I fjor bodde jeg i Bergen.'], 'A1-pret-2')
L.tense('Hun prøver brunost.', 'Präteritum', 'Hun prøvde brunost.', 'A1-pret-2')
L.tno('Ich habe zehn Jahre in Berlin gewohnt.', 'Jeg bodde i Berlin i ti år.', 'A1-pret-2')
L.tno('Ich dachte, du wärst krank.', 'Jeg trodde du var syk.', 'A1-pret-2')
L.tno('Wir haben den Bus erwischt.', 'Vi nådde bussen.', 'A1-pret-2')
L.fix('Vi boet i Oslo i fem år.', 'Vi bodde i Oslo i fem år.', 'form', '«bo» → bodde.', 'A1-pret-2')
L.fix('Jeg prøvet å ringe.', 'Jeg prøvde å ringe.', 'form', '«prøve» → prøvde.', 'A1-pret-2')
L.listen('Wo hat Tim Urlaub gemacht?', 'Vi leide en hytte på Lofoten.', ['Auf den Lofoten', 'In Bergen', 'In Schweden'], 'Auf den Lofoten')
L.listen('Was hat Tim geschafft?', 'Vi prøvde å fiske, og jeg greide å få en torsk!', ['Einen Dorsch zu fangen', 'Ski zu fahren', 'Den Zug zu erreichen'], 'Einen Dorsch zu fangen')
L.dict('Før bodde jeg i München.', 'Früher habe ich in München gewohnt.')
L.open('Wo hast du früher gewohnt? Was hast du im letzten Urlaub probiert oder geschafft? (4–5 Sätze)',
       ['Før bodde jeg …', 'I ferien leide vi …', 'Vi prøvde …', 'Jeg greide …', 'Jeg likte …'],
       ['Før bodde jeg i Stuttgart.', 'I fjor leide vi en leilighet i Spania.', 'Vi prøvde mye god mat.', 'Jeg likte stranden best.', 'Jeg greide å snakke litt spansk!'],
       ['Gruppen -et/-te/-de/-dde richtig.', 'V2 nach Zeitangabe.', 'Präteritum für abgeschlossene Ereignisse.'])
L.speak('Før bodde jeg i Tyskland.', 'Früher habe ich in Deutschland gewohnt.')
L.save()

# ---------------- L03 Unregelmäßige Verben ----------------
L = Lesson('A1-M14-L03', 'Unregelmäßige Verben im Präteritum',
           ['Die häufigsten unregelmäßigen Präteritumformen kennen', 'var und hadde sicher benutzen'], 'A1-M14-L02')
L.rule('A1-pret-sterk', 'Die wichtigsten unregelmäßigen Formen',
       ['Viele häufige Verben ändern im Präteritum ihren Vokal – wie im Deutschen (gehen → ging):',
        'være → var · ha → hadde · gå → gikk · komme → kom · se → så · ta → tok · gjøre → gjorde · si → sa · få → fikk · drikke → drakk · sove → sov · skrive → skrev · finne → fant · gi → ga · stå → sto · sitte → satt · ligge → lå · bli → ble · dra → dro · vite → visste.',
        'Diese Formen sollte man auswendig lernen – sie kommen ständig vor.'],
       table=(['Infinitiv', 'Präsens', 'Präteritum', 'Deutsch'], [['være', 'er', 'var', 'sein'], ['ha', 'har', 'hadde', 'haben'], ['gå', 'går', 'gikk', 'gehen'],
                                                               ['komme', 'kommer', 'kom', 'kommen'], ['se', 'ser', 'så', 'sehen'], ['ta', 'tar', 'tok', 'nehmen'],
                                                               ['gjøre', 'gjør', 'gjorde', 'tun'], ['si', 'sier', 'sa', 'sagen'], ['få', 'får', 'fikk', 'bekommen'],
                                                               ['drikke', 'drikker', 'drakk', 'trinken'], ['sove', 'sover', 'sov', 'schlafen'], ['skrive', 'skriver', 'skrev', 'schreiben']]),
       ex=[('I går var jeg syk.', 'Gestern war ich krank.'), ('Vi hadde det fint.', 'Wir hatten es schön.'), ('Hun gikk hjem klokka ti.', 'Sie ist um zehn nach Hause gegangen.')],
       mistakes=[('Jeg gåtte.', 'Jeg gikk.', '«gå» ist unregelmäßig: gikk.'), ('Han sier i går …', 'Han sa i går …', 'Präteritum von si: sa.')])
L.verb('være', 'sein', 'er', 'var', 'har vært', 'Det var kaldt i går.', 'Gestern war es kalt.')
L.verb('ha', 'haben', 'har', 'hadde', 'har hatt', 'Vi hadde det gøy.', 'Wir hatten Spaß.')
L.verb('komme', 'kommen', 'kommer', 'kom', 'har kommet', 'Hun kom for sent.', 'Sie kam zu spät.')
L.verb('gjøre', 'tun, machen', 'gjør', 'gjorde', 'har gjort', 'Hva gjorde du i går?', 'Was hast du gestern gemacht?')
L.verb('si', 'sagen', 'sier', 'sa', 'har sagt', 'Hva sa du?', 'Was hast du gesagt?')
L.verb('få', 'bekommen, dürfen', 'får', 'fikk', 'har fått', 'Jeg fikk en gave.', 'Ich habe ein Geschenk bekommen.')
L.verb('skrive', 'schreiben', 'skriver', 'skrev', 'har skrevet', 'Hun skrev et brev.', 'Sie hat einen Brief geschrieben.')
L.verb('gi', 'geben', 'gir', 'ga', 'har gitt', 'Han ga meg en blomst.', 'Er hat mir eine Blume gegeben.')
L.verb('vite', 'wissen', 'vet', 'visste', 'har visst', 'Jeg visste ikke det.', 'Das wusste ich nicht.')
L.verb('drikke', 'trinken', 'drikker', 'drakk', 'har drukket', 'Vi drakk kaffe.', 'Wir haben Kaffee getrunken.')
L.noun('gave', 'en', 'Geschenk', 'gaven', 'gaver', 'gavene', 'Takk for gaven!', 'Danke für das Geschenk!')
L.noun('brev', 'et', 'Brief', 'brevet', 'brev', 'brevene', 'Jeg fikk et brev.', 'Ich habe einen Brief bekommen.')
L.examples([('I går var det fint vær.', 'Gestern war schönes Wetter.'), ('Vi gikk en tur og drakk kaffe.', 'Wir sind spazieren gegangen und haben Kaffee getrunken.'),
            ('Hun kom hjem sent.', 'Sie kam spät nach Hause.'), ('Jeg fikk en fin gave.', 'Ich habe ein schönes Geschenk bekommen.'),
            ('Hva sa han? – Han sa at han var trøtt.', 'Was hat er gesagt? – Er hat gesagt, dass er müde war.')])
L.dialog('Bursdagen', 'Am Tag nach einer Geburtstagsfeier.', ('Linn', 'Ali'), [
    ('A', 'Hvordan var bursdagen din?', 'Wie war dein Geburtstag?'),
    ('B', 'Den var kjempefin! Mange venner kom.', 'Er war super! Viele Freunde sind gekommen.'),
    ('A', 'Fikk du mange gaver?', 'Hast du viele Geschenke bekommen?'),
    ('B', 'Ja, og mamma ga meg en ny sykkel.', 'Ja, und Mama hat mir ein neues Fahrrad geschenkt.'),
    ('A', 'Så heldig! Hva gjorde dere?', 'Was für ein Glück! Was habt ihr gemacht?'),
    ('B', 'Vi spiste kake, og etterpå gikk vi på kino. Jeg sov til tolv i dag!', 'Wir haben Kuchen gegessen und danach sind wir ins Kino gegangen. Ich habe heute bis zwölf geschlafen!')])
for inf, acc in [('være', 'var'), ('ha', 'hadde'), ('gå', 'gikk'), ('komme', 'kom'), ('se', 'så'), ('ta', 'tok'), ('gjøre', 'gjorde'), ('få', 'fikk'), ('sove', 'sov'), ('drikke', 'drakk')]:
    L.vconj(f'å {inf} → i går', 'Präteritum', [acc, 'jeg ' + acc], 'A1-pret-sterk')
L.cw('I går ___ jeg syk.', 'Gestern war ich krank.', ['var', 'er', 'været'], 'var', 'A1-pret-sterk')
L.cw('Vi ___ det veldig fint.', 'Wir hatten es sehr schön.', ['hadde', 'har', 'hatt'], 'hadde', 'A1-pret-sterk')
L.cw('Hun ___ hjem klokka ti.', 'Sie ist um zehn nach Hause gegangen.', ['gikk', 'gådde', 'går'], 'gikk', 'A1-pret-sterk')
L.tense('Vi tar bussen.', 'Präteritum', 'Vi tok bussen.', 'A1-pret-sterk')
L.tense('Hva gjør du?', 'Präteritum', 'Hva gjorde du?', 'A1-pret-sterk')
L.tno('Gestern war es kalt.', ['I går var det kaldt.', 'Det var kaldt i går.'], 'A1-pret-sterk')
L.tno('Ich habe ein Geschenk bekommen.', ['Jeg fikk en gave.', 'Jeg fikk ei gave.'], 'A1-pret-sterk')
L.tno('Was hast du gestern gemacht?', 'Hva gjorde du i går?', 'A1-pret-sterk')
L.tno('Das wusste ich nicht.', ['Jeg visste ikke det.', 'Det visste jeg ikke.'], 'A1-pret-sterk')
L.fix('Han gådde til jobben.', 'Han gikk til jobben.', 'form', '«gå» → gikk.', 'A1-pret-sterk')
L.fix('Vi haddet det gøy.', 'Vi hadde det gøy.', 'form', '«ha» → hadde.', 'A1-pret-sterk')
L.listen('Was hat Ali von seiner Mutter bekommen?', 'Ja, og mamma ga meg en ny sykkel.', ['Ein neues Fahrrad', 'Einen Kuchen', 'Kinokarten'], 'Ein neues Fahrrad')
L.listen('Bis wann hat Ali geschlafen?', 'Jeg sov til tolv i dag!', ['Bis zwölf', 'Bis zehn', 'Bis zwei'], 'Bis zwölf')
L.dict('I går var det fint vær.', 'Gestern war schönes Wetter.')
L.dict('Vi gikk en tur og drakk kaffe.', 'Wir sind spazieren gegangen und haben Kaffee getrunken.')
L.retell('Erzähle den Dialog «Bursdagen» in 4–5 Sätzen nach (Präteritum, 3. Person: Ali …).',
         ['Ali hadde …', 'mange venner kom', 'han fikk', 'mora ga ham', 'de spiste', 'de gikk', 'han sov'],
         ['Ali hadde bursdag i går.', 'Mange venner kom.', 'Han fikk mange gaver, og mora ga ham en ny sykkel.', 'De spiste kake og gikk på kino.', 'I dag sov han til tolv.'],
         ['Unregelmäßige Formen richtig (kom, fikk, ga, gikk, sov).', 'V2.', 'Personalpronomen: han / de.'])
L.speak('Hvordan var bursdagen din?', 'Wie war dein Geburtstag?')
L.save()

# ---------------- L04 Erzählen ----------------
L = Lesson('A1-M14-L04', 'Von einem vergangenen Tag erzählen',
           ['Einen zusammenhängenden Text in der Vergangenheit schreiben', 'Reihenfolge und Zeit verbinden: først, så, etterpå, da', '«da» als Zeitwort benutzen'], 'A1-M14-L03')
L.rule('A1-fortelle', 'Eine Geschichte erzählen',
       ['Verbinde Sätze mit først, så, etterpå, senere (später), til slutt. Jedes Mal: V2.',
        '«da» = da/dann (zu diesem Zeitpunkt): Klokka åtte kom bussen. Da gikk jeg på.',
        '«og» und «men» ändern die Wortstellung nicht: Jeg var trøtt, men jeg gikk på jobb.',
        'Bleibe in der Zeit: Wenn du im Präteritum erzählst, benutze Präteritum für alle Ereignisse.'],
       ex=[('Først spiste vi frokost. Så gikk vi på tur.', 'Zuerst haben wir gefrühstückt. Dann sind wir wandern gegangen.'), ('Da begynte det å regne.', 'Da fing es an zu regnen.'),
           ('Til slutt kom vi hjem.', 'Schließlich kamen wir nach Hause.')],
       mistakes=[('Så vi gikk hjem.', 'Så gikk vi hjem.', 'V2 nach «så».'), ('I går jeg står opp …', 'I går sto jeg opp …', 'Im Präteritum bleiben, V2.')])
L.verb('begynne', 'anfangen', 'begynner', 'begynte', 'har begynt', 'Det begynte å regne.', 'Es fing an zu regnen.')
L.verb('stå opp', 'aufstehen', 'står opp', 'sto opp', 'har stått opp', 'Jeg sto opp klokka sju.', 'Ich bin um sieben aufgestanden.')
L.verb('legge seg', 'ins Bett gehen', 'legger seg', 'la seg', 'har lagt seg', 'Jeg la meg sent.', 'Ich bin spät ins Bett gegangen.')
L.verb('møte', 'treffen', 'møter', 'møtte', 'har møtt', 'Jeg møtte en venn i byen.', 'Ich habe einen Freund in der Stadt getroffen.')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Jeg glemte paraplyen.', 'Ich habe den Regenschirm vergessen.')
L.verb('bli', 'werden', 'blir', 'ble', 'har blitt', 'Jeg ble våt.', 'Ich wurde nass.')
L.noun('paraply', 'en', 'Regenschirm', 'paraplyen', 'paraplyer', 'paraplyene', 'Ta med paraply!', 'Nimm einen Regenschirm mit!')
L.adj('våt', 'nass', 'vått', 'våte', 'Jeg ble helt våt.', 'Ich wurde ganz nass.')
L.word('senere', 'später', 'adverb', 'Senere gikk vi hjem.', 'Später gingen wir nach Hause.')
L.word('da', 'da, dann (zu dem Zeitpunkt)', 'adverb', 'Da begynte det å regne.', 'Da fing es an zu regnen.')
L.examples([('I går sto jeg opp klokka sju.', 'Gestern bin ich um sieben aufgestanden.'), ('Først spiste jeg frokost, så tok jeg bussen.', 'Zuerst habe ich gefrühstückt, dann habe ich den Bus genommen.'),
            ('I byen møtte jeg en venn.', 'In der Stadt habe ich einen Freund getroffen.'), ('Da begynte det å regne, og jeg glemte paraplyen.', 'Da fing es an zu regnen, und ich hatte den Regenschirm vergessen.'),
            ('Til slutt kom jeg hjem helt våt.', 'Schließlich kam ich ganz nass nach Hause.')])
L.dialog('En dårlig dag', 'Nora erzählt von ihrem Tag.', ('Venninne', 'Nora'), [
    ('A', 'Du ser sliten ut. Hva skjedde?', 'Du siehst müde aus. Was ist passiert?'),
    ('B', 'Først hørte jeg ikke vekkerklokka.', 'Zuerst habe ich den Wecker nicht gehört.'),
    ('A', 'Å nei!', 'Oh nein!'),
    ('B', 'Så gikk bussen rett foran meg. Da måtte jeg gå til jobben.', 'Dann ist mir der Bus direkt vor der Nase weggefahren. Da musste ich zur Arbeit laufen.'),
    ('A', 'Og så?', 'Und dann?'),
    ('B', 'Det begynte å regne, og jeg glemte paraplyen. Til slutt kom jeg våt og sent på jobb!', 'Es fing an zu regnen, und ich hatte den Regenschirm vergessen. Am Ende kam ich nass und zu spät zur Arbeit!')])
L.cw('Først spiste vi. ___ gikk vi hjem.', 'Zuerst haben wir gegessen. Dann sind wir nach Hause gegangen.', ['Så', 'Og', 'Men'], 'Så', 'A1-fortelle')
L.pick('Dann sind wir nach Hause gegangen.', ['Så gikk vi hjem.', 'Så vi gikk hjem.', 'Så vi går hjem.'], 'Så gikk vi hjem.', rule='A1-fortelle')
L.pick('Da fing es an zu regnen.', ['Da begynte det å regne.', 'Da det begynte å regne.', 'Da begynner det regne.'], 'Da begynte det å regne.', rule='A1-fortelle')
L.tense('Jeg står opp klokka sju.', 'Präteritum', 'Jeg sto opp klokka sju.', 'A1-pret-sterk')
L.tense('Vi møter Kari i byen.', 'Präteritum', 'Vi møtte Kari i byen.', 'A1-pret-2')
L.tno('Gestern bin ich spät ins Bett gegangen.', ['I går la jeg meg sent.', 'Jeg la meg sent i går.'], 'A1-fortelle')
L.tno('Zuerst habe ich gefrühstückt, dann habe ich den Bus genommen.', ['Først spiste jeg frokost, så tok jeg bussen.', 'Først spiste jeg frokost, og så tok jeg bussen.'], 'A1-fortelle', [('så jeg tok', 'order', 'V2 nach «så».')])
L.tno('Ich habe den Regenschirm vergessen.', 'Jeg glemte paraplyen.', 'A1-fortelle')
L.fix('Etterpå vi gikk på kino.', 'Etterpå gikk vi på kino.', 'order', 'V2 nach «etterpå».', 'A1-fortelle')
L.fix('I går jeg står opp sent.', 'I går sto jeg opp sent.', 'form', 'Präteritum + V2: I går sto jeg opp …', 'A1-fortelle')
L.listen('Was ist Nora zuerst passiert?', 'Først hørte jeg ikke vekkerklokka.', ['Sie hat den Wecker nicht gehört.', 'Der Bus ist weggefahren.', 'Es hat geregnet.'], 'Sie hat den Wecker nicht gehört.')
L.listen('Wie kam Nora zur Arbeit?', 'Til slutt kom jeg våt og sent på jobb!', ['Nass und zu spät', 'Pünktlich', 'Mit dem Taxi'], 'Nass und zu spät')
L.dict('Først spiste jeg frokost, så tok jeg bussen.', 'Zuerst habe ich gefrühstückt, dann habe ich den Bus genommen.')
L.reading('Søndagen min', [
    ('På søndag sto jeg opp klokka ni.', 'Am Sonntag bin ich um neun aufgestanden.'),
    ('Først drakk jeg kaffe og leste avisen.', 'Zuerst habe ich Kaffee getrunken und Zeitung gelesen.'),
    ('Så ringte Lise. Hun ville gå på tur.', 'Dann hat Lise angerufen. Sie wollte wandern gehen.'),
    ('Vi tok bussen til skogen og gikk i tre timer.', 'Wir haben den Bus zum Wald genommen und sind drei Stunden gewandert.'),
    ('Etterpå spiste vi vafler på en kafé.', 'Danach haben wir in einem Café Waffeln gegessen.'),
    ('Om kvelden var jeg veldig trøtt, så jeg la meg klokka ti.', 'Abends war ich sehr müde, deshalb bin ich um zehn ins Bett gegangen.')],
    [('Was hat die Person zuerst gemacht?', ['Kaffee getrunken und Zeitung gelesen', 'Lise angerufen', 'Waffeln gegessen'], 'Kaffee getrunken und Zeitung gelesen'),
     ('Wie lange sind sie gewandert?', ['Drei Stunden', 'Eine Stunde', 'Den ganzen Tag'], 'Drei Stunden'),
     ('Wann ist die Person ins Bett gegangen?', ['Um zehn', 'Um neun', 'Um zwölf'], 'Um zehn')])
L.essay('Erzähle von deinem letzten Wochenende (8–10 Sätze). Benutze først, så, etterpå, da, til slutt und mindestens 5 unregelmäßige Verben.',
        ['Først …', 'Så …', 'Etterpå …', 'Da …', 'Til slutt …', 'var', 'hadde', 'gikk', 'kom', 'tok', 'fikk', 'sov'],
        'På lørdag sov jeg lenge. Først spiste jeg frokost med familien. Så gikk vi på markedet i byen. Der kjøpte vi grønnsaker og blomster. Etterpå tok vi bussen hjem. Om kvelden kom noen venner på besøk. Vi lagde pizza og hadde det veldig hyggelig. På søndag regnet det, så vi var hjemme. Da så vi en film. Til slutt la jeg meg tidlig.',
        ['Alle Ereignisse im Präteritum.', 'V2 nach først/så/etterpå/da/til slutt.', 'Mindestens 5 unregelmäßige Verben richtig.'], minWords=60)
L.speak('Først hørte jeg ikke vekkerklokka.', 'Zuerst habe ich den Wecker nicht gehört.')
L.save()
print('A1-M14 ok')
