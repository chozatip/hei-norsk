import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Vermutungen ----------------
L = Lesson('B1-M05-L01', 'Han må ha glemt det: Vermutungen',
           ['Vermutungen über Gegenwart und Vergangenheit ausdrücken', 'Modalverben + «ha» + Partizip benutzen (må ha, kan ha)', 'Sicherheitsgrade mit nok, sikkert, visst, vel unterscheiden'], 'B1-M04-L03')
L.rule('B1-antakelse', 'Vermutungen: må ha, kan ha, nok, vel',
       ['Über jetzt: Hun må være syk. (Sie muss krank sein.) Han kan være på jobb. (Er könnte bei der Arbeit sein.)',
        'Über die Vergangenheit: Modalverb + ha + Partizip: Han må ha glemt det. (Er muss es vergessen haben.) De kan ha tatt feil buss. (Sie könnten den falschen Bus genommen haben.)',
        'Kan ikke ha = kann nicht … haben: Hun kan ikke ha sett meg.',
        'Adverbien: sikkert (sicher, sehr wahrscheinlich), nok (wohl – ziemlich sicher), vel (wohl – fragend, Bestätigung erwartend), visst (anscheinend, wie man hört), kanskje (vielleicht), muligens (möglicherweise).',
        'Beispiel: Det blir nok regn. Du er vel sulten? Han har visst flyttet.'],
       table=(['Ausdruck', 'Sicherheit', 'Deutsch'], [['må ha gjort', 'sehr hoch', 'muss … getan haben'], ['har sikkert gjort', 'hoch', 'hat sicher … getan'], ['har nok gjort', 'ziemlich', 'hat wohl … getan'], ['kan ha gjort', 'möglich', 'könnte … getan haben'], ['har visst gjort', 'Hörensagen', 'hat anscheinend … getan']]),
       ex=[('Lyset er på. De må være hjemme.', 'Das Licht ist an. Sie müssen zu Hause sein.'), ('Han svarer ikke. Han kan ha sovnet.', 'Er antwortet nicht. Er könnte eingeschlafen sein.'), ('Du er vel trøtt etter turen?', 'Du bist wohl müde nach der Reise?')],
       mistakes=[('Han må har glemt det.', 'Han må ha glemt det.', 'Nach Modalverb Infinitiv «ha».'), ('Han kan ha glemte det.', 'Han kan ha glemt det.', 'ha + Partizip.'), ('Det blir sikker regn.', 'Det blir sikkert regn.', 'Adverb: sikkert.')])
L.word('nok', 'wohl, wahrscheinlich', 'adverb', 'Hun kommer nok snart.', 'Sie kommt wohl bald.')
L.word('vel', 'wohl, doch (Bestätigung)', 'adverb', 'Du kommer vel i kveld?', 'Du kommst doch heute Abend?')
L.word('visst', 'anscheinend, wie es heißt', 'adverb', 'De har visst fått barn.', 'Sie haben anscheinend ein Kind bekommen.')
L.word('muligens', 'möglicherweise', 'adverb', 'Det er muligens en feil.', 'Das ist möglicherweise ein Fehler.')
L.word('åpenbart', 'offensichtlich', 'adverb', 'Han har åpenbart ikke lest e-posten.', 'Er hat offensichtlich die E-Mail nicht gelesen.')
L.noun('forklaring', 'm', 'Erklärung', 'forklaringen', 'forklaringer', 'forklaringene', 'Det må finnes en forklaring.', 'Es muss eine Erklärung geben.')
L.noun('antakelse', 'm', 'Annahme, Vermutung', 'antakelsen', 'antakelser', 'antakelsene', 'Det er bare en antakelse.', 'Das ist nur eine Vermutung.')
L.verb('anta', 'annehmen, vermuten', 'antar', 'antok', 'har antatt', 'Jeg antar at du er sulten.', 'Ich nehme an, dass du hungrig bist.')
L.verb('gjette', 'raten', 'gjetter', 'gjettet', 'har gjettet', 'Gjett hvem jeg møtte!', 'Rate mal, wen ich getroffen habe!')
L.examples([('Døra er låst. De må ha gått ut.', 'Die Tür ist verschlossen. Sie müssen hinausgegangen sein.'), ('Hun kan ikke ha sett meldingen min.', 'Sie kann meine Nachricht nicht gesehen haben.'),
            ('Det har visst vært en ulykke på E18.', 'Auf der E18 soll es einen Unfall gegeben haben.'), ('Jeg antar at toget er forsinket.', 'Ich nehme an, dass der Zug Verspätung hat.'), ('Det må finnes en logisk forklaring.', 'Es muss eine logische Erklärung geben.')])
L.dialog('Hvor er Anders?', 'Kollegen warten auf einen Kollegen.', ('Mona', 'Petter'), [
    ('A', 'Møtet begynte for tjue minutter siden. Hvor er Anders?', 'Die Besprechung hat vor zwanzig Minuten angefangen. Wo ist Anders?'),
    ('B', 'Han må ha glemt det. Han har mye å gjøre for tiden.', 'Er muss es vergessen haben. Er hat zurzeit viel zu tun.'),
    ('A', 'Eller han kan ha blitt syk. Han hostet mye i går.', 'Oder er könnte krank geworden sein. Er hat gestern viel gehustet.'),
    ('B', 'Det er visst mye influensa nå.', 'Es soll gerade viel Grippe herumgehen.'),
    ('A', 'Men han ville vel ha sagt fra?', 'Aber er hätte doch Bescheid gesagt?'),
    ('B', 'Sikkert. Jeg sjekker e-posten … Jo, han skrev klokka sju at han er syk. Vi har bare ikke lest den.', 'Sicher. Ich schaue in die E-Mails … Ja, er hat um sieben geschrieben, dass er krank ist. Wir haben sie nur nicht gelesen.')])
L.cw('Han svarer ikke. Han ___ ha sovnet.', 'Er antwortet nicht. Er könnte eingeschlafen sein.', ['kan', 'må å', 'skal'], 'kan', 'B1-antakelse')
L.cw('Lyset er på. De ___ være hjemme.', 'Das Licht ist an. Sie müssen zu Hause sein.', ['må', 'kan ikke', 'skulle'], 'må', 'B1-antakelse')
L.cw('Han må ha ___ det.', 'Er muss es vergessen haben.', ['glemt', 'glemte', 'glemme'], 'glemt', 'B1-antakelse')
L.cw('Du er ___ sulten etter turen?', 'Du bist doch sicher hungrig nach der Tour?', ['vel', 'visst', 'muligens'], 'vel', 'B1-antakelse')
L.cw('Det har ___ vært en ulykke på E6.', 'Auf der E6 soll es einen Unfall gegeben haben.', ['visst', 'vel', 'nok ikke'], 'visst', 'B1-antakelse')
L.cw('Hun kan ikke ___ sett meg.', 'Sie kann mich nicht gesehen haben.', ['ha', 'har', 'hadde'], 'ha', 'B1-antakelse')
L.fix('Han må har tatt bussen.', 'Han må ha tatt bussen.', 'form', 'Modalverb + ha (Infinitiv).', 'B1-antakelse')
L.fix('De kan ha reiste allerede.', 'De kan ha reist allerede.', 'form', 'ha + Partizip.', 'B1-antakelse')
L.mq('Det er sannsynlig at hun har glemt nøkkelen. (må)', ['Hun må ha glemt nøkkelen.'], 'Formuliere mit «må ha».', 'Vermutung', 'B1-antakelse')
L.mq('Det er mulig at de tok feil vei. (kan)', ['De kan ha tatt feil vei.'], 'Formuliere mit «kan ha».', 'Vermutung', 'B1-antakelse')
L.pick('Welcher Satz drückt die größte Sicherheit aus?', ['Han må ha glemt det.', 'Han kan ha glemt det.', 'Han har muligens glemt det.'], 'Han må ha glemt det.', prompt='Sicherheit', rule='B1-antakelse')
L.pick('Was bedeutet «Han har visst flyttet»?', ['Man sagt, dass er umgezogen ist.', 'Er ist sicher nicht umgezogen.', 'Er will umziehen.'], 'Man sagt, dass er umgezogen ist.', prompt='Bedeutung', rule='B1-antakelse')
L.tno('Sie muss den Zug verpasst haben.', ['Hun må ha mistet toget.', 'Hun må ha gått glipp av toget.'], 'B1-antakelse')
L.tno('Ich nehme an, dass du müde bist.', ['Jeg antar at du er trøtt.', 'Jeg antar at du er sliten.'], 'B1-antakelse')
L.tno('Es muss eine Erklärung geben.', ['Det må finnes en forklaring.', 'Det må være en forklaring.'], 'B1-antakelse')
L.tde('Hun kan ikke ha sett meldingen min.', ['Sie kann meine Nachricht nicht gesehen haben.'], 'B1-antakelse')
L.word_in('Erklärung', 'forklaring', None, 'B1-antakelse')
L.word_in('annehmen, vermuten', 'anta', None, 'B1-antakelse')
L.listen('Was vermutet Mona zuerst?', 'Eller han kan ha blitt syk. Han hostet mye i går.', ['Er könnte krank sein.', 'Er hat verschlafen.', 'Er ist im Urlaub.'], 'Er könnte krank sein.')
L.listen('Was war die Lösung?', 'Han skrev klokka sju at han er syk. Vi har bare ikke lest den.', ['Er hatte eine E-Mail geschickt.', 'Er hatte angerufen.', 'Er kam doch noch.'], 'Er hatte eine E-Mail geschickt.')
L.dict('Døra er låst. De må ha gått ut.', 'Die Tür ist verschlossen. Sie müssen hinausgegangen sein.')
L.dict('Det har visst vært en ulykke på E18.', 'Auf der E18 soll es einen Unfall gegeben haben.')
L.describe('Du kommst nach Hause: Die Tür steht offen, auf dem Tisch stehen zwei Tassen, die Katze ist weg und es riecht nach Kuchen. Stelle mindestens fünf Vermutungen an.',
           ['noen må ha', 'det kan ha vært', 'kanskje', 'sikkert', 'kan ikke ha'],
           'Døra står åpen, så noen må ha vært her. Det står to kopper på bordet, så det må ha vært to personer. Det lukter kake – mamma kan ha vært på besøk, hun har jo nøkkel. Hun har sikkert bakt eplekake. Katten kan ha løpt ut gjennom den åpne døra. Det kan ikke ha vært tyver, for ingenting mangler.',
           ['Modalverb + ha + Partizip.', 'Verschiedene Sicherheitsgrade.'])
L.speak('Han svarer ikke på telefonen. Han må ha glemt den hjemme.', 'Er geht nicht ans Telefon. Er muss es zu Hause vergessen haben.')
L.save()

# ---------------- L02 som om, tenk om ----------------
L = Lesson('B1-M05-L02', 'Som om, tenk om, hva om',
           ['Vergleiche mit «som om» (als ob) bilden', 'Hypothesen mit «tenk om» und «hva om» aufstellen', 'Über Alternativen und Möglichkeiten diskutieren'], 'B1-M05-L01')
L.rule('B1-som-om', 'som om / tenk om / hva om',
       ['som om (als ob) + meist Präteritum: Han oppfører seg som om han var sjefen. (… als wäre er der Chef.)',
        'Vergangenheit: som om + Plusquamperfekt: Hun så ut som om hun hadde sett et spøkelse.',
        'ser ut som om / høres ut som om (sieht/hört sich so an, als ob): Det ser ut som om det blir regn. (Hier reale Vermutung → Präsens möglich.)',
        'tenk om (stell dir vor, wenn): Tenk om vi vant i Lotto! / Tenk om det skjer noe! (auch: Sorge)',
        'hva om (was wäre, wenn / wie wäre es, wenn): Hva om vi tok toget i stedet? – auch Vorschlag.',
        'Kein Konjunktiv nötig: Norwegisch benutzt einfach Präteritum oder Plusquamperfekt.'],
       ex=[('Hun snakker som om hun var norsk.', 'Sie spricht, als wäre sie Norwegerin.'), ('Tenk om vi hadde bodd ved havet!', 'Stell dir vor, wir hätten am Meer gewohnt!'), ('Hva om vi flyttet til Bergen?', 'Was wäre, wenn wir nach Bergen ziehen würden?')],
       mistakes=[('Han gjør som om han er syk. (vorgetäuscht)', 'Han later som om han er syk.', 'so tun, als ob = late som (om).'), ('Tenk hvis vi vinner!', 'Tenk om vi vant! / Tenk om vi vinner!', 'Feste Wendung: tenk om.')])
L.phrase('som om', 'als ob', 'Det føles som om det var i går.', 'Es fühlt sich an, als wäre es gestern gewesen.')
L.phrase('tenk om', 'stell dir vor, wenn', 'Tenk om du hadde rett!', 'Stell dir vor, du hättest recht!')
L.phrase('hva om', 'was wäre, wenn; wie wäre es', 'Hva om vi startet på nytt?', 'Wie wäre es, wenn wir neu anfangen würden?')
L.verb('late som', 'so tun, als ob', 'later som', 'lot som', 'har latt som', 'Han lot som om han ikke så meg.', 'Er tat so, als ob er mich nicht sähe.')
L.verb('oppføre seg', 'sich benehmen', 'oppfører seg', 'oppførte seg', 'har oppført seg', 'Barna oppførte seg fint.', 'Die Kinder haben sich gut benommen.')
L.verb('føles', 'sich anfühlen', 'føles', 'føltes', 'har føltes', 'Det føles rart.', 'Es fühlt sich komisch an.')
L.noun('spøkelse', 'n', 'Gespenst', 'spøkelset', 'spøkelser', 'spøkelsene', 'Hun ble blek som et spøkelse.', 'Sie wurde blass wie ein Gespenst.')
L.noun('mulighet', 'm', 'Möglichkeit', 'muligheten', 'muligheter', 'mulighetene', 'Vi har flere muligheter.', 'Wir haben mehrere Möglichkeiten.')
L.noun('alternativ', 'n', 'Alternative', 'alternativet', 'alternativer', 'alternativene', 'Finnes det et billigere alternativ?', 'Gibt es eine günstigere Alternative?')
L.examples([('Han later som om han ikke forstår.', 'Er tut so, als würde er nicht verstehen.'), ('Det høres ut som om du er forkjølet.', 'Du klingst, als wärst du erkältet.'),
            ('Tenk om vi aldri hadde møttes!', 'Stell dir vor, wir hätten uns nie getroffen!'), ('Hva om vi spurte naboen om hjelp?', 'Wie wäre es, wenn wir den Nachbarn um Hilfe bitten würden?'), ('Det er som om tiden har stått stille her.', 'Es ist, als wäre die Zeit hier stehengeblieben.')])
L.reading('Tilbake i barndomsbyen', [('Etter tjue år kom Mari tilbake til Røros, byen der hun vokste opp.', 'Nach zwanzig Jahren kam Mari zurück nach Røros, in die Stadt, in der sie aufgewachsen war.'),
                                    ('Det var som om ingenting hadde forandret seg: de samme trehusene, den samme kirken, den samme kafeen.', 'Es war, als hätte sich nichts verändert: dieselben Holzhäuser, dieselbe Kirche, dasselbe Café.'),
                                    ('Damen bak disken så på henne som om hun kjente henne igjen.', 'Die Frau hinter der Theke sah sie an, als würde sie sie wiedererkennen.'),
                                    ('«Tenk om det er fru Haugen fra skolen», tenkte Mari. Og det var det!', '«Stell dir vor, das ist Frau Haugen aus der Schule», dachte Mari. Und so war es!'),
                                    ('De pratet i to timer, som om de hadde sett hverandre i går.', 'Sie plauderten zwei Stunden, als hätten sie sich gestern gesehen.')],
          [('Wie lange war Mari weg?', ['Zwanzig Jahre', 'Zwei Jahre', 'Zwölf Jahre'], 'Zwanzig Jahre'),
           ('Wie wirkte die Stadt auf sie?', ['Als hätte sich nichts verändert', 'Völlig neu', 'Leer und verlassen'], 'Als hätte sich nichts verändert'),
           ('Wer war die Frau im Café?', ['Ihre ehemalige Lehrerin', 'Ihre Tante', 'Eine Fremde'], 'Ihre ehemalige Lehrerin')])
L.cw('Han oppfører seg som om han ___ sjefen.', 'Er benimmt sich, als wäre er der Chef.', ['var', 'er', 'ville være'], 'var', 'B1-som-om')
L.cw('Hun så ut som om hun ___ sett et spøkelse.', 'Sie sah aus, als hätte sie ein Gespenst gesehen.', ['hadde', 'har', 'ville'], 'hadde', 'B1-som-om')
L.cw('___ om vi vant i Lotto!', 'Stell dir vor, wir würden im Lotto gewinnen!', ['Tenk', 'Hva', 'Som'], 'Tenk', 'B1-som-om')
L.cw('___ om vi tok toget i stedet?', 'Wie wäre es, wenn wir stattdessen den Zug nehmen würden?', ['Hva', 'Tenk', 'Hvis'], 'Hva', 'B1-som-om')
L.cw('Han ___ som om han ikke så meg.', 'Er tat so, als sähe er mich nicht.', ['lot', 'later', 'latt'], 'lot', 'B1-som-om')
L.cw('Det ___ rart å være tilbake.', 'Es fühlt sich komisch an, zurück zu sein.', ['føles', 'føler', 'følte seg'], 'føles', 'B1-som-om')
L.fix('Han gjør som om han sover.', 'Han later som om han sover.', 'word', 'so tun, als ob = late som (om).', 'B1-som-om')
L.fix('Hun snakker som om hun er norsk. (sie ist es nicht)', 'Hun snakker som om hun var norsk.', 'form', 'Irrealer Vergleich: Präteritum.', 'B1-som-om')
L.mq('Vi kunne kanskje sykle. (Vorschlag)', ['Hva om vi syklet?'], 'Mache einen Vorschlag mit «Hva om …?».', 'Vorschlag', 'B1-som-om')
L.tno('Er tut so, als würde er nicht verstehen.', ['Han later som om han ikke forstår.', 'Han later som han ikke forstår.'], 'B1-som-om')
L.tno('Es fühlt sich an, als wäre es gestern gewesen.', ['Det føles som om det var i går.'], 'B1-som-om')
L.tno('Stell dir vor, wir hätten uns nie getroffen!', ['Tenk om vi aldri hadde møttes!', 'Tenk om vi aldri hadde truffet hverandre!'], 'B1-som-om')
L.tde('Det er som om tiden har stått stille her.', ['Es ist, als wäre die Zeit hier stehengeblieben.', 'Es ist, als ob die Zeit hier stillgestanden hätte.'], 'B1-som-om')
L.word_in('Möglichkeit', 'mulighet', None, 'B1-som-om')
L.word_in('sich benehmen', 'oppføre seg', None, 'B1-som-om')
L.word_in('Gespenst', 'spøkelse', None, 'B1-som-om')
L.listen('Wie plauderten sie?', 'De pratet i to timer, som om de hadde sett hverandre i går.', ['Als hätten sie sich gestern gesehen', 'Sehr steif und formell', 'Nur ein paar Minuten'], 'Als hätten sie sich gestern gesehen')
L.listen('Was blieb gleich?', 'De samme trehusene, den samme kirken, den samme kafeen.', ['Holzhäuser, Kirche und Café', 'Nur die Kirche', 'Die Schule'], 'Holzhäuser, Kirche und Café')
L.dict('Tenk om vi aldri hadde møttes!', 'Stell dir vor, wir hätten uns nie getroffen!')
L.dict('Han later som om han ikke forstår.', 'Er tut so, als würde er nicht verstehen.')
L.open('«Tenk om …» – Schreibe 5–6 Sätze über ein Leben, das du dir vorstellst (anderes Land, anderer Beruf). Beginne mit «Tenk om …» und benutze mindestens einmal «som om».',
       ['tenk om', 'da ville jeg', 'hva om', 'som om'],
       'Tenk om jeg hadde vært fisker i Lofoten! Da ville jeg stått opp klokka fire hver morgen og kjørt båten ut på havet. Om vinteren ville jeg sett nordlyset fra dekket. Det høres ut som om det er et romantisk liv, men det er sikkert hardt og kaldt. Hva om jeg prøvde det i en uke i sommer? Kanskje jeg ville likt det.',
       ['Hypothesen korrekt (Präteritum/Plusquamperfekt).', 'som om richtig.'])
L.speak('Tenk om vi flyttet til Lofoten! Hva om vi prøvde det i et år?', 'Stell dir vor, wir würden auf die Lofoten ziehen! Wie wäre es, wenn wir es ein Jahr probieren würden?')
L.save()

# ---------------- L03 Höfliche Hypothesen ----------------
L = Lesson('B1-M05-L03', 'Ville det vært mulig …? Höfliche Anfragen',
           ['Sehr höfliche Bitten und Vorschläge formulieren', 'Hypothetische Formen für Höflichkeit nutzen', 'Angebote annehmen und höflich ablehnen'], 'B1-M05-L02')
L.rule('B1-hoflighet', 'Höflichkeit durch hypothetische Formen',
       ['Je «hypothetischer», desto höflicher: Kan du …? → Kunne du …? → Ville det vært mulig å …? → Hadde det vært mulig å …?',
        'Wünsche: Jeg skulle gjerne hatt … (Ich hätte gern …) – Jeg hadde tenkt å spørre om … (Ich wollte fragen, ob …)',
        'Einladungen: Kunne du tenke deg å …? (Hättest du Lust …?) – Har du lyst til å …?',
        'Höflich ablehnen: Det hadde vært hyggelig, men dessverre … / Jeg skulle gjerne ha kommet, men … / Takk, men jeg må dessverre stå over. (… muss leider passen.)',
        'Weichmacher: kanskje, litt, egentlig, bare: Jeg lurte bare på om …'],
       table=(['Direkt', 'Höflich'], [['Kan jeg få …?', 'Kunne jeg fått …?'], ['Gi meg …', 'Jeg skulle gjerne hatt …'], ['Er det mulig?', 'Ville det vært mulig?'], ['Vil du komme?', 'Kunne du tenke deg å komme?'], ['Nei.', 'Det hadde vært hyggelig, men …']]),
       ex=[('Ville det vært mulig å flytte møtet til fredag?', 'Wäre es möglich, die Besprechung auf Freitag zu verschieben?'), ('Kunne du tenke deg å bli med på konsert?', 'Hättest du Lust, mit aufs Konzert zu kommen?'), ('Det hadde vært hyggelig, men jeg har allerede planer.', 'Das wäre nett gewesen, aber ich habe schon Pläne.')],
       mistakes=[('Ville det være mulig at du hjelper?', 'Ville det vært mulig at du hjalp meg? / Kunne du hjulpet meg?', 'Hypothetische Form durchziehen.'), ('Jeg skulle gjerne ha en kaffe. (sehr höflich)', 'Jeg skulle gjerne hatt en kaffe.', 'Feste Form: skulle gjerne hatt.')])
L.phrase('kunne du tenke deg', 'hättest du Lust; könntest du dir vorstellen', 'Kunne du tenke deg å jobbe i Bergen?', 'Könntest du dir vorstellen, in Bergen zu arbeiten?')
L.phrase('stå over', 'aussetzen, passen', 'Jeg står over denne gangen.', 'Ich setze diesmal aus.')
L.phrase('jeg lurte på om', 'ich wollte fragen, ob', 'Jeg lurte på om du hadde tid i morgen.', 'Ich wollte fragen, ob du morgen Zeit hast.')
L.noun('forespørsel', 'm', 'Anfrage', 'forespørselen', 'forespørsler', 'forespørslene', 'Takk for forespørselen.', 'Danke für die Anfrage.')
L.noun('tilbud', 'n', 'Angebot', 'tilbudet', 'tilbud', 'tilbudene', 'Det er et fint tilbud.', 'Das ist ein schönes Angebot.')
L.verb('takke nei', 'dankend ablehnen', 'takker nei', 'takket nei', 'har takket nei', 'Jeg må dessverre takke nei.', 'Ich muss leider absagen.')
L.verb('takke ja', 'dankend annehmen', 'takker ja', 'takket ja', 'har takket ja', 'Hun takket ja til jobben.', 'Sie hat die Stelle angenommen.')
L.adj('hyggelig', 'nett, angenehm', 'hyggelig', 'hyggelige', 'Det var hyggelig å møte deg.', 'Es war nett, dich kennenzulernen.')
L.examples([('Jeg lurte på om du kunne hjelpe meg med flyttingen.', 'Ich wollte fragen, ob du mir beim Umzug helfen könntest.'), ('Jeg skulle gjerne hatt en time hos legen i dag.', 'Ich hätte heute gern einen Termin beim Arzt.'),
            ('Takk for tilbudet, men jeg må dessverre takke nei.', 'Danke für das Angebot, aber ich muss leider ablehnen.'), ('Hadde det passet om jeg kom litt senere?', 'Würde es passen, wenn ich etwas später käme?'), ('Det hadde vært fint om du kunne svare innen fredag.', 'Es wäre schön, wenn du bis Freitag antworten könntest.')])
L.dialog('En invitasjon', 'Ein Kollege lädt eine neue Kollegin ein.', ('Morten', 'Yasmin'), [
    ('A', 'Kunne du tenke deg å bli med på hyttetur med avdelingen i helgen?', 'Hättest du Lust, am Wochenende mit der Abteilung auf Hüttentour zu gehen?'),
    ('B', 'Å, så hyggelig! Det hadde vært gøy, men jeg har dessverre besøk fra Marokko.', 'Oh, wie nett! Das wäre schön gewesen, aber ich habe leider Besuch aus Marokko.'),
    ('A', 'Så synd. Neste gang, kanskje?', 'Wie schade. Vielleicht nächstes Mal?'),
    ('B', 'Gjerne! Forresten, jeg lurte på om du kunne vise meg det nye systemet en dag?', 'Gern! Übrigens, ich wollte fragen, ob du mir an einem Tag das neue System zeigen könntest?'),
    ('A', 'Selvfølgelig. Hadde det passet på torsdag etter lunsj?', 'Natürlich. Würde es am Donnerstag nach dem Mittagessen passen?'),
    ('B', 'Det passer perfekt. Tusen takk!', 'Das passt perfekt. Tausend Dank!')])
L.cw('Ville det ___ mulig å flytte møtet?', 'Wäre es möglich, die Besprechung zu verschieben?', ['vært', 'være', 'var'], 'vært', 'B1-hoflighet')
L.cw('Jeg skulle gjerne ___ en kopp te.', 'Ich hätte gern eine Tasse Tee.', ['hatt', 'ha', 'har'], 'hatt', 'B1-hoflighet')
L.cw('Kunne du tenke ___ å bli med?', 'Hättest du Lust mitzukommen?', ['deg', 'seg', 'du'], 'deg', 'B1-hoflighet')
L.cw('Jeg må dessverre takke ___.', 'Ich muss leider ablehnen.', ['nei', 'ja', 'ikke'], 'nei', 'B1-hoflighet')
L.cw('Jeg ___ på om du hadde tid.', 'Ich wollte fragen, ob du Zeit hast.', ['lurte', 'lurer seg', 'spurte meg'], 'lurte', 'B1-hoflighet')
L.cw('Det ___ vært hyggelig, men jeg har planer.', 'Das wäre nett gewesen, aber ich habe Pläne.', ['hadde', 'har', 'ville'], 'hadde', 'B1-hoflighet')
L.pick('Welche Bitte ist am höflichsten?', ['Ville det vært mulig å låne bilen din?', 'Kan jeg låne bilen din?', 'Lån meg bilen din.'], 'Ville det vært mulig å låne bilen din?', prompt='Höflichkeit', rule='B1-hoflighet')
L.cont('Kunne du tenke deg å komme på middag på lørdag?', 'Hättest du Lust, am Samstag zum Abendessen zu kommen?', ['Det hadde vært hyggelig, men jeg er dessverre bortreist.', 'Nei, jeg vil ikke.', 'Ja, jeg tenker meg.'], 'Det hadde vært hyggelig, men jeg er dessverre bortreist.', rule='B1-hoflighet')
L.mq('Kan du hjelpe meg?', ['Kunne du hjulpet meg?', 'Kunne du hjelpe meg?', 'Ville det vært mulig at du hjalp meg?'], 'Mache die Bitte höflicher.', 'Höflicher', 'B1-hoflighet')
L.mq('Jeg vil ha et glass vann.', ['Jeg skulle gjerne hatt et glass vann.'], 'Mache den Wunsch höflicher.', 'Höflicher', 'B1-hoflighet')
L.tno('Wäre es möglich, früher anzufangen?', ['Ville det vært mulig å begynne tidligere?', 'Hadde det vært mulig å begynne tidligere?', 'Ville det vært mulig å starte tidligere?'], 'B1-hoflighet')
L.tno('Danke für das Angebot, aber ich muss leider ablehnen.', ['Takk for tilbudet, men jeg må dessverre takke nei.'], 'B1-hoflighet')
L.tno('Würde es passen, wenn ich morgen käme?', ['Hadde det passet om jeg kom i morgen?', 'Ville det passet om jeg kom i morgen?', 'Hadde det passet hvis jeg kom i morgen?'], 'B1-hoflighet')
L.tde('Det hadde vært fint om du kunne svare innen fredag.', ['Es wäre schön, wenn du bis Freitag antworten könntest.'], 'B1-hoflighet')
L.word_in('Angebot', 'tilbud', None, 'B1-hoflighet')
L.word_in('Anfrage', 'forespørsel', None, 'B1-hoflighet')
L.listen('Warum kann Yasmin nicht mitkommen?', 'Det hadde vært gøy, men jeg har dessverre besøk fra Marokko.', ['Sie hat Besuch aus Marokko.', 'Sie ist krank.', 'Sie muss arbeiten.'], 'Sie hat Besuch aus Marokko.')
L.listen('Wann zeigt Morten ihr das System?', 'Hadde det passet på torsdag etter lunsj?', ['Donnerstag nach dem Mittagessen', 'Freitag früh', 'Am Wochenende'], 'Donnerstag nach dem Mittagessen')
L.dict('Ville det vært mulig å flytte møtet til fredag?', 'Wäre es möglich, die Besprechung auf Freitag zu verschieben?')
L.dict('Jeg lurte på om du kunne hjelpe meg med flyttingen.', 'Ich wollte fragen, ob du mir beim Umzug helfen könntest.')
L.letter('Schreibe eine sehr höfliche E-Mail an deine Chefin: Du möchtest nächsten Freitag frei nehmen (Hochzeit eines Freundes) und fragst, ob du die Stunden später nacharbeiten kannst.',
         ['jeg lurte på om', 'ville det vært mulig', 'hadde det passet', 'jeg skulle gjerne', 'med vennlig hilsen'],
         'Hei Kristin,\n\njeg lurte på om det ville vært mulig å ta fri fredag 23. mai. En god venn av meg skal gifte seg i Ålesund, og jeg skulle gjerne ha reist dit allerede fredag morgen. Jeg kan selvfølgelig jobbe inn timene. Hadde det passet om jeg jobbet to timer ekstra mandag og tirsdag uka før? Gi meg gjerne beskjed om hva du synes.\n\nMed vennlig hilsen\nDaniel',
         ['Hypothetische Höflichkeitsformen.', 'Klares Anliegen mit Angebot.'], minWords=60)
L.speak('Kunne du tenke deg å bli med på konsert på lørdag?', 'Hättest du Lust, am Samstag mit aufs Konzert zu kommen?')
L.save()
