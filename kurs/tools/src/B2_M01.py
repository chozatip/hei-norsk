import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Satzgefüge ----------------
L = Lesson('B2-M01-L01', 'Setninger i setninger: komplexe Satzgefüge',
           ['Sätze mit mehreren Nebensätzen bauen und verstehen', 'Die Wortstellung in verschachtelten Sätzen beherrschen', 'Lange Sätze in Fachtexten zerlegen'], 'B1-M30-L03')
L.rule('B2-satsgefuge', 'Verschachtelte Sätze',
       ['Ein Nebensatz kann einen weiteren Nebensatz enthalten: Jeg tror [at hun sa [at hun ikke kunne komme [fordi hun var syk]]].',
        'In JEDEM Nebensatz gilt: Subjekt – Satzadverb (ikke, aldri, kanskje) – Verb. Der Hauptsatz behält V2.',
        'Steht ein langer Nebensatz am Anfang, ist er das erste Satzglied: Om det var fordi hun var syk, vet jeg ikke. → danach Verb (vet).',
        'Eingeschobene Relativsätze trennt man meist mit Komma ab: Mannen, som vi møtte i går da vi var i byen, er lege.',
        'Zum Verstehen: Finde zuerst das finite Verb des Hauptsatzes, dann ordne die Nebensätze zu.',
        'Stil: Mehr als zwei Ebenen machen Texte schwer lesbar. In guter norwegischer Sachprosa teilt man lieber in zwei Sätze.'],
       table=(['Ebene', 'Beispiel'], [['Hauptsatz', 'Jeg vet'], ['Nebensatz 1', 'at hun ikke kom'], ['Nebensatz 2', 'fordi bussen som hun skulle ta,'], ['Nebensatz 3 (Relativ)', 'som hun skulle ta'], ['Rest NS 2', 'var innstilt']]),
       ex=[('Jeg vet at hun ikke kom fordi bussen som hun skulle ta, var innstilt.', 'Ich weiß, dass sie nicht kam, weil der Bus, den sie nehmen sollte, ausgefallen war.'), ('Om han virkelig har sagt det, er det ingen som vet.', 'Ob er das wirklich gesagt hat, weiß niemand.'), ('At hun ikke har svart, tyder på at hun ikke har lest e-posten.', 'Dass sie nicht geantwortet hat, deutet darauf hin, dass sie die E-Mail nicht gelesen hat.')],
       mistakes=[('… fordi bussen var ikke kommet', '… fordi bussen ikke var kommet', 'Jede Nebensatzebene: ikke vor dem Verb.'), ('Om han kommer, jeg vet ikke.', 'Om han kommer, vet jeg ikke.', 'Nebensatz = 1. Satzglied → V2.'), ('At hun har ikke svart …', 'At hun ikke har svart …', 'Auch der Subjektsatz ist ein Nebensatz.')])
L.verb('tyde på', 'darauf hindeuten', 'tyder på', 'tydet på', 'har tydet på', 'Alt tyder på at han har rett.', 'Alles deutet darauf hin, dass er recht hat.')
L.verb('innstille', 'einstellen, streichen (Verkehr)', 'innstiller', 'innstilte', 'har innstilt', 'Flyet ble innstilt på grunn av tåke.', 'Der Flug wurde wegen Nebel gestrichen.')
L.verb('påstå', 'behaupten', 'påstår', 'påstod', 'har påstått', 'Han påstår at han var hjemme.', 'Er behauptet, dass er zu Hause war.')
L.verb('innse', 'einsehen', 'innser', 'innså', 'har innsett', 'Jeg innså at jeg hadde tatt feil.', 'Ich sah ein, dass ich mich geirrt hatte.')
L.noun('påstand', 'm', 'Behauptung', 'påstanden', 'påstander', 'påstandene', 'Påstanden er ikke dokumentert.', 'Die Behauptung ist nicht belegt.')
L.noun('sammenheng', 'm', 'Zusammenhang', 'sammenhengen', 'sammenhenger', 'sammenhengene', 'Det er en klar sammenheng mellom søvn og helse.', 'Es gibt einen klaren Zusammenhang zwischen Schlaf und Gesundheit.')
L.noun('forutsetning', 'm', 'Voraussetzung', 'forutsetningen', 'forutsetninger', 'forutsetningene', 'God norsk er en forutsetning for jobben.', 'Gutes Norwegisch ist eine Voraussetzung für die Stelle.')
L.adj('innviklet', 'verwickelt, kompliziert', 'innviklet', 'innviklede', 'Setningen er altfor innviklet.', 'Der Satz ist viel zu verschachtelt.')
L.adj('tvetydig', 'mehrdeutig', 'tvetydig', 'tvetydige', 'Formuleringen er tvetydig.', 'Die Formulierung ist mehrdeutig.')
L.phrase('det er ingen som vet', 'niemand weiß', 'Hva som skjedde, er det ingen som vet.', 'Was passiert ist, weiß niemand.')
L.examples([('Hun påstod at hun ikke visste at møtet som var planlagt, var avlyst.', 'Sie behauptete, dass sie nicht wusste, dass die geplante Besprechung abgesagt war.'), ('Hvorfor han sluttet, har han aldri forklart.', 'Warum er gekündigt hat, hat er nie erklärt.'),
            ('Alt tyder på at prosjektet blir forsinket fordi leverandøren ikke har levert.', 'Alles deutet darauf hin, dass das Projekt sich verzögert, weil der Lieferant nicht geliefert hat.'), ('Jeg innså for sent at jeg hadde glemt passet.', 'Ich merkte zu spät, dass ich den Pass vergessen hatte.'), ('Det er en klar sammenheng mellom hvor mye man leser, og hvor godt man skriver.', 'Es gibt einen klaren Zusammenhang zwischen dem, wie viel man liest, und wie gut man schreibt.')])
L.reading('Fra en forskningsrapport', [('Undersøkelsen viser at elever som leser bøker på fritiden, i gjennomsnitt får bedre karakterer enn elever som ikke gjør det.', 'Die Untersuchung zeigt, dass Schüler, die in ihrer Freizeit Bücher lesen, im Durchschnitt bessere Noten bekommen als Schüler, die das nicht tun.'),
                                    ('Om dette skyldes lesingen i seg selv, eller om det henger sammen med familiebakgrunn, er imidlertid uklart.', 'Ob dies am Lesen selbst liegt oder ob es mit dem familiären Hintergrund zusammenhängt, ist jedoch unklar.'),
                                    ('Forskerne påpeker at foreldre som selv leser mye, ofte har høyere utdanning.', 'Die Forscher weisen darauf hin, dass Eltern, die selbst viel lesen, oft eine höhere Bildung haben.'),
                                    ('At det finnes en sammenheng, betyr altså ikke nødvendigvis at det ene fører til det andre.', 'Dass es einen Zusammenhang gibt, bedeutet also nicht unbedingt, dass das eine zum anderen führt.'),
                                    ('Rapporten anbefaler likevel at skolene legger til rette for mer lesing.', 'Der Bericht empfiehlt dennoch, dass die Schulen mehr Lesen ermöglichen.')],
          [('Was zeigt die Untersuchung?', ['Lesende Schüler haben im Schnitt bessere Noten.', 'Lesen schadet den Noten.', 'Es gibt keinen Unterschied.'], 'Lesende Schüler haben im Schnitt bessere Noten.'),
           ('Was ist unklar?', ['Ob das Lesen selbst die Ursache ist', 'Wie viele Schüler lesen', 'Welche Bücher gelesen werden'], 'Ob das Lesen selbst die Ursache ist'),
           ('Was bedeutet ein Zusammenhang laut Text?', ['Nicht unbedingt Ursache und Wirkung', 'Immer eine Ursache', 'Gar nichts'], 'Nicht unbedingt Ursache und Wirkung')])
L.cw('Jeg vet at hun ikke kom fordi bussen ___ innstilt.', 'Ich weiß, dass sie nicht kam, weil der Bus gestrichen war.', ['var', 'ikke var', 'var blitt ikke'], 'var', 'B2-satsgefuge')
L.cw('Om han kommer, ___ jeg ikke.', 'Ob er kommt, weiß ich nicht.', ['vet', 'jeg vet', 'veit jeg ikke'], 'vet', 'B2-satsgefuge')
L.cw('At hun ___ har svart, er rart.', 'Dass sie nicht geantwortet hat, ist seltsam.', ['ikke', 'har ikke', 'aldri ikke'], 'ikke', 'B2-satsgefuge')
L.cw('Alt ___ på at han har rett.', 'Alles deutet darauf hin, dass er recht hat.', ['tyder', 'viser', 'peker seg'], 'tyder', 'B2-satsgefuge')
L.cw('Han ___ at han var hjemme hele kvelden.', 'Er behauptet, dass er den ganzen Abend zu Hause war.', ['påstår', 'innser', 'tyder'], 'påstår', 'B2-satsgefuge')
L.cw('God norsk er en ___ for jobben.', 'Gutes Norwegisch ist eine Voraussetzung für die Stelle.', ['forutsetning', 'sammenheng', 'påstand'], 'forutsetning', 'B2-satsgefuge')
L.build('Warum er gekündigt hat, hat er nie erklärt.', 'Hvorfor han sluttet , har han aldri forklart .', ['han har'], 'B2-satsgefuge')
L.build('…, weil der Bus, den sie nehmen sollte, nicht kam.', 'fordi bussen som hun skulle ta , ikke kom', ['kom ikke'], 'B2-satsgefuge')
L.build('Dass er nicht kommt, überrascht mich nicht.', 'At han ikke kommer , overrasker meg ikke .', ['kommer ikke'], 'B2-satsgefuge')
L.fix('Jeg tror at han sa at han kunne ikke komme.', 'Jeg tror at han sa at han ikke kunne komme.', 'order', 'Jede Nebensatzebene: ikke vor dem Verb.', 'B2-satsgefuge')
L.fix('Hva som skjedde, jeg vet ikke.', 'Hva som skjedde, vet jeg ikke.', 'order', 'Nebensatz als 1. Satzglied → V2.', 'B2-satsgefuge')
L.fix('At hun har aldri vært der, er rart.', 'At hun aldri har vært der, er rart.', 'order', 'Subjektsatz: aldri vor dem Verb.', 'B2-satsgefuge')
L.fix('Hun påstod at hun hadde ikke visst det.', 'Hun påstod at hun ikke hadde visst det.', 'order', 'ikke vor dem finiten Verb.', 'B2-satsgefuge')
L.vconj('påstå – Präteritum', 'unregelmäßig', ['påstod', 'påsto'], 'B2-satsgefuge')
L.vconj('innse – Präteritum', 'unregelmäßig', ['innså'], 'B2-satsgefuge')
L.tno('Ob das stimmt, weiß niemand.', ['Om det stemmer, er det ingen som vet.', 'Om det stemmer, vet ingen.'], 'B2-satsgefuge')
L.tno('Ich sah ein, dass ich mich geirrt hatte.', ['Jeg innså at jeg hadde tatt feil.'], 'B2-satsgefuge')
L.tno('Die Formulierung ist mehrdeutig.', ['Formuleringen er tvetydig.'], 'B2-satsgefuge')
L.tde('At det finnes en sammenheng, betyr ikke nødvendigvis at det ene fører til det andre.', ['Dass es einen Zusammenhang gibt, bedeutet nicht unbedingt, dass das eine zum anderen führt.'], 'B2-satsgefuge')
L.word_in('Behauptung', 'påstand', None, 'B2-satsgefuge')
L.word_in('Zusammenhang', 'sammenheng', None, 'B2-satsgefuge')
L.word_in('verwickelt, kompliziert', 'innviklet', None, 'B2-satsgefuge')
L.listen('Was ist laut Forschern unklar?', 'Om dette skyldes lesingen i seg selv, eller om det henger sammen med familiebakgrunn, er imidlertid uklart.', ['Die Ursache des Unterschieds', 'Die Zahl der Schüler', 'Die Methode'], 'Die Ursache des Unterschieds')
L.listen('Was empfiehlt der Bericht?', 'Rapporten anbefaler likevel at skolene legger til rette for mer lesing.', ['Mehr Lesen in Schulen ermöglichen', 'Weniger Hausaufgaben', 'Mehr Mathematik'], 'Mehr Lesen in Schulen ermöglichen')
L.dict('Om han virkelig har sagt det, er det ingen som vet.', 'Ob er das wirklich gesagt hat, weiß niemand.')
L.dict('Alt tyder på at prosjektet blir forsinket.', 'Alles deutet darauf hin, dass das Projekt sich verzögert.')
L.open('Zerlege diesen Satz in drei kurze, klare Sätze und erkläre die Struktur: «Forskerne, som har fulgt elevene i ti år, mener at det at mange unge leser mindre enn før, kan skyldes at mobilen, som de fleste fikk da de var ti, tar mye av tiden som tidligere ble brukt på bøker.»',
       ['Hauptsatz finden', 'som-Sätze', 'at-Satz'],
       'Forskerne har fulgt elevene i ti år. De mener at mange unge leser mindre enn før. Grunnen kan være at mobilen tar mye av tiden som tidligere ble brukt på bøker – de fleste fikk mobil da de var ti år. (Hauptsatz: «Forskerne mener at …»; eingeschoben: «som har fulgt elevene i ti år»; Subjekt des at-Satzes: «det at mange unge leser mindre».)',
       ['Inhalt vollständig.', 'Struktur erkannt.'])
L.speak('Om han virkelig har sagt det, vet jeg ikke, men alt tyder på det.', 'Ob er das wirklich gesagt hat, weiß ich nicht, aber alles deutet darauf hin.')
L.save()

# ---------------- L02 Infinitivkonstruktionen vertieft ----------------
L = Lesson('B2-M01-L02', 'Uten å ha sett: erweiterte Infinitive',
           ['Den Infinitiv Perfekt (å ha + Partizip) benutzen', 'Präposition + Infinitiv (uten å, ved å, etter å, i stedet for å) sicher anwenden', 'Nebensätze durch Infinitivkonstruktionen ersetzen'], 'B2-M01-L01')
L.rule('B2-infinitiv-perfekt', 'Infinitiv Perfekt und Präposition + Infinitiv',
       ['Infinitiv Perfekt: å ha + Partizip = vorzeitig: Jeg er glad for å ha møtt deg. (… dich getroffen zu haben.)',
        'etter å ha + Partizip = nachdem man … hat/hatte: Etter å ha spist, gikk vi. (= Etter at vi hadde spist, …)',
        'uten å (ha) = ohne zu: Han gikk uten å si noe. – Hun ble dømt uten å ha fått forklare seg.',
        'ved å = indem: Du kan spare penger ved å sykle. – i stedet for å = anstatt zu – for å = um zu.',
        'Voraussetzung: Das Subjekt muss in Haupt- und Infinitivteil dasselbe sein! Falsch: *Etter å ha spist, gikk bussen.',
        'Passiv: å bli + Partizip: Han liker ikke å bli kritisert. – Perfekt Passiv: å ha blitt: Hun var stolt av å ha blitt valgt.'],
       table=(['Konstruktion', 'Beispiel', 'Entspricht'], [['å ha + Partizip', 'Jeg angrer på å ha sagt det.', '… dass ich es gesagt habe'], ['etter å ha', 'Etter å ha lest brevet, ringte hun.', 'Nachdem sie … gelesen hatte'], ['uten å', 'Han gikk uten å betale.', '… ohne zu bezahlen'], ['ved å', 'Vi sparer ved å handle lokalt.', 'indem wir …'], ['å bli + Partizip', 'Ingen liker å bli lurt.', '… betrogen zu werden']]),
       ex=[('Jeg angrer på å ikke ha sagt noe.', 'Ich bereue, nichts gesagt zu haben.'), ('Etter å ha jobbet i tolv timer, sovnet hun på sofaen.', 'Nachdem sie zwölf Stunden gearbeitet hatte, schlief sie auf dem Sofa ein.'), ('Man lærer et språk best ved å snakke det.', 'Man lernt eine Sprache am besten, indem man sie spricht.')],
       mistakes=[('Etter å ha spist, bussen kom.', 'Etter at vi hadde spist, kom bussen.', 'Subjekt muss gleich sein; sonst Nebensatz.'), ('uten å har sett', 'uten å ha sett', 'Nach å: Infinitiv ha.'), ('Jeg angrer å ha sagt det.', 'Jeg angrer på å ha sagt det.', 'angre på.')])
L.verb('angre på', 'bereuen', 'angrer på', 'angret på', 'har angret på', 'Jeg angrer ikke på noe.', 'Ich bereue nichts.')
L.verb('dømme', 'verurteilen, urteilen', 'dømmer', 'dømte', 'har dømt', 'Han ble dømt til fengsel.', 'Er wurde zu Gefängnis verurteilt.')
L.verb('lure', 'täuschen, hereinlegen', 'lurer', 'lurte', 'har lurt', 'Ingen liker å bli lurt.', 'Niemand wird gern hereingelegt.')
L.verb('forklare seg', 'aussagen, sich erklären', 'forklarer seg', 'forklarte seg', 'har forklart seg', 'Vitnet forklarte seg for retten.', 'Der Zeuge sagte vor Gericht aus.')
L.verb('sovne', 'einschlafen', 'sovner', 'sovnet', 'har sovnet', 'Barna sovnet med en gang.', 'Die Kinder schliefen sofort ein.')
L.phrase('uten å', 'ohne zu', 'Hun gikk uten å si ha det.', 'Sie ging, ohne tschüss zu sagen.')
L.phrase('ved å', 'indem', 'Vi kan redusere utslippene ved å kjøre mindre.', 'Wir können die Emissionen verringern, indem wir weniger fahren.')
L.phrase('etter å ha', 'nachdem (man) … hat/hatte', 'Etter å ha tenkt meg om, sa jeg nei.', 'Nachdem ich nachgedacht hatte, sagte ich nein.')
L.adj('stolt', 'stolz', 'stolt', 'stolte', 'Hun er stolt av å ha klart det.', 'Sie ist stolz darauf, es geschafft zu haben.')
L.noun('rett', 'm', 'Gericht', 'retten', 'retter', 'rettene', 'Saken kommer opp i retten i mai.', 'Der Fall kommt im Mai vor Gericht.')
L.examples([('Han forlot møtet uten å ha sagt et eneste ord.', 'Er verließ die Besprechung, ohne ein einziges Wort gesagt zu haben.'), ('Jeg er glad for å ha fått denne muligheten.', 'Ich bin froh, diese Möglichkeit bekommen zu haben.'),
            ('I stedet for å klage kunne du hjelpe til.', 'Anstatt dich zu beschweren, könntest du mithelfen.'), ('Hun var stolt av å ha blitt valgt som leder.', 'Sie war stolz, als Leiterin gewählt worden zu sein.'), ('Etter å ha lest kontrakten nøye, skrev han under.', 'Nachdem er den Vertrag genau gelesen hatte, unterschrieb er.')])
L.dialog('Etter jobbintervjuet', 'Zwei Freunde nach einem Vorstellungsgespräch.', ('Kim', 'Tariq'), [
    ('A', 'Hvordan gikk det?', 'Wie ist es gelaufen?'),
    ('B', 'Jeg vet ikke. Jeg angrer litt på å ha snakket så mye om lønn.', 'Ich weiß nicht. Ich bereue ein bisschen, so viel über das Gehalt gesprochen zu haben.'),
    ('A', 'Det er jo lov å spørre. Du kan ikke ta en jobb uten å vite hva du tjener.', 'Fragen ist doch erlaubt. Du kannst keine Stelle annehmen, ohne zu wissen, was du verdienst.'),
    ('B', 'Sant. Og etter å ha hørt om prosjektene deres, har jeg skikkelig lyst på jobben.', 'Stimmt. Und nachdem ich von ihren Projekten gehört habe, habe ich richtig Lust auf die Stelle.'),
    ('A', 'Da kan du vise det ved å sende en kort takk på e-post.', 'Dann kannst du das zeigen, indem du eine kurze Dankes-E-Mail schickst.'),
    ('B', 'God idé – i stedet for å sitte her og bekymre meg!', 'Gute Idee – anstatt hier zu sitzen und mir Sorgen zu machen!')])
L.cw('Jeg angrer på å ___ sagt det.', 'Ich bereue, es gesagt zu haben.', ['ha', 'har', 'hadde'], 'ha', 'B2-infinitiv-perfekt')
L.cw('Han gikk ___ å betale.', 'Er ging, ohne zu bezahlen.', ['uten', 'ved', 'etter'], 'uten', 'B2-infinitiv-perfekt')
L.cw('Du kan spare penger ___ å sykle.', 'Du kannst Geld sparen, indem du Rad fährst.', ['ved', 'uten', 'i stedet for'], 'ved', 'B2-infinitiv-perfekt')
L.cw('___ å ha spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['Etter', 'Før', 'Ved'], 'Etter', 'B2-infinitiv-perfekt')
L.cw('Ingen liker å ___ kritisert.', 'Niemand wird gern kritisiert.', ['bli', 'være blitt', 'ble'], 'bli', 'B2-infinitiv-perfekt')
L.cw('Hun var stolt av å ha ___ valgt.', 'Sie war stolz, gewählt worden zu sein.', ['blitt', 'bli', 'ble'], 'blitt', 'B2-infinitiv-perfekt')
L.mq('Etter at hun hadde lest brevet, ringte hun.', ['Etter å ha lest brevet, ringte hun.'], 'Ersetze den Nebensatz durch «etter å ha».', 'Umformung', 'B2-infinitiv-perfekt')
L.mq('Han gikk. Han sa ikke ha det.', ['Han gikk uten å si ha det.'], 'Verbinde mit «uten å».', 'Umformung', 'B2-infinitiv-perfekt')
L.mq('Vi sparer penger fordi vi handler lokalt.', ['Vi sparer penger ved å handle lokalt.'], 'Formuliere mit «ved å».', 'Umformung', 'B2-infinitiv-perfekt')
L.fix('Etter å ha spist, bussen kom.', ['Etter at vi hadde spist, kom bussen.', 'Etter at vi hadde spist, kom bussen endelig.'], 'grammar', 'Verschiedene Subjekte → Nebensatz.', 'B2-infinitiv-perfekt')
L.fix('Hun gikk uten å har sagt noe.', 'Hun gikk uten å ha sagt noe.', 'form', 'Nach å: ha.', 'B2-infinitiv-perfekt')
L.fix('Jeg angrer å ha flyttet.', 'Jeg angrer på å ha flyttet.', 'missing', 'angre på.', 'B2-infinitiv-perfekt')
L.tno('Ich bin froh, dich getroffen zu haben.', ['Jeg er glad for å ha møtt deg.', 'Jeg er glad for å ha truffet deg.'], 'B2-infinitiv-perfekt')
L.tno('Anstatt dich zu beschweren, könntest du helfen.', ['I stedet for å klage kunne du hjelpe.', 'I stedet for å klage kunne du hjelpe til.'], 'B2-infinitiv-perfekt')
L.tno('Ich bereue nichts.', ['Jeg angrer ikke på noe.', 'Jeg angrer ingenting.'], 'B2-infinitiv-perfekt')
L.tde('Han forlot møtet uten å ha sagt et eneste ord.', ['Er verließ die Besprechung, ohne ein einziges Wort gesagt zu haben.'], 'B2-infinitiv-perfekt')
L.word_in('bereuen', 'angre på', None, 'B2-infinitiv-perfekt')
L.word_in('Gericht', 'rett', None, 'B2-infinitiv-perfekt')
L.word_in('einschlafen', 'sovne', None, 'B2-infinitiv-perfekt')
L.listen('Was bereut Tariq?', 'Jeg angrer litt på å ha snakket så mye om lønn.', ['So viel über das Gehalt gesprochen zu haben', 'Zu spät gekommen zu sein', 'Nichts gefragt zu haben'], 'So viel über das Gehalt gesprochen zu haben')
L.listen('Wie soll er Interesse zeigen?', 'Ved å sende en kort takk på e-post.', ['Mit einer Dankes-E-Mail', 'Mit einem Anruf', 'Mit einem Geschenk'], 'Mit einer Dankes-E-Mail')
L.dict('Etter å ha jobbet i tolv timer, sovnet hun på sofaen.', 'Nachdem sie zwölf Stunden gearbeitet hatte, schlief sie auf dem Sofa ein.')
L.dict('Man lærer et språk best ved å snakke det.', 'Man lernt eine Sprache am besten, indem man sie spricht.')
L.open('Schreibe fünf Sätze über dich: etwas, das du bereust (angre på å ha), etwas, worauf du stolz bist (stolt av å ha), etwas, das du ohne nachzudenken getan hast (uten å), wie du Norwegisch lernst (ved å) und was du nach etwas Wichtigem getan hast (etter å ha).',
       ['angre på å ha', 'stolt av å ha', 'uten å', 'ved å', 'etter å ha'],
       'Jeg angrer på å ikke ha lært norsk tidligere. Jeg er stolt av å ha bestått B1-prøven. En gang kjøpte jeg en dyr sykkel uten å tenke meg om. Jeg lærer norsk ved å lese aviser og høre på podkaster. Etter å ha flyttet til Norge, begynte jeg å gå på ski.',
       ['Konstruktionen korrekt.', 'Subjekt jeweils gleich.'])
L.speak('Jeg er glad for å ha lært norsk ved å snakke det hver dag.', 'Ich bin froh, Norwegisch gelernt zu haben, indem ich es jeden Tag gesprochen habe.')
L.save()

# ---------------- L03 Spaltsätze ----------------
L = Lesson('B2-M01-L03', 'Det var hun som …: Spaltsätze',
           ['Satzteile mit «Det er/var … som» hervorheben', 'Spaltsätze mit Zeit- und Ortsangaben bilden', 'Fragen mit «Hvem er det som …?» verstehen'], 'B2-M01-L02')
L.rule('B2-utbrytning', 'Spaltsätze (utbrytning)',
       ['Mit «Det er/var X som …» hebt man X hervor: Kari vant. → Det var Kari som vant. (Es war Kari, die gewann.)',
        'Ist X Objekt oder Adverbial, kann «som» bei Objekten wegfallen; bei Adverbialen benutzt man «at» oder «som»: Det var i Bergen (at/som) vi møttes.',
        'Fragen: Hvem er det som har ringt? – Hva er det du sier? – Hvor var det dere bodde? Sehr häufig im gesprochenen Norwegisch!',
        'Verneinung: Det var ikke jeg som gjorde det. (Ich war es nicht.)',
        'Zeitform: «Det er» für Gegenwart, «Det var» für Vergangenheit; oft auch «det var» in Gegenwartsbedeutung: Hva var det du het igjen? (Wie hießt du noch mal?)',
        'Im Deutschen oft mit Betonung statt Spaltsatz: Det var Per som ringte. = PER hat angerufen.'],
       table=(['Normal', 'Spaltsatz', 'Betonung'], [['Per ringte.', 'Det var Per som ringte.', 'Subjekt'], ['Jeg kjøpte boka.', 'Det var boka (som) jeg kjøpte.', 'Objekt'], ['Vi møttes i Bergen.', 'Det var i Bergen (at) vi møttes.', 'Ort'], ['Hun kom i går.', 'Det var i går (at) hun kom.', 'Zeit'], ['Hvem ringte?', 'Hvem var det som ringte?', 'Frage']]),
       ex=[('Det var faren min som lærte meg å gå på ski.', 'Mein Vater war es, der mir das Skifahren beibrachte.'), ('Det var ikke jeg som spiste kaka!', 'Ich war es nicht, der den Kuchen gegessen hat!'), ('Hva er det du vil egentlig?', 'Was willst du eigentlich?')],
       mistakes=[('Det var Per hvem ringte.', 'Det var Per som ringte.', 'Spaltsatz mit som.'), ('Det var jeg ikke som gjorde det.', 'Det var ikke jeg som gjorde det.', 'ikke vor dem hervorgehobenen Teil.'), ('Hvem er det ringer?', 'Hvem er det som ringer?', 'Subjekt → som obligatorisch.')])
L.verb('lære bort', 'beibringen', 'lærer bort', 'lærte bort', 'har lært bort', 'Hun lærte bort strikking til barnebarna.', 'Sie brachte ihren Enkeln das Stricken bei.')
L.verb('avgjøre', 'entscheiden', 'avgjør', 'avgjorde', 'har avgjort', 'Det var været som avgjorde saken.', 'Das Wetter gab den Ausschlag.')
L.verb('oppdage', 'entdecken', 'oppdager', 'oppdaget', 'har oppdaget', 'Hvem var det som oppdaget feilen?', 'Wer hat den Fehler entdeckt?')
L.noun('skyld', 'm', 'Schuld', 'skylden', 'skyld', 'skyldene', 'Det var ikke din skyld.', 'Es war nicht deine Schuld.')
L.noun('årsak', 'm', 'Ursache', 'årsaken', 'årsaker', 'årsakene', 'Det var ikke regnet som var årsaken.', 'Es war nicht der Regen, der die Ursache war.')
L.noun('vendepunkt', 'n', 'Wendepunkt', 'vendepunktet', 'vendepunkter', 'vendepunktene', 'Det var der vendepunktet kom.', 'Dort kam der Wendepunkt.')
L.phrase('det var ikke meg', 'ich war es nicht', '– Hvem knuste glasset? – Det var ikke meg!', '– Wer hat das Glas zerbrochen? – Ich war es nicht!')
L.phrase('hva var det du het igjen', 'wie hießt du noch mal', 'Unnskyld, hva var det du het igjen?', 'Entschuldigung, wie hießt du noch mal?')
L.phrase('hvem er det som', 'wer ist es, der …', 'Hvem er det som bestemmer her?', 'Wer bestimmt hier?')
L.adj('avgjørende', 'entscheidend', 'avgjørende', 'avgjørende', 'Det var et avgjørende øyeblikk.', 'Es war ein entscheidender Moment.')
L.examples([('Det var i Tromsø vi så nordlyset for første gang.', 'In Tromsø haben wir das Nordlicht zum ersten Mal gesehen.'), ('Hvem var det som oppdaget feilen?', 'Wer hat den Fehler entdeckt?'),
            ('Det er ikke pengene som er problemet, det er tiden.', 'Nicht das Geld ist das Problem, sondern die Zeit.'), ('Det var først da jeg flyttet, at jeg forstod hvor mye jeg savnet familien.', 'Erst als ich umzog, verstand ich, wie sehr ich meine Familie vermisste.'), ('Hva var det du het igjen?', 'Wie hießt du noch mal?')])
L.reading('Hvem fant opp ostehøvelen?', [('Mange tror at ostehøvelen er en svensk oppfinnelse, men det var en nordmann som fant den opp.', 'Viele glauben, dass der Käsehobel eine schwedische Erfindung ist, aber es war ein Norweger, der ihn erfand.'),
                                         ('Det var snekkeren Thor Bjørklund fra Lillehammer som fikk patent på den i 1925.', 'Es war der Tischler Thor Bjørklund aus Lillehammer, der 1925 das Patent darauf bekam.'),
                                         ('Det var irritasjonen over ujevne osteskiver som gav ham ideen.', 'Es war der Ärger über ungleichmäßige Käsescheiben, der ihn auf die Idee brachte.'),
                                         ('Han brukte høvelen fra verkstedet som modell.', 'Er nahm den Hobel aus seiner Werkstatt als Vorbild.'),
                                         ('Det var først etter krigen at ostehøvelen ble vanlig i nesten alle norske hjem.', 'Erst nach dem Krieg wurde der Käsehobel in fast allen norwegischen Haushalten üblich.')],
          [('Wer erfand den Käsehobel?', ['Ein Norweger', 'Ein Schwede', 'Ein Däne'], 'Ein Norweger'),
           ('Was brachte ihn auf die Idee?', ['Ungleichmäßige Käsescheiben', 'Ein Wettbewerb', 'Sein Chef'], 'Ungleichmäßige Käsescheiben'),
           ('Wann wurde er überall üblich?', ['Nach dem Krieg', '1925', 'Im 19. Jahrhundert'], 'Nach dem Krieg')])
L.cw('Det var Kari ___ vant.', 'Kari war es, die gewann.', ['som', 'hvem', 'at'], 'som', 'B2-utbrytning')
L.cw('Det var ___ jeg som gjorde det.', 'Ich war es nicht, der es getan hat.', ['ikke', 'aldri ikke', 'ingen'], 'ikke', 'B2-utbrytning')
L.cw('Hvem er det ___ ringer så sent?', 'Wer ruft so spät an?', ['som', 'at', 'der'], 'som', 'B2-utbrytning')
L.cw('Det var i Bergen ___ vi møttes.', 'In Bergen haben wir uns kennengelernt.', ['at', 'hvor som', 'der at'], 'at', 'B2-utbrytning')
L.cw('Hva var det du ___ igjen?', 'Wie hießt du noch mal?', ['het', 'heter', 'hette'], 'het', 'B2-utbrytning')
L.cw('Det var ikke din ___.', 'Es war nicht deine Schuld.', ['skyld', 'årsak', 'feil skyld'], 'skyld', 'B2-utbrytning')
L.mq('Per ringte i går.', ['Det var Per som ringte i går.'], 'Hebe «Per» hervor.', 'Spaltsatz', 'B2-utbrytning')
L.mq('Vi så nordlyset i Tromsø.', ['Det var i Tromsø vi så nordlyset.', 'Det var i Tromsø at vi så nordlyset.', 'Det var i Tromsø som vi så nordlyset.'], 'Hebe «i Tromsø» hervor.', 'Spaltsatz', 'B2-utbrytning')
L.mq('Hvem oppdaget feilen?', ['Hvem var det som oppdaget feilen?'], 'Formuliere als Spaltsatz-Frage.', 'Spaltsatz', 'B2-utbrytning')
L.fix('Det var Lise hvem vant.', 'Det var Lise som vant.', 'word', 'Spaltsatz: som.', 'B2-utbrytning')
L.fix('Det var jeg ikke som tok den.', 'Det var ikke jeg som tok den.', 'order', 'ikke vor dem hervorgehobenen Teil.', 'B2-utbrytning')
L.fix('Hvem er det har spist kaka?', 'Hvem er det som har spist kaka?', 'missing', 'Subjekt → som.', 'B2-utbrytning')
L.tno('Wer hat angerufen?', ['Hvem var det som ringte?', 'Hvem ringte?'], 'B2-utbrytning')
L.tno('Ich war es nicht!', ['Det var ikke meg!', 'Det var ikke jeg!'], 'B2-utbrytning')
L.tno('Nicht das Geld ist das Problem.', ['Det er ikke pengene som er problemet.'], 'B2-utbrytning')
L.tde('Det var først da jeg flyttet, at jeg forstod hvor mye jeg savnet familien.', ['Erst als ich umzog, verstand ich, wie sehr ich meine Familie vermisste.'], 'B2-utbrytning')
L.word_in('Ursache', 'årsak', None, 'B2-utbrytning')
L.word_in('Wendepunkt', 'vendepunkt', None, 'B2-utbrytning')
L.word_in('entscheidend', 'avgjørende', None, 'B2-utbrytning')
L.listen('Wer bekam 1925 das Patent?', 'Det var snekkeren Thor Bjørklund fra Lillehammer som fikk patent på den i 1925.', ['Thor Bjørklund', 'Ein schwedischer Ingenieur', 'Ein Käsehersteller'], 'Thor Bjørklund')
L.listen('Was diente als Vorbild?', 'Han brukte høvelen fra verkstedet som modell.', ['Ein Hobel', 'Ein Messer', 'Eine Säge'], 'Ein Hobel')
L.dict('Det var faren min som lærte meg å gå på ski.', 'Mein Vater war es, der mir das Skifahren beibrachte.')
L.dict('Hvem var det som oppdaget feilen?', 'Wer hat den Fehler entdeckt?')
L.open('Antworte auf jede Frage mit einem Spaltsatz und hebe den wichtigen Teil hervor: 1. Hvem lærte deg å sykle? 2. Hvor møtte du partneren/en god venn? 3. Når bestemte du deg for å lære norsk? 4. Hva er det vanskeligste med norsk?',
       ['det var … som', 'det var i … (at)', 'det var da … at', 'det er … som'],
       '1. Det var bestefaren min som lærte meg å sykle. 2. Det var på et kurs i Berlin at jeg møtte min beste venn. 3. Det var etter en ferie i Lofoten at jeg bestemte meg for å lære norsk. 4. Det er uttalen som er det vanskeligste, ikke grammatikken.',
       ['Spaltsätze korrekt.', 'som/at richtig.'])
L.speak('Det var ikke jeg som spiste kaka – det var hunden!', 'Ich war es nicht, der den Kuchen gegessen hat – es war der Hund!')
L.save()
