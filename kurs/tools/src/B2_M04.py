import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bedingung durch Inversion ----------------
L = Lesson('B2-M04-L01', 'Kommer du, så kommer jeg: Bedingung ohne hvis',
           ['Bedingungssätze mit Verb an erster Stelle bilden', '«Skulle det …» für unwahrscheinliche Bedingungen verwenden', 'Hadde/Var-Inversion bei irrealen Bedingungen erkennen'], 'B2-M03-L03')
L.rule('B2-betingelse-inversjon', 'Bedingung durch Inversion',
       ['Statt «hvis» kann das Verb an den Satzanfang treten – wie im Deutschen «Kommst du, (dann) komme ich»: Kommer du, så kommer jeg.',
        'Im Hauptsatz danach steht oft «så»: Regner det, så blir vi hjemme. «så» kann auch wegfallen: Regner det, blir vi hjemme.',
        'Unwahrscheinliche Bedingung mit «skulle»: Skulle det oppstå problemer, kan du ringe meg. (Sollten Probleme auftreten, …) – typisch in formellen Texten und E-Mails.',
        'Irreale Bedingung mit «hadde» oder «var»: Hadde jeg visst det, ville jeg ha hjulpet deg. – Var jeg deg, ville jeg sagt ja.',
        'Mit Inversion steht kein «hvis» und keine Nebensatzstellung: Hadde jeg ikke vært syk … (nicht: *Hadde ikke jeg …, wenn das Subjekt ein Pronomen ist, steht es direkt nach dem Verb).'],
       table=(['mit hvis', 'mit Inversion'], [['Hvis du kommer, så kommer jeg.', 'Kommer du, så kommer jeg.'], ['Hvis det skulle regne, …', 'Skulle det regne, …'], ['Hvis jeg hadde visst det, …', 'Hadde jeg visst det, …'], ['Hvis jeg var deg, …', 'Var jeg deg, …']]),
       ex=[('Skulle du ha spørsmål, er det bare å ta kontakt.', 'Sollten Sie Fragen haben, melden Sie sich einfach.'),
           ('Hadde vi dratt tidligere, hadde vi rukket ferja.', 'Wären wir früher losgefahren, hätten wir die Fähre erreicht.'),
           ('Var jeg deg, ville jeg tatt jobben.', 'Wäre ich du, würde ich den Job nehmen.')],
       mistakes=[('Skulle du har spørsmål, …', 'Skulle du ha spørsmål, …', 'Nach skulle: Infinitiv.'), ('Hvis hadde jeg visst det, …', 'Hadde jeg visst det, …', 'Inversion ohne hvis.'), ('Hadde jeg visst det, jeg ville ha kommet.', 'Hadde jeg visst det, ville jeg ha kommet.', 'Hauptsatz nach Nebensatz: Verb zuerst.')])
L.verb('oppstå', 'entstehen, auftreten', 'oppstår', 'oppsto', 'har oppstått', 'Det har oppstått en feil.', 'Es ist ein Fehler aufgetreten.')
L.verb('rekke', 'erreichen, schaffen (zeitlich)', 'rekker', 'rakk', 'har rukket', 'Vi rakk ikke bussen.', 'Wir haben den Bus nicht erwischt.')
L.verb('ta kontakt', 'Kontakt aufnehmen, sich melden', 'tar kontakt', 'tok kontakt', 'har tatt kontakt', 'Ta gjerne kontakt hvis du lurer på noe.', 'Melde dich gern, wenn du Fragen hast.')
L.verb('angre', 'bereuen', 'angrer', 'angret', 'har angret', 'Jeg angrer ikke på noe.', 'Ich bereue nichts.')
L.noun('forsinkelse', 'm', 'Verspätung, Verzögerung', 'forsinkelsen', 'forsinkelser', 'forsinkelsene', 'Vi beklager forsinkelsen.', 'Wir bedauern die Verspätung.')
L.noun('ferje', 'm', 'Fähre', 'ferjen', 'ferjer', 'ferjene', 'Ferja går hver halvtime.', 'Die Fähre fährt jede halbe Stunde.', defSgAlt='ferja')
L.noun('vilkår', 'n', 'Bedingung, Voraussetzung', 'vilkåret', 'vilkår', 'vilkårene', 'Les vilkårene nøye.', 'Lies die Bedingungen genau.')
L.adj('ubeleilig', 'ungelegen', 'ubeleilig', 'ubeleilige', 'Beklager at jeg ringer på et ubeleilig tidspunkt.', 'Entschuldigung, dass ich zu einem ungünstigen Zeitpunkt anrufe.')
L.phrase('det er bare å', 'man muss nur …, einfach …', 'Er det noe, er det bare å si fra.', 'Wenn etwas ist, sag einfach Bescheid.')
L.phrase('si fra', 'Bescheid sagen', 'Si fra hvis du trenger hjelp.', 'Sag Bescheid, wenn du Hilfe brauchst.')
L.examples([('Blir det fint vær, griller vi.', 'Wird das Wetter schön, grillen wir.'),
            ('Skulle det oppstå forsinkelser, vil du få en SMS.', 'Sollte es zu Verspätungen kommen, bekommst du eine SMS.'),
            ('Hadde du sagt fra, kunne jeg ha hentet deg.', 'Hättest du Bescheid gesagt, hätte ich dich abholen können.'),
            ('Var det ikke for deg, hadde jeg gitt opp.', 'Wärst du nicht gewesen, hätte ich aufgegeben.'),
            ('Har du tid, så stikk innom!', 'Wenn du Zeit hast, schau vorbei!')])
L.reading('E-post fra utleieren', [('Hei, og velkommen til hytta!', 'Hallo und willkommen in der Hütte!'),
                                   ('Nøkkelen ligger i nøkkelboksen ved døra. Koden får du på SMS.', 'Der Schlüssel liegt im Schlüsselkasten an der Tür. Den Code bekommst du per SMS.'),
                                   ('Skulle strømmen gå, finner du sikringsskapet i gangen.', 'Sollte der Strom ausfallen, findest du den Sicherungskasten im Flur.'),
                                   ('Blir det kaldt, er det ved i boden.', 'Wird es kalt, ist Holz im Schuppen.'),
                                   ('Skulle det oppstå andre problemer, er det bare å ringe meg.', 'Sollten andere Probleme auftreten, ruf mich einfach an.'),
                                   ('Hadde jeg vært hjemme, ville jeg ha møtt dere selv, men jeg er dessverre i Bergen denne uka.', 'Wäre ich zu Hause, hätte ich euch selbst empfangen, aber ich bin diese Woche leider in Bergen.')],
          [('Wo ist der Schlüssel?', ['Im Schlüsselkasten an der Tür', 'Unter der Matte', 'Beim Nachbarn'], 'Im Schlüsselkasten an der Tür'),
           ('Was tun, wenn es kalt wird?', ['Holz aus dem Schuppen holen', 'Den Vermieter anrufen', 'Die Heizung reparieren'], 'Holz aus dem Schuppen holen'),
           ('Warum empfängt der Vermieter die Gäste nicht selbst?', ['Er ist in Bergen.', 'Er ist krank.', 'Er hat keine Zeit.'], 'Er ist in Bergen.')])
L.cw('___ du tid, så stikk innom!', 'Hast du Zeit, schau vorbei!', ['Har', 'Hvis', 'Hadde'], 'Har', 'B2-betingelse-inversjon')
L.cw('Skulle du ___ spørsmål, ta kontakt.', 'Solltest du Fragen haben, melde dich.', ['ha', 'har', 'hatt'], 'ha', 'B2-betingelse-inversjon')
L.cw('___ jeg visst det, ville jeg ha hjulpet deg.', 'Hätte ich das gewusst, hätte ich dir geholfen.', ['Hadde', 'Har', 'Hvis'], 'Hadde', 'B2-betingelse-inversjon')
L.cw('___ jeg deg, ville jeg tatt jobben.', 'Wäre ich du, würde ich den Job nehmen.', ['Var', 'Er', 'Blir'], 'Var', 'B2-betingelse-inversjon')
L.cw('Regner det, ___ blir vi hjemme.', 'Regnet es, bleiben wir zu Hause.', ['så', 'da så', 'hvis'], 'så', 'B2-betingelse-inversjon')
L.cw('Vi ___ ikke ferja.', 'Wir haben die Fähre nicht erreicht.', ['rakk', 'rekket', 'rukket'], 'rakk', 'B2-betingelse-inversjon')
L.mq('Hvis du kommer, så kommer jeg.', ['Kommer du, så kommer jeg.', 'Kommer du, kommer jeg.'], 'Ohne hvis, mit Inversion.', 'Inversion', 'B2-betingelse-inversjon')
L.mq('Hvis det skulle regne, avlyser vi.', ['Skulle det regne, avlyser vi.', 'Skulle det regne, så avlyser vi.'], 'Ohne hvis, mit Inversion.', 'Inversion', 'B2-betingelse-inversjon')
L.mq('Hvis jeg hadde visst det, hadde jeg ikke kommet.', ['Hadde jeg visst det, hadde jeg ikke kommet.'], 'Ohne hvis, mit Inversion.', 'Inversion', 'B2-betingelse-inversjon')
L.fix('Hvis hadde vi dratt tidligere, hadde vi rukket det.', 'Hadde vi dratt tidligere, hadde vi rukket det.', 'extra', 'Inversion ohne hvis.', 'B2-betingelse-inversjon')
L.fix('Skulle du trenger hjelp, si fra.', 'Skulle du trenge hjelp, si fra.', 'form', 'Nach skulle: Infinitiv.', 'B2-betingelse-inversjon')
L.fix('Var jeg deg, jeg ville sagt ja.', 'Var jeg deg, ville jeg sagt ja.', 'order', 'Hauptsatz: Verb vor Subjekt.', 'B2-betingelse-inversjon')
L.tno('Sollten Sie Fragen haben, melden Sie sich einfach.', ['Skulle du ha spørsmål, er det bare å ta kontakt.', 'Skulle dere ha spørsmål, er det bare å ta kontakt.', 'Skulle du ha spørsmål, ta kontakt.'], 'B2-betingelse-inversjon')
L.tno('Wird das Wetter schön, grillen wir.', ['Blir det fint vær, griller vi.', 'Blir det fint vær, så griller vi.'], 'B2-betingelse-inversjon')
L.tno('Wäre ich du, würde ich Ja sagen.', ['Var jeg deg, ville jeg sagt ja.', 'Var jeg deg, ville jeg ha sagt ja.'], 'B2-betingelse-inversjon')
L.tde('Hadde du sagt fra, kunne jeg ha hentet deg.', ['Hättest du Bescheid gesagt, hätte ich dich abholen können.'], 'B2-betingelse-inversjon')
L.word_in('Verspätung', 'forsinkelse', None, 'B2-betingelse-inversjon')
L.word_in('bereuen', 'angre', None, 'B2-betingelse-inversjon')
L.word_in('Bescheid sagen', ['si fra', 'si ifra'], None, 'B2-betingelse-inversjon')
L.listen('Was tun, wenn der Strom ausfällt?', 'Skulle strømmen gå, finner du sikringsskapet i gangen.', ['Den Sicherungskasten im Flur suchen', 'Den Vermieter anrufen', 'Kerzen anzünden'], 'Den Sicherungskasten im Flur suchen')
L.listen('Was wäre passiert?', 'Hadde vi dratt tidligere, hadde vi rukket ferja.', ['Sie hätten die Fähre erreicht.', 'Sie hätten das Auto verkauft.', 'Sie wären zu Hause geblieben.'], 'Sie hätten die Fähre erreicht.')
L.dict('Skulle det oppstå problemer, er det bare å ringe meg.', 'Sollten Probleme auftreten, ruf mich einfach an.')
L.dict('Hadde jeg visst det, ville jeg ha hjulpet deg.', 'Hätte ich das gewusst, hätte ich dir geholfen.')
L.message('Du vermietest deine Wohnung für eine Woche. Schreibe den Gästen eine Nachricht (60–80 Wörter) mit praktischen Hinweisen. Benutze mindestens drei Bedingungen ohne «hvis» (Skulle …, Blir …, Har …).',
          ['Skulle …', 'Blir det …', 'Er det …', 'det er bare å', 'si fra'],
          'Hei og velkommen! Nøkkelen henger på kroken bak døra. Blir det kaldt, kan dere skru opp varmen med termostaten i stua. Skulle vaskemaskinen ikke starte, må dere trykke to ganger på startknappen. Er dere sultne den første kvelden, ligger det en god pizzarestaurant rett rundt hjørnet. Skulle det oppstå andre problemer, er det bare å sende meg en melding. Ha et fint opphold!',
          ['Mindestens drei Inversions-Bedingungen.', 'Praktische Hinweise.', 'Freundlicher Ton.'], minWords=60)
L.speak('Skulle det oppstå problemer, er det bare å si fra.', 'Sollten Probleme auftreten, sag einfach Bescheid.')
L.save()

# ---------------- L02 Konjunktionen der Bedingung ----------------
L = Lesson('B2-M04-L02', 'Med mindre, i tilfelle, forutsatt at',
           ['Bedingungen mit «med mindre», «i tilfelle», «forutsatt at», «så lenge» und «bare» ausdrücken', 'Bedeutungsunterschiede zwischen diesen Konjunktionen erkennen', 'Bedingungen in Verträgen und Vereinbarungen formulieren'], 'B2-M04-L01')
L.rule('B2-betingelseskonj', 'Weitere Bedingungskonjunktionen',
       ['med mindre = es sei denn, außer wenn: Vi drar i morgen, med mindre det regner. (Achtung: Nach «med mindre» steht meist keine Verneinung.)',
        'i tilfelle (at) = falls, für den Fall dass: Ta med paraply i tilfelle det regner.',
        'forutsatt at = vorausgesetzt, dass: Du får lånet, forutsatt at du har fast jobb.',
        'så lenge = solange: Så lenge du betaler husleia, kan du bo her.',
        'bare = wenn nur, sofern: Det går bra, bare du er forsiktig.',
        'dersom = falls (formell, wie hvis): Dersom avtalen brytes, påløper et gebyr.',
        'Alle diese Konjunktionen leiten Nebensätze ein: Satzadverbien (ikke, alltid) stehen vor dem Verb: … med mindre han ikke kommer, … forutsatt at du alltid betaler.'],
       table=(['Konjunktion', 'Deutsch', 'Beispiel'], [['med mindre', 'es sei denn', 'Jeg kommer, med mindre jeg blir syk.'], ['i tilfelle', 'falls, für den Fall', 'Ta med jakke i tilfelle det blir kaldt.'], ['forutsatt at', 'vorausgesetzt', 'Vi bygger, forutsatt at vi får lov.'], ['så lenge', 'solange', 'Så lenge du er her, er jeg glad.'], ['dersom', 'falls (formell)', 'Dersom du ikke betaler, …']]),
       ex=[('Kampen spilles, med mindre banen er frosset.', 'Das Spiel findet statt, es sei denn, der Platz ist gefroren.'),
           ('Jeg tar med ekstra mat i tilfelle vi blir sultne.', 'Ich nehme extra Essen mit, falls wir hungrig werden.'),
           ('Du kan låne bilen, forutsatt at du fyller tanken.', 'Du kannst das Auto leihen, vorausgesetzt, du tankst voll.')],
       mistakes=[('Vi drar, med mindre det ikke regner.', 'Vi drar, med mindre det regner.', 'med mindre = es sei denn; keine doppelte Verneinung.'), ('… forutsatt at du betaler alltid.', '… forutsatt at du alltid betaler.', 'Nebensatz: Adverb vor Verb.')])
L.word('dersom', 'falls (formell)', 'konj', 'Dersom du ikke kan komme, må du gi beskjed.', 'Falls du nicht kommen kannst, musst du Bescheid geben.')
L.phrase('med mindre', 'es sei denn', 'Jeg kommer, med mindre jeg blir syk.', 'Ich komme, es sei denn, ich werde krank.')
L.phrase('i tilfelle', 'falls, für den Fall', 'Ta med lommelykt i tilfelle strømmen går.', 'Nimm eine Taschenlampe mit, falls der Strom ausfällt.')
L.phrase('forutsatt at', 'vorausgesetzt, dass', 'Vi kommer, forutsatt at vi får fri.', 'Wir kommen, vorausgesetzt, wir bekommen frei.')
L.phrase('så lenge', 'solange', 'Så lenge vi holder sammen, går det bra.', 'Solange wir zusammenhalten, geht es gut.')
L.verb('påløpe', 'anfallen (Kosten)', 'påløper', 'påløp', 'har påløpt', 'Det påløper et gebyr på 50 kroner.', 'Es fällt eine Gebühr von 50 Kronen an.')
L.verb('bryte', 'brechen', 'bryter', 'brøt', 'har brutt', 'Han brøt avtalen.', 'Er hat die Vereinbarung gebrochen.')
L.verb('forplikte seg', 'sich verpflichten', 'forplikter seg', 'forpliktet seg', 'har forpliktet seg', 'Leietakeren forplikter seg til å holde orden.', 'Der Mieter verpflichtet sich, Ordnung zu halten.')
L.noun('gebyr', 'n', 'Gebühr', 'gebyret', 'gebyrer', 'gebyrene', 'Gebyret er 200 kroner.', 'Die Gebühr beträgt 200 Kronen.')
L.noun('leietaker', 'm', 'Mieter(in)', 'leietakeren', 'leietakere', 'leietakerne', 'Leietakeren betaler strøm selv.', 'Der Mieter zahlt den Strom selbst.')
L.noun('kontrakt', 'm', 'Vertrag', 'kontrakten', 'kontrakter', 'kontraktene', 'Vi skrev under kontrakten i går.', 'Wir haben den Vertrag gestern unterschrieben.')
L.examples([('Turen går som planlagt, med mindre det blir storm.', 'Die Tour findet wie geplant statt, es sei denn, es gibt Sturm.'),
            ('Jeg skriver ned nummeret ditt i tilfelle mobilen dør.', 'Ich schreibe deine Nummer auf, falls das Handy ausgeht.'),
            ('Dersom leien ikke betales innen fristen, påløper det renter.', 'Falls die Miete nicht innerhalb der Frist gezahlt wird, fallen Zinsen an.'),
            ('Du kan bli så lenge du vil.', 'Du kannst bleiben, solange du willst.'),
            ('Det går fint, bare du sier fra i god tid.', 'Das geht in Ordnung, sofern du rechtzeitig Bescheid sagst.')])
L.reading('Fra en leiekontrakt', [('§ 4 Leie: Leien er 12 000 kroner per måned og betales innen den 1. hver måned.', '§ 4 Miete: Die Miete beträgt 12 000 Kronen pro Monat und ist bis zum 1. jedes Monats zu zahlen.'),
                                  ('Dersom leien ikke er betalt innen fristen, påløper et gebyr på 250 kroner.', 'Falls die Miete nicht innerhalb der Frist bezahlt ist, fällt eine Gebühr von 250 Kronen an.'),
                                  ('§ 5 Dyrehold: Dyrehold er ikke tillatt, med mindre utleier har gitt skriftlig samtykke.', '§ 5 Tierhaltung: Tierhaltung ist nicht erlaubt, es sei denn, der Vermieter hat schriftlich zugestimmt.'),
                                  ('§ 6 Fremleie: Leietaker kan fremleie leiligheten, forutsatt at utleier godkjenner det.', '§ 6 Untervermietung: Der Mieter darf die Wohnung untervermieten, vorausgesetzt, der Vermieter genehmigt es.'),
                                  ('§ 7 Oppsigelse: Så lenge kontrakten løper, har begge parter tre måneders oppsigelsestid.', '§ 7 Kündigung: Solange der Vertrag läuft, haben beide Parteien eine Kündigungsfrist von drei Monaten.')],
          [('Wann kostet es eine Gebühr?', ['Wenn die Miete zu spät gezahlt wird', 'Wenn man ein Haustier hat', 'Wenn man kündigt'], 'Wenn die Miete zu spät gezahlt wird'),
           ('Darf man eine Katze halten?', ['Nur mit schriftlicher Zustimmung des Vermieters', 'Ja, immer', 'Nein, nie'], 'Nur mit schriftlicher Zustimmung des Vermieters'),
           ('Wie lang ist die Kündigungsfrist?', ['Drei Monate', 'Ein Monat', 'Sechs Monate'], 'Drei Monate')])
L.cw('Vi drar i morgen, ___ det regner.', 'Wir fahren morgen, es sei denn, es regnet.', ['med mindre', 'i tilfelle', 'så lenge'], 'med mindre', 'B2-betingelseskonj')
L.cw('Ta med paraply ___ det regner.', 'Nimm einen Schirm mit, falls es regnet.', ['i tilfelle', 'med mindre', 'så lenge'], 'i tilfelle', 'B2-betingelseskonj')
L.cw('Du får lånet, ___ du har fast jobb.', 'Du bekommst den Kredit, vorausgesetzt, du hast eine feste Stelle.', ['forutsatt at', 'med mindre', 'i stedet for'], 'forutsatt at', 'B2-betingelseskonj')
L.cw('___ du bor her, må du følge reglene.', 'Solange du hier wohnst, musst du die Regeln befolgen.', ['Så lenge', 'Med mindre', 'I tilfelle'], 'Så lenge', 'B2-betingelseskonj')
L.cw('___ leien ikke betales, påløper et gebyr.', 'Falls die Miete nicht gezahlt wird, fällt eine Gebühr an.', ['Dersom', 'Derfor', 'Dessuten'], 'Dersom', 'B2-betingelseskonj')
L.cw('Han ___ avtalen.', 'Er hat die Vereinbarung gebrochen.', ['brøt', 'brutte', 'brytet'], 'brøt', 'B2-betingelseskonj')
L.pick('Was bedeutet: «Jeg kommer, med mindre jeg må jobbe»?', ['Ich komme, außer ich muss arbeiten.', 'Ich komme, weil ich arbeiten muss.', 'Ich komme nicht, wenn ich nicht arbeiten muss.'], 'Ich komme, außer ich muss arbeiten.', prompt='Bedeutung', rule='B2-betingelseskonj')
L.pick('Welche Konjunktion passt in einen Vertrag?', ['dersom', 'bare', 'kommer du'], 'dersom', prompt='Register', rule='B2-betingelseskonj')
L.fix('Vi drar, med mindre det ikke regner.', 'Vi drar, med mindre det regner.', 'extra', 'Keine doppelte Verneinung nach med mindre.', 'B2-betingelseskonj')
L.fix('Du kan bli, forutsatt at du hjelper alltid til.', 'Du kan bli, forutsatt at du alltid hjelper til.', 'order', 'Nebensatz: Adverb vor Verb.', 'B2-betingelseskonj')
L.fix('Ta med jakke i tilfelle at det blir kaldt i morgen og.', 'Ta med jakke i tilfelle det blir kaldt i morgen.', 'extra', 'Überflüssiges «og» am Ende.', 'B2-betingelseskonj')
L.tno('Ich komme, es sei denn, ich werde krank.', ['Jeg kommer, med mindre jeg blir syk.'], 'B2-betingelseskonj')
L.tno('Nimm eine Taschenlampe mit, falls der Strom ausfällt.', ['Ta med lommelykt i tilfelle strømmen går.', 'Ta med en lommelykt i tilfelle strømmen går.'], 'B2-betingelseskonj')
L.tno('Du kannst bleiben, solange du willst.', ['Du kan bli så lenge du vil.'], 'B2-betingelseskonj')
L.tde('Du kan låne bilen, forutsatt at du fyller tanken.', ['Du kannst das Auto leihen, vorausgesetzt, du tankst voll.', 'Du kannst das Auto leihen, vorausgesetzt, dass du volltankst.'], 'B2-betingelseskonj')
L.word_in('Gebühr', 'gebyr', None, 'B2-betingelseskonj')
L.word_in('Mieter', 'leietaker', None, 'B2-betingelseskonj')
L.word_in('Vertrag', ['kontrakt', 'avtale'], None, 'B2-betingelseskonj')
L.listen('Wann findet die Tour nicht statt?', 'Turen går som planlagt, med mindre det blir storm.', ['Bei Sturm', 'Bei Regen', 'Bei Schnee'], 'Bei Sturm')
L.listen('Wie hoch ist die Gebühr?', 'Dersom leien ikke er betalt innen fristen, påløper et gebyr på 250 kroner.', ['250 Kronen', '25 Kronen', '2500 Kronen'], '250 Kronen')
L.dict('Vi kommer, forutsatt at vi får fri.', 'Wir kommen, vorausgesetzt, wir bekommen frei.')
L.dict('Ta med jakke i tilfelle det blir kaldt.', 'Nimm eine Jacke mit, falls es kalt wird.')
L.open('Du leihst einem Freund dein Auto, deine Wohnung oder dein Boot. Schreibe 5 Bedingungen (je ein Satz) mit med mindre, i tilfelle, forutsatt at, så lenge und dersom.',
       ['med mindre', 'i tilfelle', 'forutsatt at', 'så lenge', 'dersom'],
       '1. Du kan låne båten, forutsatt at du bruker redningsvest. 2. Så lenge du er på fjorden, må du holde deg nær land. 3. Ta med mobilen i tilfelle motoren stopper. 4. Dersom det blir sterk vind, må du komme tilbake med en gang. 5. Lever båten innen klokka seks, med mindre vi har avtalt noe annet.',
       ['Alle fünf Konjunktionen.', 'Nebensatzstellung.'])
L.speak('Du kan låne bilen, forutsatt at du fyller tanken.', 'Du kannst das Auto leihen, vorausgesetzt, du tankst voll.')
L.save()

# ---------------- L03 Gemischte irreale Bedingungen ----------------
L = Lesson('B2-M04-L03', 'Hadde jeg lært det før … gemischte Zeitebenen',
           ['Irreale Bedingungen mit gemischten Zeitebenen bilden', 'Vergangene Ursache mit gegenwärtiger Folge (und umgekehrt) ausdrücken', 'Bedauern und Kritik nuanciert formulieren'], 'B2-M04-L02')
L.rule('B2-blandet-irreal', 'Gemischte irreale Bedingungen',
       ['Bedingung in der Vergangenheit, Folge jetzt: Hvis jeg hadde tatt utdanning, ville jeg hatt en bedre jobb nå. (Hätte ich studiert, hätte ich jetzt einen besseren Job.)',
        'Bedingung jetzt (allgemein), Folge in der Vergangenheit: Hvis jeg ikke var så redd for å fly, ville jeg ha reist til Australia i fjor.',
        'Formen: Vergangenheit irreal = hadde + Partizip; Gegenwart irreal = Präteritum (var, hadde, kunne). Folge jetzt = ville + Infinitiv / ville + hatt; Folge Vergangenheit = ville ha + Partizip oder hadde + Partizip.',
        'Bedauern: Hadde jeg bare … (Hätte ich nur …): Hadde jeg bare hørt på deg! – Om jeg bare kunne fly!',
        'Kritik: Du skulle ha sagt fra! (Du hättest Bescheid sagen sollen!) – Du burde ha spurt først.'],
       table=(['Bedingung', 'Folge', 'Beispiel'], [['Vergangenheit', 'jetzt', 'Hadde jeg spart, ville jeg vært rik nå.'], ['jetzt', 'Vergangenheit', 'Var jeg modigere, ville jeg ha sagt noe.'], ['Vergangenheit', 'Vergangenheit', 'Hadde du ringt, hadde jeg kommet.'], ['Bedauern', '–', 'Hadde jeg bare visst det!'], ['Kritik', '–', 'Du skulle ha spurt meg.']]),
       ex=[('Hvis vi hadde kjøpt leiligheten i 2015, ville vi vært millionærer nå.', 'Hätten wir die Wohnung 2015 gekauft, wären wir jetzt Millionäre.'),
           ('Hvis han ikke var så sta, ville han ha bedt om hjelp for lenge siden.', 'Wäre er nicht so stur, hätte er schon längst um Hilfe gebeten.'),
           ('Hadde jeg bare hørt på deg!', 'Hätte ich nur auf dich gehört!')],
       mistakes=[('Hvis jeg har tatt utdanning, ville jeg hatt bedre jobb.', 'Hvis jeg hadde tatt utdanning, ville jeg hatt bedre jobb.', 'Irreale Vergangenheit: hadde + Partizip.'), ('Du skulle sagt fra! (Vergangenheit)', 'Du skulle ha sagt fra!', 'Kritik an Vergangenem: skulle ha + Partizip.')])
L.adj('sta', 'stur', 'sta', 'sta', 'Han er sta som et esel.', 'Er ist stur wie ein Esel.')
L.adj('modig', 'mutig', 'modig', 'modige', 'Det var modig av deg.', 'Das war mutig von dir.')
L.verb('spare', 'sparen', 'sparer', 'sparte', 'har spart', 'Vi sparer til ny bil.', 'Wir sparen auf ein neues Auto.')
L.verb('gå glipp av', 'verpassen', 'går glipp av', 'gikk glipp av', 'har gått glipp av', 'Jeg gikk glipp av konserten.', 'Ich habe das Konzert verpasst.')
L.verb('be om', 'bitten um', 'ber om', 'ba om', 'har bedt om', 'Hun ba om unnskyldning.', 'Sie bat um Entschuldigung.')
L.mass('anger', 'm', 'Reue', 'Han følte stor anger.', 'Er empfand große Reue.')
L.noun('sjanse', 'm', 'Chance', 'sjansen', 'sjanser', 'sjansene', 'Det var en gylden sjanse.', 'Das war eine goldene Chance.')
L.noun('utdanning', 'm', 'Ausbildung, Studium', 'utdanningen', 'utdanninger', 'utdanningene', 'Utdanning er gratis i Norge.', 'Ausbildung ist in Norwegen kostenlos.')
L.phrase('for lenge siden', 'vor langer Zeit, längst', 'Det burde vært gjort for lenge siden.', 'Das hätte längst gemacht werden sollen.')
L.phrase('om jeg bare', 'wenn ich nur', 'Om jeg bare hadde mer tid!', 'Wenn ich nur mehr Zeit hätte!')
L.examples([('Hadde jeg lært norsk som barn, ville jeg snakket uten aksent nå.', 'Hätte ich als Kind Norwegisch gelernt, würde ich jetzt ohne Akzent sprechen.'),
            ('Var jeg ikke så sjenert, ville jeg ha snakket med henne på festen.', 'Wäre ich nicht so schüchtern, hätte ich auf dem Fest mit ihr gesprochen.'),
            ('Du skulle ha sett ansiktet hans!', 'Du hättest sein Gesicht sehen sollen!'),
            ('Vi burde ha bestilt bord.', 'Wir hätten einen Tisch reservieren sollen.'),
            ('Om jeg bare kunne spole tiden tilbake!', 'Wenn ich nur die Zeit zurückdrehen könnte!')])
L.dialog('Etter jobbintervjuet', 'Zwei Freundinnen sprechen nach einem missglückten Vorstellungsgespräch.', ('Mia', 'Hanne'), [
    ('A', 'Det gikk dårlig. Hadde jeg bare forberedt meg bedre!', 'Es lief schlecht. Hätte ich mich nur besser vorbereitet!'),
    ('B', 'Hva skjedde?', 'Was ist passiert?'),
    ('A', 'De spurte om Excel. Hvis jeg hadde tatt det kurset i fjor, ville jeg hatt svar nå.', 'Sie fragten nach Excel. Hätte ich letztes Jahr den Kurs gemacht, hätte ich jetzt eine Antwort.'),
    ('B', 'Du skulle ha sagt at du lærer fort.', 'Du hättest sagen sollen, dass du schnell lernst.'),
    ('A', 'Jeg vet. Hvis jeg ikke var så nervøs av meg, ville jeg ha tenkt på det.', 'Ich weiß. Wäre ich nicht so ein nervöser Mensch, hätte ich daran gedacht.'),
    ('B', 'Neste gang går det bedre. Og det finnes andre sjanser.', 'Nächstes Mal läuft es besser. Und es gibt andere Chancen.')])
L.cw('Hvis jeg ___ spart, ville jeg vært rik nå.', 'Hätte ich gespart, wäre ich jetzt reich.', ['hadde', 'har', 'skulle'], 'hadde', 'B2-blandet-irreal')
L.cw('Hvis han ikke ___ så sta, ville han ha bedt om hjelp.', 'Wäre er nicht so stur, hätte er um Hilfe gebeten.', ['var', 'er', 'hadde vært i morgen'], 'var', 'B2-blandet-irreal')
L.cw('Du skulle ___ sagt fra!', 'Du hättest Bescheid sagen sollen!', ['ha', 'har', 'hatt'], 'ha', 'B2-blandet-irreal')
L.cw('Hadde jeg ___ hørt på deg!', 'Hätte ich nur auf dich gehört!', ['bare', 'heller', 'også'], 'bare', 'B2-blandet-irreal')
L.cw('Jeg gikk glipp ___ konserten.', 'Ich habe das Konzert verpasst.', ['av', 'på', 'for'], 'av', 'B2-blandet-irreal')
L.cw('Hun ___ om unnskyldning.', 'Sie bat um Entschuldigung.', ['ba', 'bedte', 'bad om'], 'ba', 'B2-blandet-irreal')
L.mq('Jeg tok ikke utdanning. Nå har jeg ikke en god jobb.', ['Hvis jeg hadde tatt utdanning, ville jeg hatt en god jobb nå.', 'Hadde jeg tatt utdanning, ville jeg hatt en god jobb nå.', 'Hvis jeg hadde tatt utdanning, hadde jeg hatt en god jobb nå.'], 'Verbinde zu einem irrealen Bedingungssatz.', 'Irreal', 'B2-blandet-irreal')
L.mq('Jeg er redd for å fly. Derfor reiste jeg ikke til Australia.', ['Hvis jeg ikke var redd for å fly, ville jeg ha reist til Australia.', 'Var jeg ikke redd for å fly, ville jeg ha reist til Australia.', 'Hvis jeg ikke var redd for å fly, hadde jeg reist til Australia.'], 'Verbinde zu einem irrealen Bedingungssatz.', 'Irreal', 'B2-blandet-irreal')
L.fix('Hvis jeg har visst det, ville jeg kommet.', 'Hvis jeg hadde visst det, ville jeg kommet.', 'form', 'Irreal Vergangenheit: hadde visst.', 'B2-blandet-irreal')
L.fix('Du burde spurt meg i går.', 'Du burde ha spurt meg i går.', 'missing', 'Vergangenheit: burde ha + Partizip.', 'B2-blandet-irreal')
L.fix('Hvis jeg er rikere, ville jeg kjøpt huset.', 'Hvis jeg var rikere, ville jeg kjøpt huset.', 'form', 'Irreal Gegenwart: Präteritum.', 'B2-blandet-irreal')
L.tno('Hätte ich nur auf dich gehört!', ['Hadde jeg bare hørt på deg!', 'Om jeg bare hadde hørt på deg!'], 'B2-blandet-irreal')
L.tno('Wir hätten einen Tisch reservieren sollen.', ['Vi burde ha bestilt bord.', 'Vi skulle ha bestilt bord.'], 'B2-blandet-irreal')
L.tno('Wenn ich nur mehr Zeit hätte!', ['Om jeg bare hadde mer tid!', 'Hvis jeg bare hadde mer tid!', 'Hadde jeg bare mer tid!'], 'B2-blandet-irreal')
L.tde('Hadde jeg lært norsk som barn, ville jeg snakket uten aksent nå.', ['Hätte ich als Kind Norwegisch gelernt, würde ich jetzt ohne Akzent sprechen.', 'Hätte ich als Kind Norwegisch gelernt, spräche ich jetzt ohne Akzent.'], 'B2-blandet-irreal')
L.word_in('stur', 'sta', None, 'B2-blandet-irreal')
L.word_in('verpassen', ['gå glipp av', 'gå glipp'], None, 'B2-blandet-irreal')
L.word_in('Chance', 'sjanse', None, 'B2-blandet-irreal')
L.listen('Was bereut Mia?', 'Det gikk dårlig. Hadde jeg bare forberedt meg bedre!', ['Dass sie sich nicht besser vorbereitet hat', 'Dass sie zu spät kam', 'Dass sie zu viel gesagt hat'], 'Dass sie sich nicht besser vorbereitet hat')
L.listen('Wonach wurde gefragt?', 'De spurte om Excel.', ['Nach Excel', 'Nach dem Gehalt', 'Nach ihrer Familie'], 'Nach Excel')
L.dict('Hadde jeg bare hørt på deg!', 'Hätte ich nur auf dich gehört!')
L.dict('Du skulle ha sett ansiktet hans!', 'Du hättest sein Gesicht sehen sollen!')
L.essay('Wenn du eine wichtige Entscheidung in deinem Leben anders getroffen hättest – wie sähe dein Leben heute aus? Schreibe 100–120 Wörter. Benutze mindestens drei irreale Bedingungen mit gemischten Zeitebenen und einen Ausdruck des Bedauerns (Hadde jeg bare …).',
        ['hadde + Partizip', 'ville + Infinitiv … nå', 'Hadde jeg bare …', 'burde ha', 'for lenge siden'],
        'For femten år siden fikk jeg tilbud om å studere i Bergen, men jeg ble hjemme i Tyskland. Hvis jeg hadde takket ja, ville jeg sannsynligvis bodd i Norge i dag. Da ville jeg snakket flytende norsk nå og kanskje jobbet som ingeniør i oljebransjen. Hvis jeg ikke var så glad i familien min, ville jeg nok ha reist uansett. Men da hadde jeg ikke møtt kona mi, og vi hadde ikke hatt de to fantastiske barna våre. Noen ganger tenker jeg: Hadde jeg bare vært litt modigere! Men egentlig angrer jeg ikke. Jeg lærer jo norsk nå – bedre sent enn aldri.',
        ['Mindestens drei gemischte irreale Bedingungen.', 'Korrekte Formen.', 'Bedauern ausgedrückt.'], minWords=100)
L.speak('Hvis jeg hadde tatt det kurset, ville jeg hatt svar nå.', 'Hätte ich den Kurs gemacht, hätte ich jetzt eine Antwort.')
L.save()
