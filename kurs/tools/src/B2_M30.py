import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Dialektgruppen ----------------
L = Lesson('B2-M30-L01', 'Øst, vest, nord og Trøndelag: Dialektgruppen',
           ['Die vier großen Dialektgruppen Norwegens kennen', 'Typische Merkmale erkennen (Pronomen, Verneinung, r-Laut)', 'Verstehen, warum Dialekte in Norwegen so wichtig sind'], 'B2-M29-L03')
L.rule('B2-dialektgrupper', 'Die großen Dialektgruppen',
       ['In Norwegen spricht man im Alltag, im Fernsehen und im Parlament Dialekt. Es gibt keine «offizielle» gesprochene Norm; Bokmål und Nynorsk sind Schriftsprachen.',
        'Man unterscheidet meist vier Gruppen: østnorsk (Osten, Oslo), vestnorsk (Westen, Bergen, Stavanger), trøndersk (Trøndelag, Trondheim), nordnorsk (Nordland, Troms, Finnmark).',
        '«ich»: jeg/jæ (Osten) – eg (Westen) – æ (Trøndelag, Norden). «nicht»: ikke (Osten) – ikkje (Westen, Teile des Nordens) – itj (Trøndelag).',
        'r-Laut: Im Süden und Westen (Bergen, Stavanger, Kristiansand) spricht man oft ein Zäpfchen-r (skarre-r), sonst ein gerolltes Zungen-r.',
        'Trøndelag: Endungen fallen oft weg (apokope): «Æ ska kast ballen» statt «Jeg skal kaste ballen».',
        'Østnorsk: das «tjukke l» (ein dunkler, zurückgebogener Laut), z. B. in «sol», «gul».'],
       table=(['Bokmål', 'Øst', 'Vest', 'Trøndelag', 'Nord'], [['jeg', 'jeg / jæ', 'eg', 'æ', 'æ'], ['ikke', 'ikke', 'ikkje', 'itj', 'ikkje / ikke'], ['hva', 'hva', 'kva / ka', 'ka', 'ka'], ['hvem', 'hvem', 'kven / kem', 'kæm', 'kem / kæm'], ['meg', 'meg', 'meg', 'mæ', 'mæ']]),
       ex=[('Eg veit ikkje kva du meiner. (vestnorsk)', 'Ich weiß nicht, was du meinst. (westnorwegisch)'),
           ('Æ har itj tid no. (trøndersk)', 'Ich habe jetzt keine Zeit. (trøndisch)'),
           ('Ka du sa? (nordnorsk)', 'Was hast du gesagt? (nordnorwegisch)')],
       mistakes=[('Dialekt er feil norsk.', 'Dialekt er vanlig og fullt akseptert i Norge.', 'Dialekte sind anerkannt.'), ('Bokmål er det norske talespråket.', 'Bokmål er et skriftspråk.', 'Schriftsprache, keine Sprechnorm.')])
L.noun('dialekt', 'm', 'Dialekt', 'dialekten', 'dialekter', 'dialektene', 'Hvilken dialekt snakker du?', 'Welchen Dialekt sprichst du?')
L.noun('skriftspråk', 'n', 'Schriftsprache', 'skriftspråket', 'skriftspråk', 'skriftspråkene', 'Norge har to skriftspråk.', 'Norwegen hat zwei Schriftsprachen.')
L.noun('talemål', 'n', 'gesprochene Sprache, Mundart', 'talemålet', 'talemål', 'talemålene', 'Talemålet varierer mye.', 'Die gesprochene Sprache variiert stark.')
L.mass('uttale', 'm', 'Aussprache', 'Uttalen er annerledes i Bergen.', 'Die Aussprache ist in Bergen anders.')
L.noun('landsdel', 'm', 'Landesteil', 'landsdelen', 'landsdeler', 'landsdelene', 'Norge har fem landsdeler.', 'Norwegen hat fünf Landesteile.')
L.mass('skarre-r', 'm', 'Zäpfchen-r', 'I Bergen snakker mange med skarre-r.', 'In Bergen sprechen viele mit Zäpfchen-r.')
L.word('eg', 'ich (Dialekt/Nynorsk)', 'pron', 'Eg kjem frå Bergen.', 'Ich komme aus Bergen.')
L.word('æ', 'ich (Trøndelag, Nordnorwegen)', 'pron', 'Æ e fra Tromsø.', 'Ich bin aus Tromsø.')
L.word('ikkje', 'nicht (Westen, Nynorsk)', 'adv', 'Eg veit ikkje.', 'Ich weiß nicht.')
L.verb('variere', 'variieren', 'varierer', 'varierte', 'har variert', 'Dialektene varierer fra dal til dal.', 'Die Dialekte variieren von Tal zu Tal.')
L.adj('akseptert', 'akzeptiert', 'akseptert', 'aksepterte', 'Dialekt er akseptert overalt.', 'Dialekt ist überall akzeptiert.')
L.examples([('I Norge er det vanlig å snakke dialekt både på jobb og på TV.', 'In Norwegen ist es üblich, sowohl bei der Arbeit als auch im Fernsehen Dialekt zu sprechen.'),
            ('Dialektene varierer så mye at selv nordmenn av og til ikke forstår hverandre.', 'Die Dialekte variieren so stark, dass selbst Norweger sich manchmal nicht verstehen.'),
            ('Mange er stolte av dialekten sin.', 'Viele sind stolz auf ihren Dialekt.'),
            ('Ho er frå Voss og snakkar vossamål.', 'Sie ist aus Voss und spricht den Voss-Dialekt.'),
            ('Det finnes ikke én riktig måte å snakke norsk på.', 'Es gibt nicht die eine richtige Art, Norwegisch zu sprechen.')])
L.reading('Dialektlandet', [('Norge er kanskje det landet i Europa der dialekter har høyest status.', 'Norwegen ist vielleicht das Land in Europa, in dem Dialekte den höchsten Status haben.'),
                            ('Statsministre, nyhetsankere og professorer snakker ofte sin egen dialekt offentlig.', 'Ministerpräsidenten, Nachrichtensprecher und Professoren sprechen öffentlich oft ihren eigenen Dialekt.'),
                            ('Det henger sammen med historien: Etter 400 år under Danmark ble dialektene et symbol på norsk identitet.', 'Das hängt mit der Geschichte zusammen: Nach 400 Jahren unter Dänemark wurden die Dialekte ein Symbol norwegischer Identität.'),
                            ('Ivar Aasen samlet på 1800-tallet ord fra bygdedialektene og laget grunnlaget for nynorsk.', 'Ivar Aasen sammelte im 19. Jahrhundert Wörter aus den Dorfdialekten und schuf die Grundlage für Nynorsk.'),
                            ('I dag lærer alle elever begge skriftspråkene, men i talen bruker de dialekten sin.', 'Heute lernen alle Schüler beide Schriftsprachen, aber beim Sprechen benutzen sie ihren Dialekt.')],
          [('Warum sind Dialekte in Norwegen so wichtig?', ['Sie wurden ein Symbol nationaler Identität.', 'Sie sind gesetzlich vorgeschrieben.', 'Weil es keine Schriftsprache gibt.'], 'Sie wurden ein Symbol nationaler Identität.'),
           ('Was tat Ivar Aasen?', ['Er schuf die Grundlage für Nynorsk.', 'Er verbot Dialekte.', 'Er war Ministerpräsident.'], 'Er schuf die Grundlage für Nynorsk.'),
           ('Wer spricht öffentlich Dialekt?', ['Auch Politiker und Nachrichtensprecher', 'Nur Bauern', 'Niemand'], 'Auch Politiker und Nachrichtensprecher')])
L.pick('«Eg veit ikkje.» Aus welcher Region kommt das wahrscheinlich?', ['Westnorwegen', 'Oslo', 'Trøndelag'], 'Westnorwegen', prompt='Dialekt', rule='B2-dialektgrupper')
L.pick('«Æ har itj tid.» Aus welcher Region kommt das?', ['Trøndelag', 'Bergen', 'Oslo'], 'Trøndelag', prompt='Dialekt', rule='B2-dialektgrupper')
L.pick('Was bedeutet «Ka du sa?»', ['Was hast du gesagt?', 'Wer hat das gesagt?', 'Wo bist du?'], 'Was hast du gesagt?', prompt='Bedeutung', rule='B2-dialektgrupper')
L.pick('Wo spricht man typischerweise ein Zäpfchen-r?', ['In Bergen und Stavanger', 'In Tromsø', 'In Trondheim'], 'In Bergen und Stavanger', prompt='Aussprache', rule='B2-dialektgrupper')
L.pick('Was ist Bokmål?', ['Eine Schriftsprache', 'Der Dialekt von Oslo', 'Ein Dialekt aus dem Norden'], 'Eine Schriftsprache', prompt='Begriff', rule='B2-dialektgrupper')
L.cw('Norge har to ___.', 'Norwegen hat zwei Schriftsprachen.', ['skriftspråk', 'skriftspråkene', 'talemål'], 'skriftspråk', 'B2-dialektgrupper')
L.cw('Hvilken ___ snakker du?', 'Welchen Dialekt sprichst du?', ['dialekt', 'dialekter', 'dialektet'], 'dialekt', 'B2-dialektgrupper')
L.cw('Dialektene ___ fra dal til dal.', 'Die Dialekte variieren von Tal zu Tal.', ['varierer', 'varierte', 'variasjon'], 'varierer', 'B2-dialektgrupper')
L.cw('___ er annerledes i Bergen.', 'Die Aussprache ist in Bergen anders.', ['Uttalen', 'Uttale', 'Utsagnet'], 'Uttalen', 'B2-dialektgrupper')
L.fix('Dialekt er dårlig norsk.', 'Dialekt er helt vanlig norsk.', 'meaning', 'Dialekte haben hohen Status.', 'B2-dialektgrupper')
L.fix('Bokmål er dialekten i Oslo.', 'Bokmål er et skriftspråk.', 'meaning', 'Bokmål ist Schriftsprache.', 'B2-dialektgrupper')
L.tde('Eg veit ikkje kva du meiner.', ['Ich weiß nicht, was du meinst.'], 'B2-dialektgrupper')
L.tde('Æ har itj tid no.', ['Ich habe jetzt keine Zeit.'], 'B2-dialektgrupper')
L.tno('Welchen Dialekt sprichst du?', ['Hvilken dialekt snakker du?'], 'B2-dialektgrupper')
L.tno('Viele sind stolz auf ihren Dialekt.', ['Mange er stolte av dialekten sin.'], 'B2-dialektgrupper')
L.tno('Es gibt nicht die eine richtige Art, Norwegisch zu sprechen.', ['Det finnes ikke én riktig måte å snakke norsk på.', 'Det finnes ingen riktig måte å snakke norsk på.'], 'B2-dialektgrupper')
L.word_in('Aussprache', 'uttale', None, 'B2-dialektgrupper')
L.word_in('Schriftsprache', 'skriftspråk', None, 'B2-dialektgrupper')
L.word_in('Landesteil', 'landsdel', None, 'B2-dialektgrupper')
L.listen('Wie lange war Norwegen unter Dänemark?', 'Etter 400 år under Danmark ble dialektene et symbol på norsk identitet.', ['400 Jahre', '100 Jahre', '40 Jahre'], '400 Jahre')
L.listen('Was lernen alle Schüler?', 'I dag lærer alle elever begge skriftspråkene.', ['Beide Schriftsprachen', 'Nur Bokmål', 'Alle Dialekte'], 'Beide Schriftsprachen')
L.dict('I Norge er det vanlig å snakke dialekt på jobb og på TV.', 'In Norwegen ist es üblich, bei der Arbeit und im Fernsehen Dialekt zu sprechen.')
L.dict('Det finnes ikke én riktig måte å snakke norsk på.', 'Es gibt nicht die eine richtige Art, Norwegisch zu sprechen.')
L.open('Vergleiche in 70–90 Wörtern die Rolle von Dialekten in Norwegen mit der in deinem Land. Wo und wann spricht man Dialekt? Welchen Status haben Dialekte?',
       ['dialekt', 'status', 'skriftspråk', 'i motsetning til', 'akseptert'],
       'I Norge snakker folk dialekt overalt, også på TV og i Stortinget. I motsetning til Norge har Tyskland en klar standard for talespråket, som brukes i nyhetene og på skolen. Mange tyskere snakker dialekt hjemme, men i jobbsammenheng bytter de ofte til standardtysk. I noen områder, for eksempel i Bayern, har dialekten høy status, men i andre deler av landet blir dialekt sett på som mindre formelt. I Norge er dialekt derimot fullt akseptert i alle sammenhenger.',
       ['Vergleich.', 'Begriffe korrekt.'])
L.speak('I Norge er dialekt helt vanlig, også på jobb og på TV.', 'In Norwegen ist Dialekt ganz normal, auch bei der Arbeit und im Fernsehen.')
L.save()

# ---------------- L02 Dialektwörter ----------------
L = Lesson('B2-M30-L02', 'Ka, kæm og kordan: Dialektwörter erkennen',
           ['Fragewörter und Pronomen in verschiedenen Dialekten erkennen', 'Typische Unterschiede bei Präsens- und Pluralformen verstehen', 'Dialektale Sätze in Bokmål umschreiben'], 'B2-M30-L01')
L.rule('B2-dialektord', 'Wiedererkennbare Muster in Dialekten',
       ['Fragewörter: Im Westen, in Trøndelag und im Norden beginnen sie oft mit k- statt hv-: hva → kva / ka – hvem → kven / kem / kæm – hvor → kor – hvordan → korleis / kordan / koss – hvorfor → kvifor / korfor / kofor.',
        'Pronomen: vi → me (Stavanger, Teile des Westens) – dere → dokker (Norden, Trøndelag) / dokke – meg/deg → mæ/dæ (Trøndelag, Norden) – hun → ho (weit verbreitet).',
        'Präsens: Viele Dialekte haben andere Endungen: kaste → kaste/kasta/kast – «Eg kjem» (ich komme), «Æ e» (ich bin), «Me e» (wir sind).',
        'Bergen: Bergenserinnen und Bergenser benutzen nur zwei Geschlechter (kein Femininum): «boken», «jenten» statt «boka», «jenta».',
        'Strategie: Lies dialektale Sätze laut; oft erkennst du das Bokmål-Wort am Klang (kor = hvor, kordan = hvordan).'],
       table=(['Bokmål', 'Vest', 'Trøndelag', 'Nord'], [['hvor', 'kor', 'kor', 'kor'], ['hvordan', 'korleis / koss', 'kordan / koss', 'kordan'], ['hvorfor', 'kvifor / korfor', 'kofor', 'korfor'], ['dere', 'de / dokke', 'dokker', 'dokker'], ['hun', 'ho', 'ho', 'ho']]),
       ex=[('Kor bor du? (vest/nord)', 'Wo wohnst du? (West/Nord)'),
           ('Kordan går det med dokker? (nordnorsk)', 'Wie geht es euch? (nordnorwegisch)'),
           ('Kæm e det som ringe? (trøndersk)', 'Wer ist das, der anruft? (trøndisch)')],
       mistakes=[('kor = Chor', 'kor = hvor (wo)', 'Im Dialekt meist ein Fragewort.'), ('dokker = Docker', 'dokker = dere (ihr)', 'Pronomen.')])
L.word('kor', 'wo (Dialekt)', 'adv', 'Kor e du?', 'Wo bist du?')
L.word('ka', 'was (Dialekt)', 'pron', 'Ka skjer?', 'Was geht?')
L.word('kordan', 'wie (Dialekt)', 'adv', 'Kordan har du det?', 'Wie geht es dir?')
L.word('dokker', 'ihr, euch (Dialekt)', 'pron', 'Ska dokker være med?', 'Wollt ihr mitkommen?')
L.word('ho', 'sie (Singular, Dialekt/Nynorsk)', 'pron', 'Ho e fra Bodø.', 'Sie ist aus Bodø.')
L.word('me', 'wir (Westnorwegen)', 'pron', 'Me ska på tur.', 'Wir gehen wandern.')
L.word('korleis', 'wie (Westen, Nynorsk)', 'adv', 'Korleis går det?', 'Wie geht es?')
L.verb('gjenkjenne', 'wiedererkennen', 'gjenkjenner', 'gjenkjente', 'har gjenkjent', 'Jeg gjenkjente dialekten med en gang.', 'Ich erkannte den Dialekt sofort.')
L.verb('omskrive', 'umschreiben', 'omskriver', 'omskrev', 'har omskrevet', 'Omskriv setningen til bokmål.', 'Schreibe den Satz in Bokmål um.')
L.adj('dialektal', 'dialektal, mundartlich', 'dialektalt', 'dialektale', 'Ordet er dialektalt.', 'Das Wort ist mundartlich.')
L.examples([('Ka du driv med? = Hva driver du med?', 'Was machst du?'),
            ('Kor mykje kostar det? = Hvor mye koster det?', 'Wie viel kostet das?'),
            ('Ho kjem i morgon. = Hun kommer i morgen.', 'Sie kommt morgen.'),
            ('Dokker må komme på besøk! = Dere må komme på besøk!', 'Ihr müsst zu Besuch kommen!'),
            ('Æ vet itj. = Jeg vet ikke.', 'Ich weiß nicht.')])
L.dialog('På hytta', 'Zwei Freunde aus verschiedenen Landesteilen treffen sich auf einer Hütte.', ('Siv (Tromsø)', 'Ola (Oslo)'), [
    ('A', 'Hei! Kordan går det med dokker?', 'Hallo! Wie geht es euch?'),
    ('B', 'Bare bra, takk! Hva sa du nå? Dokker?', 'Gut, danke! Was hast du gesagt? Dokker?'),
    ('A', 'Ja, dokker – dere. Æ glømme meg alltid.', 'Ja, dokker – ihr. Ich vergesse das immer.'),
    ('B', 'Ha ha, det er greit. Hvor ligger egentlig hytta di?', 'Haha, schon gut. Wo liegt eigentlich deine Hütte?'),
    ('A', 'Ho ligg på Senja. Ka skal dokker gjør i helga?', 'Sie liegt auf Senja. Was macht ihr am Wochenende?'),
    ('B', 'Vi skal på ski. Bli med, da!', 'Wir gehen Ski fahren. Komm doch mit!')])
L.pick('Was bedeutet «Kor bor du?»', ['Wo wohnst du?', 'Wie heißt du?', 'Wer bist du?'], 'Wo wohnst du?', prompt='Bedeutung', rule='B2-dialektord')
L.pick('Was bedeutet «dokker»?', ['ihr / euch', 'wir', 'sie (Plural)'], 'ihr / euch', prompt='Bedeutung', rule='B2-dialektord')
L.pick('Was bedeutet «Kæm e det?»', ['Wer ist das?', 'Was ist das?', 'Wo ist das?'], 'Wer ist das?', prompt='Bedeutung', rule='B2-dialektord')
L.pick('Was ist an der Bergener Mundart bei den Substantiven besonders?', ['Es gibt kein Femininum: boken, jenten', 'Alle Substantive sind feminin', 'Es gibt keine bestimmte Form'], 'Es gibt kein Femininum: boken, jenten', prompt='Dialekt', rule='B2-dialektord')
L.pick('«Me ska på tur.» Was bedeutet «me» hier?', ['wir', 'mich', 'mir'], 'wir', prompt='Bedeutung', rule='B2-dialektord')
L.tde('Kordan går det med dokker?', ['Wie geht es euch?'], 'B2-dialektord')
L.tde('Ho kjem i morgon.', ['Sie kommt morgen.'], 'B2-dialektord')
L.tde('Kor mykje kostar det?', ['Wie viel kostet das?', 'Was kostet das?'], 'B2-dialektord')
L.mq('Kordan har du det? (in Bokmål)', ['Hvordan har du det?'], 'kordan = hvordan.', prompt='Schreibe in Bokmål', rule='B2-dialektord')
L.mq('Ka skal dokker gjøre? (in Bokmål)', ['Hva skal dere gjøre?'], 'ka = hva, dokker = dere.', prompt='Schreibe in Bokmål', rule='B2-dialektord')
L.mq('Æ vet itj kor ho bor. (in Bokmål)', ['Jeg vet ikke hvor hun bor.'], 'æ = jeg, itj = ikke, kor = hvor, ho = hun.', prompt='Schreibe in Bokmål', rule='B2-dialektord')
L.cw('«Kor» betyr ___.', '«Kor» bedeutet «wo».', ['hvor', 'hva', 'hvem'], 'hvor', 'B2-dialektord')
L.cw('«Kordan» betyr ___.', '«Kordan» bedeutet «wie».', ['hvordan', 'hvorfor', 'hvor'], 'hvordan', 'B2-dialektord')
L.cw('Jeg ___ dialekten med en gang.', 'Ich erkannte den Dialekt sofort.', ['gjenkjente', 'gjenkjenner', 'kjente'], 'gjenkjente', 'B2-dialektord')
L.fix('Kor gammel er dokker? → Hvem gammel er dere?', 'Hvor gammel er dere?', 'word', 'kor = hvor.', 'B2-dialektord')
L.fix('Ho e fra Bodø. → Han er fra Bodø.', 'Hun er fra Bodø.', 'word', 'ho = hun.', 'B2-dialektord')
L.tno('Schreibe den Satz in Bokmål um.', ['Omskriv setningen til bokmål.', 'Skriv om setningen til bokmål.'], 'B2-dialektord')
L.tno('Das Wort ist mundartlich.', ['Ordet er dialektalt.'], 'B2-dialektord')
L.word_in('wiedererkennen', 'gjenkjenne', None, 'B2-dialektord')
L.word_in('umschreiben', 'omskrive', None, 'B2-dialektord')
L.word_in('wo (Dialekt)', 'kor', None, 'B2-dialektord')
L.listen('Wo liegt die Hütte?', 'Hytta ligger på Senja.', ['Auf Senja', 'In Oslo', 'In Bergen'], 'Auf Senja')
L.listen('Was macht Ola am Wochenende?', 'Vi skal på ski i helgen.', ['Ski fahren', 'Arbeiten', 'Fischen'], 'Ski fahren')
L.dict('Hvordan går det med dere?', 'Wie geht es euch?')
L.dict('Jeg gjenkjente dialekten med en gang.', 'Ich erkannte den Dialekt sofort.')
L.message('Eine Freundin aus Tromsø schreibt dir: «Hei! Kordan går det? Ka ska dokker gjør i påska? Æ e hjemme i Tromsø, dokker må komme på besøk!» Schreibe ihr auf Bokmål zurück (40–60 Wörter) und zeige, dass du alles verstanden hast.',
          ['hvordan', 'hva skal vi gjøre', 'påske', 'besøk', 'dere'],
          'Hei Siv! Takk for meldingen, det går fint med oss. I påska har vi ikke planlagt noe spesielt ennå, så det passer kjempegodt å komme til Tromsø! Vi har aldri sett nordlyset, så det hadde vært fantastisk. Hvor lenge er du hjemme? Vi kan kanskje komme fra skjærtorsdag til påskedag. Gi beskjed om det passer for deg! Klem fra oss',
          ['Inhalt verstanden.', 'Antwort auf Bokmål.'], minWords=35)
L.speak('Hvordan går det med dere? Hva skal dere gjøre i påska?', 'Wie geht es euch? Was macht ihr an Ostern?')
L.save()

# ---------------- L03 Strategien ----------------
L = Lesson('B2-M30-L03', 'Kjekk i Bergen, kjekk i Oslo: Dialekte im Alltag',
           ['Strategien anwenden, um Dialektsprecher zu verstehen', 'Wörter kennen, die in verschiedenen Regionen unterschiedlich verwendet werden', 'Höflich nachfragen, ohne den Dialekt zu kritisieren'], 'B2-M30-L02')
L.rule('B2-dialektstrategi', 'Dialekte verstehen: Strategien und regionale Wörter',
       ['Nachfragen ist völlig normal: Unnskyld, kan du si det en gang til? – Hva betyr «…»? – Kan du snakke litt saktere? – Jeg er ikke vant til dialekten din ennå.',
        'Vermeiden: Kan du snakke ordentlig norsk? (wirkt beleidigend – Dialekt IST richtiges Norwegisch).',
        'Regionale Bedeutungsunterschiede: kjekk = nett, angenehm (Westen) / gutaussehend (Osten) – tøs = Mädchen (Trøndelag, Norden; im Osten abwertend!) – gut = Junge (Westen/Norden, Bokmål: gutt).',
        'Weitere: artig = lustig (fast überall), flink = tüchtig, fyrstikk/fyrstikke, «Æ e så gla i dæ» (Ich hab dich so gern, Norden/Trøndelag).',
        'Strategie: Auf Schlüsselwörter achten, Kontext nutzen, nach dem Thema fragen; durch Radio (NRK P1-Distriktsprogramme) und Serien regelmäßig hören.'],
       table=(['Wort', 'Westen/Norden', 'Osten'], [['kjekk', 'nett, angenehm', 'gutaussehend'], ['tøs', 'Mädchen (neutral, Norden/Trøndelag)', 'abwertend'], ['gut', 'Junge', '(gutt)'], ['å kose seg', 'es sich gemütlich machen', 'gleich']]),
       ex=[('Det var en kjekk tur! (vestnorsk)', 'Das war eine schöne Tour! (West)'),
           ('Han er en kjekk fyr. (østnorsk)', 'Er ist ein gutaussehender Typ. (Ost)'),
           ('Unnskyld, jeg er ikke vant til dialekten din ennå. Kan du si det en gang til?', 'Entschuldigung, ich bin an deinen Dialekt noch nicht gewöhnt. Kannst du das noch einmal sagen?')],
       mistakes=[('Kan du snakke ordentlig norsk?', 'Kan du si det litt saktere?', 'Dialekt ist richtiges Norwegisch.'), ('Hun er en tøs. (sagt i Oslo)', 'Hun er en hyggelig jente.', 'tøs kann im Osten abwertend sein.')])
L.adj('kjekk', 'nett, angenehm (W); gutaussehend (O)', 'kjekt', 'kjekke', 'Det var kjekt å se deg!', 'Es war schön, dich zu sehen!')
L.phrase('være vant til', 'gewohnt sein an', 'Jeg er ikke vant til dialekten.', 'Ich bin an den Dialekt nicht gewöhnt.')
L.word('saktere', 'langsamer', 'adv', 'Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.noun('tøs', 'm', 'Mädchen (Norden/Trøndelag); abwertend (Osten)', 'tøsen', 'tøser', 'tøsene', 'Ho e ei flink tøs. (trøndersk)', 'Sie ist ein tüchtiges Mädchen. (trøndisch)', defSgAlt='tøsa')
L.word('gut', 'Junge (Dialekt; Bokmål: gutt)', 'subst', 'Han e ein snill gut. (vest)', 'Er ist ein lieber Junge. (West)')
L.noun('misforståelse', 'm', 'Missverständnis', 'misforståelsen', 'misforståelser', 'misforståelsene', 'Det var bare en misforståelse.', 'Das war nur ein Missverständnis.')
L.verb('venne seg til', 'sich gewöhnen an', 'venner seg til', 'vente seg til', 'har vent seg til', 'Du venner deg fort til dialekten.', 'Du gewöhnst dich schnell an den Dialekt.')
L.verb('misforstå', 'missverstehen', 'misforstår', 'misforstod', 'har misforstått', 'Jeg misforstod hva hun sa.', 'Ich habe missverstanden, was sie sagte.')
L.phrase('en gang til', 'noch einmal', 'Kan du si det en gang til?', 'Kannst du das noch einmal sagen?')
L.phrase('det går seg til', 'das wird schon', 'Det er vanskelig nå, men det går seg til.', 'Es ist jetzt schwer, aber das wird schon.')
L.examples([('Jeg flyttet til Bergen for et år siden, og nå har jeg vent meg til dialekten.', 'Ich bin vor einem Jahr nach Bergen gezogen, und jetzt habe ich mich an den Dialekt gewöhnt.'),
            ('Hva betyr «kjekt» her?', 'Was bedeutet «kjekt» hier?'),
            ('Det var bare en misforståelse – hun mente det som et kompliment.', 'Das war nur ein Missverständnis – sie meinte es als Kompliment.'),
            ('Hør på lokalradio for å bli vant til dialekten.', 'Hör Lokalradio, um dich an den Dialekt zu gewöhnen.'),
            ('Det er vanskelig i begynnelsen, men det går seg til.', 'Am Anfang ist es schwer, aber das wird schon.')])
L.reading('Ny i Trondheim', [('Da Lukas begynte å jobbe i Trondheim, forstod han nesten ingenting i lunsjpausen.', 'Als Lukas anfing, in Trondheim zu arbeiten, verstand er in der Mittagspause fast nichts.'),
                             ('Kollegene sa «itj» i stedet for «ikke» og «æ» i stedet for «jeg», og endelsene forsvant.', 'Die Kollegen sagten «itj» statt «ikke» und «æ» statt «jeg», und die Endungen verschwanden.'),
                             ('En dag sa en kollega at datteren hans var «ei flink tøs», og Lukas ble forskrekket, fordi han hadde lært at «tøs» var et negativt ord.', 'Eines Tages sagte ein Kollege, seine Tochter sei «ei flink tøs», und Lukas erschrak, weil er gelernt hatte, dass «tøs» ein negatives Wort sei.'),
                             ('Kollegaen lo og forklarte at «tøs» bare betyr «jente» i Trøndelag.', 'Der Kollege lachte und erklärte, dass «tøs» in Trøndelag einfach «Mädchen» bedeutet.'),
                             ('I dag, et år senere, har Lukas vent seg til dialekten og sier til og med «itj» selv.', 'Heute, ein Jahr später, hat sich Lukas an den Dialekt gewöhnt und sagt sogar selbst «itj».')],
          [('Warum erschrak Lukas?', ['Er hielt «tøs» für ein negatives Wort.', 'Der Kollege war wütend.', 'Er hatte seine Tochter vergessen.'], 'Er hielt «tøs» für ein negatives Wort.'),
           ('Was bedeutet «tøs» in Trøndelag?', ['Mädchen', 'Frau', 'Tochter (abwertend)'], 'Mädchen'),
           ('Wie ist es heute für Lukas?', ['Er hat sich an den Dialekt gewöhnt.', 'Er versteht immer noch nichts.', 'Er ist weggezogen.'], 'Er hat sich an den Dialekt gewöhnt.')])
L.cw('Kan du si det en gang ___?', 'Kannst du das noch einmal sagen?', ['til', 'mer', 'igjen til'], 'til', 'B2-dialektstrategi')
L.cw('Jeg er ikke ___ til dialekten din ennå.', 'Ich bin an deinen Dialekt noch nicht gewöhnt.', ['vant', 'vent', 'vane'], 'vant', 'B2-dialektstrategi')
L.cw('Du ___ deg fort til dialekten.', 'Du gewöhnst dich schnell an den Dialekt.', ['venner', 'vant', 'vender'], 'venner', 'B2-dialektstrategi')
L.cw('Kan du snakke litt ___?', 'Kannst du etwas langsamer sprechen?', ['saktere', 'sakte', 'saktest'], 'saktere', 'B2-dialektstrategi')
L.cw('Det var bare en ___.', 'Das war nur ein Missverständnis.', ['misforståelse', 'misforstått', 'forståelse'], 'misforståelse', 'B2-dialektstrategi')
L.cw('Det er vanskelig nå, men det går seg ___.', 'Es ist jetzt schwer, aber das wird schon.', ['til', 'på', 'ut'], 'til', 'B2-dialektstrategi')
L.pick('Eine Bergenserin sagt: «Det var en kjekk kveld!» Was meint sie?', ['Es war ein schöner Abend.', 'Es war ein gutaussehender Abend.', 'Es war ein kalter Abend.'], 'Es war ein schöner Abend.', prompt='Bedeutung', rule='B2-dialektstrategi')
L.pick('Wie fragst du höflich nach, wenn du einen Dialekt nicht verstehst?', ['Unnskyld, kan du si det en gang til?', 'Kan du snakke ordentlig norsk?', 'Hva er feil med deg?'], 'Unnskyld, kan du si det en gang til?', prompt='Höflichkeit', rule='B2-dialektstrategi')
L.fix('Kan du snakke ordentlig norsk?', 'Kan du snakke litt saktere?', 'style', 'Nicht den Dialekt kritisieren.', 'B2-dialektstrategi')
L.fix('Jeg er ikke vant med dialekten.', 'Jeg er ikke vant til dialekten.', 'preposition', 'vant til.', 'B2-dialektstrategi')
L.fix('Jeg har vant meg til dialekten.', 'Jeg har vent meg til dialekten.', 'form', 'venne seg – har vent seg.', 'B2-dialektstrategi')
L.tno('Kannst du das noch einmal sagen?', ['Kan du si det en gang til?'], 'B2-dialektstrategi')
L.tno('Ich habe missverstanden, was sie sagte.', ['Jeg misforstod hva hun sa.', 'Jeg misforsto hva hun sa.'], 'B2-dialektstrategi')
L.tno('Es war schön, dich zu sehen!', ['Det var kjekt å se deg!', 'Det var hyggelig å se deg!', 'Det var fint å se deg!'], 'B2-dialektstrategi')
L.tde('Hør på lokalradio for å bli vant til dialekten.', ['Hör Lokalradio, um dich an den Dialekt zu gewöhnen.'], 'B2-dialektstrategi')
L.word_in('Missverständnis', 'misforståelse', None, 'B2-dialektstrategi')
L.word_in('missverstehen', 'misforstå', None, 'B2-dialektstrategi')
L.word_in('sich gewöhnen an', 'venne seg til', None, 'B2-dialektstrategi')
L.cont('Æ trur itj det bli regn i dag.', 'Ich glaube nicht, dass es heute regnet.', ['Unnskyld, kan du si det en gang til? Jeg er ikke vant til dialekten ennå.', 'Snakk norsk!', 'Hva er feil med deg?'], 'Unnskyld, kan du si det en gang til? Jeg er ikke vant til dialekten ennå.', rule='B2-dialektstrategi')
L.listen('Was verstand Lukas am Anfang?', 'Da Lukas begynte å jobbe i Trondheim, forstod han nesten ingenting.', ['Fast nichts', 'Alles', 'Die Hälfte'], 'Fast nichts')
L.listen('Was sagt Lukas heute selbst?', 'I dag sier Lukas til og med itj selv.', ['«itj»', '«eg»', '«kva»'], '«itj»')
L.dict('Unnskyld, kan du snakke litt saktere?', 'Entschuldigung, kannst du etwas langsamer sprechen?')
L.dict('Det er vanskelig i begynnelsen, men det går seg til.', 'Am Anfang ist es schwer, aber das wird schon.')
L.retell('Erzähle in 60–80 Wörtern von einem sprachlichen Missverständnis, das du (oder jemand, den du kennst) erlebt hast – mit Dialekt, einer Fremdsprache oder einem Wort mit doppelter Bedeutung.',
         ['misforståelse', 'misforstå', 'vant til', 'det viste seg at', 'betyr'],
         'Da jeg var ny i Bergen, sa en kollega at det hadde vært en «kjekk» fest. Jeg trodde hun mente at alle gjestene var pene, og spurte hvem hun hadde snakket med. Hun så rart på meg. Det viste seg at «kjekk» i Bergen bare betyr «hyggelig». Vi lo lenge av misforståelsen. Nå er jeg vant til dialekten, og jeg sier selv at det var kjekt å møte deg.',
         ['Klare Erzählung.', 'Missverständnis erklärt.'],
         text=['Da Lukas begynte å jobbe i Trondheim, forstod han nesten ingenting i lunsjpausen.', 'En dag sa en kollega at datteren hans var «ei flink tøs».', 'Kollegaen lo og forklarte at «tøs» bare betyr «jente» i Trøndelag.'])
L.speak('Unnskyld, jeg er ikke vant til dialekten din ennå. Kan du si det en gang til?', 'Entschuldigung, ich bin an deinen Dialekt noch nicht gewöhnt. Kannst du das noch einmal sagen?')
L.save()
