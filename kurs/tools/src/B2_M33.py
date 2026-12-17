import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Grammatik: Satzbau, Bedingung, Modalität, Partizip, Passiv ----------------
L = Lesson('B2-M33-L01', 'Wiederholung: Grammatik auf B2-Niveau',
           ['Satzbau, Bedingungssätze, Modalität, Partizipien und Passiv auf B2-Niveau wiederholen',
            'Typische Fehler in diesen Bereichen erkennen und korrigieren'], 'B2-M32-L03', kind='review')
L.text('Grammatik B2 – Überblick', [
    'Satzbau: Satzadverbien stehen im Nebensatz vor dem Verb, in fester Reihenfolge (jo – nok – egentlig – ikke): Det er jo egentlig ikke så viktig. Unbetonte Pronomen rücken vor ikke: Jeg kjenner henne ikke.',
    'Hervorhebung mit «det er/var … som»: Det var faren min som lærte meg å gå på ski. Neue Information mit «det»: Det sitter en fugl på taket.',
    'Bedingung ohne «hvis»: Skulle du ha spørsmål, er det bare å ta kontakt. – Gemischter Irrealis: Hvis vi hadde kjøpt leiligheten i 2015, ville vi vært millionærer nå. – med mindre = es sei denn.',
    'Modalität: Det kunne vært lurt å … (höflicher Rat); Du må gjerne … (du darfst gern); Adverbien wie utvilsomt, neppe, trolig stufen die Sicherheit ab.',
    'Partizipien: Den nylig publiserte rapporten (erweitertes Attribut); et gråtende barn (Partizip Präsens); Sett utenfra virker de lykkelige (Partizipialgruppe).',
    'Passiv und Verwandtes: Det forventes at … (unpersönliches Passiv); Vi må få sjekket bremsene (kausativ «få» + Partizip); Kontoret er stengt (Zustandspassiv).',
    'Nominalstil sparsam einsetzen: «Det vil bli foretatt en kontroll» → klarer: «Vi kontrollerer». «Det å flytte …» macht ein Verb zum Subjekt.'],
       ex=[('Jeg vet at hun ikke kom fordi bussen som hun skulle ta, var innstilt.', 'Ich weiß, dass sie nicht kam, weil der Bus, den sie nehmen wollte, ausgefallen war.'),
           ('Jeg angrer på å ikke ha sagt noe.', 'Ich bereue, nichts gesagt zu haben.'),
           ('Skulle du ha spørsmål, er det bare å ta kontakt.', 'Solltest du Fragen haben, melde dich einfach.'),
           ('Den nylig publiserte rapporten viser store forskjeller.', 'Der kürzlich veröffentlichte Bericht zeigt große Unterschiede.'),
           ('Vi må få sjekket bremsene før turen.', 'Wir müssen vor der Fahrt die Bremsen prüfen lassen.')])
L.verb('oppsummere', 'zusammenfassen', 'oppsummerer', 'oppsummerte', 'har oppsummert', 'La oss oppsummere det viktigste.', 'Fassen wir das Wichtigste zusammen.')
L.cw('Det er ___ egentlig ikke så viktig.', 'Das ist ja eigentlich nicht so wichtig.', ['jo', 'ikke', 'aldri'], 'jo', 'B2-adverbrekkefolge')
L.cw('Jeg kjenner ___ ikke så godt.', 'Ich kenne sie nicht so gut.', ['henne', 'hun', 'seg'], 'henne', 'B2-pronomenflytting')
L.cw('Det var bestemoren min ___ lærte meg å strikke.', 'Es war meine Großmutter, die mir das Stricken beigebracht hat.', ['som', 'der', 'hvem'], 'som', 'B2-utbrytning')
L.cw('___ står en mann utenfor døra.', 'Vor der Tür steht ein Mann.', ['Det', 'Der', 'Han'], 'Det', 'B2-presentering')
L.cw('___ du få problemer, kan du ringe meg.', 'Solltest du Probleme bekommen, kannst du mich anrufen.', ['Skulle', 'Hvis', 'Ville'], 'Skulle', 'B2-betingelse-inversjon')
L.cw('Konserten går som planlagt, ___ det blir storm.', 'Das Konzert findet wie geplant statt, es sei denn, es gibt Sturm.', ['med mindre', 'hvis ikke at', 'selv om'], 'med mindre', 'B2-betingelseskonj')
L.cw('Hvis jeg hadde tatt utdanning den gang, ___ jeg hatt en bedre jobb nå.', 'Hätte ich damals eine Ausbildung gemacht, hätte ich jetzt einen besseren Job.', ['ville', 'hadde', 'skulle ha'], 'ville', 'B2-blandet-irreal')
L.cw('Det ___ vært lurt å sjekke værmeldingen først.', 'Es wäre vielleicht klug, zuerst den Wetterbericht zu prüfen.', ['kunne', 'kan', 'måtte'], 'kunne', 'B2-modal-forsiktighet')
L.cw('Hun er ___ den beste kandidaten.', 'Sie ist zweifellos die beste Kandidatin.', ['utvilsomt', 'neppe', 'utvilsom'], 'utvilsomt', 'B2-modaladverb')
L.cw('Den nylig ___ boka har fått gode anmeldelser.', 'Das kürzlich erschienene Buch hat gute Kritiken bekommen.', ['utgitte', 'utgitt', 'utgir'], 'utgitte', 'B2-utvidet-partisipp')
L.cw('Et ___ barn satt alene på benken.', 'Ein weinendes Kind saß allein auf der Bank.', ['gråtende', 'grått', 'gråter'], 'gråtende', 'B2-presens-partisipp')
L.cw('Det ___ at prisene stiger i år.', 'Es wird erwartet, dass die Preise dieses Jahr steigen.', ['forventes', 'forventer', 'ble forventet av'], 'forventes', 'B2-upersonlig-passiv')
L.cw('Jeg må få ___ håret før bryllupet.', 'Ich muss mir vor der Hochzeit die Haare schneiden lassen.', ['klipt', 'klippe', 'klippes'], 'klipt', 'B2-kausativ')
L.cw('Butikken er ___ på søndager.', 'Das Geschäft ist sonntags geschlossen.', ['stengt', 'stenger', 'stenges av'], 'stengt', 'B2-tilstandspassiv')
L.fix('Jeg vet at hun kommer ikke i dag.', 'Jeg vet at hun ikke kommer i dag.', 'order', 'Im Nebensatz steht ikke vor dem Verb.', 'B2-satsgefuge')
L.fix('Jeg kjenner ikke henne.', 'Jeg kjenner henne ikke.', 'order', 'Unbetontes Pronomen vor ikke.', 'B2-pronomenflytting')
L.fix('Skulle du har spørsmål, ring oss.', 'Skulle du ha spørsmål, ring oss.', 'form', 'Nach skulle folgt der Infinitiv.', 'B2-betingelse-inversjon')
L.fix('Hvis jeg hadde spart mer, jeg ville hatt råd nå.', 'Hvis jeg hadde spart mer, ville jeg hatt råd nå.', 'order', 'Nach dem Nebensatz kommt zuerst das Verb.', 'B2-blandet-irreal')
L.fix('Den nylig åpnet butikken er populær.', ['Den nylig åpnede butikken er populær.', 'Den nylig åpnete butikken er populær.'], 'form', 'Bestimmte Form: Partizip mit -e.', 'B2-utvidet-partisipp')
L.fix('Vi må få reparere taket.', 'Vi må få reparert taket.', 'form', 'Kausativ: få + Partizip.', 'B2-kausativ')
L.fix('Han angrer på å ikke har ringt.', 'Han angrer på å ikke ha ringt.', 'form', 'Infinitiv Perfekt: å ha + Partizip.', 'B2-infinitiv-perfekt')
L.tense('Hvis du har spørsmål, kan du ringe.', 'ohne «hvis», mit «skulle»', ['Skulle du ha spørsmål, kan du ringe.'], 'B2-betingelse-inversjon')
L.tense('Faren min lærte meg å fiske.', 'Hervorhebung von «faren min»', ['Det var faren min som lærte meg å fiske.'], 'B2-utbrytning')
L.tense('En katt ligger i sofaen.', 'mit «det» als formalem Subjekt', ['Det ligger en katt i sofaen.'], 'B2-presentering')
L.tense('Det vil bli foretatt en undersøkelse av saken.', 'verbaler Stil, Subjekt «vi»', ['Vi undersøker saken.', 'Vi skal undersøke saken.', 'Vi vil undersøke saken.'], 'B2-nominal-verbal')
L.tno('Ich bereue, nicht früher angefangen zu haben.', ['Jeg angrer på å ikke ha begynt tidligere.', 'Jeg angrer på at jeg ikke begynte tidligere.', 'Jeg angrer på at jeg ikke begynte før.'], 'B2-infinitiv-perfekt')
L.tno('Von außen gesehen wirkt alles ruhig.', ['Sett utenfra virker alt rolig.'], 'B2-partisipp-frase')
L.tno('In ein neues Land zu ziehen ist eine große Umstellung.', ['Det å flytte til et nytt land er en stor overgang.', 'Å flytte til et nytt land er en stor overgang.', 'Det å flytte til et nytt land er en stor omstilling.'], 'B2-substantivering')
L.tde('Skulle du ha spørsmål, er det bare å ta kontakt.', ['Solltest du Fragen haben, melde dich einfach.', 'Falls du Fragen hast, melde dich einfach.', 'Wenn du Fragen hast, melde dich einfach.'], 'B2-betingelse-inversjon')
L.tde('Det forventes at renten går ned i høst.', ['Es wird erwartet, dass der Zins im Herbst sinkt.', 'Man erwartet, dass die Zinsen im Herbst sinken.', 'Es wird erwartet, dass die Zinsen im Herbst sinken.'], 'B2-upersonlig-passiv')
L.dict('Den nylig publiserte rapporten viser store forskjeller.', 'Der kürzlich veröffentlichte Bericht zeigt große Unterschiede.')
L.speak('Hvis jeg hadde begynt tidligere, ville jeg snakket flytende nå.', 'Hätte ich früher angefangen, würde ich jetzt fließend sprechen.')
L.save()

# ---------------- L02 Wortschatz, Register, Idiome ----------------
L = Lesson('B2-M33-L02', 'Wiederholung: Wortschatz, Register und Redewendungen',
           ['Synonyme, Mehrdeutigkeit, Redewendungen und Stilebenen wiederholen',
            'Falsche Freunde und Stilbrüche sicher vermeiden'], 'B2-M33-L01', kind='review')
L.text('Wortschatz und Stil B2 – Überblick', [
    'Synonyme sind selten ganz gleich: å si – å påstå – å hevde (behaupten) – å understreke (betonen). Wähle das Wort, das die Haltung des Sprechers trifft.',
    'Gegenteile mit Präfix: u- (umulig), mis- (misforstå), van- (vanskjøtsel), ikke- (ikke-røyker). Mehrdeutige Wörter wie «å slå» oder «en kant» erkennst du am Kontext.',
    'Redewendungen: ha is i magen (Ruhe bewahren), være på bærtur (auf dem Holzweg sein), Øvelse gjør mester. In formellen Texten sparsam verwenden.',
    'Register: Umgangssprache (sykt digg, har\'kke tid) passt zu Freunden, nicht in eine Bewerbung. Formell: angående, henvendelse, vedrørende. Stilbruch = Mischung beider Ebenen.',
    'Falsche Freunde: «eventuelt» heißt gegebenenfalls, nicht vielleicht; «å bli» heißt nicht bleiben, sondern werden; «snart» heißt bald.',
    'Dialekte verstehen: Viele sagen «æ/eg» statt «jeg», «ikkje» statt «ikke». Frag höflich nach: Unnskyld, hva betyr det?'],
       ex=[('Keeperen hadde is i magen på straffesparket.', 'Der Torwart blieb beim Elfmeter ganz ruhig.'),
           ('Hvis du tror at det blir billig, er du på bærtur.', 'Wenn du glaubst, dass es billig wird, bist du auf dem Holzweg.'),
           ('Vi har mottatt Deres henvendelse angående husleie.', 'Wir haben Ihre Anfrage bezüglich der Miete erhalten.'),
           ('Den burgeren var sykt digg!', 'Der Burger war mega lecker!'),
           ('Vi kan eventuelt flytte møtet til fredag.', 'Wir können das Treffen gegebenenfalls auf Freitag verschieben.')])
L.noun('uttrykk', 'n', 'Ausdruck, Redewendung', 'uttrykket', 'uttrykk', 'uttrykkene', 'Det er et vanlig uttrykk på norsk.', 'Das ist eine übliche Redewendung im Norwegischen.')
L.cw('Statsministeren ___ at regjeringen ikke har gjort noe galt.', 'Die Ministerpräsidentin behauptet, die Regierung habe nichts falsch gemacht.', ['hevder', 'forteller', 'snakker'], 'hevder', 'B2-synonym-verb')
L.cw('Det er ___ å komme fram i tide i denne trafikken.', 'Es ist unmöglich, bei diesem Verkehr rechtzeitig anzukommen.', ['umulig', 'mismulig', 'ikke-mulig'], 'umulig', 'B2-antonym-prefiks')
L.cw('Jeg tror du har ___ meg.', 'Ich glaube, du hast mich missverstanden.', ['misforstått', 'uforstått', 'vanforstått'], 'misforstått', 'B2-antonym-prefiks')
L.cw('Hun holdt hodet kaldt og hadde is i ___.', 'Sie behielt einen kühlen Kopf und blieb ganz ruhig.', ['magen', 'hjertet', 'hodet'], 'magen', 'B2-idiom-kropp')
L.cw('Hvis du tror det blir lett, er du på ___.', 'Wenn du glaubst, dass es leicht wird, bist du auf dem Holzweg.', ['bærtur', 'skogtur', 'fjelltur'], 'bærtur', 'B2-idiom-natur')
L.cw('Øvelse gjør ___.', 'Übung macht den Meister.', ['mester', 'kunst', 'perfekt'], 'mester', 'B2-ordtak')
L.cw('Vi har mottatt Deres henvendelse ___ leieavtalen.', 'Wir haben Ihre Anfrage bezüglich des Mietvertrags erhalten.', ['angående', 'om det med', 'sånn rundt'], 'angående', 'B2-register-ord')
L.cw('Vi kan ___ ta en ny runde neste uke.', 'Wir können gegebenenfalls nächste Woche eine neue Runde machen.', ['eventuelt', 'kanskje ikke', 'faktisk'], 'eventuelt', 'B2-falske-venner')
L.cw('Han vil ___ lege når han er ferdig med studiene.', 'Er will Arzt werden, wenn er mit dem Studium fertig ist.', ['bli', 'være igjen', 'bli igjen som'], 'bli', 'B2-falske-venner')
L.cw('Det var, ___, en ganske rar situasjon.', 'Es war, na ja, eine ziemlich komische Situation.', ['liksom', 'derfor', 'dermed'], 'liksom', 'B2-fyllord')
L.pick('Welcher Satz passt in eine formelle E-Mail an die Gemeinde?', ['Jeg viser til vedtaket av 3. mai.', 'Hei, dere, det vedtaket var sykt dumt.', 'Har\'kke skjønt noe av vedtaket.'], 'Jeg viser til vedtaket av 3. mai.', rule='B2-stilbrudd')
L.pick('Was bedeutet «Han slo av lyset» hier?', ['Er machte das Licht aus.', 'Er schlug gegen die Lampe.', 'Er schaltete das Licht ein.'], 'Er machte das Licht aus.', rule='B2-polysemi')
L.pick('Ein Kollege aus Bergen sagt: «Eg veit ikkje.» Was heißt das?', ['Ich weiß es nicht.', 'Ich will nicht.', 'Ich komme nicht.'], 'Ich weiß es nicht.', rule='B2-dialektord')
L.fix('Med vennlig hilsen, og takk for sist, kompis!', 'Med vennlig hilsen', 'style', 'Formeller Gruß ohne lockere Zusätze.', 'B2-stilbrudd')
L.fix('Vi kan kanskje eventuelt komme.', 'Vi kan eventuelt komme.', 'extra', '«eventuelt» enthält schon die Bedingung.', 'B2-falske-venner')
L.fix('Han hadde is i hodet under eksamen.', 'Han hadde is i magen under eksamen.', 'word', 'Die Wendung heißt «is i magen».', 'B2-idiom-kropp')
L.fix('Jeg er ueenig med deg.', 'Jeg er uenig med deg.', 'spelling', 'uenig mit einem e nach u.', 'B2-rettskriving')
L.fix('Han er en ikke røyker.', 'Han er ikke-røyker.', 'spelling', 'ikke- als Präfix mit Bindestrich, ohne Artikel bei Berufen und Rollen.', 'B2-antonym-prefiks')
L.tno('Ich habe Ihre Anfrage bezüglich der Rechnung erhalten.', ['Jeg har mottatt Deres henvendelse angående fakturaen.', 'Jeg har mottatt henvendelsen din angående fakturaen.', 'Jeg har mottatt Deres henvendelse vedrørende fakturaen.'], 'B2-register-ord')
L.tno('Übung macht den Meister.', ['Øvelse gjør mester.'], 'B2-ordtak')
L.tde('Hvis du tror at det blir billig, er du på bærtur.', ['Wenn du glaubst, dass es billig wird, bist du auf dem Holzweg.', 'Wenn du denkst, dass es billig wird, liegst du falsch.'], 'B2-idiom-natur')
L.tde('Vi kan eventuelt flytte møtet til fredag.', ['Wir können das Treffen gegebenenfalls auf Freitag verschieben.', 'Wir können das Treffen eventuell auf Freitag verschieben.'], 'B2-falske-venner')
L.dict('Vi har mottatt Deres henvendelse angående husleie.', 'Wir haben Ihre Anfrage bezüglich der Miete erhalten.')
L.speak('Keeperen hadde is i magen på straffesparket.', 'Der Torwart blieb beim Elfmeter ganz ruhig.')
L.save()

# ---------------- L03 Kommunikation und Texte ----------------
L = Lesson('B2-M33-L03', 'Wiederholung: Argumentieren, Texte und Gespräche',
           ['Argumentieren, Diskutieren, formelle Briefe und Zusammenfassungen wiederholen',
            'Den eigenen Stand vor der Abschlussprüfung einschätzen'], 'B2-M33-L02', kind='review')
L.text('Kommunikation B2 – Überblick', [
    'Argumentieren: These – Begründung – Beispiel. Einräumen: Riktignok …, men … / Selv om …, mener jeg at … Nuanciert: Jeg er delvis enig.',
    'Diskutieren: das Wort geben (Hva mener du, Kari?), nachhaken (Hva mener du konkret med det?), zusammenfassen (Hvis jeg forstår deg riktig …).',
    'Sachtexte lesen: Fakten von Meinungen trennen, Quellen prüfen (Hvem står bak? Når er det skrevet?), Grafiken beschreiben (økte kraftig, sank litt, holdt seg stabil).',
    'Formelle Briefe: Jeg viser til … – Jeg ber om at … – innen [Datum] – Med vennlig hilsen. Bei einer Beschwerde über einen Bescheid (klage på vedtak): Bescheid nennen, Gründe, Forderung.',
    'Zusammenfassen und wiedergeben: Ifølge artikkelen … – Forfatteren hevder at … – Indirekte Rede mit Zeitverschiebung: Hun sa at hun var syk.',
    'Erörterung (drøfting): Einleitung mit Thema und Frage, Hauptteil mit Pro und Contra, Schluss mit begründeter Stellungnahme.',
    'Besprechungen und Verhandlungen: Kan vi møtes på halvveien? – Jeg foreslår at … – Kan vi bli enige om …?'],
       ex=[('Elbiler er riktignok dyre, men de er billige i drift.', 'Elektroautos sind zwar teuer, aber im Betrieb billig.'),
           ('Hvis jeg forstår deg riktig, mener du at vi bør vente.', 'Wenn ich dich richtig verstehe, meinst du, wir sollten warten.'),
           ('Antall elbiler økte kraftig fra 2015 til 2024.', 'Die Zahl der Elektroautos stieg von 2015 bis 2024 stark an.'),
           ('Jeg viser til vedtaket av 3. mai og ønsker å klage på det.', 'Ich beziehe mich auf den Bescheid vom 3. Mai und möchte dagegen Widerspruch einlegen.'),
           ('Forfatteren hevder at skolen må endres.', 'Der Autor behauptet, dass die Schule sich ändern muss.')])
L.verb('drøfte', 'erörtern, diskutieren', 'drøfter', 'drøftet', 'har drøftet', 'I oppgaven skal du drøfte fordeler og ulemper.', 'In der Aufgabe sollst du Vor- und Nachteile erörtern.')
L.cw('Elbiler er ___ dyre, men de er billige i drift.', 'Elektroautos sind zwar teuer, aber im Betrieb billig.', ['riktignok', 'derfor', 'dessuten'], 'riktignok', 'B2-innrømmelse')
L.cw('Jeg er ___ enig, men ikke helt.', 'Ich bin teilweise einverstanden, aber nicht ganz.', ['delvis', 'helt', 'aldri'], 'delvis', 'B2-nyansert-standpunkt')
L.cw('Hva mener du ___ med det?', 'Was meinst du konkret damit?', ['konkret', 'nemlig', 'derimot'], 'konkret', 'B2-oppfolging')
L.cw('Artikkelen er skrevet av et firma som selger produktet, så den er neppe ___.', 'Der Artikel ist von einer Firma geschrieben, die das Produkt verkauft, also kaum neutral.', ['nøytral', 'lang', 'ny'], 'nøytral', 'B2-kildekritikk')
L.cw('Arbeidsledigheten ___ litt fra 2022 til 2023.', 'Die Arbeitslosigkeit sank von 2022 bis 2023 leicht.', ['sank', 'senket', 'sunket'], 'sank', 'B2-graf')
L.cw('___ artikkelen har antall turister doblet seg.', 'Laut dem Artikel hat sich die Zahl der Touristen verdoppelt.', ['Ifølge', 'Angående', 'Etter'], 'Ifølge', 'B2-sammendrag')
L.cw('Hun sa i går at hun ___ syk.', 'Sie sagte gestern, sie sei krank.', ['var', 'er', 'blir'], 'var', 'B2-tidsforskyvning')
L.cw('Jeg ___ til vedtaket av 12. mars.', 'Ich beziehe mich auf den Bescheid vom 12. März.', ['viser', 'peker', 'sier'], 'viser', 'B2-offentlig-brev')
L.cw('Kan vi møtes på ___?', 'Können wir uns in der Mitte treffen?', ['halvveien', 'halve', 'veien'], 'halvveien', 'B2-forhandling')
L.cw('Til ___ vil jeg si at fordelene er størst.', 'Abschließend möchte ich sagen, dass die Vorteile überwiegen.', ['slutt', 'enden', 'ende'], 'slutt', 'B2-avslutning')
L.cont('Jeg synes vi bør droppe hele prosjektet.', 'Ich finde, wir sollten das ganze Projekt fallen lassen.',
       ['Jeg forstår bekymringen, men kan vi først se på tallene?', 'Nei. Det er dumt.', 'Ok, ha det.'], 'Jeg forstår bekymringen, men kan vi først se på tallene?', rule='B2-debattledelse')
L.cont('Leiligheten hadde fuktskader som ikke sto i annonsen.', 'Die Wohnung hatte Feuchtigkeitsschäden, die nicht in der Anzeige standen.',
       ['Da bør du reklamere skriftlig og be om prisavslag.', 'Da må du bare flytte.', 'Det er sånn det er.'], 'Da bør du reklamere skriftlig og be om prisavslag.', rule='B2-reklamasjon')
L.fix('Ifølge artikkelen, det er for mange biler i byen.', 'Ifølge artikkelen er det for mange biler i byen.', 'order', 'V2: Nach der Einleitung kommt das Verb.', 'B2-sammendrag')
L.fix('Han sa i fjor at han bor i Oslo.', 'Han sa i fjor at han bodde i Oslo.', 'form', 'Indirekte Rede in der Vergangenheit: Zeitverschiebung.', 'B2-tidsforskyvning')
L.fix('Riktignok er det dyrt, og det er billig i drift.', 'Riktignok er det dyrt, men det er billig i drift.', 'word', 'Einräumung: riktignok … men.', 'B2-innrømmelse')
L.fix('Alle innvandrere synes norsk er vanskelig.', 'Mange innvandrere synes norsk er vanskelig.', 'meaning', 'Keine Verallgemeinerung ohne Beleg.', 'B2-generalisering')
L.fix('Jeg klager på vedtaket fordi det er dumt.', 'Jeg klager på vedtaket fordi det bygger på feil opplysninger.', 'style', 'Sachlich begründen, nicht werten.', 'B2-klage-vedtak')
L.tno('Wenn ich dich richtig verstehe, willst du warten.', ['Hvis jeg forstår deg riktig, vil du vente.', 'Hvis jeg har forstått deg riktig, vil du vente.'], 'B2-debattledelse')
L.tno('Der Autor behauptet, dass die Schule sich ändern muss.', ['Forfatteren hevder at skolen må endres.', 'Forfatteren hevder at skolen må forandres.', 'Forfatteren påstår at skolen må endres.'], 'B2-referatverb')
L.tde('Jeg viser til vedtaket av 3. mai og ønsker å klage på det.', ['Ich beziehe mich auf den Bescheid vom 3. Mai und möchte dagegen Widerspruch einlegen.', 'Ich beziehe mich auf den Bescheid vom 3. Mai und möchte mich darüber beschweren.'], 'B2-klage-vedtak')
L.open('Fasse in 3–4 Sätzen zusammen: «Immer mehr Norweger arbeiten zwei oder drei Tage pro Woche von zu Hause. Unternehmen sparen Bürofläche, aber manche Mitarbeiter fühlen sich isoliert.» Nutze referierende Verben.',
       ['ifølge', 'det kommer fram at', 'samtidig', 'hevder'],
       'Ifølge teksten jobber stadig flere nordmenn hjemme to eller tre dager i uka. Det kommer fram at bedriftene sparer kontorplass. Samtidig opplever noen ansatte at de blir isolert. Teksten viser altså både fordeler og ulemper ved hjemmekontor.',
       ['Kernaussagen korrekt.', 'Referierende Verben.', 'Keine eigene Meinung im Referat.'])
L.dict('Elbiler er riktignok dyre, men de er billige i drift.', 'Elektroautos sind zwar teuer, aber im Betrieb billig.')
L.speak('Hvis jeg forstår deg riktig, mener du at vi bør vente.', 'Wenn ich dich richtig verstehe, meinst du, wir sollten warten.')
L.save()
