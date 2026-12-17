import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Gegensatz ----------------
L = Lesson('B1-M11-L01', 'Selv om, likevel, til tross for',
           ['Gegensätze und Einräumungen ausdrücken', 'Konjunktion (selv om) und Adverb (likevel) mit richtiger Wortstellung verwenden', '«til tross for» mit Substantiv und mit «at» benutzen'], 'B1-M10-L03')
L.rule('B1-motsetning', 'Gegensatz: selv om / likevel / til tross for / derimot / mens',
       ['selv om (obwohl) – Konjunktion, Nebensatz: Selv om det regnet, gikk vi på tur. («ikke» vor dem Verb: selv om jeg ikke hadde tid)',
        'likevel (trotzdem) – Adverb, Hauptsatz mit V2: Det regnet. Likevel gikk vi på tur. / Det regnet, men vi gikk likevel.',
        'til tross for (trotz) + Substantiv: Til tross for regnet gikk vi. – til tross for at + Nebensatz: Til tross for at det regnet, gikk vi.',
        'derimot (dagegen) – Adverb: Jeg liker kaffe. Søsteren min, derimot, drikker bare te.',
        'mens (während – Gegensatz): Jeg er morgenmenneske, mens han er B-menneske.',
        'Achtung: «obwohl» ist NIE «selv om» + Inversion: Selv om det er kaldt, bader vi. (Hauptsatz nach Nebensatz: Verb zuerst.)'],
       table=(['Wort', 'Art', 'Beispiel'], [['selv om', 'Konjunktion', 'Selv om jeg var trøtt, jobbet jeg.'], ['likevel', 'Adverb', 'Jeg var trøtt. Likevel jobbet jeg.'], ['til tross for', 'Präposition', 'Til tross for trøttheten jobbet jeg.'], ['derimot', 'Adverb', 'Han derimot sov.'], ['mens', 'Konjunktion', 'Jeg jobbet, mens han sov.']]),
       ex=[('Selv om han er åtti år, går han på ski hver vinter.', 'Obwohl er achtzig ist, fährt er jeden Winter Ski.'), ('Billetten var dyr. Likevel angret vi ikke.', 'Die Karte war teuer. Trotzdem bereuten wir es nicht.'), ('Til tross for dårlig vær kom det mange.', 'Trotz schlechten Wetters kamen viele.')],
       mistakes=[('Selv om det regnet, vi gikk ut.', 'Selv om det regnet, gikk vi ut.', 'Nach Nebensatz: Verb zuerst.'), ('Likevel vi gikk ut.', 'Likevel gikk vi ut.', 'V2 nach «likevel».'), ('Til tross at det regnet …', 'Til tross for at det regnet …', 'til tross for at.')])
L.phrase('selv om', 'obwohl, auch wenn', 'Selv om det er dyrt, kjøper vi det.', 'Obwohl es teuer ist, kaufen wir es.')
L.word('likevel', 'trotzdem', 'adverb', 'Det var kaldt, men vi badet likevel.', 'Es war kalt, aber wir badeten trotzdem.')
L.phrase('til tross for', 'trotz', 'Til tross for smertene fullførte han løpet.', 'Trotz der Schmerzen beendete er das Rennen.')
L.word('derimot', 'dagegen, hingegen', 'adverb', 'Hun er stille. Broren derimot snakker hele tiden.', 'Sie ist still. Ihr Bruder dagegen redet die ganze Zeit.')
L.phrase('på den andre siden', 'andererseits', 'På den andre siden er det billigere.', 'Andererseits ist es billiger.')
L.noun('smerte', 'm', 'Schmerz', 'smerten', 'smerter', 'smertene', 'Smertene ble verre om natta.', 'Die Schmerzen wurden nachts schlimmer.')
L.noun('morgenmenneske', 'n', 'Frühaufsteher(in)', 'morgenmennesket', 'morgenmennesker', 'morgenmenneskene', 'Jeg er ikke noe morgenmenneske.', 'Ich bin kein Morgenmensch.')
L.verb('fullføre', 'beenden, abschließen', 'fullfører', 'fullførte', 'har fullført', 'Hun fullførte maraton.', 'Sie lief den Marathon zu Ende.')
L.adj('motsatt', 'entgegengesetzt, umgekehrt', 'motsatt', 'motsatte', 'Det er helt motsatt hos oss.', 'Bei uns ist es genau umgekehrt.')
L.examples([('Selv om jeg har bodd her i ti år, savner jeg fortsatt Italia.', 'Obwohl ich seit zehn Jahren hier wohne, vermisse ich Italien immer noch.'), ('Det var dyrt, men vi kjøpte det likevel.', 'Es war teuer, aber wir kauften es trotzdem.'),
            ('Til tross for at hun var syk, kom hun på jobb.', 'Obwohl sie krank war, kam sie zur Arbeit.'), ('Oslo er dyr. Trondheim derimot er litt billigere.', 'Oslo ist teuer. Trondheim dagegen ist etwas billiger.'), ('Jeg liker sommeren, mens mannen min foretrekker vinteren.', 'Ich mag den Sommer, während mein Mann den Winter bevorzugt.')])
L.reading('Søsken som er helt forskjellige', [('Erik og Kristine er tvillinger, men de er helt forskjellige.', 'Erik und Kristine sind Zwillinge, aber sie sind völlig verschieden.'),
                                             ('Erik er et morgenmenneske og løper ti kilometer før frokost. Kristine derimot sover til klokka ti hvis hun kan.', 'Erik ist ein Frühaufsteher und läuft zehn Kilometer vor dem Frühstück. Kristine dagegen schläft bis zehn, wenn sie kann.'),
                                             ('Selv om hun aldri trener, er hun i god form.', 'Obwohl sie nie trainiert, ist sie gut in Form.'),
                                             ('Erik har fast jobb i en bank, mens Kristine er frilans fotograf.', 'Erik hat eine feste Stelle in einer Bank, während Kristine freie Fotografin ist.'),
                                             ('Til tross for alle forskjellene er de bestevenner. De snakker likevel sammen hver eneste dag.', 'Trotz aller Unterschiede sind sie beste Freunde. Sie sprechen trotzdem jeden einzelnen Tag miteinander.')],
          [('Was macht Erik vor dem Frühstück?', ['Er läuft zehn Kilometer.', 'Er schläft.', 'Er fotografiert.'], 'Er läuft zehn Kilometer.'),
           ('Was ist überraschend an Kristine?', ['Sie ist fit, obwohl sie nie trainiert.', 'Sie steht früh auf.', 'Sie arbeitet in einer Bank.'], 'Sie ist fit, obwohl sie nie trainiert.'),
           ('Wie ist ihr Verhältnis?', ['Sie sind beste Freunde.', 'Sie streiten oft.', 'Sie sehen sich selten.'], 'Sie sind beste Freunde.')])
L.cw('___ det regnet, gikk vi på tur.', 'Obwohl es regnete, wanderten wir.', ['Selv om', 'Likevel', 'Til tross for'], 'Selv om', 'B1-motsetning')
L.cw('Det var kaldt. ___ badet vi.', 'Es war kalt. Trotzdem badeten wir.', ['Likevel', 'Selv om', 'Derimot'], 'Likevel', 'B1-motsetning')
L.cw('Til tross ___ regnet kom mange.', 'Trotz des Regens kamen viele.', ['for', 'av', 'på'], 'for', 'B1-motsetning')
L.cw('Selv om han var syk, ___ han på jobb.', 'Obwohl er krank war, ging er zur Arbeit.', ['gikk', 'han gikk', 'går'], 'gikk', 'B1-motsetning')
L.cw('Jeg drikker kaffe. Hun ___ drikker bare te.', 'Ich trinke Kaffee. Sie dagegen trinkt nur Tee.', ['derimot', 'likevel', 'selv om'], 'derimot', 'B1-motsetning')
L.cw('Selv om jeg ___ hadde tid, hjalp jeg ham.', 'Obwohl ich keine Zeit hatte, half ich ihm.', ['ikke', 'hadde ikke', 'ingen'], 'ikke', 'B1-motsetning')
L.fix('Selv om det var dyrt, vi kjøpte det.', 'Selv om det var dyrt, kjøpte vi det.', 'order', 'Nach dem Nebensatz kommt das Verb.', 'B1-motsetning')
L.fix('Likevel hun kom.', 'Likevel kom hun.', 'order', 'V2 nach «likevel».', 'B1-motsetning')
L.fix('Til tross at han var trøtt, kjørte han.', 'Til tross for at han var trøtt, kjørte han.', 'missing', 'til tross for at.', 'B1-motsetning')
L.mq('Det regnet. Vi grillet. (selv om)', ['Selv om det regnet, grillet vi.', 'Vi grillet selv om det regnet.'], 'Verbinde mit «selv om».', 'selv om', 'B1-motsetning')
L.mq('Det regnet. Vi grillet. (likevel)', ['Det regnet. Likevel grillet vi.', 'Det regnet, men vi grillet likevel.', 'Det regnet, men likevel grillet vi.'], 'Verbinde mit «likevel».', 'likevel', 'B1-motsetning')
L.mq('Det var dårlig vær. Flyet gikk. (til tross for)', ['Til tross for dårlig vær gikk flyet.', 'Til tross for det dårlige været gikk flyet.', 'Flyet gikk til tross for dårlig vær.', 'Flyet gikk til tross for det dårlige været.'], 'Verbinde mit «til tross for» + Substantiv.', 'til tross for', 'B1-motsetning')
L.tno('Obwohl ich hier seit zehn Jahren wohne, vermisse ich Italien.', ['Selv om jeg har bodd her i ti år, savner jeg Italia.'], 'B1-motsetning')
L.tno('Trotz der Schmerzen beendete er das Rennen.', ['Til tross for smertene fullførte han løpet.'], 'B1-motsetning')
L.tno('Ich mag den Sommer, während mein Mann den Winter bevorzugt.', ['Jeg liker sommeren, mens mannen min foretrekker vinteren.'], 'B1-motsetning')
L.tde('På den andre siden er det billigere å bo på landet.', ['Andererseits ist es billiger, auf dem Land zu wohnen.'], 'B1-motsetning')
L.word_in('trotzdem', 'likevel', None, 'B1-motsetning')
L.word_in('dagegen, hingegen', 'derimot', None, 'B1-motsetning')
L.word_in('Schmerz', 'smerte', None, 'B1-motsetning')
L.listen('Was ist Kristine von Beruf?', 'Erik har fast jobb i en bank, mens Kristine er frilans fotograf.', ['Freie Fotografin', 'Bankangestellte', 'Lehrerin'], 'Freie Fotografin')
L.listen('Wie oft sprechen sie miteinander?', 'De snakker likevel sammen hver eneste dag.', ['Jeden Tag', 'Einmal pro Woche', 'Selten'], 'Jeden Tag')
L.dict('Selv om han er åtti år, går han på ski hver vinter.', 'Obwohl er achtzig ist, fährt er jeden Winter Ski.')
L.dict('Til tross for dårlig vær kom det mange.', 'Trotz schlechten Wetters kamen viele.')
L.describe('Vergleiche zwei Menschen, die du gut kennst (oder dich mit jemandem). 6–7 Sätze mit «selv om», «likevel», «derimot», «mens» und «til tross for».',
           ['selv om', 'likevel', 'derimot', 'mens', 'til tross for'],
           'Min beste venninne og jeg er veldig forskjellige. Jeg elsker å lese, mens hun aldri åpner en bok. Hun er derimot veldig sporty. Selv om hun er tjue år eldre enn meg, løper hun raskere. Jeg er pessimist, hun er optimist. Likevel forstår vi hverandre godt. Til tross for forskjellene har vi vært venner i femten år.',
           ['Wortstellung nach selv om / likevel.', 'Variierte Gegensatzwörter.'])
L.speak('Selv om det regnet, gikk vi likevel på tur.', 'Obwohl es regnete, sind wir trotzdem wandern gegangen.')
L.save()

# ---------------- L02 Ursache und Folge ----------------
L = Lesson('B1-M11-L02', 'Ettersom, derfor, slik at',
           ['Ursachen mit verschiedenen Mitteln ausdrücken (fordi, ettersom, siden, på grunn av)', 'Folgen formulieren (derfor, så, slik at, følgelig)', 'Konjunktion, Adverb und Präposition unterscheiden'], 'B1-M11-L01')
L.rule('B1-arsak-folge', 'Ursache und Folge',
       ['Ursache – Konjunktionen (Nebensatz): fordi (weil), ettersom (da – eher formell), siden (da). Ettersom det var stengt, gikk vi hjem.',
        'Ursache – Präposition + Substantiv: på grunn av (wegen), pga. (Abkürzung): Toget er forsinket på grunn av snø.',
        'Folge – Adverb (Hauptsatz, V2): derfor (deshalb), dermed (somit), følgelig (folglich): Det snødde. Derfor var toget forsinket.',
        'Folge – Konjunktion: så (also, sodass – Hauptsatzstellung!): Det var kaldt, så vi gikk inn. – slik at / så at (sodass – Nebensatz): Han snakket høyt, slik at alle kunne høre.',
        'Zweck: slik at / for at (damit): Jeg skriver det ned, slik at jeg ikke glemmer det.'],
       table=(['Typ', 'Wort', 'Stellung'], [['Ursache', 'fordi / ettersom / siden', 'Nebensatz'], ['Ursache', 'på grunn av', '+ Substantiv'], ['Folge', 'derfor / dermed', 'Hauptsatz, Inversion'], ['Folge', 'så', 'Hauptsatz, keine Inversion'], ['Folge/Zweck', 'slik at / for at', 'Nebensatz']]),
       ex=[('Ettersom det var helligdag, var butikkene stengt.', 'Da Feiertag war, waren die Geschäfte geschlossen.'), ('Det var glatt. Derfor kjørte vi sakte.', 'Es war glatt. Deshalb fuhren wir langsam.'), ('Jeg satte på vekkerklokka, slik at jeg ikke skulle forsove meg.', 'Ich stellte den Wecker, damit ich nicht verschlafe.')],
       mistakes=[('Derfor vi kjørte sakte.', 'Derfor kjørte vi sakte.', 'V2 nach derfor.'), ('Det var kaldt, så gikk vi inn.', 'Det var kaldt, så vi gikk inn.', 'Nach «så» (also) keine Inversion.'), ('på grunn av det regnet', 'fordi det regnet / på grunn av regnet', 'på grunn av + Substantiv.')])
L.word('ettersom', 'da, weil (formell)', 'conjunction', 'Ettersom du er her, kan du hjelpe.', 'Da du hier bist, kannst du helfen.')
L.word('derfor', 'deshalb', 'adverb', 'Jeg var syk. Derfor kom jeg ikke.', 'Ich war krank. Deshalb kam ich nicht.')
L.word('dermed', 'somit, damit', 'adverb', 'Han vant, og dermed gikk laget videre.', 'Er gewann, und somit kam die Mannschaft weiter.')
L.word('følgelig', 'folglich', 'adverb', 'Prisene steg, og følgelig sank salget.', 'Die Preise stiegen, und folglich sank der Absatz.')
L.phrase('slik at', 'sodass, damit', 'Snakk høyt, slik at alle hører deg.', 'Sprich laut, damit alle dich hören.')
L.phrase('på grunn av', 'wegen', 'Skolen er stengt på grunn av storm.', 'Die Schule ist wegen Sturm geschlossen.')
L.noun('årsak', 'm', 'Ursache', 'årsaken', 'årsaker', 'årsakene', 'Hva er årsaken til problemet?', 'Was ist die Ursache des Problems?')
L.noun('følge', 'm', 'Folge', 'følgen', 'følger', 'følgene', 'Det fikk store følger.', 'Das hatte große Folgen.')
L.noun('helligdag', 'm', 'Feiertag', 'helligdagen', 'helligdager', 'helligdagene', 'I morgen er det helligdag.', 'Morgen ist Feiertag.')
L.verb('forsove seg', 'verschlafen', 'forsover seg', 'forsov seg', 'har forsovet seg', 'Jeg forsov meg i dag.', 'Ich habe heute verschlafen.')
L.examples([('Fergen ble innstilt på grunn av sterk vind.', 'Die Fähre wurde wegen starken Windes eingestellt.'), ('Siden du spør, skal jeg fortelle det.', 'Da du fragst, werde ich es erzählen.'),
            ('Strømprisene steg kraftig, og følgelig ble mange regninger høye.', 'Die Strompreise stiegen stark, und folglich wurden viele Rechnungen hoch.'), ('Jeg forsov meg, så jeg rakk ikke bussen.', 'Ich habe verschlafen, also habe ich den Bus nicht erreicht.'), ('Hun forklarte alt to ganger, slik at alle forsto.', 'Sie erklärte alles zweimal, sodass alle verstanden.')])
L.reading('Hvorfor kom ikke fergen?', [('I går ble flere fergesamband på Vestlandet innstilt.', 'Gestern wurden mehrere Fährverbindungen in Westnorwegen eingestellt.'),
                                       ('Årsaken var en kraftig storm som kom inn fra havet om natta.', 'Ursache war ein heftiger Sturm, der in der Nacht vom Meer hereinzog.'),
                                       ('Ettersom bølgene var opptil seks meter høye, var det for farlig å seile.', 'Da die Wellen bis zu sechs Meter hoch waren, war es zu gefährlich zu fahren.'),
                                       ('Mange pendlere kom derfor ikke på jobb, og flere skoler holdt stengt.', 'Viele Pendler kamen deshalb nicht zur Arbeit, und mehrere Schulen blieben geschlossen.'),
                                       ('Fergeselskapet sendte ut SMS til alle reisende, slik at de kunne planlegge på nytt.', 'Die Fährgesellschaft schickte SMS an alle Reisenden, damit sie neu planen konnten.')],
          [('Was war die Ursache?', ['Ein heftiger Sturm', 'Ein Streik', 'Technische Probleme'], 'Ein heftiger Sturm'),
           ('Wie hoch waren die Wellen?', ['Bis zu sechs Meter', 'Sechzig Zentimeter', 'Sechzehn Meter'], 'Bis zu sechs Meter'),
           ('Warum schickte die Gesellschaft SMS?', ['Damit Reisende neu planen konnten', 'Um sich zu entschuldigen', 'Um Werbung zu machen'], 'Damit Reisende neu planen konnten')])
L.cw('Det var glatt. ___ kjørte vi sakte.', 'Es war glatt. Deshalb fuhren wir langsam.', ['Derfor', 'Fordi', 'Slik at'], 'Derfor', 'B1-arsak-folge')
L.cw('Fergen ble innstilt på grunn ___ storm.', 'Die Fähre wurde wegen Sturm eingestellt.', ['av', 'for', 'til'], 'av', 'B1-arsak-folge')
L.cw('Det var kaldt, så vi ___ inn.', 'Es war kalt, also gingen wir hinein.', ['gikk', 'vi gikk', 'går'], 'gikk', 'B1-arsak-folge')
L.cw('___ det var helligdag, var alt stengt.', 'Da Feiertag war, war alles geschlossen.', ['Ettersom', 'Derfor', 'På grunn av'], 'Ettersom', 'B1-arsak-folge')
L.cw('Snakk høyt, slik ___ alle hører deg.', 'Sprich laut, damit alle dich hören.', ['at', 'som', 'om'], 'at', 'B1-arsak-folge')
L.cw('Hva er ___ til problemet?', 'Was ist die Ursache des Problems?', ['årsaken', 'følgen', 'grunn'], 'årsaken', 'B1-arsak-folge')
L.fix('Derfor jeg kom ikke.', 'Derfor kom jeg ikke.', 'order', 'V2 nach «derfor».', 'B1-arsak-folge')
L.fix('Jeg var trøtt, så gikk jeg tidlig.', 'Jeg var trøtt, så jeg gikk tidlig.', 'order', 'Nach «så» (also): keine Inversion.', 'B1-arsak-folge')
L.fix('Skolen er stengt på grunn av det stormer.', 'Skolen er stengt fordi det stormer.', 'word', 'Mit Nebensatz: fordi; på grunn av + Substantiv.', 'B1-arsak-folge')
L.mq('Det snødde. Toget var forsinket. (derfor)', ['Det snødde. Derfor var toget forsinket.', 'Det snødde, og derfor var toget forsinket.'], 'Verbinde mit «derfor».', 'derfor', 'B1-arsak-folge')
L.mq('Toget var forsinket fordi det snødde. (på grunn av)', ['Toget var forsinket på grunn av snø.', 'Toget var forsinket på grunn av snøen.', 'Toget var forsinket på grunn av snøværet.'], 'Formuliere mit «på grunn av».', 'på grunn av', 'B1-arsak-folge')
L.tno('Ich habe heute verschlafen.', ['Jeg forsov meg i dag.', 'Jeg har forsovet meg i dag.'], 'B1-arsak-folge')
L.tno('Die Schule ist wegen Sturm geschlossen.', ['Skolen er stengt på grunn av storm.', 'Skolen er stengt på grunn av stormen.'], 'B1-arsak-folge')
L.tno('Ich schreibe es auf, damit ich es nicht vergesse.', ['Jeg skriver det ned, slik at jeg ikke glemmer det.', 'Jeg skriver det ned slik at jeg ikke glemmer det.', 'Jeg skriver det ned, for at jeg ikke skal glemme det.'], 'B1-arsak-folge')
L.tde('Strømprisene steg kraftig, og følgelig ble mange regninger høye.', ['Die Strompreise stiegen stark, und folglich wurden viele Rechnungen hoch.'], 'B1-arsak-folge')
L.word_in('Ursache', 'årsak', None, 'B1-arsak-folge')
L.word_in('Folge', 'følge', None, 'B1-arsak-folge')
L.word_in('Feiertag', 'helligdag', None, 'B1-arsak-folge')
L.listen('Was passierte mit den Schulen?', 'Mange pendlere kom derfor ikke på jobb, og flere skoler holdt stengt.', ['Mehrere blieben geschlossen.', 'Sie begannen später.', 'Nichts.'], 'Mehrere blieben geschlossen.')
L.listen('Warum war das Fahren zu gefährlich?', 'Ettersom bølgene var opptil seks meter høye, var det for farlig å seile.', ['Wegen hoher Wellen', 'Wegen Nebel', 'Wegen Eis'], 'Wegen hoher Wellen')
L.dict('Ettersom det var helligdag, var butikkene stengt.', 'Da Feiertag war, waren die Geschäfte geschlossen.')
L.dict('Jeg forsov meg, så jeg rakk ikke bussen.', 'Ich habe verschlafen, also habe ich den Bus nicht erreicht.')
L.essay('Beschreibe ein Ereignis (Unwetter, Streik, Stromausfall, Krankheit) mit Ursachen und Folgen für dich und andere (80–100 Wörter). Benutze mindestens fünf verschiedene Ursache-/Folge-Wörter.',
        ['på grunn av', 'ettersom', 'derfor', 'så', 'slik at', 'følgelig'],
        'I fjor vinter hadde vi strømbrudd i tre dager på grunn av en kraftig storm. Ettersom alt i huset går på strøm, ble det fort kaldt. Vi kunne heller ikke lage mat, så vi grillet ute i snøen. Naboen hadde en vedovn, og derfor sov vi hos dem. Skolene var stengt, og følgelig måtte mange foreldre være hjemme. Etterpå kjøpte vi et lite aggregat, slik at vi er forberedt neste gang.',
        ['Ursache/Folge variiert.', 'Wortstellung nach derfor/så korrekt.'], minWords=80)
L.speak('Fergen ble innstilt på grunn av storm, og derfor kom vi for sent.', 'Die Fähre wurde wegen Sturm eingestellt, und deshalb kamen wir zu spät.')
L.save()

# ---------------- L03 Textverbinder ----------------
L = Lesson('B1-M11-L03', 'Dessuten, både … og, ikke bare … men også',
           ['Argumente und Informationen verknüpfen (dessuten, i tillegg, for det første)', 'Doppelkonjunktionen benutzen (både … og, verken … eller, enten … eller)', 'Einen Text logisch gliedern'], 'B1-M11-L02')
L.rule('B1-tekstbinding', 'Textverbinder und Doppelkonjunktionen',
       ['Hinzufügen (Adverb, V2!): dessuten (außerdem), i tillegg (zusätzlich), også, attpå til (obendrein): Dessuten er det billig.',
        'Aufzählen: for det første … for det andre … til slutt / for det tredje.',
        'Doppelkonjunktionen: både … og (sowohl … als auch), verken … eller (weder … noch), enten … eller (entweder … oder), ikke bare … men også (nicht nur … sondern auch).',
        'Verneinung mit «verken» ersetzt «ikke»: Jeg drikker verken kaffe eller te. (NICHT: ikke verken)',
        'Zusammenfassen: altså (also), med andre ord (mit anderen Worten), kort sagt (kurz gesagt), alt i alt (alles in allem).'],
       table=(['Deutsch', 'Norwegisch'], [['sowohl … als auch', 'både … og'], ['weder … noch', 'verken … eller'], ['entweder … oder', 'enten … eller'], ['nicht nur … sondern auch', 'ikke bare … men også'], ['außerdem', 'dessuten'], ['alles in allem', 'alt i alt']]),
       ex=[('Leiligheten er både lys og romslig.', 'Die Wohnung ist sowohl hell als auch geräumig.'), ('Han snakker verken norsk eller engelsk.', 'Er spricht weder Norwegisch noch Englisch.'), ('For det første er det for dyrt. For det andre har vi ikke tid.', 'Erstens ist es zu teuer. Zweitens haben wir keine Zeit.')],
       mistakes=[('Jeg liker ikke verken kaffe eller te.', 'Jeg liker verken kaffe eller te.', 'verken ersetzt ikke.'), ('Dessuten det er billig.', 'Dessuten er det billig.', 'V2 nach dessuten.'), ('både norsk og også engelsk', 'både norsk og engelsk', 'Kein «også» bei både … og.')])
L.word('dessuten', 'außerdem', 'adverb', 'Dessuten er det gratis.', 'Außerdem ist es kostenlos.')
L.phrase('i tillegg', 'zusätzlich, außerdem', 'I tillegg får du rabatt.', 'Zusätzlich bekommst du Rabatt.')
L.phrase('både … og', 'sowohl … als auch', 'Hun snakker både tysk og norsk.', 'Sie spricht sowohl Deutsch als auch Norwegisch.')
L.phrase('verken … eller', 'weder … noch', 'Vi har verken bil eller sykkel.', 'Wir haben weder Auto noch Fahrrad.')
L.phrase('enten … eller', 'entweder … oder', 'Vi kan enten ta buss eller gå.', 'Wir können entweder den Bus nehmen oder laufen.')
L.phrase('ikke bare … men også', 'nicht nur … sondern auch', 'Hun er ikke bare flink, men også snill.', 'Sie ist nicht nur tüchtig, sondern auch nett.')
L.phrase('alt i alt', 'alles in allem', 'Alt i alt var det en fin tur.', 'Alles in allem war es eine schöne Reise.')
L.phrase('med andre ord', 'mit anderen Worten', 'Med andre ord: Vi må spare.', 'Mit anderen Worten: Wir müssen sparen.')
L.adj('romslig', 'geräumig', 'romslig', 'romslige', 'en romslig leilighet', 'eine geräumige Wohnung')
L.examples([('Jobben er ikke bare godt betalt, men også spennende.', 'Die Stelle ist nicht nur gut bezahlt, sondern auch spannend.'), ('Enten kommer du nå, eller så går vi uten deg.', 'Entweder kommst du jetzt, oder wir gehen ohne dich.'),
            ('Hotellet lå sentralt. I tillegg var frokosten fantastisk.', 'Das Hotel lag zentral. Außerdem war das Frühstück fantastisch.'), ('Det regnet, og attpå til mistet vi bagasjen.', 'Es regnete, und obendrein verloren wir das Gepäck.'), ('Kort sagt: Det var en suksess.', 'Kurz gesagt: Es war ein Erfolg.')])
L.reading('Anmeldelse: Hotell Fjordutsikt', [('Vi bodde tre netter på Hotell Fjordutsikt i Balestrand.', 'Wir haben drei Nächte im Hotel Fjordutsikt in Balestrand gewohnt.'),
                                             ('For det første er beliggenheten fantastisk: Rommet hadde både balkong og utsikt over fjorden.', 'Erstens ist die Lage fantastisch: Das Zimmer hatte sowohl einen Balkon als auch Blick auf den Fjord.'),
                                             ('For det andre var personalet ikke bare hyggelig, men også veldig hjelpsomt.', 'Zweitens war das Personal nicht nur nett, sondern auch sehr hilfsbereit.'),
                                             ('Dessverre fantes det verken heis eller parkeringsplass. Dessuten var Wi-Fi-en treg.', 'Leider gab es weder einen Aufzug noch einen Parkplatz. Außerdem war das WLAN langsam.'),
                                             ('Alt i alt var oppholdet likevel verdt pengene. Vi kommer gjerne tilbake.', 'Alles in allem war der Aufenthalt trotzdem das Geld wert. Wir kommen gern wieder.')],
          [('Was hatte das Zimmer?', ['Balkon und Fjordblick', 'Nur Fjordblick', 'Eine Küche'], 'Balkon und Fjordblick'),
           ('Was fehlte im Hotel?', ['Aufzug und Parkplatz', 'Frühstück', 'WLAN'], 'Aufzug und Parkplatz'),
           ('Wie ist das Gesamturteil?', ['Positiv – das Geld wert', 'Negativ', 'Neutral, aber nie wieder'], 'Positiv – das Geld wert')])
L.cw('Leiligheten er ___ lys og romslig.', 'Die Wohnung ist sowohl hell als auch geräumig.', ['både', 'verken', 'enten'], 'både', 'B1-tekstbinding')
L.cw('Han snakker ___ norsk eller engelsk.', 'Er spricht weder Norwegisch noch Englisch.', ['verken', 'ikke verken', 'både'], 'verken', 'B1-tekstbinding')
L.cw('Vi kan ___ ta buss eller gå.', 'Wir können entweder den Bus nehmen oder laufen.', ['enten', 'både', 'verken'], 'enten', 'B1-tekstbinding')
L.cw('Hun er ikke bare flink, ___ også snill.', 'Sie ist nicht nur tüchtig, sondern auch nett.', ['men', 'og', 'eller'], 'men', 'B1-tekstbinding')
L.cw('Dessuten ___ det gratis.', 'Außerdem ist es kostenlos.', ['er', 'det er', 'var det'], 'er', 'B1-tekstbinding')
L.cw('Alt i ___ var det en fin tur.', 'Alles in allem war es eine schöne Reise.', ['alt', 'alle', 'allt'], 'alt', 'B1-tekstbinding')
L.cw('For det ___ er det for dyrt.', 'Erstens ist es zu teuer.', ['første', 'først', 'en'], 'første', 'B1-tekstbinding')
L.fix('Jeg spiser ikke verken kjøtt eller fisk.', 'Jeg spiser verken kjøtt eller fisk.', 'extra', '«verken» ersetzt «ikke».', 'B1-tekstbinding')
L.fix('I tillegg det var billig.', 'I tillegg var det billig.', 'order', 'V2 nach «i tillegg».', 'B1-tekstbinding')
L.mq('Hun spiller piano. Hun spiller også gitar. (både … og)', ['Hun spiller både piano og gitar.'], 'Verbinde mit «både … og».', 'både … og', 'B1-tekstbinding')
L.mq('Vi har ikke bil. Vi har ikke sykkel. (verken … eller)', ['Vi har verken bil eller sykkel.'], 'Verbinde mit «verken … eller».', 'verken … eller', 'B1-tekstbinding')
L.mq('Boka er spennende. Den er også lærerik. (ikke bare … men også)', ['Boka er ikke bare spennende, men også lærerik.'], 'Verbinde mit «ikke bare … men også».', 'ikke bare … men også', 'B1-tekstbinding')
L.tno('Er spricht sowohl Deutsch als auch Norwegisch.', ['Han snakker både tysk og norsk.'], 'B1-tekstbinding')
L.tno('Wir haben weder Zeit noch Geld.', ['Vi har verken tid eller penger.'], 'B1-tekstbinding')
L.tno('Mit anderen Worten: Wir müssen sparen.', ['Med andre ord: Vi må spare.', 'Med andre ord må vi spare.'], 'B1-tekstbinding')
L.tde('Det regnet, og attpå til mistet vi bagasjen.', ['Es regnete, und obendrein verloren wir das Gepäck.', 'Es regnete, und dazu verloren wir noch das Gepäck.'], 'B1-tekstbinding')
L.word_in('außerdem', 'dessuten', None, 'B1-tekstbinding')
L.word_in('geräumig', 'romslig', None, 'B1-tekstbinding')
L.word_in('alles in allem', 'alt i alt', None, 'B1-tekstbinding')
L.listen('Wie war das Personal?', 'For det andre var personalet ikke bare hyggelig, men også veldig hjelpsomt.', ['Nett und hilfsbereit', 'Unfreundlich', 'Kaum da'], 'Nett und hilfsbereit')
L.listen('Kommen die Gäste wieder?', 'Alt i alt var oppholdet likevel verdt pengene. Vi kommer gjerne tilbake.', ['Ja, gern', 'Nein', 'Vielleicht'], 'Ja, gern')
L.dict('Leiligheten er både lys og romslig.', 'Die Wohnung ist sowohl hell als auch geräumig.')
L.dict('Jobben er ikke bare godt betalt, men også spennende.', 'Die Stelle ist nicht nur gut bezahlt, sondern auch spannend.')
L.essay('Schreibe eine Bewertung (Restaurant, Hotel, Kurs, Film) mit klarer Gliederung: For det første … For det andre … Dessuten … Alt i alt … (80–100 Wörter, mindestens zwei Doppelkonjunktionen).',
        ['for det første', 'for det andre', 'dessuten', 'både … og', 'verken … eller', 'alt i alt'],
        'Forrige helg spiste vi på restauranten «Havet» i Bergen. For det første var maten fantastisk: Fisken var både fersk og perfekt tilberedt. For det andre var servitøren ikke bare rask, men også veldig morsom. Dessuten hadde vi utsikt over Bryggen. Det eneste negative var at det verken fantes vegetarretter eller barnemeny. Prisene var dessuten ganske høye. Alt i alt anbefaler vi restauranten, men den passer best for en spesiell anledning.',
        ['Klare Gliederung.', 'Doppelkonjunktionen korrekt.', 'V2 nach Adverbien.'], minWords=80)
L.speak('Hotellet var både billig og sentralt, og dessuten var frokosten god.', 'Das Hotel war sowohl billig als auch zentral, und außerdem war das Frühstück gut.')
L.save()
