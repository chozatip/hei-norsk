import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Verben des Sehens und Sprechens ----------------
L = Lesson('B2-M09-L01', 'Se, kikke, stirre, glo',
           ['Synonyme Verben des Sehens und Sprechens unterscheiden', 'Die passende Nuance für Situation und Stil wählen', 'Erzählungen lebendiger gestalten'], 'B2-M08-L03')
L.rule('B2-synonym-verb', 'Bedeutungsnuancen bei Verben',
       ['Sehen: se (neutral) – kikke (kurz, neugierig gucken) – titte (verstohlen, oft Kinder) – stirre (starren) – glo (glotzen, unhöflich) – betrakte (betrachten, gehoben) – skimte (schemenhaft erkennen).',
        'Sagen: si (neutral) – fortelle (erzählen) – påstå (behaupten) – mumle (murmeln) – hviske (flüstern) – rope (rufen) – skrike (schreien) – kjefte (schimpfen) – bemerke (bemerken, gehoben).',
        'Gehen: gå – rusle (schlendern) – spasere (spazieren) – trampe (stapfen) – snike seg (schleichen) – vralte (watscheln).',
        'Wähle das Verb nach Situation: In einem Bericht «sa», in einer Erzählung lieber «hvisket», «mumlet», «ropte» – das zeigt, WIE etwas gesagt wird.',
        'Register: glo, kjefte, rusle sind umgangssprachlich; betrakte, bemerke, spasere eher gehoben.'],
       table=(['neutral', 'Nuance', 'Bedeutung'], [['se', 'stirre', 'starren'], ['se', 'glo', 'glotzen (unhöflich)'], ['se', 'kikke', 'kurz gucken'], ['si', 'hviske', 'flüstern'], ['si', 'mumle', 'murmeln'], ['gå', 'rusle', 'schlendern']]),
       ex=[('Ikke glo sånn på folk!', 'Glotz die Leute nicht so an!'),
           ('Hun kikket raskt på klokka.', 'Sie warf einen schnellen Blick auf die Uhr.'),
           ('– Jeg er redd, hvisket gutten.', '– Ich habe Angst, flüsterte der Junge.')],
       mistakes=[('Han glodde på maleriet i museet med stor interesse.', 'Han betraktet maleriet i museet med stor interesse.', 'glo ist abwertend.'), ('Hun hvisket høyt.', 'Hun ropte høyt.', 'hviske = leise.')])
L.verb('kikke', 'gucken, kurz schauen', 'kikker', 'kikket', 'har kikket', 'Kan du kikke på dette?', 'Kannst du dir das mal ansehen?')
L.verb('stirre', 'starren', 'stirrer', 'stirret', 'har stirret', 'Han stirret ut av vinduet.', 'Er starrte aus dem Fenster.')
L.verb('glo', 'glotzen', 'glor', 'glodde', 'har glodd', 'Hva glor du på?', 'Was glotzt du so?')
L.verb('betrakte', 'betrachten', 'betrakter', 'betraktet', 'har betraktet', 'Hun betraktet utsikten i stillhet.', 'Sie betrachtete schweigend die Aussicht.')
L.verb('hviske', 'flüstern', 'hvisker', 'hvisket', 'har hvisket', 'Hun hvisket noe i øret hans.', 'Sie flüsterte ihm etwas ins Ohr.')
L.verb('mumle', 'murmeln', 'mumler', 'mumlet', 'har mumlet', 'Han mumlet et svar.', 'Er murmelte eine Antwort.')
L.verb('kjefte', 'schimpfen', 'kjefter', 'kjeftet', 'har kjeftet', 'Mamma kjeftet på oss.', 'Mama hat mit uns geschimpft.')
L.verb('rusle', 'schlendern', 'rusler', 'ruslet', 'har ruslet', 'Vi ruslet langs stranda.', 'Wir schlenderten am Strand entlang.')
L.verb('snike seg', 'sich schleichen', 'sniker seg', 'snek seg', 'har sneket seg', 'Katten snek seg inn.', 'Die Katze schlich sich herein.')
L.verb('skimte', 'schemenhaft erkennen', 'skimter', 'skimtet', 'har skimtet', 'Vi skimtet en båt i tåka.', 'Wir erkannten schemenhaft ein Boot im Nebel.')
L.examples([('Barna tittet fram bak gardinen.', 'Die Kinder lugten hinter dem Vorhang hervor.'),
            ('Han stirret på meg uten å si noe.', 'Er starrte mich an, ohne etwas zu sagen.'),
            ('– Unnskyld, mumlet hun og gikk.', '– Entschuldigung, murmelte sie und ging.'),
            ('Vi ruslet rundt i gamlebyen hele ettermiddagen.', 'Wir schlenderten den ganzen Nachmittag durch die Altstadt.'),
            ('Tyven snek seg inn gjennom kjellervinduet.', 'Der Dieb schlich sich durch das Kellerfenster hinein.')])
L.reading('En natt på hytta', [('Det var midnatt, og alle sov. Bare Emma lå våken.', 'Es war Mitternacht, und alle schliefen. Nur Emma lag wach.'),
                               ('Plutselig hørte hun noe utenfor. Hun snek seg bort til vinduet og kikket ut.', 'Plötzlich hörte sie etwas draußen. Sie schlich zum Fenster und guckte hinaus.'),
                               ('I måneskinnet skimtet hun en stor skygge ved vedskjulet.', 'Im Mondlicht erkannte sie schemenhaft einen großen Schatten beim Holzschuppen.'),
                               ('– Pappa, hvisket hun, det er noen ute!', '– Papa, flüsterte sie, da ist jemand draußen!'),
                               ('Faren mumlet noe og snudde seg. Emma stirret ut i mørket.', 'Der Vater murmelte etwas und drehte sich um. Emma starrte in die Dunkelheit.'),
                               ('Så kom skyggen ut i lyset: Det var en elg som ruslet rolig forbi.', 'Dann trat der Schatten ins Licht: Es war ein Elch, der ruhig vorbeischlenderte.')],
          [('Was machte Emma am Fenster?', ['Sie guckte hinaus.', 'Sie öffnete es.', 'Sie schrie.'], 'Sie guckte hinaus.'),
           ('Wie reagierte der Vater?', ['Er murmelte etwas und drehte sich um.', 'Er stand sofort auf.', 'Er rief die Polizei.'], 'Er murmelte etwas und drehte sich um.'),
           ('Was war der Schatten?', ['Ein Elch', 'Ein Dieb', 'Ein Bär'], 'Ein Elch')])
L.cw('Hva ___ du på? Har du aldri sett en turist før?', 'Was glotzt du so? Hast du noch nie einen Touristen gesehen?', ['glor', 'betrakter', 'skimter'], 'glor', 'B2-synonym-verb')
L.cw('Hun ___ noe i øret hans.', 'Sie flüsterte ihm etwas ins Ohr.', ['hvisket', 'skrek', 'kjeftet'], 'hvisket', 'B2-synonym-verb')
L.cw('Kan du ___ på dette brevet?', 'Kannst du dir diesen Brief mal ansehen?', ['kikke', 'glo', 'stirre'], 'kikke', 'B2-synonym-verb')
L.cw('Vi ___ langs stranda i solnedgangen.', 'Wir schlenderten bei Sonnenuntergang am Strand entlang.', ['ruslet', 'trampet', 'snek oss'], 'ruslet', 'B2-synonym-verb')
L.cw('Vi ___ en båt i tåka.', 'Wir erkannten schemenhaft ein Boot im Nebel.', ['skimtet', 'stirret', 'glodde'], 'skimtet', 'B2-synonym-verb')
L.cw('Katten ___ seg inn på kjøkkenet.', 'Die Katze schlich sich in die Küche.', ['snek', 'ruslet', 'spaserte'], 'snek', 'B2-synonym-verb')
L.pick('Welches Verb passt in einen Museumsführer?', ['betrakte', 'glo', 'kikke'], 'betrakte', prompt='Register', rule='B2-synonym-verb')
L.pick('Welches Verb beschreibt lautes, wütendes Sprechen?', ['kjefte', 'mumle', 'hviske'], 'kjefte', prompt='Bedeutung', rule='B2-synonym-verb')
L.vconj('snike seg → Präteritum', 'starkes Verb', ['snek seg'], 'B2-synonym-verb')
L.vconj('glo → Präteritum', 'unregelmäßig', ['glodde'], 'B2-synonym-verb')
L.fix('Turistene glodde beundrende på katedralen.', ['Turistene betraktet katedralen beundrende.', 'Turistene så beundrende på katedralen.'], 'style', 'glo ist abwertend.', 'B2-synonym-verb')
L.fix('– Pst, ropte hun, babyen sover.', '– Pst, hvisket hun, babyen sover.', 'meaning', 'Leise: hviske.', 'B2-synonym-verb')
L.fix('Tyven ruslet seg inn i huset.', 'Tyven snek seg inn i huset.', 'word', 'heimlich: snike seg.', 'B2-synonym-verb')
L.tno('Er starrte aus dem Fenster.', ['Han stirret ut av vinduet.', 'Han stirret ut gjennom vinduet.'], 'B2-synonym-verb')
L.tno('Er murmelte eine Antwort.', ['Han mumlet et svar.'], 'B2-synonym-verb')
L.tno('Mama hat mit uns geschimpft.', ['Mamma kjeftet på oss.', 'Mamma har kjeftet på oss.'], 'B2-synonym-verb')
L.tde('Barna tittet fram bak gardinen.', ['Die Kinder lugten hinter dem Vorhang hervor.', 'Die Kinder guckten hinter dem Vorhang hervor.'], 'B2-synonym-verb')
L.word_in('flüstern', 'hviske', None, 'B2-synonym-verb')
L.word_in('starren', 'stirre', None, 'B2-synonym-verb')
L.word_in('schlendern', 'rusle', None, 'B2-synonym-verb')
L.listen('Was erkannte Emma im Mondlicht?', 'I måneskinnet skimtet hun en stor skygge ved vedskjulet.', ['Einen großen Schatten', 'Ein Licht', 'Ein Auto'], 'Einen großen Schatten')
L.listen('Wie sprach Emma?', 'Pappa, hvisket hun, det er noen ute!', ['Sie flüsterte.', 'Sie schrie.', 'Sie sang.'], 'Sie flüsterte.')
L.dict('Hun snek seg bort til vinduet og kikket ut.', 'Sie schlich zum Fenster und guckte hinaus.')
L.dict('– Unnskyld, mumlet han og gikk.', '– Entschuldigung, murmelte er und ging.')
L.retell('Erzähle die Geschichte «En natt på hytta» in 6–8 Sätzen nach – aber aus der Sicht des Elchs oder des Vaters. Benutze mindestens fünf verschiedene Verben aus der Lektion (snike seg, kikke, stirre, skimte, hviske, mumle, rusle …).',
         ['snike seg', 'kikke', 'stirre', 'skimte', 'hviske', 'mumle', 'rusle'],
         'Jeg lå og sov godt da Emma plutselig hvisket at det var noen ute. Jeg var så trøtt at jeg bare mumlet «sov nå» og snudde meg. Men hun ga seg ikke. Hun sto ved vinduet og stirret ut i mørket. Til slutt reiste jeg meg og kikket ut jeg også. Først skimtet jeg bare en skygge ved vedskjulet. Så ruslet en stor elg rolig ut i måneskinnet. Vi sto der lenge og så på den, før vi snek oss tilbake til sengs.',
         ['Fünf verschiedene Verben.', 'Perspektivwechsel.', 'Lebendige Erzählung.'],
         text=['Det var midnatt, og alle sov. Bare Emma lå våken.', 'Plutselig hørte hun noe utenfor. Hun snek seg bort til vinduet og kikket ut.', 'I måneskinnet skimtet hun en stor skygge ved vedskjulet.', '– Pappa, hvisket hun, det er noen ute!', 'Faren mumlet noe og snudde seg. Emma stirret ut i mørket.', 'Så kom skyggen ut i lyset: Det var en elg som ruslet rolig forbi.'])
L.speak('Hun snek seg bort til vinduet, kikket ut og hvisket: Det er noen der!', 'Sie schlich zum Fenster, guckte hinaus und flüsterte: Da ist jemand!')
L.save()

# ---------------- L02 Adjektivnuancen ----------------
L = Lesson('B2-M09-L02', 'Stor, svær, diger: Adjektive abstufen',
           ['Synonyme Adjektive nach Stärke und Stil unterscheiden', 'Verstärkende Adverbien (kjempe-, drit-, svært, særdeles) passend einsetzen', 'Übertreibung und Untertreibung erkennen'], 'B2-M09-L01')
L.rule('B2-synonym-adj', 'Abstufung bei Adjektiven',
       ['Groß: stor (neutral) – svær (sehr groß, umgangssprachlich) – diger (riesig, ugs.) – enorm (enorm) – omfattende (umfangreich, für Abstraktes).',
        'Gut: bra / god (neutral) – fin – flott – utmerket (ausgezeichnet, formell) – fantastisk – helt rå (ugs., jung).',
        'Schlecht: dårlig – elendig (elend) – forferdelig (furchtbar) – katastrofal – ræva (vulgär!).',
        'Verstärker nach Register: veldig (neutral), svært (etwas formeller), særdeles (sehr formell), kjempe- (ugs.: kjempefin), skikkelig (ugs.: skikkelig bra), drit- (vulgär: dritkaldt).',
        'Untertreibung ist typisch norwegisch: «ikke så verst» (gar nicht schlecht = ziemlich gut), «helt grei» (ganz okay), «ikke dumt» (keine schlechte Idee).',
        'Achtung: «svær» als Adjektiv = riesig; «svært» als Adverb = sehr: et svært hus (ein riesiges Haus) – svært bra (sehr gut).'],
       table=(['schwach', 'neutral', 'stark', 'Register'], [['grei', 'bra', 'fantastisk', 'neutral'], ['ikke så verst', 'god', 'utmerket', 'formell'], ['–', 'stor', 'svær / diger', 'ugs.'], ['litt dårlig', 'dårlig', 'elendig', 'neutral'], ['ganske', 'veldig', 'kjempe-', 'ugs.']]),
       ex=[('– Hvordan var filmen? – Ikke så verst!', '– Wie war der Film? – Gar nicht schlecht!'),
           ('Søknaden er særdeles godt skrevet.', 'Die Bewerbung ist ausgesprochen gut geschrieben.'),
           ('De bor i et svært hus på landet.', 'Sie wohnen in einem riesigen Haus auf dem Land.')],
       mistakes=[('Rapporten er kjempebra. (in einem formellen Gutachten)', 'Rapporten er svært god.', 'Formell: svært / særdeles.'), ('Det var svær bra.', 'Det var svært bra.', 'Adverb: svært.')])
L.adj('svær', 'riesig, sehr groß', 'svært', 'svære', 'For en svær hund!', 'Was für ein riesiger Hund!')
L.adj('diger', 'riesig', 'digert', 'digre', 'Han spiste en diger pizza.', 'Er aß eine riesige Pizza.')
L.adj('enorm', 'enorm', 'enormt', 'enorme', 'Det var en enorm forskjell.', 'Es war ein enormer Unterschied.')
L.adj('omfattende', 'umfangreich', 'omfattende', 'omfattende', 'Det er en omfattende rapport.', 'Es ist ein umfangreicher Bericht.')
L.adj('utmerket', 'ausgezeichnet', 'utmerket', 'utmerkede', 'Maten var utmerket.', 'Das Essen war ausgezeichnet.')
L.adj('elendig', 'elend, miserabel', 'elendig', 'elendige', 'Været var elendig hele uka.', 'Das Wetter war die ganze Woche miserabel.')
L.adj('grei', 'okay, in Ordnung', 'greit', 'greie', 'Hun er en grei type.', 'Sie ist ein netter Mensch.')
L.word('særdeles', 'ausgesprochen, äußerst', 'adv', 'Det var særdeles interessant.', 'Es war äußerst interessant.')
L.word('skikkelig', 'richtig, echt (ugs.)', 'adv', 'Det var skikkelig gøy!', 'Das hat richtig Spaß gemacht!')
L.phrase('ikke så verst', 'gar nicht schlecht', 'Maten var ikke så verst.', 'Das Essen war gar nicht schlecht.')
L.examples([('Konserten var helt fantastisk!', 'Das Konzert war absolut fantastisch!'),
            ('Vi fikk en særdeles god mottakelse.', 'Wir wurden ausgesprochen gut empfangen.'),
            ('Det var skikkelig kaldt i natt.', 'Es war heute Nacht richtig kalt.'),
            ('Hotellet var helt greit, men ikke noe spesielt.', 'Das Hotel war ganz okay, aber nichts Besonderes.'),
            ('Det ble en omfattende diskusjon.', 'Es gab eine umfangreiche Diskussion.')])
L.dialog('Etter ferien', 'Zwei Kollegen sprechen über den Urlaub.', ('Tone', 'Rune'), [
    ('A', 'Hvordan var ferien i Hellas?', 'Wie war der Urlaub in Griechenland?'),
    ('B', 'Ikke så verst! Været var fantastisk, og maten var utmerket.', 'Gar nicht schlecht! Das Wetter war fantastisch, und das Essen ausgezeichnet.'),
    ('A', 'Og hotellet?', 'Und das Hotel?'),
    ('B', 'Helt greit. Rommet var ikke svært, men vi hadde en diger balkong.', 'Ganz okay. Das Zimmer war nicht riesig, aber wir hatten einen riesigen Balkon.'),
    ('A', 'Høres skikkelig bra ut. Vår tur til Bergen var elendig – det regnet hver dag.', 'Klingt richtig gut. Unser Ausflug nach Bergen war miserabel – es regnete jeden Tag.'),
    ('B', 'Typisk Bergen!', 'Typisch Bergen!')])
L.cw('– Hvordan var filmen? – Ikke så ___!', '– Wie war der Film? – Gar nicht schlecht!', ['verst', 'verre', 'dårlig'], 'verst', 'B2-synonym-adj')
L.cw('Det var ___ bra. (formell: sehr)', 'Es war sehr gut.', ['svært', 'svær', 'svære'], 'svært', 'B2-synonym-adj')
L.cw('For en ___ hund!', 'Was für ein riesiger Hund!', ['svær', 'svært', 'særdeles'], 'svær', 'B2-synonym-adj')
L.cw('Været var ___ hele uka.', 'Das Wetter war die ganze Woche miserabel.', ['elendig', 'utmerket', 'grei'], 'elendig', 'B2-synonym-adj')
L.cw('Det er en ___ rapport på 300 sider.', 'Es ist ein umfangreicher Bericht mit 300 Seiten.', ['omfattende', 'diger', 'svær'], 'omfattende', 'B2-synonym-adj')
L.cw('Hun spiste en ___ pizza.', 'Sie aß eine riesige Pizza.', ['diger', 'digert', 'digre'], 'diger', 'B2-synonym-adj')
L.adjf('et ___ hus (svær)', 'Neutrum', ['svært'], 'B2-synonym-adj')
L.adjf('de ___ trærne (diger)', 'bestimmt Plural', ['digre'], 'B2-synonym-adj')
L.pick('Was meint ein Norweger mit «Det var ikke så verst»?', ['Es war ziemlich gut.', 'Es war sehr schlecht.', 'Es war das Schlimmste.'], 'Es war ziemlich gut.', prompt='Untertreibung', rule='B2-synonym-adj')
L.pick('Welcher Satz passt in ein Arbeitszeugnis?', ['Hun har gjort en særdeles god jobb.', 'Hun har gjort en kjempegod jobb.', 'Hun har gjort en skikkelig rå jobb.'], 'Hun har gjort en særdeles god jobb.', prompt='Register', rule='B2-synonym-adj')
L.fix('Søkeren har kjempegode kvalifikasjoner. (Gutachten)', ['Søkeren har svært gode kvalifikasjoner.', 'Søkeren har særdeles gode kvalifikasjoner.'], 'style', 'Formell: svært/særdeles.', 'B2-synonym-adj')
L.fix('Det var svær interessant.', 'Det var svært interessant.', 'form', 'Adverb: svært.', 'B2-synonym-adj')
L.fix('Vi bodde i et diger hus.', 'Vi bodde i et digert hus.', 'form', 'Neutrum: digert.', 'B2-synonym-adj')
L.tno('Das Essen war ausgezeichnet.', ['Maten var utmerket.'], 'B2-synonym-adj')
L.tno('Es hat richtig Spaß gemacht!', ['Det var skikkelig gøy!', 'Det var skikkelig morsomt!'], 'B2-synonym-adj')
L.tno('Es war ein enormer Unterschied.', ['Det var en enorm forskjell.'], 'B2-synonym-adj')
L.tde('Hotellet var helt greit, men ikke noe spesielt.', ['Das Hotel war ganz okay, aber nichts Besonderes.', 'Das Hotel war ganz in Ordnung, aber nichts Besonderes.'], 'B2-synonym-adj')
L.word_in('ausgezeichnet', 'utmerket', None, 'B2-synonym-adj')
L.word_in('umfangreich', 'omfattende', None, 'B2-synonym-adj')
L.word_in('äußerst (formell)', 'særdeles', None, 'B2-synonym-adj')
L.listen('Wie war das Essen in Griechenland?', 'Været var fantastisk, og maten var utmerket.', ['Ausgezeichnet', 'Miserabel', 'Ganz okay'], 'Ausgezeichnet')
L.listen('Wie war der Ausflug nach Bergen?', 'Vår tur til Bergen var elendig – det regnet hver dag.', ['Miserabel', 'Fantastisch', 'Ganz okay'], 'Miserabel')
L.dict('Søknaden er særdeles godt skrevet.', 'Die Bewerbung ist ausgesprochen gut geschrieben.')
L.dict('Rommet var ikke svært, men vi hadde en diger balkong.', 'Das Zimmer war nicht riesig, aber wir hatten einen riesigen Balkon.')
L.open('Schreibe eine Hotelbewertung zweimal (je 3–4 Sätze): einmal als SMS an einen Freund (umgangssprachlich: svær, skikkelig, kjempe-, elendig) und einmal als formelle Online-Bewertung (svært, særdeles, utmerket, omfattende).',
       ['svær', 'skikkelig', 'kjempe-', 'svært', 'særdeles', 'utmerket'],
       'SMS: Hotellet var kjempefint! Vi hadde et svært rom med utsikt, og frokosten var skikkelig god. Men wifi-en var elendig. – Bewertung: Hotellet har svært romslige rom med utmerket utsikt over fjorden. Frokosten var særdeles god og omfattende. Det eneste minuset var et ustabilt trådløst nett.',
       ['Zwei klar verschiedene Register.', 'Richtige Formen.'])
L.speak('Hotellet var ikke så verst, men været var helt elendig.', 'Das Hotel war gar nicht schlecht, aber das Wetter war total miserabel.')
L.save()

# ---------------- L03 Substantive und Register ----------------
L = Lesson('B2-M09-L03', 'Jobb, arbeid, yrke, stilling',
           ['Bedeutungsnähe von Substantiven wie jobb/arbeid/yrke/stilling unterscheiden', 'Typische Kollokationen der Synonyme kennen', 'Wortwahl dem Kontext anpassen'], 'B2-M09-L02')
L.rule('B2-synonym-subst', 'Synonyme Substantive und ihre Kollokationen',
       ['Arbeit: jobb (konkrete Arbeitsstelle, ugs.) – arbeid (Tätigkeit, allgemein; formeller) – yrke (Beruf) – stilling (Stelle, Position; in Anzeigen) – verv (Ehrenamt, Amt).',
        'Kollokationen: søke på en stilling, ha en fast jobb, gå på jobb, utføre et arbeid, velge et yrke, ha et verv i foreningen.',
        'Problem: problem (allgemein) – vanske (Schwierigkeit, oft Plural: vansker) – utfordring (Herausforderung, positiver) – trøbbel (ugs.: Ärger).',
        'Ziel: mål (Ziel) – hensikt (Absicht, Zweck) – formål (Zweck, formell).',
        'Tipp: In formellen Texten wirkt «utfordring» oft als höfliches Wort für «Problem»: Vi har noen utfordringer med økonomien.'],
       table=(['Wort', 'Bedeutung', 'Kollokation'], [['jobb', 'Arbeitsstelle', 'ha en fast jobb'], ['arbeid', 'Arbeit, Tätigkeit', 'utføre et arbeid'], ['yrke', 'Beruf', 'velge yrke'], ['stilling', 'Stelle (Anzeige)', 'søke på en stilling'], ['utfordring', 'Herausforderung', 'møte en utfordring'], ['formål', 'Zweck', 'i dette formålet']]),
       ex=[('Hun søkte på en stilling som rådgiver.', 'Sie bewarb sich auf eine Stelle als Beraterin.'),
           ('Hva er yrket ditt? – Jeg er sykepleier.', 'Was ist dein Beruf? – Ich bin Krankenpfleger.'),
           ('Prosjektet møtte flere utfordringer.', 'Das Projekt stieß auf mehrere Herausforderungen.')],
       mistakes=[('Jeg søker på en jobb som lege. (Formell)', 'Jeg søker på stillingen som lege.', 'In Bewerbungen: stilling.'), ('Han har mange problemer i matte.', 'Han har store vansker i matte.', 'Lernschwierigkeiten: vansker.')])
L.noun('stilling', 'm', 'Stelle, Position', 'stillingen', 'stillinger', 'stillingene', 'Stillingen er ledig fra mars.', 'Die Stelle ist ab März frei.')
L.noun('yrke', 'n', 'Beruf', 'yrket', 'yrker', 'yrkene', 'Læreryrket er krevende.', 'Der Lehrerberuf ist anspruchsvoll.')
L.noun('verv', 'n', 'Ehrenamt, Amt', 'vervet', 'verv', 'vervene', 'Hun har et verv i idrettslaget.', 'Sie hat ein Ehrenamt im Sportverein.')
L.noun('utfordring', 'm', 'Herausforderung', 'utfordringen', 'utfordringer', 'utfordringene', 'Det er en stor utfordring.', 'Das ist eine große Herausforderung.')
L.noun('vanske', 'm', 'Schwierigkeit', 'vansken', 'vansker', 'vanskene', 'Han har lese- og skrivevansker.', 'Er hat Lese- und Schreibschwierigkeiten.')
L.noun('hensikt', 'm', 'Absicht', 'hensikten', 'hensikter', 'hensiktene', 'Det var ikke min hensikt å såre deg.', 'Es war nicht meine Absicht, dich zu verletzen.')
L.noun('formål', 'n', 'Zweck', 'formålet', 'formål', 'formålene', 'Pengene går til et godt formål.', 'Das Geld geht an einen guten Zweck.')
L.mass('trøbbel', 'n', 'Ärger, Probleme (ugs.)', 'Vi fikk trøbbel med bilen.', 'Wir hatten Ärger mit dem Auto.')
L.verb('utføre', 'ausführen, durchführen', 'utfører', 'utførte', 'har utført', 'Arbeidet ble utført raskt.', 'Die Arbeit wurde schnell ausgeführt.')
L.phrase('fast jobb', 'feste Stelle', 'Endelig har jeg fast jobb!', 'Endlich habe ich eine feste Stelle!')
L.examples([('Hun har hatt mange jobber, men yrket hennes er snekker.', 'Sie hatte viele Jobs, aber ihr Beruf ist Tischlerin.'),
            ('Vi har en ledig stilling som prosjektleder.', 'Wir haben eine freie Stelle als Projektleiter.'),
            ('Han har et verv som kasserer i borettslaget.', 'Er hat das Amt des Kassierers in der Wohnungsgenossenschaft.'),
            ('Hva er formålet med møtet?', 'Was ist der Zweck der Besprechung?'),
            ('Det var aldri hensikten å skape trøbbel.', 'Es war nie die Absicht, Ärger zu machen.')])
L.reading('Ledig stilling', [('Kommunen har ledig fast stilling som rådgiver i 100 % fra 1. mars.', 'Die Gemeinde hat ab 1. März eine feste Vollzeitstelle als Berater/in zu besetzen.'),
                             ('Arbeidet består i å følge opp nyankomne flyktninger.', 'Die Arbeit besteht darin, neu angekommene Geflüchtete zu begleiten.'),
                             ('Formålet er at de raskt skal komme i arbeid eller utdanning.', 'Ziel ist, dass sie schnell in Arbeit oder Ausbildung kommen.'),
                             ('Vi søker deg som liker utfordringer og har erfaring fra lignende yrker.', 'Wir suchen dich, wenn du Herausforderungen magst und Erfahrung aus ähnlichen Berufen hast.'),
                             ('Søknadsfrist: 15. januar.', 'Bewerbungsfrist: 15. Januar.')],
          [('Welche Art Stelle ist es?', ['Eine feste Vollzeitstelle', 'Eine befristete Teilzeitstelle', 'Ein Ehrenamt'], 'Eine feste Vollzeitstelle'),
           ('Was ist der Zweck der Arbeit?', ['Geflüchtete schnell in Arbeit oder Ausbildung bringen', 'Neue Wohnungen bauen', 'Steuern einziehen'], 'Geflüchtete schnell in Arbeit oder Ausbildung bringen'),
           ('Wann ist die Bewerbungsfrist?', ['15. Januar', '1. März', '15. März'], '15. Januar')])
L.cw('Hun søkte på en ___ som rådgiver.', 'Sie bewarb sich auf eine Stelle als Beraterin.', ['stilling', 'yrke', 'verv'], 'stilling', 'B2-synonym-subst')
L.cw('Hva er ___ ditt?', 'Was ist dein Beruf?', ['yrket', 'stillingen', 'jobben din'], 'yrket', 'B2-synonym-subst')
L.cw('Han har et ___ som kasserer i foreningen.', 'Er hat das Amt des Kassierers im Verein.', ['verv', 'yrke', 'stilling'], 'verv', 'B2-synonym-subst')
L.cw('Pengene går til et godt ___.', 'Das Geld geht an einen guten Zweck.', ['formål', 'hensikt', 'mål'], 'formål', 'B2-synonym-subst')
L.cw('Det var ikke min ___ å såre deg.', 'Es war nicht meine Absicht, dich zu verletzen.', ['hensikt', 'formål', 'mening'], 'hensikt', 'B2-synonym-subst')
L.cw('Endelig har jeg fast ___!', 'Endlich habe ich eine feste Stelle!', ['jobb', 'yrke', 'verv'], 'jobb', 'B2-synonym-subst')
L.pick('Welches Wort ist in einer Stellenanzeige üblich?', ['stilling', 'jobb', 'trøbbel'], 'stilling', prompt='Register', rule='B2-synonym-subst')
L.pick('Welches Wort klingt am positivsten?', ['utfordring', 'problem', 'trøbbel'], 'utfordring', prompt='Konnotation', rule='B2-synonym-subst')
L.fix('Vi har en ledig yrke som lærer.', 'Vi har en ledig stilling som lærer.', 'word', 'Freie Stelle: stilling.', 'B2-synonym-subst')
L.fix('Hun har et verv som lege på sykehuset.', 'Hun har en stilling som lege på sykehuset.', 'word', 'verv = Ehrenamt.', 'B2-synonym-subst')
L.fix('Prosjektet har noen trøbler med budsjettet. (Bericht)', 'Prosjektet har noen utfordringer med budsjettet.', 'style', 'Formell: utfordringer.', 'B2-synonym-subst')
L.tno('Das ist eine große Herausforderung.', ['Det er en stor utfordring.'], 'B2-synonym-subst')
L.tno('Was ist der Zweck der Besprechung?', ['Hva er formålet med møtet?', 'Hva er hensikten med møtet?'], 'B2-synonym-subst')
L.tno('Der Lehrerberuf ist anspruchsvoll.', ['Læreryrket er krevende.'], 'B2-synonym-subst')
L.tde('Hun har hatt mange jobber, men yrket hennes er snekker.', ['Sie hatte viele Jobs, aber ihr Beruf ist Tischlerin.'], 'B2-synonym-subst')
L.word_in('Ehrenamt', 'verv', None, 'B2-synonym-subst')
L.word_in('Absicht', 'hensikt', None, 'B2-synonym-subst')
L.word_in('Herausforderung', 'utfordring', None, 'B2-synonym-subst')
L.listen('Ab wann ist die Stelle frei?', 'Kommunen har ledig fast stilling som rådgiver fra 1. mars.', ['Ab 1. März', 'Ab 1. Januar', 'Sofort'], 'Ab 1. März')
L.listen('Wen sucht die Gemeinde?', 'Vi søker deg som liker utfordringer.', ['Jemanden, der Herausforderungen mag', 'Jemanden ohne Erfahrung', 'Einen Studenten'], 'Jemanden, der Herausforderungen mag')
L.dict('Hun søkte på en stilling som rådgiver.', 'Sie bewarb sich auf eine Stelle als Beraterin.')
L.dict('Prosjektet møtte flere utfordringer.', 'Das Projekt stieß auf mehrere Herausforderungen.')
L.message('Stelle dich in einem Netzwerk-Forum vor (60–80 Wörter): Beruf, aktuelle Stelle, frühere Jobs, ein Ehrenamt und eine berufliche Herausforderung. Benutze yrke, stilling, jobb, verv und utfordring korrekt.',
          ['yrke', 'stilling', 'jobb', 'verv', 'utfordring'],
          'Hei! Jeg heter Katrin og er ingeniør av yrke. Nå har jeg en fast stilling som prosjektleder i et byggefirma i Trondheim. Tidligere har jeg hatt flere jobber i Tyskland, blant annet i en bilfabrikk. Ved siden av jobben har jeg et verv som leder i det lokale skiløperlaget. Min største utfordring nå er å lede møter på norsk, men det blir bedre for hver uke!',
          ['Alle fünf Wörter korrekt.', 'Natürlicher Text.'], minWords=60)
L.speak('Yrket mitt er lærer, men nå har jeg en stilling som rådgiver.', 'Mein Beruf ist Lehrer, aber jetzt habe ich eine Stelle als Berater.')
L.save()
