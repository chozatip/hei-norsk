import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 fordi und at ----------------
L = Lesson('A2-M08-L01', 'Fordi und at: Gründe und Meinungen',
           ['Gründe mit fordi angeben', 'Meinungen und Aussagen mit at wiedergeben', 'Den Unterschied zwischen fordi und for kennen'], 'A2-M07-L03')
L.rule('A2-fordi', 'fordi = weil',
       ['«fordi» leitet einen Nebensatz ein: Subjekt + Verb direkt hintereinander. Jeg er hjemme fordi jeg er syk.',
        'Auf die Frage «Hvorfor?» antwortet man oft nur mit dem Nebensatz: Hvorfor lærer du norsk? – Fordi jeg bor i Norge.',
        '«for» (denn) verbindet zwei Hauptsätze und steht nie am Satzanfang. «fordi» kann auch vorn stehen: Fordi det regnet, tok vi bussen.',
        'Mit Satzadverb (ikke, alltid …) gibt es einen Unterschied – das lernst du im nächsten Modul.'],
       ex=[('Jeg tar bussen fordi bilen er på verksted.', 'Ich nehme den Bus, weil das Auto in der Werkstatt ist.'), ('Hvorfor er du sen? – Fordi toget var forsinket.', 'Warum bist du spät? – Weil der Zug Verspätung hatte.')],
       mistakes=[('Jeg er glad fordi har jeg fri.', 'Jeg er glad fordi jeg har fri.', 'Nach fordi: Subjekt + Verb.'), ('For det regnet, tok vi bussen.', 'Fordi det regnet, tok vi bussen.', '«for» steht nie am Satzanfang.')])
L.rule('A2-at', 'at = dass',
       ['«at» leitet Aussagen, Meinungen und Gedanken ein: Jeg tror at hun kommer. Han sa at han var syk. Det er fint at du er her.',
        'Nach Verben wie tro, synes, mene, si, vite, håpe kann «at» wegfallen: Jeg tror hun kommer.',
        'Achtung bei der Zeit: Nach einem Verb in der Vergangenheit steht meist auch der at-Satz in der Vergangenheit: Han sa at han var sulten (Er sagte, er sei hungrig).'],
       ex=[('Jeg håper at du får jobben.', 'Ich hoffe, dass du die Stelle bekommst.'), ('Hun sa hun var trøtt.', 'Sie sagte, sie sei müde.')],
       mistakes=[('Han sa at han er syk i går.', 'Han sa at han var syk i går.', 'Vergangenheit im at-Satz.')])
L.word('fordi', 'weil', 'conjunction', 'Jeg lærer norsk fordi jeg bor her.', 'Ich lerne Norwegisch, weil ich hier wohne.')
L.word('at', 'dass', 'conjunction', 'Jeg vet at du har rett.', 'Ich weiß, dass du recht hast.')
L.word('hvorfor', 'warum', 'adverb', 'Hvorfor kom du ikke?', 'Warum bist du nicht gekommen?')
L.verb('mene', 'meinen', 'mener', 'mente', 'har ment', 'Jeg mener at det er feil.', 'Ich meine, dass das falsch ist.')
L.verb('håpe', 'hoffen', 'håper', 'håpet', 'har håpet', 'Jeg håper det blir sol.', 'Ich hoffe, dass es sonnig wird.')
L.verb('tro', 'glauben', 'tror', 'trodde', 'har trodd', 'Jeg tror han er hjemme.', 'Ich glaube, er ist zu Hause.')
L.verb('synes', 'finden (Meinung)', 'synes', 'syntes', 'har syntes', 'Jeg synes at filmen var bra.', 'Ich finde, dass der Film gut war.')
L.noun('verksted', 'n', 'Werkstatt', 'verkstedet', 'verksteder', 'verkstedene', 'Bilen står på verkstedet.', 'Das Auto steht in der Werkstatt.')
L.noun('grunn', 'm', 'Grund', 'grunnen', 'grunner', 'grunnene', 'Hva er grunnen?', 'Was ist der Grund?')
L.word('derfor', 'deshalb', 'adverb', 'Derfor kom jeg for sent.', 'Deshalb bin ich zu spät gekommen.')
L.examples([('Jeg flyttet til Norge fordi jeg fikk jobb her.', 'Ich bin nach Norwegen gezogen, weil ich hier eine Stelle bekommen habe.'), ('Hun sier at hun liker vinteren.', 'Sie sagt, dass sie den Winter mag.'),
            ('Jeg tror ikke at det blir snø i år.', 'Ich glaube nicht, dass es dieses Jahr Schnee gibt.'), ('Fordi det var sent, tok vi taxi.', 'Weil es spät war, nahmen wir ein Taxi.'), ('Det er synd at du må gå.', 'Schade, dass du gehen musst.')])
L.dialog('Hvorfor Norge?', 'In der Kaffeepause fragt ein Kollege.', ('Trond', 'Marek'), [
    ('A', 'Hvorfor flyttet du til Norge?', 'Warum bist du nach Norwegen gezogen?'),
    ('B', 'Fordi kona mi fikk jobb i Stavanger.', 'Weil meine Frau eine Stelle in Stavanger bekommen hat.'),
    ('A', 'Liker du deg her?', 'Gefällt es dir hier?'),
    ('B', 'Ja, jeg synes at folk er hyggelige. Men jeg tror at vinteren er for lang.', 'Ja, ich finde, dass die Leute nett sind. Aber ich glaube, dass der Winter zu lang ist.'),
    ('A', 'Alle sier det! Jeg håper du blir her likevel.', 'Das sagen alle! Ich hoffe, du bleibst trotzdem hier.'),
    ('B', 'Det tror jeg. Barna sier at de aldri vil flytte.', 'Ich glaube schon. Die Kinder sagen, dass sie nie mehr umziehen wollen.')])
L.cw('Jeg er hjemme i dag ___ jeg er syk.', 'Ich bin heute zu Hause, weil ich krank bin.', ['fordi', 'at', 'om'], 'fordi', 'A2-fordi')
L.cw('Jeg tror ___ hun kommer.', 'Ich glaube, dass sie kommt.', ['at', 'fordi', 'om'], 'at', 'A2-at')
L.cw('___ det regnet, tok vi bussen.', 'Weil es regnete, nahmen wir den Bus.', ['Fordi', 'For', 'At'], 'Fordi', 'A2-fordi')
L.cw('Han sa at han ___ sulten.', 'Er sagte, dass er hungrig sei.', ['var', 'er', 'har vært'], 'var', 'A2-at')
L.pick('Ich lerne Norwegisch, weil ich hier wohne.', ['Jeg lærer norsk fordi jeg bor her.', 'Jeg lærer norsk fordi bor jeg her.', 'Jeg lærer norsk fordi jeg her bor.'], 'Jeg lærer norsk fordi jeg bor her.', rule='A2-fordi')
L.build('Ich hoffe, dass du die Stelle bekommst.', 'Jeg håper at du får jobben.', ['fordi'], 'A2-at')
L.build('Weil es spät war, nahmen wir ein Taxi.', 'Fordi det var sent, tok vi taxi.', ['vi', 'for'], 'A2-fordi')
L.fix('Jeg kom for sent fordi var bussen forsinket.', 'Jeg kom for sent fordi bussen var forsinket.', 'order', 'Nach fordi: Subjekt + Verb.', 'A2-fordi')
L.fix('Hun sa at hun er syk i går.', 'Hun sa at hun var syk i går.', 'tense', 'Vergangenheit im at-Satz.', 'A2-at')
L.tno('Warum bist du spät? – Weil der Zug Verspätung hatte.', ['Hvorfor er du sen? – Fordi toget var forsinket.', 'Hvorfor kommer du sent? – Fordi toget var forsinket.'], 'A2-fordi')
L.tno('Ich finde, dass die Leute nett sind.', ['Jeg synes at folk er hyggelige.', 'Jeg synes folk er hyggelige.'], 'A2-at')
L.tno('Er sagte, dass er krank sei.', ['Han sa at han var syk.', 'Han sa han var syk.'], 'A2-at')
L.tno('Schade, dass du gehen musst.', 'Det er synd at du må gå.', 'A2-at')
L.tde('Jeg flyttet til Norge fordi jeg fikk jobb her.', ['Ich bin nach Norwegen gezogen, weil ich hier eine Stelle bekommen habe.', 'Ich bin nach Norwegen gezogen, weil ich hier Arbeit bekommen habe.'], 'A2-fordi')
L.listen('Warum ist Marek nach Norwegen gezogen?', 'Fordi kona mi fikk jobb i Stavanger.', ['Seine Frau hat dort eine Stelle bekommen.', 'Er hat dort eine Stelle bekommen.', 'Er mag den Winter.'], 'Seine Frau hat dort eine Stelle bekommen.')
L.listen('Was findet Marek nicht so gut?', 'Men jeg tror at vinteren er for lang.', ['Den langen Winter', 'Die Leute', 'Die Arbeit'], 'Den langen Winter')
L.cont('Hvorfor lærer du norsk?', 'Warum lernst du Norwegisch?', ['Fordi jeg vil jobbe i Norge.', 'Fordi vil jeg jobbe i Norge.', 'For jeg vil jobbe i Norge.'], 'Fordi jeg vil jobbe i Norge.', rule='A2-fordi')
L.dict('Jeg tror ikke at det blir snø i år.', 'Ich glaube nicht, dass es dieses Jahr Schnee gibt.')
L.dict('Fordi det var sent, tok vi taxi.', 'Weil es spät war, nahmen wir ein Taxi.')
L.open('Warum lernst du Norwegisch? Was findest du gut und was schwierig? Schreibe 5 Sätze mit fordi, at, synes, tror.',
       ['fordi', 'at', 'jeg synes at', 'jeg tror at', 'jeg håper at'],
       'Jeg lærer norsk fordi jeg vil studere i Norge. Jeg synes at språket er vakkert. Jeg tror at uttalen er vanskelig. Jeg håper at jeg kan snakke flytende om to år. Læreren min sier at jeg gjør fremskritt.',
       ['Subjekt + Verb nach fordi/at.', 'synes für Meinung, tror für Vermutung.', 'Zeit im at-Satz passend.'])
L.speak('Jeg lærer norsk fordi jeg bor i Norge, og jeg synes at språket er fint.', 'Ich lerne Norwegisch, weil ich in Norwegen wohne, und ich finde die Sprache schön.')
L.save()

# ---------------- L02 hvis und når ----------------
L = Lesson('A2-M08-L02', 'Hvis oder når? Bedingung und Zeit',
           ['Bedingungen mit hvis ausdrücken', 'Zeitliche Nebensätze mit når bilden', 'Das deutsche «wenn» richtig übersetzen'], 'A2-M08-L01')
L.rule('A2-hvis-naar', 'Das deutsche «wenn»: hvis oder når',
       ['hvis = wenn, falls (Bedingung – vielleicht passiert es, vielleicht nicht): Hvis det regner, blir vi hjemme.',
        'når = wenn (Zeit – es passiert sicher, oder immer wieder): Når jeg kommer hjem, lager jeg mat. Når det regner, tar jeg bussen (jedes Mal).',
        'når ist auch das Fragewort «wann»: Når kommer du? – Indirekt: Jeg vet ikke når han kommer.',
        'Steht der Nebensatz vorn, folgt Inversion: Hvis du vil, kan vi gå. Når jeg er ferdig, ringer jeg deg.',
        'Test: Kann man «falls» sagen? → hvis. Kann man «sobald/immer wenn» sagen? → når.'],
       table=(['Deutsch', 'Norwegisch'], [['Wenn (falls) du Zeit hast, …', 'Hvis du har tid, …'], ['Wenn (sobald) ich fertig bin, …', 'Når jeg er ferdig, …'], ['Wenn (immer wenn) es schneit, …', 'Når det snør, …'], ['Wann kommst du?', 'Når kommer du?']]),
       ex=[('Hvis du er sulten, kan du ta en brødskive.', 'Wenn du Hunger hast, kannst du dir ein Brot nehmen.'), ('Når jeg blir pensjonist, skal jeg reise mye.', 'Wenn ich in Rente gehe, werde ich viel reisen.'), ('Ring meg når du er framme.', 'Ruf mich an, wenn du angekommen bist.')],
       mistakes=[('Når du har lyst, kan du bli med (falls).', 'Hvis du har lyst, kan du bli med.', 'Bedingung → hvis.'), ('Hvis jeg kommer hjem, lager jeg mat (sicher, jeden Tag).', 'Når jeg kommer hjem, lager jeg mat.', 'Zeit → når.')])
L.word('når', 'wenn (Zeit); wann', 'conjunction', 'Når jeg er ferdig, ringer jeg deg.', 'Wenn ich fertig bin, rufe ich dich an.')
L.word('hvis', 'wenn, falls', 'conjunction', 'Hvis du vil, kan du sove her.', 'Wenn du willst, kannst du hier schlafen.')
L.word('framme', 'angekommen, am Ziel', 'adverb', 'Send en melding når du er framme.', 'Schick eine Nachricht, wenn du angekommen bist.')
L.word('ferdig', 'fertig', 'adjective', 'Er du ferdig snart?', 'Bist du bald fertig?')
L.verb('snø', 'schneien', 'snør', 'snødde', 'har snødd', 'Når det snør, går vi på ski.', 'Wenn es schneit, fahren wir Ski.')
L.verb('bli med', 'mitkommen', 'blir med', 'ble med', 'har blitt med', 'Vil du bli med på kino?', 'Willst du mit ins Kino kommen?')
L.verb('gå i stykker', 'kaputtgehen', 'går i stykker', 'gikk i stykker', 'har gått i stykker', 'Hvis vaskemaskinen går i stykker, ring vaktmesteren.', 'Wenn die Waschmaschine kaputtgeht, ruf den Hausmeister an.')
L.noun('pensjonist', 'm', 'Rentner, Rentnerin', 'pensjonisten', 'pensjonister', 'pensjonistene', 'Bestefar er pensjonist.', 'Opa ist Rentner.')
L.noun('vaktmester', 'm', 'Hausmeister', 'vaktmesteren', 'vaktmestere', 'vaktmesterne', 'Vaktmesteren kommer i morgen.', 'Der Hausmeister kommt morgen.')
L.noun('vaskemaskin', 'm', 'Waschmaschine', 'vaskemaskinen', 'vaskemaskiner', 'vaskemaskinene', 'Vaskemaskinen er i kjelleren.', 'Die Waschmaschine ist im Keller.')
L.examples([('Hvis det blir fint vær, griller vi.', 'Wenn das Wetter schön wird, grillen wir.'), ('Når det snør, går barna på ski.', 'Wenn es schneit, fahren die Kinder Ski.'),
            ('Hvis du trenger hjelp, kan du ringe meg.', 'Wenn du Hilfe brauchst, kannst du mich anrufen.'), ('Når jeg er ferdig med kurset, skal jeg søke jobb.', 'Wenn ich mit dem Kurs fertig bin, werde ich mich bewerben.'), ('Send en melding når du er framme.', 'Schick eine Nachricht, wenn du angekommen bist.')])
L.dialog('Ny i leiligheten', 'Der Vermieter erklärt der neuen Mieterin einiges.', ('Utleier', 'Leietaker'), [
    ('A', 'Hvis du har spørsmål, kan du ringe meg.', 'Wenn du Fragen hast, kannst du mich anrufen.'),
    ('B', 'Takk. Hva gjør jeg hvis vaskemaskinen går i stykker?', 'Danke. Was mache ich, wenn die Waschmaschine kaputtgeht?'),
    ('A', 'Da ringer du vaktmesteren. Nummeret henger i gangen.', 'Dann rufst du den Hausmeister an. Die Nummer hängt im Flur.'),
    ('B', 'Og søppelet?', 'Und der Müll?'),
    ('A', 'Når søppeldunken er full, setter du den ut på tirsdag kveld.', 'Wenn die Mülltonne voll ist, stellst du sie am Dienstagabend raus.'),
    ('B', 'Greit. Når kan jeg få den andre nøkkelen?', 'In Ordnung. Wann kann ich den zweiten Schlüssel bekommen?'),
    ('A', 'Når låsesmeden har laget den, sannsynligvis på fredag.', 'Wenn der Schlüsseldienst ihn gemacht hat, wahrscheinlich am Freitag.')])
L.cw('___ du har tid, kan du hjelpe meg?', 'Wenn (falls) du Zeit hast, kannst du mir helfen?', ['Hvis', 'Når'], 'Hvis', 'A2-hvis-naar')
L.cw('___ jeg kommer hjem, lager jeg middag.', 'Wenn ich nach Hause komme, koche ich Abendessen.', ['Når', 'Hvis'], 'Når', 'A2-hvis-naar')
L.cw('___ det snør, går vi på ski.', 'Immer wenn es schneit, fahren wir Ski.', ['Når', 'Hvis'], 'Når', 'A2-hvis-naar')
L.cw('Vi går på tur ___ det ikke regner.', 'Wir gehen wandern, falls es nicht regnet.', ['hvis', 'når'], 'hvis', 'A2-hvis-naar')
L.cw('___ kommer toget?', 'Wann kommt der Zug?', ['Når', 'Hvis', 'Om'], 'Når', 'A2-hvis-naar')
L.cw('Ring meg ___ du er framme.', 'Ruf mich an, wenn du angekommen bist.', ['når', 'hvis'], 'når', 'A2-hvis-naar')
L.pick('Wenn du willst, können wir gehen.', ['Hvis du vil, kan vi gå.', 'Hvis du vil, vi kan gå.', 'Hvis vil du, kan vi gå.'], 'Hvis du vil, kan vi gå.', rule='A2-hvis-naar')
L.fix('Når jeg er ferdig, jeg ringer deg.', 'Når jeg er ferdig, ringer jeg deg.', 'order', 'Inversion nach dem Nebensatz.', 'A2-hvis-naar')
L.fix('Når du trenger hjelp, kan du kanskje ringe (falls).', 'Hvis du trenger hjelp, kan du ringe.', 'word', 'Bedingung → hvis.', 'A2-hvis-naar')
L.tno('Wenn du Hilfe brauchst, kannst du mich anrufen.', 'Hvis du trenger hjelp, kan du ringe meg.', 'A2-hvis-naar', [('når du', 'word', 'Bedingung (falls) → hvis.')])
L.tno('Wenn ich in Rente gehe, werde ich viel reisen.', ['Når jeg blir pensjonist, skal jeg reise mye.', 'Når jeg blir pensjonist, kommer jeg til å reise mye.'], 'A2-hvis-naar', [('hvis jeg', 'word', 'Das passiert sicher → når.')])
L.tno('Wenn es schneit, fahren die Kinder Ski.', 'Når det snør, går barna på ski.', 'A2-hvis-naar')
L.tde('Send en melding når du er framme.', ['Schick eine Nachricht, wenn du angekommen bist.', 'Schick eine Nachricht, wenn du da bist.'], 'A2-hvis-naar')
L.listen('Was soll die Mieterin tun, wenn die Waschmaschine kaputtgeht?', 'Da ringer du vaktmesteren.', ['Den Hausmeister anrufen', 'Den Vermieter anrufen', 'Eine neue kaufen'], 'Den Hausmeister anrufen')
L.listen('Wann stellt man die Mülltonne raus?', 'Når søppeldunken er full, setter du den ut på tirsdag kveld.', ['Am Dienstagabend', 'Am Freitag', 'Jeden Morgen'], 'Am Dienstagabend')
L.dict('Hvis du trenger hjelp, kan du ringe meg.', 'Wenn du Hilfe brauchst, kannst du mich anrufen.')
L.dict('Når jeg er ferdig med kurset, skal jeg søke jobb.', 'Wenn ich mit dem Kurs fertig bin, werde ich mich bewerben.')
L.open('Schreibe 3 Sätze mit hvis (was du tust, falls …) und 3 Sätze mit når (was du immer tust, wenn …).',
       ['hvis', 'når', 'Hvis det regner, …', 'Når jeg …'],
       'Hvis det regner i helga, ser vi film. Hvis jeg får ny jobb, flytter vi. Hvis du vil, kan du komme på middag. Når jeg står opp, drikker jeg kaffe. Når det er sol, sykler jeg til jobben. Når barna sover, leser jeg.',
       ['hvis für Bedingung, når für Zeit.', 'Inversion nach dem Nebensatz.', 'Subjekt + Verb im Nebensatz.'])
L.speak('Hvis du har spørsmål, kan du ringe meg.', 'Wenn du Fragen hast, kannst du mich anrufen.')
L.save()

# ---------------- L03 da und når in der Vergangenheit ----------------
L = Lesson('A2-M08-L03', 'Da eller når? «Als» und «wenn» in der Vergangenheit',
           ['«da» für einmalige Ereignisse in der Vergangenheit benutzen', '«når» für Wiederholungen in der Vergangenheit benutzen', 'Alle fünf Subjunktionen in einem Text anwenden'], 'A2-M08-L02')
L.rule('A2-da-naar', 'da = als (einmal), når = wenn (immer wieder)',
       ['da = als: ein einmaliges Ereignis oder ein Zeitraum in der Vergangenheit: Da jeg var barn, bodde vi i Graz. Da jeg kom hjem, var det mørkt.',
        'når = (immer) wenn: wiederholte Handlungen, auch in der Vergangenheit: Når vi besøkte bestemor, fikk vi alltid vafler.',
        'Genau wie im Deutschen: als → da, wenn → når.',
        '«da» kann auch «dann/damals» bedeuten (Adverb): Vi spiste, og da ringte telefonen. Dann steht es im Hauptsatz und zählt als Position 1: Da ringte telefonen.'],
       table=(['Deutsch', 'Norwegisch'], [['Als ich klein war, …', 'Da jeg var liten, …'], ['Als wir ankamen, …', 'Da vi kom fram, …'], ['(Immer) wenn wir Oma besuchten, …', 'Når vi besøkte bestemor, …'], ['Wenn ich nach Hause komme (Gegenwart/Zukunft)', 'Når jeg kommer hjem']]),
       ex=[('Da jeg var tjue, flyttet jeg hjemmefra.', 'Als ich zwanzig war, bin ich von zu Hause ausgezogen.'), ('Når det var snø, akte vi hele dagen.', 'Wenn Schnee lag, sind wir den ganzen Tag Schlitten gefahren.'), ('Da vi kom til stasjonen, var toget gått.', 'Als wir zum Bahnhof kamen, war der Zug weg.')],
       mistakes=[('Når jeg var barn, bodde vi i Graz.', 'Da jeg var barn, bodde vi i Graz.', 'Einmaliger Zeitraum → da.'), ('Da jeg var barn, vi bodde i Graz.', 'Da jeg var barn, bodde vi i Graz.', 'Inversion.')])
L.word('da', 'als (Vergangenheit); dann', 'conjunction', 'Da jeg var liten, var jeg redd for hunder.', 'Als ich klein war, hatte ich Angst vor Hunden.')
L.word('hjemmefra', 'von zu Hause (weg)', 'adverb', 'Hun flyttet hjemmefra da hun var atten.', 'Sie ist mit achtzehn von zu Hause ausgezogen.')
L.verb('ake', 'Schlitten fahren', 'aker', 'akte', 'har akt', 'Barna aker i bakken.', 'Die Kinder fahren am Hang Schlitten.')
L.verb('være redd for', 'Angst haben vor', 'er redd for', 'var redd for', 'har vært redd for', 'Jeg var redd for mørket.', 'Ich hatte Angst vor der Dunkelheit.')
L.verb('komme fram', 'ankommen', 'kommer fram', 'kom fram', 'har kommet fram', 'Da vi kom fram, var det mørkt.', 'Als wir ankamen, war es dunkel.')
L.noun('barndom', 'm', 'Kindheit', 'barndommen', 'barndommer', 'barndommene', 'Jeg hadde en fin barndom.', 'Ich hatte eine schöne Kindheit.')
L.noun('bestemor', 'f', 'Großmutter', 'bestemora', 'bestemødre', 'bestemødrene', 'Bestemor bakte alltid vafler.', 'Oma hat immer Waffeln gebacken.')
L.noun('landsby', 'm', 'Dorf', 'landsbyen', 'landsbyer', 'landsbyene', 'Vi bodde i en liten landsby.', 'Wir wohnten in einem kleinen Dorf.')
L.noun('sommerferie', 'm', 'Sommerferien', 'sommerferien', 'sommerferier', 'sommerferiene', 'I sommerferien var vi alltid ved sjøen.', 'In den Sommerferien waren wir immer am Meer.')
L.examples([('Da jeg var liten, bodde vi i en landsby i Bayern.', 'Als ich klein war, wohnten wir in einem Dorf in Bayern.'), ('Når vi besøkte bestemor, fikk vi alltid vafler.', 'Wenn wir Oma besuchten, bekamen wir immer Waffeln.'),
            ('Da jeg begynte på skolen, kunne jeg allerede lese.', 'Als ich in die Schule kam, konnte ich schon lesen.'), ('Når det var sommerferie, reiste vi til Italia.', 'Wenn Sommerferien waren, fuhren wir nach Italien.'), ('Vi spiste middag, og da ringte det på døra.', 'Wir aßen zu Abend, und da klingelte es an der Tür.')])
L.reading('Barndommen min', [('Da jeg var liten, bodde familien min i en liten landsby i Østerrike.', 'Als ich klein war, wohnte meine Familie in einem kleinen Dorf in Österreich.'),
                             ('Når det var vinter, akte vi i bakken bak huset hver dag.', 'Wenn Winter war, fuhren wir jeden Tag am Hang hinter dem Haus Schlitten.'),
                             ('Hvis det var veldig kaldt, laget mamma varm sjokolade.', 'Wenn es sehr kalt war, machte Mama heiße Schokolade.'),
                             ('Da jeg var ti, flyttet vi til Wien fordi pappa fikk ny jobb.', 'Als ich zehn war, zogen wir nach Wien, weil Papa eine neue Stelle bekam.'),
                             ('Jeg tror at jeg savnet landsbyen i mange år.', 'Ich glaube, dass ich das Dorf viele Jahre vermisst habe.')],
          [('Was machte die Familie, wenn Winter war?', ['Schlitten fahren', 'Ski fahren', 'Verreisen'], 'Schlitten fahren'),
           ('Wann zog die Familie nach Wien?', ['Als die Person zehn war', 'Im Winter', 'Als die Person zwanzig war'], 'Als die Person zehn war'),
           ('Warum steht «Når det var vinter» und nicht «Da»?', ['Weil es sich wiederholte', 'Weil es einmal passierte', 'Weil es Zukunft ist'], 'Weil es sich wiederholte')])
L.cw('___ jeg var barn, bodde vi på landet.', 'Als ich ein Kind war, wohnten wir auf dem Land.', ['Da', 'Når', 'Hvis'], 'Da', 'A2-da-naar')
L.cw('___ vi besøkte bestemor, fikk vi alltid kake.', 'Wenn wir Oma besuchten, bekamen wir immer Kuchen.', ['Når', 'Da', 'Hvis'], 'Når', 'A2-da-naar')
L.cw('___ vi kom fram, var det mørkt.', 'Als wir ankamen, war es dunkel.', ['Da', 'Når', 'Hvis'], 'Da', 'A2-da-naar')
L.cw('___ jeg kommer hjem i dag, skal jeg sove.', 'Wenn ich heute nach Hause komme, werde ich schlafen.', ['Når', 'Da', 'Hvis'], 'Når', 'A2-da-naar')
L.cw('Jeg ringer deg ___ jeg har tid.', 'Ich rufe dich an, wenn (falls) ich Zeit habe.', ['hvis', 'da', 'fordi'], 'hvis', 'A2-hvis-naar')
L.cw('Jeg bor her ___ jeg jobber i byen.', 'Ich wohne hier, weil ich in der Stadt arbeite.', ['fordi', 'at', 'da'], 'fordi', 'A2-fordi')
L.pick('Als ich zwanzig war, bin ich ausgezogen.', ['Da jeg var tjue, flyttet jeg hjemmefra.', 'Når jeg var tjue, flyttet jeg hjemmefra.', 'Da jeg var tjue, jeg flyttet hjemmefra.'], 'Da jeg var tjue, flyttet jeg hjemmefra.', rule='A2-da-naar')
L.fix('Når jeg var liten, hadde jeg en katt.', 'Da jeg var liten, hadde jeg en katt.', 'word', 'Einmaliger Zeitraum → da.', 'A2-da-naar')
L.fix('Da vi kom hjem, vi var sultne.', 'Da vi kom hjem, var vi sultne.', 'order', 'Inversion nach dem Nebensatz.', 'A2-da-naar')
L.tno('Als ich klein war, wohnten wir in einem Dorf.', 'Da jeg var liten, bodde vi i en landsby.', 'A2-da-naar', [('når jeg', 'word', 'Einmaliger Zeitraum → da.'), ('vi bodde', 'order', 'Inversion: bodde vi.')])
L.tno('Wenn wir Oma besuchten, bekamen wir immer Waffeln.', 'Når vi besøkte bestemor, fikk vi alltid vafler.', 'A2-da-naar')
L.tno('Als wir zum Bahnhof kamen, war der Zug weg.', ['Da vi kom til stasjonen, var toget gått.', 'Da vi kom til stasjonen, hadde toget gått.'], 'A2-da-naar')
L.tde('Da jeg begynte på skolen, kunne jeg allerede lese.', ['Als ich in die Schule kam, konnte ich schon lesen.', 'Als ich mit der Schule anfing, konnte ich schon lesen.'], 'A2-da-naar')
L.listen('Wie alt war die Person beim Umzug nach Wien?', 'Da jeg var ti, flyttet vi til Wien fordi pappa fikk ny jobb.', ['Zehn', 'Zwanzig', 'Zwölf'], 'Zehn')
L.dict('Da jeg var liten, bodde vi i en landsby.', 'Als ich klein war, wohnten wir in einem Dorf.')
L.dict('Når vi besøkte bestemor, fikk vi alltid vafler.', 'Wenn wir Oma besuchten, bekamen wir immer Waffeln.')
L.essay('Erzähle von deiner Kindheit (60–80 Wörter). Benutze da, når, hvis, fordi und at mindestens je einmal.',
        ['da jeg var liten', 'når', 'hvis', 'fordi', 'at'],
        'Da jeg var liten, bodde vi i en by ved sjøen. Når det var sommer, badet vi hver dag. Hvis det regnet, spilte vi kort hos naboen. Jeg elsket skolen fordi jeg hadde en snill lærer. Da jeg var tolv, fikk jeg en hund. Mamma sier at jeg gikk tur med den tre ganger om dagen. Jeg tror at det var en lykkelig tid.',
        ['da für Einmaliges, når für Wiederholung.', 'Subjekt + Verb im Nebensatz, Inversion danach.', 'Präteritum durchgehend.'], minWords=60)
L.speak('Da jeg var liten, bodde vi i en landsby, og når det var vinter, akte vi hver dag.', 'Als ich klein war, wohnten wir in einem Dorf, und wenn Winter war, fuhren wir jeden Tag Schlitten.')
L.save()
