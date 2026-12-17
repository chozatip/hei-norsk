import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Falsche Freunde ----------------
L = Lesson('B2-M32-L01', 'Falske venner: Falsche Freunde Deutsch–Norwegisch',
           ['Typische falsche Freunde zwischen Deutsch und Norwegisch kennen', 'Bedeutungsfehler in eigenen Texten erkennen', 'Die richtigen norwegischen Entsprechungen verwenden'], 'B2-M31-L03')
L.rule('B2-falske-venner', 'Falsche Freunde',
       ['eventuelt = gegebenenfalls, möglicherweise (wie «eventuell»): Vi kan eventuelt ta toget. Aber «schließlich, letztendlich» heißt til slutt.',
        'fast = fest, dauerhaft (fast jobb = Festanstellung). «fast» (beinahe) = nesten.',
        'frisk = gesund (Er du frisk igjen?) – «frisch» = fersk (ferskt brød).',
        'gift = verheiratet (Er du gift?) – «Gift» = gift (n) ist auch Gift, aber «verheiratet» ist viel häufiger. Kontext!',
        'rar = seltsam, komisch – «rar» (selten) = sjelden.',
        'slem = frech, gemein (en slem gutt) – «schlimm» = ille / alvorlig.',
        'glatt = glatt, rutschig (Det er glatt ute!) – aber auch «problemlos»: Det gikk glatt.',
        'bekomme: Det bekommer meg ikke = Das bekommt mir nicht. «bekommen» = få!'],
       table=(['Norwegisch', 'heißt', 'Deutsch «…» heißt'], [['fast', 'fest, dauerhaft', 'fast = nesten'], ['frisk', 'gesund', 'frisch = fersk'], ['rar', 'seltsam', 'rar = sjelden'], ['slem', 'gemein, frech', 'schlimm = ille'], ['gift', 'verheiratet', '(auch: Gift)'], ['bekomme', 'bekommen (gut/schlecht)', 'bekommen = få']]),
       ex=[('Jeg har fått fast jobb!', 'Ich habe eine Festanstellung bekommen!'),
           ('Er du frisk igjen etter influensaen?', 'Bist du nach der Grippe wieder gesund?'),
           ('Det var en rar opplevelse.', 'Das war ein seltsames Erlebnis.')],
       mistakes=[('Jeg bekom et brev i går.', 'Jeg fikk et brev i går.', 'bekommen = få.'), ('Jeg er fast ferdig.', 'Jeg er nesten ferdig.', 'fast (beinahe) = nesten.')])
L.adj('fast', 'fest, dauerhaft', 'fast', 'faste', 'Hun har fast jobb.', 'Sie hat eine Festanstellung.')
L.adj('frisk', 'gesund', 'friskt', 'friske', 'Barna er friske igjen.', 'Die Kinder sind wieder gesund.')
L.adj('fersk', 'frisch', 'ferskt', 'ferske', 'Vi kjøpte fersk fisk.', 'Wir kauften frischen Fisch.')
L.adj('rar', 'seltsam, komisch', 'rart', 'rare', 'For et rart vær!', 'Was für ein seltsames Wetter!')
L.adj('sjelden', 'selten', 'sjeldent', 'sjeldne', 'Det er en sjelden fugl.', 'Das ist ein seltener Vogel.')
L.adj('slem', 'gemein, frech', 'slemt', 'slemme', 'Ikke vær slem mot søsteren din!', 'Sei nicht gemein zu deiner Schwester!')
L.adj('ille', 'schlimm', 'ille', 'ille', 'Det var ikke så ille.', 'Das war nicht so schlimm.')
L.adj('gift', 'verheiratet', 'gift', 'gifte', 'De har vært gift i 20 år.', 'Sie sind seit 20 Jahren verheiratet.')
L.word('nesten', 'fast, beinahe', 'adv', 'Jeg er nesten ferdig.', 'Ich bin fast fertig.')
L.word('eventuelt', 'gegebenenfalls, eventuell', 'adv', 'Vi kan eventuelt ta toget.', 'Wir können gegebenenfalls den Zug nehmen.')
L.verb('bekomme', 'bekommen (gut/schlecht)', 'bekommer', 'bekom', 'har bekommet', 'Sterk mat bekommer meg ikke.', 'Scharfes Essen bekommt mir nicht.')
L.examples([('Jeg fikk en pakke i går.', 'Ich habe gestern ein Paket bekommen.'),
            ('Brødet er ferskt, det er bakt i dag.', 'Das Brot ist frisch, es wurde heute gebacken.'),
            ('Det er sjelden at det snør i Bergen i april.', 'Es ist selten, dass es in Bergen im April schneit.'),
            ('Det er ille at så mange er syke.', 'Es ist schlimm, dass so viele krank sind.'),
            ('Til slutt fant vi en løsning.', 'Schließlich fanden wir eine Lösung.')])
L.reading('Annas e-post', [('Anna fra München skrev en e-post til sin norske kollega etter et kurs.', 'Anna aus München schrieb nach einem Kurs eine E-Mail an ihren norwegischen Kollegen.'),
                           ('Hun skrev: «Jeg er fast ferdig med rapporten, og jeg bekom mange gode tips på kurset.»', 'Sie schrieb: «Jeg er fast ferdig med rapporten, og jeg bekom mange gode tips på kurset.»'),
                           ('Kollegaen svarte vennlig: «Du mener nok nesten ferdig og fikk mange tips.»', 'Der Kollege antwortete freundlich: «Du meinst wohl nesten ferdig und fikk mange tips.»'),
                           ('Senere skrev Anna at hun var rar på å se Bergen, men hun mente nysgjerrig.', 'Später schrieb Anna, dass sie «rar» darauf sei, Bergen zu sehen, aber sie meinte neugierig.'),
                           ('I dag ler de begge av de falske vennene.', 'Heute lachen beide über die falschen Freunde.')],
          [('Was meinte Anna mit «fast ferdig»?', ['fast fertig – auf Norwegisch: nesten ferdig', 'endgültig fertig', 'schnell fertig'], 'fast fertig – auf Norwegisch: nesten ferdig'),
           ('Was ist das richtige Wort für «bekommen»?', ['få', 'bekomme', 'komme'], 'få'),
           ('Was bedeutet «rar» auf Norwegisch?', ['seltsam', 'neugierig', 'selten'], 'seltsam')])
L.cw('Jeg er ___ ferdig.', 'Ich bin fast fertig.', ['nesten', 'fast', 'snart'], 'nesten', 'B2-falske-venner')
L.cw('Jeg ___ et brev i går.', 'Ich habe gestern einen Brief bekommen.', ['fikk', 'bekom', 'kom'], 'fikk', 'B2-falske-venner')
L.cw('Vi kjøpte ___ fisk.', 'Wir kauften frischen Fisch.', ['fersk', 'frisk', 'frisch'], 'fersk', 'B2-falske-venner')
L.cw('Det er en ___ fugl.', 'Das ist ein seltener Vogel.', ['sjelden', 'rar', 'sjeldent'], 'sjelden', 'B2-falske-venner')
L.cw('Det var ikke så ___.', 'Das war nicht so schlimm.', ['ille', 'slemt', 'slem'], 'ille', 'B2-falske-venner')
L.cw('Er du ___ igjen?', 'Bist du wieder gesund?', ['frisk', 'fersk', 'fast'], 'frisk', 'B2-falske-venner')
L.pick('Was bedeutet «Er du gift?»', ['Bist du verheiratet?', 'Bist du giftig?', 'Hast du Gift?'], 'Bist du verheiratet?', prompt='Bedeutung', rule='B2-falske-venner')
L.pick('Was bedeutet «fast jobb»?', ['Festanstellung', 'Fast ein Job', 'Schneller Job'], 'Festanstellung', prompt='Bedeutung', rule='B2-falske-venner')
L.pick('Wie sagt man «Schließlich haben wir es geschafft»?', ['Til slutt klarte vi det.', 'Eventuelt klarte vi det.', 'Fast klarte vi det.'], 'Til slutt klarte vi det.', prompt='Übersetzung', rule='B2-falske-venner')
L.fix('Jeg bekom en gave av mormor.', 'Jeg fikk en gave av mormor.', 'word', 'bekommen = få.', 'B2-falske-venner')
L.fix('Det er rart at det snør i juli. (gemeint: selten)', 'Det er sjelden at det snør i juli.', 'word', 'selten = sjelden.', 'B2-falske-venner')
L.fix('Det var slemt med ulykken.', 'Det var ille med ulykken.', 'word', 'schlimm = ille.', 'B2-falske-venner')
L.tno('Ich habe eine Festanstellung bekommen!', ['Jeg har fått fast jobb!', 'Jeg fikk fast jobb!'], 'B2-falske-venner')
L.tno('Das Brot ist frisch.', ['Brødet er ferskt.'], 'B2-falske-venner')
L.tno('Scharfes Essen bekommt mir nicht.', ['Sterk mat bekommer meg ikke.'], 'B2-falske-venner')
L.tde('Det var en rar opplevelse.', ['Das war ein seltsames Erlebnis.', 'Das war ein komisches Erlebnis.'], 'B2-falske-venner')
L.word_in('fast, beinahe', 'nesten', None, 'B2-falske-venner')
L.word_in('selten', 'sjelden', None, 'B2-falske-venner')
L.word_in('frisch (Lebensmittel)', 'fersk', None, 'B2-falske-venner')
L.listen('Was hat Anna eigentlich gemeint?', 'Du mener nok nesten ferdig og fikk mange tips.', ['nesten ferdig og fikk', 'fast ferdig og bekom', 'snart ferdig og kom'], 'nesten ferdig og fikk')
L.listen('Worüber lachen sie heute?', 'I dag ler de begge av de falske vennene.', ['Über die falschen Freunde', 'Über den Kurs', 'Über Bergen'], 'Über die falschen Freunde')
L.dict('Jeg er nesten ferdig med rapporten.', 'Ich bin fast fertig mit dem Bericht.')
L.dict('Er du frisk igjen etter influensaen?', 'Bist du nach der Grippe wieder gesund?')
L.open('Korrigiere Annas zweite E-Mail und erkläre jeden Fehler kurz auf Deutsch: «Hei Ola! Jeg er fast ferdig med prosjektet. Jeg bekom gode tilbakemeldinger, men sjefen var litt slem med budsjettet – det var slemt! Eventuelt fikk vi mer penger. Det er rart at alt går så bra.»',
       ['nesten', 'fikk', 'ille', 'til slutt', 'sjelden'],
       'Hei Ola! Jeg er nesten ferdig med prosjektet (fast = nesten). Jeg fikk gode tilbakemeldinger (bekommen = få), men sjefen var litt streng med budsjettet – det var ille (schlimm = ille)! Til slutt fikk vi mer penger (schließlich = til slutt). Det er sjelden at alt går så bra (selten = sjelden).',
       ['Alle falschen Freunde gefunden.', 'Kurze Erklärungen.'])
L.speak('Jeg er nesten ferdig, og jeg fikk mange gode tips.', 'Ich bin fast fertig, und ich habe viele gute Tipps bekommen.')
L.save()

# ---------------- L02 Typische Grammatikfehler ----------------
L = Lesson('B2-M32-L02', 'Ikke etter verbet?: Typische Grammatikfehler',
           ['Die häufigsten Grammatikfehler deutschsprachiger Lernender erkennen', 'V2, Stellung von «ikke», «sin/hans» und Zeitangaben sicher anwenden', 'Eigene Texte gezielt auf diese Fehler prüfen'], 'B2-M32-L01')
L.rule('B2-tyskfeil', 'Top-Fehler deutschsprachiger Lernender',
       ['1. Verb am Satzende (deutsche Nebensatzstellung): Norwegisch hat KEIN Verb am Ende. ✗ … fordi jeg i går syk var → ✓ … fordi jeg var syk i går.',
        '2. «ikke» im Nebensatz VOR dem Verb: ✓ … at jeg ikke kommer. (im Hauptsatz: Jeg kommer ikke.)',
        '3. V2 nach Adverbial: ✓ I morgen reiser vi. (nicht: I morgen vi reiser.)',
        '4. sin/hans: ✓ Per tar bilen sin (seinen eigenen). Per tar bilen hans (eines anderen).',
        '5. Zeitangaben: for to år siden (vor zwei Jahren) – i to år (seit/für zwei Jahre) – om to år (in zwei Jahren). ✗ før to år → ✓ for to år siden.',
        '6. Doppelte Bestimmtheit: ✓ det store huset (nicht: det store hus / store huset im Schriftlichen).',
        '7. «zu» + Infinitiv: å, nicht «til»: ✓ Det er lett å lære. – aber: Jeg bruker den til å skrive.'],
       table=(['Fehler', 'Richtig'], [['… fordi jeg syk var.', '… fordi jeg var syk.'], ['… at jeg kommer ikke.', '… at jeg ikke kommer.'], ['I dag jeg jobber.', 'I dag jobber jeg.'], ['før to år', 'for to år siden'], ['det store hus', 'det store huset'], ['Per elsker kona hans. (eigene)', 'Per elsker kona si.']]),
       ex=[('Jeg kom for sent fordi bussen ikke kom.', 'Ich kam zu spät, weil der Bus nicht kam.'),
           ('For tre år siden flyttet jeg til Norge.', 'Vor drei Jahren bin ich nach Norwegen gezogen.'),
           ('Hun besøkte moren sin i helgen.', 'Sie besuchte am Wochenende ihre (eigene) Mutter.')],
       mistakes=[('Han sa at han kommer ikke.', 'Han sa at han ikke kommer.', 'ikke vor dem Verb im Nebensatz.'), ('Før to år bodde jeg i Wien.', 'For to år siden bodde jeg i Wien.', 'vor = for … siden.')])
L.phrase('for … siden', 'vor (zeitlich)', 'Jeg kom hit for fem år siden.', 'Ich kam vor fünf Jahren hierher.')
L.noun('ordstilling', 'm', 'Wortstellung', 'ordstillingen', 'ordstillinger', 'ordstillingene', 'Ordstillingen er viktig i norsk.', 'Die Wortstellung ist im Norwegischen wichtig.', defSgAlt='ordstillinga')
L.noun('leddsetning', 'm', 'Nebensatz', 'leddsetningen', 'leddsetninger', 'leddsetningene', 'I leddsetningen står «ikke» foran verbet.', 'Im Nebensatz steht «ikke» vor dem Verb.', defSgAlt='leddsetninga')
L.noun('helsetning', 'm', 'Hauptsatz', 'helsetningen', 'helsetninger', 'helsetningene', 'I helsetningen står verbet på plass to.', 'Im Hauptsatz steht das Verb an zweiter Stelle.', defSgAlt='helsetninga')
L.noun('feil', 'm', 'Fehler', 'feilen', 'feil', 'feilene', 'Alle gjør feil.', 'Alle machen Fehler.')
L.mass('interferens', 'm', 'Interferenz (Einfluss der Muttersprache)', 'Mange feil skyldes interferens fra tysk.', 'Viele Fehler beruhen auf Interferenz aus dem Deutschen.')
L.verb('rette', 'korrigieren', 'retter', 'rettet', 'har rettet', 'Læreren rettet stilen min.', 'Die Lehrerin korrigierte meinen Aufsatz.')
L.verb('overføre', 'übertragen', 'overfører', 'overførte', 'har overført', 'Ikke overfør tysk ordstilling til norsk.', 'Übertrage die deutsche Wortstellung nicht aufs Norwegische.')
L.verb('unngå', 'vermeiden', 'unngår', 'unngikk', 'har unngått', 'Hvordan kan jeg unngå disse feilene?', 'Wie kann ich diese Fehler vermeiden?')
L.adj('typisk', 'typisch', 'typisk', 'typiske', 'Det er en typisk feil.', 'Das ist ein typischer Fehler.')
L.adj('vanlig', 'häufig, üblich', 'vanlig', 'vanlige', 'Dette er en vanlig feil blant tyskere.', 'Das ist ein häufiger Fehler bei Deutschen.')
L.examples([('Jeg vet at han ikke liker fisk.', 'Ich weiß, dass er keinen Fisch mag.'),
            ('I morgen skal vi på tur.', 'Morgen gehen wir wandern.'),
            ('Jeg har bodd i Norge i fem år.', 'Ich wohne seit fünf Jahren in Norwegen.'),
            ('Om to uker begynner ferien.', 'In zwei Wochen beginnt der Urlaub.'),
            ('Det er vanskelig å lære uttalen.', 'Es ist schwer, die Aussprache zu lernen.')])
L.reading('Tobias sin tekst', [('Tobias skrev: «I fjor jeg flyttet til Stavanger, fordi jeg en ny jobb fikk.»', 'Tobias schrieb: «I fjor jeg flyttet til Stavanger, fordi jeg en ny jobb fikk.»'),
                               ('Læreren rettet: «I fjor flyttet jeg til Stavanger, fordi jeg fikk en ny jobb.»', 'Die Lehrerin korrigierte: «I fjor flyttet jeg til Stavanger, fordi jeg fikk en ny jobb.»'),
                               ('Hun forklarte at verbet alltid står på plass to i helsetningen, og at det aldri står sist i leddsetningen.', 'Sie erklärte, dass das Verb im Hauptsatz immer an zweiter Stelle steht und im Nebensatz nie am Ende.'),
                               ('Tobias hadde også skrevet «før to år», men det heter «for to år siden».', 'Tobias hatte auch «før to år» geschrieben, aber es heißt «for to år siden».'),
                               ('Læreren sa at dette er typiske feil for tyskere, og at de forsvinner med øvelse.', 'Die Lehrerin sagte, dass das typische Fehler für Deutsche seien und mit Übung verschwänden.')],
          [('Was war Tobias’ Hauptfehler?', ['Deutsche Wortstellung', 'Falsche Vokabeln', 'Rechtschreibung'], 'Deutsche Wortstellung'),
           ('Wo steht das Verb im norwegischen Nebensatz?', ['Nie am Ende', 'Immer am Ende', 'Immer am Anfang'], 'Nie am Ende'),
           ('Wie heißt «vor zwei Jahren» richtig?', ['for to år siden', 'før to år', 'i to år'], 'for to år siden')])
L.pick('Welcher Satz ist richtig?', ['Han sa at han ikke kommer.', 'Han sa at han kommer ikke.', 'Han sa at ikke han kommer.'], 'Han sa at han ikke kommer.', rule='B2-tyskfeil')
L.pick('Welcher Satz ist richtig?', ['I morgen reiser vi til Oslo.', 'I morgen vi reiser til Oslo.', 'I morgen til Oslo vi reiser.'], 'I morgen reiser vi til Oslo.', rule='B2-tyskfeil')
L.pick('Per liebt seine (eigene) Frau.', ['Per elsker kona si.', 'Per elsker kona hans.', 'Per elsker sin kone hans.'], 'Per elsker kona si.', prompt='sin/hans', rule='B2-tyskfeil')
L.prep('Jeg flyttet hit ___ tre år siden.', 'Ich bin vor drei Jahren hierher gezogen.', ['for', 'før', 'i'], 'for', 'B2-tyskfeil')
L.prep('Jeg har bodd her ___ tre år.', 'Ich wohne seit drei Jahren hier.', ['i', 'for', 'siden'], 'i', 'B2-tyskfeil')
L.prep('Ferien begynner ___ to uker.', 'Der Urlaub beginnt in zwei Wochen.', ['om', 'i', 'på'], 'om', 'B2-tyskfeil')
L.cw('Det er vanskelig ___ lære uttalen.', 'Es ist schwer, die Aussprache zu lernen.', ['å', 'til', 'for'], 'å', 'B2-tyskfeil')
L.fix('Jeg kom for sent, fordi bussen for sent kom.', 'Jeg kom for sent, fordi bussen kom for sent.', 'order', 'Kein Verb am Satzende.', 'B2-tyskfeil')
L.fix('Hun sa at hun har ikke tid.', 'Hun sa at hun ikke har tid.', 'order', 'ikke vor dem Verb im Nebensatz.', 'B2-tyskfeil')
L.fix('Før to år begynte jeg å lære norsk.', 'For to år siden begynte jeg å lære norsk.', 'word', 'vor = for … siden.', 'B2-tyskfeil')
L.fix('I går jeg var syk.', 'I går var jeg syk.', 'order', 'V2.', 'B2-tyskfeil')
L.fix('Vi bor i det gamle hus.', 'Vi bor i det gamle huset.', 'form', 'Doppelte Bestimmtheit.', 'B2-tyskfeil')
L.fix('Kari ringte moren hennes. (ihre eigene)', 'Kari ringte moren sin.', 'word', 'eigene = sin.', 'B2-tyskfeil')
L.build('Ich weiß, dass er keinen Fisch mag.', 'Jeg vet at han ikke liker fisk .', ['ikke liker han'], 'B2-tyskfeil')
L.build('Morgen gehen wir wandern.', 'I morgen skal vi på tur .', ['vi skal'], 'B2-tyskfeil')
L.tno('Ich kam vor fünf Jahren hierher.', ['Jeg kom hit for fem år siden.'], 'B2-tyskfeil')
L.tno('Ich wohne seit fünf Jahren in Norwegen.', ['Jeg har bodd i Norge i fem år.', 'Jeg har bodd i Norge i fem år nå.'], 'B2-tyskfeil')
L.tno('Er sagte, dass er nicht kommt.', ['Han sa at han ikke kommer.', 'Han sa at han ikke kom.'], 'B2-tyskfeil')
L.word_in('Nebensatz', 'leddsetning', None, 'B2-tyskfeil')
L.word_in('vermeiden', 'unngå', None, 'B2-tyskfeil')
L.word_in('Wortstellung', 'ordstilling', None, 'B2-tyskfeil')
L.listen('Wo steht das Verb im Hauptsatz?', 'Verbet står alltid på plass to i helsetningen.', ['An zweiter Stelle', 'Am Ende', 'Am Anfang'], 'An zweiter Stelle')
L.listen('Was sagt die Lehrerin über die Fehler?', 'De forsvinner med øvelse.', ['Sie verschwinden mit Übung.', 'Sie bleiben für immer.', 'Sie sind nicht wichtig.'], 'Sie verschwinden mit Übung.')
L.dict('For tre år siden flyttet jeg til Norge.', 'Vor drei Jahren bin ich nach Norwegen gezogen.')
L.dict('Jeg vet at han ikke liker fisk.', 'Ich weiß, dass er keinen Fisch mag.')
L.open('Korrigiere diesen Text (sechs Fehler) und schreibe ihn richtig ab: «Før fire år jeg kom til Norge. Jeg visste ikke at det så kaldt var. Min første vinter jeg var ofte syk. Nina hjalp meg mye, og jeg besøkte ofte foreldrene hennes (ihre eigenen Eltern = Ninas). Nå jeg bor i et lite hus og jeg liker det veldig.»',
       ['for … siden', 'V2', 'ikke vor dem Verb', 'sin / hennes'],
       'For fire år siden kom jeg til Norge. Jeg visste ikke at det var så kaldt. Den første vinteren var jeg ofte syk. Nina hjalp meg mye, og jeg besøkte ofte foreldrene hennes. Nå bor jeg i et lite hus, og jeg liker det veldig godt.',
       ['Alle Wortstellungsfehler korrigiert.', 'for … siden.', 'hennes bleibt (es sind nicht die eigenen Eltern des Subjekts «jeg»).'])
L.speak('For tre år siden flyttet jeg til Norge, fordi jeg fikk en ny jobb.', 'Vor drei Jahren bin ich nach Norwegen gezogen, weil ich einen neuen Job bekommen habe.')
L.save()

# ---------------- L03 Rechtschreibung ----------------
L = Lesson('B2-M32-L03', 'Lammelår eller lamme lår?: Rechtschreibung',
           ['Zusammensetzungen zusammenschreiben (særskriving vermeiden)', 'Typische Rechtschreibfehler bei Groß-/Kleinschreibung und Doppelkonsonanten vermeiden', 'Einen Text systematisch Korrektur lesen'], 'B2-M32-L02')
L.rule('B2-rettskriving', 'Rechtschreibung: Zusammensetzungen, Kleinschreibung, Doppelkonsonanten',
       ['Særskriving (getrennt schreiben) verändert die Bedeutung! lammelår = Lammkeule ↔ lamme lår = gelähmte Oberschenkel. – røykfritt = rauchfrei ↔ røyk fritt = rauch ungehindert. Norwegisch schreibt Zusammensetzungen zusammen, wie Deutsch.',
        'Kleinschreibung: Wochentage, Monate, Sprachen, Nationalitäten und Adjektive von Ländernamen klein: mandag, mars, norsk, en tysker, tysk øl. – Aber Ländernamen groß: Tyskland.',
        'Anrede: «du/deg» klein. Großes «De/Dem» ist sehr förmlich und veraltet.',
        'Doppelkonsonanten zeigen einen kurzen Vokal: tak (Dach, langes a) ↔ takk (danke, kurzes a), hat (Hass) ↔ hatt (Hut / gehabt), vil ↔ vill (wild).',
        'Am Wortende schreibt man meist nur ein m: rom, dum, kom (Präteritum von komme) – aber: komme, dumme (Doppel-m zwischen Vokalen).',
        'Typische Verwechslungen: og (und) ↔ å (zu) – beide klingen gleich [å]! ✓ Jeg liker å lese og å skrive.'],
       table=(['Richtig', 'Falsch', 'Warum'], [['lammelår', 'lamme lår', 'Zusammensetzung'], ['på mandag', 'på Mandag', 'Wochentage klein'], ['Jeg snakker tysk.', 'Jeg snakker Tysk.', 'Sprachen klein'], ['takk', 'tak', 'kurzer Vokal'], ['Jeg liker å lese.', 'Jeg liker og lese.', 'Infinitiv = å']]),
       ex=[('Vi har lammelår til middag.', 'Wir haben Lammkeule zum Abendessen.'),
           ('Jeg begynner på norskkurset på tirsdag.', 'Ich beginne am Dienstag mit dem Norwegischkurs.'),
           ('Det er lett å glemme og vanskelig å huske.', 'Es ist leicht zu vergessen und schwer, sich zu erinnern.')],
       mistakes=[('Jeg kommer fra Tyskland og snakker Tysk.', 'Jeg kommer fra Tyskland og snakker tysk.', 'Sprache klein.'), ('Jeg prøver og lære norsk.', 'Jeg prøver å lære norsk.', 'Infinitiv: å.')])
L.mass('særskriving', 'm', 'Getrenntschreibung (Fehler)', 'Særskriving er en vanlig feil.', 'Getrenntschreibung ist ein häufiger Fehler.')
L.noun('sammensetning', 'm', 'Zusammensetzung, Kompositum', 'sammensetningen', 'sammensetninger', 'sammensetningene', 'Sammensetninger skrives i ett ord.', 'Zusammensetzungen schreibt man in einem Wort.', defSgAlt='sammensetninga')
L.phrase('stor bokstav', 'Großbuchstabe', 'Land skrives med stor bokstav.', 'Länder schreibt man groß.')
L.noun('stavefeil', 'm', 'Rechtschreibfehler', 'stavefeilen', 'stavefeil', 'stavefeilene', 'Teksten har mange stavefeil.', 'Der Text hat viele Rechtschreibfehler.')
L.noun('ordbok', 'm', 'Wörterbuch', 'ordboken', 'ordbøker', 'ordbøkene', 'Slå opp i ordboka.', 'Schlag im Wörterbuch nach.', defSgAlt='ordboka')
L.verb('stave', 'buchstabieren, schreiben', 'staver', 'stavet', 'har stavet', 'Hvordan staver man det?', 'Wie schreibt man das?')
L.verb('slå opp', 'nachschlagen', 'slår opp', 'slo opp', 'har slått opp', 'Jeg slår opp ordet i ordboka.', 'Ich schlage das Wort im Wörterbuch nach.')
L.verb('sjekke', 'prüfen', 'sjekker', 'sjekket', 'har sjekket', 'Sjekk teksten før du sender den.', 'Prüfe den Text, bevor du ihn abschickst.')
L.mass('lammelår', 'n', 'Lammkeule', 'Lammelår er godt med poteter.', 'Lammkeule ist gut mit Kartoffeln.')
L.adj('røykfri', 'rauchfrei', 'røykfritt', 'røykfrie', 'Restauranten er røykfri.', 'Das Restaurant ist rauchfrei.')
L.examples([('Hvordan staver man «kjøkken»?', 'Wie schreibt man «kjøkken»?'),
            ('Bruk Bokmålsordboka på nett hvis du er usikker.', 'Benutze das Online-Bokmål-Wörterbuch, wenn du unsicher bist.'),
            ('Vi drar til Spania i juli.', 'Wir fahren im Juli nach Spanien.'),
            ('Han er dansk, men bor i Norge.', 'Er ist Däne, wohnt aber in Norwegen.'),
            ('Takk for maten! Taket lekker.', 'Danke für das Essen! Das Dach ist undicht.')])
L.reading('Skiltet', [('På en kafé i Oslo hang det et skilt: «Røyk fritt område».', 'In einem Café in Oslo hing ein Schild: «Røyk fritt område».'),
                      ('Gjestene lo, for skiltet sa egentlig at man kunne røyke fritt.', 'Die Gäste lachten, denn das Schild sagte eigentlich, dass man frei rauchen konnte.'),
                      ('Eieren hadde ment «røykfritt område», altså at røyking var forbudt.', 'Der Besitzer hatte «røykfritt område» gemeint, also dass Rauchen verboten war.'),
                      ('Språkrådet har til og med en kampanje mot særskriving med slike eksempler.', 'Der Sprachrat hat sogar eine Kampagne gegen Getrenntschreibung mit solchen Beispielen.'),
                      ('Et annet kjent eksempel er «lamme lår» i stedet for «lammelår» på en restaurantmeny.', 'Ein anderes bekanntes Beispiel ist «lamme lår» statt «lammelår» auf einer Speisekarte.')],
          [('Was sagte das falsch geschriebene Schild?', ['Man darf frei rauchen.', 'Rauchen verboten.', 'Nur draußen rauchen.'], 'Man darf frei rauchen.'),
           ('Was war gemeint?', ['Rauchen verboten', 'Rauchen erlaubt', 'Eine Raucherecke'], 'Rauchen verboten'),
           ('Wer macht eine Kampagne gegen Getrenntschreibung?', ['Der Sprachrat', 'Die Polizei', 'Die Café-Besitzer'], 'Der Sprachrat')])
L.cw('Vi har ___ til middag.', 'Wir haben Lammkeule zum Abendessen.', ['lammelår', 'lamme lår', 'lamme-lår'], 'lammelår', 'B2-rettskriving')
L.cw('Jeg begynner på kurset på ___.', 'Ich beginne den Kurs am Dienstag.', ['tirsdag', 'Tirsdag', 'tirsdagen'], 'tirsdag', 'B2-rettskriving')
L.cw('Jeg snakker ___ og norsk.', 'Ich spreche Deutsch und Norwegisch.', ['tysk', 'Tysk', 'Tysland'], 'tysk', 'B2-rettskriving')
L.cw('Jeg prøver ___ lære norsk.', 'Ich versuche, Norwegisch zu lernen.', ['å', 'og', 'til'], 'å', 'B2-rettskriving')
L.cw('___ for maten!', 'Danke für das Essen!', ['Takk', 'Tak', 'Tack'], 'Takk', 'B2-rettskriving')
L.cw('Restauranten er ___.', 'Das Restaurant ist rauchfrei.', ['røykfri', 'røyk fri', 'røyk-fri'], 'røykfri', 'B2-rettskriving')
L.pick('Welcher Satz ist richtig geschrieben?', ['Vi drar til Spania i juli.', 'Vi drar til spania i Juli.', 'Vi drar til Spania i Juli.'], 'Vi drar til Spania i juli.', rule='B2-rettskriving')
L.pick('Welcher Satz ist richtig geschrieben?', ['Jeg liker å lese og å skrive.', 'Jeg liker og lese å skrive.', 'Jeg liker å lese å skrive.'], 'Jeg liker å lese og å skrive.', rule='B2-rettskriving')
L.fix('Jeg kommer fra Østerrike og snakker Tysk.', 'Jeg kommer fra Østerrike og snakker tysk.', 'spelling', 'Sprachen klein.', 'B2-rettskriving')
L.fix('Vi sees på Fredag.', 'Vi sees på fredag.', 'spelling', 'Wochentage klein.', 'B2-rettskriving')
L.fix('Vi spiste lamme lår.', 'Vi spiste lammelår.', 'spelling', 'Zusammensetzung zusammen.', 'B2-rettskriving')
L.fix('Det er vanskelig og huske alt.', 'Det er vanskelig å huske alt.', 'spelling', 'Infinitiv: å.', 'B2-rettskriving')
L.fix('Tak for hjelpen!', 'Takk for hjelpen!', 'spelling', 'takk = danke, tak = Dach.', 'B2-rettskriving')
L.tno('Wie schreibt man das?', ['Hvordan staver man det?', 'Hvordan skriver man det?'], 'B2-rettskriving')
L.tno('Prüfe den Text, bevor du ihn abschickst.', ['Sjekk teksten før du sender den.', 'Sjekk teksten før du sender den!'], 'B2-rettskriving')
L.tno('Er ist Däne, wohnt aber in Norwegen.', ['Han er dansk, men bor i Norge.', 'Han er danske, men bor i Norge.', 'Han er dansk, men han bor i Norge.'], 'B2-rettskriving')
L.tde('Sammensetninger skrives i ett ord.', ['Zusammensetzungen schreibt man in einem Wort.', 'Zusammensetzungen werden in einem Wort geschrieben.'], 'B2-rettskriving')
L.word_in('Rechtschreibfehler', 'stavefeil', None, 'B2-rettskriving')
L.word_in('nachschlagen', 'slå opp', None, 'B2-rettskriving')
L.word_in('Wörterbuch', 'ordbok', None, 'B2-rettskriving')
L.dict('Jeg begynner på norskkurset på tirsdag i mars.', 'Ich beginne am Dienstag im März mit dem Norwegischkurs.')
L.dict('Det er lett å glemme og vanskelig å huske.', 'Es ist leicht zu vergessen und schwer, sich zu erinnern.')
L.dict('Takk for maten! Lammelåret var nydelig.', 'Danke für das Essen! Die Lammkeule war köstlich.')
L.listen('Was hing in dem Café?', 'På en kafé i Oslo hang det et skilt.', ['Ein Schild', 'Ein Bild', 'Eine Speisekarte'], 'Ein Schild')
L.open('Korrigiere diese Nachricht (sieben Fehler) und schreib sie richtig ab: «Hei! På Lørdag skal vi ha Tysk mat: lamme lår og poteter. Kan du komme klokka sju? Jeg håper og se deg. Min nabo er Svensk og kommer og. Tak for sist!»',
       ['Kleinschreibung', 'Zusammensetzung', 'å / og', 'takk'],
       'Hei! På lørdag skal vi ha tysk mat: lammelår og poteter. Kan du komme klokka sju? Jeg håper å se deg. Min nabo er svensk og kommer også. Takk for sist!',
       ['Alle sieben Fehler: lørdag, tysk, lammelår, å, svensk, også, takk.'])
L.speak('Takk for maten! Lammelåret var nydelig.', 'Danke für das Essen! Die Lammkeule war köstlich.')
L.save()
