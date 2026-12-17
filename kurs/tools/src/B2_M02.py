import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Reihenfolge der Satzadverbien ----------------
L = Lesson('B2-M02-L01', 'Jo, nok, vel, ikke: Adverbien in Reihe',
           ['Mehrere Satzadverbien in der richtigen Reihenfolge verwenden', 'Die Position von ikke relativ zu anderen Adverbien kennen', 'Feine Bedeutungsunterschiede durch Adverbien ausdrücken'], 'B2-M01-L03')
L.rule('B2-adverbrekkefolge', 'Reihenfolge der Satzadverbien',
       ['Mehrere Satzadverbien stehen im Mittelfeld in fester Reihenfolge: 1. jo / vel / nok / da (Modalpartikeln) – 2. dessverre, heldigvis, faktisk, egentlig, kanskje, sikkert – 3. ikke / aldri / alltid / ofte / sjelden.',
        'Beispiele: Han kommer jo ikke. – Det er nok dessverre for sent. – Hun har vel egentlig aldri likt ham.',
        'Hauptsatz: Verb – (Subjekt bei Inversion) – Adverbien: I dag kommer han nok ikke.',
        'Nebensatz: Subjekt – Adverbien – Verb: … fordi han nok ikke kommer.',
        '«også» und «bare» stehen meist vor «ikke»: Hun kan også ikke … ist selten; besser: Hun kan heller ikke … (auch nicht).',
        'heller ikke = auch nicht: Jeg har heller ikke tid. – Ikke jeg heller. (Ich auch nicht.)'],
       table=(['Position 1', 'Position 2', 'Position 3', 'Beispiel'], [['jo', 'faktisk', 'ikke', 'Det er jo faktisk ikke så dumt.'], ['nok', 'dessverre', 'ikke', 'Vi rekker det nok dessverre ikke.'], ['vel', 'egentlig', 'aldri', 'Han har vel egentlig aldri vært der.'], ['–', 'heller', 'ikke', 'Jeg vet heller ikke.']]),
       ex=[('Det er jo egentlig ikke så viktig.', 'Das ist ja eigentlich nicht so wichtig.'), ('Vi rekker nok dessverre ikke toget.', 'Wir schaffen den Zug leider wohl nicht.'), ('Jeg forstår heller ikke hvorfor.', 'Ich verstehe auch nicht, warum.')],
       mistakes=[('Det er ikke jo så viktig.', 'Det er jo ikke så viktig.', 'jo vor ikke.'), ('Han kommer ikke nok.', 'Han kommer nok ikke.', 'nok vor ikke.'), ('Jeg har også ikke tid.', 'Jeg har heller ikke tid.', 'auch nicht = heller ikke.')])
L.word('heller ikke', 'auch nicht', 'adv', 'Jeg liker heller ikke kaffe.', 'Ich mag auch keinen Kaffee.')
L.word('sikkert', 'sicher(lich), bestimmt', 'adv', 'Hun kommer sikkert snart.', 'Sie kommt bestimmt bald.')
L.word('neppe', 'kaum, schwerlich', 'adv', 'Det blir neppe bedre.', 'Es wird kaum besser.')
L.word('trolig', 'wahrscheinlich', 'adv', 'Møtet blir trolig utsatt.', 'Die Besprechung wird wahrscheinlich verschoben.')
L.word('visst', 'anscheinend, wohl', 'adv', 'Han har visst flyttet.', 'Er ist anscheinend umgezogen.')
L.word('likevel', 'trotzdem', 'adv', 'Det regnet, men vi gikk likevel.', 'Es regnete, aber wir gingen trotzdem.')
L.word('dessuten', 'außerdem', 'adv', 'Det er dessuten for dyrt.', 'Es ist außerdem zu teuer.')
L.phrase('ikke jeg heller', 'ich auch nicht', '– Jeg forstår ikke dette. – Ikke jeg heller.', '– Ich verstehe das nicht. – Ich auch nicht.')
L.adj('sannsynlig', 'wahrscheinlich', 'sannsynlig', 'sannsynlige', 'Det er lite sannsynlig.', 'Das ist wenig wahrscheinlich.')
L.noun('tvil', 'm', 'Zweifel', 'tvilen', 'tviler', 'tvilene', 'Det er ingen tvil om det.', 'Daran gibt es keinen Zweifel.')
L.examples([('Han har visst aldri vært i Nord-Norge.', 'Er war anscheinend nie in Nordnorwegen.'), ('Det blir neppe sol i morgen heller.', 'Morgen gibt es wohl auch kaum Sonne.'),
            ('Jeg tror at hun nok egentlig ikke vil.', 'Ich glaube, dass sie wohl eigentlich nicht will.'), ('Møtet blir trolig ikke holdt før i mars.', 'Die Besprechung findet wahrscheinlich nicht vor März statt.'), ('– Jeg har ikke spist. – Ikke jeg heller.', '– Ich habe nicht gegessen. – Ich auch nicht.')])
L.dialog('Skal vi gå på kino?', 'Zwei Freunde planen den Abend.', ('Even', 'Linn'), [
    ('A', 'Skal vi se den nye filmen i kveld?', 'Sollen wir heute Abend den neuen Film sehen?'),
    ('B', 'Den er nok dessverre utsolgt. Det er jo premiere.', 'Der ist wohl leider ausverkauft. Es ist ja Premiere.'),
    ('A', 'Hmm. Vi får vel egentlig ikke billetter i morgen heller.', 'Hmm. Morgen kriegen wir eigentlich wohl auch keine Karten.'),
    ('B', 'Neppe. Men vi kan jo se den neste uke.', 'Kaum. Aber wir können ihn ja nächste Woche sehen.'),
    ('A', 'Ok. Jeg har faktisk ikke så lyst til å gå ut i dag uansett.', 'Okay. Ich habe heute eigentlich sowieso keine große Lust auszugehen.'),
    ('B', 'Ikke jeg heller. Pizza og sofa?', 'Ich auch nicht. Pizza und Sofa?')])
L.cw('Det er ___ ikke så viktig.', 'Das ist ja nicht so wichtig.', ['jo', 'ikke jo', 'heller'], 'jo', 'B2-adverbrekkefolge')
L.cw('Han kommer nok ___.', 'Er kommt wohl nicht.', ['ikke', 'heller', 'jo'], 'ikke', 'B2-adverbrekkefolge')
L.cw('Jeg har ___ ikke tid.', 'Ich habe auch keine Zeit.', ['heller', 'også', 'jo'], 'heller', 'B2-adverbrekkefolge')
L.cw('– Jeg forstår ikke. – Ikke jeg ___.', '– Ich verstehe nicht. – Ich auch nicht.', ['heller', 'også', 'ikke'], 'heller', 'B2-adverbrekkefolge')
L.cw('Det blir ___ bedre i morgen.', 'Es wird morgen kaum besser.', ['neppe', 'nok', 'visst'], 'neppe', 'B2-adverbrekkefolge')
L.cw('Han har ___ flyttet til Bergen.', 'Er ist anscheinend nach Bergen gezogen.', ['visst', 'neppe', 'heller'], 'visst', 'B2-adverbrekkefolge')
L.build('Wir schaffen den Zug leider wohl nicht.', 'Vi rekker nok dessverre ikke toget .', ['ikke nok', 'dessverre nok'], 'B2-adverbrekkefolge')
L.build('Das ist ja eigentlich nicht so dumm.', 'Det er jo egentlig ikke så dumt .', ['ikke jo', 'egentlig jo'], 'B2-adverbrekkefolge')
L.build('…, weil er wohl nicht kommt.', 'fordi han nok ikke kommer', ['kommer nok', 'ikke nok'], 'B2-adverbrekkefolge')
L.build('Er war wohl eigentlich nie dort.', 'Han har vel egentlig aldri vært der .', ['aldri vel'], 'B2-adverbrekkefolge')
L.fix('Det er ikke jo så farlig.', 'Det er jo ikke så farlig.', 'order', 'jo vor ikke.', 'B2-adverbrekkefolge')
L.fix('Vi kommer ikke nok i tide.', 'Vi kommer nok ikke i tide.', 'order', 'nok vor ikke.', 'B2-adverbrekkefolge')
L.fix('Jeg vet også ikke.', 'Jeg vet heller ikke.', 'word', 'auch nicht = heller ikke.', 'B2-adverbrekkefolge')
L.fix('Jeg tror at han kommer nok ikke.', 'Jeg tror at han nok ikke kommer.', 'order', 'Nebensatz: Adverbien vor dem Verb.', 'B2-adverbrekkefolge')
L.tno('Ich mag auch keinen Fisch.', ['Jeg liker heller ikke fisk.'], 'B2-adverbrekkefolge')
L.tno('Das ist wenig wahrscheinlich.', ['Det er lite sannsynlig.'], 'B2-adverbrekkefolge')
L.tno('Sie kommt bestimmt bald.', ['Hun kommer sikkert snart.'], 'B2-adverbrekkefolge')
L.tde('Møtet blir trolig ikke holdt før i mars.', ['Die Besprechung findet wahrscheinlich nicht vor März statt.'], 'B2-adverbrekkefolge')
L.word_in('kaum', 'neppe', None, 'B2-adverbrekkefolge')
L.word_in('wahrscheinlich (Adverb)', ['trolig', 'sannsynligvis'], None, 'B2-adverbrekkefolge')
L.word_in('auch nicht', 'heller ikke', None, 'B2-adverbrekkefolge')
L.listen('Warum gibt es wohl keine Karten?', 'Den er nok dessverre utsolgt. Det er jo premiere.', ['Es ist Premiere.', 'Das Kino ist zu.', 'Der Film ist alt.'], 'Es ist Premiere.')
L.listen('Was machen sie am Ende?', 'Pizza og sofa?', ['Pizza und Sofa', 'Kino', 'Restaurant'], 'Pizza und Sofa')
L.dict('Vi rekker nok dessverre ikke toget.', 'Wir schaffen den Zug leider wohl nicht.')
L.dict('Det er jo egentlig ikke så viktig.', 'Das ist ja eigentlich nicht so wichtig.')
L.open('Füge in jeden Satz die Adverbien in Klammern an der richtigen Stelle ein: 1. Han kommer ikke. (nok) 2. Det er ikke så lett. (jo, egentlig) 3. Jeg har tid. (heller ikke) 4. … fordi hun har vært der. (vel, aldri) 5. Vi rekker det ikke. (dessverre, nok)',
       ['nok ikke', 'jo egentlig ikke', 'heller ikke', 'vel aldri', 'nok dessverre ikke'],
       '1. Han kommer nok ikke. 2. Det er jo egentlig ikke så lett. 3. Jeg har heller ikke tid. 4. … fordi hun vel aldri har vært der. 5. Vi rekker det nok dessverre ikke.',
       ['Reihenfolge korrekt.', 'Nebensatzstellung.'])
L.speak('Det er jo egentlig ikke så viktig, og jeg har heller ikke tid.', 'Das ist ja eigentlich nicht so wichtig, und ich habe auch keine Zeit.')
L.save()

# ---------------- L02 Pronomen und ikke ----------------
L = Lesson('B2-M02-L02', 'Jeg så ham ikke: Pronomen vor ikke',
           ['Unbetonte Pronomen vor ikke stellen (Objektumstellung)', 'Den Unterschied zwischen Pronomen und Substantiv beim Satzbau kennen', 'Reflexivpronomen richtig positionieren'], 'B2-M02-L01')
L.rule('B2-pronomenflytting', 'Objektumstellung bei Pronomen',
       ['Im Hauptsatz OHNE Hilfsverb rückt ein unbetontes Objektpronomen VOR ikke: Jeg så ham ikke. – Hun kjenner meg ikke. – Vi kjøpte det ikke.',
        'Substantive bleiben NACH ikke: Jeg så ikke Per. – Vi kjøpte ikke huset.',
        'Mit Hilfsverb bleibt das Pronomen nach dem Partizip: Jeg har ikke sett ham. (nicht: *Jeg har ham ikke sett)',
        'Reflexivpronomen ebenso: Han gleder seg ikke. – Jeg føler meg ikke bra.',
        'Betonte Pronomen bleiben nach ikke: Jeg så ikke HAM, jeg så HENNE.',
        'Im Nebensatz keine Umstellung: … fordi jeg ikke så ham.'],
       table=(['Satz', 'Wortstellung'], [['Jeg så ham ikke.', 'Pronomen vor ikke (kein Hilfsverb)'], ['Jeg så ikke Per.', 'Substantiv nach ikke'], ['Jeg har ikke sett ham.', 'Hilfsverb: Pronomen nach Partizip'], ['… fordi jeg ikke så ham.', 'Nebensatz: normal'], ['Jeg så ikke HAM.', 'betont: nach ikke']]),
       ex=[('Jeg kjenner henne ikke så godt.', 'Ich kenne sie nicht so gut.'), ('Vi fant den ikke.', 'Wir fanden ihn nicht.'), ('Han har ikke ringt meg.', 'Er hat mich nicht angerufen.')],
       mistakes=[('Jeg så ikke ham. (unbetont)', 'Jeg så ham ikke.', 'Unbetontes Pronomen vor ikke.'), ('Jeg så Per ikke.', 'Jeg så ikke Per.', 'Substantiv nach ikke.'), ('Jeg har ham ikke sett.', 'Jeg har ikke sett ham.', 'Mit Hilfsverb keine Umstellung.')])
L.verb('kjenne', 'kennen', 'kjenner', 'kjente', 'har kjent', 'Jeg kjenner ham fra jobben.', 'Ich kenne ihn von der Arbeit.')
L.verb('stole på', 'vertrauen', 'stoler på', 'stolte på', 'har stolt på', 'Jeg stoler ikke på ham.', 'Ich vertraue ihm nicht.')
L.verb('gjenkjenne', 'wiedererkennen', 'gjenkjenner', 'gjenkjente', 'har gjenkjent', 'Jeg gjenkjente henne ikke.', 'Ich habe sie nicht wiedererkannt.')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Jeg glemmer det aldri.', 'Ich vergesse das nie.')
L.verb('like', 'mögen', 'liker', 'likte', 'har likt', 'Hun liker det ikke.', 'Sie mag es nicht.')
L.verb('føle seg', 'sich fühlen', 'føler seg', 'følte seg', 'har følt seg', 'Jeg føler meg ikke bra i dag.', 'Ich fühle mich heute nicht gut.')
L.noun('tillit', 'm', 'Vertrauen', 'tilliten', 'tilliter', 'tillitene', 'Tillit tar tid å bygge.', 'Vertrauen braucht Zeit, um aufgebaut zu werden.')
L.adj('ukjent', 'unbekannt', 'ukjent', 'ukjente', 'Avsenderen er ukjent.', 'Der Absender ist unbekannt.')
L.adj('ubetont', 'unbetont', 'ubetont', 'ubetonte', 'Ubetonte pronomen flyttes.', 'Unbetonte Pronomen werden umgestellt.')
L.phrase('ikke så godt', 'nicht so gut', 'Jeg kjenner ham ikke så godt.', 'Ich kenne ihn nicht so gut.')
L.examples([('Jeg gjenkjente deg ikke med det nye håret!', 'Ich habe dich mit den neuen Haaren nicht wiedererkannt!'), ('Vi stoler ikke på ham lenger.', 'Wir vertrauen ihm nicht mehr.'),
            ('Hun likte den ikke, så hun leverte den tilbake.', 'Sie mochte es nicht, also gab sie es zurück.'), ('Jeg har ikke sett dem på lenge.', 'Ich habe sie lange nicht gesehen.'), ('Han ga meg ikke pengene.', 'Er gab mir das Geld nicht.')])
L.reading('Et møte på flyplassen', [('Etter tjue år i utlandet kom Sara tilbake til Norge.', 'Nach zwanzig Jahren im Ausland kam Sara nach Norwegen zurück.'),
                                    ('Broren hennes skulle hente henne på flyplassen, men hun så ham ikke.', 'Ihr Bruder sollte sie am Flughafen abholen, aber sie sah ihn nicht.'),
                                    ('Hun gikk rundt i ankomsthallen i ti minutter, men fant ham ikke.', 'Sie ging zehn Minuten in der Ankunftshalle herum, fand ihn aber nicht.'),
                                    ('Plutselig sto en skjeggete mann foran henne og smilte. Hun gjenkjente ham ikke!', 'Plötzlich stand ein bärtiger Mann vor ihr und lächelte. Sie erkannte ihn nicht wieder!'),
                                    ('– Kjenner du meg ikke? spurte han. – Det er jo meg, Jonas!', '– Erkennst du mich nicht? fragte er. – Ich bin es doch, Jonas!'),
                                    ('Hun hadde ikke sett ham siden han var femten.', 'Sie hatte ihn nicht mehr gesehen, seit er fünfzehn war.')],
          [('Wie lange war Sara im Ausland?', ['Zwanzig Jahre', 'Zwei Jahre', 'Zehn Jahre'], 'Zwanzig Jahre'),
           ('Warum erkannte sie Jonas nicht?', ['Er hatte einen Bart und war älter.', 'Er trug eine Maske.', 'Es war dunkel.'], 'Er hatte einen Bart und war älter.'),
           ('Seit wann hatte sie ihn nicht gesehen?', ['Seit er fünfzehn war', 'Seit letztem Jahr', 'Seit der Hochzeit'], 'Seit er fünfzehn war')])
L.cw('Jeg så ___ ikke.', 'Ich sah ihn nicht.', ['ham', 'Per', 'ikke ham'], 'ham', 'B2-pronomenflytting')
L.cw('Jeg så ikke ___.', 'Ich sah Per nicht.', ['Per', 'ham', 'det'], 'Per', 'B2-pronomenflytting')
L.cw('Jeg har ikke sett ___.', 'Ich habe ihn nicht gesehen.', ['ham', 'ham ikke', 'ikke ham'], 'ham', 'B2-pronomenflytting')
L.cw('Jeg føler ___ ikke bra.', 'Ich fühle mich nicht gut.', ['meg', 'seg', 'deg'], 'meg', 'B2-pronomenflytting')
L.cw('Vi stoler ikke ___ ham.', 'Wir vertrauen ihm nicht.', ['på', 'til', 'om'], 'på', 'B2-pronomenflytting')
L.cw('Avsenderen er ___.', 'Der Absender ist unbekannt.', ['ukjent', 'ukjente', 'uten kjent'], 'ukjent', 'B2-pronomenflytting')
L.build('Ich kenne sie nicht.', 'Jeg kjenner henne ikke .', ['ikke henne'], 'B2-pronomenflytting')
L.build('Wir kauften das Haus nicht.', 'Vi kjøpte ikke huset .', ['huset ikke'], 'B2-pronomenflytting')
L.build('Er hat mich nicht angerufen.', 'Han har ikke ringt meg .', ['meg ikke'], 'B2-pronomenflytting')
L.build('Sie mag es nicht.', 'Hun liker det ikke .', ['ikke det'], 'B2-pronomenflytting')
L.fix('Jeg kjenner ikke ham så godt.', 'Jeg kjenner ham ikke så godt.', 'order', 'Unbetontes Pronomen vor ikke.', 'B2-pronomenflytting')
L.fix('Vi fant nøklene ikke.', 'Vi fant ikke nøklene.', 'order', 'Substantiv nach ikke.', 'B2-pronomenflytting')
L.fix('Jeg har henne ikke sett.', 'Jeg har ikke sett henne.', 'order', 'Mit Hilfsverb keine Umstellung.', 'B2-pronomenflytting')
L.fix('Jeg vet at hun liker det ikke.', 'Jeg vet at hun ikke liker det.', 'order', 'Nebensatz: ikke vor dem Verb.', 'B2-pronomenflytting')
L.tno('Ich habe dich nicht wiedererkannt.', ['Jeg gjenkjente deg ikke.', 'Jeg kjente deg ikke igjen.'], 'B2-pronomenflytting')
L.tno('Ich vertraue ihm nicht.', ['Jeg stoler ikke på ham.', 'Jeg stoler ikke på han.'], 'B2-pronomenflytting')
L.tno('Wir fanden ihn nicht. (den Schlüssel)', ['Vi fant den ikke.'], 'B2-pronomenflytting')
L.tde('Hun hadde ikke sett ham siden han var femten.', ['Sie hatte ihn nicht mehr gesehen, seit er fünfzehn war.', 'Sie hatte ihn nicht gesehen, seit er fünfzehn war.'], 'B2-pronomenflytting')
L.word_in('Vertrauen', 'tillit', None, 'B2-pronomenflytting')
L.word_in('vertrauen', 'stole på', None, 'B2-pronomenflytting')
L.word_in('wiedererkennen', ['gjenkjenne', 'kjenne igjen'], None, 'B2-pronomenflytting')
L.listen('Was passierte am Flughafen?', 'Broren hennes skulle hente henne, men hun så ham ikke.', ['Sie sah ihren Bruder nicht.', 'Der Flug war verspätet.', 'Sie verlor ihren Koffer.'], 'Sie sah ihren Bruder nicht.')
L.listen('Was fragte der Mann?', 'Kjenner du meg ikke?', ['Erkennst du mich nicht?', 'Wie heißt du?', 'Wo warst du?'], 'Erkennst du mich nicht?')
L.dict('Jeg kjenner henne ikke så godt.', 'Ich kenne sie nicht so gut.')
L.dict('Jeg har ikke sett dem på lenge.', 'Ich habe sie lange nicht gesehen.')
L.open('Verneine die Sätze und ersetze dann das Objekt durch ein Pronomen: 1. Jeg så filmen. 2. Vi kjenner naboen. 3. Hun har lest boka. 4. Han liker kaffen. 5. Jeg fant lommeboka.',
       ['så ikke filmen / så den ikke', 'kjenner ikke naboen / kjenner ham ikke', 'har ikke lest den'],
       '1. Jeg så ikke filmen. → Jeg så den ikke. 2. Vi kjenner ikke naboen. → Vi kjenner ham/henne ikke. 3. Hun har ikke lest boka. → Hun har ikke lest den. 4. Han liker ikke kaffen. → Han liker den ikke. 5. Jeg fant ikke lommeboka. → Jeg fant den ikke.',
       ['Umstellung nur ohne Hilfsverb.', 'Substantiv nach ikke.'])
L.speak('Jeg så ham ikke, og jeg har ikke hørt fra ham heller.', 'Ich habe ihn nicht gesehen, und ich habe auch nichts von ihm gehört.')
L.save()

# ---------------- L03 Informationsstruktur ----------------
L = Lesson('B2-M02-L03', 'Det står en mann ute: Informationsstruktur',
           ['Präsentationssätze mit «det» (Det står en mann ute) bilden', 'Bekanntes vor Neuem anordnen', 'Satzglieder bewusst ins Vorfeld stellen'], 'B2-M02-L02')
L.rule('B2-presentering', 'Präsentationssätze und Thema–Rhema',
       ['Neue, unbestimmte Subjekte stellt man ungern an den Satzanfang. Stattdessen: Det + Verb + neues Subjekt: Det står en mann ute. (Draußen steht ein Mann.) – Det kom et brev i dag.',
        'Typische Verben: være, finnes, stå, sitte, ligge, komme, bo, skje, mangle: Det mangler to stoler. – Det bor mange studenter her.',
        'Auch mit Passiv: Det ble solgt 300 billetter. – Det selges is her.',
        'Bekanntes (Thema) zuerst, Neues (Rhema) später: Vi har en hund. Den heter Bamse. – Nicht: *En hund har vi …',
        'Vorfeld für Kontrast oder Textanschluss: Den boka har jeg ikke lest. (die nicht, andere schon) – Derfor …, Etter dette …',
        'Bestimmte Subjekte stehen normal vorne: Mannen står ute. (nicht *Det står mannen ute)'],
       table=(['Unbestimmt (neu)', 'Bestimmt (bekannt)'], [['Det står en bil foran huset.', 'Bilen står foran huset.'], ['Det kom et brev.', 'Brevet kom i går.'], ['Det bor en kunstner her.', 'Kunstneren bor her.'], ['Det mangler to stoler.', 'Stolene mangler.'], ['Det ble solgt 300 billetter.', 'Billettene ble solgt.']]),
       ex=[('Det sitter en fugl på taket.', 'Auf dem Dach sitzt ein Vogel.'), ('Det har skjedd en ulykke på E6.', 'Auf der E6 ist ein Unfall passiert.'), ('Den filmen har jeg sett tre ganger.', 'Diesen Film habe ich dreimal gesehen.')],
       mistakes=[('En mann står ute.', 'Det står en mann ute.', 'Neues Subjekt → Präsentationssatz.'), ('Det står bilen foran huset.', 'Bilen står foran huset.', 'Bestimmtes Subjekt → normal.'), ('Det mangler stolene.', 'Stolene mangler. / Det mangler stoler.', 'det + unbestimmt.')])
L.verb('mangle', 'fehlen', 'mangler', 'manglet', 'har manglet', 'Det mangler to deltakere.', 'Es fehlen zwei Teilnehmer.')
L.verb('finnes', 'geben, existieren', 'finnes', 'fantes', 'har funnes', 'Det finnes mange løsninger.', 'Es gibt viele Lösungen.')
L.verb('skje', 'geschehen', 'skjer', 'skjedde', 'har skjedd', 'Det skjedde noe rart i går.', 'Gestern geschah etwas Seltsames.')
L.verb('henge', 'hängen', 'henger', 'hang', 'har hengt', 'Det henger et bilde over sofaen.', 'Über dem Sofa hängt ein Bild.')
L.noun('deltaker', 'm', 'Teilnehmer(in)', 'deltakeren', 'deltakere', 'deltakerne', 'Kurset har tolv deltakere.', 'Der Kurs hat zwölf Teilnehmer.')
L.noun('kontrast', 'm', 'Kontrast', 'kontrasten', 'kontraster', 'kontrastene', 'Kontrasten er stor.', 'Der Kontrast ist groß.')
L.noun('avsender', 'm', 'Absender(in)', 'avsenderen', 'avsendere', 'avsenderne', 'Brevet har ingen avsender.', 'Der Brief hat keinen Absender.')
L.adj('ubestemt', 'unbestimmt', 'ubestemt', 'ubestemte', 'Subjektet er ubestemt.', 'Das Subjekt ist unbestimmt.')
L.adj('bestemt', 'bestimmt', 'bestemt', 'bestemte', 'Bruk bestemt form.', 'Benutze die bestimmte Form.')
L.phrase('det finnes', 'es gibt', 'Det finnes ingen enkel løsning.', 'Es gibt keine einfache Lösung.')
L.examples([('Det henger et gammelt kart på veggen.', 'An der Wand hängt eine alte Karte.'), ('Det fantes ingen butikker i bygda den gangen.', 'Damals gab es keine Geschäfte im Dorf.'),
            ('Det ble funnet en lommebok på bussen.', 'Im Bus wurde eine Geldbörse gefunden.'), ('Lommeboka ble levert til politiet.', 'Die Geldbörse wurde bei der Polizei abgegeben.'), ('Det maleriet har jeg aldri likt.', 'Dieses Gemälde habe ich nie gemocht.')])
L.reading('Et lite sted', [('Det ligger en liten bygd innerst i fjorden.', 'Ganz innen im Fjord liegt ein kleines Dorf.'),
                           ('Det bor rundt to hundre mennesker der, og det finnes én butikk, én skole og ett bedehus.', 'Dort wohnen rund zweihundert Menschen, und es gibt ein Geschäft, eine Schule und ein Bethaus.'),
                           ('Butikken er åpen tre dager i uka. Skolen har bare tolv elever.', 'Das Geschäft ist drei Tage in der Woche geöffnet. Die Schule hat nur zwölf Schüler.'),
                           ('I fjor skjedde det noe uventet: Det flyttet tre familier fra Oslo til bygda.', 'Letztes Jahr geschah etwas Unerwartetes: Drei Familien zogen aus Oslo ins Dorf.'),
                           ('Familiene jobber hjemmefra og sier at de aldri vil tilbake til byen.', 'Die Familien arbeiten von zu Hause und sagen, dass sie nie in die Stadt zurückwollen.')],
          [('Wie viele Menschen wohnen im Dorf?', ['Rund zweihundert', 'Rund zweitausend', 'Zwölf'], 'Rund zweihundert'),
           ('Was geschah letztes Jahr?', ['Drei Familien zogen aus Oslo her.', 'Die Schule schloss.', 'Ein neues Geschäft öffnete.'], 'Drei Familien zogen aus Oslo her.'),
           ('Wie arbeiten die neuen Familien?', ['Von zu Hause', 'In Oslo', 'Im Dorfgeschäft'], 'Von zu Hause')])
L.cw('___ står en mann ute og venter.', 'Draußen steht ein Mann und wartet.', ['Det', 'Der', 'Han'], 'Det', 'B2-presentering')
L.cw('Det ___ to stoler.', 'Es fehlen zwei Stühle.', ['mangler', 'finnes ikke', 'er borte'], 'mangler', 'B2-presentering')
L.cw('Det ___ ingen enkel løsning.', 'Es gibt keine einfache Lösung.', ['finnes', 'gir', 'har'], 'finnes', 'B2-presentering')
L.cw('Det ble ___ 300 billetter.', 'Es wurden 300 Karten verkauft.', ['solgt', 'selge', 'solgte'], 'solgt', 'B2-presentering')
L.cw('___ står foran huset. (das Auto)', 'Das Auto steht vor dem Haus.', ['Bilen', 'Det bilen', 'En bil'], 'Bilen', 'B2-presentering')
L.cw('Det ___ et bilde over sofaen.', 'Über dem Sofa hängt ein Bild.', ['henger', 'hang seg', 'hengt'], 'henger', 'B2-presentering')
L.mq('En katt sitter på taket.', ['Det sitter en katt på taket.'], 'Formuliere als Präsentationssatz.', 'Präsentationssatz', 'B2-presentering')
L.mq('Mange studenter bor her.', ['Det bor mange studenter her.'], 'Formuliere als Präsentationssatz.', 'Präsentationssatz', 'B2-presentering')
L.mq('Et brev kom i dag.', ['Det kom et brev i dag.'], 'Formuliere als Präsentationssatz.', 'Präsentationssatz', 'B2-presentering')
L.fix('En ulykke har skjedd på E18.', 'Det har skjedd en ulykke på E18.', 'style', 'Neues Subjekt → Präsentationssatz.', 'B2-presentering')
L.fix('Det står bilen i garasjen.', 'Bilen står i garasjen.', 'grammar', 'Bestimmtes Subjekt → normale Wortstellung.', 'B2-presentering')
L.fix('Det mangler stolene.', ['Stolene mangler.', 'Det mangler stoler.'], 'form', 'det + unbestimmt.', 'B2-presentering')
L.tno('Auf dem Dach sitzt ein Vogel.', ['Det sitter en fugl på taket.'], 'B2-presentering')
L.tno('Im Bus wurde eine Geldbörse gefunden.', ['Det ble funnet en lommebok på bussen.'], 'B2-presentering')
L.tno('Diesen Film habe ich dreimal gesehen.', ['Den filmen har jeg sett tre ganger.'], 'B2-presentering')
L.tde('Det fantes ingen butikker i bygda den gangen.', ['Damals gab es keine Geschäfte im Dorf.'], 'B2-presentering')
L.word_in('Teilnehmer', 'deltaker', None, 'B2-presentering')
L.word_in('fehlen', 'mangle', None, 'B2-presentering')
L.word_in('Absender', 'avsender', None, 'B2-presentering')
L.listen('Was gibt es im Dorf?', 'Det finnes én butikk, én skole og ett bedehus.', ['Ein Geschäft, eine Schule, ein Bethaus', 'Zwei Geschäfte', 'Nur eine Kirche'], 'Ein Geschäft, eine Schule, ein Bethaus')
L.listen('Wie viele Familien zogen her?', 'Det flyttet tre familier fra Oslo til bygda.', ['Drei', 'Zwei', 'Zwölf'], 'Drei')
L.dict('Det sitter en fugl på taket.', 'Auf dem Dach sitzt ein Vogel.')
L.dict('Det har skjedd en ulykke på E6.', 'Auf der E6 ist ein Unfall passiert.')
L.describe('Beschreibe dein Zimmer, deine Straße oder dein Dorf (6–8 Sätze). Benutze mindestens vier Präsentationssätze (Det står/ligger/henger/bor/finnes …) und wechsle dann zu bestimmten Formen für Dinge, die schon genannt wurden.',
           ['det står', 'det henger', 'det ligger', 'det finnes', 'det bor'],
           'I gata mi ligger det en liten park. I parken står det en gammel eik og noen benker. Eika er over hundre år gammel. Ved siden av parken finnes det et bakeri som lager fantastiske kanelboller. Bakeriet åpner klokka sju. I huset mitt bor det seks familier. Det henger et stort bilde av byen i oppgangen. Bildet ble malt av en nabo.',
           ['Präsentationssätze korrekt.', 'Bekanntes/Neues richtig verteilt.'])
L.speak('Det står en mann ute. Mannen har en stor pakke.', 'Draußen steht ein Mann. Der Mann hat ein großes Paket.')
L.save()
