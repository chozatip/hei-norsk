import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Gefühle präzise ----------------
L = Lesson('B2-M24-L01', 'Flau, lettet, oppgitt: Gefühle präzise benennen',
           ['Gefühle nuanciert benennen', 'Gefühlsadjektive mit der richtigen Präposition verwenden (skuffet over, sjalu på, lei av …)', 'Über eigene Gefühle in einer Situation erzählen'], 'B2-M23-L03')
L.rule('B2-folelse-prep', 'Gefühlsadjektive und ihre Präpositionen',
       ['Viele Gefühlsadjektive haben eine feste Präposition: skuffet over (enttäuscht über/von) – stolt av (stolz auf) – redd for (Angst vor) – sjalu på (eifersüchtig auf) – misunnelig på (neidisch auf) – lei av (satt, überdrüssig) – flau over (verlegen über) – sint på (wütend auf) – glad i (lieb haben) – fornøyd med (zufrieden mit) – bekymret for (besorgt um).',
        'Nuancen: flau (peinlich berührt) ↔ skamfull (beschämt, stärker) – sjalu (Angst, jemanden zu verlieren) ↔ misunnelig (etwas haben wollen, das ein anderer hat) – lettet (erleichtert) – oppgitt (resigniert, genervt) – rørt (gerührt) – utmattet (erschöpft).',
        'Mit Verb: bli + Adjektiv: Jeg ble skuffet. (Ich war enttäuscht – Reaktion) – Jeg følte meg flau. (Ich fühlte mich verlegen.)',
        '«Lei» hat zwei Bedeutungen: lei av = satt / überdrüssig. lei meg = traurig (Jeg er lei meg. = Es tut mir leid / Ich bin traurig.)'],
       table=(['Adjektiv', 'Präposition', 'Deutsch'], [['skuffet', 'over', 'enttäuscht über'], ['stolt', 'av', 'stolz auf'], ['sjalu', 'på', 'eifersüchtig auf'], ['misunnelig', 'på', 'neidisch auf'], ['lei', 'av', 'satt'], ['flau', 'over', 'verlegen über'], ['bekymret', 'for', 'besorgt um']]),
       ex=[('Jeg er så stolt av deg!', 'Ich bin so stolz auf dich!'),
           ('Hun ble skuffet over resultatet.', 'Sie war enttäuscht über das Ergebnis.'),
           ('Han er sjalu på kjærestens beste venn.', 'Er ist eifersüchtig auf den besten Freund seiner Freundin.')],
       mistakes=[('Jeg er stolt på deg.', 'Jeg er stolt av deg.', 'stolt av.'), ('Hun er misunnelig over bilen min.', 'Hun er misunnelig på bilen min.', 'misunnelig på.')])
L.adj('skuffet', 'enttäuscht', 'skuffet', 'skuffede', 'Jeg er skuffet over deg.', 'Ich bin enttäuscht von dir.')
L.adj('lettet', 'erleichtert', 'lettet', 'lettede', 'Vi ble lettet da vi hørte nyheten.', 'Wir waren erleichtert, als wir die Nachricht hörten.')
L.adj('sjalu', 'eifersüchtig', 'sjalu', 'sjalu', 'Han blir lett sjalu.', 'Er wird leicht eifersüchtig.')
L.adj('misunnelig', 'neidisch', 'misunnelig', 'misunnelige', 'Jeg er litt misunnelig på deg.', 'Ich bin ein bisschen neidisch auf dich.')
L.adj('flau', 'verlegen, peinlich berührt', 'flaut', 'flaue', 'Jeg ble så flau!', 'Das war mir so peinlich!')
L.adj('oppgitt', 'resigniert, genervt', 'oppgitt', 'oppgitte', 'Læreren var helt oppgitt.', 'Der Lehrer war völlig resigniert.')
L.adj('rørt', 'gerührt', 'rørt', 'rørte', 'Hun ble rørt til tårer.', 'Sie war zu Tränen gerührt.')
L.adj('stolt', 'stolz', 'stolt', 'stolte', 'Foreldrene er stolte av henne.', 'Die Eltern sind stolz auf sie.')
L.adj('bekymret', 'besorgt', 'bekymret', 'bekymrede', 'Vi er bekymret for ham.', 'Wir machen uns Sorgen um ihn.')
L.adj('utmattet', 'erschöpft', 'utmattet', 'utmattede', 'Etter turen var jeg helt utmattet.', 'Nach der Tour war ich völlig erschöpft.')
L.examples([('Jeg ble så flau da jeg kalte sjefen «mamma».', 'Es war mir so peinlich, als ich die Chefin «Mama» nannte.'),
            ('Hun er lei av å vente.', 'Sie hat es satt zu warten.'),
            ('Jeg er lei meg for at jeg glemte bursdagen din.', 'Es tut mir leid, dass ich deinen Geburtstag vergessen habe.'),
            ('Vi var lettet da operasjonen gikk bra.', 'Wir waren erleichtert, als die Operation gut verlief.'),
            ('Det er naturlig å bli misunnelig av og til.', 'Es ist natürlich, ab und zu neidisch zu werden.')])
L.reading('En dag med mange følelser', [('Om morgenen var Sara bekymret for jobbintervjuet sitt.', 'Am Morgen machte sich Sara Sorgen wegen ihres Vorstellungsgesprächs.'),
                                         ('På bussen ble hun flau fordi hun sølte kaffe på en fremmed.', 'Im Bus war es ihr peinlich, weil sie Kaffee auf einen Fremden verschüttete.'),
                                         ('Intervjuet gikk bedre enn ventet, og hun var lettet da hun gikk ut.', 'Das Gespräch lief besser als erwartet, und sie war erleichtert, als sie hinausging.'),
                                         ('Om kvelden fikk hun vite at en kollega hadde fått jobben, og hun ble skuffet – og litt misunnelig.', 'Am Abend erfuhr sie, dass eine Kollegin den Job bekommen hatte, und sie war enttäuscht – und etwas neidisch.'),
                                         ('Men da datteren ga henne en tegning og sa «Du er verdens beste mamma», ble hun rørt.', 'Aber als ihre Tochter ihr eine Zeichnung gab und sagte «Du bist die beste Mama der Welt», war sie gerührt.')],
          [('Warum war es Sara im Bus peinlich?', ['Sie verschüttete Kaffee auf einen Fremden.', 'Sie verpasste die Haltestelle.', 'Sie hatte kein Ticket.'], 'Sie verschüttete Kaffee auf einen Fremden.'),
           ('Wie fühlte sie sich nach dem Gespräch?', ['Erleichtert', 'Enttäuscht', 'Wütend'], 'Erleichtert'),
           ('Was machte sie am Ende gerührt?', ['Die Zeichnung ihrer Tochter', 'Die Jobzusage', 'Ein Anruf der Chefin'], 'Die Zeichnung ihrer Tochter')])
L.prep('Jeg er så stolt ___ deg!', 'Ich bin so stolz auf dich!', ['av', 'på', 'over'], 'av', 'B2-folelse-prep')
L.prep('Hun ble skuffet ___ resultatet.', 'Sie war enttäuscht über das Ergebnis.', ['over', 'av', 'på'], 'over', 'B2-folelse-prep')
L.prep('Han er sjalu ___ broren sin.', 'Er ist eifersüchtig auf seinen Bruder.', ['på', 'av', 'over'], 'på', 'B2-folelse-prep')
L.prep('Hun er lei ___ å vente.', 'Sie hat es satt zu warten.', ['av', 'på', 'for'], 'av', 'B2-folelse-prep')
L.prep('Vi er bekymret ___ ham.', 'Wir machen uns Sorgen um ihn.', ['for', 'om', 'over'], 'for', 'B2-folelse-prep')
L.prep('Jeg er litt misunnelig ___ deg.', 'Ich bin ein bisschen neidisch auf dich.', ['på', 'av', 'over'], 'på', 'B2-folelse-prep')
L.pick('Dein Freund hat ein neues Auto, das du auch gerne hättest. Du bist …', ['misunnelig', 'sjalu', 'flau'], 'misunnelig', prompt='Nuance', rule='B2-folelse-prep')
L.pick('Was bedeutet «Jeg er lei meg»?', ['Es tut mir leid / Ich bin traurig.', 'Ich habe es satt.', 'Ich bin müde.'], 'Es tut mir leid / Ich bin traurig.', prompt='Bedeutung', rule='B2-folelse-prep')
L.fix('Jeg er stolt på datteren min.', 'Jeg er stolt av datteren min.', 'preposition', 'stolt av.', 'B2-folelse-prep')
L.fix('Han er misunnelig over den nye jobben hennes.', 'Han er misunnelig på den nye jobben hennes.', 'preposition', 'misunnelig på.', 'B2-folelse-prep')
L.fix('Hun er sjalu på naboens nye bil.', 'Hun er misunnelig på naboens nye bil.', 'word', 'Etwas haben wollen = misunnelig.', 'B2-folelse-prep')
L.tno('Es tut mir leid, dass ich deinen Geburtstag vergessen habe.', ['Jeg er lei meg for at jeg glemte bursdagen din.', 'Beklager at jeg glemte bursdagen din.'], 'B2-folelse-prep')
L.tno('Die Eltern sind stolz auf sie.', ['Foreldrene er stolte av henne.'], 'B2-folelse-prep')
L.tno('Das war mir so peinlich!', ['Jeg ble så flau!', 'Jeg var så flau!'], 'B2-folelse-prep')
L.tde('Vi var lettet da operasjonen gikk bra.', ['Wir waren erleichtert, als die Operation gut verlief.', 'Wir waren erleichtert, als die Operation gut ging.'], 'B2-folelse-prep')
L.word_in('erleichtert', 'lettet', None, 'B2-folelse-prep')
L.word_in('gerührt', 'rørt', None, 'B2-folelse-prep')
L.word_in('erschöpft', 'utmattet', None, 'B2-folelse-prep')
L.listen('Wie fühlte sich Sara am Morgen?', 'Om morgenen var Sara bekymret for jobbintervjuet sitt.', ['Besorgt', 'Erleichtert', 'Gerührt'], 'Besorgt')
L.listen('Was hat sie am Abend erfahren?', 'Hun fikk vite at en kollega hadde fått jobben.', ['Eine Kollegin bekam den Job.', 'Sie bekam den Job.', 'Der Job wurde gestrichen.'], 'Eine Kollegin bekam den Job.')
L.dict('Hun ble skuffet over resultatet.', 'Sie war enttäuscht über das Ergebnis.')
L.dict('Det er naturlig å bli misunnelig av og til.', 'Es ist natürlich, ab und zu neidisch zu werden.')
L.retell('Erzähle von einem Tag oder Erlebnis, an dem du verschiedene Gefühle hattest (80–100 Wörter). Verwende mindestens fünf Gefühlsadjektive mit Präposition.',
         ['bekymret for', 'flau over', 'lettet', 'skuffet over', 'stolt av'],
         'Da jeg skulle ta førerprøven, var jeg veldig bekymret for den praktiske delen. Allerede i første rundkjøring tok jeg feil fil, og jeg ble skikkelig flau over det. Sensoren sa ingenting, og resten av turen gikk bra. Da han sa at jeg hadde bestått, ble jeg utrolig lettet. Kameraten min, som tok prøven samme dag, strøk. Han var skuffet over seg selv og litt misunnelig på meg, tror jeg. Men om kvelden ringte mamma og sa at hun var stolt av meg. Da ble jeg faktisk litt rørt.',
         ['Mindestens fünf Gefühle.', 'Präpositionen korrekt.'])
L.speak('Jeg er så stolt av deg, og jeg er lettet over at alt gikk bra.', 'Ich bin so stolz auf dich, und ich bin erleichtert, dass alles gut gegangen ist.')
L.save()

# ---------------- L02 Psychische Gesundheit ----------------
L = Lesson('B2-M24-L02', 'Psykisk helse: Einfühlsam sprechen',
           ['Über psychische Gesundheit respektvoll sprechen', 'Unterstützung anbieten und Grenzen respektieren', 'Wichtige Hilfsangebote in Norwegen kennen'], 'B2-M24-L01')
L.rule('B2-stotte', 'Einfühlsam sprechen und Unterstützung anbieten',
       ['Neutral und respektvoll beschreiben: å slite med (zu kämpfen haben mit) – å ha det tungt (es schwer haben) – å gå gjennom en tung periode – å være utbrent (ausgebrannt) – angst (Angststörung), depresjon.',
        'Nachfragen: Hvordan har du det egentlig? (Wie geht es dir wirklich?) – Vil du snakke om det? – Jeg har lagt merke til at du virker sliten. (Ich habe bemerkt, dass …)',
        'Unterstützen: Jeg er her for deg. – Du er ikke alene. – Det er helt forståelig at du føler det sånn. – Er det noe jeg kan gjøre? – Har du tenkt på å snakke med noen? (fastlegen, en psykolog)',
        'Vermeiden: Ratschläge, die das Gefühl kleinreden: «Bare tenk positivt!», «Det går over.», «Andre har det verre.»',
        'Hilfe in Norwegen: fastlegen (erste Anlaufstelle), Mental Helse Hjelpetelefonen (116 123), Kirkens SOS. In akuten Notfällen: 113.'],
       table=(['Statt …', 'Besser …'], [['Bare tenk positivt!', 'Det er forståelig at du føler det sånn.'], ['Andre har det verre.', 'Det høres virkelig tungt ut.'], ['Du må ta deg sammen.', 'Er det noe jeg kan gjøre?'], ['Det går over.', 'Har du tenkt på å snakke med fastlegen?']]),
       ex=[('Jeg har lagt merke til at du virker sliten i det siste. Hvordan har du det egentlig?', 'Mir ist aufgefallen, dass du in letzter Zeit müde wirkst. Wie geht es dir wirklich?'),
           ('Han har slitt med angst i flere år.', 'Er hat seit mehreren Jahren mit Angst zu kämpfen.'),
           ('Det er ingen skam å søke hjelp.', 'Es ist keine Schande, Hilfe zu suchen.')],
       mistakes=[('Hun sliter av depresjon.', 'Hun sliter med depresjon.', 'slite med.'), ('Bare ta deg sammen!', 'Er det noe jeg kan gjøre?', 'Nicht kleinreden.')])
L.mass('psykisk helse', 'm', 'psychische Gesundheit', 'Psykisk helse er like viktig som fysisk helse.', 'Psychische Gesundheit ist genauso wichtig wie körperliche.')
L.mass('angst', 'm', 'Angst, Angststörung', 'Mange unge sliter med angst.', 'Viele junge Menschen haben mit Angst zu kämpfen.')
L.mass('depresjon', 'm', 'Depression', 'Depresjon kan behandles.', 'Depression kann behandelt werden.')
L.noun('psykolog', 'm', 'Psychologe, Psychologin', 'psykologen', 'psykologer', 'psykologene', 'Hun går til psykolog en gang i uka.', 'Sie geht einmal pro Woche zur Psychologin.')
L.noun('periode', 'm', 'Phase, Zeitraum', 'perioden', 'perioder', 'periodene', 'Jeg går gjennom en tung periode.', 'Ich mache gerade eine schwere Zeit durch.')
L.adj('utbrent', 'ausgebrannt', 'utbrent', 'utbrente', 'Etter tre år uten ferie var han utbrent.', 'Nach drei Jahren ohne Urlaub war er ausgebrannt.')
L.adj('forståelig', 'verständlich', 'forståelig', 'forståelige', 'Det er helt forståelig.', 'Das ist völlig verständlich.')
L.verb('slite', 'kämpfen, sich abmühen', 'sliter', 'slet', 'har slitt', 'Han sliter med søvnen.', 'Er hat Schlafprobleme.')
L.verb('søke', 'suchen, beantragen', 'søker', 'søkte', 'har søkt', 'Det er lurt å søke hjelp tidlig.', 'Es ist klug, früh Hilfe zu suchen.')
L.phrase('ha det tungt', 'es schwer haben', 'Hun har det tungt etter skilsmissen.', 'Sie hat es nach der Scheidung schwer.')
L.phrase('legge merke til', 'bemerken', 'Jeg har lagt merke til at du er stille.', 'Mir ist aufgefallen, dass du still bist.')
L.examples([('Du er ikke alene om å ha det sånn.', 'Du bist nicht allein damit, dass es dir so geht.'),
            ('Fastlegen kan henvise deg til en psykolog.', 'Der Hausarzt kann dich an einen Psychologen überweisen.'),
            ('Hun ble sykmeldt fordi hun var utbrent.', 'Sie wurde krankgeschrieben, weil sie ausgebrannt war.'),
            ('Det høres virkelig tungt ut.', 'Das klingt wirklich schwer.'),
            ('Du trenger ikke å fortelle noe før du er klar.', 'Du musst nichts erzählen, bevor du bereit bist.')])
L.dialog('En prat i pausen', 'Eine Kollegin spricht einen Kollegen an, der verändert wirkt.', ('Lene', 'Tor'), [
    ('A', 'Tor, jeg har lagt merke til at du virker sliten i det siste. Hvordan har du det egentlig?', 'Tor, mir ist aufgefallen, dass du in letzter Zeit müde wirkst. Wie geht es dir wirklich?'),
    ('B', 'Ærlig talt ikke så bra. Jeg sover dårlig, og alt føles tungt.', 'Ehrlich gesagt nicht so gut. Ich schlafe schlecht, und alles fühlt sich schwer an.'),
    ('A', 'Det høres virkelig tungt ut. Vil du snakke om det?', 'Das klingt wirklich schwer. Möchtest du darüber reden?'),
    ('B', 'Kanskje en annen gang. Jeg vet ikke helt hvor jeg skal begynne.', 'Vielleicht ein anderes Mal. Ich weiß nicht so richtig, wo ich anfangen soll.'),
    ('A', 'Det er helt greit. Jeg er her hvis du trenger det. Har du tenkt på å snakke med fastlegen?', 'Das ist völlig in Ordnung. Ich bin da, wenn du es brauchst. Hast du daran gedacht, mit deinem Hausarzt zu sprechen?'),
    ('B', 'Nei, men kanskje jeg burde. Takk for at du spør.', 'Nein, aber vielleicht sollte ich das. Danke, dass du fragst.')])
L.prep('Hun sliter ___ søvnen.', 'Sie hat Schlafprobleme.', ['med', 'av', 'på'], 'med', 'B2-stotte')
L.cw('Jeg går gjennom en tung ___.', 'Ich mache gerade eine schwere Zeit durch.', ['periode', 'perioden', 'tid'], 'periode', 'B2-stotte')
L.cw('Det er helt ___ at du føler det sånn.', 'Es ist völlig verständlich, dass du so fühlst.', ['forståelig', 'forstått', 'forstående'], 'forståelig', 'B2-stotte')
L.cw('Jeg har lagt ___ til at du er stille.', 'Mir ist aufgefallen, dass du still bist.', ['merke', 'merket', 'merk'], 'merke', 'B2-stotte')
L.cw('Det er ingen skam å ___ hjelp.', 'Es ist keine Schande, Hilfe zu suchen.', ['søke', 'søker', 'sjekke'], 'søke', 'B2-stotte')
L.cw('Etter tre år uten ferie var han ___.', 'Nach drei Jahren ohne Urlaub war er ausgebrannt.', ['utbrent', 'utbrant', 'brent ut'], 'utbrent', 'B2-stotte')
L.pick('Ein Freund erzählt, dass es ihm schlecht geht. Welche Reaktion ist am besten?', ['Det høres virkelig tungt ut. Vil du snakke om det?', 'Bare tenk positivt!', 'Andre har det mye verre.'], 'Det høres virkelig tungt ut. Vil du snakke om det?', prompt='Reaktion', rule='B2-stotte')
L.pick('Wer ist in Norwegen die erste Anlaufstelle bei psychischen Problemen?', ['fastlegen', 'politiet', 'NAV'], 'fastlegen', prompt='Landeskunde', rule='B2-stotte')
L.fix('Han sliter av angst.', 'Han sliter med angst.', 'preposition', 'slite med.', 'B2-stotte')
L.fix('Jeg har lagt merke at du er trist.', 'Jeg har lagt merke til at du er trist.', 'missing', 'legge merke til.', 'B2-stotte')
L.fix('Bare ta deg sammen, det går over.', 'Det høres tungt ut. Er det noe jeg kan gjøre?', 'style', 'Nicht kleinreden, Unterstützung anbieten.', 'B2-stotte')
L.tno('Du bist nicht allein.', ['Du er ikke alene.'], 'B2-stotte')
L.tno('Ist es etwas, was ich tun kann?', ['Er det noe jeg kan gjøre?'], 'B2-stotte')
L.tno('Depression kann behandelt werden.', ['Depresjon kan behandles.', 'Depresjon kan bli behandlet.'], 'B2-stotte')
L.tde('Fastlegen kan henvise deg til en psykolog.', ['Der Hausarzt kann dich an einen Psychologen überweisen.', 'Die Hausärztin kann dich an eine Psychologin überweisen.'], 'B2-stotte')
L.word_in('ausgebrannt', 'utbrent', None, 'B2-stotte')
L.word_in('verständlich', 'forståelig', None, 'B2-stotte')
L.word_in('Phase, Zeitraum', 'periode', None, 'B2-stotte')
L.cont('Jeg orker ingenting for tiden.', 'Ich schaffe zurzeit gar nichts.', ['Det høres tungt ut. Har du lyst til å fortelle mer?', 'Ta deg sammen!', 'Jeg orker heller ikke å høre på det.'], 'Det høres tungt ut. Har du lyst til å fortelle mer?', rule='B2-stotte')
L.listen('Was sind Tors Probleme?', 'Jeg sover dårlig, og alt føles tungt.', ['Er schläft schlecht, und alles fühlt sich schwer an.', 'Er hat zu viel Arbeit.', 'Er ist krank.'], 'Er schläft schlecht, und alles fühlt sich schwer an.')
L.listen('Was schlägt Lene vor?', 'Har du tenkt på å snakke med fastlegen?', ['Mit dem Hausarzt zu sprechen', 'Urlaub zu machen', 'Den Job zu kündigen'], 'Mit dem Hausarzt zu sprechen')
L.dict('Det er ingen skam å søke hjelp.', 'Es ist keine Schande, Hilfe zu suchen.')
L.dict('Du trenger ikke å fortelle noe før du er klar.', 'Du musst nichts erzählen, bevor du bereit bist.')
L.message('Eine Freundin schreibt dir: «Jeg orker ikke noe for tiden. Alt er bare tungt.» Antworte einfühlsam (50–70 Wörter).',
          ['det høres tungt ut', 'jeg er her for deg', 'du er ikke alene', 'fastlegen', 'vil du'],
          'Kjære Ida, takk for at du forteller meg dette. Det høres virkelig tungt ut, og det er helt forståelig at du er sliten. Du er ikke alene, og jeg er her for deg. Vil du at jeg kommer innom i kveld? Vi trenger ikke å snakke om noe hvis du ikke vil. Har du tenkt på å snakke med fastlegen din? Jeg kan gjerne bli med hvis du vil. Klem fra Marte',
          ['Einfühlsam.', 'Kein Kleinreden.', 'Konkretes Angebot.'], minWords=45)
L.speak('Det høres virkelig tungt ut. Jeg er her for deg.', 'Das klingt wirklich schwer. Ich bin für dich da.')
L.save()

# ---------------- L03 Konflikte ----------------
L = Lesson('B2-M24-L03', 'Jeg opplever at …: Konflikte konstruktiv lösen',
           ['Ich-Botschaften statt Vorwürfe formulieren', 'Verallgemeinerungen wie «alltid» und «aldri» vermeiden', 'Ein schwieriges Gespräch in einer Beziehung oder WG führen'], 'B2-M24-L02')
L.rule('B2-jeg-budskap', 'Ich-Botschaften und konstruktive Kritik',
       ['Du-Botschaft (Vorwurf): Du rydder aldri! – Du hører aldri på meg! → Das führt oft zu Verteidigung.',
        'Ich-Botschaft: Jeg blir frustrert når oppvasken står i flere dager. – Jeg opplever at jeg gjør mest husarbeid. – Jeg trenger at vi deler mer likt.',
        'Formel: Når … (Situation), blir jeg … (Gefühl), fordi … (Bedürfnis). Kunne vi …? (Wunsch)',
        'Verallgemeinerungen vermeiden: alltid / aldri → ofte / sjelden / de siste ukene. «Du kommer alltid for sent» → «De siste tre gangene har du kommet sent.»',
        'Deeskalieren: Jeg forstår at du ser det annerledes. – Det var ikke meningen å såre deg. (Ich wollte dich nicht verletzen.) – Kan vi finne en løsning sammen? – La oss ta en pause og snakke om det senere.'],
       table=(['Du-Botschaft', 'Ich-Botschaft'], [['Du hører aldri etter!', 'Jeg føler at jeg ikke blir hørt.'], ['Du er så rotete!', 'Jeg blir stresset når det er rotete.'], ['Du kommer alltid for sent!', 'Jeg blir irritert når jeg må vente.'], ['Du bryr deg ikke!', 'Jeg trenger litt mer oppmerksomhet.']]),
       ex=[('Når du ikke svarer på meldinger, blir jeg bekymret.', 'Wenn du nicht auf Nachrichten antwortest, mache ich mir Sorgen.'),
           ('Jeg opplever at vi snakker mindre sammen enn før.', 'Ich habe das Gefühl, dass wir weniger miteinander reden als früher.'),
           ('Det var ikke meningen å såre deg.', 'Ich wollte dich nicht verletzen.')],
       mistakes=[('Du gjør alltid alt feil!', 'Jeg blir frustrert når det skjer flere ganger.', 'Keine Verallgemeinerung.'), ('Det var ikke meningen å sårt deg.', 'Det var ikke meningen å såre deg.', 'å + Infinitiv.')])
L.noun('konflikt', 'm', 'Konflikt', 'konflikten', 'konflikter', 'konfliktene', 'Vi må løse konflikten.', 'Wir müssen den Konflikt lösen.')
L.noun('løsning', 'm', 'Lösung', 'løsningen', 'løsninger', 'løsningene', 'Kan vi finne en løsning sammen?', 'Können wir zusammen eine Lösung finden?', defSgAlt='løsninga')
L.noun('behov', 'n', 'Bedürfnis, Bedarf', 'behovet', 'behov', 'behovene', 'Vi har ulike behov.', 'Wir haben unterschiedliche Bedürfnisse.')
L.noun('kompromiss', 'n', 'Kompromiss', 'kompromisset', 'kompromisser', 'kompromissene', 'Vi inngikk et kompromiss.', 'Wir schlossen einen Kompromiss.')
L.noun('bebreidelse', 'm', 'Vorwurf', 'bebreidelsen', 'bebreidelser', 'bebreidelsene', 'Det hørtes ut som en bebreidelse.', 'Das klang wie ein Vorwurf.')
L.verb('såre', 'verletzen, kränken', 'sårer', 'såret', 'har såret', 'Ordene hans såret meg.', 'Seine Worte haben mich verletzt.')
L.verb('oppleve', 'erleben, empfinden', 'opplever', 'opplevde', 'har opplevd', 'Jeg opplever det annerledes.', 'Ich empfinde das anders.')
L.verb('anklage', 'beschuldigen, anklagen', 'anklager', 'anklaget', 'har anklaget', 'Jeg anklager deg ikke.', 'Ich beschuldige dich nicht.')
L.verb('krangle', 'streiten', 'krangler', 'kranglet', 'har kranglet', 'De krangler om penger.', 'Sie streiten über Geld.')
L.verb('forsone seg', 'sich versöhnen', 'forsoner seg', 'forsonet seg', 'har forsonet seg', 'De forsonet seg etter krangelen.', 'Sie versöhnten sich nach dem Streit.')
L.adj('irritert', 'gereizt, verärgert', 'irritert', 'irriterte', 'Jeg blir irritert når jeg må vente.', 'Ich werde gereizt, wenn ich warten muss.')
L.examples([('Jeg forstår at du ser det annerledes.', 'Ich verstehe, dass du es anders siehst.'),
            ('La oss ta en pause og snakke om det senere.', 'Lass uns eine Pause machen und später darüber sprechen.'),
            ('De siste tre gangene har du kommet en halvtime for sent.', 'Die letzten drei Male bist du eine halbe Stunde zu spät gekommen.'),
            ('Jeg trenger at vi deler husarbeidet mer likt.', 'Ich brauche es, dass wir die Hausarbeit gleichmäßiger aufteilen.'),
            ('Unnskyld, jeg mente det ikke sånn.', 'Entschuldige, ich habe es nicht so gemeint.')])
L.dialog('Kollektivmøtet', 'Zwei Mitbewohner sprechen über die Hausarbeit.', ('Jonas', 'Emma'), [
    ('B', 'Jonas, kan vi snakke litt om husarbeidet?', 'Jonas, können wir kurz über die Hausarbeit reden?'),
    ('A', 'Ja, selvfølgelig. Er det noe galt?', 'Ja, natürlich. Ist etwas nicht in Ordnung?'),
    ('B', 'Jeg opplever at jeg tar oppvasken de fleste dagene, og jeg blir litt frustrert når den står over natta.', 'Ich habe den Eindruck, dass ich an den meisten Tagen abwasche, und ich werde etwas frustriert, wenn er über Nacht stehen bleibt.'),
    ('A', 'Det hadde jeg ikke tenkt over. Jeg har hatt mye på jobb, men det er ingen unnskyldning.', 'Darüber hatte ich nicht nachgedacht. Ich hatte viel auf der Arbeit, aber das ist keine Entschuldigung.'),
    ('B', 'Kunne vi lage en vaskeliste, så vi vet hvem som gjør hva?', 'Könnten wir einen Putzplan machen, damit wir wissen, wer was macht?'),
    ('A', 'God idé. Jeg tar oppvasken hele neste uke som et lite plaster på såret.', 'Gute Idee. Ich übernehme die ganze nächste Woche den Abwasch als kleines Trostpflaster.')])
L.cw('Jeg ___ at vi snakker mindre sammen enn før.', 'Ich habe das Gefühl, dass wir weniger miteinander reden als früher.', ['opplever', 'oppleves', 'opplevde'], 'opplever', 'B2-jeg-budskap')
L.cw('Det var ikke meningen å ___ deg.', 'Ich wollte dich nicht verletzen.', ['såre', 'såret', 'sårer'], 'såre', 'B2-jeg-budskap')
L.cw('Kan vi finne en ___ sammen?', 'Können wir zusammen eine Lösung finden?', ['løsning', 'løse', 'løsningen'], 'løsning', 'B2-jeg-budskap')
L.cw('De ___ om penger.', 'Sie streiten über Geld.', ['krangler', 'krangel', 'kranglet om'], 'krangler', 'B2-jeg-budskap')
L.cw('Vi har ulike ___.', 'Wir haben unterschiedliche Bedürfnisse.', ['behov', 'behovene', 'behøver'], 'behov', 'B2-jeg-budskap')
L.cw('De forsonet ___ etter krangelen.', 'Sie versöhnten sich nach dem Streit.', ['seg', 'dem', 'sine'], 'seg', 'B2-jeg-budskap')
L.pick('Welcher Satz ist eine Ich-Botschaft?', ['Jeg blir lei meg når du glemmer avtalene våre.', 'Du glemmer alltid alt!', 'Du er så egoistisk.'], 'Jeg blir lei meg når du glemmer avtalene våre.', prompt='Kommunikation', rule='B2-jeg-budskap')
L.pick('Wie ersetzt man «Du kommer alltid for sent»?', ['De siste tre gangene har du kommet for sent.', 'Du kommer aldri i tide.', 'Alle vet at du er treg.'], 'De siste tre gangene har du kommet for sent.', prompt='Kommunikation', rule='B2-jeg-budskap')
L.fix('Du hører aldri på meg!', 'Jeg føler at jeg ikke blir hørt.', 'style', 'Ich-Botschaft statt Vorwurf.', 'B2-jeg-budskap')
L.fix('Det var ikke meningen å sårt deg.', 'Det var ikke meningen å såre deg.', 'form', 'å + Infinitiv.', 'B2-jeg-budskap')
L.fix('Jeg blir frustrert når du alltid lar oppvasken stå.', 'Jeg blir frustrert når oppvasken står over natta.', 'style', 'Ohne «alltid», Situation konkret.', 'B2-jeg-budskap')
L.tno('Ich verstehe, dass du es anders siehst.', ['Jeg forstår at du ser det annerledes.'], 'B2-jeg-budskap')
L.tno('Entschuldige, ich habe es nicht so gemeint.', ['Unnskyld, jeg mente det ikke sånn.', 'Beklager, jeg mente det ikke sånn.', 'Unnskyld, jeg mente det ikke slik.'], 'B2-jeg-budskap')
L.tno('Wir schlossen einen Kompromiss.', ['Vi inngikk et kompromiss.', 'Vi ble enige om et kompromiss.'], 'B2-jeg-budskap')
L.tde('La oss ta en pause og snakke om det senere.', ['Lass uns eine Pause machen und später darüber sprechen.', 'Lass uns eine Pause machen und später darüber reden.'], 'B2-jeg-budskap')
L.word_in('Vorwurf', 'bebreidelse', None, 'B2-jeg-budskap')
L.word_in('streiten', 'krangle', None, 'B2-jeg-budskap')
L.word_in('Bedürfnis', 'behov', None, 'B2-jeg-budskap')
L.cont('Du er alltid så sur om morgenen!', 'Du bist morgens immer so schlecht gelaunt!', ['Jeg forstår at du opplever det sånn. Kan vi snakke om det i kveld?', 'Og du er alltid irriterende!', 'Ja, og?'], 'Jeg forstår at du opplever det sånn. Kan vi snakke om det i kveld?', rule='B2-jeg-budskap')
L.listen('Was schlägt Emma vor?', 'Kunne vi lage en vaskeliste, så vi vet hvem som gjør hva?', ['Einen Putzplan', 'Eine Putzfrau', 'Auszuziehen'], 'Einen Putzplan')
L.listen('Was bietet Jonas an?', 'Jeg tar oppvasken hele neste uke.', ['Den Abwasch nächste Woche', 'Geld', 'Ein Abendessen'], 'Den Abwasch nächste Woche')
L.dict('Når du ikke svarer på meldinger, blir jeg bekymret.', 'Wenn du nicht auf Nachrichten antwortest, mache ich mir Sorgen.')
L.dict('Jeg forstår at du ser det annerledes.', 'Ich verstehe, dass du es anders siehst.')
L.dbuild('Schreibe ein Gespräch (8–10 Repliken) zwischen zwei Partnern oder Freunden. Eine Person ist enttäuscht, weil die andere oft Verabredungen absagt. Verwende Ich-Botschaften, vermeide «alltid/aldri» und findet gemeinsam eine Lösung.',
         ['jeg opplever at', 'når … blir jeg', 'det var ikke meningen', 'kunne vi', 'kompromiss'],
         'A: Har du tid til å snakke litt? – B: Ja, hva er det? – A: Jeg opplever at vi har avlyst mange planer den siste måneden. – B: Ja, jeg har hatt mye å gjøre. – A: Det forstår jeg. Men når du avlyser samme dag, blir jeg skuffet, fordi jeg har gledet meg. – B: Det var ikke meningen å såre deg. Jeg har ikke tenkt på hvordan det føles for deg. – A: Kunne du gi beskjed tidligere hvis du må avlyse? – B: Ja, det skal jeg. Og hva om vi har en fast kveld i uka som bare er vår? – A: Det høres ut som et godt kompromiss. – B: Avtale. Torsdag?',
         ['Ich-Botschaften.', 'Keine Verallgemeinerung.', 'Gemeinsame Lösung.'])
L.speak('Når det skjer, blir jeg frustrert. Kan vi finne en løsning sammen?', 'Wenn das passiert, werde ich frustriert. Können wir zusammen eine Lösung finden?')
L.save()
