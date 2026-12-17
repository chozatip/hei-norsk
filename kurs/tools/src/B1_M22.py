import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Feiertage, Zeitpräpositionen ----------------
L = Lesson('B1-M22-L01', 'Jul, påske og 17. mai',
           ['Die wichtigsten norwegischen Feiertage beschreiben', 'Zeitpräpositionen bei Festen und Jahreszeiten (i jula, til jul, på julaften) korrekt benutzen', 'Über eigene Traditionen erzählen'], 'B1-M21-L03')
L.rule('B1-tid-prep', 'Zeitpräpositionen bei Festen',
       ['i + bestimmte Form = in dieser Zeit (jetzt/allgemein): i jula, i påsken, i sommer (diesen Sommer), i helga.',
        'til + unbestimmt = zum Fest hin (Ziel, Zukunft): Hva ønsker du deg til jul? – Vi reiser hjem til påske.',
        'på + Tag: på julaften, på nyttårsaften, på 17. mai, på mandag, på bursdagen min.',
        'om + bestimmte Form = jedes Mal (regelmäßig): om sommeren, om vinteren, om morgenen, om kvelden.',
        'i fjor / i år / neste år – i fjor sommer (letzten Sommer), til sommeren (kommenden Sommer).',
        'Vergleiche: I jula spiser vi ribbe. (dieses/jedes Weihnachten) – Til jul får barna gaver. – På julaften kommer nissen.'],
       table=(['Präposition', 'Bedeutung', 'Beispiel'], [['i (best.)', 'während', 'i jula, i påsken'], ['til', 'zu, bis zu (Ziel)', 'til jul, til påske'], ['på', 'an (Tag)', 'på julaften, på 17. mai'], ['om (best.)', 'immer wenn', 'om sommeren'], ['i (Jahreszeit)', 'diese(r/s)', 'i sommer, i vinter']]),
       ex=[('Hva gjør dere i påsken?', 'Was macht ihr an Ostern?'), ('På 17. mai går barna i tog.', 'Am 17. Mai gehen die Kinder im Umzug.'), ('Om vinteren går vi på ski hver helg.', 'Im Winter gehen wir jedes Wochenende Ski fahren.')],
       mistakes=[('på jul', 'i jula / til jul', 'Fest-Zeitraum: i jula.'), ('i julaften', 'på julaften', 'Tag → på.'), ('i sommeren (immer)', 'om sommeren', 'Regelmäßig → om.')])
L.noun('høytid', 'm', 'Fest(zeit), Feiertag', 'høytiden', 'høytider', 'høytidene', 'Jul er den viktigste høytiden i Norge.', 'Weihnachten ist das wichtigste Fest in Norwegen.')
L.noun('julaften', 'm', 'Heiligabend', 'julaftenen', 'julaftener', 'julaftenene', 'På julaften åpner vi gavene.', 'An Heiligabend öffnen wir die Geschenke.')
L.noun('påske', 'm', 'Ostern', 'påsken', 'påsker', 'påskene', 'I påsken drar mange på fjellet.', 'An Ostern fahren viele ins Gebirge.')
L.noun('grunnlovsdag', 'm', 'Verfassungstag', 'grunnlovsdagen', 'grunnlovsdager', 'grunnlovsdagene', '17. mai er Norges grunnlovsdag.', 'Der 17. Mai ist Norwegens Verfassungstag.')
L.noun('barnetog', 'n', 'Kinderumzug', 'barnetoget', 'barnetog', 'barnetogene', 'Barnetoget går forbi slottet.', 'Der Kinderumzug geht am Schloss vorbei.')
L.noun('bunad', 'm', 'Tracht', 'bunaden', 'bunader', 'bunadene', 'Hun har på seg bunad på 17. mai.', 'Sie trägt am 17. Mai Tracht.')
L.noun('nisse', 'm', 'Weihnachtswichtel', 'nissen', 'nisser', 'nissene', 'Barna setter ut grøt til nissen.', 'Die Kinder stellen dem Wichtel Brei hin.')
L.mass('ribbe', 'm', 'Schweinerippe (Weihnachtsessen)', 'Vi spiser ribbe i jula.', 'Wir essen an Weihnachten Schweinerippe.')
L.verb('feire', 'feiern', 'feirer', 'feiret', 'har feiret', 'Hvordan feirer dere jul?', 'Wie feiert ihr Weihnachten?')
L.noun('påskekrim', 'm', 'Osterkrimi', 'påskekrimen', 'påskekrimer', 'påskekrimene', 'Jeg leser alltid en påskekrim.', 'Ich lese immer einen Osterkrimi.')
L.examples([('Hva ønsker du deg til jul?', 'Was wünschst du dir zu Weihnachten?'), ('På nyttårsaften ser vi på fyrverkeriet.', 'An Silvester schauen wir uns das Feuerwerk an.'),
            ('I påsken leser mange nordmenn krim.', 'An Ostern lesen viele Norweger Krimis.'), ('Om sommeren er det lyst hele natta i Nord-Norge.', 'Im Sommer ist es in Nordnorwegen die ganze Nacht hell.'), ('I fjor jul var vi i Tyskland.', 'Letztes Weihnachten waren wir in Deutschland.')])
L.reading('Nasjonaldagen', [('17. mai feirer Norge grunnloven fra 1814.', 'Am 17. Mai feiert Norwegen die Verfassung von 1814.'),
                            ('Om morgenen spiser mange familier frokost sammen med venner og naboer.', 'Am Morgen frühstücken viele Familien zusammen mit Freunden und Nachbarn.'),
                            ('Deretter går barna i barnetog med flagg og skolekorps.', 'Danach gehen die Kinder mit Flaggen und Schulorchestern im Kinderumzug.'),
                            ('I Oslo går toget forbi slottet, der kongefamilien vinker fra balkongen.', 'In Oslo geht der Umzug am Schloss vorbei, wo die Königsfamilie vom Balkon winkt.'),
                            ('Mange har på seg bunad, og barna spiser så mye is og pølser de vil.', 'Viele tragen Tracht, und die Kinder essen so viel Eis und Würstchen, wie sie wollen.'),
                            ('Det er ikke en militær feiring, men en fest for barna.', 'Es ist keine militärische Feier, sondern ein Fest für die Kinder.')],
          [('Was wird am 17. Mai gefeiert?', ['Die Verfassung von 1814', 'Die Unabhängigkeit 1905', 'Der König'], 'Die Verfassung von 1814'),
           ('Wo winkt die Königsfamilie?', ['Vom Schlossbalkon', 'Vom Rathaus', 'Vom Parlament'], 'Vom Schlossbalkon'),
           ('Für wen ist das Fest vor allem?', ['Für die Kinder', 'Für das Militär', 'Für Touristen'], 'Für die Kinder')])
L.cw('Hva gjør dere ___ påsken?', 'Was macht ihr an Ostern?', ['i', 'på', 'til'], 'i', 'B1-tid-prep')
L.cw('Hva ønsker du deg ___ jul?', 'Was wünschst du dir zu Weihnachten?', ['til', 'i', 'på'], 'til', 'B1-tid-prep')
L.cw('___ julaften åpner vi gavene.', 'An Heiligabend öffnen wir die Geschenke.', ['På', 'I', 'Om'], 'På', 'B1-tid-prep')
L.cw('___ vinteren går vi på ski.', 'Im Winter (immer) gehen wir Ski fahren.', ['Om', 'På', 'Til'], 'Om', 'B1-tid-prep')
L.cw('Vi reiser til Spania ___ sommer.', 'Wir fahren diesen Sommer nach Spanien.', ['i', 'om', 'på'], 'i', 'B1-tid-prep')
L.cw('Hun har på seg ___ på 17. mai.', 'Sie trägt am 17. Mai Tracht.', ['bunad', 'nisse', 'ribbe'], 'bunad', 'B1-tid-prep')
L.prep('Barna setter ut grøt til nissen ___ julaften.', 'Die Kinder stellen an Heiligabend dem Wichtel Brei hin.', ['på', 'i', 'om'], 'på', 'B1-tid-prep')
L.prep('___ morgenen drikker jeg alltid kaffe.', 'Morgens trinke ich immer Kaffee.', ['Om', 'På', 'I'], 'Om', 'B1-tid-prep')
L.fix('Hva gjør du på jul?', ['Hva gjør du i jula?', 'Hva gjør du i julen?'], 'preposition', 'Festzeit: i jula.', 'B1-tid-prep')
L.fix('I julaften spiser vi ribbe.', 'På julaften spiser vi ribbe.', 'preposition', 'Tag → på.', 'B1-tid-prep')
L.fix('I sommeren bader vi hver dag. (immer)', 'Om sommeren bader vi hver dag.', 'preposition', 'Regelmäßig → om.', 'B1-tid-prep')
L.tno('Was macht ihr an Ostern?', ['Hva gjør dere i påsken?'], 'B1-tid-prep')
L.tno('Wie feiert ihr Weihnachten?', ['Hvordan feirer dere jul?', 'Hvordan feirer dere julen?'], 'B1-tid-prep')
L.tno('Letzten Sommer waren wir in Bergen.', ['I fjor sommer var vi i Bergen.'], 'B1-tid-prep')
L.tde('I påsken leser mange nordmenn krim.', ['An Ostern lesen viele Norweger Krimis.'], 'B1-tid-prep')
L.word_in('Tracht', 'bunad', None, 'B1-tid-prep')
L.word_in('Heiligabend', 'julaften', None, 'B1-tid-prep')
L.word_in('feiern', 'feire', None, 'B1-tid-prep')
L.listen('Was passiert am Morgen des 17. Mai?', 'Om morgenen spiser mange familier frokost sammen med venner og naboer.', ['Gemeinsames Frühstück', 'Ein Gottesdienst', 'Eine Parade'], 'Gemeinsames Frühstück')
L.listen('Was essen die Kinder?', 'Barna spiser så mye is og pølser de vil.', ['Eis und Würstchen', 'Kuchen und Saft', 'Fisch'], 'Eis und Würstchen')
L.dict('På 17. mai går barna i tog.', 'Am 17. Mai gehen die Kinder im Umzug.')
L.dict('Hva ønsker du deg til jul?', 'Was wünschst du dir zu Weihnachten?')
L.describe('Beschreibe ein wichtiges Fest aus deinem Heimatland und vergleiche es mit einem norwegischen Fest (7–9 Sätze). Benutze i, til, på und om korrekt.',
           ['i jula', 'til jul', 'på julaften', 'om vinteren', 'feire'],
           'I Tyskland feirer vi også jul, men litt annerledes. Allerede i adventstida går vi på julemarked og drikker gløgg. På julaften går mange i kirken om ettermiddagen, og om kvelden åpner vi gavene – akkurat som i Norge. Men vi spiser ofte pølser og potetsalat, ikke ribbe. Til jul får barna gaver fra «Christkind», ikke fra nissen. I jula besøker vi besteforeldrene. Om vinteren er det sjelden snø der jeg kommer fra, så jeg elsker den hvite jula i Norge.',
           ['Präpositionen korrekt.', 'Vergleich.'])
L.speak('I jula spiser vi ribbe, og på julaften åpner vi gavene.', 'An Weihnachten essen wir Schweinerippe, und an Heiligabend öffnen wir die Geschenke.')
L.save()

# ---------------- L02 Bräuche ----------------
L = Lesson('B1-M22-L02', 'Matpakke og dugnad: Bräuche',
           ['Typisch norwegische Bräuche (dugnad, matpakke, søndagstur) erklären', 'Gewohnheiten mit bruke å, ha for vane å, det er vanlig å ausdrücken', 'Bräuche vergleichen'], 'B1-M22-L01')
L.rule('B1-vane', 'Gewohnheiten und Bräuche',
       ['bruke å + Infinitiv = pflegen zu, normalerweise tun: Vi bruker å gå tur på søndager. Präteritum: Vi brukte å …',
        'ha for vane å = die Gewohnheit haben: Han har for vane å komme for sent.',
        'det er vanlig å = es ist üblich: Det er vanlig å ta av seg skoene inne.',
        'det er tradisjon for å / det er skikk og bruk å = es ist Brauch: Det er tradisjon for å spise lutefisk før jul.',
        'pleie å (schon bekannt) = bruke å; beide sind gleich häufig.',
        'Verneint: Det er ikke vanlig å … / Vi bruker ikke å …'],
       table=(['Ausdruck', 'Beispiel'], [['bruke å', 'Jeg bruker å sykle til jobben.'], ['pleie å', 'Vi pleier å spise klokka fire.'], ['ha for vane å', 'Hun har for vane å lese før hun sovner.'], ['det er vanlig å', 'Det er vanlig å ta av seg skoene.'], ['det er tradisjon for å', 'Det er tradisjon for å gå påsketur.']]),
       ex=[('Vi bruker å gå på ski på søndager.', 'Wir gehen sonntags normalerweise Ski fahren.'), ('Det er vanlig å ta med matpakke på jobben.', 'Es ist üblich, ein Lunchpaket zur Arbeit mitzunehmen.'), ('Han har for vane å glemme nøklene.', 'Er hat die Angewohnheit, die Schlüssel zu vergessen.')],
       mistakes=[('Vi bruker gå tur.', 'Vi bruker å gå tur.', 'bruke å + Infinitiv.'), ('Det er vanlig at ta av seg skoene.', 'Det er vanlig å ta av seg skoene.', 'å + Infinitiv.'), ('Han har vane å …', 'Han har for vane å …', 'Feste Wendung: ha for vane å.')])
L.noun('dugnad', 'm', 'gemeinschaftlicher Arbeitseinsatz', 'dugnaden', 'dugnader', 'dugnadene', 'På lørdag er det dugnad i borettslaget.', 'Am Samstag ist Arbeitseinsatz in der Wohnanlage.')
L.noun('matpakke', 'm', 'Lunchpaket, Brotdose', 'matpakken', 'matpakker', 'matpakkene', 'Har du smurt matpakke?', 'Hast du Brote geschmiert?', defSgAlt='matpakka')
L.noun('skikk', 'm', 'Brauch, Sitte', 'skikken', 'skikker', 'skikkene', 'Det er en gammel skikk.', 'Das ist ein alter Brauch.')
L.noun('vane', 'm', 'Gewohnheit', 'vanen', 'vaner', 'vanene', 'Det er en dårlig vane.', 'Das ist eine schlechte Gewohnheit.')
L.noun('tradisjon', 'm', 'Tradition', 'tradisjonen', 'tradisjoner', 'tradisjonene', 'Det er en lang tradisjon.', 'Das ist eine lange Tradition.')
L.noun('borettslag', 'n', 'Wohnungsgenossenschaft', 'borettslaget', 'borettslag', 'borettslagene', 'Vi bor i et borettslag.', 'Wir wohnen in einer Wohnungsgenossenschaft.')
L.noun('kos', 'm', 'Gemütlichkeit', 'kosen', 'koser', 'kosene', 'Fredagskos er hellig for mange familier.', 'Der gemütliche Freitagabend ist vielen Familien heilig.')
L.phrase('ha for vane å', 'die Angewohnheit haben zu', 'Hun har for vane å stå opp tidlig.', 'Sie hat die Angewohnheit, früh aufzustehen.')
L.phrase('skikk og bruk', 'Sitte und Brauch', 'Det er skikk og bruk å takke for maten.', 'Es ist Sitte, sich für das Essen zu bedanken.')
L.phrase('takk for maten', 'danke für das Essen', '– Takk for maten! – Velbekomme!', '– Danke für das Essen! – Wohl bekomm’s!')
L.examples([('Det er vanlig å si «takk for maten» etter måltidet.', 'Es ist üblich, nach dem Essen «danke für das Essen» zu sagen.'), ('Om fredagen bruker mange familier å spise taco.', 'Freitags essen viele Familien gewöhnlich Tacos.'),
            ('Det er tradisjon for å gå søndagstur.', 'Es ist Tradition, einen Sonntagsausflug zu machen.'), ('Hvis du ikke kommer på dugnad, må du kanskje betale.', 'Wenn du nicht zum Arbeitseinsatz kommst, musst du vielleicht bezahlen.'), ('Han brukte å gå på kino hver fredag.', 'Er ging früher jeden Freitag ins Kino.')])
L.dialog('Dugnad i borettslaget', 'Zwei Nachbarn sprechen über den Arbeitseinsatz.', ('Per', 'Yuki'), [
    ('A', 'Kommer du på dugnaden på lørdag?', 'Kommst du am Samstag zum Arbeitseinsatz?'),
    ('B', 'Dugnad? Hva er det egentlig?', 'Arbeitseinsatz? Was ist das eigentlich?'),
    ('A', 'Det er en gammel skikk. Alle i borettslaget jobber sammen: Vi raker løv, vasker trappene og maler gjerdet.', 'Das ist ein alter Brauch. Alle in der Genossenschaft arbeiten zusammen: Wir rechen Laub, putzen die Treppen und streichen den Zaun.'),
    ('B', 'Får man betalt?', 'Wird man bezahlt?'),
    ('A', 'Nei, men det er vanlig å avslutte med pølser og kaffe. Det er hyggelig!', 'Nein, aber es ist üblich, mit Würstchen und Kaffee abzuschließen. Das ist gemütlich!'),
    ('B', 'Da kommer jeg. I Japan bruker vi også å rydde sammen i nabolaget.', 'Dann komme ich. In Japan räumen wir auch gewöhnlich gemeinsam im Viertel auf.')])
L.cw('Vi ___ å gå tur på søndager.', 'Wir machen sonntags gewöhnlich einen Spaziergang.', ['bruker', 'har', 'er'], 'bruker', 'B1-vane')
L.cw('Det er ___ å ta av seg skoene.', 'Es ist üblich, die Schuhe auszuziehen.', ['vanlig', 'vane', 'vant'], 'vanlig', 'B1-vane')
L.cw('Han har for ___ å komme for sent.', 'Er hat die Angewohnheit, zu spät zu kommen.', ['vane', 'vanlig', 'skikk'], 'vane', 'B1-vane')
L.cw('Det er ___ for å spise ribbe.', 'Es ist Tradition, Schweinerippe zu essen.', ['tradisjon', 'vanlig', 'skikk og'], 'tradisjon', 'B1-vane')
L.cw('På lørdag er det ___ i borettslaget.', 'Am Samstag ist Arbeitseinsatz in der Genossenschaft.', ['dugnad', 'matpakke', 'kos'], 'dugnad', 'B1-vane')
L.cw('– Takk for maten! – ___!', '– Danke für das Essen! – Wohl bekomm’s!', ['Velbekomme', 'Vær så god', 'Takk selv'], 'Velbekomme', 'B1-vane')
L.fix('Vi bruker spise klokka fem.', 'Vi bruker å spise klokka fem.', 'missing', 'bruke å.', 'B1-vane')
L.fix('Det er vanlig at si takk for maten.', 'Det er vanlig å si takk for maten.', 'grammar', 'å + Infinitiv.', 'B1-vane')
L.fix('Hun har vane å lese om kvelden.', 'Hun har for vane å lese om kvelden.', 'missing', 'ha for vane å.', 'B1-vane')
L.mq('Vi spiser vanligvis taco på fredager.', ['Vi bruker å spise taco på fredager.', 'Vi pleier å spise taco på fredager.'], 'Formuliere mit «bruke å» oder «pleie å».', 'Umformung', 'B1-vane')
L.mq('Mange nordmenn tar med matpakke.', ['Det er vanlig å ta med matpakke.'], 'Formuliere mit «det er vanlig å».', 'Umformung', 'B1-vane')
L.tno('Es ist üblich, die Schuhe auszuziehen.', ['Det er vanlig å ta av seg skoene.', 'Det er vanlig å ta av skoene.'], 'B1-vane')
L.tno('Das ist eine schlechte Gewohnheit.', ['Det er en dårlig vane.'], 'B1-vane')
L.tno('Hast du Brote geschmiert?', ['Har du smurt matpakke?', 'Har du smurt matpakken?'], 'B1-vane')
L.tde('Han brukte å gå på kino hver fredag.', ['Er ging früher jeden Freitag ins Kino.', 'Er ging gewöhnlich jeden Freitag ins Kino.'], 'B1-vane')
L.word_in('Brauch, Sitte', 'skikk', None, 'B1-vane')
L.word_in('Gewohnheit', 'vane', None, 'B1-vane')
L.word_in('Wohnungsgenossenschaft', 'borettslag', None, 'B1-vane')
L.listen('Was macht man beim Arbeitseinsatz?', 'Vi raker løv, vasker trappene og maler gjerdet.', ['Laub rechen, Treppen putzen, Zaun streichen', 'Kochen und essen', 'Bäume pflanzen'], 'Laub rechen, Treppen putzen, Zaun streichen')
L.listen('Wie endet der Arbeitseinsatz?', 'Det er vanlig å avslutte med pølser og kaffe.', ['Mit Würstchen und Kaffee', 'Mit einem Konzert', 'Mit Bier'], 'Mit Würstchen und Kaffee')
L.dict('Det er vanlig å ta med matpakke på jobben.', 'Es ist üblich, ein Lunchpaket zur Arbeit mitzunehmen.')
L.dict('Vi bruker å gå på ski på søndager.', 'Wir gehen sonntags gewöhnlich Ski fahren.')
L.essay('Welche norwegischen Bräuche findest du gut, welche seltsam? Vergleiche mit deinem Land (100–120 Wörter). Benutze bruke å, det er vanlig å, ha for vane å, det er tradisjon for å.',
        ['bruke å', 'det er vanlig å', 'ha for vane å', 'det er tradisjon for å', 'dugnad', 'matpakke'],
        'Da jeg kom til Norge, var det mye som var nytt. Det er for eksempel vanlig å spise matpakke til lunsj, også på jobben. Hjemme i Italia bruker vi å spise varm mat midt på dagen, så det var rart i begynnelsen. Men nå liker jeg det – det er praktisk og billig. Jeg liker også dugnaden. Det er tradisjon for å jobbe sammen i nabolaget, og etterpå spiser alle sammen. Det synes jeg er fint. Det jeg synes er litt rart, er at mange har for vane å ikke hilse på naboene i trappa. I Italia er det vanlig å snakke med alle!',
        ['Ausdrücke korrekt.', 'Vergleich.'], minWords=100)
L.speak('Det er vanlig å ta med matpakke, og vi bruker å gå tur på søndager.', 'Es ist üblich, ein Lunchpaket mitzunehmen, und wir machen sonntags gewöhnlich einen Ausflug.')
L.save()

# ---------------- L03 Kunst und Literatur, Genitiv ----------------
L = Lesson('B1-M22-L03', 'Ibsen, Munch og Grieg',
           ['Berühmte norwegische Künstler und Werke kennenlernen', 'Besitz und Zugehörigkeit mit -s, til und på ausdrücken', 'Über Kunst und Kultur sprechen'], 'B1-M22-L02')
L.rule('B1-genitiv', 'Genitiv: -s, til, på',
       ['s-Genitiv (vor allem bei Namen und Personen): Ibsens skuespill, Munchs malerier, Norges hovedstad. Danach ist das Substantiv UNBESTIMMT: Munchs bilde (nicht *Munchs bildet).',
        'til + Person (gesprochen sehr häufig): skuespillene til Ibsen, bilen til Kari. Hier ist das Substantiv BESTIMMT.',
        'på bei Teilen von Dingen: taket på huset, døra på bilen, prisen på billetten.',
        'Andere Präpositionen: hovedstaden i Norge, sentrum av byen, lederen for gruppen.',
        'Name auf -s: Mons\' bil / bilen til Mons.'],
       table=(['Struktur', 'Beispiel', 'Form'], [['Name + s', 'Ibsens skuespill', 'unbestimmt'], ['… til + Person', 'skuespillene til Ibsen', 'bestimmt'], ['… på + Ding', 'taket på museet', 'bestimmt'], ['… i + Ort', 'museene i Oslo', 'bestimmt']]),
       ex=[('«Skrik» er Munchs mest kjente bilde.', '«Der Schrei» ist Munchs bekanntestes Bild.'), ('Musikken til Grieg spilles over hele verden.', 'Griegs Musik wird auf der ganzen Welt gespielt.'), ('Prisen på billetten er 200 kroner.', 'Der Preis für die Karte beträgt 200 Kronen.')],
       mistakes=[('Ibsens skuespillene', 'Ibsens skuespill', 'Nach -s: unbestimmt.'), ('bilen av Kari', 'bilen til Kari / Karis bil', 'Person → til.'), ('taket til huset', 'taket på huset', 'Teil eines Dings → på.')])
L.noun('maleri', 'n', 'Gemälde', 'maleriet', 'malerier', 'maleriene', 'Maleriet henger i Nasjonalmuseet.', 'Das Gemälde hängt im Nationalmuseum.')
L.noun('skuespill', 'n', 'Theaterstück', 'skuespillet', 'skuespill', 'skuespillene', 'Ibsen skrev mange skuespill.', 'Ibsen schrieb viele Theaterstücke.')
L.noun('kunstner', 'm', 'Künstler(in)', 'kunstneren', 'kunstnere', 'kunstnerne', 'Munch er en berømt kunstner.', 'Munch ist ein berühmter Künstler.')
L.noun('forfatter', 'm', 'Schriftsteller(in)', 'forfatteren', 'forfattere', 'forfatterne', 'Hvem er din favorittforfatter?', 'Wer ist dein Lieblingsschriftsteller?')
L.noun('komponist', 'm', 'Komponist(in)', 'komponisten', 'komponister', 'komponistene', 'Grieg var komponist fra Bergen.', 'Grieg war ein Komponist aus Bergen.')
L.noun('utstilling', 'm', 'Ausstellung', 'utstillingen', 'utstillinger', 'utstillingene', 'Utstillingen åpner i juni.', 'Die Ausstellung öffnet im Juni.')
L.noun('verk', 'n', 'Werk', 'verket', 'verk', 'verkene', 'Det er et av hans viktigste verk.', 'Es ist eines seiner wichtigsten Werke.')
L.adj('berømt', 'berühmt', 'berømt', 'berømte', 'Hun ble berømt over natta.', 'Sie wurde über Nacht berühmt.')
L.verb('male', 'malen', 'maler', 'malte', 'har malt', 'Munch malte «Skrik» i 1893.', 'Munch malte den «Schrei» 1893.')
L.verb('komponere', 'komponieren', 'komponerer', 'komponerte', 'har komponert', 'Grieg komponerte musikken til «Peer Gynt».', 'Grieg komponierte die Musik zu «Peer Gynt».')
L.examples([('Ibsens «Et dukkehjem» handler om kvinners frihet.', 'Ibsens «Ein Puppenheim» handelt von der Freiheit der Frauen.'), ('Maleriene til Munch er ofte mørke og triste.', 'Munchs Gemälde sind oft dunkel und traurig.'),
            ('Norges mest kjente komponist er Edvard Grieg.', 'Norwegens bekanntester Komponist ist Edvard Grieg.'), ('Taket på operaen i Oslo kan man gå på.', 'Auf dem Dach der Oper in Oslo kann man laufen.'), ('Utstillingen viser verk av unge samiske kunstnere.', 'Die Ausstellung zeigt Werke junger samischer Künstler.')])
L.reading('Tre store nordmenn', [('Henrik Ibsen (1828–1906) regnes som en av verdens viktigste dramatikere.', 'Henrik Ibsen (1828–1906) gilt als einer der wichtigsten Dramatiker der Welt.'),
                                 ('Ibsens skuespill, som «Et dukkehjem» og «Peer Gynt», spilles fortsatt på teatre over hele verden.', 'Ibsens Stücke wie «Ein Puppenheim» und «Peer Gynt» werden immer noch in Theatern auf der ganzen Welt gespielt.'),
                                 ('Musikken til «Peer Gynt» ble komponert av Edvard Grieg fra Bergen.', 'Die Musik zu «Peer Gynt» wurde von Edvard Grieg aus Bergen komponiert.'),
                                 ('Griegs hjem, Troldhaugen, er i dag et museum.', 'Griegs Zuhause, Troldhaugen, ist heute ein Museum.'),
                                 ('Edvard Munch malte «Skrik», et av de mest berømte maleriene i verden.', 'Edvard Munch malte den «Schrei», eines der berühmtesten Gemälde der Welt.'),
                                 ('Munchs verk kan man se på MUNCH-museet i Bjørvika i Oslo.', 'Munchs Werke kann man im MUNCH-Museum in Bjørvika in Oslo sehen.')],
          [('Wer komponierte die Musik zu «Peer Gynt»?', ['Grieg', 'Ibsen', 'Munch'], 'Grieg'),
           ('Was ist Troldhaugen heute?', ['Ein Museum', 'Ein Theater', 'Ein Hotel'], 'Ein Museum'),
           ('Wo kann man Munchs Werke sehen?', ['Im MUNCH-Museum in Oslo', 'In Bergen', 'In Trondheim'], 'Im MUNCH-Museum in Oslo')])
L.cw('«Skrik» er Munchs mest kjente ___.', '«Der Schrei» ist Munchs bekanntestes Bild.', ['bilde', 'bildet', 'bilder'], 'bilde', 'B1-genitiv')
L.cw('Musikken ___ Grieg er vakker.', 'Griegs Musik ist schön.', ['til', 'av', 'på'], 'til', 'B1-genitiv')
L.cw('Prisen ___ billetten er 200 kroner.', 'Der Preis für die Karte beträgt 200 Kronen.', ['på', 'til', 'av'], 'på', 'B1-genitiv')
L.cw('___ hovedstad er Oslo.', 'Norwegens Hauptstadt ist Oslo.', ['Norges', 'Norge', 'Norgets'], 'Norges', 'B1-genitiv')
L.cw('Munch ___ «Skrik» i 1893.', 'Munch malte den «Schrei» 1893.', ['malte', 'malet', 'maler'], 'malte', 'B1-genitiv')
L.cw('Utstillingen viser ___ av unge kunstnere.', 'Die Ausstellung zeigt Werke junger Künstler.', ['verk', 'verket', 'verker'], 'verk', 'B1-genitiv')
L.mq('skuespillene til Ibsen', ['Ibsens skuespill'], 'Formuliere mit -s-Genitiv.', 'Genitiv', 'B1-genitiv')
L.mq('Karis bil', ['bilen til Kari'], 'Formuliere mit «til».', 'Genitiv', 'B1-genitiv')
L.mq('Munchs malerier', ['maleriene til Munch'], 'Formuliere mit «til».', 'Genitiv', 'B1-genitiv')
L.fix('Ibsens skuespillet er lange.', ['Ibsens skuespill er lange.'], 'form', 'Nach -s-Genitiv: unbestimmt.', 'B1-genitiv')
L.fix('Taket til huset er rødt.', 'Taket på huset er rødt.', 'preposition', 'Teil eines Dings → på.', 'B1-genitiv')
L.fix('Dette er bilen av Kari.', ['Dette er bilen til Kari.', 'Dette er Karis bil.'], 'preposition', 'Person → til oder -s.', 'B1-genitiv')
L.tno('Griegs Musik ist weltberühmt.', ['Musikken til Grieg er verdensberømt.', 'Griegs musikk er verdensberømt.'], 'B1-genitiv')
L.tno('Wer ist dein Lieblingsschriftsteller?', ['Hvem er favorittforfatteren din?', 'Hvem er din favorittforfatter?'], 'B1-genitiv')
L.tno('Die Ausstellung öffnet im Juni.', ['Utstillingen åpner i juni.'], 'B1-genitiv')
L.tde('Taket på operaen i Oslo kan man gå på.', ['Auf dem Dach der Oper in Oslo kann man laufen.', 'Auf das Dach der Oper in Oslo kann man gehen.'], 'B1-genitiv')
L.word_in('Gemälde', 'maleri', None, 'B1-genitiv')
L.word_in('Theaterstück', 'skuespill', None, 'B1-genitiv')
L.word_in('berühmt', 'berømt', None, 'B1-genitiv')
L.listen('Wie gilt Ibsen?', 'Henrik Ibsen regnes som en av verdens viktigste dramatikere.', ['Als einer der wichtigsten Dramatiker', 'Als Maler', 'Als Komponist'], 'Als einer der wichtigsten Dramatiker')
L.listen('Woher kam Grieg?', 'Musikken ble komponert av Edvard Grieg fra Bergen.', ['Aus Bergen', 'Aus Oslo', 'Aus Trondheim'], 'Aus Bergen')
L.dict('Musikken til Grieg spilles over hele verden.', 'Griegs Musik wird auf der ganzen Welt gespielt.')
L.dict('«Skrik» er Munchs mest kjente bilde.', '«Der Schrei» ist Munchs bekanntestes Bild.')
L.describe('Stelle einen Künstler, eine Schriftstellerin oder einen Musiker aus deinem Land vor (6–8 Sätze): Leben, wichtige Werke, warum du sie/ihn magst. Benutze mindestens zweimal -s-Genitiv und zweimal «til».',
           ['-s (Genitiv)', 'til', 'verk', 'berømt', 'kunstner/forfatter'],
           'En av Tysklands mest berømte forfattere er Thomas Mann. Han ble født i Lübeck i 1875. Manns første roman, «Buddenbrooks», handler om en rik familie som mister alt. Romanene til Thomas Mann er lange, men veldig gode. Han fikk Nobelprisen i 1929. Under krigen bodde han i USA. Huset til familien Mann i Lübeck er i dag et museum. Jeg liker bøkene hans fordi de beskriver mennesker så presist.',
           ['Genitivformen korrekt.', 'Informativ.'])
L.speak('Ibsens skuespill og musikken til Grieg er kjent over hele verden.', 'Ibsens Stücke und Griegs Musik sind auf der ganzen Welt bekannt.')
L.save()
