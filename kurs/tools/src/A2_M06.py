import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Was steht vorne? ----------------
L = Lesson('A2-M06-L01', 'Inversion: Was steht am Satzanfang?',
           ['Verschiedene Satzglieder an den Anfang stellen', 'Nach langen Satzanfängen das Verb an Position 2 setzen', 'Objekte zur Betonung nach vorn stellen'], 'A2-M05-L03')
L.rule('A2-v2-utvidet', 'V2 gilt immer – egal, was vorne steht',
       ['Im norwegischen Hauptsatz steht das konjugierte Verb immer an Position 2 – wie im Deutschen.',
        'Position 1 kann ein einzelnes Wort sein (I dag, Her, Den) oder eine lange Wortgruppe: Etter jobben i går kveld, På den gamle skolen i byen, For to år siden.',
        'Auch ein Objekt kann zur Betonung nach vorn: Den filmen har jeg sett. Kaffe drikker jeg ikke.',
        'Das Subjekt steht dann direkt NACH dem Verb (Inversion): I dag jobber jeg. Den filmen har jeg sett.'],
       formula='Position 1 (beliebig) + Verb + Subjekt + Rest',
       table=(['Position 1', 'Verb', 'Subjekt', 'Rest'], [['Jeg', 'spiser', '–', 'frokost klokka sju.'], ['Klokka sju', 'spiser', 'jeg', 'frokost.'], ['Etter treningen i går', 'var', 'jeg', 'veldig sulten.'],
                                                         ['Den boka', 'har', 'jeg', 'ikke lest.']]),
       ex=[('Etter middagen gikk vi en tur.', 'Nach dem Abendessen gingen wir spazieren.'), ('Om vinteren er det mørkt i Tromsø.', 'Im Winter ist es dunkel in Tromsø.'), ('Fisk liker jeg ikke.', 'Fisch mag ich nicht.')],
       mistakes=[('Etter jobben jeg går hjem.', 'Etter jobben går jeg hjem.', 'Verb an Position 2.'), ('Den filmen jeg har sett.', 'Den filmen har jeg sett.', 'Objekt vorn → Inversion.')])
L.word('om vinteren', 'im Winter (allgemein)', 'adverb', 'Om vinteren går vi på ski.', 'Im Winter fahren wir Ski.')
L.word('etter jobben', 'nach der Arbeit', 'adverb', 'Etter jobben trener jeg.', 'Nach der Arbeit trainiere ich.')
L.word('vanligvis', 'normalerweise', 'adverb', 'Vanligvis står jeg opp klokka seks.', 'Normalerweise stehe ich um sechs auf.')
L.word('egentlig', 'eigentlich', 'adverb', 'Egentlig liker jeg ikke kaffe.', 'Eigentlich mag ich keinen Kaffee.')
L.word('heldigvis', 'zum Glück', 'adverb', 'Heldigvis kom bussen.', 'Zum Glück kam der Bus.')
L.word('dessverre', 'leider', 'adverb', 'Dessverre kan jeg ikke komme.', 'Leider kann ich nicht kommen.')
L.noun('møte', 'n', 'Besprechung, Treffen', 'møtet', 'møter', 'møtene', 'Etter møtet spiste vi lunsj.', 'Nach der Besprechung haben wir zu Mittag gegessen.')
L.noun('kantine', 'm', 'Kantine', 'kantinen', 'kantiner', 'kantinene', 'I kantina er maten billig.', 'In der Kantine ist das Essen billig.', defSgAlt='kantina')
L.examples([('Vanligvis tar jeg bussen, men i dag sykler jeg.', 'Normalerweise nehme ich den Bus, aber heute fahre ich Rad.'), ('Etter møtet i går ringte sjefen meg.', 'Nach der Besprechung gestern hat mich der Chef angerufen.'),
            ('Dessverre har vi ikke flere billetter.', 'Leider haben wir keine Karten mehr.'), ('Den jakka kjøpte jeg i Bergen.', 'Diese Jacke habe ich in Bergen gekauft.'), ('Om sommeren er det lyst hele natta.', 'Im Sommer ist es die ganze Nacht hell.')])
L.dialog('En vanlig arbeidsdag', 'Ein Journalist fragt eine Busfahrerin nach ihrem Tag.', ('Journalist', 'Bussjåfør'), [
    ('A', 'Når begynner arbeidsdagen din?', 'Wann beginnt dein Arbeitstag?'),
    ('B', 'Vanligvis begynner jeg klokka fem om morgenen.', 'Normalerweise fange ich um fünf Uhr morgens an.'),
    ('A', 'Så tidlig! Hva gjør du i pausen?', 'So früh! Was machst du in der Pause?'),
    ('B', 'I pausen spiser jeg matpakke og leser avisa.', 'In der Pause esse ich mein Pausenbrot und lese die Zeitung.'),
    ('A', 'Og etter jobben?', 'Und nach der Arbeit?'),
    ('B', 'Etter jobben henter jeg barna. Om kvelden er jeg ganske sliten.', 'Nach der Arbeit hole ich die Kinder ab. Abends bin ich ziemlich müde.')])
L.pick('Nach der Arbeit gehe ich nach Hause.', ['Etter jobben går jeg hjem.', 'Etter jobben jeg går hjem.', 'Etter jobben går hjem jeg.'], 'Etter jobben går jeg hjem.', rule='A2-v2-utvidet')
L.pick('Fisch mag ich nicht.', ['Fisk liker jeg ikke.', 'Fisk jeg liker ikke.', 'Fisk liker ikke jeg.'], 'Fisk liker jeg ikke.', rule='A2-v2-utvidet')
L.build('Im Winter fahren wir Ski.', 'Om vinteren går vi på ski.', ['kjører'], 'A2-v2-utvidet')
L.build('Leider kann ich nicht kommen.', 'Dessverre kan jeg ikke komme.', ['å'], 'A2-v2-utvidet')
L.build('Nach der Besprechung gestern hat mich der Chef angerufen.', 'Etter møtet i går ringte sjefen meg.', ['har'], 'A2-v2-utvidet')
L.mq('Jeg står opp klokka seks.', 'Vanligvis står jeg opp klokka seks.', 'Beginne mit «Vanligvis»', 'Schreibe den Satz um', 'A2-v2-utvidet')
L.mq('Vi spiste lunsj etter møtet.', 'Etter møtet spiste vi lunsj.', 'Beginne mit «Etter møtet»', 'Schreibe den Satz um', 'A2-v2-utvidet')
L.mq('Jeg har ikke lest den boka.', 'Den boka har jeg ikke lest.', 'Beginne mit «Den boka»', 'Schreibe den Satz um', 'A2-v2-utvidet')
L.fix('Om sommeren det er lyst hele natta.', 'Om sommeren er det lyst hele natta.', 'order', 'Verb an Position 2.', 'A2-v2-utvidet')
L.fix('Heldigvis bussen kom.', 'Heldigvis kom bussen.', 'order', 'Nach «heldigvis» kommt das Verb.', 'A2-v2-utvidet')
L.tno('Normalerweise nehme ich den Bus.', ['Vanligvis tar jeg bussen.', 'Jeg tar vanligvis bussen.'], 'A2-v2-utvidet')
L.tno('Eigentlich mag ich keinen Kaffee.', ['Egentlig liker jeg ikke kaffe.', 'Jeg liker egentlig ikke kaffe.'], 'A2-v2-utvidet')
L.tno('Im Sommer ist es die ganze Nacht hell.', ['Om sommeren er det lyst hele natta.', 'Om sommeren er det lyst hele natten.'], 'A2-v2-utvidet')
L.tde('Den jakka kjøpte jeg i Bergen.', ['Diese Jacke habe ich in Bergen gekauft.', 'Die Jacke habe ich in Bergen gekauft.'], 'A2-v2-utvidet')
L.listen('Wann beginnt die Busfahrerin normalerweise?', 'Vanligvis begynner jeg klokka fem om morgenen.', ['Um fünf', 'Um sechs', 'Um sieben'], 'Um fünf')
L.dict('Vanligvis tar jeg bussen, men i dag sykler jeg.', 'Normalerweise nehme ich den Bus, aber heute fahre ich Rad.')
L.dict('Dessverre har vi ikke flere billetter.', 'Leider haben wir keine Karten mehr.')
L.open('Beschreibe einen normalen Arbeits- oder Schultag in 6 Sätzen. Beginne jeden Satz mit etwas anderem als dem Subjekt (Vanligvis, Klokka …, Etter …, I pausen, Om kvelden, Heldigvis …).',
       ['Vanligvis', 'Klokka', 'Etter', 'I pausen', 'Om kvelden', 'Heldigvis'],
       'Vanligvis står jeg opp klokka halv sju. Klokka sju spiser jeg frokost. Etter frokosten sykler jeg til jobben. I pausen spiser jeg i kantina. Om kvelden lager jeg middag. Heldigvis har jeg fri på fredag.',
       ['Verb immer an Position 2.', 'Subjekt direkt nach dem Verb.', 'Abwechslungsreiche Satzanfänge.'])
L.speak('Etter jobben henter jeg barna, og om kvelden er jeg ganske sliten.', 'Nach der Arbeit hole ich die Kinder ab, und abends bin ich ziemlich müde.')
L.save()

# ---------------- L02 Satzadverbien ----------------
L = Lesson('A2-M06-L02', 'Wo stehen ikke, alltid und også?',
           ['Satzadverbien im Hauptsatz richtig platzieren', 'Die Stellung bei Inversion beherrschen', 'Pronomen-Objekte vor ikke stellen'], 'A2-M06-L01')
L.rule('A2-setningsadverb', 'Satzadverbien: nach dem Verb – bzw. nach dem Subjekt bei Inversion',
       ['Satzadverbien sind kurze Wörter wie ikke, alltid, aldri, ofte, også, bare, gjerne, kanskje, sikkert, ikke lenger.',
        'Normale Wortstellung: Subjekt + Verb + Adverb: Jeg drikker ikke kaffe. Hun er alltid blid.',
        'Bei Inversion: Position 1 + Verb + Subjekt + Adverb: I dag drikker jeg ikke kaffe. Nå er hun alltid blid.',
        'Mit Hilfsverb steht das Adverb vor dem Hauptverb: Jeg har ikke sett den. I morgen kan jeg dessverre ikke komme.',
        'Ein unbetontes Pronomen als Objekt steht VOR ikke (bei einfachem Verb): Jeg kjenner ham ikke. Aber: Jeg kjenner ikke Ola. Mit Hilfsverb: Jeg har ikke sett ham.'],
       table=(['Satztyp', 'Beispiel'], [['Subjekt zuerst', 'Vi spiser ofte fisk.'], ['Inversion', 'Om fredagen spiser vi ofte fisk.'], ['mit Hilfsverb', 'Vi har ofte spist fisk.'],
                                       ['Pronomen-Objekt', 'Jeg forstår det ikke.'], ['Frage', 'Spiser dere ofte fisk?']]),
       ex=[('Han ringer aldri før ti.', 'Er ruft nie vor zehn an.'), ('I helga var vi også på hytta.', 'Am Wochenende waren wir auch in der Hütte.'), ('Jeg forstår det ikke.', 'Ich verstehe das nicht.')],
       mistakes=[('I dag jeg drikker ikke kaffe.', 'I dag drikker jeg ikke kaffe.', 'Inversion.'), ('I dag drikker ikke jeg kaffe.', 'I dag drikker jeg ikke kaffe.', 'Pronomen-Subjekt vor ikke.'),
                 ('Jeg forstår ikke det.', 'Jeg forstår det ikke.', 'Unbetontes Pronomen vor ikke.')])
L.word('alltid', 'immer', 'adverb', 'Hun er alltid blid.', 'Sie ist immer gut gelaunt.')
L.word('ofte', 'oft', 'adverb', 'Vi spiser ofte fisk.', 'Wir essen oft Fisch.')
L.word('også', 'auch', 'adverb', 'Jeg snakker også tysk.', 'Ich spreche auch Deutsch.')
L.word('bare', 'nur', 'adverb', 'Jeg har bare ti kroner.', 'Ich habe nur zehn Kronen.')
L.word('gjerne', 'gern', 'adverb', 'Jeg hjelper deg gjerne.', 'Ich helfe dir gern.')
L.word('ikke lenger', 'nicht mehr', 'adverb', 'Han bor ikke lenger her.', 'Er wohnt nicht mehr hier.')
L.word('fortsatt', 'immer noch', 'adverb', 'Hun jobber fortsatt i banken.', 'Sie arbeitet immer noch in der Bank.')
L.adj('blid', 'freundlich, gut gelaunt', 'blidt', 'blide', 'Naboen er alltid blid.', 'Der Nachbar ist immer gut gelaunt.')
L.verb('kjenne', 'kennen', 'kjenner', 'kjente', 'har kjent', 'Jeg kjenner ham ikke.', 'Ich kenne ihn nicht.')
L.verb('stole på', 'vertrauen', 'stoler på', 'stolte på', 'har stolt på', 'Jeg stoler på deg.', 'Ich vertraue dir.')
L.examples([('Om morgenen drikker jeg alltid te.', 'Morgens trinke ich immer Tee.'), ('Hun bor ikke lenger i Bergen.', 'Sie wohnt nicht mehr in Bergen.'), ('Jeg har dessverre ikke tid i dag.', 'Ich habe heute leider keine Zeit.'),
            ('Kjenner du Ola? – Nei, jeg kjenner ham ikke.', 'Kennst du Ola? – Nein, ich kenne ihn nicht.'), ('Vi har også en hund.', 'Wir haben auch einen Hund.')])
L.dialog('Den nye naboen', 'Zwei Nachbarinnen unterhalten sich im Garten.', ('Liv', 'Åse'), [
    ('A', 'Kjenner du den nye naboen?', 'Kennst du den neuen Nachbarn?'),
    ('B', 'Nei, jeg kjenner ham ikke. Men han hilser alltid.', 'Nein, ich kenne ihn nicht. Aber er grüßt immer.'),
    ('A', 'Han er også veldig stille. Jeg hører ham aldri.', 'Er ist auch sehr ruhig. Ich höre ihn nie.'),
    ('B', 'Bor familien Hansen fortsatt i nummer tre?', 'Wohnt die Familie Hansen immer noch in Nummer drei?'),
    ('A', 'Nei, de bor ikke lenger der. De flyttet til Spania.', 'Nein, sie wohnen nicht mehr dort. Sie sind nach Spanien gezogen.'),
    ('B', 'Så heldige! Dit vil jeg også gjerne flytte.', 'Die Glücklichen! Dorthin würde ich auch gern ziehen.')])
L.pick('Heute trinke ich keinen Kaffee.', ['I dag drikker jeg ikke kaffe.', 'I dag drikker ikke jeg kaffe.', 'I dag jeg drikker ikke kaffe.'], 'I dag drikker jeg ikke kaffe.', rule='A2-setningsadverb')
L.pick('Ich verstehe das nicht.', ['Jeg forstår det ikke.', 'Jeg forstår ikke det.', 'Jeg ikke forstår det.'], 'Jeg forstår det ikke.', rule='A2-setningsadverb', expl='Unbetontes Pronomen vor ikke. («Jeg forstår ikke det» geht nur mit Betonung auf «det».)')
L.pick('Ich habe ihn nicht gesehen.', ['Jeg har ikke sett ham.', 'Jeg har ham ikke sett.', 'Jeg har sett ham ikke.'], 'Jeg har ikke sett ham.', rule='A2-setningsadverb')
L.pick('Morgens trinke ich immer Tee.', ['Om morgenen drikker jeg alltid te.', 'Om morgenen drikker alltid jeg te.', 'Om morgenen alltid drikker jeg te.'], 'Om morgenen drikker jeg alltid te.', rule='A2-setningsadverb')
L.build('Sie wohnt nicht mehr in Bergen.', 'Hun bor ikke lenger i Bergen.', ['mer'], 'A2-setningsadverb')
L.build('Am Wochenende waren wir auch in der Hütte.', 'I helga var vi også på hytta.', ['vi'], 'A2-setningsadverb')
L.neg('Jeg kjenner ham.', 'Jeg kjenner ham ikke.', 'A2-setningsadverb', [('ikke ham', 'order', 'Pronomen vor ikke: kjenner ham ikke.')])
L.neg('I morgen kommer hun.', 'I morgen kommer hun ikke.', 'A2-setningsadverb', [('ikke hun', 'order', 'Pronomen-Subjekt vor ikke.')])
L.neg('Vi har sett filmen.', 'Vi har ikke sett filmen.', 'A2-setningsadverb')
L.gap('Han ringer ___ før klokka ti.', 'Er ruft nie vor zehn Uhr an.', 'aldri', 'A2-setningsadverb')
L.gap('Hun jobber ___ i banken.', 'Sie arbeitet immer noch in der Bank.', 'fortsatt', 'A2-setningsadverb')
L.fix('I går ikke jobbet jeg.', 'I går jobbet jeg ikke.', 'order', 'Verb an Position 2, Adverb nach dem Subjekt.', 'A2-setningsadverb')
L.fix('Jeg kan komme ikke i morgen.', 'Jeg kan ikke komme i morgen.', 'order', 'Adverb vor dem Hauptverb.', 'A2-setningsadverb')
L.tno('Ich helfe dir gern.', 'Jeg hjelper deg gjerne.', 'A2-setningsadverb')
L.tno('Wir essen oft Fisch.', 'Vi spiser ofte fisk.', 'A2-setningsadverb')
L.tno('Heute habe ich leider keine Zeit.', ['I dag har jeg dessverre ikke tid.', 'Jeg har dessverre ikke tid i dag.'], 'A2-setningsadverb')
L.listen('Wohin ist Familie Hansen gezogen?', 'Nei, de bor ikke lenger der. De flyttet til Spania.', ['Nach Spanien', 'In Nummer drei', 'Nach Bergen'], 'Nach Spanien')
L.dict('Kjenner du Ola? – Nei, jeg kjenner ham ikke.', 'Kennst du Ola? – Nein, ich kenne ihn nicht.')
L.dict('Om morgenen drikker jeg alltid te.', 'Morgens trinke ich immer Tee.')
L.open('Was machst du immer, oft, nie, nicht mehr, immer noch? Schreibe 5 Sätze, mindestens zwei mit Inversion.',
       ['alltid', 'ofte', 'aldri', 'ikke lenger', 'fortsatt'],
       'Om morgenen drikker jeg alltid kaffe. Jeg trener ofte på kvelden. I helga står jeg aldri opp før ni. Jeg røyker ikke lenger. Jeg bor fortsatt i samme leilighet som for fem år siden.',
       ['Adverb nach dem Verb bzw. nach dem Subjekt.', 'Inversion nach Zeitangabe.', 'Mit Hilfsverb: Adverb vor dem Hauptverb.'])
L.speak('Jeg kjenner ham ikke, men han hilser alltid.', 'Ich kenne ihn nicht, aber er grüßt immer.')
L.save()

# ---------------- L03 Satzschema ----------------
L = Lesson('A2-M06-L03', 'Das Satzschema: Ort, Art und Zeit',
           ['Das norwegische Satzschema anwenden', 'Die Reihenfolge Art – Ort – Zeit am Satzende kennen', 'Lange Sätze sicher bauen'], 'A2-M06-L02')
L.rule('A2-satsskjema', 'Satzschema des Hauptsatzes',
       ['Ein norwegischer Hauptsatz hat feste Felder: Position 1 – Verb – Subjekt – Satzadverb – weitere Verben – Objekte – Adverbiale.',
        'Am Satzende stehen die Adverbiale meist in der Reihenfolge Art – Ort – Zeit (wie? – wo? – wann?): Vi reiste med tog til Bergen i går.',
        'Im Deutschen steht die Zeit oft vorn im Mittelfeld (Wir sind gestern mit dem Zug nach Bergen gefahren). Im Norwegischen steht sie hinten – oder ganz vorn auf Position 1.',
        'Zwei Objekte: Person vor Sache: Jeg ga mamma en blomst.'],
       table=(['Pos. 1', 'Verb', 'Subjekt', 'Adverb', 'Verb 2', 'Objekt', 'Art', 'Ort', 'Zeit'],
              [['Vi', 'har', '–', 'ikke', 'reist', '–', 'med fly', 'til Tromsø', 'i år'], ['I går', 'kjørte', 'jeg', 'dessverre', '–', 'bilen', 'for fort', 'på motorveien', '–'],
               ['Hun', 'ga', '–', 'alltid', '–', 'meg en klem', '–', 'på stasjonen', 'om morgenen']]),
       ex=[('Jeg jobber hjemme på fredager.', 'Ich arbeite freitags zu Hause.'), ('Vi spiste godt på restauranten i går.', 'Wir haben gestern im Restaurant gut gegessen.'), ('Han ga barna is etter middagen.', 'Er hat den Kindern nach dem Essen Eis gegeben.')],
       mistakes=[('Vi reiste i går til Bergen.', 'Vi reiste til Bergen i går.', 'Zeit nach dem Ort.'), ('Jeg ga en blomst mamma.', 'Jeg ga mamma en blomst.', 'Person vor Sache.')])
L.verb('gi', 'geben', 'gir', 'ga', 'har gitt', 'Hun ga meg en gave.', 'Sie hat mir ein Geschenk gegeben.')
L.verb('vise', 'zeigen', 'viser', 'viste', 'har vist', 'Kan du vise meg veien?', 'Kannst du mir den Weg zeigen?')
L.verb('låne', 'leihen', 'låner', 'lånte', 'har lånt', 'Kan jeg låne bilen din i morgen?', 'Kann ich morgen dein Auto leihen?')
L.verb('kjøre', 'fahren', 'kjører', 'kjørte', 'har kjørt', 'Han kjørte for fort.', 'Er ist zu schnell gefahren.')
L.noun('klem', 'm', 'Umarmung', 'klemmen', 'klemmer', 'klemmene', 'Gi meg en klem!', 'Umarme mich!')
L.noun('motorvei', 'm', 'Autobahn', 'motorveien', 'motorveier', 'motorveiene', 'Det er kø på motorveien.', 'Auf der Autobahn ist Stau.')
L.word('fort', 'schnell', 'adverb', 'Ikke kjør så fort!', 'Fahr nicht so schnell!')
L.word('hjemme', 'zu Hause', 'adverb', 'Jeg jobber hjemme på mandager.', 'Montags arbeite ich zu Hause.')
L.word('sammen', 'zusammen', 'adverb', 'Vi spiste sammen på kafé i går.', 'Wir haben gestern zusammen im Café gegessen.')
L.examples([('Vi reiste med tog til Bergen i påsken.', 'Wir sind an Ostern mit dem Zug nach Bergen gefahren.'), ('Kan du vise meg veien til stasjonen?', 'Kannst du mir den Weg zum Bahnhof zeigen?'),
            ('Jeg lånte boka på biblioteket forrige uke.', 'Ich habe das Buch letzte Woche in der Bibliothek ausgeliehen.'), ('I påsken reiste vi med tog til Bergen.', 'An Ostern sind wir mit dem Zug nach Bergen gefahren.'), ('Hun jobber hjemme på fredager.', 'Freitags arbeitet sie zu Hause.')])
L.dialog('Bilen', 'Ein Sohn möchte das Auto leihen.', ('Sønn', 'Far'), [
    ('A', 'Pappa, kan jeg låne bilen din i morgen?', 'Papa, kann ich morgen dein Auto leihen?'),
    ('B', 'Hvor skal du?', 'Wohin willst du?'),
    ('A', 'Jeg skal kjøre Lea til flyplassen tidlig om morgenen.', 'Ich soll Lea früh am Morgen zum Flughafen fahren.'),
    ('B', 'Greit, men ikke kjør for fort på motorveien.', 'In Ordnung, aber fahr auf der Autobahn nicht zu schnell.'),
    ('A', 'Jeg kjører alltid forsiktig!', 'Ich fahre immer vorsichtig!'),
    ('B', 'Hm. Og gi meg nøklene tilbake på kvelden.', 'Hm. Und gib mir die Schlüssel am Abend zurück.')])
L.pick('Wir sind gestern mit dem Zug nach Bergen gefahren.', ['Vi reiste med tog til Bergen i går.', 'Vi reiste i går med tog til Bergen.', 'Vi reiste til Bergen i går med tog.'], 'Vi reiste med tog til Bergen i går.', rule='A2-satsskjema')
L.pick('Ich habe Mama eine Blume gegeben.', ['Jeg ga mamma en blomst.', 'Jeg ga en blomst mamma.', 'Jeg mamma ga en blomst.'], 'Jeg ga mamma en blomst.', rule='A2-satsskjema')
L.build('Freitags arbeitet sie zu Hause.', 'Hun jobber hjemme på fredager.', ['er'], 'A2-satsskjema')
L.build('Kannst du mir den Weg zeigen?', 'Kan du vise meg veien?', ['å'], 'A2-satsskjema')
L.build('Wir haben gestern zusammen im Café gegessen.', 'Vi spiste sammen på kafé i går.', ['har'], 'A2-satsskjema')
L.build('Ich habe das Buch letzte Woche in der Bibliothek ausgeliehen.', 'Jeg lånte boka på biblioteket forrige uke.', ['har'], 'A2-satsskjema')
L.fix('Jeg jobber på fredager hjemme.', 'Jeg jobber hjemme på fredager.', 'order', 'Ort vor Zeit.', 'A2-satsskjema')
L.fix('Han ga is barna.', 'Han ga barna is.', 'order', 'Person vor Sache.', 'A2-satsskjema')
L.fix('Vi har i går ikke sett ham.', 'Vi har ikke sett ham i går.', 'order', 'Zeit ans Ende (oder an Position 1).', 'A2-satsskjema')
L.tno('Wir sind an Ostern mit dem Zug nach Bergen gefahren.', ['Vi reiste med tog til Bergen i påsken.', 'I påsken reiste vi med tog til Bergen.', 'Vi tok toget til Bergen i påsken.'], 'A2-satsskjema',
      [('i påsken med', 'order', 'Zeit nach Art und Ort: med tog til Bergen i påsken.')])
L.tno('Fahr auf der Autobahn nicht zu schnell!', 'Ikke kjør for fort på motorveien!', 'A2-satsskjema')
L.tno('Er hat den Kindern nach dem Essen Eis gegeben.', 'Han ga barna is etter middagen.', 'A2-satsskjema')
L.tde('Jeg skal kjøre Lea til flyplassen tidlig om morgenen.', ['Ich soll Lea früh am Morgen zum Flughafen fahren.', 'Ich fahre Lea früh am Morgen zum Flughafen.', 'Ich werde Lea früh morgens zum Flughafen fahren.'], 'A2-satsskjema')
L.listen('Wohin will der Sohn fahren?', 'Jeg skal kjøre Lea til flyplassen tidlig om morgenen.', ['Zum Flughafen', 'Zum Bahnhof', 'Zur Arbeit'], 'Zum Flughafen')
L.dict('Vi reiste med tog til Bergen i påsken.', 'Wir sind an Ostern mit dem Zug nach Bergen gefahren.')
L.dict('Kan du vise meg veien til stasjonen?', 'Kannst du mir den Weg zum Bahnhof zeigen?')
L.reading('En lang søndag', [('På søndag sto vi opp tidlig.', 'Am Sonntag sind wir früh aufgestanden.'),
                            ('Vi kjørte med bil til Hemsedal om morgenen.', 'Wir sind morgens mit dem Auto nach Hemsedal gefahren.'),
                            ('Der gikk vi på ski i fire timer.', 'Dort sind wir vier Stunden Ski gefahren.'),
                            ('Til lunsj spiste vi vafler i kafeen på toppen.', 'Zum Mittag haben wir in dem Café auf dem Gipfel Waffeln gegessen.'),
                            ('Om kvelden kjørte vi sakte hjem, for det var mye kø på veien.', 'Abends sind wir langsam nach Hause gefahren, denn es war viel Stau auf der Straße.')],
          [('Wie sind sie nach Hemsedal gefahren?', ['Mit dem Auto', 'Mit dem Zug', 'Mit dem Bus'], 'Mit dem Auto'),
           ('Was haben sie auf dem Gipfel gegessen?', ['Waffeln', 'Fischsuppe', 'Pausenbrot'], 'Waffeln'),
           ('Warum sind sie langsam gefahren?', ['Wegen des Staus', 'Wegen des Schnees', 'Weil sie müde waren'], 'Wegen des Staus')])
L.open('Erzähle von einem Ausflug in 5 Sätzen. Benutze am Satzende die Reihenfolge Art – Ort – Zeit, und beginne zwei Sätze mit einer Zeitangabe.',
       ['med tog/bil/buss', 'til …', 'i går', 'om morgenen', 'Om kvelden'],
       'I fjor sommer reiste vi med tog til Flåm. Vi gikk på tur i fjellet hele dagen. Til lunsj spiste vi matpakke ved en foss. Om kvelden tok vi båt til Gudvangen. Vi kom sliten hjem sent på natta.',
       ['Art – Ort – Zeit.', 'Inversion nach Zeitangabe.', 'Präteritum.'])
L.speak('Vi reiste med tog til Bergen i påsken.', 'Wir sind an Ostern mit dem Zug nach Bergen gefahren.')
L.save()
