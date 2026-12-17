import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 da / når / etter at ----------------
L = Lesson('B1-M18-L01', 'Da det skjedde: Ereignisse erzählen',
           ['da und når in der Vergangenheit sicher unterscheiden', 'Abläufe mit etter at, før, mens, idet ordnen', 'Ein Ereignis zusammenhängend erzählen'], 'B1-M17-L03')
L.rule('B1-da-naar', 'da – når – etter at – idet',
       ['da = als (EINMALIGES Ereignis in der Vergangenheit): Da jeg kom hjem, var alle borte.',
        'når = wenn/immer wenn (Gegenwart, Zukunft, WIEDERHOLT in der Vergangenheit): Når jeg kom hjem, var mamma alltid der.',
        'når? = wann? (Frage): Når kom du?',
        'etter at + Plusquamperfekt/Präteritum: Etter at vi hadde spist, gikk vi en tur.',
        'før = bevor: Før vi dro, låste vi døra. – mens = während: Mens jeg lagde mat, ringte telefonen.',
        'idet = in dem Moment, als (schriftlich): Idet jeg gikk ut, begynte det å regne.',
        'Nebensatz vorne → Hauptsatz beginnt mit dem Verb: Da jeg kom, SA hun …'],
       table=(['Konjunktion', 'Bedeutung', 'Beispiel'], [['da', 'als (einmal)', 'Da jeg var 10, flyttet vi.'], ['når', 'wenn / immer wenn', 'Når det regnet, satt vi inne.'], ['etter at', 'nachdem', 'Etter at hun hadde gått, …'], ['før', 'bevor', 'Før vi spiste, …'], ['mens', 'während', 'Mens han sov, …'], ['idet', 'in dem Moment, als', 'Idet døra åpnet seg, …']]),
       ex=[('Da jeg var liten, bodde vi på landet.', 'Als ich klein war, wohnten wir auf dem Land.'), ('Når vi var på hytta, badet vi hver dag.', 'Wenn wir auf der Hütte waren, badeten wir jeden Tag.'), ('Etter at vi hadde spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.')],
       mistakes=[('Når jeg kom til Norge i 2019, …', 'Da jeg kom til Norge i 2019, …', 'Einmalig in der Vergangenheit → da.'), ('Da jeg var syk, blir jeg hjemme. (immer)', 'Når jeg er syk, blir jeg hjemme.', 'Gegenwart/wiederholt → når.'), ('Etter at vi spiste, vi gikk.', 'Etter at vi hadde spist, gikk vi.', 'Plusquamperfekt + Inversion.')])
L.word('da', 'als (einmalig, Vergangenheit)', 'konj', 'Da jeg så ham, begynte jeg å le.', 'Als ich ihn sah, fing ich an zu lachen.')
L.word('idet', 'in dem Moment, als', 'konj', 'Idet toget kjørte, kom han løpende.', 'In dem Moment, als der Zug abfuhr, kam er angerannt.')
L.verb('skje', 'geschehen, passieren', 'skjer', 'skjedde', 'har skjedd', 'Hva skjedde i går?', 'Was ist gestern passiert?')
L.verb('oppleve', 'erleben', 'opplever', 'opplevde', 'har opplevd', 'Vi opplevde mye på reisen.', 'Wir haben auf der Reise viel erlebt.')
L.noun('hendelse', 'm', 'Ereignis, Vorfall', 'hendelsen', 'hendelser', 'hendelsene', 'Politiet undersøker hendelsen.', 'Die Polizei untersucht den Vorfall.')
L.noun('ulykke', 'm', 'Unfall; Unglück', 'ulykken', 'ulykker', 'ulykkene', 'Det skjedde en ulykke på E6.', 'Auf der E6 ist ein Unfall passiert.')
L.noun('vitne', 'n', 'Zeuge, Zeugin', 'vitnet', 'vitner', 'vitnene', 'Var det noen vitner?', 'Gab es Zeugen?')
L.phrase('plutselig', 'plötzlich', 'Plutselig gikk strømmen.', 'Plötzlich fiel der Strom aus.')
L.phrase('med en gang', 'sofort', 'Vi ringte politiet med en gang.', 'Wir riefen sofort die Polizei.')
L.phrase('til slutt', 'schließlich, am Ende', 'Til slutt kom bussen.', 'Schließlich kam der Bus.')
L.examples([('Da jeg kom til Norge, kunne jeg ikke et ord norsk.', 'Als ich nach Norwegen kam, konnte ich kein Wort Norwegisch.'), ('Hver gang det snødde, laget vi snømann.', 'Jedes Mal, wenn es schneite, bauten wir einen Schneemann.'),
            ('Mens vi ventet på bussen, begynte det å hagle.', 'Während wir auf den Bus warteten, fing es an zu hageln.'), ('Før hun dro, skrev hun en lapp.', 'Bevor sie ging, schrieb sie einen Zettel.'), ('Idet jeg låste døra, hørte jeg et smell.', 'In dem Moment, als ich die Tür abschloss, hörte ich einen Knall.')])
L.reading('En uvanlig morgen', [('Det var en helt vanlig tirsdag da det skjedde.', 'Es war ein ganz normaler Dienstag, als es passierte.'),
                                ('Mens jeg sto på holdeplassen og ventet på bussen, hørte jeg plutselig et høyt smell.', 'Während ich an der Haltestelle stand und auf den Bus wartete, hörte ich plötzlich einen lauten Knall.'),
                                ('Idet jeg snudde meg, så jeg at en bil hadde kjørt inn i en lyktestolpe.', 'In dem Moment, als ich mich umdrehte, sah ich, dass ein Auto gegen eine Laterne gefahren war.'),
                                ('Etter at jeg hadde sjekket at sjåføren var ok, ringte jeg 113.', 'Nachdem ich geprüft hatte, dass es dem Fahrer gut ging, rief ich 113 an.'),
                                ('Ambulansen kom etter ti minutter, og til slutt måtte jeg forklare alt til politiet som vitne.', 'Der Krankenwagen kam nach zehn Minuten, und am Ende musste ich der Polizei als Zeuge alles erklären.'),
                                ('Da jeg endelig kom på jobb, var klokka elleve.', 'Als ich endlich zur Arbeit kam, war es elf Uhr.')],
          [('Was hörte die Person an der Haltestelle?', ['Einen lauten Knall', 'Eine Sirene', 'Einen Schrei'], 'Einen lauten Knall'),
           ('Welche Nummer rief sie an?', ['113 (Notarzt)', '112 (Polizei)', '110 (Feuerwehr)'], '113 (Notarzt)'),
           ('Wann kam sie zur Arbeit?', ['Um elf Uhr', 'Um acht Uhr', 'Gar nicht'], 'Um elf Uhr')])
L.cw('___ jeg var ti år, flyttet vi til Oslo.', 'Als ich zehn Jahre alt war, zogen wir nach Oslo.', ['Da', 'Når', 'Mens'], 'Da', 'B1-da-naar')
L.cw('___ det regnet, satt vi alltid inne og spilte kort.', 'Wenn es regnete, saßen wir immer drinnen und spielten Karten.', ['Når', 'Da', 'Idet'], 'Når', 'B1-da-naar')
L.cw('___ kommer du hjem i kveld?', 'Wann kommst du heute Abend nach Hause?', ['Når', 'Da', 'Etter at'], 'Når', 'B1-da-naar')
L.cw('Etter at vi ___ spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['hadde', 'har', 'hade'], 'hadde', 'B1-da-naar')
L.cw('___ jeg lagde mat, ringte telefonen.', 'Während ich kochte, klingelte das Telefon.', ['Mens', 'Før', 'Da når'], 'Mens', 'B1-da-naar')
L.cw('Hva ___ i går?', 'Was ist gestern passiert?', ['skjedde', 'skjer', 'skjedd'], 'skjedde', 'B1-da-naar')
L.pick('«Als ich 2019 nach Norwegen kam …»', ['Da jeg kom til Norge i 2019 …', 'Når jeg kom til Norge i 2019 …', 'Mens jeg kom til Norge i 2019 …'], 'Da jeg kom til Norge i 2019 …', prompt='Übersetzung', rule='B1-da-naar')
L.pick('«Immer wenn wir Oma besuchten, bekamen wir Waffeln.»', ['Når vi besøkte bestemor, fikk vi vafler.', 'Da vi besøkte bestemor, fikk vi vafler.', 'Idet vi besøkte bestemor, fikk vi vafler.'], 'Når vi besøkte bestemor, fikk vi vafler.', prompt='Übersetzung', rule='B1-da-naar')
L.fix('Når jeg traff ham første gang, var jeg 20.', 'Da jeg traff ham første gang, var jeg 20.', 'word', 'Einmalig → da.', 'B1-da-naar')
L.fix('Da jeg kom hjem, jeg så at døra var åpen.', 'Da jeg kom hjem, så jeg at døra var åpen.', 'order', 'Nach Nebensatz: Verb zuerst.', 'B1-da-naar')
L.fix('Etter at hun har gått, ringte han.', 'Etter at hun hadde gått, ringte han.', 'form', 'Vorzeitigkeit in der Vergangenheit: Plusquamperfekt.', 'B1-da-naar')
L.tense('Hva skjer?', 'Präteritum', ['Hva skjedde?'], 'B1-da-naar')
L.tense('Vi opplever mye.', 'Perfekt', ['Vi har opplevd mye.'], 'B1-da-naar')
L.tno('Als ich klein war, wohnten wir auf dem Land.', ['Da jeg var liten, bodde vi på landet.'], 'B1-da-naar')
L.tno('Bevor sie ging, schrieb sie einen Zettel.', ['Før hun gikk, skrev hun en lapp.', 'Før hun dro, skrev hun en lapp.'], 'B1-da-naar')
L.tno('Plötzlich fiel der Strom aus.', ['Plutselig gikk strømmen.'], 'B1-da-naar')
L.tde('Idet jeg låste døra, hørte jeg et smell.', ['In dem Moment, als ich die Tür abschloss, hörte ich einen Knall.', 'Gerade als ich die Tür abschloss, hörte ich einen Knall.'], 'B1-da-naar')
L.word_in('Zeuge', 'vitne', None, 'B1-da-naar')
L.word_in('Unfall', 'ulykke', None, 'B1-da-naar')
L.word_in('Ereignis', 'hendelse', None, 'B1-da-naar')
L.listen('Was sah die Person, als sie sich umdrehte?', 'Idet jeg snudde meg, så jeg at en bil hadde kjørt inn i en lyktestolpe.', ['Ein Auto an einer Laterne', 'Einen Bus', 'Einen Radfahrer'], 'Ein Auto an einer Laterne')
L.listen('Wann kam der Krankenwagen?', 'Ambulansen kom etter ti minutter.', ['Nach zehn Minuten', 'Nach einer Stunde', 'Sofort'], 'Nach zehn Minuten')
L.dict('Da jeg kom til Norge, kunne jeg ikke et ord norsk.', 'Als ich nach Norwegen kam, konnte ich kein Wort Norwegisch.')
L.dict('Etter at vi hadde spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.')
L.retell('Erzähle die Geschichte «En uvanlig morgen» aus der Sicht des Autofahrers (6–8 Sätze). Benutze da, mens, idet, etter at und til slutt.',
          ['da', 'mens', 'idet', 'etter at', 'til slutt'],
          'Det var tirsdag morgen, og jeg var sent ute. Mens jeg kjørte gjennom sentrum, så jeg på telefonen et øyeblikk. Idet jeg så opp igjen, var lyktestolpen rett foran meg. Da bilen stoppet, var jeg i sjokk. En dame fra holdeplassen kom løpende. Etter at hun hadde spurt om jeg var ok, ringte hun ambulansen. Til slutt måtte jeg forklare alt til politiet. Jeg har lært at man aldri skal bruke telefonen når man kjører.',
          ['Konjunktionen korrekt.', 'Zeiten logisch.'])
L.speak('Da jeg kom hjem, hadde alle allerede spist.', 'Als ich nach Hause kam, hatten alle schon gegessen.')
L.save()

# ---------------- L02 Partizipien als Adjektive ----------------
L = Lesson('B1-M18-L02', 'Imponert og skuffet: Eindrücke',
           ['Gefühle und Eindrücke mit Partizipien beschreiben (imponert, skuffet, overrasket)', 'Das Partizip Präsens (-ende) als Adjektiv benutzen', 'Partizipien richtig beugen'], 'B1-M18-L01')
L.rule('B1-partisipp-adj', 'Partizipien als Adjektive',
       ['Partizip Präsens -ende = wirkt so (aktiv): spennende (spannend), imponerende (beeindruckend), skuffende (enttäuschend), overraskende, irriterende. Unveränderlich: en spennende film, et spennende spill, spennende bøker.',
        'Partizip Perfekt = man fühlt sich so (passiv): imponert, skuffet, overrasket, irritert, interessert.',
        'Partizip Perfekt auf -et: unverändert im Neutrum, Plural/bestimmt -ede ODER -a: skuffet – skuffede. En skuffet kunde, skuffede kunder.',
        'Partizip Perfekt auf -t/-d: Plural -e: imponert → imponerte, forelsket → forelskede, kjent → kjente.',
        'Unterschied: Filmen var skuffende. (Der Film enttäuschte.) – Jeg var skuffet. (Ich war enttäuscht.)'],
       table=(['-ende (wirkt so)', 'Partizip (fühlt sich so)', 'Plural'], [['spennende', 'spent', 'spente'], ['imponerende', 'imponert', 'imponerte'], ['skuffende', 'skuffet', 'skuffede'], ['overraskende', 'overrasket', 'overraskede'], ['irriterende', 'irritert', 'irriterte']]),
       ex=[('Utsikten var imponerende.', 'Die Aussicht war beeindruckend.'), ('Vi var imponerte over utsikten.', 'Wir waren von der Aussicht beeindruckt.'), ('Resultatet var skuffende, og spillerne var skuffede.', 'Das Ergebnis war enttäuschend, und die Spieler waren enttäuscht.')],
       mistakes=[('Jeg var skuffende.', 'Jeg var skuffet.', 'Gefühl der Person → Partizip Perfekt.'), ('spennendt', 'spennende', '-ende ist unveränderlich.'), ('Vi var imponert.', 'Vi var imponerte.', 'Plural -e.')])
L.adj('spennende', 'spannend', 'spennende', 'spennende', 'Det var en spennende kamp.', 'Es war ein spannendes Spiel.')
L.adj('imponerende', 'beeindruckend', 'imponerende', 'imponerende', 'Fjorden er imponerende.', 'Der Fjord ist beeindruckend.')
L.adj('imponert', 'beeindruckt', 'imponert', 'imponerte', 'Jeg er imponert over norsken din.', 'Ich bin von deinem Norwegisch beeindruckt.')
L.adj('skuffet', 'enttäuscht', 'skuffet', 'skuffede', 'Hun var skuffet over resultatet.', 'Sie war vom Ergebnis enttäuscht.')
L.adj('overrasket', 'überrascht', 'overrasket', 'overraskede', 'Vi ble overrasket over hvor varmt det var.', 'Wir waren überrascht, wie warm es war.')
L.adj('irritert', 'genervt', 'irritert', 'irriterte', 'Han ble irritert på naboen.', 'Er ärgerte sich über den Nachbarn.')
L.adj('overveldet', 'überwältigt', 'overveldet', 'overveldede', 'Jeg var helt overveldet.', 'Ich war völlig überwältigt.')
L.noun('forventning', 'm', 'Erwartung', 'forventningen', 'forventninger', 'forventningene', 'Forventningene var høye.', 'Die Erwartungen waren hoch.')
L.noun('utsikt', 'm', 'Aussicht', 'utsikten', 'utsikter', 'utsiktene', 'Utsikten fra toppen er fantastisk.', 'Die Aussicht vom Gipfel ist fantastisch.')
L.phrase('gjøre inntrykk på', 'Eindruck machen auf', 'Byen gjorde stort inntrykk på oss.', 'Die Stadt hat großen Eindruck auf uns gemacht.')
L.examples([('Konserten var overraskende god.', 'Das Konzert war überraschend gut.'), ('De overraskede gjestene begynte å le.', 'Die überraschten Gäste fingen an zu lachen.'),
            ('Det er irriterende når toget er forsinket.', 'Es ist ärgerlich, wenn der Zug verspätet ist.'), ('Vi var overveldet av all maten.', 'Wir waren von dem vielen Essen überwältigt.'), ('Nordlyset gjorde et sterkt inntrykk på barna.', 'Das Nordlicht hat die Kinder stark beeindruckt.')])
L.dialog('Etter turen til Preikestolen', 'Zwei Freunde erzählen von einem Ausflug.', ('Karin', 'Jonas'), [
    ('A', 'Hvordan var turen til Preikestolen?', 'Wie war der Ausflug zum Preikestolen?'),
    ('B', 'Utsikten var helt imponerende! Jeg var overveldet.', 'Die Aussicht war absolut beeindruckend! Ich war überwältigt.'),
    ('A', 'Var det mange folk der?', 'Waren viele Leute dort?'),
    ('B', 'Ja, det var litt irriterende. Hundrevis av turister på toppen.', 'Ja, das war etwas nervig. Hunderte Touristen auf dem Gipfel.'),
    ('A', 'Og hvordan gikk det med barna?', 'Und wie lief es mit den Kindern?'),
    ('B', 'De var overraskende sprekere enn oss! Vi var ganske imponerte.', 'Sie waren überraschend fitter als wir! Wir waren ziemlich beeindruckt.')])
L.cw('Filmen var veldig ___.', 'Der Film war sehr spannend.', ['spennende', 'spent', 'spennendt'], 'spennende', 'B1-partisipp-adj')
L.cw('Jeg var ___ over resultatet.', 'Ich war vom Ergebnis enttäuscht.', ['skuffet', 'skuffende', 'skuffede'], 'skuffet', 'B1-partisipp-adj')
L.cw('Vi var ___ over utsikten.', 'Wir waren von der Aussicht beeindruckt.', ['imponerte', 'imponerende', 'imponert'], 'imponerte', 'B1-partisipp-adj')
L.cw('Det er ___ når bussen er sen.', 'Es ist ärgerlich, wenn der Bus spät ist.', ['irriterende', 'irritert', 'irriterte'], 'irriterende', 'B1-partisipp-adj')
L.cw('De ___ kundene klaget.', 'Die enttäuschten Kunden beschwerten sich.', ['skuffede', 'skuffet', 'skuffende'], 'skuffede', 'B1-partisipp-adj')
L.cw('Resultatet var ___ godt.', 'Das Ergebnis war überraschend gut.', ['overraskende', 'overrasket', 'overraskede'], 'overraskende', 'B1-partisipp-adj')
L.adjf('skuffet – Plural', 'Partizip auf -et', ['skuffede', 'skuffa'], 'B1-partisipp-adj')
L.adjf('imponert – Plural', 'Partizip auf -t', ['imponerte'], 'B1-partisipp-adj')
L.adjf('spennende – Plural', 'Partizip Präsens', ['spennende'], 'B1-partisipp-adj')
L.fix('Jeg var veldig skuffende.', 'Jeg var veldig skuffet.', 'form', 'Gefühl der Person → skuffet.', 'B1-partisipp-adj')
L.fix('Boka var interessert.', 'Boka var interessant.', 'word', 'Die Sache wirkt → interessant.', 'B1-partisipp-adj')
L.fix('Vi var veldig imponerende over norsken hans.', 'Vi var veldig imponerte over norsken hans.', 'form', 'Gefühl der Personen → imponert, Plural imponerte.', 'B1-partisipp-adj')
L.tno('Die Aussicht war beeindruckend.', ['Utsikten var imponerende.'], 'B1-partisipp-adj')
L.tno('Wir waren überrascht.', ['Vi var overrasket.', 'Vi var overraskede.', 'Vi ble overrasket.'], 'B1-partisipp-adj')
L.tno('Das hat mich stark beeindruckt.', ['Det gjorde et sterkt inntrykk på meg.', 'Det imponerte meg veldig.'], 'B1-partisipp-adj')
L.tde('De overraskede gjestene begynte å le.', ['Die überraschten Gäste fingen an zu lachen.', 'Die überraschten Gäste begannen zu lachen.'], 'B1-partisipp-adj')
L.word_in('Aussicht', 'utsikt', None, 'B1-partisipp-adj')
L.word_in('überwältigt', 'overveldet', None, 'B1-partisipp-adj')
L.word_in('genervt', 'irritert', None, 'B1-partisipp-adj')
L.listen('Wie war die Aussicht?', 'Utsikten var helt imponerende!', ['Beeindruckend', 'Enttäuschend', 'Neblig'], 'Beeindruckend')
L.listen('Was war nervig?', 'Hundrevis av turister på toppen.', ['Viele Touristen', 'Das Wetter', 'Der lange Weg'], 'Viele Touristen')
L.dict('Utsikten var imponerende.', 'Die Aussicht war beeindruckend.')
L.dict('Resultatet var skuffende, og spillerne var skuffede.', 'Das Ergebnis war enttäuschend, und die Spieler waren enttäuscht.')
L.describe('Beschreibe ein Erlebnis (Konzert, Reise, Fest, Spiel), das dich beeindruckt oder enttäuscht hat (6–8 Sätze). Benutze mindestens drei Wörter auf -ende und drei Partizipien (imponert, skuffet …).',
           ['spennende', 'imponerende', 'overraskende', 'imponert', 'skuffet', 'overrasket'],
           'I fjor sommer var jeg på en konsert med Aurora i Bergen. Jeg hadde gledet meg lenge, og forventningene var høye. Konserten begynte litt skuffende, for lyden var dårlig de første ti minuttene. Mange var irriterte og ropte. Men så ble alt bedre. Stemmen hennes var imponerende, og lysshowet var helt overveldende. Jeg ble overrasket over hvor nær scenen vi fikk stå. Etterpå var vi alle imponerte og glade – en spennende kveld jeg aldri glemmer.',
           ['-ende vs. Partizip korrekt.', 'Formen korrekt.'])
L.speak('Utsikten var imponerende, og vi var helt overveldet.', 'Die Aussicht war beeindruckend, und wir waren völlig überwältigt.')
L.save()

# ---------------- L03 Sinneseindrücke ----------------
L = Lesson('B1-M18-L03', 'Det ser ut som …: Sinneseindrücke',
           ['Sinneseindrücke mit se ut, høres ut, lukte, smake, føles beschreiben', 'Vermutungen mit virke und se ut til å ausdrücken', 'Orte und Menschen anschaulich beschreiben'], 'B1-M18-L02')
L.rule('B1-sanseverb', 'Sinnesverben',
       ['se ut = aussehen: Du ser sliten ut. (Adjektiv vor ut!) – Det ser ut som et slott. – Det ser ut som om det blir regn.',
        'høres ut = klingen: Det høres bra ut! – Det høres ut som en god idé.',
        'lukte = riechen (nach): Det lukter godt. – Det lukter brent. – Det lukter av kaffe.',
        'smake = schmecken (nach): Suppa smaker godt. – Det smaker av hvitløk.',
        'føles = sich anfühlen: Det føles rart. – Stoffet føles mykt.',
        'virke = wirken, scheinen: Hun virker trøtt. – Han virker å være fornøyd. – se ut til å = scheinen zu: Det ser ut til å bli fint vær.'],
       table=(['Sinn', 'Verb', 'Beispiel'], [['Sehen', 'se … ut', 'Du ser glad ut.'], ['Hören', 'høres … ut', 'Det høres spennende ut.'], ['Riechen', 'lukte (av)', 'Det lukter av bål.'], ['Schmecken', 'smake (av)', 'Det smaker av kanel.'], ['Fühlen', 'føles', 'Det føles kaldt.']]),
       ex=[('Du ser sliten ut. Har du sovet dårlig?', 'Du siehst müde aus. Hast du schlecht geschlafen?'), ('Det høres ut som en god plan.', 'Das klingt nach einem guten Plan.'), ('Det lukter av nybakt brød her.', 'Hier riecht es nach frisch gebackenem Brot.')],
       mistakes=[('Du ser ut sliten.', 'Du ser sliten ut.', 'Adjektiv zwischen se und ut.'), ('Det lukter som kaffe.', 'Det lukter av kaffe.', 'lukte av.'), ('Det høres godt.', 'Det høres godt ut.', 'høres … ut.')])
L.verb('se ut', 'aussehen', 'ser ut', 'så ut', 'har sett ut', 'Hvordan ser han ut?', 'Wie sieht er aus?')
L.verb('høres ut', 'klingen', 'høres ut', 'hørtes ut', 'har hørtes ut', 'Det hørtes rart ut.', 'Das klang seltsam.')
L.verb('lukte', 'riechen', 'lukter', 'luktet', 'har luktet', 'Det lukter godt på kjøkkenet.', 'In der Küche riecht es gut.')
L.verb('smake', 'schmecken; probieren', 'smaker', 'smakte', 'har smakt', 'Vil du smake?', 'Willst du probieren?')
L.verb('føles', 'sich anfühlen', 'føles', 'føltes', 'har føltes', 'Det føles godt å være hjemme.', 'Es fühlt sich gut an, zu Hause zu sein.')
L.verb('virke', 'wirken, scheinen', 'virker', 'virket', 'har virket', 'Han virker hyggelig.', 'Er wirkt nett.')
L.adj('brent', 'verbrannt', 'brent', 'brente', 'Det lukter brent!', 'Es riecht verbrannt!')
L.adj('myk', 'weich', 'mykt', 'myke', 'Genseren er myk.', 'Der Pullover ist weich.')
L.noun('lukt', 'm', 'Geruch', 'lukten', 'lukter', 'luktene', 'Jeg elsker lukten av regn.', 'Ich liebe den Geruch von Regen.')
L.noun('smak', 'm', 'Geschmack', 'smaken', 'smaker', 'smakene', 'Smaken er litt sterk.', 'Der Geschmack ist etwas scharf.')
L.examples([('Huset ser ut som det er hundre år gammelt.', 'Das Haus sieht aus, als wäre es hundert Jahre alt.'), ('Det ser ut til å bli regn i morgen.', 'Es sieht so aus, als würde es morgen regnen.'),
            ('Kaffen smaker litt bittert.', 'Der Kaffee schmeckt etwas bitter.'), ('Det føltes rart å komme tilbake etter så mange år.', 'Es fühlte sich seltsam an, nach so vielen Jahren zurückzukommen.'), ('Den nye kollegaen virker veldig flink.', 'Die neue Kollegin wirkt sehr tüchtig.')])
L.reading('Julemarkedet på Røros', [('Når man kommer til Røros i desember, føles det som å gå inn i et julekort.', 'Wenn man im Dezember nach Røros kommt, fühlt es sich an, als würde man in eine Weihnachtskarte gehen.'),
                                     ('De gamle trehusene ser ut som de er fra et eventyr, og alt er dekket av snø.', 'Die alten Holzhäuser sehen aus wie aus einem Märchen, und alles ist mit Schnee bedeckt.'),
                                     ('Overalt lukter det av bål, kanel og gløgg.', 'Überall riecht es nach Lagerfeuer, Zimt und Glühwein.'),
                                     ('Det høres ut som hele byen synger, for det er kor og musikk i nesten hver gate.', 'Es klingt, als würde die ganze Stadt singen, denn es gibt in fast jeder Straße Chöre und Musik.'),
                                     ('Det er ofte minus tjue grader, men turistene virker ikke å bry seg.', 'Es sind oft minus zwanzig Grad, aber die Touristen scheinen sich nicht darum zu kümmern.'),
                                     ('Reinsdyrpølsene smaker fantastisk etter en lang dag i kulda.', 'Die Rentierwürste schmecken nach einem langen Tag in der Kälte fantastisch.')],
          [('Wonach riecht es auf dem Markt?', ['Lagerfeuer, Zimt und Glühwein', 'Fisch und Meer', 'Blumen'], 'Lagerfeuer, Zimt und Glühwein'),
           ('Wie kalt ist es oft?', ['Minus zwanzig Grad', 'Null Grad', 'Minus fünf Grad'], 'Minus zwanzig Grad'),
           ('Was schmeckt fantastisch?', ['Rentierwürste', 'Lachs', 'Waffeln'], 'Rentierwürste')])
L.cw('Du ser sliten ___.', 'Du siehst müde aus.', ['ut', 'av', 'som'], 'ut', 'B1-sanseverb')
L.cw('Det lukter ___ kaffe.', 'Es riecht nach Kaffee.', ['av', 'som', 'på'], 'av', 'B1-sanseverb')
L.cw('Det høres bra ___!', 'Das klingt gut!', ['ut', 'av', 'på'], 'ut', 'B1-sanseverb')
L.cw('Suppa ___ av hvitløk.', 'Die Suppe schmeckt nach Knoblauch.', ['smaker', 'lukter', 'føles'], 'smaker', 'B1-sanseverb')
L.cw('Det ___ rart å være tilbake.', 'Es fühlt sich seltsam an, zurück zu sein.', ['føles', 'høres', 'ser'], 'føles', 'B1-sanseverb')
L.cw('Han ___ hyggelig.', 'Er wirkt nett.', ['virker', 'lukter', 'smaker'], 'virker', 'B1-sanseverb')
L.build('Du siehst glücklich aus.', 'Du ser glad ut .', ['ut glad'], 'B1-sanseverb')
L.build('Das klingt nach einer guten Idee.', 'Det høres ut som en god idé .', ['av'], 'B1-sanseverb')
L.build('Es scheint schönes Wetter zu werden.', 'Det ser ut til å bli fint vær .', ['som'], 'B1-sanseverb')
L.fix('Du ser ut trøtt.', 'Du ser trøtt ut.', 'order', 'Adjektiv zwischen se und ut.', 'B1-sanseverb')
L.fix('Det lukter som bål.', 'Det lukter av bål.', 'preposition', 'lukte av.', 'B1-sanseverb')
L.fix('Det høres spennende.', 'Det høres spennende ut.', 'missing', 'høres … ut.', 'B1-sanseverb')
L.vconj('se ut – Präteritum', 'unregelmäßig', ['så ut'], 'B1-sanseverb')
L.vconj('høres ut – Präteritum', 's-Verb', ['hørtes ut'], 'B1-sanseverb')
L.tno('Hier riecht es nach frisch gebackenem Brot.', ['Det lukter av nybakt brød her.', 'Her lukter det av nybakt brød.', 'Her lukter det nybakt brød.'], 'B1-sanseverb')
L.tno('Wie sieht sie aus?', ['Hvordan ser hun ut?'], 'B1-sanseverb')
L.tno('Es riecht verbrannt!', ['Det lukter brent!'], 'B1-sanseverb')
L.tde('Den nye kollegaen virker veldig flink.', ['Die neue Kollegin wirkt sehr tüchtig.', 'Der neue Kollege wirkt sehr tüchtig.'], 'B1-sanseverb')
L.word_in('Geruch', 'lukt', None, 'B1-sanseverb')
L.word_in('Geschmack', 'smak', None, 'B1-sanseverb')
L.word_in('weich', 'myk', None, 'B1-sanseverb')
L.listen('Wie sehen die Holzhäuser aus?', 'De gamle trehusene ser ut som de er fra et eventyr.', ['Wie aus einem Märchen', 'Ganz modern', 'Kaputt'], 'Wie aus einem Märchen')
L.listen('Was gibt es in fast jeder Straße?', 'Det er kor og musikk i nesten hver gate.', ['Chöre und Musik', 'Restaurants', 'Weihnachtsbäume'], 'Chöre und Musik')
L.dict('Du ser sliten ut. Har du sovet dårlig?', 'Du siehst müde aus. Hast du schlecht geschlafen?')
L.dict('Overalt lukter det av bål og kanel.', 'Überall riecht es nach Lagerfeuer und Zimt.')
L.describe('Beschreibe einen Ort, den du liebst (Markt, Strand, Küche deiner Großmutter …), mit allen Sinnen (6–8 Sätze). Benutze se ut, høres ut, lukte, smake, føles und virke.',
           ['ser ut', 'høres ut', 'lukter av', 'smaker', 'føles', 'virker'],
           'Kjøkkenet til bestemor ser ut som det gjorde for femti år siden, med blå skap og et gammelt trebord. Når jeg kommer inn, lukter det alltid av kaffe og nybakte boller. Radioen står på, og det høres ut som en gammel film. Bollene smaker av kardemomme og smør. Stolen er hard, men det føles likevel som det mest komfortable stedet i verden. Bestemor virker alltid rolig, selv når hele familien er der. Der føler jeg meg hjemme.',
           ['Sinnesverben korrekt.', 'Wortstellung se … ut.'])
L.speak('Det lukter av kaffe, og kakene ser fantastiske ut.', 'Es riecht nach Kaffee, und die Kuchen sehen fantastisch aus.')
L.save()
