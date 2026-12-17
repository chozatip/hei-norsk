import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

INFO = ['Dieses Modul ist wie eine Abschlussprüfung B2 aufgebaut – ähnlich wie «Norskprøven» auf B2-Niveau: Lesen, Hören, Grammatik und Wortschatz, Schreiben und Sprechen.',
        'Ziel: mindestens 80 % in der Lernkontrolle. Schreiben und Sprechen bewertest du selbst mit Musterantwort und Kriterien.',
        'Nichts ist gesperrt – du kannst jeden Teil wiederholen. Danach findest du im Bereich «Kurs» die große Niveauprüfung B2.',
        'Wichtig: Das ist eine Übung und kein offizielles GER-Zertifikat.']

# ---------------- L01 Lesen und Hören ----------------
L = Lesson('B2-M34-L01', 'Abschlussprüfung B2: Lesing og lytting',
           ['Lese- und Hörverstehen auf B2-Niveau prüfen', 'Argumentierende Texte, Berichte und Interviews im Detail verstehen'], 'B2-M33-L03', kind='review')
L.text('So funktioniert die Abschlussprüfung B2', INFO)
L.reading('Lesen 1: Kronikk – Fire dagers arbeidsuke?', [
    ('Flere norske bedrifter har de siste årene testet en arbeidsuke på fire dager uten lønnskutt.', 'Mehrere norwegische Unternehmen haben in den letzten Jahren eine Vier-Tage-Woche ohne Lohnkürzung getestet.'),
    ('Tilhengerne viser til at de ansatte blir mindre slitne, og at produktiviteten i mange tilfeller holder seg stabil.', 'Die Befürworter verweisen darauf, dass die Beschäftigten weniger erschöpft sind und die Produktivität in vielen Fällen stabil bleibt.'),
    ('Riktignok er resultatene lovende, men forsøkene er gjort i små bedrifter, ofte innen IT og rådgivning.', 'Die Ergebnisse sind zwar vielversprechend, aber die Versuche wurden in kleinen Firmen gemacht, oft in IT und Beratung.'),
    ('I helsevesenet, der noen alltid må være på jobb, ville en kortere uke kreve flere ansatte, og det har vi verken penger eller folk til.', 'Im Gesundheitswesen, wo immer jemand bei der Arbeit sein muss, würde eine kürzere Woche mehr Personal erfordern, und dafür haben wir weder Geld noch Leute.'),
    ('Jeg mener derfor at vi bør eksperimentere videre, men det er for tidig å innføre fire dagers uke som en ordning for alle.', 'Ich meine daher, dass wir weiter experimentieren sollten, aber es ist zu früh, die Vier-Tage-Woche als Regelung für alle einzuführen.'),
    ('Skulle forsøkene vise gode resultater også i større virksomheter, er jeg villig til å endre mening.', 'Sollten die Versuche auch in größeren Betrieben gute Ergebnisse zeigen, bin ich bereit, meine Meinung zu ändern.')],
    [('Was ist die Haltung des Autors?', ['Weiter testen, aber noch nicht für alle einführen', 'Sofort für alle einführen', 'Die Versuche sofort stoppen'], 'Weiter testen, aber noch nicht für alle einführen'),
     ('Welche Schwäche der Versuche nennt der Autor?', ['Sie fanden vor allem in kleinen Firmen statt.', 'Die Löhne wurden gekürzt.', 'Die Mitarbeiter waren unzufrieden.'], 'Sie fanden vor allem in kleinen Firmen statt.'),
     ('Warum ist das Gesundheitswesen ein Problem?', ['Es bräuchte mehr Personal, das fehlt.', 'Dort will niemand weniger arbeiten.', 'Dort gibt es schon eine Vier-Tage-Woche.'], 'Es bräuchte mehr Personal, das fehlt.'),
     ('Wann würde der Autor seine Meinung ändern?', ['Wenn auch größere Betriebe gute Ergebnisse zeigen', 'Wenn die Regierung es verlangt', 'Nie'], 'Wenn auch größere Betriebe gute Ergebnisse zeigen')])
L.reading('Lesen 2: Rapport om lesevaner', [
    ('En ny undersøkelse viser at andelen unge som leser bøker på fritiden, har sunket fra 45 prosent i 2010 til 29 prosent i fjor.', 'Eine neue Studie zeigt, dass der Anteil junger Menschen, die in der Freizeit Bücher lesen, von 45 Prozent im Jahr 2010 auf 29 Prozent im letzten Jahr gesunken ist.'),
    ('Samtidig har tiden de bruker på korte videoer, økt kraftig.', 'Gleichzeitig ist die Zeit, die sie mit kurzen Videos verbringen, stark gestiegen.'),
    ('Forskerne understreker at undersøkelsen ikke viser at videoene er årsaken til nedgangen.', 'Die Forschenden betonen, dass die Studie nicht zeigt, dass die Videos die Ursache für den Rückgang sind.'),
    ('Lydbøker er imidlertid blitt mer populære, og tar man dem med, er nedgangen mindre dramatisk.', 'Hörbücher sind allerdings beliebter geworden, und rechnet man sie mit, ist der Rückgang weniger dramatisch.'),
    ('Rapporten anbefaler at skolene gir elevene mer tid til fri lesing i skoletiden.', 'Der Bericht empfiehlt, dass die Schulen den Schülern mehr Zeit für freies Lesen während der Schulzeit geben.')],
    [('Wie hat sich das Bücherlesen entwickelt?', ['Von 45 % auf 29 % gesunken', 'Von 29 % auf 45 % gestiegen', 'Stabil geblieben'], 'Von 45 % auf 29 % gesunken'),
     ('Was sagen die Forschenden über die Videos?', ['Man kann nicht sagen, dass sie die Ursache sind.', 'Sie sind eindeutig die Ursache.', 'Sie fördern das Lesen.'], 'Man kann nicht sagen, dass sie die Ursache sind.'),
     ('Welche Rolle spielen Hörbücher?', ['Mit ihnen ist der Rückgang kleiner.', 'Sie werden weniger genutzt.', 'Sie wurden nicht untersucht.'], 'Mit ihnen ist der Rückgang kleiner.'),
     ('Was empfiehlt der Bericht?', ['Mehr Zeit für freies Lesen in der Schule', 'Videos in der Schule verbieten', 'Mehr Hausaufgaben'], 'Mehr Zeit für freies Lesen in der Schule')])
L.listen('Hören 1: Was ist die Hauptaussage?', 'Ifølge en fersk rapport vil boligprisene trolig flate ut i år, men det er store forskjeller mellom byene.', ['Die Preise steigen wohl kaum noch, mit regionalen Unterschieden.', 'Die Preise fallen überall stark.', 'Die Preise verdoppeln sich.'], 'Die Preise steigen wohl kaum noch, mit regionalen Unterschieden.')
L.listen('Hören 2: Wie reagiert die Sprecherin?', 'Jeg skjønner poenget ditt, men jeg er bare delvis enig. Prisen er ikke det eneste som teller.', ['Sie stimmt nur teilweise zu.', 'Sie stimmt völlig zu.', 'Sie lehnt alles ab.'], 'Sie stimmt nur teilweise zu.')
L.listen('Hören 3: Was wurde beschlossen?', 'Etter en lang debatt vedtok kommunestyret å bygge den nye skolen, med mindre fylket trekker tilbake tilskuddet.', ['Die Schule wird gebaut, außer der Zuschuss fällt weg.', 'Die Schule wird nicht gebaut.', 'Die Entscheidung wurde verschoben.'], 'Die Schule wird gebaut, außer der Zuschuss fällt weg.')
L.listen('Hören 4: Was meint der Sprecher?', 'Hvis jeg hadde visst hvor mye arbeid det var, ville jeg nok ikke ha sagt ja.', ['Er hätte nicht zugesagt, wenn er es gewusst hätte.', 'Er freut sich über die Arbeit.', 'Er hat abgesagt.'], 'Er hätte nicht zugesagt, wenn er es gewusst hätte.')
L.listen('Hören 5: Was bittet der Kunde?', 'Jeg viser til reklamasjonen min fra forrige uke. Vaskemaskinen lekker fortsatt, og jeg ber om at dere bytter den.', ['Um einen Austausch der Waschmaschine', 'Um eine Rechnung', 'Um einen neuen Termin für den Kauf'], 'Um einen Austausch der Waschmaschine')
L.listen('Hören 6: Woher kommt die Sprecherin vermutlich?', 'Eg trur ikkje at det blir regn i dag, men eg tek med meg paraplyen likevel.', ['Aus Westnorwegen', 'Aus Oslo', 'Aus Schweden'], 'Aus Westnorwegen')
L.listen_in('Hören 7: Um wie viel Prozent ist der Umsatz gestiegen? (nur Zahl)', 'Omsetningen økte med tolv prosent sammenlignet med fjoråret.', ['12', '12 %', '12 prosent'])
L.listen_in('Hören 8: Bis zu welchem Tag muss der Widerspruch eingehen? (norwegischer Wochentag)', 'Klagen må være kommet fram innen fredag om tre uker.', ['fredag', 'Fredag'])
L.dict('Forskerne understreker at undersøkelsen ikke viser noen årsak.', 'Die Forschenden betonen, dass die Studie keine Ursache zeigt.')
L.dict('Riktignok er resultatene lovende, men forsøkene er små.', 'Die Ergebnisse sind zwar vielversprechend, aber die Versuche sind klein.')
L.speak('Hvis jeg forstår rapporten riktig, er nedgangen mindre dramatisk enn den ser ut.', 'Wenn ich den Bericht richtig verstehe, ist der Rückgang weniger dramatisch, als er aussieht.')
L.save()

# ---------------- L02 Grammatik und Wortschatz ----------------
L = Lesson('B2-M34-L02', 'Abschlussprüfung B2: Grammatikk og ordforråd',
           ['Grammatik und Wortschatz auf B2-Niveau prüfen', 'Fehler und Stilbrüche in Texten finden und korrigieren'], 'B2-M34-L01', kind='review')
L.text('Teil 2: Grammatik und Wortschatz', [
    'Hier prüfst du die wichtigsten Strukturen aus B2: Satzbau und Adverbstellung, Bedingungssätze, Modalität, Partizipien, Passiv, Nominalstil, Register, Redewendungen und typische Fehler.',
    'Arbeite ohne Hilfsmittel und schau erst danach in die Regeln der Module.'])
L.cw('Jeg tror ___ at hun har rett.', 'Ich glaube wohl, dass sie recht hat.', ['nok', 'ikke nok', 'nokså'], 'nok', 'B2-modaladverb')
L.cw('Det var ___ som fant løsningen.', 'Sie war es, die die Lösung gefunden hat.', ['hun', 'henne', 'hennes'], 'hun', 'B2-utbrytning')
L.cw('Jeg vet at han ___ boka.', 'Ich weiß, dass er das Buch nicht gelesen hat.', ['ikke har lest', 'har ikke lest', 'har lest ikke'], 'ikke har lest', 'B2-satsgefuge')
L.cw('___ toget være forsinket, tar vi buss.', 'Sollte der Zug verspätet sein, nehmen wir den Bus.', ['Skulle', 'Hvis', 'Om at'], 'Skulle', 'B2-betingelse-inversjon')
L.cw('Hadde jeg visst det, ___ jeg sagt fra.', 'Hätte ich das gewusst, hätte ich Bescheid gesagt.', ['ville', 'har', 'skulle ha'], 'ville', 'B2-blandet-irreal')
L.cw('Du ___ gjerne låne bilen min.', 'Du kannst gern mein Auto leihen.', ['må', 'skal', 'burde'], 'må', 'B2-maa-nyanser')
L.cw('De nylig ___ medarbeiderne får tilbud om kurs.', 'Die kürzlich eingestellten Mitarbeiter bekommen ein Kursangebot.', ['ansatte', 'ansatt', 'ansetter'], 'ansatte', 'B2-utvidet-partisipp')
L.cw('Han kom ___ inn i rommet.', 'Er kam lachend ins Zimmer.', ['leende', 'ledd', 'ler'], 'leende', 'B2-presens-partisipp')
L.cw('Det ___ ofte at nordmenn er reserverte.', 'Es wird oft gesagt, dass Norweger zurückhaltend sind.', ['sies', 'sier', 'sagt'], 'sies', 'B2-upersonlig-passiv')
L.cw('Vi må få ___ bilen før vinteren.', 'Wir müssen das Auto vor dem Winter durchsehen lassen.', ['sjekket', 'sjekke', 'sjekkes'], 'sjekket', 'B2-kausativ')
L.cw('Søknaden om byggetillatelse er ___.', 'Der Antrag auf Baugenehmigung ist bewilligt.', ['innvilget', 'innvilger', 'innvilge'], 'innvilget', 'B2-tilstandspassiv')
L.cw('Regjeringen ___ at skatten ikke skal økes.', 'Die Regierung betont, dass die Steuer nicht erhöht wird.', ['understreker', 'understryker', 'streker'], 'understreker', 'B2-referatverb')
L.cw('Det er ___ å parkere her.', 'Es ist nicht erlaubt, hier zu parken.', ['ulovlig', 'mislovlig', 'ikkelovlig'], 'ulovlig', 'B2-antonym-prefiks')
L.cw('Med så lav lønn er det vanskelig å få endene til å ___.', 'Mit so niedrigem Lohn ist es schwer, über die Runden zu kommen.', ['møtes', 'gå', 'ende'], 'møtes', 'B2-privatokonomi')
L.cw('Vi har mottatt Deres ___ og kommer tilbake til saken.', 'Wir haben Ihre Anfrage erhalten und kommen auf die Sache zurück.', ['henvendelse', 'prat', 'greie'], 'henvendelse', 'B2-register-ord')
L.cw('Det sto ikke ___ i teksten, men det var underforstått.', 'Es stand nicht ausdrücklich im Text, war aber gemeint.', ['eksplisitt', 'eventuelt', 'egentlig'], 'eksplisitt', 'B2-implisitt')
L.fix('Jeg vet ikke hvorfor kom han ikke.', 'Jeg vet ikke hvorfor han ikke kom.', 'order', 'Indirekte Frage: keine Inversion, ikke vor dem Verb.', 'B2-satsgefuge')
L.fix('Hvis jeg hadde flyttet hit tidligere, jeg hadde snakket bedre norsk nå.', 'Hvis jeg hadde flyttet hit tidligere, ville jeg snakket bedre norsk nå.', 'order', 'Nach dem Nebensatz kommt das Verb zuerst; Gegenwartsfolge mit «ville».', 'B2-blandet-irreal')
L.fix('Den i går publisert artikkelen var lang.', ['Den i går publiserte artikkelen var lang.', 'Artikkelen som ble publisert i går, var lang.'], 'form', 'Bestimmte Form: Partizip auf -e.', 'B2-utvidet-partisipp')
L.fix('Jeg gleder meg på ferien.', 'Jeg gleder meg til ferien.', 'preposition', 'glede seg til (Zukunft).', 'B2-folelse-prep')
L.fix('Han ble i Oslo lærer.', 'Han ble lærer i Oslo.', 'order', '«bli» = werden: Prädikativ direkt nach dem Verb.', 'B2-tyskfeil')
L.fix('Det er et stort prosjekt, men vi må kansje utsette det.', 'Det er et stort prosjekt, men vi må kanskje utsette det.', 'spelling', 'kanskje mit -skj-.', 'B2-rettskriving')
L.fix('Hei kompis! Jeg søker herved stillingen som rådgiver.', 'Hei! Jeg søker herved stillingen som rådgiver.', 'style', 'Kein lockerer Ton in einer Bewerbung.', 'B2-stilbrudd')
L.fix('Han fortalte i fjor at han jobber i Bergen.', 'Han fortalte i fjor at han jobbet i Bergen.', 'form', 'Indirekte Rede in der Vergangenheit: Zeitverschiebung.', 'B2-tidsforskyvning')
L.tense('Det vil bli foretatt en gjennomgang av budsjettet.', 'verbaler Stil, Subjekt «vi»', ['Vi går gjennom budsjettet.', 'Vi skal gå gjennom budsjettet.', 'Vi vil gå gjennom budsjettet.'], 'B2-nominal-verbal')
L.tense('Hvis du trenger hjelp, kan du ringe.', 'ohne «hvis», mit «skulle»', ['Skulle du trenge hjelp, kan du ringe.'], 'B2-betingelse-inversjon')
L.tno('Es wird erwartet, dass die Arbeitslosigkeit sinkt.', ['Det forventes at arbeidsledigheten går ned.', 'Det forventes at arbeidsledigheten synker.'], 'B2-upersonlig-passiv')
L.tno('Wir müssen die Heizung reparieren lassen.', ['Vi må få reparert varmen.', 'Vi må få reparert oppvarmingen.', 'Vi må få fikset varmen.'], 'B2-kausativ')
L.tno('Ich bedaure, nicht zugehört zu haben.', ['Jeg angrer på å ikke ha hørt etter.', 'Jeg angrer på at jeg ikke hørte etter.', 'Jeg angrer på å ikke ha lyttet.'], 'B2-infinitiv-perfekt')
L.tde('Elbiler er riktignok dyre, men de er billige i drift.', ['Elektroautos sind zwar teuer, aber im Betrieb billig.', 'Elektroautos sind zwar teuer, aber günstig im Betrieb.'], 'B2-innrømmelse')
L.speak('Skulle du ha spørsmål, er det bare å ta kontakt.', 'Solltest du Fragen haben, melde dich einfach.')
L.save()

# ---------------- L03 Schreiben und Sprechen ----------------
L = Lesson('B2-M34-L03', 'Abschlussprüfung B2: Skriving og muntlig',
           ['Schreiben und Sprechen auf B2-Niveau üben und selbst bewerten', 'Den eigenen Stand nach dem Kurs einschätzen'], 'B2-M34-L02', kind='review')
L.text('Teil 3: Schreiben und Sprechen', [
    'Schreibe die Texte ohne Hilfsmittel. Vergleiche danach mit der Musterlösung und prüfe die Kriterien ehrlich.',
    'Für das Sprechen: Nimm dich mit dem Handy auf (ca. 3 Minuten pro Aufgabe) und höre dir die Aufnahme an. Achte auf Argumentation, Konnektoren, Satzbau und Aussprache.',
    'Wenn du in allen Teilen mindestens 80 % erreichst, hast du ein solides B2-Niveau erreicht. Das ist eine Selbsteinschätzung, kein offizielles Zertifikat.'])
L.letter('Schreiben 1 (formell): Die Gemeinde hat deinen Antrag auf einen Kindergartenplatz in der Nähe deiner Wohnung abgelehnt und dir einen Platz 12 km entfernt angeboten. Schreibe einen Widerspruch (klage) an die Gemeinde (150–180 Wörter). Nenne den Bescheid, begründe sachlich und formuliere eine klare Forderung.',
         ['jeg viser til vedtaket av', 'jeg ønsker å klage på', 'begrunnelsen for klagen er', 'jeg ber om at', 'vedlagt', 'med vennlig hilsen'],
         'Emne: Klage på vedtak om barnehageplass, saksnr. 2024/1187\n\nJeg viser til vedtaket av 14. mars, der min sønn Leon (født 2022) ble tildelt plass i Furuly barnehage. Jeg ønsker å klage på dette vedtaket.\n\nBegrunnelsen for klagen er følgende: Furuly barnehage ligger tolv kilometer fra boligen vår, og vi har ikke bil. Med offentlig transport tar reisen over 50 minutter hver vei. Både jeg og min samboer jobber fulltid i sentrum, og det vil derfor i praksis være umulig å levere og hente i barnehagens åpningstid.\n\nI søknaden satte vi Solsiden barnehage som førsteønske. Den ligger 400 meter fra oss. Ifølge kommunens egne opptakskriterier skal det legges vekt på avstand til hjemmet.\n\nJeg ber om at vedtaket vurderes på nytt, og at Leon får plass i Solsiden barnehage eller en annen barnehage i nærområdet. Vedlagt følger kopi av vedtaket og bekreftelse fra arbeidsgiverne våre.\n\nMed vennlig hilsen\nSandra Weber',
         ['Formeller Aufbau mit Betreff und Bezug.', 'Sachliche, nachvollziehbare Begründung.', 'Klare Forderung.', 'Grammatik, Wortstellung und Register korrekt.'], minWords=150)
L.essay('Schreiben 2 (Erörterung): «Bør sosiale medier ha aldersgrense på 15 år?» Schreibe einen erörternden Text (250–300 Wörter) mit Einleitung, Argumenten für und gegen, einer Einräumung und einem begründeten Schluss.',
        ['det er et omdiskutert spørsmål', 'på den ene siden', 'på den andre siden', 'riktignok … men', 'det kan innvendes at', 'alt tatt i betraktning'],
        'Barn og unge bruker stadig mer tid på sosiale medier, og mange foreldre er bekymret. Regjeringen har derfor foreslått en aldersgrense på 15 år. Spørsmålet er om et slikt forbud er riktig vei å gå.\n\nPå den ene siden finnes det gode argumenter for en aldersgrense. Flere undersøkelser tyder på at mye skjermtid kan gå ut over søvn og konsentrasjon. Dessuten blir mange unge utsatt for press, mobbing og reklame som de ikke er modne nok til å håndtere. En felles grense kan også gjøre det lettere for foreldre å si nei, siden «alle andre» ikke lenger har en konto.\n\nPå den andre siden er sosiale medier en viktig del av hvordan unge holder kontakten med venner. Det kan innvendes at et forbud vil føre til at mange lyver om alderen, og da mister foreldrene oversikten. I tillegg er det uklart hvordan alderen skal kontrolleres uten at personvernet svekkes.\n\nRiktignok er det vanskelig å håndheve en aldersgrense fullt ut, men det betyr ikke at den er meningsløs. Også aldersgrensen for alkohol brytes av og til, og likevel er det få som vil fjerne den.\n\nAlt tatt i betraktning mener jeg at en aldersgrense på 15 år er et fornuftig tiltak, forutsatt at den kombineres med bedre digital opplæring i skolen. Et forbud alene løser ikke problemet, men det gir barn og foreldre et tydelig signal om hva som er greit.',
        ['Klare Gliederung mit Einleitung, Hauptteil und Schluss.', 'Argumente und Gegenargumente mit Beispielen.', 'Einräumung und Bezug auf Gegenargumente.', 'Abwechslungsreiche Konnektoren und Satzbau.'], minWords=250)
L.describe('Sprechen 1: Präsentiere (3 Minuten) die Grafik: «Anteil der Elektroautos an verkauften Neuwagen in Norwegen: 2015 22 %, 2018 31 %, 2020 54 %, 2022 79 %, 2024 89 %.» Beschreibe die Entwicklung, nenne mögliche Ursachen und gib eine Einschätzung für die Zukunft.',
           ['grafen viser', 'økte kraftig', 'fra … til …', 'en mulig forklaring er', 'det er sannsynlig at'],
           ['Grafen viser hvor stor andel av nye personbiler som var elbiler i Norge fra 2015 til 2024.', 'I 2015 var andelen 22 prosent, og den økte jevnt til 31 prosent i 2018.', 'Etter det økte den kraftig, til 54 prosent i 2020 og hele 89 prosent i 2024.', 'En mulig forklaring er at elbiler har hatt store skattefordeler, for eksempel fritak for merverdiavgift.', 'I tillegg har rekkevidden blitt bedre, og det er bygget mange flere ladestasjoner.', 'Det er sannsynlig at nesten alle nye biler blir elektriske de neste årene, men det gjenstår å se hva som skjer med brukte biler.'],
           ['Grafik korrekt beschrieben.', 'Ursachen begründet.', 'Vorsichtige Prognose mit Modalausdrücken.'])
L.describe('Sprechen 2: Diskutiere (3 Minuten): «Bør hjemmekontor være en rettighet for alle som kan jobbe hjemme?» Nimm Stellung, reagiere auf ein Gegenargument, räume etwas ein und schlage einen Kompromiss vor.',
           ['jeg heller mot', 'jeg ser poenget, men', 'riktignok', 'et kompromiss kunne være', 'hvis jeg skal oppsummere'],
           ['Jeg heller mot at hjemmekontor bør være en mulighet, men ikke en ubetinget rettighet.', 'For mange gir det bedre konsentrasjon og mindre tid i kø, noe som også er bra for miljøet.', 'Noen vil si at arbeidsgiveren mister kontrollen. Jeg ser poenget, men resultater er viktigere enn tilstedeværelse.', 'Riktignok blir det vanskeligere å bygge et godt arbeidsmiljø når folk sjelden møtes.', 'Et kompromiss kunne være to faste kontordager i uka for hele teamet.', 'Hvis jeg skal oppsummere: fleksibilitet ja, men med noen felles rammer.'],
           ['Klare, nuancierte Position.', 'Gegenargument aufgegriffen und Einräumung.', 'Kompromissvorschlag und Zusammenfassung.'])
L.speak('Alt tatt i betraktning mener jeg at fordelene veier tyngre enn ulempene.', 'Alles in allem bin ich der Meinung, dass die Vorteile schwerer wiegen als die Nachteile.')
L.save()
