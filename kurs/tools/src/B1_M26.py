import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bokmål und Nynorsk ----------------
L = Lesson('B1-M26-L01', 'Bokmål og nynorsk',
           ['Die zwei Schriftsprachen Norwegens kennen', 'Die häufigsten Unterschiede zwischen Bokmål und Nynorsk erkennen', 'Einfache Nynorsk-Texte verstehen'], 'B1-M25-L03')
L.rule('B1-nynorsk', 'Bokmål und Nynorsk',
       ['Norwegen hat zwei offizielle Schriftsprachen: Bokmål (ca. 87 %) und Nynorsk (ca. 13 %, vor allem in Westnorwegen). Gesprochen wird Dialekt – eine gesprochene «Standardsprache» gibt es nicht.',
        'Pronomen: jeg → eg, vi → vi, hun → ho, de → dei, dem → dei, noe → noko, ingen → ingen.',
        'Fragewörter: hva → kva, hvem → kven, hvor → kvar, hvordan → korleis, hvorfor → kvifor, når → når.',
        'Negation: ikke → ikkje. Verben: er → er, var → var, kommer → kjem, går → går, gjør → gjer, vet → veit, sier → seier, heter → heiter.',
        'Diphthonge: Nynorsk oft ei, au, øy wo Bokmål e, ø hat: stein, graut (grøt), heim (hjem), auge (øye).',
        'Feminine Substantive im Plural auf -er/-ar und Infinitiv oft auf -e oder -a: å vere (å være), å kome (å komme).'],
       table=(['Bokmål', 'Nynorsk', 'Deutsch'], [['jeg', 'eg', 'ich'], ['ikke', 'ikkje', 'nicht'], ['hva', 'kva', 'was'], ['hvordan', 'korleis', 'wie'], ['hjem', 'heim', 'nach Hause'], ['noe', 'noko', 'etwas'], ['hun', 'ho', 'sie'], ['kommer', 'kjem', 'kommt']]),
       ex=[('Eg veit ikkje kvar ho bur.', 'Ich weiß nicht, wo sie wohnt. (Bokmål: Jeg vet ikke hvor hun bor.)'), ('Korleis har du det?', 'Wie geht es dir? (Bokmål: Hvordan har du det?)'), ('Dei kjem heim i kveld.', 'Sie kommen heute Abend nach Hause. (Bokmål: De kommer hjem i kveld.)')],
       mistakes=[('Nynorsk ist ein Dialekt.', 'Nynorsk ist eine Schriftsprache.', 'Dialekte werden gesprochen; Nynorsk ist eine Schriftnorm.'), ('Eg er ikke … (gemischt)', 'Eg er ikkje … / Jeg er ikke …', 'Formen nicht mischen.'), ('kvem', 'kven', 'Nynorsk: kven.')])
L.word('eg', 'ich (Nynorsk)', 'pron', 'Eg heiter Ola.', 'Ich heiße Ola.')
L.word('ikkje', 'nicht (Nynorsk)', 'adv', 'Det veit eg ikkje.', 'Das weiß ich nicht.')
L.word('kva', 'was (Nynorsk)', 'pron', 'Kva gjer du i kveld?', 'Was machst du heute Abend?')
L.word('korleis', 'wie (Nynorsk)', 'adv', 'Korleis går det?', 'Wie geht es?')
L.word('kvar', 'wo (Nynorsk)', 'adv', 'Kvar bur du?', 'Wo wohnst du?')
L.word('ho', 'sie (Singular, Nynorsk)', 'pron', 'Ho er lærar.', 'Sie ist Lehrerin.')
L.word('heim', 'nach Hause (Nynorsk)', 'adv', 'Eg går heim no.', 'Ich gehe jetzt nach Hause.')
L.word('noko', 'etwas (Nynorsk)', 'pron', 'Vil du ha noko å drikke?', 'Willst du etwas trinken?')
L.phrase('bokmål', 'Bokmål (Schriftsprache)', 'Dei fleste skriv bokmål.', 'Die meisten schreiben Bokmål.')
L.phrase('nynorsk', 'Nynorsk (Schriftsprache)', 'Ivar Aasen laga grunnlaget for nynorsk.', 'Ivar Aasen schuf die Grundlage für Nynorsk.')
L.examples([('Kva heiter du, og kvar kjem du frå?', 'Wie heißt du, und woher kommst du?'), ('Ho bur i Førde og jobbar på sjukehuset.', 'Sie wohnt in Førde und arbeitet im Krankenhaus.'),
            ('Eg har ikkje tid i dag.', 'Ich habe heute keine Zeit.'), ('Kvifor kjem du ikkje?', 'Warum kommst du nicht?'), ('Alle elevar i Noreg lærer både bokmål og nynorsk.', 'Alle Schüler in Norwegen lernen sowohl Bokmål als auch Nynorsk.')])
L.reading('Språkstriden', [('På 1800-talet skreiv nordmenn dansk, fordi Noreg hadde vore under Danmark i fleire hundre år.', 'Im 19. Jahrhundert schrieben die Norweger Dänisch, weil Norwegen mehrere hundert Jahre unter Dänemark gewesen war.'),
                          ('Språkforskaren Ivar Aasen reiste rundt i landet og samla ord frå dialektane.', 'Der Sprachforscher Ivar Aasen reiste durchs Land und sammelte Wörter aus den Dialekten.'),
                          ('Ut frå dette laga han eit nytt skriftspråk, som i dag heiter nynorsk.', 'Daraus schuf er eine neue Schriftsprache, die heute Nynorsk heißt.'),
                          ('Samtidig vart dansken gradvis meir norsk, og det vart til bokmål.', 'Gleichzeitig wurde das Dänische allmählich norwegischer, und daraus wurde Bokmål.'),
                          ('I dag er begge språka offisielle, og alle elevar lærer begge i skulen.', 'Heute sind beide Sprachen offiziell, und alle Schüler lernen beide in der Schule.')],
          [('Was schrieb man im 19. Jahrhundert?', ['Dänisch', 'Schwedisch', 'Nynorsk'], 'Dänisch'),
           ('Was machte Ivar Aasen?', ['Er sammelte Wörter aus den Dialekten.', 'Er schrieb Theaterstücke.', 'Er war König.'], 'Er sammelte Wörter aus den Dialekten.'),
           ('Woraus entstand Bokmål?', ['Aus dem Dänischen', 'Aus dem Isländischen', 'Aus Dialekten'], 'Aus dem Dänischen')])
L.cw('Eg veit ___. (nicht)', 'Ich weiß nicht.', ['ikkje', 'ikke', 'inkje'], 'ikkje', 'B1-nynorsk')
L.cw('___ heiter du? (Nynorsk)', 'Wie heißt du?', ['Kva', 'Hva', 'Kvem'], 'Kva', 'B1-nynorsk')
L.cw('___ har du det? (Nynorsk)', 'Wie geht es dir?', ['Korleis', 'Hvordan', 'Kvifor'], 'Korleis', 'B1-nynorsk')
L.cw('Eg går ___ no. (Nynorsk)', 'Ich gehe jetzt nach Hause.', ['heim', 'hjem', 'heime'], 'heim', 'B1-nynorsk')
L.cw('___ er lærar. (Nynorsk: sie)', 'Sie ist Lehrerin.', ['Ho', 'Hun', 'Dei'], 'Ho', 'B1-nynorsk')
L.mq('Eg veit ikkje kvar ho bur.', ['Jeg vet ikke hvor hun bor.'], 'Schreibe in Bokmål.', 'Bokmål', 'B1-nynorsk')
L.mq('Kva gjer du i kveld?', ['Hva gjør du i kveld?'], 'Schreibe in Bokmål.', 'Bokmål', 'B1-nynorsk')
L.mq('Korleis kjem eg heim?', ['Hvordan kommer jeg hjem?'], 'Schreibe in Bokmål.', 'Bokmål', 'B1-nynorsk')
L.mq('Jeg har ikke tid.', ['Eg har ikkje tid.'], 'Schreibe in Nynorsk.', 'Nynorsk', 'B1-nynorsk')
L.pick('Welche Sprache schreiben die meisten Norweger?', ['Bokmål', 'Nynorsk', 'Dänisch'], 'Bokmål', prompt='Wissen', rule='B1-nynorsk')
L.pick('Was ist Nynorsk?', ['Eine offizielle Schriftsprache', 'Ein Dialekt aus Oslo', 'Eine Geheimsprache'], 'Eine offizielle Schriftsprache', prompt='Wissen', rule='B1-nynorsk')
L.word_in('nicht (Nynorsk)', 'ikkje', None, 'B1-nynorsk')
L.word_in('ich (Nynorsk)', 'eg', None, 'B1-nynorsk')
L.word_in('wo (Nynorsk)', 'kvar', None, 'B1-nynorsk')
L.word_in('etwas (Nynorsk)', 'noko', None, 'B1-nynorsk')
L.tde('Eg har ikkje tid i dag.', ['Ich habe heute keine Zeit.'], 'B1-nynorsk')
L.tde('Kvifor kjem du ikkje?', ['Warum kommst du nicht?'], 'B1-nynorsk')
L.tde('Ho bur i Førde og jobbar på sjukehuset.', ['Sie wohnt in Førde und arbeitet im Krankenhaus.'], 'B1-nynorsk')
L.listen('Was sagt die Person?', 'Eg veit ikkje kvar ho bur.', ['Ich weiß nicht, wo sie wohnt.', 'Ich weiß, wo sie wohnt.', 'Sie weiß nicht, wo ich wohne.'], 'Ich weiß nicht, wo sie wohnt.')
L.listen('Wer sammelte Wörter aus den Dialekten?', 'Språkforskaren Ivar Aasen samla ord frå dialektane.', ['Ivar Aasen', 'Henrik Ibsen', 'Edvard Grieg'], 'Ivar Aasen')
L.dict('Eg veit ikkje kvar ho bur.', 'Ich weiß nicht, wo sie wohnt.')
L.dict('Korleis har du det?', 'Wie geht es dir?')
L.open('Übersetze diese kurze Nynorsk-Nachricht in Bokmål: «Hei! Eg kjem ikkje heim før klokka seks i dag. Kva skal vi ete til middag? Ho Kari spør om vi vil kome på besøk i helga. Korleis passar det for deg?»',
       ['jeg', 'ikke', 'hjem', 'hva', 'hun', 'hvordan'],
       'Hei! Jeg kommer ikke hjem før klokka seks i dag. Hva skal vi spise til middag? Kari spør om vi vil komme på besøk i helgen. Hvordan passer det for deg?',
       ['Alle Nynorsk-Formen umgesetzt.', 'Inhalt korrekt.'])
L.speak('Eg veit ikkje korleis eg kjem heim.', 'Ich weiß nicht, wie ich nach Hause komme.')
L.save()

# ---------------- L02 Dialektgebiete ----------------
L = Lesson('B1-M26-L02', 'Ka sa du? Dialekter i Norge',
           ['Die vier großen Dialektgebiete kennen', 'Typische Merkmale (Pronomen, Fragewörter, r-Laut) erkennen', 'Die Einstellung der Norweger zu Dialekten verstehen'], 'B1-M26-L01')
L.rule('B1-dialekt', 'Die norwegischen Dialekte',
       ['In Norwegen spricht man überall Dialekt – auch im Fernsehen, in der Politik und an der Uni. Dialekt ist kein Zeichen niedriger Bildung.',
        'Vier Hauptgebiete: Østnorsk (Oslo, Osten), Vestnorsk (Bergen, Westen), Trøndersk (Trondheim), Nordnorsk (Norden).',
        'Pronomen «ich»: jeg/je (Osten), eg (Westen), æ (Trøndelag, Norden). «nicht»: ikke (Osten), ikkje (Westen), ikkje/itj (Trøndelag), ikkje (Norden).',
        'Fragewörter: hva/hvem (Osten), ka/kven (Westen), ka/kæm (Norden, Trøndelag).',
        'r-Laut: gerollt (Zungen-r) in den meisten Gebieten; Zäpfchen-r (wie im Deutschen) in Bergen, Stavanger und Kristiansand.',
        'Trøndersk: Endungen fallen oft weg (Apokope): å kast (å kaste), å snakk (å snakke).'],
       table=(['Gebiet', 'ich', 'nicht', 'was'], [['Oslo/Østlandet', 'jeg / je', 'ikke', 'hva'], ['Bergen/Vestlandet', 'eg', 'ikkje', 'ka / kva'], ['Trøndelag', 'æ / eg', 'itj / ikkje', 'ka'], ['Nord-Norge', 'æ', 'ikkje', 'ka']]),
       ex=[('Æ e fra Tromsø. (= Jeg er fra Tromsø.)', 'Ich bin aus Tromsø.'), ('Ka du sei? (= Hva sier du?)', 'Was sagst du?'), ('Eg har ikkje sett han. (Bergen)', 'Ich habe ihn nicht gesehen.')],
       mistakes=[('Dialekt = schlechtes Norwegisch', 'Dialekt ist normal und respektiert', 'Kulturelles Missverständnis.'), ('Man muss sofort Dialekt sprechen.', 'Lerner sprechen meist eine Variante nahe Bokmål.', 'Verstehen ist das Ziel.'), ('Alle sprechen wie in Oslo.', 'Jede Region hat ihren Dialekt.', 'Große Vielfalt.')])
L.noun('dialekt', 'm', 'Dialekt', 'dialekten', 'dialekter', 'dialektene', 'Hvilken dialekt snakker du?', 'Welchen Dialekt sprichst du?')
L.noun('uttrykk', 'n', 'Ausdruck', 'uttrykket', 'uttrykk', 'uttrykkene', 'Det er et typisk bergensk uttrykk.', 'Das ist ein typischer Bergener Ausdruck.')
L.noun('landsdel', 'm', 'Landesteil', 'landsdelen', 'landsdeler', 'landsdelene', 'Norge har fem landsdeler.', 'Norwegen hat fünf Landesteile.')
L.adj('bergensk', 'bergensisch', 'bergensk', 'bergenske', 'Hun snakker bergensk.', 'Sie spricht Bergener Dialekt.')
L.adj('trøndersk', 'aus Trøndelag', 'trøndersk', 'trønderske', 'Trøndersk er lett å kjenne igjen.', 'Der Trøndelag-Dialekt ist leicht wiederzuerkennen.')
L.adj('nordnorsk', 'nordnorwegisch', 'nordnorsk', 'nordnorske', 'Nordnorsk høres melodisk ut.', 'Nordnorwegisch klingt melodisch.')
L.verb('kjenne igjen', 'wiedererkennen', 'kjenner igjen', 'kjente igjen', 'har kjent igjen', 'Jeg kjente igjen dialekten hans.', 'Ich erkannte seinen Dialekt wieder.')
L.word('æ', 'ich (Nord-/Mittelnorwegen)', 'pron', 'Æ e trøtt.', 'Ich bin müde.')
L.word('ka', 'was (Dialekt)', 'pron', 'Ka e det?', 'Was ist das?')
L.word('itj', 'nicht (Trøndelag)', 'adv', 'Æ veit itj.', 'Ich weiß nicht.')
L.examples([('Hun kommer fra Stavanger – det hører man på r-en.', 'Sie kommt aus Stavanger – das hört man am r.'), ('Det tok meg et år å forstå trøndersk.', 'Ich brauchte ein Jahr, um Trøndersk zu verstehen.'),
            ('På TV snakker programlederne sin egen dialekt.', 'Im Fernsehen sprechen die Moderatoren ihren eigenen Dialekt.'), ('Æ e så glad i Lofoten!', 'Ich liebe die Lofoten so sehr!'), ('Hvilken landsdel kommer du fra?', 'Aus welchem Landesteil kommst du?')])
L.dialog('Hvor kommer du fra?', 'Zwei neue Kollegen aus verschiedenen Regionen.', ('Ståle', 'Lena'), [
    ('A', 'Ka du heite? Æ e Ståle, fra Bodø.', 'Wie heißt du? Ich bin Ståle, aus Bodø.'),
    ('B', 'Unnskyld, kan du si det igjen? Jeg har bare lært bokmål.', 'Entschuldigung, kannst du das noch mal sagen? Ich habe nur Bokmål gelernt.'),
    ('A', 'Haha, selvfølgelig. Hva heter du? Jeg er Ståle, fra Bodø.', 'Haha, natürlich. Wie heißt du? Ich bin Ståle, aus Bodø.'),
    ('B', 'Jeg heter Lena og kommer fra Wien. Er det nordnorsk du snakker?', 'Ich heiße Lena und komme aus Wien. Ist das Nordnorwegisch, was du sprichst?'),
    ('A', 'Ja, «æ» i stedet for «jeg» og «ka» i stedet for «hva».', 'Ja, «æ» statt «jeg» und «ka» statt «hva».'),
    ('B', 'Det høres veldig melodisk ut. Jeg skal prøve å kjenne det igjen!', 'Das klingt sehr melodisch. Ich werde versuchen, es wiederzuerkennen!')])
L.cw('Hvilken ___ snakker du?', 'Welchen Dialekt sprichst du?', ['dialekt', 'språk', 'uttale'], 'dialekt', 'B1-dialekt')
L.cw('I Nord-Norge sier mange «___» for «jeg».', 'In Nordnorwegen sagen viele «æ» für «jeg».', ['æ', 'eg', 'je'], 'æ', 'B1-dialekt')
L.cw('I Bergen sier mange «___» for «jeg».', 'In Bergen sagen viele «eg» für «jeg».', ['eg', 'æ', 'jæ'], 'eg', 'B1-dialekt')
L.cw('Jeg ___ igjen dialekten hans.', 'Ich erkannte seinen Dialekt wieder.', ['kjente', 'kjenner', 'kjent'], 'kjente', 'B1-dialekt')
L.pick('Wo spricht man mit Zäpfchen-r (wie im Deutschen)?', ['In Bergen und Stavanger', 'In Oslo', 'In Tromsø'], 'In Bergen und Stavanger', prompt='Wissen', rule='B1-dialekt')
L.pick('Was bedeutet «Æ veit itj»?', ['Ich weiß nicht.', 'Ich will nicht.', 'Ich gehe nicht.'], 'Ich weiß nicht.', prompt='Dialekt', rule='B1-dialekt')
L.pick('Was bedeutet «Ka e det?»', ['Was ist das?', 'Wo ist das?', 'Wer ist das?'], 'Was ist das?', prompt='Dialekt', rule='B1-dialekt')
L.mq('Æ e fra Tromsø.', ['Jeg er fra Tromsø.'], 'Schreibe in Bokmål.', 'Bokmål', 'B1-dialekt')
L.mq('Ka du heite?', ['Hva heter du?'], 'Schreibe in Bokmål.', 'Bokmål', 'B1-dialekt')
L.tno('Aus welchem Landesteil kommst du?', ['Hvilken landsdel kommer du fra?'], 'B1-dialekt')
L.tno('Das ist ein typischer Ausdruck.', ['Det er et typisk uttrykk.'], 'B1-dialekt')
L.tde('På TV snakker programlederne sin egen dialekt.', ['Im Fernsehen sprechen die Moderatoren ihren eigenen Dialekt.'], 'B1-dialekt')
L.tde('Det tok meg et år å forstå trøndersk.', ['Ich brauchte ein Jahr, um Trøndersk zu verstehen.', 'Es hat ein Jahr gedauert, bis ich Trøndersk verstanden habe.'], 'B1-dialekt')
L.word_in('Ausdruck', 'uttrykk', None, 'B1-dialekt')
L.word_in('Landesteil', 'landsdel', None, 'B1-dialekt')
L.word_in('wiedererkennen', 'kjenne igjen', None, 'B1-dialekt')
L.listen('Woher kommt Ståle?', 'Æ e Ståle, fra Bodø.', ['Aus Bodø', 'Aus Bergen', 'Aus Oslo'], 'Aus Bodø')
L.listen('Wie klingt Nordnorwegisch für Lena?', 'Det høres veldig melodisk ut.', ['Melodisch', 'Hart', 'Langsam'], 'Melodisch')
L.listen('Was sagt die Person?', 'Æ veit itj.', ['Ich weiß nicht.', 'Ich komme nicht.', 'Ich will nicht.'], 'Ich weiß nicht.')
L.dict('Hvilken dialekt snakker du?', 'Welchen Dialekt sprichst du?')
L.dict('På TV snakker programlederne sin egen dialekt.', 'Im Fernsehen sprechen die Moderatoren ihren eigenen Dialekt.')
L.essay('Vergleiche die Rolle von Dialekten in deinem Land und in Norwegen (90–110 Wörter). Spricht man im Fernsehen, in der Schule, im Beruf Dialekt? Welchen norwegischen Dialekt findest du schön oder schwer?',
        ['dialekt', 'i motsetning til', 'kjenne igjen', 'uttale', 'synes'],
        'I Tyskland snakker mange dialekt hjemme, men på jobben og på TV bruker de fleste standardtysk. I Norge er det annerledes. Her snakker folk dialekt overalt – også statsministeren og nyhetsoppleserne. Jeg synes det er fint, fordi dialekten viser hvor man kommer fra. Men for meg som lærer norsk, er det vanskelig. Trøndersk forstår jeg nesten ikke, fordi de kutter så mange endelser. Bergensk liker jeg godt, og det er lett å kjenne igjen på r-en. Nordnorsk høres melodisk ut. Jeg håper at jeg en dag kan forstå alle dialektene.',
        ['Vergleich klar.', 'Dialektwissen korrekt.'], minWords=90)
L.speak('Æ e fra Tromsø, og eg bur i Bergen.', 'Ich bin aus Tromsø, und ich wohne in Bergen.')
L.save()

# ---------------- L03 Grammatische Varianten im Bokmål ----------------
L = Lesson('B1-M26-L03', 'Boka eller boken? Varianten im Bokmål',
           ['Die Wahlformen im Bokmål (a-Formen, -et/-a) kennen', 'Radikales und konservatives Bokmål unterscheiden', 'Konsequent eine Variante verwenden'], 'B1-M26-L02')
L.rule('B1-valgfrie', 'Wahlformen im Bokmål',
       ['Bokmål erlaubt viele Varianten. Beide sind richtig – aber man sollte im selben Text konsequent sein.',
        'Feminine Substantive: ei bok – boka (radikaler) / en bok – boken (konservativer). Auch: jenta/jenten, sola/solen, avisa/avisen.',
        'Präteritum schwacher Verben: kastet / kasta, snakket / snakka (beide korrekt).',
        'Andere Paare: hjem/heim, nå/no (Nynorsk!), mellom/imellom, sne/snø (sne ist veraltet), efter (veraltet) → etter.',
        'Oslo-Sprache und viele junge Leute benutzen a-Formen (boka, jenta); Presse und Behörden oft -en (boken).',
        'In diesem Kurs verwenden wir beide Formen; die Übungen akzeptieren beide, wo es möglich ist.'],
       table=(['Konservativ', 'Radikal', 'Deutsch'], [['boken', 'boka', 'das Buch'], ['jenten', 'jenta', 'das Mädchen'], ['solen', 'sola', 'die Sonne'], ['kastet', 'kasta', 'warf'], ['snakket', 'snakka', 'sprach']]),
       ex=[('Jenta leste boka. = Jenten leste boken.', 'Das Mädchen las das Buch.'), ('Vi snakket/snakka lenge.', 'Wir sprachen lange.'), ('Sola skinner. = Solen skinner.', 'Die Sonne scheint.')],
       mistakes=[('Jenta leste boken. (gemischt)', 'Jenta leste boka. / Jenten leste boken.', 'Im selben Text konsequent bleiben.'), ('et bok', 'ei bok / en bok', 'Feminin oder maskulin, nie Neutrum.'), ('efter', 'etter', 'efter ist veraltet.')])
L.noun('variant', 'm', 'Variante', 'varianten', 'varianter', 'variantene', 'Begge variantene er riktige.', 'Beide Varianten sind richtig.')
L.noun('rettskriving', 'm', 'Rechtschreibung', 'rettskrivingen', 'rettskrivinger', 'rettskrivingene', 'Rettskrivingen ble endret i 2005.', 'Die Rechtschreibung wurde 2005 geändert.')
L.noun('ordbok', 'f', 'Wörterbuch', 'ordboka', 'ordbøker', 'ordbøkene', 'Sjekk i ordboka.', 'Schau im Wörterbuch nach.', defSgAlt='ordboken')
L.noun('jente', 'f', 'Mädchen', 'jenta', 'jenter', 'jentene', 'Jenta heter Ida.', 'Das Mädchen heißt Ida.', defSgAlt='jenten')
L.noun('sol', 'f', 'Sonne', 'sola', 'soler', 'solene', 'Sola går ned klokka ti.', 'Die Sonne geht um zehn unter.', defSgAlt='solen')
L.adj('konsekvent', 'konsequent', 'konsekvent', 'konsekvente', 'Vær konsekvent i teksten.', 'Sei im Text konsequent.')
L.adj('valgfri', 'wahlfrei, frei wählbar', 'valgfritt', 'valgfrie', 'Formen er valgfri.', 'Die Form ist frei wählbar.')
L.verb('kaste', 'werfen', 'kaster', 'kastet', 'har kastet', 'Han kastet ballen.', 'Er warf den Ball.')
L.phrase('Språkrådet', 'der Norwegische Sprachrat', 'Språkrådet bestemmer rettskrivingen.', 'Der Sprachrat bestimmt die Rechtschreibung.')
L.phrase('Bokmålsordboka', 'das offizielle Bokmål-Wörterbuch', 'I Bokmålsordboka ser du alle formene.', 'Im Bokmål-Wörterbuch siehst du alle Formen.')
L.examples([('Både «boka» og «boken» er riktig bokmål.', 'Sowohl «boka» als auch «boken» ist korrektes Bokmål.'), ('Avisa skriver «solen», men jeg sier «sola».', 'Die Zeitung schreibt «solen», aber ich sage «sola».'),
            ('I Bokmålsordboka kan du se hvilke former som er tillatt.', 'Im Bokmål-Wörterbuch kannst du sehen, welche Formen erlaubt sind.'), ('Vær konsekvent: Velg én form og bruk den i hele teksten.', 'Sei konsequent: Wähle eine Form und benutze sie im ganzen Text.'), ('Hun kasta/kastet alle de gamle avisene.', 'Sie warf alle alten Zeitungen weg.')])
L.reading('Hvorfor så mange former?', [('Bokmål har flere valgfrie former enn de fleste andre skriftspråk.', 'Bokmål hat mehr Wahlformen als die meisten anderen Schriftsprachen.'),
                                       ('Grunnen er historisk: Politikerne ønsket på 1900-tallet å bringe bokmål og nynorsk nærmere hverandre.', 'Der Grund ist historisch: Die Politiker wollten im 20. Jahrhundert Bokmål und Nynorsk einander näherbringen.'),
                                       ('Derfor ble mange former fra dialektene tatt inn i bokmål, for eksempel a-endinger.', 'Deshalb wurden viele Formen aus den Dialekten ins Bokmål aufgenommen, zum Beispiel a-Endungen.'),
                                       ('Planen om ett felles språk, «samnorsk», ble aldri gjennomført.', 'Der Plan einer gemeinsamen Sprache, «Samnorsk», wurde nie umgesetzt.'),
                                       ('I dag velger hver skribent selv, men Språkrådet anbefaler å være konsekvent.', 'Heute wählt jeder Schreiber selbst, aber der Sprachrat empfiehlt, konsequent zu sein.')],
          [('Warum gibt es viele Wahlformen?', ['Aus historischen Gründen', 'Wegen Fehlern', 'Wegen des Internets'], 'Aus historischen Gründen'),
           ('Was war «Samnorsk»?', ['Ein Plan für eine gemeinsame Sprache', 'Ein Dialekt', 'Ein Wörterbuch'], 'Ein Plan für eine gemeinsame Sprache'),
           ('Was empfiehlt der Sprachrat?', ['Konsequent zu sein', 'Nur a-Formen', 'Nur Nynorsk'], 'Konsequent zu sein')])
L.cw('Jenta leste ___. (passend zu «jenta»)', 'Das Mädchen las das Buch.', ['boka', 'boken', 'bokene'], 'boka', 'B1-valgfrie')
L.cw('Jenten leste ___. (passend zu «jenten»)', 'Das Mädchen las das Buch.', ['boken', 'boka', 'bokka'], 'boken', 'B1-valgfrie')
L.cw('Sjekk i ___ .', 'Schau im Wörterbuch nach.', ['ordboka', 'ordbokket', 'ordboket'], 'ordboka', 'B1-valgfrie')
L.cw('Vær ___ i teksten.', 'Sei im Text konsequent.', ['konsekvent', 'konsekvens', 'konsekvente'], 'konsekvent', 'B1-valgfrie')
L.gap('___ skinner i dag. (sol, bestimmt)', 'Heute scheint die Sonne.', ['Sola', 'Solen'], 'B1-valgfrie')
L.gap('Han ___ ballen. (kaste, Präteritum)', 'Er warf den Ball.', ['kastet', 'kasta'], 'B1-valgfrie')
L.nform('avis', 'bestimmt Singular', ['avisa', 'avisen'], 'B1-valgfrie')
L.nform('jente', 'bestimmt Singular', ['jenta', 'jenten'], 'B1-valgfrie')
L.pick('Welcher Satz ist konsequent?', ['Jenta leste boka i sola.', 'Jenta leste boken i sola.', 'Jenten leste boka i solen.'], 'Jenta leste boka i sola.', prompt='Konsequenz', rule='B1-valgfrie')
L.fix('Jenten åpnet boka og la den i sola.', ['Jenta åpnet boka og la den i sola.', 'Jenten åpnet boken og la den i solen.'], 'style', 'Nicht mischen.', 'B1-valgfrie')
L.fix('Han sa det efter middagen.', 'Han sa det etter middagen.', 'spelling', 'efter ist veraltet.', 'B1-valgfrie')
L.fix('Jeg har et ny ordbok.', ['Jeg har ei ny ordbok.', 'Jeg har en ny ordbok.'], 'gender', 'Feminin/Maskulin, nie Neutrum.', 'B1-valgfrie')
L.tno('Die Sonne geht um zehn unter.', ['Sola går ned klokka ti.', 'Solen går ned klokka ti.', 'Sola går ned klokken ti.', 'Solen går ned klokken ti.'], 'B1-valgfrie')
L.tno('Beide Varianten sind richtig.', ['Begge variantene er riktige.', 'Begge variantene er riktig.', 'Begge formene er riktige.'], 'B1-valgfrie')
L.tde('Vær konsekvent: Velg én form og bruk den i hele teksten.', ['Sei konsequent: Wähle eine Form und benutze sie im ganzen Text.'], 'B1-valgfrie')
L.word_in('Rechtschreibung', 'rettskriving', None, 'B1-valgfrie')
L.word_in('Variante', 'variant', None, 'B1-valgfrie')
L.word_in('konsequent', 'konsekvent', None, 'B1-valgfrie')
L.listen('Was wollten die Politiker?', 'Politikerne ønsket å bringe bokmål og nynorsk nærmere hverandre.', ['Bokmål und Nynorsk annähern', 'Nynorsk abschaffen', 'Dänisch einführen'], 'Bokmål und Nynorsk annähern')
L.listen('Was empfiehlt der Sprachrat?', 'Språkrådet anbefaler å være konsekvent.', ['Konsequent zu sein', 'Viel zu mischen', 'Nur Dialekt zu schreiben'], 'Konsequent zu sein')
L.dict('Både boka og boken er riktig bokmål.', 'Sowohl «boka» als auch «boken» ist korrektes Bokmål.')
L.dict('Sola går ned klokka ti.', 'Die Sonne geht um zehn unter.')
L.open('Schreibe diesen Text konsequent in a-Formen um: «Jenten tok boken og avisen og gikk ut i solen. Hun kastet en ball til hunden og snakket lenge med naboen.»',
       ['jenta', 'boka', 'avisa', 'sola', 'kasta', 'snakka'],
       'Jenta tok boka og avisa og gikk ut i sola. Hun kasta en ball til hunden og snakka lenge med naboen.',
       ['Alle Formen konsequent.', 'Inhalt erhalten.'])
L.speak('Jenta leste boka i sola.', 'Das Mädchen las das Buch in der Sonne.')
L.save()
