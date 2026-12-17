import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Abschwächung mit kunne / ville / skulle ----------------
L = Lesson('B2-M05-L01', 'Det kunne vært en idé: vorsichtig formulieren',
           ['Vorschläge und Meinungen mit kunne, ville, skulle abschwächen', 'Feste Wendungen wie «Det skulle bare mangle» verstehen', 'Diplomatisch statt direkt formulieren'], 'B2-M04-L03')
L.rule('B2-modal-forsiktighet', 'Abschwächung mit Modalverben im Präteritum',
       ['Das Präteritum der Modalverben macht Aussagen vorsichtiger und höflicher – ähnlich wie der deutsche Konjunktiv II.',
        'kunne + (ha) Partizip: Vorschlag: Det kunne vært en idé å spørre sjefen. (Es wäre vielleicht eine Idee, …) – Vi kunne jo prøve. (Wir könnten es ja versuchen.)',
        'ville + tro/si/anta: vorsichtige Meinung: Jeg ville tro at det tar en uke. (Ich würde meinen, …) – Jeg ville ikke si at det er feil, men …',
        'skulle: Det skulle ikke forundre meg. (Es würde mich nicht wundern.) – Det skulle bare mangle! (Das ist doch selbstverständlich!)',
        'Kurzform ohne «ha»: Det kunne vært = Det kunne ha vært. Beide sind korrekt; die kurze Form ist im Alltag häufiger.',
        'Vergleich: «Du må spørre sjefen.» (direkt) → «Det kunne kanskje vært lurt å spørre sjefen.» (diplomatisch).'],
       table=(['direkt', 'vorsichtig'], [['Vi må endre planen.', 'Vi kunne kanskje endre planen litt.'], ['Det tar en uke.', 'Jeg ville tro at det tar en uke.'], ['Det er feil.', 'Jeg ville ikke si at det er helt riktig.'], ['Selvfølgelig!', 'Det skulle bare mangle!'], ['Jeg tror han slutter.', 'Det skulle ikke forundre meg om han slutter.']]),
       ex=[('Det kunne vært lurt å bestille billetter i dag.', 'Es wäre vielleicht klug, heute Karten zu bestellen.'),
           ('Jeg ville anta at prisen stiger.', 'Ich würde annehmen, dass der Preis steigt.'),
           ('– Takk for hjelpen! – Det skulle bare mangle!', '– Danke für die Hilfe! – Aber selbstverständlich!')],
       mistakes=[('Jeg ville tror at …', 'Jeg ville tro at …', 'Nach ville: Infinitiv.'), ('Det kunne være vært en idé.', 'Det kunne vært en idé.', 'Entweder kunne vært oder kunne ha vært.')])
L.verb('anta', 'annehmen, vermuten', 'antar', 'antok', 'har antatt', 'Jeg antar at du er sulten.', 'Ich nehme an, dass du Hunger hast.')
L.verb('forundre', 'wundern', 'forundrer', 'forundret', 'har forundret', 'Det forundrer meg ikke.', 'Das wundert mich nicht.')
L.verb('foreslå', 'vorschlagen', 'foreslår', 'foreslo', 'har foreslått', 'Jeg foreslår at vi tar en pause.', 'Ich schlage vor, dass wir eine Pause machen.')
L.verb('vurdere', 'erwägen, beurteilen', 'vurderer', 'vurderte', 'har vurdert', 'Vi vurderer å flytte.', 'Wir erwägen umzuziehen.')
L.adj('lur', 'klug, schlau', 'lurt', 'lure', 'Det er lurt å ta med regntøy.', 'Es ist klug, Regenkleidung mitzunehmen.')
L.adj('diplomatisk', 'diplomatisch', 'diplomatisk', 'diplomatiske', 'Hun svarte veldig diplomatisk.', 'Sie antwortete sehr diplomatisch.')
L.noun('forslag', 'n', 'Vorschlag', 'forslaget', 'forslag', 'forslagene', 'Har du et bedre forslag?', 'Hast du einen besseren Vorschlag?')
L.noun('innvending', 'm', 'Einwand', 'innvendingen', 'innvendinger', 'innvendingene', 'Jeg har én innvending.', 'Ich habe einen Einwand.')
L.phrase('det skulle bare mangle', 'das ist doch selbstverständlich', '– Kan du hjelpe meg? – Det skulle bare mangle!', '– Kannst du mir helfen? – Selbstverständlich!')
L.phrase('det skulle ikke forundre meg', 'es würde mich nicht wundern', 'Det skulle ikke forundre meg om det snør i morgen.', 'Es würde mich nicht wundern, wenn es morgen schneit.')
L.examples([('Vi kunne jo ta toget i stedet.', 'Wir könnten ja stattdessen den Zug nehmen.'),
            ('Jeg ville ikke si at det er umulig, men det blir vanskelig.', 'Ich würde nicht sagen, dass es unmöglich ist, aber es wird schwierig.'),
            ('Det kunne kanskje vært en idé å vente til våren.', 'Es wäre vielleicht eine Idee, bis zum Frühjahr zu warten.'),
            ('Det skulle ikke forundre meg om han kommer for sent igjen.', 'Es würde mich nicht wundern, wenn er wieder zu spät kommt.'),
            ('Jeg ville tro at de fleste er enige.', 'Ich würde meinen, dass die meisten einverstanden sind.')])
L.dialog('På avdelingsmøtet', 'Ein Team bespricht einen Zeitplan.', ('Leder', 'Ansatt'), [
    ('A', 'Kan vi bli ferdige med prosjektet innen mars?', 'Können wir das Projekt bis März abschließen?'),
    ('B', 'Jeg ville ikke si at det er umulig, men det blir stramt.', 'Ich würde nicht sagen, dass es unmöglich ist, aber es wird knapp.'),
    ('A', 'Hva foreslår du?', 'Was schlägst du vor?'),
    ('B', 'Det kunne kanskje vært en idé å leie inn en konsulent.', 'Es wäre vielleicht eine Idee, einen Berater hinzuzuziehen.'),
    ('A', 'Det har vi ikke budsjett til, er jeg redd.', 'Dafür haben wir leider kein Budget, fürchte ich.'),
    ('B', 'Da kunne vi jo utsette fristen med to uker?', 'Dann könnten wir ja die Frist um zwei Wochen verschieben?'),
    ('A', 'Det skal jeg vurdere. Takk for innspillet!', 'Das werde ich prüfen. Danke für den Input!'),
    ('B', 'Det skulle bare mangle.', 'Selbstverständlich.')])
L.cw('Det ___ vært en idé å spørre.', 'Es wäre vielleicht eine Idee zu fragen.', ['kunne', 'kan', 'skal'], 'kunne', 'B2-modal-forsiktighet')
L.cw('Jeg ville ___ at det tar en uke.', 'Ich würde meinen, dass es eine Woche dauert.', ['tro', 'tror', 'trodde'], 'tro', 'B2-modal-forsiktighet')
L.cw('– Takk! – Det skulle bare ___!', '– Danke! – Selbstverständlich!', ['mangle', 'mangler', 'manglet'], 'mangle', 'B2-modal-forsiktighet')
L.cw('Det skulle ikke ___ meg.', 'Es würde mich nicht wundern.', ['forundre', 'forandre', 'forundret'], 'forundre', 'B2-modal-forsiktighet')
L.cw('Vi ___ jo ta toget.', 'Wir könnten ja den Zug nehmen.', ['kunne', 'kan ikke', 'skulle ha'], 'kunne', 'B2-modal-forsiktighet')
L.cw('Det er ___ å bestille tidlig.', 'Es ist klug, früh zu bestellen.', ['lurt', 'lur', 'lure'], 'lurt', 'B2-modal-forsiktighet')
L.pick('Welcher Satz ist am diplomatischsten?', ['Det kunne kanskje vært lurt å vente.', 'Vi må vente.', 'Vent!'], 'Det kunne kanskje vært lurt å vente.', prompt='Stil', rule='B2-modal-forsiktighet')
L.pick('Was bedeutet «Det skulle bare mangle»?', ['Das ist doch selbstverständlich.', 'Es fehlt nur noch etwas.', 'Das sollte fehlen.'], 'Das ist doch selbstverständlich.', prompt='Bedeutung', rule='B2-modal-forsiktighet')
L.fix('Jeg ville tror at det går bra.', 'Jeg ville tro at det går bra.', 'form', 'Nach ville: Infinitiv.', 'B2-modal-forsiktighet')
L.fix('Det kunne være vært lurt.', ['Det kunne vært lurt.', 'Det kunne ha vært lurt.'], 'extra', 'kunne (ha) vært.', 'B2-modal-forsiktighet')
L.fix('Det skulle ikke forundre meg hvis at han slutter.', 'Det skulle ikke forundre meg om han slutter.', 'extra', 'om/hvis ohne at.', 'B2-modal-forsiktighet')
L.tno('Wir könnten ja den Bus nehmen.', ['Vi kunne jo ta bussen.'], 'B2-modal-forsiktighet')
L.tno('Ich würde annehmen, dass der Preis steigt.', ['Jeg ville anta at prisen stiger.', 'Jeg ville tro at prisen stiger.'], 'B2-modal-forsiktighet')
L.tno('Hast du einen besseren Vorschlag?', ['Har du et bedre forslag?'], 'B2-modal-forsiktighet')
L.tde('Jeg ville ikke si at det er umulig, men det blir vanskelig.', ['Ich würde nicht sagen, dass es unmöglich ist, aber es wird schwierig.'], 'B2-modal-forsiktighet')
L.word_in('Einwand', 'innvending', None, 'B2-modal-forsiktighet')
L.word_in('erwägen', 'vurdere', None, 'B2-modal-forsiktighet')
L.word_in('vorschlagen', 'foreslå', None, 'B2-modal-forsiktighet')
L.listen('Was schlägt der Mitarbeiter zuerst vor?', 'Det kunne kanskje vært en idé å leie inn en konsulent.', ['Einen Berater hinzuzuziehen', 'Das Projekt abzubrechen', 'Mehr Überstunden'], 'Einen Berater hinzuzuziehen')
L.listen('Um wie viel soll die Frist verschoben werden?', 'Da kunne vi jo utsette fristen med to uker?', ['Zwei Wochen', 'Zwei Monate', 'Zwei Tage'], 'Zwei Wochen')
L.dict('Det kunne vært lurt å bestille billetter i dag.', 'Es wäre vielleicht klug, heute Karten zu bestellen.')
L.dict('Det skulle ikke forundre meg om det snør i morgen.', 'Es würde mich nicht wundern, wenn es morgen schneit.')
L.open('Formuliere diese direkten Sätze diplomatisch um: 1. Vi må endre planen. 2. Det tar minst en måned. 3. Ideen din er dårlig. 4. Du må ringe kunden. 5. Han kommer sikkert for sent.',
       ['kunne kanskje', 'Jeg ville tro', 'Jeg ville ikke si', 'Det kunne vært lurt', 'Det skulle ikke forundre meg'],
       '1. Vi kunne kanskje endre planen litt. 2. Jeg ville tro at det tar minst en måned. 3. Jeg ville ikke si at ideen er dårlig, men jeg har en innvending. 4. Det kunne vært lurt å ringe kunden. 5. Det skulle ikke forundre meg om han kommer for sent.',
       ['Alle fünf abgeschwächt.', 'Korrekte Modalformen.'])
L.speak('Jeg ville ikke si at det er umulig, men det kunne vært lurt å vente.', 'Ich würde nicht sagen, dass es unmöglich ist, aber es wäre klug zu warten.')
L.save()

# ---------------- L02 må gjerne, må ikke, måtte ----------------
L = Lesson('B2-M05-L02', 'Du må gjerne! Die vielen Gesichter von «må»',
           ['«må gjerne» (darf gern) und «må ikke» (darf nicht) sicher verwenden', '«måtte» als Wunsch und als Vergangenheit unterscheiden', '«bør/burde» für Ratschläge und Erwartungen nutzen'], 'B2-M05-L01')
L.rule('B2-maa-nyanser', 'Nuancen von må, måtte, bør, burde',
       ['Falscher Freund: «må ikke» = darf nicht (Verbot!), nicht «muss nicht». Du må ikke røyke her. = Du darfst hier nicht rauchen.',
        '«muss nicht» = trenger ikke / behøver ikke: Du trenger ikke komme.',
        '«må gjerne» = darf gern, kann gern: Du må gjerne låne boka. (Du kannst gern das Buch leihen.) – Ta gjerne kontakt!',
        'måtte als Wunsch (gehoben): Måtte dere få mange lykkelige år sammen! (Mögt ihr viele glückliche Jahre haben!) – auch in Reden und Glückwünschen.',
        'måtte als Vergangenheit: Vi måtte gå hjem. – Jeg har måttet jobbe mye.',
        'bør (sollte, Präsens) / burde (sollte, Konjunktiv): Du bør hvile. – Du burde ha hvilt. – Pakken bør være fremme nå (Erwartung).'],
       table=(['Form', 'Deutsch', 'Beispiel'], [['må ikke', 'darf nicht', 'Du må ikke parkere her.'], ['trenger ikke', 'muss nicht', 'Du trenger ikke betale.'], ['må gjerne', 'darf gern', 'Du må gjerne sitte her.'], ['måtte (Wunsch)', 'möge', 'Måtte du bli frisk snart!'], ['bør', 'sollte', 'Du bør gå til legen.'], ['burde ha', 'hätte … sollen', 'Vi burde ha dratt tidligere.']]),
       ex=[('Du må gjerne ta en kopp kaffe.', 'Du kannst dir gern eine Tasse Kaffee nehmen.'),
           ('Barn må ikke leke ved veien.', 'Kinder dürfen nicht an der Straße spielen.'),
           ('Måtte det nye året bringe fred.', 'Möge das neue Jahr Frieden bringen.')],
       mistakes=[('Du må ikke komme i morgen. (gemeint: muss nicht)', 'Du trenger ikke komme i morgen.', 'muss nicht = trenger ikke.'), ('Du bør ha ringt i går.', 'Du burde ha ringt i går.', 'Vergangenheit: burde ha.')])
L.verb('behøve', 'brauchen, müssen', 'behøver', 'behøvde', 'har behøvd', 'Du behøver ikke svare nå.', 'Du musst nicht jetzt antworten.')
L.verb('hvile', 'ruhen, sich ausruhen', 'hviler', 'hvilte', 'har hvilt', 'Du bør hvile litt.', 'Du solltest dich etwas ausruhen.')
L.verb('forsyne seg', 'sich bedienen (beim Essen)', 'forsyner seg', 'forsynte seg', 'har forsynt seg', 'Forsyn dere!', 'Bedient euch!')
L.verb('bringe', 'bringen', 'bringer', 'brakte', 'har brakt', 'Hva vil fremtiden bringe?', 'Was wird die Zukunft bringen?')
L.noun('forbud', 'n', 'Verbot', 'forbudet', 'forbud', 'forbudene', 'Det er forbud mot røyking her.', 'Hier gilt Rauchverbot.')
L.noun('tillatelse', 'm', 'Erlaubnis', 'tillatelsen', 'tillatelser', 'tillatelsene', 'Har du tillatelse til å fiske her?', 'Hast du eine Erlaubnis, hier zu angeln?')
L.noun('ønske', 'n', 'Wunsch', 'ønsket', 'ønsker', 'ønskene', 'Mitt største ønske er å reise.', 'Mein größter Wunsch ist zu reisen.')
L.noun('tale', 'm', 'Rede', 'talen', 'taler', 'talene', 'Hun holdt en fin tale i bryllupet.', 'Sie hielt eine schöne Rede bei der Hochzeit.')
L.adj('lykkelig', 'glücklich', 'lykkelig', 'lykkelige', 'De er et lykkelig par.', 'Sie sind ein glückliches Paar.')
L.phrase('gå i oppfyllelse', 'in Erfüllung gehen', 'Måtte alle ønskene dine gå i oppfyllelse!', 'Mögen all deine Wünsche in Erfüllung gehen!')
L.examples([('Dere må gjerne forsyne dere!', 'Bedient euch gern!'),
            ('Du må ikke glemme å låse døra.', 'Du darfst nicht vergessen, die Tür abzuschließen.'),
            ('Du trenger ikke ta med noe.', 'Du musst nichts mitbringen.'),
            ('Pakken bør være fremme i morgen.', 'Das Paket sollte morgen ankommen.'),
            ('Vi burde ha tatt med mer vann.', 'Wir hätten mehr Wasser mitnehmen sollen.')])
L.reading('Tale i bryllupet', [('Kjære Ingrid og Tore!', 'Liebe Ingrid, lieber Tore!'),
                               ('I dag er en stor dag, og dere må gjerne være litt stolte av dere selv.', 'Heute ist ein großer Tag, und ihr dürft gern ein bisschen stolz auf euch sein.'),
                               ('Et godt råd fra en som har vært gift i tretti år: Dere må aldri legge dere sinte.', 'Ein guter Rat von jemandem, der seit dreißig Jahren verheiratet ist: Ihr dürft nie wütend ins Bett gehen.'),
                               ('Dere trenger ikke være enige om alt, men dere bør alltid snakke sammen.', 'Ihr müsst nicht in allem einig sein, aber ihr solltet immer miteinander reden.'),
                               ('Måtte dere få mange lykkelige år sammen, og måtte alle ønskene deres gå i oppfyllelse!', 'Mögt ihr viele glückliche Jahre zusammen haben, und mögen all eure Wünsche in Erfüllung gehen!'),
                               ('Skål for brudeparet!', 'Ein Prost auf das Brautpaar!')],
          [('Was dürfen Ingrid und Tore nie tun?', ['Wütend ins Bett gehen', 'Sich streiten', 'Allein reisen'], 'Wütend ins Bett gehen'),
           ('Was müssen sie nicht?', ['In allem einig sein', 'Miteinander reden', 'Stolz sein'], 'In allem einig sein'),
           ('Welche Funktion hat «Måtte dere få …»?', ['Ein feierlicher Wunsch', 'Eine Pflicht', 'Eine Vergangenheit'], 'Ein feierlicher Wunsch')])
L.cw('Du ___ ikke røyke her.', 'Du darfst hier nicht rauchen.', ['må', 'trenger', 'bør'], 'må', 'B2-maa-nyanser')
L.cw('Du ___ ikke komme hvis du er sliten.', 'Du musst nicht kommen, wenn du müde bist.', ['trenger', 'må', 'får'], 'trenger', 'B2-maa-nyanser')
L.cw('Du må ___ låne sykkelen min.', 'Du kannst gern mein Fahrrad leihen.', ['gjerne', 'ikke', 'heller'], 'gjerne', 'B2-maa-nyanser')
L.cw('___ dere få mange lykkelige år!', 'Mögt ihr viele glückliche Jahre haben!', ['Måtte', 'Må', 'Bør'], 'Måtte', 'B2-maa-nyanser')
L.cw('Vi ___ ha dratt tidligere.', 'Wir hätten früher losfahren sollen.', ['burde', 'bør', 'må'], 'burde', 'B2-maa-nyanser')
L.cw('Pakken ___ være fremme nå.', 'Das Paket sollte jetzt angekommen sein.', ['bør', 'burde ha', 'må ikke'], 'bør', 'B2-maa-nyanser')
L.pick('Was bedeutet «Du må ikke vente på meg»?', ['Du darfst nicht auf mich warten.', 'Du musst nicht auf mich warten.', 'Du sollst auf mich warten.'], 'Du darfst nicht auf mich warten.', prompt='Bedeutung', rule='B2-maa-nyanser')
L.pick('Wie sagt man höflich «Bedient euch gern»?', ['Dere må gjerne forsyne dere!', 'Dere må forsyne dere!', 'Dere trenger ikke forsyne dere.'], 'Dere må gjerne forsyne dere!', prompt='Höflichkeit', rule='B2-maa-nyanser')
L.fix('Du må ikke betale, det er gratis.', 'Du trenger ikke betale, det er gratis.', 'meaning', 'muss nicht = trenger ikke.', 'B2-maa-nyanser')
L.fix('Vi bør ha sjekket været i går.', 'Vi burde ha sjekket været i går.', 'form', 'Vergangenheit: burde ha.', 'B2-maa-nyanser')
L.fix('Måtte alle ønskene dine går i oppfyllelse!', 'Måtte alle ønskene dine gå i oppfyllelse!', 'form', 'Nach måtte: Infinitiv.', 'B2-maa-nyanser')
L.tno('Du musst nichts mitbringen.', ['Du trenger ikke ta med noe.', 'Du behøver ikke ta med noe.', 'Du trenger ikke å ta med noe.'], 'B2-maa-nyanser')
L.tno('Du darfst nicht vergessen, die Tür abzuschließen.', ['Du må ikke glemme å låse døra.', 'Du må ikke glemme å låse døren.'], 'B2-maa-nyanser')
L.tno('Du kannst dich gern hierhin setzen.', ['Du må gjerne sette deg her.', 'Du kan gjerne sette deg her.'], 'B2-maa-nyanser')
L.tde('Måtte alle ønskene deres gå i oppfyllelse!', ['Mögen all eure Wünsche in Erfüllung gehen!', 'Mögen alle eure Wünsche in Erfüllung gehen!'], 'B2-maa-nyanser')
L.word_in('Verbot', 'forbud', None, 'B2-maa-nyanser')
L.word_in('Erlaubnis', 'tillatelse', None, 'B2-maa-nyanser')
L.word_in('Rede', 'tale', None, 'B2-maa-nyanser')
L.listen('Welcher Rat wird gegeben?', 'Dere må aldri legge dere sinte.', ['Nie wütend ins Bett gehen', 'Nie lügen', 'Immer früh aufstehen'], 'Nie wütend ins Bett gehen')
L.listen('Was müssen sie nicht?', 'Dere trenger ikke være enige om alt.', ['In allem einig sein', 'Zusammen reisen', 'Viel Geld haben'], 'In allem einig sein')
L.dict('Du må gjerne låne boka mi.', 'Du kannst gern mein Buch leihen.')
L.dict('Du trenger ikke komme hvis du er syk.', 'Du musst nicht kommen, wenn du krank bist.')
L.message('Schreibe eine kurze Rede oder Karte (60–80 Wörter) für eine Hochzeit, einen runden Geburtstag oder einen Abschied in Rente. Benutze «måtte» als Wunsch, «må gjerne», «trenger ikke» und «bør».',
          ['måtte (Wunsch)', 'må gjerne', 'trenger ikke', 'bør', 'gå i oppfyllelse'],
          'Kjære Bjørn! I dag tar du farvel med jobben etter trettifem år. Du må gjerne være stolt av alt du har fått til. Fra i morgen trenger du ikke stå opp klokka seks lenger, men du bør fortsatt komme innom på fredagskaffen! Vi kommer til å savne humoren din. Måtte du få mange gode år med båten og barnebarna, og måtte alle drømmene dine gå i oppfyllelse. Skål for Bjørn!',
          ['måtte als Wunsch.', 'må gjerne / trenger ikke korrekt.', 'Feierlicher Ton.'], minWords=60)
L.speak('Du må gjerne låne den, men du må ikke miste den.', 'Du kannst ihn gern leihen, aber du darfst ihn nicht verlieren.')
L.save()

# ---------------- L03 Modale Adverbien ----------------
L = Lesson('B2-M05-L03', 'Åpenbart, angivelig, muligens: Gewissheit abstufen',
           ['Den Grad der Gewissheit mit Adverbien fein abstufen', 'Distanz zu Quellen (angivelig, visstnok) ausdrücken', 'Modale Adverbien in Sachtexten erkennen und selbst verwenden'], 'B2-M05-L02')
L.rule('B2-modaladverb', 'Modale Adverbien: Skala der Gewissheit',
       ['Sicher: utvilsomt, uten tvil, åpenbart, tydeligvis, selvsagt. – Han har utvilsomt rett.',
        'Wahrscheinlich: sannsynligvis, trolig, antakelig, nok. – Møtet blir antakelig utsatt.',
        'Möglich: kanskje, muligens, eventuelt. – Muligens kommer han i morgen. «eventuelt» heißt oft «gegebenenfalls, ggf.», nicht «eventuell»!',
        'Unwahrscheinlich: neppe, knapt, lite sannsynlig. – Det skjer neppe.',
        'Distanz zur Quelle (man hat es gehört/gelesen): angivelig, visstnok, etter sigende. – Han er angivelig millionær.',
        'Wortstellung: Diese Adverbien stehen im Mittelfeld wie ikke: Han kommer sannsynligvis ikke. Am Satzanfang folgt Inversion: Sannsynligvis kommer han ikke.'],
       table=(['Gewissheit', 'Adverbien'], [['100 %', 'utvilsomt, åpenbart, selvsagt'], ['ca. 80 %', 'sannsynligvis, trolig, antakelig'], ['ca. 50 %', 'kanskje, muligens'], ['ca. 10 %', 'neppe, knapt'], ['Quelle', 'angivelig, visstnok, etter sigende']]),
       ex=[('Hun er utvilsomt den beste kandidaten.', 'Sie ist zweifellos die beste Kandidatin.'),
           ('Huset ble angivelig solgt for 20 millioner.', 'Das Haus wurde angeblich für 20 Millionen verkauft.'),
           ('Send meg eventuelt en e-post.', 'Schick mir gegebenenfalls eine E-Mail.')],
       mistakes=[('Jeg kommer eventuelt. (gemeint: vielleicht)', 'Jeg kommer kanskje.', 'eventuelt = gegebenenfalls.'), ('Sannsynligvis han kommer ikke.', 'Sannsynligvis kommer han ikke.', 'Adverb vorn → Inversion.')])
L.word('utvilsomt', 'zweifellos', 'adv', 'Det er utvilsomt et problem.', 'Das ist zweifellos ein Problem.')
L.word('åpenbart', 'offensichtlich', 'adv', 'Han har åpenbart ikke lest e-posten.', 'Er hat offensichtlich die E-Mail nicht gelesen.')
L.word('tydeligvis', 'offenbar', 'adv', 'De har tydeligvis glemt oss.', 'Sie haben uns offenbar vergessen.')
L.word('antakelig', 'vermutlich', 'adv', 'Det blir antakelig regn.', 'Es wird vermutlich regnen.')
L.word('muligens', 'möglicherweise', 'adv', 'Muligens er det en feil.', 'Möglicherweise ist es ein Fehler.')
L.word('eventuelt', 'gegebenenfalls, ggf.', 'adv', 'Ring meg eventuelt i kveld.', 'Ruf mich ggf. heute Abend an.')
L.word('angivelig', 'angeblich', 'adv', 'Han er angivelig syk.', 'Er ist angeblich krank.')
L.word('visstnok', 'angeblich, wie man hört', 'adv', 'Restauranten skal visstnok stenge.', 'Das Restaurant soll angeblich schließen.')
L.word('knapt', 'kaum', 'adv', 'Det er knapt noen igjen.', 'Es ist kaum jemand übrig.')
L.phrase('etter sigende', 'wie man sagt, angeblich', 'Etter sigende er det fullt hver kveld.', 'Angeblich ist es jeden Abend voll.')
L.adj('åpenbar', 'offensichtlich', 'åpenbart', 'åpenbare', 'Feilen er åpenbar.', 'Der Fehler ist offensichtlich.')
L.examples([('Prosjektet blir trolig forsinket.', 'Das Projekt wird wahrscheinlich verzögert.'),
            ('Hun har tydeligvis jobbet hele natta.', 'Sie hat offenbar die ganze Nacht gearbeitet.'),
            ('Det er neppe noen hjemme nå.', 'Es ist jetzt kaum jemand zu Hause.'),
            ('Bandet skal visstnok spille i Oslo i sommer.', 'Die Band soll angeblich diesen Sommer in Oslo spielen.'),
            ('Ta med eventuelle spørsmål til møtet.', 'Bringt eventuelle Fragen zur Besprechung mit.')])
L.reading('Rykter om nytt kjøpesenter', [('Et stort kjøpesenter skal angivelig bygges ved E6 utenfor Hamar.', 'An der E6 außerhalb von Hamar soll angeblich ein großes Einkaufszentrum gebaut werden.'),
                                         ('Ifølge lokalavisen er investoren visstnok en svensk kjede.', 'Laut Lokalzeitung ist der Investor angeblich eine schwedische Kette.'),
                                         ('Kommunen har ennå ikke fått noen søknad, men det kommer sannsynligvis en før sommeren.', 'Die Gemeinde hat noch keinen Antrag erhalten, aber vermutlich kommt einer vor dem Sommer.'),
                                         ('Butikkene i sentrum er åpenbart bekymret.', 'Die Geschäfte in der Innenstadt sind offensichtlich besorgt.'),
                                         ('– Et slikt senter vil utvilsomt ta kunder fra oss, sier en butikkeier.', '– Ein solches Zentrum wird uns zweifellos Kunden wegnehmen, sagt ein Ladenbesitzer.'),
                                         ('Om senteret faktisk blir bygget, er likevel høyst usikkert.', 'Ob das Zentrum tatsächlich gebaut wird, ist dennoch höchst unsicher.')],
          [('Woher stammt die Information über den Investor?', ['Aus der Lokalzeitung', 'Von der Gemeinde', 'Vom Investor selbst'], 'Aus der Lokalzeitung'),
           ('Hat die Gemeinde schon einen Antrag?', ['Nein, noch nicht', 'Ja, seit gestern', 'Ja, seit einem Jahr'], 'Nein, noch nicht'),
           ('Warum steht «angivelig» im ersten Satz?', ['Es ist nur ein Gerücht.', 'Es ist sicher.', 'Es ist schon gebaut.'], 'Es ist nur ein Gerücht.')])
L.cw('Han er ___ syk, men jeg så ham på kafé.', 'Er ist angeblich krank, aber ich habe ihn im Café gesehen.', ['angivelig', 'utvilsomt', 'eventuelt'], 'angivelig', 'B2-modaladverb')
L.cw('Ring meg ___ i kveld.', 'Ruf mich ggf. heute Abend an.', ['eventuelt', 'utvilsomt', 'neppe'], 'eventuelt', 'B2-modaladverb')
L.cw('Det skjer ___ – det er nesten umulig.', 'Das passiert kaum – es ist fast unmöglich.', ['neppe', 'trolig', 'åpenbart'], 'neppe', 'B2-modaladverb')
L.cw('Hun er ___ den beste kandidaten.', 'Sie ist zweifellos die beste Kandidatin.', ['utvilsomt', 'muligens', 'visstnok'], 'utvilsomt', 'B2-modaladverb')
L.cw('Sannsynligvis ___ han ikke.', 'Wahrscheinlich kommt er nicht.', ['kommer', 'han kommer', 'komme'], 'kommer', 'B2-modaladverb')
L.cw('Det er ___ noen igjen.', 'Es ist kaum jemand übrig.', ['knapt', 'knapp', 'knappe'], 'knapt', 'B2-modaladverb')
L.pick('Welches Adverb drückt die größte Gewissheit aus?', ['utvilsomt', 'antakelig', 'muligens'], 'utvilsomt', prompt='Skala', rule='B2-modaladverb')
L.pick('Welches Adverb zeigt, dass man es nur gehört hat?', ['visstnok', 'åpenbart', 'sannsynligvis'], 'visstnok', prompt='Quelle', rule='B2-modaladverb')
L.fix('Jeg kommer eventuelt, men jeg vet ikke ennå. (gemeint: vielleicht)', 'Jeg kommer kanskje, men jeg vet ikke ennå.', 'meaning', 'eventuelt ≠ vielleicht.', 'B2-modaladverb')
L.fix('Trolig møtet blir utsatt.', 'Trolig blir møtet utsatt.', 'order', 'Adverb vorn → Inversion.', 'B2-modaladverb')
L.fix('Han kommer ikke sannsynligvis.', 'Han kommer sannsynligvis ikke.', 'order', 'Modaladverb vor ikke.', 'B2-modaladverb')
L.tno('Er hat offensichtlich die E-Mail nicht gelesen.', ['Han har åpenbart ikke lest e-posten.', 'Han har tydeligvis ikke lest e-posten.'], 'B2-modaladverb')
L.tno('Es wird vermutlich regnen.', ['Det blir antakelig regn.', 'Det kommer antakelig til å regne.', 'Det blir sannsynligvis regn.', 'Det blir trolig regn.'], 'B2-modaladverb')
L.tno('Möglicherweise ist es ein Fehler.', ['Muligens er det en feil.', 'Det er muligens en feil.'], 'B2-modaladverb')
L.tde('Om senteret faktisk blir bygget, er likevel høyst usikkert.', ['Ob das Zentrum tatsächlich gebaut wird, ist dennoch höchst unsicher.', 'Ob das Zentrum wirklich gebaut wird, ist trotzdem höchst unsicher.'], 'B2-modaladverb')
L.word_in('zweifellos', ['utvilsomt', 'uten tvil'], None, 'B2-modaladverb')
L.word_in('angeblich', ['angivelig', 'visstnok'], None, 'B2-modaladverb')
L.word_in('gegebenenfalls', 'eventuelt', None, 'B2-modaladverb')
L.listen('Was soll gebaut werden?', 'Et stort kjøpesenter skal angivelig bygges ved E6 utenfor Hamar.', ['Ein Einkaufszentrum', 'Eine Schule', 'Ein Krankenhaus'], 'Ein Einkaufszentrum')
L.listen('Wer ist besorgt?', 'Butikkene i sentrum er åpenbart bekymret.', ['Die Geschäfte in der Innenstadt', 'Die Gemeinde', 'Die Schweden'], 'Die Geschäfte in der Innenstadt')
L.dict('Møtet blir antakelig utsatt til neste uke.', 'Die Besprechung wird vermutlich auf nächste Woche verschoben.')
L.dict('Han er angivelig millionær.', 'Er ist angeblich Millionär.')
L.retell('Fasse den Text über das Einkaufszentrum in 5–6 Sätzen zusammen. Achte darauf, den Grad der Gewissheit genau wiederzugeben (angivelig, visstnok, sannsynligvis, utvilsomt).',
         ['angivelig', 'visstnok', 'sannsynligvis', 'åpenbart', 'usikkert'],
         'Utenfor Hamar skal det angivelig bygges et stort kjøpesenter. Investoren er visstnok en svensk kjede, men det er ikke bekreftet. Kommunen har ikke fått noen søknad ennå, men den kommer sannsynligvis før sommeren. Butikkeierne i sentrum er åpenbart bekymret og mener at senteret utvilsomt vil ta kunder fra dem. Det er likevel høyst usikkert om senteret faktisk blir bygget.',
         ['Gewissheitsgrad korrekt wiedergegeben.', 'Vollständig.', 'Wortstellung der Adverbien.'],
         text=['Et stort kjøpesenter skal angivelig bygges ved E6 utenfor Hamar.', 'Ifølge lokalavisen er investoren visstnok en svensk kjede.', 'Kommunen har ennå ikke fått noen søknad, men det kommer sannsynligvis en før sommeren.', 'Butikkene i sentrum er åpenbart bekymret.', '– Et slikt senter vil utvilsomt ta kunder fra oss, sier en butikkeier.', 'Om senteret faktisk blir bygget, er likevel høyst usikkert.'])
L.speak('Han er angivelig syk, men han kommer sannsynligvis i morgen.', 'Er ist angeblich krank, aber er kommt wahrscheinlich morgen.')
L.save()
