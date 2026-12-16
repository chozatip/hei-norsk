import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bildung ----------------
L = Lesson('A2-M03-L01', 'Presens perfektum: har spist, har gått',
           ['Das Perfekt mit har + Partizip bilden', 'Die Partizipien der vier Gruppen und der unregelmäßigen Verben kennen', 'Die Stellung von ikke im Perfekt beherrschen'], 'A2-M02-L03')
L.rule('A2-perf-form', 'Bildung: har + Partizip',
       ['Das Perfekt besteht aus «har» und dem Partizip: jeg har spist, vi har snakket. «har» ist für alle Personen gleich.',
        'Regelmäßige Partizipien: Gruppe 1 -et (har snakket), Gruppe 2 -t (har spist), Gruppe 3 -d (har prøvd), Gruppe 4 -dd (har bodd).',
        'Unregelmäßige Partizipien enden oft auf -et oder -t: har skrevet, har funnet, har gått, har sett, har gjort, har sagt, har vært, har hatt, har fått, har tatt.',
        'Im Hauptsatz stehen ikke und andere kurze Adverbien zwischen «har» und dem Partizip: Jeg har ikke spist. Hun har aldri vært i Bergen.',
        'Anders als im Deutschen steht das Partizip nicht am Satzende: Jeg har spist frokost (Ich habe gefrühstückt).'],
       formula='Subjekt + har + (ikke/aldri/allerede) + Partizip + Rest',
       table=(['Infinitiv', 'Präteritum', 'Perfekt'], [['snakke', 'snakket', 'har snakket'], ['spise', 'spiste', 'har spist'], ['prøve', 'prøvde', 'har prøvd'], ['bo', 'bodde', 'har bodd'],
                                                     ['gå', 'gikk', 'har gått'], ['se', 'så', 'har sett'], ['gjøre', 'gjorde', 'har gjort'], ['skrive', 'skrev', 'har skrevet'], ['være', 'var', 'har vært']]),
       ex=[('Jeg har lest boka.', 'Ich habe das Buch gelesen.'), ('Har du spist?', 'Hast du gegessen?'), ('Vi har ikke sett filmen.', 'Wir haben den Film nicht gesehen.')],
       mistakes=[('Jeg har boka lest.', 'Jeg har lest boka.', 'Das Partizip steht direkt nach har (bzw. nach ikke).'), ('Jeg har spiset.', 'Jeg har spist.', 'Gruppe 2: -t.'), ('Jeg ikke har spist.', 'Jeg har ikke spist.', 'ikke nach har.')])
L.verb('gå', 'gehen', 'går', 'gikk', 'har gått', 'Hun har gått hjem.', 'Sie ist nach Hause gegangen.')
L.verb('se', 'sehen', 'ser', 'så', 'har sett', 'Har du sett filmen?', 'Hast du den Film gesehen?')
L.verb('ta', 'nehmen', 'tar', 'tok', 'har tatt', 'Hvem har tatt pennen min?', 'Wer hat meinen Stift genommen?')
L.verb('drikke', 'trinken', 'drikker', 'drakk', 'har drukket', 'Jeg har drukket for mye kaffe.', 'Ich habe zu viel Kaffee getrunken.')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Jeg har glemt navnet hans.', 'Ich habe seinen Namen vergessen.')
L.verb('miste', 'verlieren', 'mister', 'mistet', 'har mistet', 'Jeg har mistet lommeboka.', 'Ich habe das Portemonnaie verloren.')
L.verb('vaske opp', 'abwaschen, spülen', 'vasker opp', 'vasket opp', 'har vasket opp', 'Har du vasket opp?', 'Hast du abgewaschen?')
L.verb('rydde', 'aufräumen', 'rydder', 'ryddet', 'har ryddet', 'Jeg har ryddet rommet.', 'Ich habe das Zimmer aufgeräumt.')
L.verb('sende', 'schicken', 'sender', 'sendte', 'har sendt', 'Jeg har sendt deg en e-post.', 'Ich habe dir eine E-Mail geschickt.')
L.verb('ordne', 'erledigen, regeln', 'ordner', 'ordnet', 'har ordnet', 'Jeg har ordnet alt.', 'Ich habe alles erledigt.')
L.word('allerede', 'schon, bereits', 'adverb', 'Jeg har allerede spist.', 'Ich habe schon gegessen.')
L.word('ennå', 'noch', 'adverb', 'Har du ikke gjort det ennå?', 'Hast du das noch nicht gemacht?')
L.examples([('Har du vasket opp?', 'Hast du abgewaschen?'), ('Nei, men jeg har ryddet stua.', 'Nein, aber ich habe das Wohnzimmer aufgeräumt.'), ('Hun har glemt nøklene igjen.', 'Sie hat die Schlüssel schon wieder vergessen.'),
            ('Vi har allerede bestilt bord.', 'Wir haben schon einen Tisch bestellt.'), ('Jeg har ikke sendt søknaden ennå.', 'Ich habe die Bewerbung noch nicht abgeschickt.')])
L.dialog('Har du ordnet alt?', 'Ein Paar vor der Abreise in den Urlaub.', ('Siri', 'Morten'), [
    ('A', 'Har du pakket kofferten?', 'Hast du den Koffer gepackt?'),
    ('B', 'Ja, jeg har pakket alt. Har du bestilt taxi?', 'Ja, ich habe alles gepackt. Hast du ein Taxi bestellt?'),
    ('A', 'Ja, den kommer klokka seks. Har du tatt med passene?', 'Ja, es kommt um sechs. Hast du die Pässe mitgenommen?'),
    ('B', 'Passene … Nei! Jeg har glemt dem i skuffen.', 'Die Pässe … Nein! Ich habe sie in der Schublade vergessen.'),
    ('A', 'Typisk! Har du i det minste slått av kaffetrakteren?', 'Typisch! Hast du wenigstens die Kaffeemaschine ausgeschaltet?'),
    ('B', 'Ja, det har jeg gjort. Jeg henter passene nå.', 'Ja, das habe ich gemacht. Ich hole jetzt die Pässe.')])
for inf, acc in [('spise', 'har spist'), ('snakke', 'har snakket'), ('bo', 'har bodd'), ('prøve', 'har prøvd'), ('gå', 'har gått'), ('se', 'har sett'), ('gjøre', 'har gjort'), ('skrive', 'har skrevet'),
                 ('drikke', 'har drukket'), ('si', 'har sagt'), ('være', 'har vært'), ('ta', 'har tatt')]:
    L.vconj(f'å {inf} → Perfekt', 'har + Partizip', [acc, acc[4:]], 'A2-perf-form')
L.cw('Jeg har ___ boka.', 'Ich habe das Buch gelesen.', ['lest', 'leset', 'lese'], 'lest', 'A2-perf-form')
L.cw('Har du ___ i Bergen?', 'Bist du schon in Bergen gewesen?', ['vært', 'var', 'være'], 'vært', 'A2-perf-form')
L.cw('Vi har ___ alt.', 'Wir haben alles erledigt.', ['ordnet', 'ordnte', 'ordne'], 'ordnet', 'A2-perf-form')
L.pick('Ich habe noch nicht gegessen.', ['Jeg har ikke spist ennå.', 'Jeg ikke har spist ennå.', 'Jeg har spist ikke ennå.'], 'Jeg har ikke spist ennå.', rule='A2-perf-form')
L.build('Ich habe dir eine E-Mail geschickt.', 'Jeg har sendt deg en e-post.', ['sendte'], 'A2-perf-form')
L.build('Wir haben den Film nicht gesehen.', 'Vi har ikke sett filmen.', ['så'], 'A2-perf-form')
L.tense('Jeg rydder rommet.', 'Perfekt', 'Jeg har ryddet rommet.', 'A2-perf-form')
L.tense('Hun skriver et brev.', 'Perfekt', 'Hun har skrevet et brev.', 'A2-perf-form')
L.tense('Vi drikker kaffe.', 'Perfekt', 'Vi har drukket kaffe.', 'A2-perf-form')
L.fix('Jeg har nøklene glemt.', 'Jeg har glemt nøklene.', 'order', 'Partizip direkt nach har.', 'A2-perf-form')
L.fix('Hun har ikke sendet e-posten.', 'Hun har ikke sendt e-posten.', 'form', '«sende» → har sendt.', 'A2-perf-form')
L.mq('Du har vasket opp.', 'Har du vasket opp?', rule='A2-perf-form')
L.tno('Ich habe das Portemonnaie verloren.', ['Jeg har mistet lommeboka.', 'Jeg har mistet lommeboken.'], 'A2-perf-form')
L.tno('Hast du die Pässe mitgenommen?', 'Har du tatt med passene?', 'A2-perf-form')
L.tde('Jeg har ikke sendt søknaden ennå.', ['Ich habe die Bewerbung noch nicht abgeschickt.', 'Ich habe die Bewerbung noch nicht geschickt.'], 'A2-perf-form')
L.listen('Was hat Morten vergessen?', 'Passene … Nei! Jeg har glemt dem i skuffen.', ['Die Pässe', 'Den Koffer', 'Das Taxi'], 'Die Pässe')
L.dict('Har du vasket opp?', 'Hast du abgewaschen?')
L.dict('Vi har allerede bestilt bord.', 'Wir haben schon einen Tisch bestellt.')
L.open('Was hast du heute schon gemacht und was noch nicht? Schreibe 5 Sätze im Perfekt mit allerede und ikke … ennå.',
       ['har', 'allerede', 'ikke … ennå', 'har spist', 'har ryddet'],
       'I dag har jeg allerede spist frokost. Jeg har sendt to e-poster. Jeg har ryddet kjøkkenet. Jeg har ikke handlet ennå. Jeg har ikke ringt mamma ennå.',
       ['har + Partizip.', 'ikke/allerede zwischen har und Partizip.', 'Partizip nicht am Satzende.'])
L.speak('Har du tatt med passene?', 'Hast du die Pässe mitgenommen?')
L.save()

# ---------------- L02 Erfahrungen ----------------
L = Lesson('A2-M03-L02', 'Har du noen gang …? Über Erfahrungen sprechen',
           ['Mit dem Perfekt über Lebenserfahrungen sprechen', 'noen gang, aldri, mange ganger, allerede benutzen', 'Perfekt mit «er» bei Bewegung und Veränderung kennen'], 'A2-M03-L01')
L.rule('A2-perf-erfaring', 'Perfekt für Erfahrungen und Ergebnisse',
       ['Das Perfekt beschreibt Erfahrungen bis jetzt, ohne genaue Zeitangabe: Har du noen gang vært i Nord-Norge? Jeg har aldri smakt lutefisk.',
        'Es beschreibt auch ein Ergebnis, das jetzt wichtig ist: Jeg har mistet nøkkelen (= ich habe ihn jetzt nicht).',
        'Typische Wörter: noen gang (jemals), aldri (nie), mange ganger (oft), en gang (einmal), allerede (schon), ennå ikke / ikke ennå (noch nicht), nettopp (gerade eben).',
        'Wie ikke stehen aldri, allerede und nettopp zwischen «har» und dem Partizip.'],
       ex=[('Har du noen gang sett nordlyset?', 'Hast du jemals das Nordlicht gesehen?'), ('Jeg har vært i Tromsø to ganger.', 'Ich war zweimal in Tromsø.'), ('Hun har nettopp gått.', 'Sie ist gerade gegangen.')],
       mistakes=[('Jeg har vært aldri i Bergen.', 'Jeg har aldri vært i Bergen.', '«aldri» vor dem Partizip.'), ('Har du noen gang så nordlyset?', 'Har du noen gang sett nordlyset?', 'Partizip: sett.')])
L.rule('A2-perf-er', 'er kommet, er blitt: Perfekt mit «er»',
       ['Bei einigen Verben der Bewegung und Veränderung kann man das Perfekt auch mit «er» bilden: Hun er kommet / Hun har kommet. Det er blitt kaldt / Det har blitt kaldt.',
        'Beide Formen sind richtig. Mit «er» betont man den Zustand jetzt: Toget er kommet (= es ist jetzt da).',
        'Häufig: er kommet, er gått, er reist, er blitt, er flyttet. Mit Objekt steht immer «har»: Hun har flyttet sofaen.'],
       ex=[('Gjestene er kommet.', 'Die Gäste sind gekommen.'), ('Han er blitt far.', 'Er ist Vater geworden.')],
       mistakes=[('Hun er flyttet sofaen.', 'Hun har flyttet sofaen.', 'Mit Objekt nur «har».')])
L.verb('smake', 'schmecken, probieren', 'smaker', 'smakte', 'har smakt', 'Har du smakt brunost?', 'Hast du Braunkäse probiert?')
L.verb('oppleve', 'erleben', 'opplever', 'opplevde', 'har opplevd', 'Vi har opplevd mye sammen.', 'Wir haben viel zusammen erlebt.')
L.verb('besøke', 'besuchen', 'besøker', 'besøkte', 'har besøkt', 'Jeg har besøkt Lofoten.', 'Ich habe die Lofoten besucht.')
L.verb('klatre', 'klettern', 'klatrer', 'klatret', 'har klatret', 'Har du klatret i fjellet?', 'Bist du schon in den Bergen geklettert?')
L.verb('bade', 'baden', 'bader', 'badet', 'har badet', 'Jeg har badet i Nordsjøen.', 'Ich habe in der Nordsee gebadet.')
L.verb('reise', 'reisen, fahren', 'reiser', 'reiste', 'har reist', 'Hun er reist til Spania.', 'Sie ist nach Spanien gefahren.')
L.word('noen gang', 'jemals', 'adverb', 'Har du noen gang vært i Paris?', 'Warst du jemals in Paris?')
L.word('aldri', 'nie', 'adverb', 'Jeg har aldri sett snø.', 'Ich habe nie Schnee gesehen.')
L.word('nettopp', 'gerade eben', 'adverb', 'Toget har nettopp gått.', 'Der Zug ist gerade abgefahren.')
L.noun('nordlys', 'n', 'Nordlicht', 'nordlyset', 'nordlys', 'nordlysene', 'Nordlyset var grønt.', 'Das Nordlicht war grün.')
L.noun('opplevelse', 'm', 'Erlebnis', 'opplevelsen', 'opplevelser', 'opplevelsene', 'Det var en fin opplevelse.', 'Das war ein schönes Erlebnis.')
L.examples([('Har du noen gang smakt lutefisk?', 'Hast du jemals Lutefisk probiert?'), ('Nei, aldri, og jeg vil ikke heller!', 'Nein, nie, und ich will auch nicht!'),
            ('Jeg har vært i Nord-Norge mange ganger.', 'Ich war schon oft in Nordnorwegen.'), ('Bussen har nettopp gått.', 'Der Bus ist gerade abgefahren.'), ('Det er blitt mørkt ute.', 'Draußen ist es dunkel geworden.')])
L.dialog('Har du noen gang …?', 'Zwei neue Kollegen lernen sich in der Kantine kennen.', ('Jonas', 'Mira'), [
    ('A', 'Har du bodd i Norge lenge?', 'Wohnst du schon lange in Norwegen?'),
    ('B', 'Nei, bare et år. Men jeg har allerede opplevd mye.', 'Nein, nur ein Jahr. Aber ich habe schon viel erlebt.'),
    ('A', 'Har du sett nordlyset?', 'Hast du das Nordlicht gesehen?'),
    ('B', 'Ja, to ganger! Men jeg har aldri gått på ski.', 'Ja, zweimal! Aber ich bin noch nie Ski gefahren.'),
    ('A', 'Aldri? Da må du bli med meg til Holmenkollen!', 'Nie? Dann musst du mit mir zum Holmenkollen kommen!'),
    ('B', 'Gjerne, hvis du ikke ler av meg.', 'Gern, wenn du nicht über mich lachst.')])
L.cw('Har du ___ vært på Svalbard?', 'Warst du jemals auf Spitzbergen?', ['noen gang', 'aldri', 'nettopp'], 'noen gang', 'A2-perf-erfaring')
L.cw('Jeg har ___ smakt reinsdyr.', 'Ich habe nie Rentier probiert.', ['aldri', 'ikke ennå', 'noen gang'], 'aldri', 'A2-perf-erfaring')
L.cw('Toget har ___ gått.', 'Der Zug ist gerade abgefahren.', ['nettopp', 'noen gang', 'aldri'], 'nettopp', 'A2-perf-erfaring')
L.pick('Ich war nie in Bergen.', ['Jeg har aldri vært i Bergen.', 'Jeg har vært aldri i Bergen.', 'Jeg aldri har vært i Bergen.'], 'Jeg har aldri vært i Bergen.', rule='A2-perf-erfaring')
L.pick('Sie hat das Sofa verschoben.', ['Hun har flyttet sofaen.', 'Hun er flyttet sofaen.', 'Hun er flyttet med sofaen.'], 'Hun har flyttet sofaen.', rule='A2-perf-er')
L.pick('Die Gäste sind gekommen.', ['Gjestene er kommet.', 'Gjestene er kommer.', 'Gjestene har kom.'], 'Gjestene er kommet.', rule='A2-perf-er', expl='Auch richtig: Gjestene har kommet.')
L.mq('Du har sett nordlyset.', ['Har du sett nordlyset?', 'Har du noen gang sett nordlyset?'], rule='A2-perf-erfaring')
L.mq('Hun har vært i Tromsø.', ['Har hun vært i Tromsø?', 'Har hun noen gang vært i Tromsø?'], rule='A2-perf-erfaring')
L.neg('Jeg har smakt brunost.', ['Jeg har ikke smakt brunost.', 'Jeg har aldri smakt brunost.'], 'A2-perf-erfaring')
L.fix('Jeg har klatret aldri.', 'Jeg har aldri klatret.', 'order', '«aldri» vor dem Partizip.', 'A2-perf-erfaring')
L.tno('Hast du jemals das Nordlicht gesehen?', 'Har du noen gang sett nordlyset?', 'A2-perf-erfaring')
L.tno('Ich war zweimal in Tromsø.', ['Jeg har vært i Tromsø to ganger.', 'Jeg har vært to ganger i Tromsø.'], 'A2-perf-erfaring')
L.tno('Er ist Vater geworden.', ['Han er blitt far.', 'Han har blitt far.'], 'A2-perf-er')
L.tde('Bussen har nettopp gått.', ['Der Bus ist gerade abgefahren.', 'Der Bus ist gerade weggefahren.'], 'A2-perf-erfaring')
L.listen('Was hat Mira noch nie gemacht?', 'Men jeg har aldri gått på ski.', ['Skifahren', 'Nordlicht sehen', 'In Norwegen wohnen'], 'Skifahren')
L.cont('Har du noen gang vært i Nord-Norge?', 'Warst du jemals in Nordnorwegen?', ['Ja, jeg har vært i Bodø en gang.', 'Ja, jeg er i Bodø en gang.', 'Nei, jeg har aldri vært ikke der.'], 'Ja, jeg har vært i Bodø en gang.')
L.dict('Har du noen gang smakt lutefisk?', 'Hast du jemals Lutefisk probiert?')
L.dict('Det er blitt mørkt ute.', 'Draußen ist es dunkel geworden.')
L.open('Schreibe 5 Fragen an einen neuen Kollegen mit «Har du noen gang …?» und beantworte zwei davon selbst.',
       ['Har du noen gang …?', 'aldri', 'en gang', 'mange ganger'],
       'Har du noen gang vært i Nord-Norge? Har du noen gang gått på ski? Har du smakt brunost? Har du klatret i fjellet? Har du sett en elg? – Jeg har vært i Bodø en gang. Jeg har aldri sett en elg.',
       ['Fragen mit Verb zuerst.', 'Partizipien richtig.', 'aldri/en gang an der richtigen Stelle.'])
L.speak('Har du noen gang sett nordlyset?', 'Hast du jemals das Nordlicht gesehen?')
L.save()

# ---------------- L03 Wie lange schon? ----------------
L = Lesson('A2-M03-L03', 'Wie lange schon? Perfekt mit i og siden',
           ['Mit dem Perfekt ausdrücken, wie lange etwas schon dauert', 'i, siden und fra … til unterscheiden', 'Das Plusquamperfekt (hadde + Partizip) erkennen'], 'A2-M03-L02')
L.rule('A2-perf-varighet', 'Wie lange? – i to år / siden 2020',
       ['Wenn etwas in der Vergangenheit begonnen hat und jetzt noch dauert, benutzt man im Norwegischen das Perfekt (im Deutschen oft das Präsens): Jeg har bodd i Norge i tre år (Ich wohne seit drei Jahren in Norwegen).',
        '«i» + Zeitdauer: i tre år, i to måneder, i en uke.',
        '«siden» + Zeitpunkt: siden 2020, siden januar, siden i går.',
        'Frage: Hvor lenge har du bodd her? (Wie lange wohnst du schon hier?)',
        'Mit Präsens bedeutet «Jeg bor i Norge i tre år» etwas anderes: Ich werde (für) drei Jahre in Norwegen wohnen.'],
       table=(['Deutsch', 'Norwegisch'], [['Ich wohne seit 3 Jahren hier.', 'Jeg har bodd her i tre år.'], ['Ich arbeite seit Mai hier.', 'Jeg har jobbet her siden mai.'], ['Wie lange lernst du schon Norwegisch?', 'Hvor lenge har du lært norsk?']]),
       ex=[('Vi har kjent hverandre i ti år.', 'Wir kennen uns seit zehn Jahren.'), ('Hun har vært syk siden mandag.', 'Sie ist seit Montag krank.')],
       mistakes=[('Jeg bor her siden tre år.', 'Jeg har bodd her i tre år.', 'Dauer bis jetzt: Perfekt + i.'), ('Jeg har jobbet her i 2020.', 'Jeg har jobbet her siden 2020.', 'Zeitpunkt: siden.')])
L.rule('A2-pluskv', 'Plusquamperfekt: hadde + Partizip',
       ['Das Plusquamperfekt beschreibt etwas, das vor einem anderen Ereignis in der Vergangenheit passiert war: Da jeg kom, hadde de allerede spist (Als ich kam, hatten sie schon gegessen).',
        'Form: hadde + Partizip, für alle Personen gleich: jeg hadde glemt, vi hadde reist.',
        'Mit «være»-Verben auch: var kommet, var blitt.'],
       ex=[('Filmen hadde begynt da vi kom.', 'Der Film hatte schon angefangen, als wir kamen.'), ('Jeg hadde aldri sett snø før.', 'Ich hatte vorher nie Schnee gesehen.')],
       mistakes=[('Da jeg kom, de hadde spist.', 'Da jeg kom, hadde de spist.', 'Nach dem Nebensatz kommt das Verb (Inversion).')])
L.verb('kjenne', 'kennen', 'kjenner', 'kjente', 'har kjent', 'Vi har kjent hverandre lenge.', 'Wir kennen uns schon lange.')
L.verb('lære', 'lernen', 'lærer', 'lærte', 'har lært', 'Jeg har lært norsk i to år.', 'Ich lerne seit zwei Jahren Norwegisch.')
L.verb('begynne', 'anfangen', 'begynner', 'begynte', 'har begynt', 'Kurset har begynt.', 'Der Kurs hat angefangen.')
L.verb('slutte', 'aufhören', 'slutter', 'sluttet', 'har sluttet', 'Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.')
L.verb('være gift', 'verheiratet sein', 'er gift', 'var gift', 'har vært gift', 'De har vært gift i tjue år.', 'Sie sind seit zwanzig Jahren verheiratet.')
L.word('hvor lenge', 'wie lange', 'adverb', 'Hvor lenge har du bodd her?', 'Wie lange wohnst du schon hier?')
L.word('siden', 'seit; vor (for … siden)', 'preposition', 'Jeg har vært her siden mandag.', 'Ich bin seit Montag hier.')
L.word('lenge', 'lange', 'adverb', 'Vi har ventet lenge.', 'Wir haben lange gewartet.')
L.word('før', 'vorher, früher; vor', 'adverb', 'Jeg hadde aldri vært der før.', 'Ich war vorher nie dort gewesen.')
L.noun('måned', 'm', 'Monat', 'måneden', 'måneder', 'månedene', 'Jeg har jobbet her i seks måneder.', 'Ich arbeite seit sechs Monaten hier.')
L.examples([('Hvor lenge har du lært norsk?', 'Wie lange lernst du schon Norwegisch?'), ('Jeg har lært norsk i halvannet år.', 'Ich lerne seit anderthalb Jahren Norwegisch.'),
            ('De har vært gift siden 2005.', 'Sie sind seit 2005 verheiratet.'), ('Da vi kom til stasjonen, hadde toget gått.', 'Als wir zum Bahnhof kamen, war der Zug abgefahren.'), ('Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.')])
L.dialog('På språkkafé', 'Im Sprachcafé in der Bibliothek.', ('Frivillig', 'Deltaker'), [
    ('A', 'Hvor lenge har du bodd i Norge?', 'Wie lange wohnst du schon in Norwegen?'),
    ('B', 'Jeg har bodd her i to år, siden august 2022.', 'Ich wohne seit zwei Jahren hier, seit August 2022.'),
    ('A', 'Og du snakker allerede så godt! Hvor lenge har du lært norsk?', 'Und du sprichst schon so gut! Wie lange lernst du schon Norwegisch?'),
    ('B', 'I halvannet år. Før jeg kom hit, hadde jeg bare lært litt på nettet.', 'Seit anderthalb Jahren. Bevor ich herkam, hatte ich nur ein bisschen im Internet gelernt.'),
    ('A', 'Jobber du også?', 'Arbeitest du auch?'),
    ('B', 'Ja, jeg har jobbet på et hotell siden mars.', 'Ja, ich arbeite seit März in einem Hotel.')])
L.prep('Jeg har bodd her ___ tre år.', 'Ich wohne seit drei Jahren hier.', ['i', 'siden', 'for'], 'i', 'A2-perf-varighet')
L.prep('Hun har vært syk ___ mandag.', 'Sie ist seit Montag krank.', ['siden', 'i', 'på'], 'siden', 'A2-perf-varighet')
L.prep('Vi har kjent hverandre ___ 2010.', 'Wir kennen uns seit 2010.', ['siden', 'i', 'fra'], 'siden', 'A2-perf-varighet')
L.prep('Jeg har ventet ___ en time.', 'Ich warte seit einer Stunde.', ['i', 'siden', 'om'], 'i', 'A2-perf-varighet')
L.pick('Ich arbeite seit Mai hier.', ['Jeg har jobbet her siden mai.', 'Jeg jobber her siden mai.', 'Jeg har jobbet her i mai.'], 'Jeg har jobbet her siden mai.', rule='A2-perf-varighet')
L.pick('Als wir kamen, hatte der Film schon angefangen.', ['Da vi kom, hadde filmen allerede begynt.', 'Da vi kom, filmen hadde allerede begynt.', 'Da vi kom, har filmen allerede begynt.'],
       'Da vi kom, hadde filmen allerede begynt.', rule='A2-pluskv')
L.mq('Jeg har bodd her i fem år.', 'Hvor lenge har du bodd her?', 'Frage nach der Dauer', rule='A2-perf-varighet')
L.tno('Ich wohne seit drei Jahren in Norwegen.', ['Jeg har bodd i Norge i tre år.', 'Jeg har bodd i Norge i 3 år.'], 'A2-perf-varighet',
      [('jeg bor', 'tense', 'Dauer bis jetzt → Perfekt: har bodd.'), ('siden tre', 'preposition', 'Bei einer Zeitdauer: i tre år.')])
L.tno('Wie lange lernst du schon Norwegisch?', 'Hvor lenge har du lært norsk?', 'A2-perf-varighet', [('lærer du', 'tense', 'Perfekt: har du lært.')])
L.tno('Wir kennen uns seit zehn Jahren.', ['Vi har kjent hverandre i ti år.', 'Vi har kjent hverandre i 10 år.'], 'A2-perf-varighet')
L.tno('Ich hatte vorher nie Schnee gesehen.', 'Jeg hadde aldri sett snø før.', 'A2-pluskv')
L.fix('Jeg jobber her siden to år.', 'Jeg har jobbet her i to år.', 'tense', 'Dauer bis jetzt: Perfekt + i.', 'A2-perf-varighet')
L.fix('Da vi kom, de hadde gått.', 'Da vi kom, hadde de gått.', 'order', 'Nach dem Nebensatz: Verb vor Subjekt.', 'A2-pluskv')
L.tde('De har vært gift siden 2005.', 'Sie sind seit 2005 verheiratet.', 'A2-perf-varighet')
L.listen('Seit wann arbeitet die Person im Hotel?', 'Ja, jeg har jobbet på et hotell siden mars.', ['Seit März', 'Seit zwei Jahren', 'Seit August'], 'Seit März')
L.listen('Wie lange wohnt die Person schon in Norwegen?', 'Jeg har bodd her i to år, siden august 2022.', ['Zwei Jahre', 'Anderthalb Jahre', 'Ein Jahr'], 'Zwei Jahre')
L.dict('Hvor lenge har du lært norsk?', 'Wie lange lernst du schon Norwegisch?')
L.dict('Da vi kom til stasjonen, hadde toget gått.', 'Als wir zum Bahnhof kamen, war der Zug abgefahren.')
L.reading('Fra Polen til Ålesund', [('Kasia kommer fra Gdańsk, men hun har bodd i Ålesund i fire år.', 'Kasia kommt aus Danzig, aber sie wohnt seit vier Jahren in Ålesund.'),
                                    ('Før hun flyttet, hadde hun aldri vært i Norge.', 'Bevor sie umzog, war sie nie in Norwegen gewesen.'),
                                    ('Hun har jobbet på et fiskeforedlingsanlegg siden hun kom.', 'Sie arbeitet seit ihrer Ankunft in einer Fischverarbeitungsfabrik.'),
                                    ('Hun har lært norsk på kveldskurs i tre år, og nå snakker hun ganske godt.', 'Sie lernt seit drei Jahren in Abendkursen Norwegisch, und jetzt spricht sie ziemlich gut.'),
                                    ('Kasia og kjæresten har vært sammen siden 2021.', 'Kasia und ihr Freund sind seit 2021 zusammen.')],
          [('Wie lange wohnt Kasia in Ålesund?', ['Vier Jahre', 'Drei Jahre', 'Seit 2021'], 'Vier Jahre'),
           ('War Kasia vorher schon in Norwegen?', ['Nein, nie', 'Ja, oft', 'Ja, einmal'], 'Nein, nie'),
           ('Wie lange lernt sie Norwegisch?', ['Drei Jahre', 'Vier Jahre', 'Ein Jahr'], 'Drei Jahre')])
L.open('Stelle dich vor: Wie lange wohnst du schon hier, wie lange lernst du Norwegisch, seit wann machst du deine Arbeit oder Ausbildung? (5 Sätze, Perfekt mit i und siden)',
       ['har bodd', 'har lært', 'har jobbet', 'i … år', 'siden'],
       'Jeg heter Lukas. Jeg har bodd i Trondheim i to år. Jeg har lært norsk siden 2022. Jeg har jobbet som ingeniør i fem år, og siden januar har jeg jobbet i et norsk firma. Før jeg kom hit, hadde jeg aldri vært i Skandinavia.',
       ['Perfekt für Dauer bis jetzt.', 'i + Zeitdauer, siden + Zeitpunkt.', 'Optional: hadde + Partizip.'])
L.speak('Jeg har bodd i Norge i to år, og jeg har lært norsk siden jeg kom.', 'Ich wohne seit zwei Jahren in Norwegen und lerne Norwegisch, seit ich gekommen bin.')
L.save()
