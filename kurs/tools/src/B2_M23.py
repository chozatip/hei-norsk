import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Rezension ----------------
L = Lesson('B2-M23-L01', 'Terningkast fem: Rezensionen lesen und schreiben',
           ['Rezensionen von Büchern, Filmen und Theaterstücken verstehen', 'Differenziert bewerten (gripende, forutsigbar, langtekkelig …)', 'Eine eigene Rezension mit Begründung schreiben'], 'B2-M22-L03')
L.rule('B2-anmeldelse', 'Eine Rezension aufbauen und nuanciert bewerten',
       ['In norwegischen Zeitungen wird mit «terningkast» (Würfelwurf) von 1 bis 6 bewertet: Filmen får terningkast fem.',
        'Aufbau: 1. Einleitung (tittel, forfatter/regissør, sjanger) – 2. kort handlingsreferat (Handlung, ohne das Ende zu verraten = uten å røpe slutten) – 3. Bewertung (karakterer, språk, spenning, tema) – 4. Fazit mit Empfehlung.',
        'Positiv: gripende (ergreifend), overbevisende (überzeugend), tankevekkende (zum Nachdenken anregend), velskrevet, spennende fra første side, troverdige karakterer.',
        'Negativ: forutsigbar (vorhersehbar), langtekkelig (langatmig), overfladisk (oberflächlich), klisjéfylt, karakterene er flate (eindimensional).',
        'Abgestuft bewerten: Boka er ikke uten svakheter, men … – Til tross for en treg start … – Det eneste som trekker ned, er … (Das Einzige, was abwertet, ist …)'],
       table=(['Positiv', 'Negativ'], [['gripende', 'kjedelig'], ['overbevisende', 'lite troverdig'], ['tankevekkende', 'overfladisk'], ['originalt', 'forutsigbart'], ['velskrevet', 'langtekkelig']]),
       ex=[('Romanen er gripende og velskrevet. Terningkast fem.', 'Der Roman ist ergreifend und gut geschrieben. Würfelwurf fünf.'),
           ('Det eneste som trekker ned, er den forutsigbare slutten.', 'Das Einzige, was abwertet, ist das vorhersehbare Ende.'),
           ('Til tross for en treg start blir filmen etter hvert svært spennende.', 'Trotz eines langsamen Anfangs wird der Film nach und nach sehr spannend.')],
       mistakes=[('Boka var veldig langtekkelig, jeg anbefaler den varmt.', 'Boka var dessverre langtekkelig, så jeg kan ikke anbefale den.', 'Bewertung und Empfehlung müssen passen.'), ('Filmen fikk terning fem.', 'Filmen fikk terningkast fem.', 'terningkast.')])
L.noun('anmeldelse', 'm', 'Rezension, Kritik', 'anmeldelsen', 'anmeldelser', 'anmeldelsene', 'Har du lest anmeldelsen i Dagbladet?', 'Hast du die Rezension im Dagbladet gelesen?')
L.noun('roman', 'm', 'Roman', 'romanen', 'romaner', 'romanene', 'Romanen kom ut i fjor.', 'Der Roman erschien letztes Jahr.')
L.noun('handling', 'm', 'Handlung', 'handlingen', 'handlinger', 'handlingene', 'Handlingen foregår i Bergen.', 'Die Handlung spielt in Bergen.', defSgAlt='handlinga')
L.noun('hovedperson', 'm', 'Hauptfigur', 'hovedpersonen', 'hovedpersoner', 'hovedpersonene', 'Hovedpersonen er en ung lege.', 'Die Hauptfigur ist eine junge Ärztin.')
L.noun('sjanger', 'm', 'Genre, Gattung', 'sjangeren', 'sjangere', 'sjangerne', 'Krim er en populær sjanger i Norge.', 'Krimi ist in Norwegen ein beliebtes Genre.')
L.noun('terningkast', 'n', 'Würfelwurf (Bewertung)', 'terningkastet', 'terningkast', 'terningkastene', 'Forestillingen får terningkast seks.', 'Die Vorstellung bekommt Würfelwurf sechs.')
L.adj('gripende', 'ergreifend', 'gripende', 'gripende', 'Det er en gripende historie.', 'Das ist eine ergreifende Geschichte.')
L.adj('forutsigbar', 'vorhersehbar', 'forutsigbart', 'forutsigbare', 'Slutten var forutsigbar.', 'Das Ende war vorhersehbar.')
L.adj('langtekkelig', 'langatmig', 'langtekkelig', 'langtekkelige', 'Midtpartiet er litt langtekkelig.', 'Der Mittelteil ist etwas langatmig.')
L.adj('tankevekkende', 'zum Nachdenken anregend', 'tankevekkende', 'tankevekkende', 'En tankevekkende film om skyld.', 'Ein Film über Schuld, der zum Nachdenken anregt.')
L.verb('røpe', 'verraten', 'røper', 'røpet', 'har røpet', 'Jeg skal ikke røpe slutten.', 'Ich werde das Ende nicht verraten.')
L.examples([('Forfatteren skildrer livet på bygda med stor varme.', 'Der Autor schildert das Leben auf dem Land mit großer Wärme.'),
            ('Karakterene er troverdige, og dialogene føles ekte.', 'Die Figuren sind glaubwürdig, und die Dialoge wirken echt.'),
            ('Boka er ikke uten svakheter, men den er absolutt verdt å lese.', 'Das Buch ist nicht ohne Schwächen, aber es ist absolut lesenswert.'),
            ('Filmen er basert på en sann historie.', 'Der Film beruht auf einer wahren Geschichte.'),
            ('Jeg anbefaler den varmt til alle som liker krim.', 'Ich empfehle ihn wärmstens allen, die Krimis mögen.')])
L.reading('Anmeldelse: «Snøen som ble borte»', [('Ingrid Sæther debuterer med en stille, men gripende roman om sorg.', 'Ingrid Sæther debütiert mit einem stillen, aber ergreifenden Roman über Trauer.'),
                                               ('Hovedpersonen Mari flytter tilbake til Vesterålen etter at broren har omkommet i en ulykke.', 'Die Hauptfigur Mari zieht zurück auf die Vesterålen, nachdem ihr Bruder bei einem Unfall ums Leben gekommen ist.'),
                                               ('Språket er enkelt og presist, og naturskildringene er blant det beste jeg har lest på lenge.', 'Die Sprache ist einfach und präzise, und die Naturschilderungen gehören zum Besten, was ich seit Langem gelesen habe.'),
                                               ('Det eneste som trekker ned, er et noe langtekkelig midtparti og en litt forutsigbar slutt.', 'Das Einzige, was abwertet, ist ein etwas langatmiger Mittelteil und ein etwas vorhersehbares Ende.'),
                                               ('Likevel: Dette er en tankevekkende debut som fortjener mange lesere. Terningkast fem.', 'Trotzdem: Das ist ein zum Nachdenken anregendes Debüt, das viele Leser verdient. Würfelwurf fünf.')],
          [('Worum geht es im Roman?', ['Um Trauer', 'Um einen Kriminalfall', 'Um eine Liebesgeschichte in Oslo'], 'Um Trauer'),
           ('Was lobt der Rezensent besonders?', ['Die Naturschilderungen', 'Das Ende', 'Den Mittelteil'], 'Die Naturschilderungen'),
           ('Welche Bewertung bekommt das Buch?', ['Fünf', 'Sechs', 'Drei'], 'Fünf')])
L.cw('Slutten var dessverre ___.', 'Das Ende war leider vorhersehbar.', ['forutsigbar', 'forutsigbart', 'forutsett'], 'forutsigbar', 'B2-anmeldelse')
L.cw('Det er en ___ historie om sorg.', 'Das ist eine ergreifende Geschichte über Trauer.', ['gripende', 'grepet', 'gripe'], 'gripende', 'B2-anmeldelse')
L.cw('Jeg skal ikke ___ slutten.', 'Ich werde das Ende nicht verraten.', ['røpe', 'rope', 'røpet'], 'røpe', 'B2-anmeldelse')
L.cw('___ foregår i Bergen.', 'Die Handlung spielt in Bergen.', ['Handlingen', 'Handelen', 'Hendelsen'], 'Handlingen', 'B2-anmeldelse')
L.cw('Det eneste som trekker ___, er slutten.', 'Das Einzige, was abwertet, ist das Ende.', ['ned', 'opp', 'ut'], 'ned', 'B2-anmeldelse')
L.cw('Boka er ikke ___ svakheter.', 'Das Buch ist nicht ohne Schwächen.', ['uten', 'uden', 'utenom'], 'uten', 'B2-anmeldelse')
L.pick('Welche Bewertung ist am negativsten?', ['Filmen er langtekkelig og overfladisk.', 'Filmen er ikke uten svakheter.', 'Filmen har en treg start.'], 'Filmen er langtekkelig og overfladisk.', prompt='Bewertung', rule='B2-anmeldelse')
L.pick('Was gehört NICHT in ein Handlungsreferat einer Rezension?', ['Das Ende verraten', 'Die Hauptfigur vorstellen', 'Den Ort der Handlung nennen'], 'Das Ende verraten', prompt='Aufbau', rule='B2-anmeldelse')
L.fix('Filmen fikk terning fem i VG.', 'Filmen fikk terningkast fem i VG.', 'word', 'terningkast.', 'B2-anmeldelse')
L.fix('Karakterene er troende.', 'Karakterene er troverdige.', 'word', 'glaubwürdig = troverdig.', 'B2-anmeldelse')
L.fix('Den var forutsigbart.', 'Den var forutsigbar.', 'form', 'Bezug auf m/f: ohne -t.', 'B2-anmeldelse')
L.tno('Ich werde das Ende nicht verraten.', ['Jeg skal ikke røpe slutten.', 'Jeg vil ikke røpe slutten.'], 'B2-anmeldelse')
L.tno('Die Hauptfigur ist eine junge Ärztin.', ['Hovedpersonen er en ung lege.'], 'B2-anmeldelse')
L.tno('Das Buch ist absolut lesenswert.', ['Boka er absolutt verdt å lese.', 'Boken er absolutt verdt å lese.'], 'B2-anmeldelse')
L.tde('Til tross for en treg start blir filmen etter hvert svært spennende.', ['Trotz eines langsamen Anfangs wird der Film nach und nach sehr spannend.'], 'B2-anmeldelse')
L.word_in('Rezension', 'anmeldelse', None, 'B2-anmeldelse')
L.word_in('vorhersehbar', 'forutsigbar', None, 'B2-anmeldelse')
L.word_in('langatmig', 'langtekkelig', None, 'B2-anmeldelse')
L.listen('Wohin zieht die Hauptfigur?', 'Hovedpersonen Mari flytter tilbake til Vesterålen.', ['Auf die Vesterålen', 'Nach Oslo', 'Nach Bergen'], 'Auf die Vesterålen')
L.listen('Was wertet das Buch ab?', 'Det eneste som trekker ned, er et noe langtekkelig midtparti.', ['Ein langatmiger Mittelteil', 'Die Sprache', 'Die Naturschilderungen'], 'Ein langatmiger Mittelteil')
L.dict('Karakterene er troverdige, og dialogene føles ekte.', 'Die Figuren sind glaubwürdig, und die Dialoge wirken echt.')
L.dict('Boka er ikke uten svakheter, men den er verdt å lese.', 'Das Buch ist nicht ohne Schwächen, aber es ist lesenswert.')
L.essay('Schreibe eine Rezension (120–150 Wörter) eines Buches, Films oder einer Serie, die du kennst. Folge dem Aufbau: Einleitung, kurze Handlung ohne Ende, Bewertung, Fazit mit Würfelwurf.',
        ['handlingen foregår', 'hovedpersonen', 'gripende / forutsigbar', 'det eneste som trekker ned', 'terningkast'],
        'Serien «Lilyhammer» handler om en amerikansk mafiaboss som blir vitne for politiet og får en ny identitet i Lillehammer. Handlingen foregår i en liten norsk by, og humoren kommer av møtet mellom to helt ulike kulturer. Hovedpersonen Frank er både brutal og sjarmerende, og Steven Van Zandt spiller ham overbevisende. Serien gir et morsomt og litt ironisk bilde av norsk byråkrati og janteloven. Det eneste som trekker ned, er at enkelte episoder i den siste sesongen blir forutsigbare. Likevel er serien underholdende fra første episode, og den viser Norge fra en uvanlig vinkel. Jeg anbefaler den til alle som liker svart humor. Terningkast fem.',
        ['Aufbau eingehalten.', 'Nuancierte Bewertung.', 'Ende nicht verraten.'], minWords=110)
L.speak('Romanen er gripende og velskrevet, men slutten er litt forutsigbar.', 'Der Roman ist ergreifend und gut geschrieben, aber das Ende ist etwas vorhersehbar.')
L.save()

# ---------------- L02 Literatur und Kunst / hvis ----------------
L = Lesson('B2-M23-L02', 'Ibsen, Munch og Fosse: Kulturgeschichte',
           ['Bedeutende norwegische Künstler und Werke kennen', 'Das Relativpronomen «hvis» (dessen/deren) verstehen und verwenden', 'Über Kunst und Literatur in gehobener Sprache sprechen'], 'B2-M23-L01')
L.rule('B2-hvis-relativ', 'Das Relativpronomen «hvis» (dessen, deren)',
       ['«hvis» kann nicht nur «wenn» bedeuten, sondern auch das Relativpronomen «dessen / deren» sein – vor allem in Schriftsprache.',
        'Form: Nomen + hvis + Nomen (ohne Artikel): Ibsen, hvis skuespill spilles over hele verden, ble født i Skien. (Ibsen, dessen Stücke …)',
        'Das Nomen nach «hvis» steht in der unbestimmten Form: hvis bøker (nicht: hvis bøkene).',
        'In gesprochener Sprache ersetzt man es oft: Ibsen, som skrev skuespill som spilles over hele verden, … – oder: … som har skrevet …',
        'Unterscheide: Hvis du liker teater, må du se «Et dukkehjem». (wenn) ↔ Forfatteren, hvis roman vant prisen, … (dessen).'],
       table=(['Deutsch', 'Norwegisch (schriftlich)', 'Norwegisch (mündlich)'], [['der Maler, dessen Bilder …', 'maleren, hvis bilder …', 'maleren som har malt bilder som …'], ['die Autorin, deren Buch …', 'forfatteren, hvis bok …', 'forfatteren som skrev boka som …'], ['das Land, dessen Hauptstadt …', 'landet, hvis hovedstad …', 'landet som har … som hovedstad']]),
       ex=[('Edvard Munch, hvis maleri «Skrik» er verdenskjent, døde i 1944.', 'Edvard Munch, dessen Gemälde «Der Schrei» weltberühmt ist, starb 1944.'),
           ('Jon Fosse, hvis bøker er oversatt til over 50 språk, fikk Nobelprisen i 2023.', 'Jon Fosse, dessen Bücher in über 50 Sprachen übersetzt sind, bekam 2023 den Nobelpreis.'),
           ('Sigrid Undset, hvis romaner handler om middelalderen, fikk også Nobelprisen.', 'Sigrid Undset, deren Romane vom Mittelalter handeln, bekam auch den Nobelpreis.')],
       mistakes=[('Munch, hvis maleriet er kjent, …', 'Munch, hvis maleri er kjent, …', 'Nach hvis: unbestimmte Form.'), ('Ibsen, hans skuespill er kjente, …', 'Ibsen, hvis skuespill er kjente, …', 'Relativ: hvis.')])
L.noun('maleri', 'n', 'Gemälde', 'maleriet', 'malerier', 'maleriene', 'Maleriet henger i Nasjonalmuseet.', 'Das Gemälde hängt im Nationalmuseum.')
L.noun('kunstner', 'm', 'Künstler(in)', 'kunstneren', 'kunstnere', 'kunstnerne', 'Munch er Norges mest kjente kunstner.', 'Munch ist Norwegens bekanntester Künstler.')
L.noun('skuespill', 'n', 'Theaterstück', 'skuespillet', 'skuespill', 'skuespillene', 'Ibsen skrev 26 skuespill.', 'Ibsen schrieb 26 Theaterstücke.')
L.noun('dramatiker', 'm', 'Dramatiker(in)', 'dramatikeren', 'dramatikere', 'dramatikerne', 'Ibsen regnes som en av verdens største dramatikere.', 'Ibsen gilt als einer der größten Dramatiker der Welt.')
L.noun('verk', 'n', 'Werk', 'verket', 'verk', 'verkene', 'Hennes samlede verk er på tolv bind.', 'Ihr Gesamtwerk umfasst zwölf Bände.')
L.noun('utstilling', 'm', 'Ausstellung', 'utstillingen', 'utstillinger', 'utstillingene', 'Utstillingen åpner i mars.', 'Die Ausstellung eröffnet im März.', defSgAlt='utstillinga')
L.word('hvis', 'dessen, deren (relativ)', 'pron', 'Forfatteren, hvis bok vant prisen, var til stede.', 'Die Autorin, deren Buch den Preis gewann, war anwesend.')
L.verb('oversette', 'übersetzen', 'oversetter', 'oversatte', 'har oversatt', 'Boka er oversatt til tysk.', 'Das Buch ist ins Deutsche übersetzt.')
L.verb('regnes som', 'gelten als', 'regnes som', 'ble regnet som', 'har blitt regnet som', 'Hun regnes som en pioner.', 'Sie gilt als Pionierin.')
L.verb('skildre', 'schildern', 'skildrer', 'skildret', 'har skildret', 'Hamsun skildrer sult og ensomhet.', 'Hamsun schildert Hunger und Einsamkeit.')
L.adj('verdenskjent', 'weltberühmt', 'verdenskjent', 'verdenskjente', 'Skrik er et verdenskjent maleri.', 'Der Schrei ist ein weltberühmtes Gemälde.')
L.examples([('«Et dukkehjem» skapte skandale da det ble satt opp i 1879.', '«Ein Puppenheim» löste einen Skandal aus, als es 1879 aufgeführt wurde.'),
            ('Knut Hamsun, hvis politiske syn er omstridt, fikk Nobelprisen i 1920.', 'Knut Hamsun, dessen politische Ansichten umstritten sind, bekam 1920 den Nobelpreis.'),
            ('Det nye Munchmuseet ligger i Bjørvika i Oslo.', 'Das neue Munch-Museum liegt in Bjørvika in Oslo.'),
            ('Fosse skriver på nynorsk, og stilen hans er svært rytmisk.', 'Fosse schreibt auf Nynorsk, und sein Stil ist sehr rhythmisch.'),
            ('Hvis du er i Oslo, bør du besøke Nasjonalmuseet.', 'Wenn du in Oslo bist, solltest du das Nationalmuseum besuchen.')])
L.reading('Tre nobelprisvinnere', [('Norge har hatt fire nobelprisvinnere i litteratur: Bjørnstjerne Bjørnson, Knut Hamsun, Sigrid Undset og Jon Fosse.', 'Norwegen hatte vier Literaturnobelpreisträger: Bjørnstjerne Bjørnson, Knut Hamsun, Sigrid Undset und Jon Fosse.'),
                                    ('Hamsun, hvis roman «Sult» regnes som en av de første moderne romanene, ble senere omstridt fordi han støttet nazistene.', 'Hamsun, dessen Roman «Hunger» als einer der ersten modernen Romane gilt, wurde später umstritten, weil er die Nazis unterstützte.'),
                                    ('Undset, hvis trilogi «Kristin Lavransdatter» foregår i middelalderen, flyktet fra Norge under krigen.', 'Undset, deren Trilogie «Kristin Lavransdatter» im Mittelalter spielt, floh während des Krieges aus Norwegen.'),
                                    ('Jon Fosse fikk prisen i 2023 for sine skuespill og sin prosa, som ifølge Nobelkomiteen «gir stemme til det usigelige».', 'Jon Fosse bekam den Preis 2023 für seine Theaterstücke und seine Prosa, die laut Nobelkomitee «dem Unsagbaren eine Stimme gibt».'),
                                    ('Fosse er også den mest spilte levende dramatikeren i Europa.', 'Fosse ist auch der meistgespielte lebende Dramatiker Europas.')],
          [('Warum ist Hamsun umstritten?', ['Er unterstützte die Nazis.', 'Er schrieb auf Nynorsk.', 'Er lebte im Ausland.'], 'Er unterstützte die Nazis.'),
           ('Wann spielt «Kristin Lavransdatter»?', ['Im Mittelalter', 'Im Zweiten Weltkrieg', 'Heute'], 'Im Mittelalter'),
           ('Was bedeutet «hvis» im Satz über Undset?', ['deren', 'wenn', 'ob'], 'deren')])
L.cw('Munch, ___ maleri «Skrik» er verdenskjent, døde i 1944.', 'Munch, dessen Gemälde «Der Schrei» weltberühmt ist, starb 1944.', ['hvis', 'hans', 'som'], 'hvis', 'B2-hvis-relativ')
L.cw('Fosse, hvis ___ er oversatt til 50 språk, fikk Nobelprisen.', 'Fosse, dessen Bücher in 50 Sprachen übersetzt sind, bekam den Nobelpreis.', ['bøker', 'bøkene', 'bøkenes'], 'bøker', 'B2-hvis-relativ')
L.cw('Ibsen ___ som en av verdens største dramatikere.', 'Ibsen gilt als einer der größten Dramatiker der Welt.', ['regnes', 'regner', 'regnet'], 'regnes', 'B2-hvis-relativ')
L.cw('Boka er ___ til tysk.', 'Das Buch ist ins Deutsche übersetzt.', ['oversatt', 'oversett', 'oversette'], 'oversatt', 'B2-hvis-relativ')
L.cw('Hamsun ___ sult og ensomhet.', 'Hamsun schildert Hunger und Einsamkeit.', ['skildrer', 'skilter', 'skildring'], 'skildrer', 'B2-hvis-relativ')
L.cw('___ åpner i mars.', 'Die Ausstellung eröffnet im März.', ['Utstillingen', 'Utstilleren', 'Utstille'], 'Utstillingen', 'B2-hvis-relativ')
L.pick('In welchem Satz bedeutet «hvis» «dessen/deren»?', ['Kunstneren, hvis verk henger her, er død.', 'Hvis du har tid, kom på utstillingen.', 'Hvis det regner, blir vi hjemme.'], 'Kunstneren, hvis verk henger her, er død.', prompt='Bedeutung', rule='B2-hvis-relativ')
L.pick('Wer bekam 2023 den Literaturnobelpreis?', ['Jon Fosse', 'Henrik Ibsen', 'Edvard Munch'], 'Jon Fosse', prompt='Landeskunde', rule='B2-hvis-relativ')
L.fix('Munch, hvis maleriet er kjent, bodde i Oslo.', 'Munch, hvis maleri er kjent, bodde i Oslo.', 'form', 'Nach hvis: unbestimmte Form.', 'B2-hvis-relativ')
L.fix('Ibsen, hans skuespill er kjente, ble født i Skien.', 'Ibsen, hvis skuespill er kjente, ble født i Skien.', 'word', 'Relativpronomen: hvis.', 'B2-hvis-relativ')
L.fix('Forfatteren, hvis bok som vant, var der.', 'Forfatteren, hvis bok vant, var der.', 'extra', 'Kein «som» nach hvis + Nomen.', 'B2-hvis-relativ')
L.tno('Das Gemälde hängt im Nationalmuseum.', ['Maleriet henger i Nasjonalmuseet.', 'Maleriet henger på Nasjonalmuseet.'], 'B2-hvis-relativ')
L.tno('Ibsen schrieb 26 Theaterstücke.', ['Ibsen skrev 26 skuespill.', 'Ibsen skrev tjueseks skuespill.'], 'B2-hvis-relativ')
L.tno('Sie gilt als Pionierin.', ['Hun regnes som en pioner.', 'Hun blir regnet som en pioner.'], 'B2-hvis-relativ')
L.tde('Knut Hamsun, hvis politiske syn er omstridt, fikk Nobelprisen i 1920.', ['Knut Hamsun, dessen politische Ansichten umstritten sind, bekam 1920 den Nobelpreis.'], 'B2-hvis-relativ')
L.word_in('Gemälde', 'maleri', None, 'B2-hvis-relativ')
L.word_in('Theaterstück', 'skuespill', None, 'B2-hvis-relativ')
L.word_in('weltberühmt', 'verdenskjent', None, 'B2-hvis-relativ')
L.mq('Ibsen skrev «Peer Gynt». Ibsens skuespill spilles over hele verden. (Verbinde mit «hvis».)', ['Ibsen, hvis skuespill spilles over hele verden, skrev «Peer Gynt».'], 'Ibsen, hvis skuespill … – unbestimmte Form nach hvis.', prompt='Verbinde die Sätze', rule='B2-hvis-relativ')
L.listen('Wofür bekam Fosse den Preis?', 'Jon Fosse fikk prisen for sine skuespill og sin prosa.', ['Für Theaterstücke und Prosa', 'Für Gemälde', 'Für Musik'], 'Für Theaterstücke und Prosa')
L.listen('Wo liegt das neue Munch-Museum?', 'Det nye Munchmuseet ligger i Bjørvika i Oslo.', ['In Bjørvika in Oslo', 'In Bergen', 'In Skien'], 'In Bjørvika in Oslo')
L.dict('Edvard Munch, hvis maleri «Skrik» er verdenskjent, døde i 1944.', 'Edvard Munch, dessen Gemälde «Der Schrei» weltberühmt ist, starb 1944.')
L.dict('Fosse skriver på nynorsk, og stilen hans er svært rytmisk.', 'Fosse schreibt auf Nynorsk, und sein Stil ist sehr rhythmisch.')
L.open('Stelle in 80–100 Wörtern einen Künstler, eine Autorin oder einen Musiker vor, die/den du bewunderst. Verwende mindestens zweimal «hvis» als Relativpronomen.',
       ['hvis', 'regnes som', 'verk', 'skildre', 'verdenskjent'],
       'Sigrid Undset, hvis romaner jeg leste som student, er en av mine favoritter. Hun regnes som en av Norges viktigste forfattere og fikk Nobelprisen i 1928. I trilogien «Kristin Lavransdatter» skildrer hun livet til en kvinne i middelalderen, hvis valg får store konsekvenser for hele familien. Det som fascinerer meg, er hvor moderne personene virker, selv om handlingen foregår for 700 år siden. Undset var også en modig kvinne, hvis kritikk av nazismen tvang henne til å flykte fra Norge.',
       ['«hvis» zweimal korrekt.', 'Kulturwortschatz.'])
L.speak('Ibsen, hvis skuespill spilles over hele verden, ble født i Skien.', 'Ibsen, dessen Stücke auf der ganzen Welt gespielt werden, wurde in Skien geboren.')
L.save()

# ---------------- L03 Eindrücke ----------------
L = Lesson('B2-M23-L03', 'Den traff meg: Eindrücke von Musik, Film und Serien',
           ['Persönliche Eindrücke von Kultur differenziert beschreiben', 'Idiomatische Ausdrücke für Wirkung verwenden (gjøre inntrykk, bli revet med …)', 'Im Gespräch Empfehlungen geben und begründen'], 'B2-M23-L02')
L.rule('B2-inntrykk', 'Wirkung und Eindruck beschreiben',
       ['Starke Wirkung: Den gjorde sterkt inntrykk på meg. (machte großen Eindruck) – Den traff meg. (berührte mich) – Jeg ble helt revet med. (mitgerissen) – Jeg fikk gåsehud. (Gänsehaut) – Den satt i meg i flere dager. (ging mir tagelang nach)',
        'Neutral bis negativ: Den falt ikke i smak hos meg. (gefiel mir nicht) – Den sa meg ikke så mye. – Jeg klarte ikke å engasjere meg. – Jeg skjønner ikke hypen.',
        'Empfehlen: Den er verdt å se / høre. – Den må du få med deg! (darfst du nicht verpassen) – Jeg kan ikke anbefale den nok. – Den er ikke for alle, men …',
        'Präzise: inntrykk (Eindruck) – uttrykk (Ausdruck). «Musikken har et sterkt uttrykk» (Ausdrucksform), aber «Musikken gjorde inntrykk» (Wirkung).'],
       table=(['Ausdruck', 'Deutsch'], [['gjøre inntrykk på', 'Eindruck machen auf'], ['bli revet med', 'mitgerissen werden'], ['falle i smak', 'gefallen'], ['sitte i', 'nachwirken'], ['få med seg', 'mitbekommen, nicht verpassen'], ['være verdt å', 'es wert sein zu']]),
       ex=[('Konserten gjorde sterkt inntrykk på meg.', 'Das Konzert hat großen Eindruck auf mich gemacht.'),
           ('Jeg ble helt revet med fra første episode.', 'Ich war von der ersten Folge an völlig mitgerissen.'),
           ('Den nye platen falt ikke helt i smak hos meg.', 'Das neue Album hat mir nicht ganz gefallen.')],
       mistakes=[('Filmen gjorde et stort uttrykk på meg.', 'Filmen gjorde et stort inntrykk på meg.', 'Wirkung = inntrykk.'), ('Den må du få med.', 'Den må du få med deg.', 'få med seg.')])
L.noun('inntrykk', 'n', 'Eindruck', 'inntrykket', 'inntrykk', 'inntrykkene', 'Byen gjorde et godt inntrykk.', 'Die Stadt machte einen guten Eindruck.')
L.noun('uttrykk', 'n', 'Ausdruck', 'uttrykket', 'uttrykk', 'uttrykkene', 'Bandet har et helt eget uttrykk.', 'Die Band hat einen ganz eigenen Ausdruck.')
L.noun('konsert', 'm', 'Konzert', 'konserten', 'konserter', 'konsertene', 'Konserten var utsolgt.', 'Das Konzert war ausverkauft.')
L.noun('episode', 'm', 'Folge, Episode', 'episoden', 'episoder', 'episodene', 'Jeg så tre episoder i strekk.', 'Ich habe drei Folgen am Stück gesehen.')
L.noun('låt', 'm', 'Song, Lied', 'låten', 'låter', 'låtene', 'Den låten får jeg ikke ut av hodet.', 'Den Song bekomme ich nicht aus dem Kopf.')
L.mass('gåsehud', 'm', 'Gänsehaut', 'Jeg fikk gåsehud da hun sang.', 'Ich bekam Gänsehaut, als sie sang.')
L.phrase('bli revet med', 'mitgerissen werden', 'Publikum ble revet med.', 'Das Publikum wurde mitgerissen.')
L.phrase('falle i smak', 'gefallen, Anklang finden', 'Serien falt i smak hos seerne.', 'Die Serie fand bei den Zuschauern Anklang.')
L.phrase('få med seg', 'mitbekommen, nicht verpassen', 'Den utstillingen må du få med deg!', 'Diese Ausstellung darfst du nicht verpassen!')
L.verb('engasjere', 'fesseln, engagieren', 'engasjerer', 'engasjerte', 'har engasjert', 'Historien engasjerte meg ikke.', 'Die Geschichte hat mich nicht gefesselt.')
L.verb('strømme', 'streamen; strömen', 'strømmer', 'strømmet', 'har strømmet', 'Jeg strømmer mest musikk.', 'Ich streame meistens Musik.')
L.examples([('Serien «Skam» gjorde stort inntrykk på unge over hele verden.', 'Die Serie «Skam» machte großen Eindruck auf junge Menschen auf der ganzen Welt.'),
            ('Den siste scenen satt i meg i flere dager.', 'Die letzte Szene ging mir tagelang nach.'),
            ('Jeg skjønner ikke helt hypen, men den er godt laget.', 'Ich verstehe den Hype nicht ganz, aber sie ist gut gemacht.'),
            ('Filmen er ikke for alle, men den er verdt å se.', 'Der Film ist nicht für jeden, aber er ist sehenswert.'),
            ('Øyafestivalen må du få med deg minst én gang.', 'Das Øya-Festival solltest du mindestens einmal erlebt haben.')])
L.dialog('Hva har du sett i det siste?', 'Zwei Freundinnen sprechen über Serien und Musik.', ('Ingrid', 'Thea'), [
    ('A', 'Har du sett den nye norske serien om oljeeventyret?', 'Hast du die neue norwegische Serie über das Ölabenteuer gesehen?'),
    ('B', 'Ja! Jeg ble helt revet med. Jeg så hele sesongen på to dager.', 'Ja! Ich war total mitgerissen. Ich habe die ganze Staffel in zwei Tagen geschaut.'),
    ('A', 'Jeg klarte ikke å engasjere meg i den. Den var litt treg i starten.', 'Ich konnte mich nicht darauf einlassen. Sie war am Anfang etwas langsam.'),
    ('B', 'Det skjønner jeg, men episode fire gjorde sterkt inntrykk på meg. Den må du få med deg.', 'Das verstehe ich, aber Folge vier hat großen Eindruck auf mich gemacht. Die darfst du nicht verpassen.'),
    ('A', 'Ok, jeg gir den en sjanse til. Har du hørt den nye låten til Aurora, forresten?', 'Okay, ich gebe ihr noch eine Chance. Hast du übrigens den neuen Song von Aurora gehört?'),
    ('B', 'Ja, jeg fikk gåsehud. Den satt i meg hele dagen.', 'Ja, ich bekam Gänsehaut. Er ging mir den ganzen Tag nach.')])
L.cw('Konserten gjorde sterkt ___ på meg.', 'Das Konzert hat großen Eindruck auf mich gemacht.', ['inntrykk', 'uttrykk', 'trykk'], 'inntrykk', 'B2-inntrykk')
L.cw('Jeg ble helt revet ___.', 'Ich war völlig mitgerissen.', ['med', 'bort', 'opp'], 'med', 'B2-inntrykk')
L.cw('Platen falt ikke i ___ hos meg.', 'Das Album hat mir nicht gefallen.', ['smak', 'smaken', 'god'], 'smak', 'B2-inntrykk')
L.cw('Den utstillingen må du få med ___!', 'Diese Ausstellung darfst du nicht verpassen!', ['deg', 'seg', 'meg'], 'deg', 'B2-inntrykk')
L.cw('Den siste scenen ___ i meg i flere dager.', 'Die letzte Szene ging mir tagelang nach.', ['satt', 'sto', 'lå'], 'satt', 'B2-inntrykk')
L.cw('Bandet har et helt eget ___.', 'Die Band hat einen ganz eigenen Ausdruck.', ['uttrykk', 'inntrykk', 'utrykk'], 'uttrykk', 'B2-inntrykk')
L.pick('Welcher Satz drückt aus, dass dir etwas NICHT gefallen hat?', ['Den sa meg ikke så mye.', 'Den traff meg.', 'Jeg fikk gåsehud.'], 'Den sa meg ikke så mye.', prompt='Bedeutung', rule='B2-inntrykk')
L.pick('Was bedeutet «Den satt i meg i flere dager»?', ['Sie ging mir tagelang nach.', 'Ich saß tagelang davor.', 'Sie hat mich tagelang gelangweilt.'], 'Sie ging mir tagelang nach.', prompt='Bedeutung', rule='B2-inntrykk')
L.fix('Filmen gjorde et stort uttrykk på meg.', 'Filmen gjorde et stort inntrykk på meg.', 'word', 'Wirkung = inntrykk.', 'B2-inntrykk')
L.fix('Den serien må du få med.', 'Den serien må du få med deg.', 'missing', 'få med seg (deg).', 'B2-inntrykk')
L.fix('Musikken falt ikke i smaken hos meg.', 'Musikken falt ikke i smak hos meg.', 'form', 'Feste Wendung: i smak.', 'B2-inntrykk')
L.tno('Das Konzert war ausverkauft.', ['Konserten var utsolgt.'], 'B2-inntrykk')
L.tno('Ich habe drei Folgen am Stück gesehen.', ['Jeg så tre episoder i strekk.', 'Jeg så tre episoder på rad.'], 'B2-inntrykk')
L.tno('Der Film ist nicht für jeden, aber er ist sehenswert.', ['Filmen er ikke for alle, men den er verdt å se.'], 'B2-inntrykk')
L.tde('Serien «Skam» gjorde stort inntrykk på unge over hele verden.', ['Die Serie «Skam» machte großen Eindruck auf junge Menschen auf der ganzen Welt.'], 'B2-inntrykk')
L.word_in('Eindruck', 'inntrykk', None, 'B2-inntrykk')
L.word_in('Gänsehaut', 'gåsehud', None, 'B2-inntrykk')
L.word_in('Folge (einer Serie)', 'episode', None, 'B2-inntrykk')
L.cont('Hva syntes du om filmen?', 'Wie fandest du den Film?', ['Den gjorde sterkt inntrykk på meg. Den må du få med deg.', 'Jeg gjorde et inntrykk på filmen.', 'Den falt i smaken av meg.'], 'Den gjorde sterkt inntrykk på meg. Den må du få med deg.', rule='B2-inntrykk')
L.listen('Wie schnell hat Thea die Staffel gesehen?', 'Jeg så hele sesongen på to dager.', ['In zwei Tagen', 'In zwei Wochen', 'In einem Monat'], 'In zwei Tagen')
L.listen('Welche Folge hat großen Eindruck gemacht?', 'Episode fire gjorde sterkt inntrykk på meg.', ['Folge vier', 'Folge eins', 'Folge zehn'], 'Folge vier')
L.dict('Jeg ble helt revet med fra første episode.', 'Ich war von der ersten Folge an völlig mitgerissen.')
L.dict('Den siste scenen satt i meg i flere dager.', 'Die letzte Szene ging mir tagelang nach.')
L.speak('Konserten gjorde sterkt inntrykk på meg. Jeg fikk gåsehud.', 'Das Konzert hat großen Eindruck auf mich gemacht. Ich bekam Gänsehaut.')
L.message('Schreibe einer Freundin eine Nachricht (50–70 Wörter) über ein Konzert, einen Film oder eine Serie, die du kürzlich gesehen hast. Beschreibe deinen Eindruck und gib eine Empfehlung.',
          ['gjøre inntrykk på', 'bli revet med', 'sitte i', 'få med seg', 'verdt å'],
          'Hei Kari! I går var jeg på konsert med Sigrid i Spektrum, og den gjorde sterkt inntrykk på meg. Hele salen ble revet med fra første låt, og da hun sang «Strangers» helt alene ved pianoet, fikk jeg gåsehud. Det sitter fortsatt i meg i dag. Hun spiller i Bergen i neste måned, og den konserten må du virkelig få med deg. Den er absolutt verdt billettprisen!',
          ['Eindruck beschrieben.', 'Idiome korrekt.', 'Empfehlung.'], minWords=45)
L.save()
