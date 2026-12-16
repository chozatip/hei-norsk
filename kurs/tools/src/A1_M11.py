import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Lebensmittel ----------------
L = Lesson('A1-M11-L01', 'Lebensmittel',
           ['Wichtige Lebensmittel benennen', 'Sagen, was man gern isst: liker, liker ikke, er glad i', 'Zählbares und Unzählbares unterscheiden'], 'A1-M10-L04')
L.rule('A1-like', 'mögen: liker, er glad i',
       ['«å like» = mögen: Jeg liker fisk. Verneint: Jeg liker ikke ost.',
        '«være glad i» = sehr gern mögen, lieben (Essen, Menschen): Jeg er glad i sjokolade.',
        '«foretrekke» = lieber mögen: Jeg foretrekker te.',
        'Allgemein über Essen spricht man ohne Artikel: Jeg spiser ikke kjøtt. Jeg liker brød.'],
       ex=[('Jeg liker epler, men ikke bananer.', 'Ich mag Äpfel, aber keine Bananen.'), ('Barna er glad i pizza.', 'Die Kinder lieben Pizza.'),
           ('Jeg foretrekker brunost.', 'Ich mag lieber Braunkäse.')],
       mistakes=[('Jeg liker den fisk.', 'Jeg liker fisk.', 'Allgemein: ohne Artikel.'), ('Jeg er glad for sjokolade.', 'Jeg er glad i sjokolade.', 'gern mögen = glad i.')])
L.rule('A1-tellbar', 'Zählbar oder unzählbar?',
       ['Zählbare Wörter haben Plural: ett egg, to egg; en tomat, tre tomater.',
        'Unzählbare Wörter (Stoffe) stehen ohne Artikel und ohne Plural: brød, melk, ost, smør, kjøtt, ris.',
        'Für Mengen: mye (viel) + unzählbar, mange (viele) + Plural: mye brød, mange epler.'],
       ex=[('Vi trenger mye melk og mange egg.', 'Wir brauchen viel Milch und viele Eier.'), ('Hun kjøper brød og ost.', 'Sie kauft Brot und Käse.')],
       mistakes=[('mange melk', 'mye melk', 'Unzählbar: mye.'), ('to brød (als Stoff)', 'to brød = zwei Brote (Laibe)', '«brød» kann auch zählbar sein: et brød = ein Laib.')])
L.mass('brød', 'et', 'Brot', 'Jeg spiser brød til frokost.', 'Ich esse Brot zum Frühstück.', note='zählbar als Laib: et brød, to brød.')
L.mass('ost', 'en', 'Käse', 'Jeg liker ost.', 'Ich mag Käse.')
L.mass('brunost', 'en', 'Braunkäse (süßlicher Molkenkäse)', 'Brunost er typisk norsk.', 'Braunkäse ist typisch norwegisch.')
L.mass('smør', 'et', 'Butter', 'Smøret står i kjøleskapet.', 'Die Butter steht im Kühlschrank.')
L.mass('ris', 'en', 'Reis', 'Vi spiser ris og kylling.', 'Wir essen Reis und Hähnchen.')
L.mass('kylling', 'en', 'Hähnchen', 'Jeg lager kylling til middag.', 'Ich mache Hähnchen zum Abendessen.')
L.noun('egg', 'et', 'Ei', 'egget', 'egg', 'eggene', 'Jeg spiser et egg til frokost.', 'Ich esse ein Ei zum Frühstück.')
L.noun('potet', 'en', 'Kartoffel', 'poteten', 'poteter', 'potetene', 'Vi spiser fisk og poteter.', 'Wir essen Fisch und Kartoffeln.')
L.noun('tomat', 'en', 'Tomate', 'tomaten', 'tomater', 'tomatene', 'Tomatene er røde.', 'Die Tomaten sind rot.')
L.noun('banan', 'en', 'Banane', 'bananen', 'bananer', 'bananene', 'Barna liker bananer.', 'Die Kinder mögen Bananen.')
L.noun('pølse', 'ei', 'Würstchen', 'pølsa', 'pølser', 'pølsene', 'Vi griller pølser.', 'Wir grillen Würstchen.')
L.mass('grønnsaker', 'en', 'Gemüse', 'Spis mer grønnsaker!', 'Iss mehr Gemüse!', note='Meist Plural: grønnsaker.')
L.mass('frukt', 'en', 'Obst', 'Jeg spiser frukt hver dag.', 'Ich esse jeden Tag Obst.')
L.verb('like', 'mögen', 'liker', 'likte', 'har likt', 'Liker du fisk?', 'Magst du Fisch?')
L.verb('foretrekke', 'bevorzugen, lieber mögen', 'foretrekker', 'foretrakk', 'har foretrukket', 'Jeg foretrekker te.', 'Ich trinke lieber Tee.')
L.word('mye', 'viel (unzählbar)', 'adverb', 'Vi spiser mye fisk.', 'Wir essen viel Fisch.')
L.examples([('Til frokost spiser jeg brød med ost.', 'Zum Frühstück esse ich Brot mit Käse.'), ('Liker du brunost?', 'Magst du Braunkäse?'),
            ('Jeg er glad i fisk og poteter.', 'Ich esse sehr gern Fisch und Kartoffeln.'), ('Vi trenger mye melk og mange egg.', 'Wir brauchen viel Milch und viele Eier.'),
            ('Barna liker ikke grønnsaker.', 'Die Kinder mögen kein Gemüse.')])
L.dialog('Hva skal vi spise?', 'Ein Paar plant das Abendessen.', ('Siv', 'Ola'), [
    ('A', 'Hva skal vi ha til middag i dag?', 'Was gibt es heute zum Abendessen?'),
    ('B', 'Hva med fisk og poteter?', 'Wie wäre es mit Fisch und Kartoffeln?'),
    ('A', 'Hm, jeg foretrekker kylling og ris.', 'Hm, ich mag lieber Hähnchen und Reis.'),
    ('B', 'Ok. Har vi grønnsaker?', 'Okay. Haben wir Gemüse?'),
    ('A', 'Vi har noen tomater, men vi trenger mer.', 'Wir haben ein paar Tomaten, aber wir brauchen mehr.')])
L.cw('Vi trenger ___ melk.', 'Wir brauchen viel Milch.', ['mye', 'mange', 'noen'], 'mye', 'A1-tellbar')
L.cw('Hun kjøper ___ epler.', 'Sie kauft viele Äpfel.', ['mange', 'mye', 'mer'], 'mange', 'A1-tellbar')
L.cw('Jeg er glad ___ sjokolade.', 'Ich esse sehr gern Schokolade.', ['i', 'for', 'på'], 'i', 'A1-like')
L.cw('Jeg spiser ___ til frokost.', 'Ich esse Brot zum Frühstück.', ['brød', 'et brødet', 'brødene'], 'brød', 'A1-tellbar')
L.tno('Magst du Fisch?', 'Liker du fisk?', 'A1-like')
L.tno('Ich mag keinen Käse.', 'Jeg liker ikke ost.', 'A1-like', [('jeg ikke liker', 'order', '«ikke» nach dem Verb.')])
L.tno('Wir brauchen viele Eier.', 'Vi trenger mange egg.', 'A1-tellbar', [('mye egg', 'word', 'Zählbar: mange.'), ('mange egger', 'form', 'Plural: egg (ohne Endung).')])
L.tno('Die Kinder lieben Pizza.', ['Barna er glad i pizza.', 'Barna elsker pizza.'], 'A1-like')
L.fix('Jeg liker den ost.', 'Jeg liker ost.', 'grammar', 'Allgemein ohne Artikel.', 'A1-like')
L.fix('Vi spiser mange ris.', 'Vi spiser mye ris.', 'word', 'Unzählbar: mye.', 'A1-tellbar')
L.listen('Was möchte Siv essen?', 'Hm, jeg foretrekker kylling og ris.', ['Hähnchen und Reis', 'Fisch und Kartoffeln', 'Pizza'], 'Hähnchen und Reis')
L.listen('Was haben sie im Haus?', 'Vi har noen tomater, men vi trenger mer.', ['Ein paar Tomaten', 'Viel Gemüse', 'Keine Tomaten'], 'Ein paar Tomaten')
L.dict('Til frokost spiser jeg brød med ost.', 'Zum Frühstück esse ich Brot mit Käse.')
L.dict('Liker du brunost?', 'Magst du Braunkäse?')
L.open('Was isst du gern, was nicht? Was isst du zum Frühstück? (4–5 Sätze)',
       ['Jeg liker …', 'Jeg liker ikke …', 'Jeg er glad i …', 'til frokost', 'til middag', 'mye', 'mange'],
       ['Jeg er glad i fisk.', 'Jeg liker ikke pølser.', 'Til frokost spiser jeg brød med ost og et egg.', 'Til middag spiser jeg ofte ris og grønnsaker.', 'Jeg spiser mye frukt.'],
       ['Allgemein ohne Artikel (Jeg liker fisk).', 'mye + unzählbar, mange + Plural.', 'glad i für «sehr gern».'])
L.speak('Jeg er glad i fisk og poteter.', 'Ich esse sehr gern Fisch und Kartoffeln.')
L.save()

# ---------------- L02 Getränke und Mengen ----------------
L = Lesson('A1-M11-L02', 'Getränke und Mengenangaben',
           ['Getränke benennen', 'Mengen angeben: en kopp, et glass, en flaske, en kilo', 'litt, noe, mer, nok benutzen'], 'A1-M11-L01')
L.rule('A1-mengde', 'Mengenangaben',
       ['Die Mengenangabe steht direkt vor dem Stoff – ohne «von»: en kopp kaffe (eine Tasse Kaffee), et glass vann, en flaske vin, en kilo poteter, en liter melk.',
        '«litt» = ein bisschen, «noe» = etwas, «mer» = mehr, «nok» = genug, «for mye» = zu viel.',
        'Beim Bestellen: Kan jeg få et glass vann? / Jeg vil gjerne ha en kopp te.'],
       ex=[('Jeg drikker en kopp kaffe.', 'Ich trinke eine Tasse Kaffee.'), ('Kan jeg få litt mer melk?', 'Kann ich ein bisschen mehr Milch bekommen?'),
           ('Vi har ikke nok brød.', 'Wir haben nicht genug Brot.')],
       mistakes=[('en kopp av kaffe', 'en kopp kaffe', 'Ohne «av».'), ('to kilos', 'to kilo', 'Mengeneinheiten oft ohne Plural: to kilo, to liter.')])
L.mass('vann', 'et', 'Wasser', 'Kan jeg få et glass vann?', 'Kann ich ein Glas Wasser bekommen?')
L.mass('melk', 'ei', 'Milch', 'Barna drikker melk.', 'Die Kinder trinken Milch.')
L.mass('kaffe', 'en', 'Kaffee', 'Jeg drikker kaffe hver morgen.', 'Ich trinke jeden Morgen Kaffee.')
L.mass('te', 'en', 'Tee', 'Vil du ha en kopp te?', 'Möchtest du eine Tasse Tee?')
L.mass('juice', 'en', 'Saft', 'Et glass appelsinjuice, takk.', 'Ein Glas Orangensaft, bitte.')
L.mass('øl', 'et', 'Bier', 'En øl, takk.', 'Ein Bier, bitte.', note='Eine Portion: en øl (ein Bier).')
L.mass('vin', 'en', 'Wein', 'Vi drikker et glass vin.', 'Wir trinken ein Glas Wein.')
L.noun('glass', 'et', 'Glas', 'glasset', 'glass', 'glassene', 'Et glass melk, takk.', 'Ein Glas Milch, bitte.')
L.noun('flaske', 'ei', 'Flasche', 'flaska', 'flasker', 'flaskene', 'En flaske vann koster tjue kroner.', 'Eine Flasche Wasser kostet zwanzig Kronen.')
L.noun('kilo', 'en', 'Kilo', 'kiloen', 'kilo', 'kiloene', 'En kilo poteter, takk.', 'Ein Kilo Kartoffeln, bitte.')
L.noun('liter', 'en', 'Liter', 'literen', 'liter', 'literne', 'En liter melk.', 'Ein Liter Milch.')
L.noun('pakke', 'en', 'Packung, Paket', 'pakken', 'pakker', 'pakkene', 'En pakke smør.', 'Eine Packung Butter.')
L.noun('skive', 'ei', 'Scheibe', 'skiva', 'skiver', 'skivene', 'To skiver brød.', 'Zwei Scheiben Brot.')
L.word('litt', 'ein bisschen', 'adverb', 'Litt melk, takk.', 'Ein bisschen Milch, bitte.')
L.word('mer', 'mehr', 'adverb', 'Vil du ha mer kaffe?', 'Möchtest du mehr Kaffee?')
L.word('nok', 'genug', 'adverb', 'Har vi nok mat?', 'Haben wir genug zu essen?')
L.verb('drikke', 'trinken', 'drikker', 'drakk', 'har drukket', 'Hva vil du drikke?', 'Was möchtest du trinken?')
L.examples([('En kopp kaffe med litt melk, takk.', 'Eine Tasse Kaffee mit ein bisschen Milch, bitte.'), ('Vi trenger to liter melk og en pakke smør.', 'Wir brauchen zwei Liter Milch und eine Packung Butter.'),
            ('Vil du ha mer te?', 'Möchtest du mehr Tee?'), ('Nei takk, det er nok.', 'Nein danke, das ist genug.'), ('Jeg drikker ikke øl.', 'Ich trinke kein Bier.')])
L.dialog('Kaffebesøk', 'Bei Freunden zu Besuch.', ('Vert', 'Gjest'), [
    ('A', 'Vil du ha noe å drikke? Kaffe eller te?', 'Möchtest du etwas trinken? Kaffee oder Tee?'),
    ('B', 'En kopp te, takk.', 'Eine Tasse Tee, bitte.'),
    ('A', 'Med melk og sukker?', 'Mit Milch und Zucker?'),
    ('B', 'Bare litt melk, takk.', 'Nur ein bisschen Milch, danke.'),
    ('A', 'Vær så god. Vil du ha ei skive kake også?', 'Bitte schön. Möchtest du auch ein Stück Kuchen?'),
    ('B', 'Ja, gjerne!', 'Ja, gern!')])
L.cw('En kopp ___, takk.', 'Eine Tasse Kaffee, bitte.', ['kaffe', 'av kaffe', 'med kaffe'], 'kaffe', 'A1-mengde')
L.cw('Kan jeg få et ___ vann?', 'Kann ich ein Glas Wasser bekommen?', ['glass', 'kopp', 'kilo'], 'glass', 'A1-mengde')
L.cw('Vi har ikke ___ brød.', 'Wir haben nicht genug Brot.', ['nok', 'mer', 'mange'], 'nok', 'A1-mengde')
L.cw('Vil du ha ___ kaffe?', 'Möchtest du mehr Kaffee?', ['mer', 'mye', 'mange'], 'mer', 'A1-mengde')
L.tno('Eine Flasche Wasser, bitte.', ['En flaske vann, takk.', 'Ei flaske vann, takk.'], 'A1-mengde', [('flaske av vann', 'grammar', 'Ohne «av».')])
L.tno('Ein Kilo Kartoffeln, bitte.', 'En kilo poteter, takk.', 'A1-mengde')
L.tno('Möchtest du etwas trinken?', 'Vil du ha noe å drikke?', 'A1-mengde')
L.tno('Nur ein bisschen Milch, danke.', 'Bare litt melk, takk.', 'A1-mengde')
L.fix('Jeg vil ha en kopp av te.', 'Jeg vil ha en kopp te.', 'grammar', 'Mengenangabe ohne «av».', 'A1-mengde')
L.listen('Was möchte der Gast?', 'En kopp te, takk.', ['Tee', 'Kaffee', 'Wasser'], 'Tee')
L.listen('Wie trinkt der Gast den Tee?', 'Bare litt melk, takk.', ['Mit etwas Milch', 'Mit Zucker', 'Schwarz'], 'Mit etwas Milch')
L.cont('Vil du ha mer kaffe?', 'Möchtest du mehr Kaffee?', ['Nei takk, det er nok.', 'Ja, jeg er kaffe.', 'Nei, jeg har mange.'], 'Nei takk, det er nok.')
L.dict('Vi trenger to liter melk.', 'Wir brauchen zwei Liter Milch.')
L.message('Schreibe eine Einkaufsliste mit Mengen für ein Frühstück für vier Personen (mindestens 6 Dinge).',
          ['en liter', 'en pakke', 'en kilo', 'et brød', 'en flaske', 'ti egg'],
          'Handleliste: to brød, en pakke smør, en ost, en liter melk, en flaske juice, ti egg, en kilo epler, kaffe.',
          ['Mengenangabe direkt vor dem Stoff, ohne «av».', 'Zählbare Dinge im Plural.', 'Mindestens 6 Positionen.'])
L.speak('En kopp kaffe med litt melk, takk.', 'Eine Tasse Kaffee mit ein bisschen Milch, bitte.')
L.save()

# ---------------- L03 Im Laden ----------------
L = Lesson('A1-M11-L03', 'Im Supermarkt einkaufen',
           ['Preise erfragen und verstehen', 'Im Laden nach Waren fragen', 'An der Kasse bezahlen'], 'A1-M11-L02')
L.rule('A1-handle', 'Einkaufen: wichtige Fragen',
       ['Hvor finner jeg …? (Wo finde ich …?) Har dere …? (Habt ihr …?)',
        'Hva koster …? / Hvor mye koster …? (Was kostet …?) – Det koster 39,90 (trettini nitti).',
        'An der Kasse: Det blir … kroner. (Das macht … Kronen.) Vil du ha pose? (Möchtest du eine Tüte?) Kort eller kontant? (Karte oder bar?)',
        'Preise: 49,90 sagt man «førtini nitti». Kronen: én krone, to kroner.'],
       ex=[('Hvor finner jeg melk?', 'Wo finde ich Milch?'), ('Det blir hundre og tjue kroner.', 'Das macht hundertzwanzig Kronen.'), ('Jeg betaler med kort.', 'Ich zahle mit Karte.')],
       mistakes=[('Hvor mye er det koste?', 'Hvor mye koster det?', 'Einfach: Hvor mye koster det?')])
L.noun('pose', 'en', 'Tüte', 'posen', 'poser', 'posene', 'Vil du ha pose?', 'Möchtest du eine Tüte?')
L.noun('kasse', 'en', 'Kasse', 'kassen', 'kasser', 'kassene', 'Jeg betaler i kassen.', 'Ich zahle an der Kasse.')
L.noun('kort', 'et', 'Karte', 'kortet', 'kort', 'kortene', 'Kan jeg betale med kort?', 'Kann ich mit Karte zahlen?')
L.noun('pris', 'en', 'Preis', 'prisen', 'priser', 'prisene', 'Prisene er høye i Norge.', 'Die Preise in Norwegen sind hoch.')
L.noun('tilbud', 'et', 'Angebot, Sonderangebot', 'tilbudet', 'tilbud', 'tilbudene', 'Kaffen er på tilbud.', 'Der Kaffee ist im Angebot.')
L.noun('kvittering', 'en', 'Quittung, Kassenbon', 'kvitteringen', 'kvitteringer', 'kvitteringene', 'Vil du ha kvittering?', 'Möchtest du den Bon?')
L.word('kontant', 'bar', 'adverb', 'Jeg betaler kontant.', 'Ich zahle bar.')
L.verb('betale', 'bezahlen', 'betaler', 'betalte', 'har betalt', 'Jeg betaler med kort.', 'Ich zahle mit Karte.')
L.verb('koste', 'kosten', 'koster', 'kostet', 'har kostet', 'Hva koster osten?', 'Was kostet der Käse?')
L.verb('veie', 'wiegen', 'veier', 'veide', 'har veid', 'Du må veie frukten selv.', 'Du musst das Obst selbst wiegen.')
L.adj('billig', 'billig', 'billig', 'billige', 'Bananene er billige i dag.', 'Die Bananen sind heute billig.')
L.examples([('Unnskyld, hvor finner jeg brød?', 'Entschuldigung, wo finde ich Brot?'), ('Hva koster en kilo epler?', 'Was kostet ein Kilo Äpfel?'),
            ('Det blir to hundre og femti kroner.', 'Das macht zweihundertfünfzig Kronen.'), ('Kaffen er på tilbud i dag.', 'Der Kaffee ist heute im Angebot.'),
            ('Kan jeg betale med kort?', 'Kann ich mit Karte zahlen?')])
L.dialog('I kassen', 'An der Supermarktkasse.', ('Kasserer', 'Kunde'), [
    ('A', 'Hei! Vil du ha pose?', 'Hallo! Möchtest du eine Tüte?'),
    ('B', 'Ja, takk. En pose.', 'Ja, danke. Eine Tüte.'),
    ('A', 'Det blir hundre og åttini kroner og nitti øre.', 'Das macht hundertneunundachtzig Kronen neunzig.'),
    ('B', 'Kan jeg betale med kort?', 'Kann ich mit Karte zahlen?'),
    ('A', 'Selvfølgelig. Vil du ha kvittering?', 'Natürlich. Möchtest du den Bon?'),
    ('B', 'Nei takk. Ha en fin dag!', 'Nein danke. Einen schönen Tag noch!')])
L.cw('___ finner jeg melk?', 'Wo finde ich Milch?', ['Hvor', 'Hva', 'Hvem'], 'Hvor', 'A1-handle')
L.cw('Hvor mye ___ osten?', 'Wie viel kostet der Käse?', ['koster', 'betaler', 'er'], 'koster', 'A1-handle')
L.cw('Det ___ femti kroner.', 'Das macht fünfzig Kronen.', ['blir', 'har', 'går'], 'blir', 'A1-handle')
L.cw('Kaffen er på ___ i dag.', 'Der Kaffee ist heute im Angebot.', ['tilbud', 'pris', 'kasse'], 'tilbud', 'A1-handle')
L.tno('Was kostet das?', ['Hva koster det?', 'Hvor mye koster det?'], 'A1-handle')
L.tno('Kann ich mit Karte zahlen?', 'Kan jeg betale med kort?', 'A1-handle')
L.tno('Entschuldigung, wo finde ich Brot?', 'Unnskyld, hvor finner jeg brød?', 'A1-handle')
L.fix('Hvor mye er koster det?', 'Hvor mye koster det?', 'grammar', 'Nur ein Verb: koster.', 'A1-handle')
for audio, acc in [('førtini nitti', ['49,90', '49.90']), ('hundre og tjue', '120'), ('trettisju femti', ['37,50', '37.50'])]:
    L.listen_in('Hör zu: Wie viel kostet es? Schreibe den Preis in Ziffern.', audio, acc)
L.listen('Wie viel muss der Kunde zahlen?', 'Det blir hundre og åttini kroner og nitti øre.', ['189,90 Kronen', '198,90 Kronen', '189 Kronen'], '189,90 Kronen')
L.dict('Kan jeg betale med kort?', 'Kann ich mit Karte zahlen?')
L.dbuild('Schreibe einen Dialog im Supermarkt (6 Zeilen): Du suchst etwas, fragst nach dem Preis und bezahlst.',
         ['Unnskyld, hvor finner jeg …?', 'Hva koster …?', 'Det blir …', 'kort', 'pose'],
         ['A: Unnskyld, hvor finner jeg kaffe?', 'B: Kaffen står der borte, ved brødet.', 'A: Takk. Hva koster den?', 'B: Førtini nitti. Den er på tilbud.', 'A: Bra! Kan jeg betale med kort?', 'B: Ja, selvfølgelig.'],
         ['Fragen nach Ort und Preis.', 'Preis in Worten.', 'Höfliche Formen (unnskyld, takk).'])
L.speak('Unnskyld, hvor finner jeg brød?', 'Entschuldigung, wo finde ich Brot?')
L.save()

# ---------------- L04 Im Café / Restaurant ----------------
L = Lesson('A1-M11-L04', 'Im Café und Restaurant',
           ['Essen und Getränke bestellen', 'Höflich bitten mit «Kan jeg få …?» und «Jeg vil gjerne ha …»', 'Die Rechnung verlangen'], 'A1-M11-L03')
L.rule('A1-bestille', 'Bestellen',
       ['«Kan jeg få …?» (Kann ich … bekommen?) ist die häufigste Bitte. «Jeg vil gjerne ha …» (Ich hätte gern …) ist auch sehr höflich.',
        '«Jeg vil ha …» ohne «gjerne» klingt fordernd.',
        'Der Kellner fragt: Hva vil du ha? / Har du bestemt deg? (Hast du dich entschieden?) – Noe å drikke? (Etwas zu trinken?)',
        'Zahlen: Kan vi få regningen? (Können wir die Rechnung bekommen?) Trinkgeld (tips) ist in Norwegen nicht üblich, aber möglich.'],
       ex=[('Kan jeg få menyen?', 'Kann ich die Speisekarte bekommen?'), ('Jeg vil gjerne ha en kopp kaffe og en kanelbolle.', 'Ich hätte gern eine Tasse Kaffee und eine Zimtschnecke.'),
           ('Kan vi få regningen, takk?', 'Können wir die Rechnung bekommen, bitte?')],
       mistakes=[('Jeg får en kaffe.', 'Kan jeg få en kaffe?', 'Bitte als Frage.'), ('Regningen, bitte.', 'Kan jeg få regningen, takk?', '«bitte» wird mit «takk» ausgedrückt.')])
L.noun('meny', 'en', 'Speisekarte', 'menyen', 'menyer', 'menyene', 'Kan jeg få menyen?', 'Kann ich die Speisekarte bekommen?')
L.noun('regning', 'en', 'Rechnung', 'regningen', 'regninger', 'regningene', 'Kan vi få regningen?', 'Können wir die Rechnung bekommen?')
L.noun('servitør', 'en', 'Kellner(in)', 'servitøren', 'servitører', 'servitørene', 'Servitøren er hyggelig.', 'Der Kellner ist nett.')
L.noun('kanelbolle', 'en', 'Zimtschnecke', 'kanelbollen', 'kanelboller', 'kanelbollene', 'En kanelbolle, takk.', 'Eine Zimtschnecke, bitte.')
L.noun('rett', 'en', 'Gericht', 'retten', 'retter', 'rettene', 'Dagens rett er laks.', 'Das Tagesgericht ist Lachs.')
L.noun('bord', 'et', 'Tisch', 'bordet', 'bord', 'bordene', 'Har dere et bord for to?', 'Habt ihr einen Tisch für zwei?')
L.mass('laks', 'en', 'Lachs', 'Jeg tar laksen.', 'Ich nehme den Lachs.')
L.mass('dessert', 'en', 'Nachtisch', 'Vil dere ha dessert?', 'Möchtet ihr Nachtisch?')
L.verb('bestille', 'bestellen; reservieren', 'bestiller', 'bestilte', 'har bestilt', 'Vi vil gjerne bestille.', 'Wir möchten bestellen.')
L.verb('smake', 'schmecken; probieren', 'smaker', 'smakte', 'har smakt', 'Det smaker godt!', 'Das schmeckt gut!')
L.phrase('Kan jeg få …?', 'Kann ich … bekommen?', 'Kan jeg få et glass vann?', 'Kann ich ein Glas Wasser bekommen?')
L.phrase('Jeg vil gjerne ha …', 'Ich hätte gern …', 'Jeg vil gjerne ha laks.', 'Ich hätte gern Lachs.')
L.phrase('Det smakte godt!', 'Es hat gut geschmeckt!', 'Takk for maten, det smakte godt!', 'Danke für das Essen, es hat gut geschmeckt!')
L.examples([('Har dere et bord for to?', 'Habt ihr einen Tisch für zwei?'), ('Kan vi få menyen?', 'Können wir die Speisekarte bekommen?'),
            ('Jeg vil gjerne ha dagens rett.', 'Ich hätte gern das Tagesgericht.'), ('Det smakte veldig godt!', 'Es hat sehr gut geschmeckt!'),
            ('Kan vi få regningen, takk?', 'Können wir die Rechnung bekommen, bitte?')])
L.dialog('På kafé', 'Zwei Freunde bestellen in einem Café.', ('Servitør', 'Gjest'), [
    ('A', 'Hei! Har dere bestemt dere?', 'Hallo! Habt ihr euch entschieden?'),
    ('B', 'Ja. Jeg vil gjerne ha dagens rett.', 'Ja. Ich hätte gern das Tagesgericht.'),
    ('A', 'Laks med poteter. Og noe å drikke?', 'Lachs mit Kartoffeln. Und etwas zu trinken?'),
    ('B', 'Kan jeg få et glass vann og en kaffe etterpå?', 'Kann ich ein Glas Wasser bekommen und danach einen Kaffee?'),
    ('A', 'Selvfølgelig.', 'Natürlich.'),
    ('B', 'Takk. Og kan vi få regningen med kaffen?', 'Danke. Und können wir mit dem Kaffee die Rechnung bekommen?')])
L.cw('Kan jeg ___ et glass vann?', 'Kann ich ein Glas Wasser bekommen?', ['få', 'ha', 'gi'], 'få', 'A1-bestille')
L.cw('Jeg vil ___ ha en kanelbolle.', 'Ich hätte gern eine Zimtschnecke.', ['gjerne', 'bare', 'godt'], 'gjerne', 'A1-bestille')
L.cw('Kan vi få ___, takk?', 'Können wir die Rechnung bekommen?', ['regningen', 'menyen', 'kvitteringen'], 'regningen', 'A1-bestille')
L.cw('Det ___ godt!', 'Das schmeckt gut!', ['smaker', 'liker', 'spiser'], 'smaker')
L.tno('Kann ich die Speisekarte bekommen?', 'Kan jeg få menyen?', 'A1-bestille')
L.tno('Ich hätte gern einen Kaffee.', ['Jeg vil gjerne ha en kaffe.', 'Jeg vil gjerne ha en kopp kaffe.', 'Kan jeg få en kaffe?'], 'A1-bestille')
L.tno('Habt ihr einen Tisch für zwei?', 'Har dere et bord for to?', 'A1-bestille')
L.tno('Es hat sehr gut geschmeckt!', 'Det smakte veldig godt!', 'A1-bestille')
L.fix('Kan jeg ha menyen?', 'Kan jeg få menyen?', 'word', 'Bitte um etwas: Kan jeg få …?', 'A1-bestille')
L.pick('Wie bestellst du höflich?', ['Jeg vil gjerne ha en te.', 'Jeg vil ha te nå.', 'Gi meg te.'], 'Jeg vil gjerne ha en te.', prompt='Was ist am höflichsten?', rule='A1-bestille')
L.cont('Noe å drikke?', 'Etwas zu trinken?', ['Ja, et glass vann, takk.', 'Ja, jeg er sulten.', 'Nei, regningen.'], 'Ja, et glass vann, takk.')
L.listen('Was ist das Tagesgericht?', 'Laks med poteter.', ['Lachs mit Kartoffeln', 'Hähnchen mit Reis', 'Fischsuppe'], 'Lachs mit Kartoffeln')
L.dict('Kan vi få regningen, takk?', 'Können wir die Rechnung bekommen, bitte?')
L.dict('Jeg vil gjerne ha dagens rett.', 'Ich hätte gern das Tagesgericht.')
L.dbuild('Schreibe einen Dialog im Restaurant (6–8 Zeilen): Tisch, Bestellung, Getränk, Rechnung.',
         ['Har dere et bord for …?', 'Kan jeg få …?', 'Jeg vil gjerne ha …', 'regningen', 'Det smakte godt'],
         ['A: God kveld! Har dere et bord for to?', 'B: Ja, vær så god. Her er menyen.', 'A: Takk. Jeg vil gjerne ha laks.', 'B: Og noe å drikke?', 'A: Kan jeg få et glass hvitvin?', 'B: Selvfølgelig.', 'A: Det smakte veldig godt! Kan vi få regningen?'],
         ['Höfliche Bitten (Kan jeg få / vil gjerne ha).', 'Rechnung verlangen.', 'Mengenangaben ohne «av».'])
L.speak('Kan jeg få et glass vann, takk?', 'Kann ich ein Glas Wasser bekommen, bitte?')
L.save()
print('A1-M11 ok')
