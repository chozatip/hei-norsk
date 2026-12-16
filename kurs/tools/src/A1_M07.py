import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Verwandtschaft ----------------
L = Lesson('A1-M07-L01', 'Die Familie',
           ['Familienmitglieder benennen', 'Die norwegischen Wörter für Großeltern verstehen', 'Über die eigene Familie sprechen'], 'A1-M06-L06')
L.rule('A1-familie', 'Familienwörter',
       ['Eltern: foreldre (Plural), Geschwister: søsken. Beide Wörter sind praktisch nur im Plural üblich.',
        'Großeltern unterscheidet man nach Seite: mormor (Mutter der Mutter), morfar, farmor (Mutter des Vaters), farfar. Allgemein: besteforeldre, bestemor, bestefar.',
        'Ebenso: tante, onkel, fetter (Cousin), kusine (Cousine), nevø (Neffe), niese (Nichte).',
        'Über die eigene Familie sagt man oft: mora mi / mor, faren min / far.'],
       table=(['Norwegisch', 'Deutsch'], [['mormor', 'Oma (mütterlicherseits)'], ['farfar', 'Opa (väterlicherseits)'], ['foreldre', 'Eltern'],
                                          ['søsken', 'Geschwister'], ['sønn', 'Sohn'], ['datter', 'Tochter'], ['barnebarn', 'Enkelkind']]),
       ex=[('Mormor bor i Tromsø.', 'Meine Oma (mütterlicherseits) wohnt in Tromsø.'), ('Foreldrene mine er pensjonister.', 'Meine Eltern sind Rentner.')],
       mistakes=[('min mor', 'mora mi / min mor', 'Beides ist möglich, aber nachgestellt (mora mi) ist im Alltag häufiger.')])
L.noun('familie', 'en', 'Familie', 'familien', 'familier', 'familiene', 'Familien min er stor.', 'Meine Familie ist groß.')
L.mass('foreldre', 'en', 'Eltern', 'Foreldrene mine bor i Berlin.', 'Meine Eltern wohnen in Berlin.', note='Nur Plural: foreldre, foreldrene.')
L.noun('sønn', 'en', 'Sohn', 'sønnen', 'sønner', 'sønnene', 'Sønnen vår heter Isak.', 'Unser Sohn heißt Isak.')
L.noun('bestemor', 'ei', 'Großmutter', 'bestemora', 'bestemødre', 'bestemødrene', 'Bestemor er åtti år.', 'Oma ist achtzig.')
L.noun('bestefar', 'en', 'Großvater', 'bestefaren', 'bestefedre', 'bestefedrene', 'Bestefar fisker hver dag.', 'Opa angelt jeden Tag.')
L.noun('mormor', 'ei', 'Großmutter (Mutter der Mutter)', 'mormora', 'mormødre', 'mormødrene', 'Mormor bor i Tromsø.', 'Oma wohnt in Tromsø.')
L.noun('farfar', 'en', 'Großvater (Vater des Vaters)', 'farfaren', 'farfedre', 'farfedrene', 'Farfar kommer fra Bergen.', 'Opa kommt aus Bergen.')
L.noun('tante', 'ei', 'Tante', 'tanta', 'tanter', 'tantene', 'Tanta mi er lege.', 'Meine Tante ist Ärztin.')
L.noun('onkel', 'en', 'Onkel', 'onkelen', 'onkler', 'onklene', 'Onkelen min bor i USA.', 'Mein Onkel wohnt in den USA.')
L.noun('fetter', 'en', 'Cousin', 'fetteren', 'fettere', 'fetterne', 'Fetteren min er tolv.', 'Mein Cousin ist zwölf.')
L.noun('kusine', 'ei', 'Cousine', 'kusina', 'kusiner', 'kusinene', 'Kusina mi studerer i Oslo.', 'Meine Cousine studiert in Oslo.')
L.noun('ektemann', 'en', 'Ehemann', 'ektemannen', 'ektemenn', 'ektemennene', 'Ektemannen hennes er svensk.', 'Ihr Mann ist Schwede.', note='Im Alltag meist: mannen min.')
L.noun('kone', 'ei', 'Ehefrau', 'kona', 'koner', 'konene', 'Kona mi heter Liv.', 'Meine Frau heißt Liv.')
L.noun('barnebarn', 'et', 'Enkelkind', 'barnebarnet', 'barnebarn', 'barnebarna', 'De har fem barnebarn.', 'Sie haben fünf Enkelkinder.')
L.adj('gift', 'verheiratet', 'gift', 'gifte', 'Er du gift?', 'Bist du verheiratet?')
L.adj('skilt', 'geschieden', 'skilt', 'skilte', 'Foreldrene mine er skilt.', 'Meine Eltern sind geschieden.')
L.noun('samboer', 'en', 'Lebenspartner(in) (unverheiratet zusammenlebend)', 'samboeren', 'samboere', 'samboerne', 'Samboeren min heter Tor.', 'Mein Lebensgefährte heißt Tor.')
L.examples([('Jeg har en stor familie.', 'Ich habe eine große Familie.'), ('Har du søsken? – Ja, en bror.', 'Hast du Geschwister? – Ja, einen Bruder.'),
            ('Foreldrene mine er skilt.', 'Meine Eltern sind geschieden.'), ('Mormor og morfar bor på landet.', 'Oma und Opa wohnen auf dem Land.'),
            ('Vi har to barn: en sønn og ei datter.', 'Wir haben zwei Kinder: einen Sohn und eine Tochter.')])
L.dialog('Familien til Maria', 'Maria zeigt ihrer Kollegin Fotos.', ('Hege', 'Maria'), [
    ('A', 'Er det familien din?', 'Ist das deine Familie?'),
    ('B', 'Ja. Det er mannen min, Stefan, og barna våre.', 'Ja. Das ist mein Mann Stefan und unsere Kinder.'),
    ('A', 'Hvor gamle er barna?', 'Wie alt sind die Kinder?'),
    ('B', 'Sønnen er ni, og dattera er seks.', 'Der Sohn ist neun und die Tochter ist sechs.'),
    ('A', 'Og hvem er den eldre damen?', 'Und wer ist die ältere Dame?'),
    ('B', 'Det er mormor. Hun er nittien!', 'Das ist meine Oma. Sie ist einundneunzig!')])
L.cw('Moren til moren min er ___.', 'Die Mutter meiner Mutter ist meine Oma.', ['mormor', 'farmor', 'tante'], 'mormor', 'A1-familie')
L.cw('Faren til faren min er ___.', 'Der Vater meines Vaters ist mein Opa.', ['farfar', 'morfar', 'onkel'], 'farfar', 'A1-familie')
L.cw('Søsteren til moren min er ___ mi.', 'Die Schwester meiner Mutter ist meine Tante.', ['tanta', 'kusina', 'niesa'], 'tanta', 'A1-familie')
L.cw('Sønnen til onkelen min er ___ min.', 'Der Sohn meines Onkels ist mein Cousin.', ['fetteren', 'broren', 'nevøen'], 'fetteren', 'A1-familie')
L.tno('Meine Eltern wohnen in Hamburg.', 'Foreldrene mine bor i Hamburg.', 'A1-familie')
L.tno('Hast du Geschwister?', 'Har du søsken?', 'A1-familie')
L.tno('Wir haben einen Sohn und eine Tochter.', ['Vi har en sønn og ei datter.', 'Vi har en sønn og en datter.'], 'A1-familie')
L.tde('Mormor og morfar bor på landet.', ['Oma und Opa wohnen auf dem Land.', 'Meine Großeltern wohnen auf dem Land.'], 'A1-familie')
L.fix('Jeg har to søskener.', 'Jeg har to søsken.', 'form', '«søsken» hat im Plural keine Endung.', 'A1-familie')
L.listen('Wie alt ist Marias Tochter?', 'Sønnen er ni, og dattera er seks.', ['Sechs', 'Neun', 'Sieben'], 'Sechs')
L.listen('Wer ist die ältere Dame?', 'Det er mormor. Hun er nittien!', ['Marias Oma', 'Marias Mutter', 'Marias Tante'], 'Marias Oma')
L.dict('Foreldrene mine er skilt.', 'Meine Eltern sind geschieden.')
L.dict('Vi har to barn.', 'Wir haben zwei Kinder.')
L.describe('Stell deine Familie vor (5 Sätze): Wer gehört dazu, wie alt sind sie, wo wohnen sie?',
           ['Familien min er …', 'foreldre', 'søsken', 'mormor', 'bor i', 'er … år'],
           ['Familien min er ikke så stor.', 'Foreldrene mine bor i Köln.', 'Jeg har ei søster. Hun er trettito.', 'Mormor er åttifem år.', 'Jeg er gift og har en sønn.'],
           ['Familienwörter richtig (foreldre, søsken, mormor …).', 'Alter mit «er … år».', 'V2 in jedem Satz.'])
L.speak('Det er mannen min og barna våre.', 'Das sind mein Mann und unsere Kinder.')
L.save()

# ---------------- L02 Menschen beschreiben ----------------
L = Lesson('A1-M07-L02', 'Menschen beschreiben',
           ['Aussehen beschreiben', 'Charakter beschreiben', '«ser … ut» benutzen'], 'A1-M07-L01')
L.rule('A1-beskrive', 'Wie sieht jemand aus?',
       ['Frage: Hvordan ser han ut? (Wie sieht er aus?) – Antwort: Han er høy og har mørkt hår.',
        '«å se ut» ist ein Verb mit Partikel: Hun ser glad ut. (Sie sieht froh aus.) «ut» steht am Satzende.',
        'Haare und Augen: Hun har lyst hår og blå øyne. Bart = bart, Brille = briller.',
        'Charakter: Han er snill og morsom. (Er ist nett und lustig.)'],
       ex=[('Hvordan ser søstera di ut?', 'Wie sieht deine Schwester aus?'), ('Hun er lav og har langt, mørkt hår.', 'Sie ist klein und hat lange, dunkle Haare.'),
           ('Han ser trøtt ut.', 'Er sieht müde aus.')],
       mistakes=[('Han ser ut trøtt.', 'Han ser trøtt ut.', '«ut» steht am Ende.'), ('Hun har mørk hår.', 'Hun har mørkt hår.', '«hår» ist ein et-Wort: mørkt hår.')])
L.mass('hår', 'et', 'Haar, Haare', 'Hun har langt hår.', 'Sie hat lange Haare.', note='Unzählbar: håret.')
L.adj('høy', 'groß (Körpergröße), hoch', 'høyt', 'høye', 'Han er høy.', 'Er ist groß.')
L.adj('lav', 'klein (Körpergröße), niedrig', 'lavt', 'lave', 'Hun er ganske lav.', 'Sie ist ziemlich klein.')
L.adj('lang', 'lang', 'langt', 'lange', 'Hun har langt hår.', 'Sie hat lange Haare.')
L.adj('kort', 'kurz', 'kort', 'korte', 'Han har kort hår.', 'Er hat kurze Haare.')
L.adj('blond', 'blond', 'blondt', 'blonde', 'Barna er blonde.', 'Die Kinder sind blond.')
L.adj('blå', 'blau', 'blått', 'blå', 'Hun har blå øyne.', 'Sie hat blaue Augen.')
L.adj('brun', 'braun', 'brunt', 'brune', 'Han har brune øyne.', 'Er hat braune Augen.')
L.adj('pen', 'hübsch', 'pent', 'pene', 'Du ser pen ut i dag.', 'Du siehst heute hübsch aus.')
L.adj('snill', 'lieb, nett', 'snilt', 'snille', 'Bestemor er veldig snill.', 'Oma ist sehr lieb.')
L.adj('morsom', 'lustig', 'morsomt', 'morsomme', 'Onkelen min er morsom.', 'Mein Onkel ist lustig.')
L.adj('sjenert', 'schüchtern', 'sjenert', 'sjenerte', 'Gutten er litt sjenert.', 'Der Junge ist etwas schüchtern.')
L.adj('ung', 'jung', 'ungt', 'unge', 'Hun er ung.', 'Sie ist jung.')
L.mass('briller', 'en', 'Brille', 'Han bruker briller.', 'Er trägt eine Brille.', note='Nur Plural: briller, brillene.')
L.verb('se ut', 'aussehen', 'ser ut', 'så ut', 'har sett ut', 'Hvordan ser han ut?', 'Wie sieht er aus?')
L.examples([('Hvordan ser han ut?', 'Wie sieht er aus?'), ('Han er høy og har kort, mørkt hår.', 'Er ist groß und hat kurze, dunkle Haare.'),
            ('Hun har blå øyne og bruker briller.', 'Sie hat blaue Augen und trägt eine Brille.'), ('Bestefar er snill og morsom.', 'Opa ist lieb und lustig.'),
            ('Du ser trøtt ut!', 'Du siehst müde aus!')])
L.dialog('Hvem er det?', 'Auf einer Party: Wer ist Tor?', ('Siri', 'Anna'), [
    ('A', 'Kjenner du Tor?', 'Kennst du Tor?'),
    ('B', 'Nei. Hvordan ser han ut?', 'Nein. Wie sieht er aus?'),
    ('A', 'Han er høy og har kort, blondt hår og skjegg.', 'Er ist groß und hat kurze, blonde Haare und einen Bart.'),
    ('B', 'Og briller?', 'Und eine Brille?'),
    ('A', 'Ja! Der er han, ved vinduet. Han er veldig hyggelig.', 'Ja! Da ist er, am Fenster. Er ist sehr nett.')])
L.cw('Hun har ___ hår.', 'Sie hat lange Haare.', ['langt', 'lang', 'lange'], 'langt', 'A1-beskrive', '«hår» ist ein et-Wort: langt hår.')
L.cw('Han har ___ øyne.', 'Er hat braune Augen.', ['brune', 'brun', 'brunt'], 'brune', 'A1-beskrive', 'Plural: brune.')
L.cw('Du ser glad ___!', 'Du siehst froh aus!', ['ut', 'på', 'inn'], 'ut', 'A1-beskrive')
L.cw('Han er ikke lav, han er ___.', 'Er ist nicht klein, er ist groß.', ['høy', 'stor', 'lang'], 'høy', 'A1-beskrive', 'Körpergröße: høy / lav.')
L.tno('Wie sieht deine Schwester aus?', ['Hvordan ser søstera di ut?', 'Hvordan ser søsteren din ut?'], 'A1-beskrive', [('ser ut søster', 'order', '«ut» steht am Ende.')])
L.tno('Er hat kurze, dunkle Haare.', 'Han har kort, mørkt hår.', 'A1-beskrive')
L.tno('Sie ist nett und lustig.', ['Hun er snill og morsom.', 'Hun er hyggelig og morsom.'], 'A1-beskrive')
L.fix('Hun ser ut trøtt.', 'Hun ser trøtt ut.', 'order', '«ut» steht am Ende.', 'A1-beskrive')
L.fix('Han har lang hår.', 'Han har langt hår.', 'form', '«hår» ist ein et-Wort: langt hår.', 'A1-beskrive')
L.build('Er trägt eine Brille.', 'Han bruker briller.', ['har', 'brille'])
L.listen('Wie sieht Tor aus?', 'Han er høy og har kort, blondt hår og skjegg.', ['Groß, kurze blonde Haare, Bart', 'Klein, lange Haare', 'Groß, dunkle Haare, keine Brille'], 'Groß, kurze blonde Haare, Bart')
L.dict('Hun har blå øyne.', 'Sie hat blaue Augen.')
L.dict('Du ser trøtt ut.', 'Du siehst müde aus.')
L.describe('Beschreibe eine Person, die du gut kennst: Aussehen und Charakter (4–5 Sätze).',
           ['Han/Hun er …', 'høy', 'lav', 'har … hår', '… øyne', 'bruker briller', 'snill', 'morsom', 'ser … ut'],
           ['Bestevennen min heter Jan.', 'Han er høy og har kort, brunt hår.', 'Han har blå øyne og bruker briller.', 'Han er snill og veldig morsom.'],
           ['Adjektiv nach et-Wort mit -t (langt hår).', 'Plural mit -e (blå øyne, brune øyne).', 'Aussehen + Charakter beschrieben.'])
L.speak('Han er høy og har kort, blondt hår.', 'Er ist groß und hat kurze, blonde Haare.')
L.save()

# ---------------- L03 Possessivpronomen ----------------
L = Lesson('A1-M07-L03', 'Possessivpronomen: min, din, hans …',
           ['Possessivpronomen nach Geschlecht und Zahl wählen', 'Die nachgestellte Form (boka mi) benutzen', 'hans, hennes, deres verstehen'], 'A1-M07-L02')
L.rule('A1-possessiv', 'mein, dein, unser …',
       ['min/din/vår richten sich nach dem Substantiv: en-Wörter min, ei-Wörter mi, et-Wörter mitt, Plural mine.',
        'hans (sein), hennes (ihr), deres (ihr Pl./Ihr) ändern sich nie.',
        'Am häufigsten steht das Possessiv NACH dem Substantiv in bestimmter Form: bilen min, boka mi, huset mitt, barna mine.',
        'Vorangestellt (min bil) betont es den Besitzer: Det er MIN bil, ikke din!'],
       formula='bilen min · boka mi · huset mitt · barna mine',
       table=(['', 'en-Wort', 'ei-Wort', 'et-Wort', 'Plural'],
              [['mein', 'min', 'mi', 'mitt', 'mine'], ['dein', 'din', 'di', 'ditt', 'dine'], ['unser', 'vår', 'vår', 'vårt', 'våre'],
               ['sein / ihr', 'hans / hennes', 'hans / hennes', 'hans / hennes', 'hans / hennes'], ['ihr (Pl.)', 'deres', 'deres', 'deres', 'deres']]),
       ex=[('Huset mitt er lite.', 'Mein Haus ist klein.'), ('Hvor er veska di?', 'Wo ist deine Tasche?'), ('Bilen hans er ny.', 'Sein Auto ist neu.'),
           ('Barna våre går på skolen.', 'Unsere Kinder gehen zur Schule.')],
       mistakes=[('huset min', 'huset mitt', 'et-Wort: mitt.'), ('min bilen', 'bilen min / min bil', 'Nachgestellt mit bestimmter Form, vorangestellt ohne.')])
L.noun('leilighet', 'en', 'Wohnung', 'leiligheten', 'leiligheter', 'leilighetene', 'Leiligheten min er liten.', 'Meine Wohnung ist klein.')
L.noun('sykkel', 'en', 'Fahrrad', 'sykkelen', 'sykler', 'syklene', 'Sykkelen min er gammel.', 'Mein Fahrrad ist alt.')
L.noun('jakke', 'ei', 'Jacke', 'jakka', 'jakker', 'jakkene', 'Hvor er jakka mi?', 'Wo ist meine Jacke?')
L.noun('navn', 'et', 'Name', 'navnet', 'navn', 'navnene', 'Hva er navnet ditt?', 'Wie ist dein Name?')
L.noun('bursdagsgave', 'en', 'Geburtstagsgeschenk', 'bursdagsgaven', 'bursdagsgaver', 'bursdagsgavene', 'Det er bursdagsgaven din.', 'Das ist dein Geburtstagsgeschenk.')
L.word('min', 'mein (en-Wort)', 'pronoun', 'Sykkelen min er rød.', 'Mein Fahrrad ist rot.', display='min / mi / mitt / mine')
L.word('din', 'dein (en-Wort)', 'pronoun', 'Er det jakka di?', 'Ist das deine Jacke?', display='din / di / ditt / dine')
L.word('hans', 'sein', 'pronoun', 'Bilen hans er ny.', 'Sein Auto ist neu.')
L.word('hennes', 'ihr (von ihr)', 'pronoun', 'Leiligheten hennes er stor.', 'Ihre Wohnung ist groß.')
L.word('vår', 'unser', 'pronoun', 'Huset vårt er gult.', 'Unser Haus ist gelb.', display='vår / vårt / våre')
L.word('deres', 'euer; ihr (Plural)', 'pronoun', 'Barna deres er søte.', 'Ihre Kinder sind süß.')
L.verb('tilhøre', 'gehören', 'tilhører', 'tilhørte', 'har tilhørt', 'Hvem tilhører denne jakka?', 'Wem gehört diese Jacke?')
L.examples([('Hva er navnet ditt?', 'Wie ist dein Name?'), ('Hvor er jakka mi?', 'Wo ist meine Jacke?'), ('Huset vårt er gult.', 'Unser Haus ist gelb.'),
            ('Bilen hennes er ny.', 'Ihr Auto ist neu.'), ('Er det din sykkel eller min?', 'Ist das dein Fahrrad oder meins?')])
L.dialog('Rot i gangen', 'Morgens im Flur: Wem gehört was?', ('Mor', 'Jonas'), [
    ('A', 'Jonas, er det skoene dine?', 'Jonas, sind das deine Schuhe?'),
    ('B', 'Nei, det er skoene til Emma.', 'Nein, das sind Emmas Schuhe.'),
    ('A', 'Og jakka? Er det jakka di?', 'Und die Jacke? Ist das deine Jacke?'),
    ('B', 'Ja, den er min. Og der er sekken min!', 'Ja, die gehört mir. Und da ist mein Rucksack!'),
    ('A', 'Bra. Nå må dere rydde gangen!', 'Gut. Jetzt müsst ihr den Flur aufräumen!')])
L.cw('Huset ___ er gammelt.', 'Mein Haus ist alt.', ['mitt', 'min', 'mi'], 'mitt', 'A1-possessiv')
L.cw('Hvor er boka ___?', 'Wo ist dein Buch?', ['di', 'din', 'ditt'], 'di', 'A1-possessiv')
L.cw('Barna ___ er syv og ni.', 'Unsere Kinder sind sieben und neun.', ['våre', 'vår', 'vårt'], 'våre', 'A1-possessiv')
L.cw('Det er Per. Bilen ___ er rød.', 'Das ist Per. Sein Auto ist rot.', ['hans', 'hennes', 'sin'], 'hans', 'A1-possessiv')
L.cw('Det er Lise. Jakka ___ er blå.', 'Das ist Lise. Ihre Jacke ist blau.', ['hennes', 'hans', 'deres'], 'hennes', 'A1-possessiv')
L.gap('Leiligheten ___ er stor. (mein)', 'Meine Wohnung ist groß.', 'min', 'A1-possessiv')
L.gap('Navnet ___ er Anna. (mein)', 'Mein Name ist Anna.', 'mitt', 'A1-possessiv')
L.tno('Wo ist meine Jacke?', ['Hvor er jakka mi?', 'Hvor er jakken min?'], 'A1-possessiv', [('min jakka', 'form', 'Nachgestellt: jakka mi.')])
L.tno('Unser Haus ist gelb.', 'Huset vårt er gult.', 'A1-possessiv', [('huset vår ', 'form', 'et-Wort: vårt.')])
L.tno('Wie ist dein Name?', 'Hva er navnet ditt?', 'A1-possessiv')
L.fix('Sykkelen mitt er ny.', 'Sykkelen min er ny.', 'form', '«sykkel» ist ein en-Wort: min.', 'A1-possessiv')
L.fix('Min huset er lite.', ['Huset mitt er lite.', 'Mitt hus er lite.'], 'form', 'Nachgestellt mit bestimmter Form: huset mitt.', 'A1-possessiv')
L.listen('Wem gehören die Schuhe?', 'Nei, det er skoene til Emma.', ['Emma', 'Jonas', 'Der Mutter'], 'Emma')
L.dict('Hvor er jakka mi?', 'Wo ist meine Jacke?')
L.dict('Huset vårt er gult.', 'Unser Haus ist gelb.')
L.describe('Beschreibe deine Sachen und die deiner Familie (4 Sätze mit verschiedenen Possessivpronomen).',
           ['… min / mi / mitt / mine', 'hans', 'hennes', 'vår'],
           ['Leiligheten min er i sentrum.', 'Sykkelen min er gammel.', 'Bilen hennes er ny.', 'Barna våre heter Ida og Ben.'],
           ['min/mi/mitt/mine passt zum Substantiv.', 'Nachgestellt: Substantiv in bestimmter Form.', 'hans/hennes für dritte Personen.'])
L.speak('Ja, den er min. Og der er sekken min!', 'Ja, die gehört mir. Und da ist mein Rucksack!')
L.save()

# ---------------- L04 Objektpronomen ----------------
L = Lesson('A1-M07-L04', 'Objektformen: meg, deg, ham …',
           ['Die Objektformen der Pronomen kennen', 'Pronomen nach Verben und Präpositionen benutzen'], 'A1-M07-L03')
L.rule('A1-objekt', 'mich, dich, ihn …',
       ['Nach Verben und Präpositionen stehen Objektformen: Hun ser meg. (Sie sieht mich.) Kom til meg! (Komm zu mir!)',
        'Norwegisch unterscheidet nicht zwischen «mir» und «mich»: beides heißt «meg».',
        'Aussprache: meg [mæi], deg [dæi], seg [sæi].',
        '«ham» und «han» sind als Objektform beide korrekt: Jeg ser ham / han.'],
       table=(['Subjekt', 'Objekt', 'Deutsch'], [['jeg', 'meg', 'mich / mir'], ['du', 'deg', 'dich / dir'], ['han', 'ham / han', 'ihn / ihm'],
                                                 ['hun', 'henne', 'sie / ihr'], ['den / det', 'den / det', 'ihn, sie, es'], ['vi', 'oss', 'uns'],
                                                 ['dere', 'dere', 'euch'], ['de', 'dem', 'sie / ihnen']]),
       ex=[('Kan du hjelpe meg?', 'Kannst du mir helfen?'), ('Jeg ringer deg i kveld.', 'Ich rufe dich heute Abend an.'),
           ('Vi besøker dem på søndag.', 'Wir besuchen sie am Sonntag.')],
       mistakes=[('Hun ser jeg.', 'Hun ser meg.', 'Nach dem Verb: Objektform meg.'), ('med de', 'med dem', 'Nach Präpositionen: dem.')])
L.verb('hjelpe', 'helfen', 'hjelper', 'hjalp', 'har hjulpet', 'Kan du hjelpe meg?', 'Kannst du mir helfen?')
L.verb('ringe', 'anrufen', 'ringer', 'ringte', 'har ringt', 'Jeg ringer deg i morgen.', 'Ich rufe dich morgen an.')
L.verb('besøke', 'besuchen', 'besøker', 'besøkte', 'har besøkt', 'Vi besøker dem i helga.', 'Wir besuchen sie am Wochenende.')
L.verb('kjenne', 'kennen', 'kjenner', 'kjente', 'har kjent', 'Kjenner du henne?', 'Kennst du sie?')
L.verb('elske', 'lieben', 'elsker', 'elsket', 'har elsket', 'Jeg elsker deg.', 'Ich liebe dich.')
L.verb('savne', 'vermissen', 'savner', 'savnet', 'har savnet', 'Jeg savner dere!', 'Ich vermisse euch!')
L.verb('vente', 'warten', 'venter', 'ventet', 'har ventet', 'Vent på meg!', 'Warte auf mich!')
L.word('meg', 'mich, mir', 'pronoun', 'Hjelp meg!', 'Hilf mir!')
L.word('deg', 'dich, dir', 'pronoun', 'Jeg ser deg.', 'Ich sehe dich.')
L.word('henne', 'sie, ihr (Objekt)', 'pronoun', 'Jeg kjenner henne.', 'Ich kenne sie.')
L.word('oss', 'uns', 'pronoun', 'Kom til oss!', 'Komm zu uns!')
L.word('dem', 'sie, ihnen (Plural, Objekt)', 'pronoun', 'Vi ringer dem.', 'Wir rufen sie an.')
L.examples([('Kan du hjelpe meg?', 'Kannst du mir helfen?'), ('Jeg elsker deg.', 'Ich liebe dich.'), ('Kjenner du henne?', 'Kennst du sie?'),
            ('Vi besøker dem på søndag.', 'Wir besuchen sie am Sonntag.'), ('Vent på oss!', 'Warte auf uns!')])
L.dialog('På telefonen', 'Lena ruft ihren Bruder an.', ('Lena', 'Marius'), [
    ('A', 'Hei, Marius! Har du tid til å hjelpe meg på lørdag?', 'Hallo, Marius! Hast du Zeit, mir am Samstag zu helfen?'),
    ('B', 'Ja, hva skal vi gjøre?', 'Ja, was machen wir?'),
    ('A', 'Jeg flytter. Kan du og Tina hjelpe oss?', 'Ich ziehe um. Könnt ihr, du und Tina, uns helfen?'),
    ('B', 'Klart det. Jeg ringer henne i kveld.', 'Klar. Ich rufe sie heute Abend an.'),
    ('A', 'Tusen takk! Jeg savner dere!', 'Tausend Dank! Ich vermisse euch!')])
L.cw('Kan du hjelpe ___?', 'Kannst du mir helfen?', ['meg', 'jeg', 'min'], 'meg', 'A1-objekt')
L.cw('Jeg ringer ___ i morgen.', 'Ich rufe dich morgen an.', ['deg', 'du', 'din'], 'deg', 'A1-objekt')
L.cw('Det er Kari. Kjenner du ___?', 'Das ist Kari. Kennst du sie?', ['henne', 'hun', 'hennes'], 'henne', 'A1-objekt')
L.cw('Barna er hjemme. Vi besøker ___.', 'Die Kinder sind zu Hause. Wir besuchen sie.', ['dem', 'de', 'deres'], 'dem', 'A1-objekt')
L.cw('Vent på ___!', 'Wartet auf uns!', ['oss', 'vi', 'vår'], 'oss', 'A1-objekt')
L.tno('Ich liebe dich.', 'Jeg elsker deg.', 'A1-objekt', [('elsker du', 'form', 'Objektform: deg.')])
L.tno('Kennst du ihn?', ['Kjenner du ham?', 'Kjenner du han?'], 'A1-objekt')
L.tno('Wir vermissen euch.', 'Vi savner dere.', 'A1-objekt')
L.fix('Hun hjelper jeg.', 'Hun hjelper meg.', 'form', 'Nach dem Verb: meg.', 'A1-objekt')
L.fix('Vi spiser middag med de.', 'Vi spiser middag med dem.', 'form', 'Nach Präposition: dem.', 'A1-objekt')
L.build('Kannst du uns helfen?', 'Kan du hjelpe oss?', ['vi', 'hjelper'], 'A1-objekt')
L.listen('Warum ruft Lena an?', 'Jeg flytter. Kan du og Tina hjelpe oss?', ['Sie zieht um.', 'Sie hat Geburtstag.', 'Sie ist krank.'], 'Sie zieht um.')
L.dict('Kan du hjelpe meg?', 'Kannst du mir helfen?')
L.dict('Vi besøker dem på søndag.', 'Wir besuchen sie am Sonntag.')
L.message('Schreibe eine Nachricht an Freunde: Du lädst sie ein und bittest um Hilfe (mindestens 3 Objektpronomen).',
          ['meg', 'deg', 'oss', 'dere', 'dem', 'hjelpe', 'besøke', 'ringe'],
          'Hei Tom og Lisa! Kan dere hjelpe meg på lørdag? Jeg maler stua. Etterpå inviterer jeg dere på pizza. Ring meg i kveld!',
          ['Objektformen nach Verb/Präposition (meg, dere, oss).', 'Keine Subjektform nach dem Verb.', 'V2 in jedem Satz.'], minWords=15)
L.speak('Jeg savner dere!', 'Ich vermisse euch!')
L.save()
print('A1-M07 ok')
