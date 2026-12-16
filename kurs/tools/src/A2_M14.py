import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Reflexive Verben ----------------
L = Lesson('A2-M14-L01', 'Reflexive Verben: glede seg, skynde seg',
           ['Reflexive Verben in allen Personen konjugieren', 'Häufige reflexive Verben mit Präposition benutzen', 'Unterschiede zum Deutschen kennen'], 'A2-M13-L03')
L.rule('A2-refleksiv', 'Reflexivpronomen und typische Verben',
       ['Reflexivpronomen: jeg – meg, du – deg, han/hun/den/det – seg, vi – oss, dere – dere, de – seg.',
        'Viele norwegische Verben sind reflexiv wie im Deutschen (vaske seg – sich waschen), manche aber nicht: Im Deutschen «sich freuen auf» = glede seg til; «sich beeilen» = skynde seg; aber «sich erinnern» = huske (nicht reflexiv!), «sich treffen» = møtes.',
        'Wichtige reflexive Verben: glede seg til (sich freuen auf), skynde seg (sich beeilen), kle på seg (sich anziehen), legge seg (ins Bett gehen), sette seg (sich setzen), føle seg (sich fühlen), bestemme seg (sich entscheiden), gifte seg (heiraten), forelske seg i (sich verlieben in), interessere seg for (sich interessieren für).',
        'Stellung: wie ein Pronomen-Objekt, direkt nach dem Verb bzw. Subjekt: Jeg gleder meg. I dag gleder jeg meg. Im Nebensatz: … fordi jeg ikke føler meg bra.'],
       table=(['Person', 'glede seg til'], [['jeg', 'gleder meg'], ['du', 'gleder deg'], ['han / hun', 'gleder seg'], ['vi', 'gleder oss'], ['dere', 'gleder dere'], ['de', 'gleder seg']]),
       ex=[('Jeg gleder meg til ferien.', 'Ich freue mich auf den Urlaub.'), ('Skynd deg, bussen går nå!', 'Beeil dich, der Bus fährt jetzt!'), ('Hun interesserer seg for kunst.', 'Sie interessiert sich für Kunst.')],
       mistakes=[('Jeg gleder seg.', 'Jeg gleder meg.', '1. Person: meg.'), ('Vi gleder seg.', 'Vi gleder oss.', 'vi → oss.'), ('Jeg husker meg.', 'Jeg husker.', '«huske» ist nicht reflexiv.'), ('Jeg gleder meg på ferien.', 'Jeg gleder meg til ferien.', 'glede seg TIL.')])
L.verb('glede seg til', 'sich freuen auf', 'gleder seg til', 'gledet seg til', 'har gledet seg til', 'Barna gleder seg til jul.', 'Die Kinder freuen sich auf Weihnachten.')
L.verb('skynde seg', 'sich beeilen', 'skynder seg', 'skyndte seg', 'har skyndt seg', 'Vi må skynde oss!', 'Wir müssen uns beeilen!')
L.verb('kle på seg', 'sich anziehen', 'kler på seg', 'kledde på seg', 'har kledd på seg', 'Kle på deg, det er kaldt!', 'Zieh dich an, es ist kalt!')
L.verb('sette seg', 'sich setzen', 'setter seg', 'satte seg', 'har satt seg', 'Sett deg, er du snill.', 'Setz dich bitte.')
L.verb('bestemme seg', 'sich entscheiden', 'bestemmer seg', 'bestemte seg', 'har bestemt seg', 'Har du bestemt deg?', 'Hast du dich entschieden?')
L.verb('interessere seg for', 'sich interessieren für', 'interesserer seg for', 'interesserte seg for', 'har interessert seg for', 'Jeg interesserer meg for historie.', 'Ich interessiere mich für Geschichte.')
L.verb('forelske seg i', 'sich verlieben in', 'forelsker seg i', 'forelsket seg i', 'har forelsket seg i', 'Hun forelsket seg i en nordmann.', 'Sie hat sich in einen Norweger verliebt.')
L.verb('kjede seg', 'sich langweilen', 'kjeder seg', 'kjedet seg', 'har kjedet seg', 'Barna kjeder seg.', 'Die Kinder langweilen sich.')
L.verb('huske', 'sich erinnern', 'husker', 'husket', 'har husket', 'Husker du meg?', 'Erinnerst du dich an mich?', note='Nicht reflexiv!')
L.examples([('Vi gleder oss til å se dere!', 'Wir freuen uns darauf, euch zu sehen!'), ('Sett dere, maten er klar.', 'Setzt euch, das Essen ist fertig.'), ('Han forelsket seg i Norge på første tur.', 'Er hat sich auf der ersten Reise in Norwegen verliebt.'),
            ('Jeg kjeder meg aldri på hytta.', 'In der Hütte langweile ich mich nie.'), ('Husker du da vi bodde i Bergen?', 'Erinnerst du dich, als wir in Bergen wohnten?')])
L.dialog('Morgenstress', 'Ein Vater weckt seine Kinder.', ('Pappa', 'Liv'), [
    ('A', 'Liv, du må stå opp og kle på deg!', 'Liv, du musst aufstehen und dich anziehen!'),
    ('B', 'Fem minutter til … Jeg føler meg så trøtt.', 'Noch fünf Minuten … Ich fühle mich so müde.'),
    ('A', 'Du la deg for sent i går. Skynd deg nå, bussen går om tjue minutter.', 'Du bist gestern zu spät ins Bett gegangen. Beeil dich jetzt, der Bus fährt in zwanzig Minuten.'),
    ('B', 'Men vi har bare matte i dag. Jeg kjeder meg alltid i matte.', 'Aber wir haben heute nur Mathe. Ich langweile mich immer in Mathe.'),
    ('A', 'Og i morgen er det tur til Holmenkollen. Gleder du deg ikke?', 'Und morgen ist der Ausflug zum Holmenkollen. Freust du dich nicht?'),
    ('B', 'Jo! Ok, jeg står opp.', 'Doch! Okay, ich stehe auf.')])
for q, a in [('jeg – glede seg', 'gleder meg'), ('vi – skynde seg', 'skynder oss'), ('dere – sette seg (Präsens)', 'setter dere'), ('hun – bestemme seg (Präteritum)', 'bestemte seg'), ('du – kle på seg (Präsens)', 'kler på deg'), ('de – kjede seg', 'kjeder seg')]:
    L.vconj(q, 'Verb + Reflexivpronomen', a, 'A2-refleksiv')
L.cw('Jeg gleder ___ til helga.', 'Ich freue mich aufs Wochenende.', ['meg', 'seg', 'deg'], 'meg', 'A2-refleksiv')
L.cw('Vi må skynde ___!', 'Wir müssen uns beeilen!', ['oss', 'seg', 'dere'], 'oss', 'A2-refleksiv')
L.cw('Hun interesserer seg ___ musikk.', 'Sie interessiert sich für Musik.', ['for', 'på', 'til'], 'for', 'A2-refleksiv')
L.cw('Barna gleder seg ___ jul.', 'Die Kinder freuen sich auf Weihnachten.', ['til', 'på', 'for'], 'til', 'A2-refleksiv')
L.cw('___ du hvor vi parkerte?', 'Erinnerst du dich, wo wir geparkt haben?', ['Husker', 'Husker deg', 'Minnes deg'], 'Husker', 'A2-refleksiv')
L.fix('Vi gleder seg til sommeren.', 'Vi gleder oss til sommeren.', 'form', 'vi → oss.', 'A2-refleksiv')
L.fix('Jeg husker meg godt.', 'Jeg husker godt.', 'extra', '«huske» ist nicht reflexiv.', 'A2-refleksiv')
L.fix('I dag føler meg jeg bedre.', 'I dag føler jeg meg bedre.', 'order', 'Verb – Subjekt – Reflexivpronomen.', 'A2-refleksiv')
L.tno('Ich freue mich auf den Urlaub.', 'Jeg gleder meg til ferien.', 'A2-refleksiv', [('på ferien', 'preposition', 'glede seg TIL.')])
L.tno('Beeil dich!', 'Skynd deg!', 'A2-refleksiv')
L.tno('Setzt euch, das Essen ist fertig.', 'Sett dere, maten er klar.', 'A2-refleksiv')
L.tno('Ich interessiere mich für Geschichte.', 'Jeg interesserer meg for historie.', 'A2-refleksiv')
L.tde('Hun forelsket seg i en nordmann.', 'Sie hat sich in einen Norweger verliebt.', 'A2-refleksiv')
L.listen('Wann fährt der Bus?', 'Skynd deg nå, bussen går om tjue minutter.', ['In zwanzig Minuten', 'In zehn Minuten', 'Jetzt'], 'In zwanzig Minuten')
L.listen('Worauf freut sich Liv?', 'Og i morgen er det tur til Holmenkollen. Gleder du deg ikke?', ['Auf den Ausflug', 'Auf Mathe', 'Aufs Wochenende'], 'Auf den Ausflug')
L.dict('Vi gleder oss til å se dere!', 'Wir freuen uns darauf, euch zu sehen!')
L.dict('Jeg kjeder meg aldri på hytta.', 'In der Hütte langweile ich mich nie.')
L.open('Worauf freust du dich, wofür interessierst du dich, wann langweilst du dich? Schreibe 5 Sätze mit reflexiven Verben.',
       ['glede seg til', 'interessere seg for', 'kjede seg', 'føle seg', 'bestemme seg'],
       'Jeg gleder meg til sommerferien. Jeg interesserer meg for fotografering. Jeg kjeder meg på lange møter. Om vinteren føler jeg meg ofte trøtt. I fjor bestemte jeg meg for å lære norsk.',
       ['Reflexivpronomen passend zur Person.', 'Richtige Präposition.', 'Wortstellung bei Inversion.'])
L.speak('Jeg gleder meg til ferien, men nå må jeg skynde meg.', 'Ich freue mich auf den Urlaub, aber jetzt muss ich mich beeilen.')
L.save()

# ---------------- L02 seg selv, hverandre ----------------
L = Lesson('A2-M14-L02', 'Seg selv und hverandre',
           ['seg selv zur Betonung benutzen', 'hverandre für «einander» einsetzen', 'selv als «selbst» richtig platzieren'], 'A2-M14-L01')
L.rule('A2-selv-hverandre', 'selv und hverandre',
       ['meg selv, deg selv, seg selv … betont: die Person selbst und niemand anders: Han snakker med seg selv. Pass på deg selv!',
        'hverandre = einander, sich gegenseitig: Vi hjelper hverandre. De elsker hverandre. (Nicht «seg» – «De ser seg» bedeutet: jeder sieht sich selbst.)',
        '«selv» nach Substantiv/Pronomen = selbst (ohne Hilfe): Jeg har laget det selv. Hun reparerte sykkelen selv.',
        '«selv» vorne = sogar: Selv barna forsto det. (Sogar die Kinder haben es verstanden.)'],
       table=(['Ausdruck', 'Bedeutung'], [['Han ser på seg selv.', 'Er schaut sich (selbst) an.'], ['De ser på hverandre.', 'Sie schauen einander an.'], ['Jeg gjorde det selv.', 'Ich habe es selbst gemacht.'], ['Selv sjefen kom.', 'Sogar der Chef kam.']]),
       ex=[('Vi har kjent hverandre i ti år.', 'Wir kennen uns seit zehn Jahren.'), ('Ta vare på deg selv!', 'Pass auf dich auf!'), ('Hun bakte kaka selv.', 'Sie hat den Kuchen selbst gebacken.')],
       mistakes=[('Vi hjelper oss.', 'Vi hjelper hverandre.', 'Gegenseitig → hverandre.'), ('Jeg har selv laget det. (= ohne Hilfe)', 'Jeg har laget det selv.', 'selv ans Ende.')])
L.word('selv', 'selbst; sogar', 'pronoun', 'Jeg har malt rommet selv.', 'Ich habe das Zimmer selbst gestrichen.')
L.word('hverandre', 'einander, sich gegenseitig', 'pronoun', 'De ringer hverandre hver dag.', 'Sie rufen einander jeden Tag an.')
L.verb('ta vare på', 'auf etwas aufpassen, pflegen', 'tar vare på', 'tok vare på', 'har tatt vare på', 'Ta vare på deg selv!', 'Pass auf dich auf!')
L.verb('male', 'malen, streichen', 'maler', 'malte', 'har malt', 'Vi malte huset selv.', 'Wir haben das Haus selbst gestrichen.')
L.verb('stole på', 'vertrauen', 'stoler på', 'stolte på', 'har stolt på', 'Vi stoler på hverandre.', 'Wir vertrauen einander.')
L.verb('krangle', 'streiten', 'krangler', 'kranglet', 'har kranglet', 'Søsknene krangler hele tida.', 'Die Geschwister streiten sich ständig.')
L.verb('klemme', 'umarmen', 'klemmer', 'klemte', 'har klemt', 'De klemte hverandre lenge.', 'Sie umarmten sich lange.')
L.noun('søsken', 'n', 'Geschwister', 'søskenet', 'søsken', 'søsknene', 'Har du søsken?', 'Hast du Geschwister?')
L.noun('selvtillit', 'm', 'Selbstvertrauen', 'selvtilliten', 'selvtillit', 'selvtilliten', 'Hun har god selvtillit.', 'Sie hat ein gutes Selbstvertrauen.')
L.examples([('Søsknene krangler, men de er glade i hverandre.', 'Die Geschwister streiten, aber sie haben sich gern.'), ('Jeg har pusset opp badet selv.', 'Ich habe das Bad selbst renoviert.'),
            ('Selv bestemor bruker smarttelefon nå.', 'Sogar Oma benutzt jetzt ein Smartphone.'), ('Han liker å snakke om seg selv.', 'Er redet gern über sich selbst.'), ('Vi så hverandre for første gang i 2010.', 'Wir haben uns 2010 zum ersten Mal gesehen.')])
L.dialog('Gammel kjærlighet', 'Eine Enkelin fragt ihre Großeltern.', ('Barnebarn', 'Bestemor'), [
    ('A', 'Hvor traff dere hverandre, bestemor?', 'Wo habt ihr euch kennengelernt, Oma?'),
    ('B', 'På en dans i 1965. Vi så på hverandre, og da var det gjort.', 'Auf einem Tanz 1965. Wir schauten einander an, und dann war es passiert.'),
    ('A', 'Har dere aldri kranglet?', 'Habt ihr euch nie gestritten?'),
    ('B', 'Jo da, men vi har alltid stolt på hverandre.', 'Doch, aber wir haben einander immer vertraut.'),
    ('A', 'Og bestefar bygde huset selv?', 'Und Opa hat das Haus selbst gebaut?'),
    ('B', 'Ja, med egne hender. Selv taket la han selv.', 'Ja, mit eigenen Händen. Sogar das Dach hat er selbst gedeckt.')])
L.cw('Vi hjelper ___.', 'Wir helfen einander.', ['hverandre', 'oss selv', 'seg'], 'hverandre', 'A2-selv-hverandre')
L.cw('Ta vare på deg ___!', 'Pass auf dich auf!', ['selv', 'hverandre', 'sin'], 'selv', 'A2-selv-hverandre')
L.cw('Hun bakte kaka ___.', 'Sie hat den Kuchen selbst gebacken.', ['selv', 'seg', 'hverandre'], 'selv', 'A2-selv-hverandre')
L.cw('___ barna forsto det.', 'Sogar die Kinder haben es verstanden.', ['Selv', 'Hverandre', 'Seg'], 'Selv', 'A2-selv-hverandre')
L.pick('Sie lieben sich (gegenseitig).', ['De elsker hverandre.', 'De elsker seg.', 'De elsker seg selv.'], 'De elsker hverandre.', rule='A2-selv-hverandre')
L.fix('Vi har kjent oss i ti år.', 'Vi har kjent hverandre i ti år.', 'word', 'Gegenseitig → hverandre.', 'A2-selv-hverandre')
L.fix('Jeg har selv malt rommet (= ohne Hilfe).', 'Jeg har malt rommet selv.', 'order', '«selbst» (ohne Hilfe) ans Ende.', 'A2-selv-hverandre')
L.tno('Wir kennen uns seit zehn Jahren.', 'Vi har kjent hverandre i ti år.', 'A2-selv-hverandre')
L.tno('Ich habe das Bad selbst renoviert.', 'Jeg har pusset opp badet selv.', 'A2-selv-hverandre')
L.tno('Er redet gern über sich selbst.', 'Han liker å snakke om seg selv.', 'A2-selv-hverandre')
L.tno('Sogar Oma benutzt ein Smartphone.', 'Selv bestemor bruker smarttelefon.', 'A2-selv-hverandre')
L.tde('Søsknene krangler, men de er glade i hverandre.', ['Die Geschwister streiten, aber sie haben sich gern.', 'Die Geschwister streiten sich, aber sie mögen einander.'], 'A2-selv-hverandre')
L.listen('Wann haben sich die Großeltern kennengelernt?', 'På en dans i 1965.', ['1965', '1956', '1975'], '1965')
L.listen('Wer hat das Haus gebaut?', 'Ja, med egne hender. Selv taket la han selv.', ['Opa selbst', 'Eine Firma', 'Oma'], 'Opa selbst')
L.dict('Vi så hverandre for første gang i 2010.', 'Wir haben uns 2010 zum ersten Mal gesehen.')
L.dict('Ta vare på deg selv!', 'Pass auf dich auf!')
L.open('Beschreibe eine Freundschaft oder Beziehung in 5 Sätzen mit hverandre, selv und seg selv.',
       ['hverandre', 'selv', 'seg selv', 'stole på', 'hjelpe'],
       'Mari og jeg har kjent hverandre siden skolen. Vi ringer hverandre hver uke. Vi stoler på hverandre. Hun er flink til å ta vare på seg selv. Til bursdagen min laget hun en kake selv.',
       ['hverandre für Gegenseitigkeit.', 'selv am Ende für «ohne Hilfe».'])
L.speak('Vi så på hverandre, og da var det gjort.', 'Wir schauten einander an, und dann war es passiert.')
L.save()

# ---------------- L03 s-Verben ----------------
L = Lesson('A2-M14-L03', 'Møtes, ses, trives: Verben auf -s',
           ['Verben auf -s (s-Verben) erkennen und benutzen', 'Gegenseitigkeit mit -s ausdrücken (vi møtes, vi ses)', 'Feste s-Verben wie synes, trives, finnes kennen'], 'A2-M14-L02')
L.rule('A2-s-verb', 'Verben auf -s',
       ['Einige Verben enden immer auf -s. Im Präsens fällt das -r weg: å trives → jeg trives, å synes → jeg synes, å finnes → det finnes.',
        'Gegenseitig: møtes (sich treffen), ses (sich sehen), snakkes (miteinander sprechen): Vi møtes klokka åtte. Vi ses! Vi snakkes! (ses und snakkes benutzt man fast nur im Präsens.)',
        'Feste s-Verben ohne Passivbedeutung: synes (finden), trives (sich wohlfühlen), finnes (es gibt), lykkes (gelingen), minnes (sich erinnern), skjemmes (sich schämen).',
        'Präteritum: møttes, trivdes, syntes, fantes, lyktes. Perfekt: har møttes, har trivdes, har syntes.'],
       table=(['Infinitiv', 'Präsens', 'Präteritum', 'Perfekt'], [['møtes', 'møtes', 'møttes', 'har møttes'], ['trives', 'trives', 'trivdes', 'har trivdes'], ['synes', 'synes', 'syntes', 'har syntes'],
                                                               ['finnes', 'finnes', 'fantes', 'har funnes'], ['lykkes', 'lykkes', 'lyktes', 'har lyktes']]),
       ex=[('Vi møtes foran kinoen.', 'Wir treffen uns vor dem Kino.'), ('Trives du i Norge?', 'Fühlst du dich in Norwegen wohl?'), ('Det finnes mange elger i skogen.', 'Es gibt viele Elche im Wald.')],
       mistakes=[('Jeg trivser.', 'Jeg trives.', 's-Verb: kein -r.'), ('Vi møter oss klokka åtte.', 'Vi møtes klokka åtte.', 'Sich treffen → møtes.')])
L.verb('møtes', 'sich treffen', 'møtes', 'møttes', 'har møttes', 'Vi møtes på kafeen klokka to.', 'Wir treffen uns um zwei im Café.')
L.phrase('vi ses', 'wir sehen uns, bis dann', 'Vi ses i morgen!', 'Wir sehen uns morgen!')
L.verb('trives', 'sich wohlfühlen', 'trives', 'trivdes', 'har trivdes', 'Jeg trives godt i Bergen.', 'Ich fühle mich in Bergen wohl.')
L.verb('finnes', 'es gibt, existieren', 'finnes', 'fantes', 'har funnes', 'Det finnes ingen enkel løsning.', 'Es gibt keine einfache Lösung.')
L.verb('lykkes', 'gelingen, Erfolg haben', 'lykkes', 'lyktes', 'har lyktes', 'Hun lyktes med prosjektet.', 'Ihr ist das Projekt gelungen.')
L.phrase('snakkes', 'bis dann (wir sprechen uns)', 'Ha det, vi snakkes!', 'Tschüss, bis dann!', note='Fast nur als Gruß.')
L.noun('løsning', 'm', 'Lösung', 'løsningen', 'løsninger', 'løsningene', 'Finnes det en løsning?', 'Gibt es eine Lösung?')
L.noun('elg', 'm', 'Elch', 'elgen', 'elger', 'elgene', 'Det finnes mange elger i Norge.', 'In Norwegen gibt es viele Elche.')
L.noun('kino', 'm', 'Kino', 'kinoen', 'kinoer', 'kinoene', 'Vi møtes foran kinoen.', 'Wir treffen uns vor dem Kino.')
L.examples([('Hvor skal vi møtes?', 'Wo sollen wir uns treffen?'), ('Jeg trivdes ikke i den gamle jobben.', 'In der alten Stelle habe ich mich nicht wohlgefühlt.'),
            ('Det fantes ingen butikk i bygda.', 'Es gab keinen Laden im Dorf.'), ('Hva synes du om filmen?', 'Was hältst du von dem Film?'), ('Ha det, vi snakkes!', 'Tschüss, bis bald!')])
L.dialog('Avtale', 'Zwei Freunde verabreden sich per Telefon.', ('Henrik', 'Sofie'), [
    ('A', 'Skal vi møtes i byen på lørdag?', 'Sollen wir uns am Samstag in der Stadt treffen?'),
    ('B', 'Gjerne! Hvor skal vi møtes?', 'Gern! Wo treffen wir uns?'),
    ('A', 'Foran kinoen klokka seks? Det finnes en ny tapasbar rett ved siden av.', 'Vor dem Kino um sechs? Gleich daneben gibt es eine neue Tapasbar.'),
    ('B', 'Supert. Forresten, trives du i den nye jobben?', 'Super. Übrigens, fühlst du dich in der neuen Stelle wohl?'),
    ('A', 'Ja, veldig. Jeg synes kollegaene er fantastiske.', 'Ja, sehr. Ich finde die Kollegen fantastisch.'),
    ('B', 'Så bra! Vi ses på lørdag. Snakkes!', 'Wie schön! Wir sehen uns am Samstag. Bis dann!')])
L.cw('Vi ___ foran kinoen klokka seks.', 'Wir treffen uns um sechs vor dem Kino.', ['møtes', 'møter', 'møter oss'], 'møtes', 'A2-s-verb')
L.cw('Jeg ___ godt i Norge.', 'Ich fühle mich in Norwegen wohl.', ['trives', 'triver', 'trives meg'], 'trives', 'A2-s-verb')
L.cw('Det ___ mange elger i skogen.', 'Es gibt viele Elche im Wald.', ['finnes', 'finner', 'fins seg'], 'finnes', 'A2-s-verb')
L.cw('Hva ___ du om boka?', 'Was hältst du von dem Buch?', ['synes', 'syner', 'synest'], 'synes', 'A2-s-verb')
L.cw('Vi ___ første gang i 2015.', 'Wir haben uns 2015 zum ersten Mal getroffen.', ['møttes', 'møtes', 'møtte'], 'møttes', 'A2-s-verb')
L.cw('Jeg ___ ikke i den gamle jobben.', 'In der alten Stelle habe ich mich nicht wohlgefühlt.', ['trivdes', 'trives', 'trivet'], 'trivdes', 'A2-s-verb')
L.vconj('å trives → Präteritum', 'Präteritum', 'trivdes', 'A2-s-verb')
L.vconj('å finnes → Präteritum', 'Präteritum', 'fantes', 'A2-s-verb')
L.vconj('å lykkes → Präteritum', 'Präteritum', 'lyktes', 'A2-s-verb')
L.fix('Jeg trivser ikke her.', 'Jeg trives ikke her.', 'form', 's-Verb: trives.', 'A2-s-verb')
L.fix('Vi møter oss i morgen.', 'Vi møtes i morgen.', 'form', 'sich treffen → møtes.', 'A2-s-verb')
L.tno('Wo sollen wir uns treffen?', 'Hvor skal vi møtes?', 'A2-s-verb')
L.tno('Fühlst du dich in Norwegen wohl?', 'Trives du i Norge?', 'A2-s-verb')
L.tno('Es gab keinen Laden im Dorf.', ['Det fantes ingen butikk i bygda.', 'Det fantes ingen butikk i landsbyen.'], 'A2-s-verb')
L.tno('Wir sehen uns morgen!', 'Vi ses i morgen!', 'A2-s-verb')
L.tde('Hun lyktes med prosjektet.', ['Ihr ist das Projekt gelungen.', 'Sie hatte Erfolg mit dem Projekt.'], 'A2-s-verb')
L.listen('Wo treffen sich die beiden?', 'Foran kinoen klokka seks?', ['Vor dem Kino', 'In der Tapasbar', 'Am Bahnhof'], 'Vor dem Kino')
L.listen('Was hält Henrik von seinen Kollegen?', 'Jeg synes kollegaene er fantastiske.', ['Sie sind fantastisch.', 'Sie sind langweilig.', 'Er kennt sie nicht.'], 'Sie sind fantastisch.')
L.dict('Hvor skal vi møtes?', 'Wo sollen wir uns treffen?')
L.dict('Det finnes mange elger i skogen.', 'Es gibt viele Elche im Wald.')
L.message('Verabrede dich mit einer Freundin für das Wochenende. Schreibe, wo und wann ihr euch trefft und was es dort gibt. Benutze møtes, finnes, synes und ses.',
          ['møtes', 'det finnes', 'jeg synes', 'vi ses', 'snakkes'],
          'Hei Maja! Skal vi møtes på søndag? Det finnes en fin kafé ved Akerselva. Jeg synes kakene der er de beste i byen. Vi kan møtes der klokka tolv. Vi ses! Snakkes, Nora',
          ['s-Verben ohne -r im Präsens.', 'Ort und Zeit klar.'], minWords=30)
L.speak('Skal vi møtes foran kinoen klokka seks? Vi ses!', 'Sollen wir uns um sechs vor dem Kino treffen? Bis dann!')
L.save()
