import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Zimmer ----------------
L = Lesson('A1-M10-L01', 'Die Wohnung und ihre Zimmer',
           ['Zimmer und Teile der Wohnung benennen', 'Sagen, wo man wohnt und wie die Wohnung ist', 'Wohnungsanzeigen verstehen'], 'A1-M09-L04')
L.rule('A1-bolig', 'Wohnen auf Norwegisch',
       ['Wohnformen: en leilighet (Wohnung), et hus / en enebolig (Einfamilienhaus), et rekkehus (Reihenhaus), en hybel (Zimmer für Studenten).',
        '«wohnen in» = bo i: Jeg bor i en leilighet. «im 2. Stock» = i andre etasje.',
        'In Anzeigen: 3-roms = 3 Zimmer (inkl. Wohnzimmer), soverom = Schlafzimmer, husleie = Miete.',
        'Ein Zimmer betreten: inn på kjøkkenet, inn i stua. Im Zimmer: på kjøkkenet, på badet, på soverommet, i stua.'],
       ex=[('Vi bor i en treroms leilighet.', 'Wir wohnen in einer Dreizimmerwohnung.'), ('Jeg er på kjøkkenet.', 'Ich bin in der Küche.'), ('Barna leker i stua.', 'Die Kinder spielen im Wohnzimmer.')],
       mistakes=[('i kjøkkenet', 'på kjøkkenet', 'Bei Küche, Bad, Schlafzimmer meist «på».'), ('Jeg bor på en leilighet.', 'Jeg bor i en leilighet.', 'wohnen IN einer Wohnung: i.')])
L.noun('stue', 'ei', 'Wohnzimmer', 'stua', 'stuer', 'stuene', 'Stua er stor og lys.', 'Das Wohnzimmer ist groß und hell.')
L.noun('kjøkken', 'et', 'Küche', 'kjøkkenet', 'kjøkken', 'kjøkkenene', 'Kjøkkenet er nytt.', 'Die Küche ist neu.')
L.noun('bad', 'et', 'Bad', 'badet', 'bad', 'badene', 'Badet er lite.', 'Das Bad ist klein.')
L.noun('soverom', 'et', 'Schlafzimmer', 'soverommet', 'soverom', 'soverommene', 'Leiligheten har to soverom.', 'Die Wohnung hat zwei Schlafzimmer.')
L.noun('gang', 'en', 'Flur', 'gangen', 'ganger', 'gangene', 'Skoene står i gangen.', 'Die Schuhe stehen im Flur.')
L.noun('balkong', 'en', 'Balkon', 'balkongen', 'balkonger', 'balkongene', 'Vi spiser frokost på balkongen.', 'Wir frühstücken auf dem Balkon.')
L.noun('kjeller', 'en', 'Keller', 'kjelleren', 'kjellere', 'kjellerne', 'Syklene står i kjelleren.', 'Die Fahrräder stehen im Keller.')
L.noun('rekkehus', 'et', 'Reihenhaus', 'rekkehuset', 'rekkehus', 'rekkehusene', 'De bor i et rekkehus.', 'Sie wohnen in einem Reihenhaus.')
L.noun('hybel', 'en', 'Studentenzimmer, möbliertes Zimmer', 'hybelen', 'hybler', 'hyblene', 'Studenten leier en hybel.', 'Der Student mietet ein Zimmer.')
L.mass('husleie', 'ei', 'Miete', 'Husleia er tolv tusen kroner.', 'Die Miete beträgt zwölftausend Kronen.')
L.verb('leie', 'mieten', 'leier', 'leide', 'har leid', 'Vi leier en leilighet.', 'Wir mieten eine Wohnung.')
L.verb('eie', 'besitzen', 'eier', 'eide', 'har eid', 'De eier huset.', 'Ihnen gehört das Haus.')
L.verb('bo', 'wohnen', 'bor', 'bodde', 'har bodd', 'Hvor bor du?', 'Wo wohnst du?')
L.examples([('Jeg bor i en leilighet i tredje etasje.', 'Ich wohne in einer Wohnung im dritten Stock.'), ('Leiligheten har stue, kjøkken, bad og to soverom.', 'Die Wohnung hat Wohnzimmer, Küche, Bad und zwei Schlafzimmer.'),
            ('Mor lager mat på kjøkkenet.', 'Mutter kocht in der Küche.'), ('Husleia er ganske høy.', 'Die Miete ist ziemlich hoch.'),
            ('Vi leier, vi eier ikke.', 'Wir mieten, wir besitzen nicht.')])
L.dialog('Visning', 'Besichtigung einer Mietwohnung.', ('Utleier', 'Sofie'), [
    ('A', 'Velkommen! Her er gangen, og der er stua.', 'Willkommen! Hier ist der Flur, und dort ist das Wohnzimmer.'),
    ('B', 'Så lys! Hvor mange soverom er det?', 'So hell! Wie viele Schlafzimmer gibt es?'),
    ('A', 'To soverom, og badet er nytt.', 'Zwei Schlafzimmer, und das Bad ist neu.'),
    ('B', 'Har leiligheten balkong?', 'Hat die Wohnung einen Balkon?'),
    ('A', 'Ja, en liten balkong mot sør.', 'Ja, einen kleinen Balkon nach Süden.'),
    ('B', 'Og hva er husleia?', 'Und wie hoch ist die Miete?'),
    ('A', 'Elleve tusen kroner i måneden.', 'Elftausend Kronen im Monat.')])
L.cw('Jeg lager middag ___ kjøkkenet.', 'Ich koche in der Küche.', ['på', 'i', 'til'], 'på', 'A1-bolig')
L.cw('Vi bor ___ et rekkehus.', 'Wir wohnen in einem Reihenhaus.', ['i', 'på', 'til'], 'i', 'A1-bolig')
L.cw('Man schläft im ___.', 'Man schläft im Schlafzimmer.', ['soverommet', 'kjøkkenet', 'badet'], 'soverommet', 'A1-bolig')
L.cw('Syklene står i ___.', 'Die Fahrräder stehen im Keller.', ['kjelleren', 'stua', 'senga'], 'kjelleren', 'A1-bolig')
L.tno('Ich wohne in einer Wohnung.', 'Jeg bor i en leilighet.', 'A1-bolig', [('bor på en leilighet', 'word', 'bo i.')])
L.tno('Die Wohnung hat zwei Schlafzimmer.', 'Leiligheten har to soverom.', 'A1-bolig')
L.tno('Wie hoch ist die Miete?', ['Hva er husleia?', 'Hvor mye er husleia?', 'Hva er husleien?', 'Hvor høy er husleia?'], 'A1-bolig')
L.fix('Han er i badet.', 'Han er på badet.', 'word', 'Bad, Küche, Schlafzimmer: på.', 'A1-bolig')
L.listen('Wie hoch ist die Miete?', 'Elleve tusen kroner i måneden.', ['11 000 Kronen im Monat', '12 000 Kronen im Monat', '11 000 Kronen im Jahr'], '11 000 Kronen im Monat')
L.listen('Was ist neu?', 'To soverom, og badet er nytt.', ['Das Bad', 'Die Küche', 'Der Balkon'], 'Das Bad')
L.dict('Leiligheten har stue, kjøkken og bad.', 'Die Wohnung hat Wohnzimmer, Küche und Bad.')
L.dict('Vi leier en leilighet.', 'Wir mieten eine Wohnung.')
L.reading('Annonse: Leilighet til leie', [
    ('Fin treroms leilighet i Bergen sentrum.', 'Schöne Dreizimmerwohnung im Zentrum von Bergen.'),
    ('Leiligheten ligger i fjerde etasje og har heis.', 'Die Wohnung liegt im vierten Stock und hat einen Aufzug.'),
    ('Den har stor stue, nytt kjøkken, bad og to soverom.', 'Sie hat ein großes Wohnzimmer, eine neue Küche, ein Bad und zwei Schlafzimmer.'),
    ('Balkong mot vest. Ingen dyr.', 'Balkon nach Westen. Keine Haustiere.'),
    ('Husleie: 14 000 kroner i måneden.', 'Miete: 14 000 Kronen im Monat.')],
    [('In welchem Stock liegt die Wohnung?', ['Im vierten', 'Im zweiten', 'Im Erdgeschoss'], 'Im vierten'),
     ('Wie viele Schlafzimmer hat sie?', ['Zwei', 'Drei', 'Eins'], 'Zwei'),
     ('Darf man einen Hund haben?', ['Nein', 'Ja', 'Nur kleine Hunde'], 'Nein')])
L.describe('Beschreibe deine Wohnung oder dein Haus (5 Sätze): Wo, wie groß, welche Zimmer, was gefällt dir?',
           ['Jeg bor i …', 'i … etasje', 'stue', 'kjøkken', 'soverom', 'bad', 'balkong', 'stor', 'lys'],
           ['Jeg bor i en leilighet i Leipzig.', 'Den ligger i andre etasje.', 'Den har stue, kjøkken, bad og ett soverom.', 'Stua er stor og lys.', 'Jeg liker balkongen best.'],
           ['bo i + Wohnform, på kjøkkenet/badet.', 'Adjektiv passt zum Substantiv.', 'V2 in jedem Satz.'])
L.speak('Hvor mange soverom er det?', 'Wie viele Schlafzimmer gibt es?')
L.save()

# ---------------- L02 Möbel und Gegenstände ----------------
L = Lesson('A1-M10-L02', 'Möbel und Haushaltsgegenstände',
           ['Möbel und Geräte benennen', 'Sagen, was man hat und braucht', 'Im Möbelhaus fragen'], 'A1-M10-L01')
L.rule('A1-trenger', 'Haben, brauchen, fehlen',
       ['Jeg har … (ich habe), Jeg trenger … (ich brauche), Jeg mangler … (mir fehlt).',
        '«noe» (etwas) und «ingen» / «ikke noen» (kein) mit Möbeln: Vi trenger ikke noen sofa.',
        'Fragen: Har dere …? (Habt ihr …?) Hvor mye koster …? (Wie viel kostet …?)'],
       ex=[('Vi trenger en ny sofa.', 'Wir brauchen ein neues Sofa.'), ('Jeg mangler en lampe.', 'Mir fehlt eine Lampe.'), ('Har dere hyller?', 'Habt ihr Regale?')],
       mistakes=[('Jeg brauker en sofa.', 'Jeg trenger en sofa.', 'brauchen = trenge.')])
L.noun('sofa', 'en', 'Sofa', 'sofaen', 'sofaer', 'sofaene', 'Sofaen er grå.', 'Das Sofa ist grau.')
L.noun('lampe', 'ei', 'Lampe', 'lampa', 'lamper', 'lampene', 'Lampa henger over bordet.', 'Die Lampe hängt über dem Tisch.')
L.noun('hylle', 'ei', 'Regal', 'hylla', 'hyller', 'hyllene', 'Bøkene står i hylla.', 'Die Bücher stehen im Regal.')
L.noun('skap', 'et', 'Schrank', 'skapet', 'skap', 'skapene', 'Klærne henger i skapet.', 'Die Kleider hängen im Schrank.')
L.noun('teppe', 'et', 'Teppich; Decke', 'teppet', 'tepper', 'teppene', 'Teppet er mykt.', 'Der Teppich ist weich.')
L.noun('speil', 'et', 'Spiegel', 'speilet', 'speil', 'speilene', 'Speilet henger på badet.', 'Der Spiegel hängt im Bad.')
L.noun('kjøleskap', 'et', 'Kühlschrank', 'kjøleskapet', 'kjøleskap', 'kjøleskapene', 'Melka står i kjøleskapet.', 'Die Milch steht im Kühlschrank.')
L.noun('komfyr', 'en', 'Herd', 'komfyren', 'komfyrer', 'komfyrene', 'Komfyren er gammel.', 'Der Herd ist alt.')
L.noun('vaskemaskin', 'en', 'Waschmaschine', 'vaskemaskinen', 'vaskemaskiner', 'vaskemaskinene', 'Vaskemaskinen står på badet.', 'Die Waschmaschine steht im Bad.')
L.noun('pute', 'ei', 'Kissen', 'puta', 'puter', 'putene', 'Puta er myk.', 'Das Kissen ist weich.')
L.noun('gardin', 'en', 'Vorhang, Gardine', 'gardinen', 'gardiner', 'gardinene', 'Gardinene er hvite.', 'Die Vorhänge sind weiß.')
L.noun('kopp', 'en', 'Tasse', 'koppen', 'kopper', 'koppene', 'Koppene står i skapet.', 'Die Tassen stehen im Schrank.')
L.verb('trenge', 'brauchen', 'trenger', 'trengte', 'har trengt', 'Vi trenger en ny seng.', 'Wir brauchen ein neues Bett.')
L.verb('mangle', 'fehlen, nicht haben', 'mangler', 'manglet', 'har manglet', 'Jeg mangler en stol.', 'Mir fehlt ein Stuhl.')
L.verb('kjøpe', 'kaufen', 'kjøper', 'kjøpte', 'har kjøpt', 'Vi kjøper en sofa.', 'Wir kaufen ein Sofa.')
L.examples([('Vi trenger en ny sofa til stua.', 'Wir brauchen ein neues Sofa fürs Wohnzimmer.'), ('Melka står i kjøleskapet.', 'Die Milch steht im Kühlschrank.'),
            ('Jeg mangler en lampe på soverommet.', 'Mir fehlt eine Lampe im Schlafzimmer.'), ('Har dere hvite gardiner?', 'Habt ihr weiße Vorhänge?')])
L.dialog('På møbelbutikken', 'Ein Paar kauft Möbel.', ('Selger', 'Jan'), [
    ('A', 'Hei! Ser dere etter noe spesielt?', 'Hallo! Sucht ihr etwas Bestimmtes?'),
    ('B', 'Ja, vi trenger en sofa og ei lampe.', 'Ja, wir brauchen ein Sofa und eine Lampe.'),
    ('A', 'Denne sofaen er populær. Den er myk og ikke så dyr.', 'Dieses Sofa ist beliebt. Es ist weich und nicht so teuer.'),
    ('B', 'Hvor mye koster den?', 'Wie viel kostet es?'),
    ('A', 'Seks tusen kroner. Lampene står der borte.', 'Sechstausend Kronen. Die Lampen stehen dort drüben.'),
    ('B', 'Fint. Kan dere levere på lørdag?', 'Gut. Könnt ihr am Samstag liefern?')])
L.cw('Melka står i ___.', 'Die Milch steht im Kühlschrank.', ['kjøleskapet', 'skapet', 'komfyren'], 'kjøleskapet')
L.cw('Bøkene står i ___.', 'Die Bücher stehen im Regal.', ['hylla', 'senga', 'vasken'], 'hylla')
L.cw('Vi ___ en ny vaskemaskin.', 'Wir brauchen eine neue Waschmaschine.', ['trenger', 'mangler', 'har'], 'trenger', 'A1-trenger')
L.tno('Wir brauchen ein neues Sofa.', 'Vi trenger en ny sofa.', 'A1-trenger')
L.tno('Wie viel kostet die Lampe?', ['Hvor mye koster lampa?', 'Hvor mye koster lampen?', 'Hva koster lampa?'], 'A1-trenger')
L.tno('Mir fehlt ein Stuhl.', 'Jeg mangler en stol.', 'A1-trenger')
L.tno('Habt ihr Regale?', 'Har dere hyller?', 'A1-trenger')
L.fix('Vi trenger et ny skap.', 'Vi trenger et nytt skap.', 'form', 'et-Wort: nytt.')
L.build('Die Tassen stehen im Schrank.', 'Koppene står i skapet.', ['på', 'ligger'])
L.listen('Was braucht Jan?', 'Ja, vi trenger en sofa og ei lampe.', ['Ein Sofa und eine Lampe', 'Ein Bett und einen Tisch', 'Vorhänge'], 'Ein Sofa und eine Lampe')
L.listen('Wie viel kostet das Sofa?', 'Seks tusen kroner.', ['6000 Kronen', '600 Kronen', '16 000 Kronen'], '6000 Kronen')
L.dict('Vi trenger en ny sofa til stua.', 'Wir brauchen ein neues Sofa fürs Wohnzimmer.')
L.message('Du ziehst in eine leere Wohnung. Schreibe einer Freundin, was du schon hast und was du noch brauchst.',
          ['Jeg har …', 'Jeg trenger …', 'Jeg mangler …', 'sofa', 'seng', 'lampe', 'hylle', 'kjøleskap'],
          'Hei Kari! Nå bor jeg i den nye leiligheten. Jeg har en seng og et bord, men jeg trenger en sofa og noen stoler. Jeg mangler også en lampe til stua. Har du lyst til å bli med på IKEA på lørdag?',
          ['«trenge» für brauchen.', 'Artikel und Adjektive passen.', 'Mindestens 3 Möbel genannt.'], minWords=20)
L.speak('Vi trenger en sofa og ei lampe.', 'Wir brauchen ein Sofa und eine Lampe.')
L.save()

# ---------------- L03 Ortspräpositionen ----------------
L = Lesson('A1-M10-L03', 'Wo ist das? Präpositionen des Ortes',
           ['Lage mit Präpositionen beschreiben', 'Fragen und antworten: Hvor er …?'], 'A1-M10-L02')
L.rule('A1-stedsprep', 'på, i, under, over …',
       ['på = auf (Oberfläche): på bordet · i = in (innen): i skapet · under = unter · over = über (ohne Berührung).',
        'ved = an, bei · ved siden av = neben · foran = vor · bak = hinter · mellom = zwischen.',
        'Nach Präpositionen steht meist die bestimmte Form: på bordet, under senga.'],
       table=(['Präposition', 'Beispiel', 'Deutsch'], [['på', 'på bordet', 'auf dem Tisch'], ['i', 'i skapet', 'im Schrank'], ['under', 'under senga', 'unter dem Bett'],
                                                      ['over', 'over sofaen', 'über dem Sofa'], ['ved siden av', 'ved siden av døra', 'neben der Tür'],
                                                      ['foran', 'foran huset', 'vor dem Haus'], ['bak', 'bak skapet', 'hinter dem Schrank'], ['mellom', 'mellom vinduene', 'zwischen den Fenstern']]),
       ex=[('Katten ligger under senga.', 'Die Katze liegt unter dem Bett.'), ('Bildet henger over sofaen.', 'Das Bild hängt über dem Sofa.'),
           ('Bilen står foran huset.', 'Das Auto steht vor dem Haus.')],
       mistakes=[('på skapet (für «im Schrank»)', 'i skapet', 'innen: i.'), ('ved siden', 'ved siden av', 'neben = ved siden av.')])
L.word('under', 'unter', 'preposition', 'Skoene er under senga.', 'Die Schuhe sind unter dem Bett.')
L.word('over', 'über', 'preposition', 'Lampa henger over bordet.', 'Die Lampe hängt über dem Tisch.')
L.word('ved siden av', 'neben', 'preposition', 'Stolen står ved siden av sofaen.', 'Der Stuhl steht neben dem Sofa.')
L.word('foran', 'vor (örtlich)', 'preposition', 'Bilen står foran huset.', 'Das Auto steht vor dem Haus.')
L.word('bak', 'hinter', 'preposition', 'Hagen er bak huset.', 'Der Garten ist hinter dem Haus.')
L.word('mellom', 'zwischen', 'preposition', 'Bordet står mellom sofaen og vinduet.', 'Der Tisch steht zwischen Sofa und Fenster.')
L.word('ved', 'an, bei', 'preposition', 'Vi sitter ved vinduet.', 'Wir sitzen am Fenster.')
L.noun('bilde', 'et', 'Bild', 'bildet', 'bilder', 'bildene', 'Bildet henger på veggen.', 'Das Bild hängt an der Wand.')
L.noun('vegg', 'en', 'Wand', 'veggen', 'vegger', 'veggene', 'Veggene er hvite.', 'Die Wände sind weiß.')
L.noun('gulv', 'et', 'Fußboden', 'gulvet', 'gulv', 'gulvene', 'Teppet ligger på gulvet.', 'Der Teppich liegt auf dem Boden.')
L.noun('tak', 'et', 'Decke; Dach', 'taket', 'tak', 'takene', 'Lampa henger i taket.', 'Die Lampe hängt an der Decke.')
L.examples([('Hvor er nøklene? – De ligger på bordet.', 'Wo sind die Schlüssel? – Sie liegen auf dem Tisch.'), ('Katten sover under senga.', 'Die Katze schläft unter dem Bett.'),
            ('Bildet henger over sofaen.', 'Das Bild hängt über dem Sofa.'), ('Skapet står mellom døra og vinduet.', 'Der Schrank steht zwischen Tür und Fenster.'),
            ('Hagen er bak huset.', 'Der Garten ist hinter dem Haus.')])
L.dialog('Hvor er katten?', 'Ein Kind sucht die Katze.', ('Lea', 'Mamma'), [
    ('A', 'Mamma, hvor er Pus?', 'Mama, wo ist Pus?'),
    ('B', 'Er hun ikke under senga?', 'Ist sie nicht unter dem Bett?'),
    ('A', 'Nei. Og ikke på sofaen heller.', 'Nein. Und auch nicht auf dem Sofa.'),
    ('B', 'Se bak gardinen, ved vinduet!', 'Schau hinter dem Vorhang, am Fenster!'),
    ('A', 'Ja! Hun sitter mellom gardinen og vinduet!', 'Ja! Sie sitzt zwischen Vorhang und Fenster!')])
L.prep('Katten ligger ___ senga.', 'Die Katze liegt unter dem Bett.', ['under', 'over', 'på'], 'under', 'A1-stedsprep')
L.prep('Klærne henger ___ skapet.', 'Die Kleider hängen im Schrank.', ['i', 'på', 'under'], 'i', 'A1-stedsprep')
L.prep('Lampa henger ___ bordet.', 'Die Lampe hängt über dem Tisch.', ['over', 'på', 'foran'], 'over', 'A1-stedsprep')
L.prep('Bilen står ___ huset.', 'Das Auto steht vor dem Haus.', ['foran', 'bak', 'mellom'], 'foran', 'A1-stedsprep')
L.prep('Stolen står ved siden ___ sofaen.', 'Der Stuhl steht neben dem Sofa.', ['av', 'på', 'til'], 'av', 'A1-stedsprep')
L.prep('Bordet står ___ sofaen og vinduet.', 'Der Tisch steht zwischen Sofa und Fenster.', ['mellom', 'ved', 'over'], 'mellom', 'A1-stedsprep')
L.tno('Die Schlüssel liegen auf dem Tisch.', 'Nøklene ligger på bordet.', 'A1-stedsprep')
L.tno('Der Garten ist hinter dem Haus.', 'Hagen er bak huset.', 'A1-stedsprep')
L.tno('Das Bild hängt an der Wand.', 'Bildet henger på veggen.', 'A1-stedsprep', [('i veggen', 'word', 'an der Wand = på veggen.')])
L.fix('Skoene er under seng.', 'Skoene er under senga.', 'form', 'Nach der Präposition: bestimmte Form.', 'A1-stedsprep')
L.fix('Stolen står ved siden sofaen.', 'Stolen står ved siden av sofaen.', 'word', 'neben = ved siden av.', 'A1-stedsprep')
L.listen('Wo ist die Katze?', 'Hun sitter mellom gardinen og vinduet!', ['Zwischen Vorhang und Fenster', 'Unter dem Bett', 'Auf dem Sofa'], 'Zwischen Vorhang und Fenster')
L.dict('Katten sover under senga.', 'Die Katze schläft unter dem Bett.')
L.dict('Bildet henger over sofaen.', 'Das Bild hängt über dem Sofa.')
L.describe('Beschreibe dein Wohnzimmer: Wo steht was? (5 Sätze mit verschiedenen Präpositionen)',
           ['på', 'i', 'under', 'over', 'ved siden av', 'foran', 'mellom', 'står', 'ligger', 'henger'],
           ['Sofaen står ved vinduet.', 'Foran sofaen står et lite bord.', 'Over sofaen henger et bilde.', 'Teppet ligger på gulvet.', 'Hylla står mellom døra og vinduet.'],
           ['Präpositionen passend (på, i, under …).', 'Nach Präposition bestimmte Form.', 'Verb står/ligger/henger passt.'])
L.speak('Se bak gardinen, ved vinduet!', 'Schau hinter dem Vorhang, am Fenster!')
L.save()

# ---------------- L04 det er / står / ligger / henger ----------------
L = Lesson('A1-M10-L04', 'Det er … / Det står … : Was gibt es wo?',
           ['«Det er» und «Det finnes» für «es gibt» benutzen', 'står, ligger, henger, sitter richtig wählen'], 'A1-M10-L03')
L.rule('A1-det-er', '«es gibt» = det er / det finnes',
       ['«es gibt» heißt meist «det er»: Det er to soverom i leiligheten. (Es gibt zwei Schlafzimmer in der Wohnung.)',
        'Allgemeiner oder formeller: det finnes. Det finnes mange fjorder i Norge.',
        'In Fragen: Er det en butikk her? (Gibt es hier einen Laden?) Finnes det …?',
        'Mit Ortsangabe vorn: V2 – I stua er det en peis. (Im Wohnzimmer gibt es einen Kamin.)'],
       ex=[('Det er en park ved siden av huset.', 'Neben dem Haus gibt es einen Park.'), ('Er det en buss til sentrum?', 'Gibt es einen Bus ins Zentrum?'),
           ('I Norge finnes det mange fjorder.', 'In Norwegen gibt es viele Fjorde.')],
       mistakes=[('Det gir en park.', 'Det er en park.', '«es gibt» ist nicht «det gir».'), ('I stua det er en peis.', 'I stua er det en peis.', 'V2: Ortsangabe – Verb – det.')])
L.rule('A1-staa-ligge', 'står, ligger, henger, sitter',
       ['Wie im Deutschen beschreibt man die Lage genau: står (steht), ligger (liegt), henger (hängt), sitter (sitzt).',
        'Auch mit «det»: Det står en bil foran huset. Det ligger en avis på bordet. (Da liegt eine Zeitung auf dem Tisch.)',
        'Städte und Gebäude «liegen»: Oslo ligger i Øst-Norge. Huset ligger ved sjøen.'],
       ex=[('Det henger et bilde over sofaen.', 'Über dem Sofa hängt ein Bild.'), ('Bergen ligger på Vestlandet.', 'Bergen liegt in Westnorwegen.')],
       mistakes=[('Boka står på bordet (flach liegend).', 'Boka ligger på bordet.', 'Flach liegende Dinge: ligger.')])
L.verb('finnes', 'es gibt, existieren', 'finnes', 'fantes', 'har funnes', 'Det finnes mange fjorder i Norge.', 'In Norwegen gibt es viele Fjorde.')
L.verb('stå', 'stehen', 'står', 'sto', 'har stått', 'Bilen står i garasjen.', 'Das Auto steht in der Garage.')
L.verb('ligge', 'liegen', 'ligger', 'lå', 'har ligget', 'Avisen ligger på bordet.', 'Die Zeitung liegt auf dem Tisch.')
L.verb('henge', 'hängen', 'henger', 'hang', 'har hengt', 'Jakka henger i gangen.', 'Die Jacke hängt im Flur.')
L.verb('sitte', 'sitzen', 'sitter', 'satt', 'har sittet', 'Vi sitter på sofaen.', 'Wir sitzen auf dem Sofa.')
L.noun('park', 'en', 'Park', 'parken', 'parker', 'parkene', 'Det er en park i nærheten.', 'In der Nähe gibt es einen Park.')
L.noun('avis', 'ei', 'Zeitung', 'avisa', 'aviser', 'avisene', 'Avisa ligger på bordet.', 'Die Zeitung liegt auf dem Tisch.')
L.noun('peis', 'en', 'Kamin', 'peisen', 'peiser', 'peisene', 'I stua er det en peis.', 'Im Wohnzimmer gibt es einen Kamin.')
L.noun('garasje', 'en', 'Garage', 'garasjen', 'garasjer', 'garasjene', 'Bilen står i garasjen.', 'Das Auto steht in der Garage.')
L.noun('fjord', 'en', 'Fjord', 'fjorden', 'fjorder', 'fjordene', 'Huset ligger ved fjorden.', 'Das Haus liegt am Fjord.')
L.noun('butikk', 'en', 'Laden, Geschäft', 'butikken', 'butikker', 'butikkene', 'Er det en butikk her?', 'Gibt es hier einen Laden?')
L.word('i nærheten', 'in der Nähe', 'adverb', 'Er det en butikk i nærheten?', 'Gibt es einen Laden in der Nähe?')
L.examples([('Det er en butikk i nærheten.', 'In der Nähe gibt es einen Laden.'), ('I stua er det en peis.', 'Im Wohnzimmer gibt es einen Kamin.'),
            ('Det ligger en avis på bordet.', 'Auf dem Tisch liegt eine Zeitung.'), ('Huset ligger ved fjorden.', 'Das Haus liegt am Fjord.'),
            ('Finnes det en buss til flyplassen?', 'Gibt es einen Bus zum Flughafen?')])
L.dialog('Nytt nabolag', 'Ein neuer Nachbar fragt nach der Umgebung.', ('Ahmed', 'Nabo'), [
    ('A', 'Hei, jeg er ny her. Er det en butikk i nærheten?', 'Hallo, ich bin neu hier. Gibt es einen Laden in der Nähe?'),
    ('B', 'Ja, det ligger en butikk bak skolen.', 'Ja, hinter der Schule liegt ein Laden.'),
    ('A', 'Flott. Finnes det en park her også?', 'Toll. Gibt es hier auch einen Park?'),
    ('B', 'Ja, ved fjorden er det en fin park med lekeplass.', 'Ja, am Fjord gibt es einen schönen Park mit Spielplatz.'),
    ('A', 'Og bussen til sentrum?', 'Und der Bus ins Zentrum?'),
    ('B', 'Den står foran kirka hver tiende minutt.', 'Der hält alle zehn Minuten vor der Kirche.')])
L.cw('Det ___ en park ved siden av huset.', 'Neben dem Haus gibt es einen Park.', ['er', 'gir', 'har'], 'er', 'A1-det-er')
L.cw('I stua ___ en peis.', 'Im Wohnzimmer gibt es einen Kamin.', ['er det', 'det er', 'det gir'], 'er det', 'A1-det-er')
L.cw('Avisa ___ på bordet.', 'Die Zeitung liegt auf dem Tisch.', ['ligger', 'står', 'henger'], 'ligger', 'A1-staa-ligge')
L.cw('Bildet ___ på veggen.', 'Das Bild hängt an der Wand.', ['henger', 'ligger', 'sitter'], 'henger', 'A1-staa-ligge')
L.cw('Lampa ___ ved sofaen.', 'Die Lampe steht beim Sofa.', ['står', 'ligger', 'henger'], 'står', 'A1-staa-ligge')
L.tno('Gibt es hier einen Laden?', ['Er det en butikk her?', 'Finnes det en butikk her?'], 'A1-det-er', [('gir det', 'word', '«es gibt» = det er / det finnes.')])
L.tno('In Norwegen gibt es viele Fjorde.', ['I Norge er det mange fjorder.', 'I Norge finnes det mange fjorder.', 'Det er mange fjorder i Norge.', 'Det finnes mange fjorder i Norge.'], 'A1-det-er', [('i norge det', 'order', 'V2: I Norge er det …')])
L.tno('Das Haus liegt am Fjord.', 'Huset ligger ved fjorden.', 'A1-staa-ligge')
L.fix('På kjøkkenet det er et stort bord.', 'På kjøkkenet er det et stort bord.', 'order', 'V2: Ortsangabe – Verb – det.', 'A1-det-er')
L.fix('Det gir mange turister i Bergen.', ['Det er mange turister i Bergen.', 'Det finnes mange turister i Bergen.'], 'word', '«es gibt» = det er.', 'A1-det-er')
L.listen('Wo ist der Laden?', 'Ja, det ligger en butikk bak skolen.', ['Hinter der Schule', 'Vor der Kirche', 'Am Fjord'], 'Hinter der Schule')
L.listen('Wie oft fährt der Bus?', 'Den står foran kirka hver tiende minutt.', ['Alle zehn Minuten', 'Jede Stunde', 'Zweimal am Tag'], 'Alle zehn Minuten')
L.dict('Det er en butikk i nærheten.', 'In der Nähe gibt es einen Laden.')
L.describe('Beschreibe deine Umgebung: Was gibt es in der Nähe deiner Wohnung? (5 Sätze mit «det er» und Ortsangaben)',
           ['Det er …', 'I nærheten er det …', 'ligger', 'står', 'en park', 'en butikk', 'en skole', 'en bussholdeplass'],
           ['Jeg bor i en rolig gate.', 'I nærheten er det en stor park.', 'Det ligger en butikk ved siden av huset.', 'Bak huset er det en skole.', 'Bussen står foran butikken.'],
           ['«es gibt» = det er.', 'V2 nach Ortsangabe am Satzanfang.', 'ligger/står passend.'])
L.speak('Er det en butikk i nærheten?', 'Gibt es einen Laden in der Nähe?')
L.save()
print('A1-M10 ok')
