import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bestimmte Form ----------------
L = Lesson('A2-M11-L01', 'Die bestimmte Form der Adjektive',
           ['Die bestimmte Form der Adjektive mit -e bilden', 'Wissen, wann die bestimmte Form nötig ist', 'Unregelmäßige Formen wie lille und små kennen'], 'A2-M10-L03')
L.rule('A2-adj-bestemt', 'Bestimmte Form: immer -e',
       ['Ein Adjektiv hat drei unbestimmte Formen (en fin bil, et fint hus, fine biler) – aber nur EINE bestimmte Form: -e. Sie gilt für alle Genera und Singular wie Plural.',
        'Die bestimmte Form steht, wenn vor dem Adjektiv ein «bestimmendes» Wort steht: den/det/de, denne/dette/disse, ein Possessiv (min, din …) oder ein Genitiv (Olas, Norges).',
        'Beispiele: den fine bilen, det fine huset, de fine bilene; min fine bil, Olas fine hus.',
        'Adjektive, die schon auf -e enden oder unveränderlich sind, bleiben gleich: den moderne leiligheten, det rosa huset.',
        'Unregelmäßig: liten → den lille gutten (Sg.), de små barna (Pl.). gammel → den gamle mannen. Adjektive auf -el/-en/-er verlieren das e: sulten → den sultne hunden, vakker → det vakre landskapet.'],
       table=(['unbestimmt', 'bestimmt'], [['en fin bil', 'den fine bilen'], ['et fint hus', 'det fine huset'], ['fine biler', 'de fine bilene'], ['en liten gutt', 'den lille gutten'],
                                         ['små barn', 'de små barna'], ['en gammel mann', 'den gamle mannen'], ['et vakkert land', 'det vakre landet']]),
       ex=[('Den nye kollegaen er fra Spania.', 'Der neue Kollege ist aus Spanien.'), ('Det lille huset er vårt.', 'Das kleine Haus gehört uns.'), ('De gamle bildene ligger i skuffen.', 'Die alten Bilder liegen in der Schublade.')],
       mistakes=[('det fint huset', 'det fine huset', 'Bestimmte Form: -e.'), ('den liten gutten', 'den lille gutten', 'liten → lille.'), ('de lille barna', 'de små barna', 'Plural: små.'), ('det vakkere landet', 'det vakre landet', '-er-Adjektiv: vakre.')])
L.adj('ny', 'neu', 'nytt', 'nye', 'en ny bil', 'ein neues Auto', definite='nye')
L.adj('liten', 'klein', 'lite', 'små', 'en liten gutt', 'ein kleiner Junge', fem='lita', definite='lille')
L.adj('gammel', 'alt', 'gammelt', 'gamle', 'en gammel mann', 'ein alter Mann', definite='gamle')
L.adj('sulten', 'hungrig', 'sultent', 'sultne', 'en sulten hund', 'ein hungriger Hund', definite='sultne')
L.adj('moderne', 'modern', 'moderne', 'moderne', 'en moderne leilighet', 'eine moderne Wohnung', definite='moderne')
L.adj('rød', 'rot', 'rødt', 'røde', 'den røde jakka', 'die rote Jacke', definite='røde')
L.adj('hvit', 'weiß', 'hvitt', 'hvite', 'det hvite huset', 'das weiße Haus', definite='hvite')
L.noun('landskap', 'n', 'Landschaft', 'landskapet', 'landskap', 'landskapene', 'Det vakre landskapet i Lofoten.', 'Die schöne Landschaft auf den Lofoten.')
L.noun('gutt', 'm', 'Junge', 'gutten', 'gutter', 'guttene', 'Den lille gutten gråter.', 'Der kleine Junge weint.')
L.noun('skuff', 'm', 'Schublade', 'skuffen', 'skuffer', 'skuffene', 'Nøklene ligger i den øverste skuffen.', 'Die Schlüssel liegen in der obersten Schublade.')
L.examples([('Den røde jakka er min, den blå er din.', 'Die rote Jacke ist meine, die blaue ist deine.'), ('Det lille barnet sover.', 'Das kleine Kind schläft.'),
            ('De små barna leker ute.', 'Die kleinen Kinder spielen draußen.'), ('Den gamle mannen på hjørnet er naboen min.', 'Der alte Mann an der Ecke ist mein Nachbar.'), ('Det hvite huset ved sjøen er til salgs.', 'Das weiße Haus am Meer steht zum Verkauf.')])
L.dialog('I klesbutikken', 'Eine Kundin probiert Jacken an.', ('Kunde', 'Ekspeditør'), [
    ('A', 'Kan jeg prøve den røde jakka i vinduet?', 'Kann ich die rote Jacke im Schaufenster anprobieren?'),
    ('B', 'Selvfølgelig. Hvilken størrelse?', 'Natürlich. Welche Größe?'),
    ('A', 'Medium. Og har dere den samme jakka i svart?', 'Medium. Und haben Sie dieselbe Jacke in Schwarz?'),
    ('B', 'Ja, men den svarte er litt dyrere.', 'Ja, aber die schwarze ist etwas teurer.'),
    ('A', 'Hm. Den røde er fin, men den lille lomma er for liten for telefonen min.', 'Hm. Die rote ist schön, aber die kleine Tasche ist zu klein für mein Handy.'),
    ('B', 'Da kan du se på de nye vinterjakkene der borte.', 'Dann kannst du dir die neuen Winterjacken dort drüben ansehen.')])
for q, a in [('det (fin) huset', 'fine'), ('den (gammel) mannen', 'gamle'), ('det (liten) barnet', 'lille'), ('de (liten) barna', 'små'), ('det (vakker) landskapet', 'vakre'), ('den (sulten) hunden', 'sultne'),
             ('de (ny) skoene', 'nye'), ('den (moderne) leiligheten', 'moderne')]:
    L.adjf(q, 'bestimmte Form', [a, q.split(' (')[0] + ' ' + a + ' ' + q.split(') ')[1]], 'A2-adj-bestemt')
L.cw('Jeg liker det ___ huset ved sjøen.', 'Ich mag das weiße Haus am Meer.', ['hvite', 'hvitt', 'hvit'], 'hvite', 'A2-adj-bestemt')
L.cw('De ___ barna sover.', 'Die kleinen Kinder schlafen.', ['små', 'lille', 'lite'], 'små', 'A2-adj-bestemt')
L.cw('Den ___ gutten heter Emil.', 'Der kleine Junge heißt Emil.', ['lille', 'liten', 'små'], 'lille', 'A2-adj-bestemt')
L.fix('Det gammelt huset er rødt.', 'Det gamle huset er rødt.', 'form', 'Bestimmte Form: gamle.', 'A2-adj-bestemt')
L.fix('De lille hundene bjeffer.', 'De små hundene bjeffer.', 'form', 'Plural: små.', 'A2-adj-bestemt')
L.tno('Der neue Kollege ist aus Spanien.', 'Den nye kollegaen er fra Spania.', 'A2-adj-bestemt')
L.tno('Die kleinen Kinder spielen draußen.', 'De små barna leker ute.', 'A2-adj-bestemt', [('lille barna', 'form', 'Plural von liten: små.')])
L.tno('Das alte Haus ist rot.', 'Det gamle huset er rødt.', 'A2-adj-bestemt')
L.tde('Det hvite huset ved sjøen er til salgs.', ['Das weiße Haus am Meer steht zum Verkauf.', 'Das weiße Haus am Meer ist zu verkaufen.'], 'A2-adj-bestemt')
L.listen('Welche Jacke möchte die Kundin anprobieren?', 'Kan jeg prøve den røde jakka i vinduet?', ['Die rote', 'Die schwarze', 'Die blaue'], 'Die rote')
L.listen('Was stört die Kundin an der roten Jacke?', 'Den røde er fin, men den lille lomma er for liten for telefonen min.', ['Die Tasche ist zu klein.', 'Sie ist zu teuer.', 'Die Farbe.'], 'Die Tasche ist zu klein.')
L.dict('De små barna leker ute.', 'Die kleinen Kinder spielen draußen.')
L.dict('Den gamle mannen på hjørnet er naboen min.', 'Der alte Mann an der Ecke ist mein Nachbar.')
L.describe('Beschreibe drei Dinge in deinem Zimmer mit bestimmten Adjektivformen (den …, det …, de …).',
           ['den store', 'det lille', 'de gamle', 'den nye'],
           'Den store sofaen står ved vinduet. Det lille bordet er fra IKEA. De gamle bøkene står i hylla. Den nye lampa er hvit.',
           ['den/det/de + Adjektiv-e + bestimmtes Substantiv.', 'liten → lille / små.'])
L.speak('Kan jeg prøve den røde jakka i vinduet?', 'Kann ich die rote Jacke im Schaufenster anprobieren?')
L.save()

# ---------------- L02 Possessiv + Adjektiv ----------------
L = Lesson('A2-M11-L02', 'Min nye jobb: Possessiv und Adjektiv',
           ['Possessiv + Adjektiv + Substantiv bilden', 'Beide Stellungen des Possessivs kennen', 'Mit «egen» ausdrücken, dass etwas jemandem selbst gehört'], 'A2-M11-L01')
L.rule('A2-poss-adj', 'Possessiv vor dem Substantiv + Adjektiv',
       ['Steht das Possessiv VOR dem Substantiv, ist das Substantiv unbestimmt und das Adjektiv bestimmt (-e): min nye jobb, mitt gamle hus, mine beste venner.',
        'Steht das Possessiv NACH dem Substantiv (häufiger im Gespräch), steht vor dem Adjektiv «den/det/de» und das Substantiv ist bestimmt: den nye jobben min, det gamle huset mitt.',
        'Beide Varianten bedeuten dasselbe. Die Variante mit vorangestelltem Possessiv betont den Besitzer: Det er MIN bil, ikke din.',
        'egen (eigen): min egen bil, mitt eget rom, mine egne barn.'],
       table=(['Possessiv vorn', 'Possessiv hinten'], [['min nye jobb', 'den nye jobben min'], ['mitt gamle hus', 'det gamle huset mitt'], ['mine beste venner', 'de beste vennene mine'], ['hennes lille datter', 'den lille dattera hennes']]),
       ex=[('Min nye jobb er spennende.', 'Meine neue Stelle ist spannend.'), ('Det gamle huset vårt er solgt.', 'Unser altes Haus ist verkauft.'), ('Hun har sitt eget firma.', 'Sie hat ihre eigene Firma.')],
       mistakes=[('min ny jobb', 'min nye jobb', 'Nach Possessiv: bestimmte Adjektivform.'), ('min nye jobben', 'min nye jobb', 'Possessiv vorn → Substantiv unbestimmt.'), ('nye jobben min', 'den nye jobben min', 'Mit Adjektiv: den davor.')])
L.adj('egen', 'eigen', 'eget', 'egne', 'Jeg har mitt eget rom.', 'Ich habe mein eigenes Zimmer.', definite='egne')
L.adj('beste', 'beste(r)', 'beste', 'beste', 'Hun er min beste venninne.', 'Sie ist meine beste Freundin.')
L.adj('forrige', 'vorige(r), letzte(r)', 'forrige', 'forrige', 'Min forrige jobb var kjedelig.', 'Meine letzte Stelle war langweilig.')
L.noun('firma', 'n', 'Firma', 'firmaet', 'firmaer', 'firmaene', 'Hun har sitt eget firma.', 'Sie hat ihre eigene Firma.')
L.noun('venninne', 'f', 'Freundin', 'venninna', 'venninner', 'venninnene', 'Min beste venninne bor i Oslo.', 'Meine beste Freundin wohnt in Oslo.')
L.noun('sjef', 'm', 'Chef, Chefin', 'sjefen', 'sjefer', 'sjefene', 'Den nye sjefen min er hyggelig.', 'Meine neue Chefin ist nett.')
L.noun('arbeidsplass', 'm', 'Arbeitsplatz', 'arbeidsplassen', 'arbeidsplasser', 'arbeidsplassene', 'Min nye arbeidsplass ligger i sentrum.', 'Mein neuer Arbeitsplatz liegt im Zentrum.')
L.verb('trives', 'sich wohlfühlen', 'trives', 'trivdes', 'har trivdes', 'Jeg trives i den nye jobben min.', 'Ich fühle mich in meiner neuen Stelle wohl.')
L.examples([('Min nye sjef er veldig hyggelig.', 'Meine neue Chefin ist sehr nett.'), ('Den forrige jobben min var kjedelig.', 'Meine letzte Stelle war langweilig.'), ('Barna har hvert sitt eget rom.', 'Die Kinder haben jedes ihr eigenes Zimmer.'),
            ('Mine beste venner bor i Tyskland.', 'Meine besten Freunde wohnen in Deutschland.'), ('Jeg trives godt på den nye arbeidsplassen min.', 'Ich fühle mich an meinem neuen Arbeitsplatz wohl.')])
L.dialog('Ny jobb', 'Zwei alte Freunde treffen sich zufällig.', ('Ola', 'Kari'), [
    ('A', 'Hei! Jeg hørte at du har fått ny jobb?', 'Hallo! Ich habe gehört, du hast eine neue Stelle?'),
    ('B', 'Ja! Den nye jobben min er i et lite IT-firma.', 'Ja! Meine neue Stelle ist in einer kleinen IT-Firma.'),
    ('A', 'Trives du bedre enn i den forrige jobben din?', 'Fühlst du dich wohler als in deiner letzten Stelle?'),
    ('B', 'Mye bedre. Min nye sjef er fantastisk, og jeg har mitt eget kontor.', 'Viel wohler. Meine neue Chefin ist fantastisch, und ich habe mein eigenes Büro.'),
    ('A', 'Eget kontor! Det har ikke jeg en gang.', 'Ein eigenes Büro! Das habe nicht mal ich.'),
    ('B', 'Kanskje du også trenger en ny jobb?', 'Vielleicht brauchst du auch eine neue Stelle?')])
L.cw('Min ___ jobb er spennende.', 'Meine neue Stelle ist spannend.', ['nye', 'ny', 'nytt'], 'nye', 'A2-poss-adj')
L.cw('Det gamle ___ mitt er solgt.', 'Mein altes Haus ist verkauft.', ['huset', 'hus', 'husene'], 'huset', 'A2-poss-adj')
L.cw('Jeg har mitt ___ rom.', 'Ich habe mein eigenes Zimmer.', ['eget', 'egen', 'egne'], 'eget', 'A2-poss-adj')
L.cw('Mine ___ venner bor i Tyskland.', 'Meine besten Freunde wohnen in Deutschland.', ['beste', 'best', 'bedre'], 'beste', 'A2-poss-adj')
L.mq('min nye jobb', 'den nye jobben min', 'Possessiv nach hinten', 'Schreibe die andere Variante', 'A2-poss-adj')
L.mq('det store rommet vårt', 'vårt store rom', 'Possessiv nach vorn', 'Schreibe die andere Variante', 'A2-poss-adj')
L.mq('mine gamle sko', 'de gamle skoene mine', 'Possessiv nach hinten', 'Schreibe die andere Variante', 'A2-poss-adj')
L.fix('Min ny sykkel er rød.', 'Min nye sykkel er rød.', 'form', 'Nach Possessiv: nye.', 'A2-poss-adj')
L.fix('Min nye sykkelen er rød.', 'Min nye sykkel er rød.', 'form', 'Possessiv vorn → Substantiv unbestimmt.', 'A2-poss-adj')
L.fix('Nye bilen min er rask.', 'Den nye bilen min er rask.', 'missing', 'Mit Adjektiv braucht man «den».', 'A2-poss-adj')
L.tno('Meine neue Chefin ist sehr nett.', ['Min nye sjef er veldig hyggelig.', 'Den nye sjefen min er veldig hyggelig.'], 'A2-poss-adj')
L.tno('Ich habe mein eigenes Büro.', 'Jeg har mitt eget kontor.', 'A2-poss-adj')
L.tno('Unser altes Haus ist verkauft.', ['Det gamle huset vårt er solgt.', 'Vårt gamle hus er solgt.'], 'A2-poss-adj')
L.tde('Jeg trives godt på den nye arbeidsplassen min.', ['Ich fühle mich an meinem neuen Arbeitsplatz wohl.', 'Ich fühle mich an meinem neuen Arbeitsplatz gut.'], 'A2-poss-adj')
L.listen('Wo arbeitet Kari jetzt?', 'Den nye jobben min er i et lite IT-firma.', ['In einer kleinen IT-Firma', 'In einem großen Büro', 'Zu Hause'], 'In einer kleinen IT-Firma')
L.dict('Min nye sjef er veldig hyggelig.', 'Meine neue Chefin ist sehr nett.')
L.dict('Barna har hvert sitt eget rom.', 'Die Kinder haben jedes ihr eigenes Zimmer.')
L.open('Vergleiche deine jetzige Wohnung oder Arbeit mit der früheren (4–5 Sätze). Benutze beide Possessiv-Stellungen und «egen».',
       ['min nye', 'den gamle … min', 'mitt eget', 'forrige'],
       'Min nye leilighet er større enn den gamle. Den gamle leiligheten min lå i sentrum. Nå har jeg mitt eget arbeidsrom. Det forrige kjøkkenet mitt var veldig lite. Jeg trives bedre i den nye leiligheten min.',
       ['Possessiv vorn: Substantiv unbestimmt.', 'Possessiv hinten: den/det/de + bestimmtes Substantiv.', 'egen/eget/egne.'])
L.speak('Den nye jobben min er spennende, og jeg har mitt eget kontor.', 'Meine neue Stelle ist spannend, und ich habe mein eigenes Büro.')
L.save()

# ---------------- L03 Genitiv ----------------
L = Lesson('A2-M11-L03', 'Genitiv: Olas nye bil, Norges største by',
           ['Den Genitiv mit -s bilden', 'Genitiv + Adjektiv richtig verwenden', 'Alternativen mit til, på und sin kennen'], 'A2-M11-L02')
L.rule('A2-genitiv', 'Genitiv mit -s',
       ['Den Besitz drückt man mit -s am Namen oder Substantiv aus – ohne Apostroph: Olas bil, Norges hovedstad, mammas kake.',
        'Nach dem Genitiv ist das Substantiv unbestimmt und das Adjektiv bestimmt (wie nach einem Possessiv): Olas nye bil, Norges største by.',
        'Endet der Name auf -s, -x oder -z, schreibt man einen Apostroph: Lars\' bil, Max\' hus.',
        'Im Gespräch häufig: Präposition til (bei Personen): bilen til Ola, den nye bilen til Ola. Bei Dingen oft på/i: taket på huset, navnet på gata.',
        'Mit Substantiven: bestemt form + s: bilens farge, barnas rom (eher schriftlich).'],
       table=(['Genitiv -s', 'mit Präposition'], [['Olas bil', 'bilen til Ola'], ['Olas nye bil', 'den nye bilen til Ola'], ['Norges hovedstad', 'hovedstaden i Norge'], ['husets tak', 'taket på huset']]),
       ex=[('Annas mann er lege.', 'Annas Mann ist Arzt.'), ('Bergen er Norges nest største by.', 'Bergen ist Norwegens zweitgrößte Stadt.'), ('Den nye kjæresten til Siri er fra Island.', 'Siris neuer Freund ist aus Island.')],
       mistakes=[("Ola's bil", 'Olas bil', 'Kein Apostroph.'), ('Olas bilen', 'Olas bil', 'Nach Genitiv: unbestimmt.'), ('Olas ny bil', 'Olas nye bil', 'Adjektiv bestimmt.')])
L.noun('hovedstad', 'm', 'Hauptstadt', 'hovedstaden', 'hovedsteder', 'hovedstedene', 'Oslo er Norges hovedstad.', 'Oslo ist Norwegens Hauptstadt.')
L.noun('tak', 'n', 'Dach; Decke', 'taket', 'tak', 'takene', 'Taket på huset er rødt.', 'Das Dach des Hauses ist rot.')
L.noun('kjæreste', 'm', 'Freund, Freundin (Partner)', 'kjæresten', 'kjærester', 'kjærestene', 'Kjæresten til Siri er fra Island.', 'Siris Freund ist aus Island.')
L.noun('bursdag', 'm', 'Geburtstag', 'bursdagen', 'bursdager', 'bursdagene', 'Mammas bursdag er i mai.', 'Mamas Geburtstag ist im Mai.')
L.noun('kake', 'f', 'Kuchen', 'kaka', 'kaker', 'kakene', 'Mormors kake er den beste.', 'Omas Kuchen ist der beste.')
L.word('nest største', 'zweitgrößte(r)', 'adjective', 'Bergen er Norges nest største by.', 'Bergen ist Norwegens zweitgrößte Stadt.')
L.word('navnet på', 'der Name von', 'phrase', 'Hva er navnet på gata?', 'Wie heißt die Straße?')
L.examples([('Mormors kake er den beste i verden.', 'Omas Kuchen ist der beste der Welt.'), ('Hva er navnet på den nye restauranten?', 'Wie heißt das neue Restaurant?'),
            ('Pers nye leilighet ligger på Grünerløkka.', 'Pers neue Wohnung liegt in Grünerløkka.'), ('Den gamle bilen til faren min står i garasjen.', 'Das alte Auto meines Vaters steht in der Garage.'), ('Trondheim var Norges første hovedstad.', 'Trondheim war Norwegens erste Hauptstadt.')])
L.dialog('Bilder fra familien', 'Zwei Freundinnen schauen Fotos an.', ('Nina', 'Eva'), [
    ('A', 'Hvem er det?', 'Wer ist das?'),
    ('B', 'Det er Pers nye kjæreste. Hun heter Linn.', 'Das ist Pers neue Freundin. Sie heißt Linn.'),
    ('A', 'Og huset bak dem?', 'Und das Haus hinter ihnen?'),
    ('B', 'Det er hytta til foreldrene mine. Taket på hytta er nytt.', 'Das ist die Hütte meiner Eltern. Das Dach der Hütte ist neu.'),
    ('A', 'Så fint! Og kaka på bordet?', 'Wie schön! Und der Kuchen auf dem Tisch?'),
    ('B', 'Det er mammas berømte eplekake. Hun baker den til alles bursdag.', 'Das ist Mamas berühmter Apfelkuchen. Sie backt ihn zu jedem Geburtstag.')])
L.cw('Det er ___ bil.', 'Das ist Olas Auto.', ['Olas', "Ola's", 'Ola sin bilen'], 'Olas', 'A2-genitiv')
L.cw('Bergen er Norges ___ by.', 'Bergen ist Norwegens zweitgrößte Stadt.', ['nest største', 'nest størst', 'nest stor'], 'nest største', 'A2-genitiv')
L.cw('Det er den nye kjæresten ___ Siri.', 'Das ist Siris neuer Freund.', ['til', 'på', 'av'], 'til', 'A2-genitiv')
L.cw('Taket ___ huset er rødt.', 'Das Dach des Hauses ist rot.', ['på', 'til', 'av'], 'på', 'A2-genitiv')
L.cw('Annas ___ er lege.', 'Annas Mann ist Arzt.', ['mann', 'mannen', 'mannens'], 'mann', 'A2-genitiv')
L.mq('Olas nye bil', 'den nye bilen til Ola', 'mit «til»', 'Schreibe die andere Variante', 'A2-genitiv')
L.mq('huset til Per', 'Pers hus', 'mit -s', 'Schreibe die andere Variante', 'A2-genitiv')
L.fix("Kari's mann er fra Bergen.", 'Karis mann er fra Bergen.', 'spelling', 'Genitiv ohne Apostroph.', 'A2-genitiv')
L.fix('Olas nye bilen er rød.', 'Olas nye bil er rød.', 'form', 'Nach Genitiv: Substantiv unbestimmt.', 'A2-genitiv')
L.tno('Oslo ist Norwegens Hauptstadt.', ['Oslo er Norges hovedstad.', 'Oslo er hovedstaden i Norge.'], 'A2-genitiv')
L.tno('Pers neue Wohnung liegt im Zentrum.', ['Pers nye leilighet ligger i sentrum.', 'Den nye leiligheten til Per ligger i sentrum.'], 'A2-genitiv')
L.tno('Mamas Geburtstag ist im Mai.', ['Mammas bursdag er i mai.', 'Bursdagen til mamma er i mai.'], 'A2-genitiv')
L.tde('Trondheim var Norges første hovedstad.', 'Trondheim war Norwegens erste Hauptstadt.', 'A2-genitiv')
L.listen('Wem gehört die Hütte?', 'Det er hytta til foreldrene mine.', ['Den Eltern', 'Per', 'Linn'], 'Den Eltern')
L.listen('Was backt die Mutter zu jedem Geburtstag?', 'Det er mammas berømte eplekake.', ['Apfelkuchen', 'Waffeln', 'Brot'], 'Apfelkuchen')
L.dict('Mormors kake er den beste i verden.', 'Omas Kuchen ist der beste der Welt.')
L.dict('Den gamle bilen til faren min står i garasjen.', 'Das alte Auto meines Vaters steht in der Garage.')
L.describe('Beschreibe ein Familienfoto (echt oder ausgedacht) in 5 Sätzen. Benutze Genitiv mit -s und mit til.',
           ['… s', 'til', 'den nye … til', 'på'],
           'På bildet ser du min søsters nye leilighet. Ved bordet sitter Annas mann og den lille sønnen til Anna. Bak dem henger mormors gamle maleri. Taket på stua er veldig høyt. Kaka på bordet er pappas spesialitet.',
           ['Genitiv ohne Apostroph.', 'Nach Genitiv: unbestimmtes Substantiv, bestimmtes Adjektiv.'])
L.speak('Det er Pers nye kjæreste, og det er hytta til foreldrene mine.', 'Das ist Pers neue Freundin, und das ist die Hütte meiner Eltern.')
L.save()
