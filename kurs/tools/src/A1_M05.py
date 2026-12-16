import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Geschlecht und unbestimmte Form ----------------
L = Lesson('A1-M05-L01', 'Das Geschlecht: en, ei, et',
           ['Die drei Geschlechter erkennen', 'Den unbestimmten Artikel richtig wählen', 'Typische Endungen als Hilfe nutzen'],
           'A1-M04-L05')
L.rule('A1-genus', 'Drei Geschlechter – drei Artikel',
       ['Norwegische Substantive sind männlich (en), weiblich (ei) oder sächlich (et).',
        'Der unbestimmte Artikel steht wie im Deutschen vor dem Wort: en stol (ein Stuhl), ei dør (eine Tür), et bord (ein Tisch).',
        'Etwa zwei Drittel aller Substantive sind en-Wörter. Weibliche Wörter dürfen im Bokmål auch «en» bekommen: ei/en dør.',
        'Das Geschlecht passt oft nicht zum Deutschen: der Tisch = et bord, das Auto = en bil. Lerne jedes Wort mit seinem Artikel.'],
       table=(['en (männlich)', 'ei (weiblich)', 'et (sächlich)'],
              [['en stol', 'ei dør', 'et bord'], ['en gutt', 'ei jente', 'et vindu'], ['en lærer', 'ei bok', 'et eple']]),
       ex=[('Jeg har en stol og et bord.', 'Ich habe einen Stuhl und einen Tisch.'),
           ('Hun leser ei bok.', 'Sie liest ein Buch.'),
           ('Det er et vindu her.', 'Hier ist ein Fenster.')],
       mistakes=[('en bord', 'et bord', '«bord» ist sächlich, auch wenn es im Deutschen «der Tisch» heißt.'),
                 ('et bil', 'en bil', '«bil» ist männlich.')])
L.rule('A1-genus-tips', 'Hilfen beim Erkennen',
       ['Personen sind meist en-Wörter: en mann, en lærer, en venn. Aber: ei kvinne, ei jente, ei mor.',
        'Wörter auf -het, -else, -er (Personen) und -ing sind meist en-Wörter: en hendelse, en lærer.',
        'Viele Wörter auf -e mit Betonung vorn sind et-Wörter, wenn sie Dinge sind: et eple, et møte.',
        'Ganz sicher ist das nicht – im Zweifel im Wörterbuch nachsehen.'],
       ex=[('en venn, en lærer, en mann', 'ein Freund, ein Lehrer, ein Mann'),
           ('ei kvinne, ei jente, ei mor', 'eine Frau, ein Mädchen, eine Mutter')])
L.noun('stol', 'en', 'Stuhl', 'stolen', 'stoler', 'stolene', 'Det er en stol her.', 'Hier ist ein Stuhl.')
L.noun('bord', 'et', 'Tisch', 'bordet', 'bord', 'bordene', 'Bordet er stort.', 'Der Tisch ist groß.')
L.noun('dør', 'ei', 'Tür', 'døra', 'dører', 'dørene', 'Døra er åpen.', 'Die Tür ist offen.')
L.noun('vindu', 'et', 'Fenster', 'vinduet', 'vinduer', 'vinduene', 'Vinduet er stengt.', 'Das Fenster ist geschlossen.')
L.noun('bok', 'ei', 'Buch', 'boka', 'bøker', 'bøkene', 'Jeg leser ei bok.', 'Ich lese ein Buch.')
L.noun('gutt', 'en', 'Junge', 'gutten', 'gutter', 'guttene', 'Gutten heter Lars.', 'Der Junge heißt Lars.')
L.noun('jente', 'ei', 'Mädchen', 'jenta', 'jenter', 'jentene', 'Jenta er seks år.', 'Das Mädchen ist sechs Jahre alt.')
L.noun('eple', 'et', 'Apfel', 'eplet', 'epler', 'eplene', 'Jeg spiser et eple.', 'Ich esse einen Apfel.')
L.noun('venn', 'en', 'Freund', 'vennen', 'venner', 'vennene', 'Han er en god venn.', 'Er ist ein guter Freund.')
L.noun('kvinne', 'ei', 'Frau', 'kvinna', 'kvinner', 'kvinnene', 'Kvinna heter Siri.', 'Die Frau heißt Siri.')
L.noun('telefon', 'en', 'Telefon, Handy', 'telefonen', 'telefoner', 'telefonene', 'Har du en telefon?', 'Hast du ein Handy?')
L.noun('kart', 'et', 'Karte (Landkarte)', 'kartet', 'kart', 'kartene', 'Vi trenger et kart.', 'Wir brauchen eine Karte.')
L.examples([('Jeg har en bil og et hus.', 'Ich habe ein Auto und ein Haus.'),
            ('Hun har ei bok og en telefon.', 'Sie hat ein Buch und ein Handy.'),
            ('Det er en gutt og ei jente.', 'Das sind ein Junge und ein Mädchen.'),
            ('Vi trenger et kart.', 'Wir brauchen eine Karte.'),
            ('Det er et eple på bordet.', 'Auf dem Tisch liegt ein Apfel.')])
L.dialog('I klasserommet', 'Die Lehrerin fragt, was im Klassenzimmer ist.', ('Lærer', 'Tom'), [
    ('A', 'Hva er dette, Tom?', 'Was ist das, Tom?'),
    ('B', 'Det er et bord.', 'Das ist ein Tisch.'),
    ('A', 'Riktig! Og hva er det?', 'Richtig! Und was ist das?'),
    ('B', 'Det er en stol.', 'Das ist ein Stuhl.'),
    ('A', 'Og der, ved vinduet?', 'Und dort, am Fenster?'),
    ('B', 'Det er ei bok og et kart.', 'Das sind ein Buch und eine Karte.')])
L.cw('Jeg har ___ bord.', 'Ich habe einen Tisch.', ['en', 'ei', 'et'], 'et', 'A1-genus', '«bord» ist ein et-Wort.')
L.cw('Det er ___ stol her.', 'Hier ist ein Stuhl.', ['en', 'et'], 'en', 'A1-genus')
L.cw('Hun har ___ eple.', 'Sie hat einen Apfel.', ['en', 'et'], 'et', 'A1-genus', '«eple» ist sächlich: et eple.')
L.cw('Han er ___ god venn.', 'Er ist ein guter Freund.', ['en', 'et'], 'en', 'A1-genus')
L.cw('Vi trenger ___ kart.', 'Wir brauchen eine Karte.', ['en', 'ei', 'et'], 'et', 'A1-genus')
L.tno('ein Fenster und eine Tür', ['et vindu og ei dør', 'et vindu og en dør'], 'A1-genus')
L.tno('Ich lese ein Buch.', ['Jeg leser ei bok.', 'Jeg leser en bok.'], 'A1-genus', [('et bok', 'form', '«bok» ist weiblich: ei bok (oder en bok).')])
L.tno('Wir haben einen Tisch und zwei Stühle.', ['Vi har et bord og to stoler.'], 'A1-genus', [('en bord', 'form', '«bord» ist ein et-Wort.')])
L.fix('Det er en vindu.', 'Det er et vindu.', 'form', '«vindu» ist sächlich: et vindu.', 'A1-genus')
L.fix('Jeg har et telefon.', 'Jeg har en telefon.', 'form', '«telefon» ist männlich: en telefon.', 'A1-genus')
L.build('Das ist ein Mädchen.', 'Det er ei jente.', ['et', 'har'], 'A1-genus')
L.listen('Was liegt auf dem Tisch?', 'Det er et eple og ei bok på bordet.', ['Ein Apfel und ein Buch', 'Ein Handy und ein Buch', 'Ein Apfel und eine Karte'], 'Ein Apfel und ein Buch')
L.listen('Welcher Artikel?', 'et kart', ['et', 'en', 'ei'], 'et')
L.dict('Det er en stol og et bord.', 'Das sind ein Stuhl und ein Tisch.')
L.dict('Hun leser ei bok.', 'Sie liest ein Buch.')
L.describe('Was ist in deinem Zimmer? Schreibe 4 Sätze mit «Det er …» oder «Jeg har …» und dem richtigen Artikel.',
           ['Det er …', 'Jeg har …', 'en stol', 'et bord', 'ei dør', 'et vindu', 'en telefon', 'ei bok'],
           ['Det er et bord og en stol.', 'Det er to vinduer.', 'Jeg har ei bok på bordet.', 'Jeg har også en telefon.'],
           ['Jedes Substantiv hat den richtigen Artikel (en/ei/et).', 'Jeder Satz hat ein Verb.', 'Ich benutze mindestens ein et-Wort.'])
L.speak('Det er ei bok og et kart.', 'Das sind ein Buch und eine Karte.')
L.save()

# ---------------- L02 Bestimmte Form Singular ----------------
L = Lesson('A1-M05-L02', 'Bestimmte Form im Singular',
           ['Die bestimmte Form bilden: -en, -a, -et', 'Wissen, wann man die bestimmte Form benutzt'], 'A1-M05-L01')
L.rule('A1-bestemt-sg', '«der, die, das» als Endung',
       ['Im Norwegischen hängt der bestimmte Artikel hinten am Substantiv.',
        'en-Wörter bekommen -en, ei-Wörter -a (oder -en), et-Wörter -et.',
        'Endet das Wort auf -e, fällt dieses -e weg: en jente → jenta, et eple → eplet, en hage → hagen.',
        'Die bestimmte Form benutzt man wie im Deutschen: für etwas Bekanntes oder schon Erwähntes.'],
       formula='en stol → stolen · ei dør → døra · et bord → bordet',
       table=(['unbestimmt', 'bestimmt', 'Deutsch'],
              [['en stol', 'stolen', 'der Stuhl'], ['ei dør', 'døra / døren', 'die Tür'], ['et bord', 'bordet', 'der Tisch'],
               ['ei jente', 'jenta / jenten', 'das Mädchen'], ['et eple', 'eplet', 'der Apfel']]),
       ex=[('Jeg har en bil. Bilen er rød.', 'Ich habe ein Auto. Das Auto ist rot.'),
           ('Hvor er boka?', 'Wo ist das Buch?'),
           ('Huset er gammelt.', 'Das Haus ist alt.')],
       mistakes=[('den stol', 'stolen', 'Für «der Stuhl» braucht man kein eigenes Wort, nur die Endung -en.'),
                 ('epleet', 'eplet', 'Bei Wörtern auf -e fällt das -e weg: eple → eplet.')])
L.rule('A1-bestemt-bruk', 'Bestimmt oder unbestimmt?',
       ['Neues, Unbekanntes: unbestimmt. Jeg ser en hund. (Ich sehe einen Hund.)',
        'Schon Bekanntes: bestimmt. Hunden er stor. (Der Hund ist groß.)',
        'Auch bei Dingen, die es nur einmal gibt oder die alle kennen: sola (die Sonne), byen (die Stadt), kjøleskapet (der Kühlschrank zu Hause).'],
       ex=[('Jeg ser en hund. Hunden er stor.', 'Ich sehe einen Hund. Der Hund ist groß.'),
           ('Sola skinner.', 'Die Sonne scheint.')])
L.noun('hund', 'en', 'Hund', 'hunden', 'hunder', 'hundene', 'Hunden heter Bamse.', 'Der Hund heißt Bamse.')
L.noun('katt', 'en', 'Katze', 'katten', 'katter', 'kattene', 'Katten sover.', 'Die Katze schläft.')
L.noun('hus', 'et', 'Haus', 'huset', 'hus', 'husene', 'Huset er gammelt.', 'Das Haus ist alt.')
L.noun('bil', 'en', 'Auto', 'bilen', 'biler', 'bilene', 'Bilen er ny.', 'Das Auto ist neu.')
L.noun('hage', 'en', 'Garten', 'hagen', 'hager', 'hagene', 'Barna leker i hagen.', 'Die Kinder spielen im Garten.')
L.noun('sol', 'ei', 'Sonne', 'sola', 'soler', 'solene', 'Sola skinner i dag.', 'Heute scheint die Sonne.')
L.noun('nøkkel', 'en', 'Schlüssel', 'nøkkelen', 'nøkler', 'nøklene', 'Hvor er nøkkelen?', 'Wo ist der Schlüssel?')
L.noun('veske', 'ei', 'Tasche', 'veska', 'vesker', 'veskene', 'Veska er på stolen.', 'Die Tasche liegt auf dem Stuhl.')
L.noun('rom', 'et', 'Zimmer, Raum', 'rommet', 'rom', 'rommene', 'Rommet er lite.', 'Das Zimmer ist klein.')
L.verb('se', 'sehen', 'ser', 'så', 'har sett', 'Jeg ser en katt.', 'Ich sehe eine Katze.')
L.verb('finne', 'finden', 'finner', 'fant', 'har funnet', 'Jeg finner ikke nøkkelen.', 'Ich finde den Schlüssel nicht.')
L.verb('skinne', 'scheinen', 'skinner', 'skinte', 'har skint', 'Sola skinner.', 'Die Sonne scheint.')
L.examples([('Jeg har en katt. Katten heter Pus.', 'Ich habe eine Katze. Die Katze heißt Pus.'),
            ('Hvor er nøkkelen?', 'Wo ist der Schlüssel?'),
            ('Veska er på stolen.', 'Die Tasche liegt auf dem Stuhl.'),
            ('Døra er åpen.', 'Die Tür ist offen.'),
            ('Rommet er lite, men vinduet er stort.', 'Das Zimmer ist klein, aber das Fenster ist groß.')])
L.dialog('Hvor er nøkkelen?', 'Ole sucht morgens seinen Schlüssel.', ('Ole', 'Kari'), [
    ('A', 'Kari, hvor er nøkkelen?', 'Kari, wo ist der Schlüssel?'),
    ('B', 'Er den ikke i veska?', 'Ist er nicht in der Tasche?'),
    ('A', 'Nei. Og hvor er veska?', 'Nein. Und wo ist die Tasche?'),
    ('B', 'Veska er på stolen, ved døra.', 'Die Tasche liegt auf dem Stuhl, bei der Tür.'),
    ('A', 'Å ja! Og nøkkelen er her. Takk!', 'Ach ja! Und der Schlüssel ist hier. Danke!')])
L.nform('en katt', 'Bestimmte Form Singular', 'katten', 'A1-bestemt-sg')
L.nform('et hus', 'Bestimmte Form Singular', 'huset', 'A1-bestemt-sg')
L.nform('ei veske', 'Bestimmte Form Singular', ['veska', 'vesken'], 'A1-bestemt-sg')
L.nform('et eple', 'Bestimmte Form Singular', 'eplet', 'A1-bestemt-sg')
L.nform('en hage', 'Bestimmte Form Singular', 'hagen', 'A1-bestemt-sg')
L.cw('Jeg ser en hund. ___ er stor.', 'Ich sehe einen Hund. Der Hund ist groß.', ['Hunden', 'En hund', 'Hundet'], 'Hunden', 'A1-bestemt-bruk')
L.cw('Hvor er ___? Jeg finner den ikke.', 'Wo ist der Schlüssel? Ich finde ihn nicht.', ['nøkkelen', 'en nøkkel', 'nøkkelet'], 'nøkkelen', 'A1-bestemt-bruk')
L.gap('___ skinner i dag.', 'Heute scheint die Sonne.', ['Sola', 'Solen'], 'A1-bestemt-bruk', note='sol (ei)')
L.tno('Das Haus ist alt.', 'Huset er gammelt.', 'A1-bestemt-sg', [('det hus', 'form', 'Der Artikel ist eine Endung: huset.')])
L.tno('Wo ist die Tasche?', ['Hvor er veska?', 'Hvor er vesken?'], 'A1-bestemt-sg')
L.tno('Ich habe ein Auto. Das Auto ist neu.', 'Jeg har en bil. Bilen er ny.', 'A1-bestemt-bruk')
L.fix('Den katt sover.', 'Katten sover.', 'form', 'Bestimmte Form als Endung: katten.', 'A1-bestemt-sg')
L.fix('Epleet er rødt.', 'Eplet er rødt.', 'spelling', 'Das End-e fällt weg: eple → eplet.', 'A1-bestemt-sg')
L.tde('Katten sover i hagen.', ['Die Katze schläft im Garten.'], 'A1-bestemt-sg')
L.listen('Wo ist die Tasche?', 'Veska er på stolen, ved døra.', ['Auf dem Stuhl bei der Tür', 'Auf dem Tisch', 'Im Auto'], 'Auf dem Stuhl bei der Tür')
L.listen_in('Hör zu und schreibe das Wort in der bestimmten Form.', 'rommet', 'rommet')
L.dict('Hvor er nøkkelen?', 'Wo ist der Schlüssel?')
L.dict('Huset er gammelt.', 'Das Haus ist alt.')
L.open('Erzähle von einem Tier oder einem Gegenstand: zuerst unbestimmt, dann bestimmt (3–4 Sätze).',
       ['Jeg har en …', '… heter …', '… er stor / liten', 'Jeg ser et …'],
       ['Jeg har en hund.', 'Hunden heter Max.', 'Hunden er stor og glad.', 'Jeg har også et hus med hage.'],
       ['Beim ersten Nennen: unbestimmt (en hund).', 'Danach: bestimmt (hunden).', 'Die Endung passt zum Geschlecht.'])
L.speak('Jeg har en katt. Katten heter Pus.', 'Ich habe eine Katze. Die Katze heißt Pus.')
L.save()

# ---------------- L03 Plural unbestimmt ----------------
L = Lesson('A1-M05-L03', 'Mehrzahl: biler, hus, epler',
           ['Den unbestimmten Plural bilden', 'Die Regel für einsilbige et-Wörter kennen', 'Mit Zahlen und «mange» zählen'], 'A1-M05-L02')
L.rule('A1-flertall', 'Der unbestimmte Plural',
       ['Die meisten Substantive bekommen im Plural -er: en bil → biler, ei bok → bøker (mit Umlaut), et eple → epler.',
        'Endet das Wort auf -e, kommt nur -r dazu: en jente → jenter, en hage → hager.',
        'Einsilbige et-Wörter bleiben im Plural gleich: et hus → hus, et bord → bord, et barn → barn.',
        'Wörter auf -er (Personen) bekommen -e: en lærer → lærere, en baker → bakere.'],
       formula='-er · nach -e nur -r · einsilbige et-Wörter: ohne Endung',
       table=(['Singular', 'Plural', 'Regel'],
              [['en bil', 'biler', '-er'], ['ei jente', 'jenter', '-r'], ['et eple', 'epler', '-r'],
               ['et hus', 'hus', 'einsilbig, et'], ['et bord', 'bord', 'einsilbig, et'], ['en lærer', 'lærere', '-er → -ere']]),
       ex=[('Vi har to biler.', 'Wir haben zwei Autos.'), ('Det er tre hus her.', 'Hier sind drei Häuser.'),
           ('Hun har mange venner.', 'Sie hat viele Freunde.')],
       mistakes=[('to huser', 'to hus', 'Einsilbige et-Wörter haben im Plural keine Endung.'),
                 ('to jenteer', 'to jenter', 'Nach -e kommt nur -r.')])
L.rule('A1-mange-noen', 'Zahlen, mange, noen',
       ['Nach Zahlen ab 2 und nach «mange» (viele) und «noen» (einige) steht der unbestimmte Plural.',
        '«en» bedeutet auch «eins»: en bil = ein Auto / ein einziges Auto. Für «ein(e)» bei et-Wörtern: ett hus (genau ein Haus).'],
       ex=[('Jeg har noen spørsmål.', 'Ich habe einige Fragen.'), ('Det er mange turister i Bergen.', 'In Bergen sind viele Touristen.')])
L.noun('spørsmål', 'et', 'Frage', 'spørsmålet', 'spørsmål', 'spørsmålene', 'Har du et spørsmål?', 'Hast du eine Frage?')
L.noun('lærer', 'en', 'Lehrer', 'læreren', 'lærere', 'lærerne', 'Skolen har tjue lærere.', 'Die Schule hat zwanzig Lehrer.')
L.noun('turist', 'en', 'Tourist', 'turisten', 'turister', 'turistene', 'Det er mange turister her.', 'Hier sind viele Touristen.')
L.noun('blomst', 'en', 'Blume', 'blomsten', 'blomster', 'blomstene', 'Hun kjøper blomster.', 'Sie kauft Blumen.')
L.noun('skole', 'en', 'Schule', 'skolen', 'skoler', 'skolene', 'Byen har tre skoler.', 'Die Stadt hat drei Schulen.')
L.noun('dag', 'en', 'Tag', 'dagen', 'dager', 'dagene', 'Jeg er her i fem dager.', 'Ich bin fünf Tage hier.')
L.noun('ord', 'et', 'Wort', 'ordet', 'ord', 'ordene', 'Jeg lærer nye ord.', 'Ich lerne neue Wörter.')
L.noun('land', 'et', 'Land', 'landet', 'land', 'landene', 'Hun har bodd i mange land.', 'Sie hat in vielen Ländern gewohnt.')
L.noun('student', 'en', 'Student', 'studenten', 'studenter', 'studentene', 'Det er tretti studenter i klassen.', 'In der Klasse sind dreißig Studenten.')
L.word('mange', 'viele', 'adjective', 'Vi har mange spørsmål.', 'Wir haben viele Fragen.')
L.word('noen', 'einige; jemand', 'pronoun', 'Jeg har noen venner i Oslo.', 'Ich habe einige Freunde in Oslo.')
L.word('ny', 'neu', 'adjective', 'Jeg lærer nye ord hver dag.', 'Ich lerne jeden Tag neue Wörter.')
L.examples([('Jeg har to katter.', 'Ich habe zwei Katzen.'), ('Det er fem hus i gata.', 'In der Straße sind fünf Häuser.'),
            ('Vi lærer ti nye ord.', 'Wir lernen zehn neue Wörter.'), ('Hun har mange venner.', 'Sie hat viele Freunde.'),
            ('Skolen har tjue lærere.', 'Die Schule hat zwanzig Lehrer.')])
L.dialog('På blomsterbutikken', 'Anna kauft Blumen.', ('Selger', 'Anna'), [
    ('A', 'Hei! Kan jeg hjelpe deg?', 'Hallo! Kann ich dir helfen?'),
    ('B', 'Ja, takk. Jeg vil gjerne ha noen blomster.', 'Ja, danke. Ich hätte gern ein paar Blumen.'),
    ('A', 'Roser eller tulipaner?', 'Rosen oder Tulpen?'),
    ('B', 'Fem tulipaner, takk.', 'Fünf Tulpen, bitte.'),
    ('A', 'Vær så god. Det blir hundre kroner.', 'Bitte schön. Das macht hundert Kronen.')])
for word, note, acc in [('en bil', 'Plural unbestimmt (to …)', 'biler'), ('et hus', 'Plural unbestimmt (to …)', 'hus'),
                        ('ei jente', 'Plural unbestimmt (to …)', 'jenter'), ('et eple', 'Plural unbestimmt (to …)', 'epler'),
                        ('en lærer', 'Plural unbestimmt (to …)', 'lærere'), ('et ord', 'Plural unbestimmt (to …)', 'ord')]:
    L.nform(word, note, acc, 'A1-flertall')
L.cw('Det er tre ___ i gata.', 'In der Straße sind drei Häuser.', ['hus', 'huser', 'husene'], 'hus', 'A1-flertall', 'Einsilbiges et-Wort: Plural ohne Endung.')
L.cw('Hun har mange ___.', 'Sie hat viele Freunde.', ['venner', 'venn', 'vennen'], 'venner', 'A1-mange-noen')
L.tno('Ich habe zwei Fragen.', 'Jeg har to spørsmål.', 'A1-flertall', [('to spørsmåler', 'form', '«spørsmål» ist ein et-Wort mit langer erster Silbe – im Plural ohne Endung.')])
L.tno('Hier sind viele Touristen.', ['Det er mange turister her.', 'Her er det mange turister.'], 'A1-mange-noen')
L.tno('Wir lernen neue Wörter.', 'Vi lærer nye ord.', 'A1-flertall')
L.fix('Vi har to huser.', 'Vi har to hus.', 'form', 'Einsilbige et-Wörter: Plural ohne Endung.', 'A1-flertall')
L.fix('Skolen har ti lærerer.', 'Skolen har ti lærere.', 'form', 'Wörter auf -er bekommen nur -e: lærere.', 'A1-flertall')
L.listen('Wie viele Tulpen kauft Anna?', 'Fem tulipaner, takk.', ['Fünf', 'Vier', 'Zehn'], 'Fünf')
L.dict('Jeg har to katter.', 'Ich habe zwei Katzen.')
L.dict('Det er mange turister her.', 'Hier sind viele Touristen.')
L.describe('Was gibt es in deiner Stadt? Schreibe 4 Sätze mit Zahlen oder «mange».',
           ['Det er …', 'mange', 'to / tre / fem', 'skoler', 'butikker', 'hus', 'turister', 'parker'],
           ['Det er mange hus i byen.', 'Det er tre skoler.', 'Det er mange butikker i sentrum.', 'Om sommeren er det mange turister.'],
           ['Nach Zahlen und «mange» steht der Plural.', 'Einsilbige et-Wörter haben keine Plural-Endung.', 'Jeder Satz beginnt mit «Det er» oder einer Ortsangabe.'])
L.speak('Jeg vil gjerne ha noen blomster.', 'Ich hätte gern ein paar Blumen.')
L.save()

# ---------------- L04 Plural bestimmt ----------------
L = Lesson('A1-M05-L04', 'Bestimmter Plural: bilene, husene',
           ['Den bestimmten Plural mit -ene bilden', 'Alle vier Formen eines Substantivs sicher benutzen'], 'A1-M05-L03')
L.rule('A1-flertall-bestemt', 'Die Endung -ene',
       ['Der bestimmte Plural endet fast immer auf -ene: bilene (die Autos), husene (die Häuser), jentene (die Mädchen).',
        'Endet das Wort auf -e, fällt das -e weg: epler → eplene, hager → hagene.',
        'Wörter auf -er (Personen) bekommen -ne: lærere → lærerne.',
        'Ausnahme: barn → barna (die Kinder). Bei et-Wörtern ist -a manchmal möglich: husa, borda (eher gesprochen).'],
       formula='en bil – bilen – biler – bilene',
       table=(['unbestimmt Sg.', 'bestimmt Sg.', 'unbestimmt Pl.', 'bestimmt Pl.'],
              [['en bil', 'bilen', 'biler', 'bilene'], ['ei jente', 'jenta', 'jenter', 'jentene'], ['et hus', 'huset', 'hus', 'husene'],
               ['et eple', 'eplet', 'epler', 'eplene'], ['en lærer', 'læreren', 'lærere', 'lærerne'], ['et barn', 'barnet', 'barn', 'barna']]),
       ex=[('Bilene er nye.', 'Die Autos sind neu.'), ('Barna leker ute.', 'Die Kinder spielen draußen.'), ('Lærerne er hyggelige.', 'Die Lehrer sind nett.')],
       mistakes=[('lærerene', 'lærerne', 'Bei Wörtern auf -er: -ne statt -ene.'), ('barnene', 'barna', '«barn» hat die besondere Form barna.')])
L.noun('barn', 'et', 'Kind', 'barnet', 'barn', 'barna', 'Barna går på skolen.', 'Die Kinder gehen in die Schule.')
L.noun('sko', 'en', 'Schuh', 'skoen', 'sko', 'skoene', 'Skoene er nye.', 'Die Schuhe sind neu.', note='Plural ohne Endung: sko.')
L.noun('klasse', 'en', 'Klasse', 'klassen', 'klasser', 'klassene', 'Klassene er store.', 'Die Klassen sind groß.')
L.noun('kollega', 'en', 'Kollege, Kollegin', 'kollegaen', 'kolleger', 'kollegene', 'Kollegene mine er hyggelige.', 'Meine Kollegen sind nett.')
L.noun('rose', 'en', 'Rose', 'rosen', 'roser', 'rosene', 'Rosene er røde.', 'Die Rosen sind rot.')
L.noun('time', 'en', 'Stunde; Termin', 'timen', 'timer', 'timene', 'Timene er lange.', 'Die Stunden sind lang.')
L.adj('hyggelig', 'nett, angenehm', 'hyggelig', 'hyggelige', 'Naboene er hyggelige.', 'Die Nachbarn sind nett.')
L.adj('ren', 'sauber', 'rent', 'rene', 'Rommene er rene.', 'Die Zimmer sind sauber.')
L.noun('nabo', 'en', 'Nachbar', 'naboen', 'naboer', 'naboene', 'Naboen heter Arne.', 'Der Nachbar heißt Arne.')
L.word('ute', 'draußen', 'adverb', 'Barna er ute.', 'Die Kinder sind draußen.')
L.examples([('Hvor er skoene?', 'Wo sind die Schuhe?'), ('Barna er ute.', 'Die Kinder sind draußen.'),
            ('Rommene er rene.', 'Die Zimmer sind sauber.'), ('Naboene er hyggelige.', 'Die Nachbarn sind nett.'),
            ('Eplene er på bordet.', 'Die Äpfel liegen auf dem Tisch.')])
L.dialog('Nye naboer', 'Lise erzählt von den neuen Nachbarn.', ('Lise', 'Per'), [
    ('A', 'Har du sett de nye naboene?', 'Hast du die neuen Nachbarn gesehen?'),
    ('B', 'Ja, de er veldig hyggelige.', 'Ja, sie sind sehr nett.'),
    ('A', 'Har de barn?', 'Haben sie Kinder?'),
    ('B', 'Ja, to. Barna leker ute med Emma nå.', 'Ja, zwei. Die Kinder spielen gerade draußen mit Emma.'),
    ('A', 'Så fint!', 'Wie schön!')])
for word, acc in [('biler', 'bilene'), ('hus', 'husene'), ('jenter', 'jentene'), ('epler', 'eplene'), ('lærere', 'lærerne'), ('barn', 'barna')]:
    L.nform(word, 'Bestimmte Form Plural (die …)', acc, 'A1-flertall-bestemt')
L.cw('___ leker i hagen.', 'Die Kinder spielen im Garten.', ['Barna', 'Barnene', 'Barnet'], 'Barna', 'A1-flertall-bestemt')
L.cw('Hvor er ___? Jeg finner dem ikke.', 'Wo sind die Schuhe? Ich finde sie nicht.', ['skoene', 'skoen', 'sko'], 'skoene', 'A1-flertall-bestemt')
L.tno('Die Autos sind neu.', 'Bilene er nye.', 'A1-flertall-bestemt')
L.tno('Die Lehrer sind nett.', 'Lærerne er hyggelige.', 'A1-flertall-bestemt', [('lærerene', 'form', 'Bei -er-Wörtern: lærerne.')])
L.tno('Die Zimmer sind sauber.', 'Rommene er rene.', 'A1-flertall-bestemt')
L.fix('Barnene er ute.', 'Barna er ute.', 'form', '«barn» hat im bestimmten Plural die Form barna.', 'A1-flertall-bestemt')
L.fix('Epleene er røde.', 'Eplene er røde.', 'spelling', 'Das -e fällt weg: eplene.', 'A1-flertall-bestemt')
L.build('Die Nachbarn sind sehr nett.', 'Naboene er veldig hyggelige.', ['naboer', 'har'], 'A1-flertall-bestemt')
L.listen('Was machen die Kinder?', 'Barna leker ute med Emma nå.', ['Sie spielen draußen.', 'Sie sind in der Schule.', 'Sie schlafen.'], 'Sie spielen draußen.')
L.dict('Naboene er hyggelige.', 'Die Nachbarn sind nett.')
L.dict('Hvor er skoene?', 'Wo sind die Schuhe?')
L.open('Schreibe für drei Wörter alle vier Formen auf und bilde mit jeder bestimmten Pluralform einen Satz.',
       ['en …', '…en', '…er', '…ene'],
       ['en bil – bilen – biler – bilene: Bilene er nye.', 'et hus – huset – hus – husene: Husene er gamle.', 'ei jente – jenta – jenter – jentene: Jentene spiller fotball.'],
       ['Alle vier Formen sind richtig.', 'Die bestimmte Pluralform endet auf -ene (Ausnahmen: -erne, barna).', 'Jeder Satz hat ein Verb.'])
L.speak('Barna leker ute med Emma nå.', 'Die Kinder spielen gerade draußen mit Emma.')
L.save()

# ---------------- L05 Unregelmäßige Formen ----------------
L = Lesson('A1-M05-L05', 'Unregelmäßige Substantive',
           ['Die häufigsten unregelmäßigen Pluralformen kennen', 'Wörter mit Umlaut im Plural erkennen', 'Familienwörter richtig beugen'], 'A1-M05-L04')
L.rule('A1-uregelmessig', 'Plural mit Vokalwechsel',
       ['Einige häufige Wörter ändern im Plural ihren Vokal – ähnlich wie im Deutschen (Mann → Männer).',
        'Diese Formen muss man auswendig lernen. Es sind nicht viele, aber man braucht sie jeden Tag.'],
       table=(['Singular', 'bestimmt Sg.', 'Plural', 'bestimmt Pl.'],
              [['en mann', 'mannen', 'menn', 'mennene'], ['ei bok', 'boka', 'bøker', 'bøkene'], ['en fot', 'foten', 'føtter', 'føttene'],
               ['ei hånd', 'hånda', 'hender', 'hendene'], ['ei tann', 'tanna', 'tenner', 'tennene'], ['en bror', 'broren', 'brødre', 'brødrene'],
               ['ei datter', 'dattera', 'døtre', 'døtrene'], ['et øye', 'øyet', 'øyne', 'øynene']]),
       ex=[('Det er tre menn i bilen.', 'Im Auto sitzen drei Männer.'), ('Jeg har to brødre.', 'Ich habe zwei Brüder.'),
           ('Hun har blå øyne.', 'Sie hat blaue Augen.')],
       mistakes=[('to manner', 'to menn', 'Plural von «mann» ist «menn».'), ('to boker', 'to bøker', 'Umlaut im Plural: bøker.')])
L.rule('A1-familie-flertall', 'Familienwörter',
       ['Die Familienwörter haben besondere Formen: far → fedre, mor → mødre, søster → søstre, bror → brødre.',
        'Im Singular sagt man oft «faren min» / «far» ohne Artikel, wenn man von der eigenen Familie spricht: Far er hjemme.'],
       table=(['Singular', 'bestimmt Sg.', 'Plural', 'bestimmt Pl.'],
              [['en far', 'faren', 'fedre', 'fedrene'], ['ei mor', 'mora', 'mødre', 'mødrene'], ['ei søster', 'søstera', 'søstre', 'søstrene']]),
       ex=[('Mødrene venter ved skolen.', 'Die Mütter warten an der Schule.'), ('Søstrene mine bor i Bergen.', 'Meine Schwestern wohnen in Bergen.')])
L.noun('mann', 'en', 'Mann', 'mannen', 'menn', 'mennene', 'Mannen heter Arne.', 'Der Mann heißt Arne.')
L.noun('fot', 'en', 'Fuß', 'foten', 'føtter', 'føttene', 'Føttene mine er kalde.', 'Meine Füße sind kalt.')
L.noun('hånd', 'ei', 'Hand', 'hånda', 'hender', 'hendene', 'Vask hendene!', 'Wasch dir die Hände!')
L.noun('tann', 'ei', 'Zahn', 'tanna', 'tenner', 'tennene', 'Jeg pusser tennene.', 'Ich putze mir die Zähne.')
L.noun('bror', 'en', 'Bruder', 'broren', 'brødre', 'brødrene', 'Jeg har to brødre.', 'Ich habe zwei Brüder.')
L.noun('datter', 'ei', 'Tochter', 'dattera', 'døtre', 'døtrene', 'De har tre døtre.', 'Sie haben drei Töchter.')
L.noun('søster', 'ei', 'Schwester', 'søstera', 'søstre', 'søstrene', 'Søstera mi er lærer.', 'Meine Schwester ist Lehrerin.')
L.noun('far', 'en', 'Vater', 'faren', 'fedre', 'fedrene', 'Far er hjemme.', 'Vater ist zu Hause.')
L.noun('mor', 'ei', 'Mutter', 'mora', 'mødre', 'mødrene', 'Mor jobber i dag.', 'Mutter arbeitet heute.')
L.noun('øye', 'et', 'Auge', 'øyet', 'øyne', 'øynene', 'Hun har blå øyne.', 'Sie hat blaue Augen.')
L.verb('vaske', 'waschen', 'vasker', 'vasket', 'har vasket', 'Vask hendene!', 'Wasch dir die Hände!')
L.verb('pusse', 'putzen (Zähne)', 'pusser', 'pusset', 'har pusset', 'Jeg pusser tennene.', 'Ich putze mir die Zähne.')
L.examples([('Jeg har to brødre og ei søster.', 'Ich habe zwei Brüder und eine Schwester.'),
            ('Vask hendene før middag!', 'Wasch dir vor dem Essen die Hände!'),
            ('Barna pusser tennene.', 'Die Kinder putzen sich die Zähne.'),
            ('Det er mange menn og kvinner her.', 'Hier sind viele Männer und Frauen.'),
            ('Bøkene er på bordet.', 'Die Bücher liegen auf dem Tisch.')])
L.dialog('Familiebildet', 'Jonas zeigt ein Familienfoto.', ('Sara', 'Jonas'), [
    ('A', 'Hvem er det på bildet?', 'Wer ist auf dem Foto?'),
    ('B', 'Det er familien min. Det er mor og far.', 'Das ist meine Familie. Das sind Mutter und Vater.'),
    ('A', 'Og de to mennene?', 'Und die zwei Männer?'),
    ('B', 'Det er brødrene mine, Olav og Erik.', 'Das sind meine Brüder, Olav und Erik.'),
    ('A', 'Har du søstre også?', 'Hast du auch Schwestern?'),
    ('B', 'Nei, bare brødre.', 'Nein, nur Brüder.')])
for word, note, acc in [('en mann', 'Plural unbestimmt', 'menn'), ('ei bok', 'Plural unbestimmt', 'bøker'), ('en bror', 'Plural unbestimmt', 'brødre'),
                        ('ei hånd', 'Plural unbestimmt', 'hender'), ('en fot', 'Plural bestimmt', 'føttene'), ('et øye', 'Plural unbestimmt', 'øyne')]:
    L.nform(word, note, acc, 'A1-uregelmessig')
L.cw('Det er tre ___ i bilen.', 'Im Auto sitzen drei Männer.', ['menn', 'manner', 'mannen'], 'menn', 'A1-uregelmessig')
L.cw('Jeg pusser ___ to ganger om dagen.', 'Ich putze mir zweimal am Tag die Zähne.', ['tennene', 'tannene', 'tenner'], 'tennene', 'A1-uregelmessig')
L.tno('Ich habe zwei Brüder.', 'Jeg har to brødre.', 'A1-uregelmessig', [('brorer', 'form', 'Plural von «bror»: brødre.')])
L.tno('Sie haben drei Töchter.', 'De har tre døtre.', 'A1-uregelmessig')
L.tno('Wasch dir die Hände!', ['Vask hendene!', 'Vask hendene dine!'], 'A1-uregelmessig', [('håndene', 'form', 'Plural: hender – hendene.')])
L.fix('Vi har mange boker.', 'Vi har mange bøker.', 'form', 'Plural mit Umlaut: bøker.', 'A1-uregelmessig')
L.fix('Mine føter er kalde.', 'Føttene mine er kalde.', 'form', 'Plural von «fot»: føtter – føttene; «mine» steht nach dem Substantiv.', 'A1-uregelmessig')
L.listen('Wen zeigt Jonas außer den Eltern?', 'Det er brødrene mine, Olav og Erik.', ['Seine Brüder', 'Seine Schwestern', 'Seine Freunde'], 'Seine Brüder')
L.dict('Jeg har to brødre og ei søster.', 'Ich habe zwei Brüder und eine Schwester.')
L.dict('Hun har blå øyne.', 'Sie hat blaue Augen.')
L.describe('Beschreibe deine Familie in 3–4 Sätzen: Wie viele Brüder, Schwestern, Kinder …?',
           ['Jeg har …', 'brødre', 'søstre', 'barn', 'døtre', 'sønner', 'ingen'],
           ['Jeg har en bror og to søstre.', 'Søstrene mine bor i Berlin.', 'Jeg har ikke barn.', 'Foreldrene mine bor i München.'],
           ['Pluralformen sind richtig (brødre, søstre, døtre).', 'Zahlen stehen vor dem Plural.', 'Jeder Satz hat ein Verb.'])
L.speak('Det er brødrene mine, Olav og Erik.', 'Das sind meine Brüder, Olav und Erik.')
L.save()
print('A1-M05 ok')
