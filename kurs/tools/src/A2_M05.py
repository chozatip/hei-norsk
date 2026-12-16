import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 skal und kommer til å ----------------
L = Lesson('A2-M05-L01', 'Skal oder kommer til å?',
           ['Pläne mit skal + Infinitiv ausdrücken', 'Vorhersagen mit kommer til å + Infinitiv machen', 'Den Unterschied zwischen Absicht und Vermutung erkennen'], 'A2-M04-L03')
L.rule('A2-futur', 'Zwei Futurformen',
       ['skal + Infinitiv: ein Plan, eine Absicht, eine Verabredung. Der Sprecher entscheidet selbst: Jeg skal reise til Bergen i morgen. Vi skal gifte oss i juni.',
        'kommer til å + Infinitiv: eine Vorhersage, etwas, das (wahrscheinlich) passieren wird, ohne dass jemand es plant: Det kommer til å regne. Du kommer til å like filmen.',
        'Nach «skal» steht der Infinitiv ohne «å», nach «kommer til» mit «å».',
        'Vergleiche: Jeg skal bli lærer (mein Plan) – Hun kommer til å bli en god lærer (meine Vermutung).'],
       table=(['Form', 'Bedeutung', 'Beispiel'], [['skal + Inf.', 'Plan, Absicht', 'Vi skal flytte i august.'], ['kommer til å + Inf.', 'Vorhersage', 'Det kommer til å bli kaldt.']]),
       ex=[('Hva skal du gjøre i helga?', 'Was machst du am Wochenende?'), ('Dette kommer til å ta lang tid.', 'Das wird lange dauern.'), ('Jeg skal begynne på et kurs.', 'Ich fange einen Kurs an.')],
       mistakes=[('Jeg skal å reise.', 'Jeg skal reise.', 'Nach «skal» kein «å».'), ('Det kommer til regne.', 'Det kommer til å regne.', '«kommer til å» + Infinitiv.')])
L.verb('gifte seg', 'heiraten', 'gifter seg', 'giftet seg', 'har giftet seg', 'De skal gifte seg i juni.', 'Sie heiraten im Juni.')
L.verb('ta', 'nehmen; dauern (ta tid)', 'tar', 'tok', 'har tatt', 'Det tar en time.', 'Das dauert eine Stunde.')
L.verb('vare', 'dauern', 'varer', 'varte', 'har vart', 'Kurset varer i ti uker.', 'Der Kurs dauert zehn Wochen.')
L.verb('gå bra', 'gut gehen, klappen', 'går bra', 'gikk bra', 'har gått bra', 'Det kommer til å gå bra.', 'Das wird schon gut gehen.')
L.verb('vinne', 'gewinnen', 'vinner', 'vant', 'har vunnet', 'Norge kommer til å vinne.', 'Norwegen wird gewinnen.')
L.word('sikkert', 'sicher, bestimmt', 'adverb', 'Du kommer sikkert til å like det.', 'Es wird dir bestimmt gefallen.')
L.word('kanskje', 'vielleicht', 'adverb', 'Kanskje kommer det snø.', 'Vielleicht kommt Schnee.')
L.word('neste', 'nächste(r)', 'adjective', 'Neste uke skal jeg til Oslo.', 'Nächste Woche fahre ich nach Oslo.')
L.noun('framtid', 'f', 'Zukunft', 'framtida', 'framtider', 'framtidene', 'Hva tror du om framtida?', 'Was denkst du über die Zukunft?', drill=False)
L.noun('eksamen', 'm', 'Prüfung, Examen', 'eksamenen', 'eksamener', 'eksamenene', 'Jeg skal ta eksamen i mai.', 'Ich mache im Mai die Prüfung.')
L.examples([('Neste år skal jeg ta norskprøven.', 'Nächstes Jahr mache ich die Norwegischprüfung.'), ('Du kommer til å klare det!', 'Du wirst es schaffen!'),
            ('Det kommer til å bli mye snø i år.', 'Dieses Jahr wird es viel Schnee geben.'), ('Hva skal dere gjøre i påsken?', 'Was macht ihr an Ostern?'), ('Møtet kommer til å vare lenge.', 'Die Besprechung wird lange dauern.')])
L.dialog('Før eksamen', 'Zwei Kursteilnehmer kurz vor der Prüfung.', ('Ali', 'Nora'), [
    ('A', 'Når skal du ta eksamen?', 'Wann machst du die Prüfung?'),
    ('B', 'På fredag. Jeg er så nervøs!', 'Am Freitag. Ich bin so nervös!'),
    ('A', 'Det kommer til å gå bra. Du har jobbet så mye.', 'Das wird gut gehen. Du hast so viel gearbeitet.'),
    ('B', 'Håper det. Hva skal du gjøre etter kurset?', 'Hoffentlich. Was machst du nach dem Kurs?'),
    ('A', 'Jeg skal søke jobb som sykepleier.', 'Ich bewerbe mich als Krankenpfleger.'),
    ('B', 'Du kommer sikkert til å få jobb fort!', 'Du wirst bestimmt schnell eine Stelle finden!')])
L.cw('I morgen ___ jeg besøke mormor.', 'Morgen besuche ich Oma.', ['skal', 'kommer til å'], 'skal', 'A2-futur', 'Eigener Plan → skal.')
L.cw('Se på skyene! Det ___ regne.', 'Schau die Wolken an! Es wird regnen.', ['kommer til å', 'skal'], 'kommer til å', 'A2-futur', 'Vorhersage → kommer til å.')
L.cw('Vi ___ gifte oss neste sommer.', 'Wir heiraten nächsten Sommer.', ['skal', 'kommer til å'], 'skal', 'A2-futur')
L.cw('Du ___ like denne boka.', 'Dieses Buch wird dir gefallen.', ['kommer til å', 'skal'], 'kommer til å', 'A2-futur')
L.cw('Jeg skal ___ et nytt kurs.', 'Ich fange einen neuen Kurs an.', ['begynne på', 'å begynne på', 'begynner på'], 'begynne på', 'A2-futur')
L.gap('Det kommer til ___ bli kaldt i natt.', 'Heute Nacht wird es kalt.', 'å', 'A2-futur')
L.fix('Jeg skal å ringe deg i kveld.', 'Jeg skal ringe deg i kveld.', 'form', 'Nach «skal» kein «å».', 'A2-futur')
L.fix('Det kommer til ta lang tid.', 'Det kommer til å ta lang tid.', 'form', '«kommer til å» + Infinitiv.', 'A2-futur')
L.tno('Was machst du am Wochenende?', ['Hva skal du gjøre i helga?', 'Hva skal du gjøre i helgen?'], 'A2-futur')
L.tno('Du wirst es schaffen!', ['Du kommer til å klare det!', 'Du kommer til å greie det!'], 'A2-futur')
L.tno('Es wird viel Schnee geben.', ['Det kommer til å bli mye snø.', 'Det kommer til å komme mye snø.'], 'A2-futur')
L.tno('Nächste Woche fahre ich nach Oslo.', ['Neste uke skal jeg til Oslo.', 'Neste uke skal jeg reise til Oslo.', 'Jeg skal til Oslo neste uke.'], 'A2-futur')
L.tde('Møtet kommer til å vare lenge.', ['Die Besprechung wird lange dauern.', 'Das Treffen wird lange dauern.'], 'A2-futur')
L.tense('Jeg søker jobb.', 'Plan mit skal', 'Jeg skal søke jobb.', 'A2-futur')
L.mq('Jeg skal ta eksamen på fredag.', 'Når skal du ta eksamen?', 'Frage nach dem Zeitpunkt', rule='A2-futur')
L.listen('Was hat Ali nach dem Kurs vor?', 'Jeg skal søke jobb som sykepleier.', ['Sich als Krankenpfleger bewerben', 'Eine Prüfung machen', 'Verreisen'], 'Sich als Krankenpfleger bewerben')
L.cont('Hva skal du gjøre i sommer?', 'Was machst du im Sommer?', ['Jeg skal reise til Hellas.', 'Jeg kommer til reise til Hellas.', 'Jeg skal å reise til Hellas.'], 'Jeg skal reise til Hellas.', rule='A2-futur')
L.dict('Du kommer til å klare det!', 'Du wirst es schaffen!')
L.dict('Neste år skal jeg ta norskprøven.', 'Nächstes Jahr mache ich die Norwegischprüfung.')
L.open('Schreibe 3 Pläne (skal) für das nächste Jahr und 2 Vorhersagen (kommer til å) über das Wetter oder dein Leben.',
       ['skal', 'kommer til å', 'neste år', 'sikkert', 'kanskje'],
       'Neste år skal jeg ta norskprøven. Jeg skal også flytte til en større leilighet. I sommer skal vi reise til Portugal. Det kommer sikkert til å bli varmt der. Jeg tror norsken min kommer til å bli mye bedre.',
       ['skal ohne å, kommer til å mit å.', 'Plan vs. Vorhersage richtig.', 'V2 nach Zeitangaben.'])
L.speak('Det kommer til å gå bra. Du har jobbet så mye.', 'Das wird gut gehen. Du hast so viel gearbeitet.')
L.save()

# ---------------- L02 Präsens als Futur, om, har tenkt å ----------------
L = Lesson('A2-M05-L02', 'Om to uker: Präsens für die Zukunft',
           ['Das Präsens mit Zeitangabe für die Zukunft benutzen', 'om, til og neste für Zukunftsangaben einsetzen', 'Absichten mit har tenkt å und vil ausdrücken'], 'A2-M05-L01')
L.rule('A2-futur-presens', 'Präsens + Zeitangabe',
       ['Wie im Deutschen kann das Präsens Zukunft ausdrücken, wenn eine Zeitangabe dabei ist: Jeg reiser i morgen. Toget går klokka sju.',
        'Fahrpläne und feste Termine stehen fast immer im Präsens: Flyet lander 14.30. Butikken åpner klokka ti.',
        '«om» + Zeitraum = in (Zukunft): om to uker (in zwei Wochen), om en time, om et år. Nicht verwechseln mit «for … siden» (vor).',
        '«til» + Tag/Fest = nächste(n): til sommeren, til jul, til helga.'],
       table=(['Ausdruck', 'Bedeutung'], [['om to dager', 'in zwei Tagen'], ['for to dager siden', 'vor zwei Tagen'], ['i morgen tidlig', 'morgen früh'], ['til sommeren', 'im kommenden Sommer'], ['neste fredag', 'nächsten Freitag']]),
       ex=[('Vi flytter om tre måneder.', 'Wir ziehen in drei Monaten um.'), ('Bussen går om fem minutter.', 'Der Bus fährt in fünf Minuten.'), ('Til sommeren reiser vi til Island.', 'Im Sommer fahren wir nach Island.')],
       mistakes=[('Jeg kommer i to timer.', 'Jeg kommer om to timer.', 'Zukunft «in»: om.'), ('Bussen går i fem minutter.', 'Bussen går om fem minutter.', '«om» für einen Zeitpunkt in der Zukunft.')])
L.rule('A2-har-tenkt', 'har tenkt å, vil, planlegger å',
       ['har tenkt å + Infinitiv = haben vor, planen: Jeg har tenkt å kjøpe bil.',
        'vil + Infinitiv = wollen (Wunsch): Jeg vil lære å seile.',
        'planlegger å + Infinitiv = planen: Vi planlegger å bygge hus.',
        'Frage: Hva har du tenkt å gjøre? (Was hast du vor?)'],
       ex=[('Hva har du tenkt å gjøre i ferien?', 'Was hast du in den Ferien vor?'), ('Jeg har tenkt å slutte å røyke.', 'Ich habe vor, mit dem Rauchen aufzuhören.')],
       mistakes=[('Jeg har tenkt kjøpe bil.', 'Jeg har tenkt å kjøpe bil.', '«har tenkt å» + Infinitiv.')])
L.verb('lande', 'landen', 'lander', 'landet', 'har landet', 'Flyet lander klokka tre.', 'Das Flugzeug landet um drei.')
L.verb('planlegge', 'planen', 'planlegger', 'planla', 'har planlagt', 'Vi planlegger en tur.', 'Wir planen einen Ausflug.')
L.verb('tenke', 'denken', 'tenker', 'tenkte', 'har tenkt', 'Hva har du tenkt å gjøre?', 'Was hast du vor?')
L.verb('seile', 'segeln', 'seiler', 'seilte', 'har seilt', 'Jeg vil lære å seile.', 'Ich will segeln lernen.')
L.verb('gå av', 'aussteigen; abfahren', 'går av', 'gikk av', 'har gått av', 'Toget går av klokka åtte.', 'Der Zug fährt um acht ab.')
L.word('om', 'in (zeitlich, Zukunft)', 'preposition', 'Vi ses om en uke.', 'Wir sehen uns in einer Woche.')
L.word('i morgen tidlig', 'morgen früh', 'adverb', 'Jeg drar i morgen tidlig.', 'Ich fahre morgen früh.')
L.word('snart', 'bald', 'adverb', 'Vi ses snart!', 'Bis bald!')
L.noun('rutetabell', 'm', 'Fahrplan', 'rutetabellen', 'rutetabeller', 'rutetabellene', 'Se på rutetabellen.', 'Schau auf den Fahrplan.')
L.noun('avgang', 'm', 'Abfahrt, Abflug', 'avgangen', 'avganger', 'avgangene', 'Neste avgang er 15.20.', 'Die nächste Abfahrt ist um 15.20.')
L.examples([('Neste buss går om ti minutter.', 'Der nächste Bus fährt in zehn Minuten.'), ('Vi ses om en uke!', 'Wir sehen uns in einer Woche!'), ('Hun begynner i ny jobb neste mandag.', 'Sie fängt nächsten Montag in einer neuen Stelle an.'),
            ('Jeg har tenkt å ta lappen i år.', 'Ich habe vor, dieses Jahr den Führerschein zu machen.'), ('Til jul reiser vi hjem til Tyskland.', 'Zu Weihnachten fahren wir nach Hause nach Deutschland.')])
L.dialog('På stasjonen', 'Eine Reisende fragt am Schalter nach dem Zug.', ('Reisende', 'Ansatt'), [
    ('A', 'Unnskyld, når går neste tog til Lillehammer?', 'Entschuldigung, wann fährt der nächste Zug nach Lillehammer?'),
    ('B', 'Det går om tjue minutter, klokka 14.05.', 'Er fährt in zwanzig Minuten, um 14.05.'),
    ('A', 'Og når er det framme?', 'Und wann kommt er an?'),
    ('B', 'Det er framme 16.15. Skal du tilbake i dag?', 'Er kommt um 16.15 an. Fährst du heute zurück?'),
    ('A', 'Nei, jeg har tenkt å bli der til søndag.', 'Nein, ich habe vor, bis Sonntag dort zu bleiben.'),
    ('B', 'Da vil du ha en enkeltbillett. Det blir 520 kroner.', 'Dann möchtest du eine einfache Fahrkarte. Das macht 520 Kronen.')])
L.prep('Bussen går ___ fem minutter.', 'Der Bus fährt in fünf Minuten.', ['om', 'i', 'for'], 'om', 'A2-futur-presens')
L.prep('Jeg kom ___ to dager siden.', 'Ich bin vor zwei Tagen gekommen.', ['for', 'om', 'i'], 'for', 'A2-futur-presens')
L.prep('Vi ses ___ en uke!', 'Wir sehen uns in einer Woche!', ['om', 'på', 'i'], 'om', 'A2-futur-presens')
L.prep('___ jul reiser vi hjem.', 'Zu Weihnachten fahren wir nach Hause.', ['Til', 'Om', 'For'], 'Til', 'A2-futur-presens')
L.cw('Jeg har tenkt ___ kjøpe ny sykkel.', 'Ich habe vor, ein neues Fahrrad zu kaufen.', ['å', '–', 'til'], 'å', 'A2-har-tenkt')
L.pick('Der Film beginnt um acht.', ['Filmen begynner klokka åtte.', 'Filmen kommer til å begynne klokka åtte.', 'Filmen skal begynne klokka åtte.'], 'Filmen begynner klokka åtte.', rule='A2-futur-presens', expl='Fester Termin → Präsens.')
L.fix('Vi flytter i tre måneder (= in drei Monaten).', 'Vi flytter om tre måneder.', 'preposition', 'Zukunft «in» = om.', 'A2-futur-presens')
L.fix('Hva har du tenkt gjøre?', 'Hva har du tenkt å gjøre?', 'form', '«har tenkt å» + Infinitiv.', 'A2-har-tenkt')
L.tno('Der Bus fährt in zehn Minuten.', ['Bussen går om ti minutter.', 'Bussen går om 10 minutter.'], 'A2-futur-presens', [('i ti', 'preposition', 'Zukunft: om ti minutter.')])
L.tno('Was hast du in den Ferien vor?', 'Hva har du tenkt å gjøre i ferien?', 'A2-har-tenkt')
L.tno('Ich fahre morgen früh.', ['Jeg drar i morgen tidlig.', 'Jeg reiser i morgen tidlig.'], 'A2-futur-presens')
L.tno('Wir sehen uns bald!', 'Vi ses snart!', 'A2-futur-presens')
L.tde('Hun begynner i ny jobb neste mandag.', ['Sie fängt nächsten Montag in einer neuen Stelle an.', 'Sie beginnt nächsten Montag eine neue Arbeit.', 'Sie fängt nächsten Montag eine neue Stelle an.'], 'A2-futur-presens')
L.listen('Wann fährt der Zug?', 'Det går om tjue minutter, klokka 14.05.', ['In zwanzig Minuten', 'In zwei Minuten', 'Um 16.15'], 'In zwanzig Minuten')
L.listen('Bis wann bleibt die Reisende?', 'Nei, jeg har tenkt å bli der til søndag.', ['Bis Sonntag', 'Bis Samstag', 'Nur heute'], 'Bis Sonntag')
L.dict('Vi ses om en uke!', 'Wir sehen uns in einer Woche!')
L.dict('Jeg har tenkt å ta lappen i år.', 'Ich habe vor, dieses Jahr den Führerschein zu machen.')
L.dbuild('Schreibe einen Dialog am Bahnhof oder Flughafen (6 Zeilen): Frage nach Abfahrt und Ankunft und sage, was du vorhast.',
         ['Når går …?', 'om … minutter', 'er framme', 'har tenkt å'],
         'A: Unnskyld, når går neste fly til Tromsø?\nB: Det går om en time, klokka 12.40.\nA: Når lander det?\nB: Det lander 14.30.\nA: Takk. Jeg har tenkt å se nordlyset der.\nB: God tur!',
         ['Präsens für Fahrpläne.', 'om + Zeitraum.', 'har tenkt å + Infinitiv.'])
L.speak('Når går neste tog til Lillehammer?', 'Wann fährt der nächste Zug nach Lillehammer?')
L.save()

# ---------------- L03 Wettervorhersage und Pläne ----------------
L = Lesson('A2-M05-L03', 'Det blir sol: Wetter und Pläne fürs Wochenende',
           ['«blir» als Zukunft von «er» benutzen', 'Eine Wettervorhersage verstehen', 'Pläne mit hvis-Bedingung absprechen'], 'A2-M05-L02')
L.rule('A2-blir-futur', 'blir = wird sein',
       ['Für die Zukunft von «er» benutzt man oft «blir»: Det blir sol i morgen. Det blir fest på lørdag. Hvor mye blir det? (Was macht das?)',
        'Vorhersage: Det blir/kommer til å bli kaldt.',
        '«hvis» (wenn, falls) + Präsens für Bedingungen in der Zukunft: Hvis det blir fint vær, går vi på tur. Nach dem Nebensatz folgt Inversion (Verb zuerst).'],
       ex=[('Det blir regn i hele Sør-Norge.', 'In ganz Südnorwegen gibt es Regen.'), ('Hvis det regner, blir vi hjemme.', 'Wenn es regnet, bleiben wir zu Hause.'), ('Det blir 250 kroner.', 'Das macht 250 Kronen.')],
       mistakes=[('Hvis det regner, vi blir hjemme.', 'Hvis det regner, blir vi hjemme.', 'Nach dem hvis-Satz kommt das Verb.'), ('Hvis det skal regne …', 'Hvis det regner …', 'Nach hvis meist Präsens.')])
L.mass('regn', 'n', 'Regen', 'Det blir regn i morgen.', 'Morgen gibt es Regen.')
L.mass('sol', 'f', 'Sonne', 'Det blir sol og varmt.', 'Es wird sonnig und warm.')
L.mass('vind', 'm', 'Wind', 'Det blir sterk vind på kysten.', 'An der Küste gibt es starken Wind.')
L.noun('sky', 'm', 'Wolke', 'skyen', 'skyer', 'skyene', 'Det kommer mørke skyer.', 'Es kommen dunkle Wolken.')
L.noun('værmelding', 'm', 'Wetterbericht', 'værmeldingen', 'værmeldinger', 'værmeldingene', 'Har du sett værmeldingen?', 'Hast du den Wetterbericht gesehen?')
L.noun('grad', 'm', 'Grad', 'graden', 'grader', 'gradene', 'Det blir tjue grader.', 'Es werden zwanzig Grad.')
L.adj('overskyet', 'bewölkt', 'overskyet', 'overskyede', 'I morgen blir det overskyet.', 'Morgen wird es bewölkt.')
L.word('hvis', 'wenn, falls', 'conjunction', 'Hvis det blir sol, griller vi.', 'Wenn die Sonne scheint, grillen wir.')
L.word('ellers', 'sonst', 'adverb', 'Ta med jakke, ellers fryser du.', 'Nimm eine Jacke mit, sonst frierst du.')
L.verb('grille', 'grillen', 'griller', 'grillet', 'har grillet', 'Vi griller i hagen.', 'Wir grillen im Garten.')
L.verb('fryse', 'frieren', 'fryser', 'frøs', 'har frosset', 'Jeg fryser!', 'Mir ist kalt!')
L.examples([('I morgen blir det sol og opptil tjue grader.', 'Morgen gibt es Sonne und bis zu zwanzig Grad.'), ('På søndag blir det overskyet med litt regn.', 'Am Sonntag wird es bewölkt mit etwas Regen.'),
            ('Hvis det blir fint vær, griller vi.', 'Wenn das Wetter schön wird, grillen wir.'), ('Ta med paraply, ellers blir du våt.', 'Nimm einen Schirm mit, sonst wirst du nass.'), ('Det blir fest hos Lise på lørdag.', 'Am Samstag gibt es eine Feier bei Lise.')])
L.reading('Værmeldingen for helga', [('Fredag blir det overskyet i hele Sør-Norge, med regn på Vestlandet.', 'Am Freitag wird es in ganz Südnorwegen bewölkt, mit Regen an der Westküste.'),
                                     ('Lørdag kommer sola fram, og temperaturen stiger til atten grader i Oslo.', 'Am Samstag kommt die Sonne heraus, und die Temperatur steigt in Oslo auf achtzehn Grad.'),
                                     ('Søndag blir det sterk vind langs kysten, så båtfolk bør være forsiktige.', 'Am Sonntag gibt es starken Wind entlang der Küste, deshalb sollten Bootsfahrer vorsichtig sein.'),
                                     ('I Nord-Norge kommer det til å bli kaldt, med snø i fjellet.', 'In Nordnorwegen wird es kalt, mit Schnee in den Bergen.')],
          [('Wann wird es in Oslo am schönsten?', ['Am Samstag', 'Am Freitag', 'Am Sonntag'], 'Am Samstag'),
           ('Wo regnet es am Freitag?', ['An der Westküste', 'In Oslo', 'In Nordnorwegen'], 'An der Westküste'),
           ('Wer soll am Sonntag vorsichtig sein?', ['Bootsfahrer', 'Skifahrer', 'Autofahrer'], 'Bootsfahrer')])
L.dialog('Planer for helga', 'Ein Paar plant das Wochenende.', ('Hanne', 'Per'), [
    ('A', 'Har du sett værmeldingen? Det blir sol på lørdag!', 'Hast du den Wetterbericht gesehen? Am Samstag gibt es Sonne!'),
    ('B', 'Flott! Skal vi gå på tur i Nordmarka?', 'Toll! Sollen wir in der Nordmarka wandern gehen?'),
    ('A', 'Gjerne. Og hvis det er varmt, kan vi bade etterpå.', 'Gern. Und wenn es warm ist, können wir danach baden.'),
    ('B', 'Og søndag?', 'Und Sonntag?'),
    ('A', 'Da kommer det til å regne. Vi kan invitere foreldrene dine på middag.', 'Da wird es regnen. Wir können deine Eltern zum Abendessen einladen.'),
    ('B', 'God idé. Jeg ringer dem i kveld.', 'Gute Idee. Ich rufe sie heute Abend an.')])
L.cw('I morgen ___ det sol.', 'Morgen gibt es Sonne.', ['blir', 'er blitt', 'ble'], 'blir', 'A2-blir-futur')
L.cw('Hvis det regner, ___ vi hjemme.', 'Wenn es regnet, bleiben wir zu Hause.', ['blir', 'vi blir', 'skal'], 'blir', 'A2-blir-futur')
L.cw('Ta med lue, ___ fryser du.', 'Nimm eine Mütze mit, sonst frierst du.', ['ellers', 'hvis', 'for'], 'ellers', 'A2-blir-futur')
L.cw('Hvor mye ___ det?', 'Was macht das?', ['blir', 'er blitt', 'kommer'], 'blir', 'A2-blir-futur')
L.pick('Wenn das Wetter schön ist, grillen wir.', ['Hvis det er fint vær, griller vi.', 'Hvis det er fint vær, vi griller.', 'Hvis er det fint vær, griller vi.'], 'Hvis det er fint vær, griller vi.', rule='A2-blir-futur')
L.fix('Hvis det blir sol, vi går på tur.', 'Hvis det blir sol, går vi på tur.', 'order', 'Nach dem hvis-Satz kommt das Verb.', 'A2-blir-futur')
L.tno('Morgen wird es bewölkt.', ['I morgen blir det overskyet.', 'Det blir overskyet i morgen.'], 'A2-blir-futur')
L.tno('Es werden zwanzig Grad.', ['Det blir tjue grader.', 'Det blir 20 grader.'], 'A2-blir-futur')
L.tno('Wenn es regnet, bleiben wir zu Hause.', 'Hvis det regner, blir vi hjemme.', 'A2-blir-futur', [('vi blir', 'order', 'Nach dem hvis-Satz: blir vi.')])
L.tde('Det blir fest hos Lise på lørdag.', ['Am Samstag gibt es eine Feier bei Lise.', 'Am Samstag ist bei Lise eine Party.', 'Bei Lise gibt es am Samstag ein Fest.'], 'A2-blir-futur')
L.listen('Wie wird das Wetter am Samstag?', 'Har du sett værmeldingen? Det blir sol på lørdag!', ['Sonnig', 'Regnerisch', 'Windig'], 'Sonnig')
L.listen('Was planen sie für Sonntag?', 'Vi kan invitere foreldrene dine på middag.', ['Die Eltern zum Essen einladen', 'Wandern', 'Baden'], 'Die Eltern zum Essen einladen')
L.listen_in('Wie viel Grad? Schreibe die Zahl als Wort.', 'Det blir atten grader.', ['atten', '18'])
L.dict('Hvis det blir fint vær, griller vi.', 'Wenn das Wetter schön wird, grillen wir.')
L.dict('På søndag blir det overskyet med litt regn.', 'Am Sonntag wird es bewölkt mit etwas Regen.')
L.message('Schreibe einer Freundin eine Nachricht: Wie wird das Wetter am Wochenende, und was schlägst du vor? Nenne einen Plan A (gutes Wetter) und einen Plan B (mit hvis).',
          ['det blir', 'hvis', 'skal vi …?', 'ellers', 'kommer til å'],
          'Hei Kari! Det blir sol på lørdag, så skal vi gå på Fløyen? Hvis det blir varmt, kan vi ta med mat og grille. På søndag kommer det til å regne. Hvis du vil, kan vi gå på kino da. Hva tror du? Hilsen Ida',
          ['blir/kommer til å für Wetter.', 'Inversion nach hvis-Satz.', 'Vorschlag als Frage.'], minWords=35)
L.speak('Hvis det blir fint vær på lørdag, går vi på tur.', 'Wenn das Wetter am Samstag schön wird, gehen wir wandern.')
L.save()
