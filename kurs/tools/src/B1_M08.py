import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 som als Subjekt und Objekt ----------------
L = Lesson('B1-M08-L01', 'Huset (som) jeg bor i',
           ['«som» als Subjekt und als Objekt unterscheiden', 'Wissen, wann man «som» weglassen kann', 'Präpositionen am Ende des Relativsatzes richtig setzen'], 'B1-M07-L03')
L.rule('B1-som-objekt', 'Relativsätze: som als Subjekt / Objekt, Präposition am Ende',
       ['«som» ist für alle Genera und Numeri gleich (der, die, das, welche).',
        'som als Subjekt (MUSS stehen): Mannen som bor her, er lege. (Der Mann, der hier wohnt …)',
        'som als Objekt (KANN wegfallen): Boka (som) jeg leser, er spennende. (Das Buch, das ich lese …)',
        'Präposition steht am ENDE des Relativsatzes (nicht vor som!): Huset (som) jeg bor i. (Das Haus, in dem ich wohne.) Personen (som) jeg snakket med. (Die Person, mit der ich sprach.)',
        'Im Relativsatz steht «ikke» vor dem Verb: en film som jeg ikke har sett.',
        'Test: Folgt nach «som» direkt ein Verb → som ist Subjekt → nicht weglassen.'],
       table=(['Deutsch', 'Norwegisch'], [['der Mann, der hier wohnt', 'mannen som bor her'], ['das Buch, das ich lese', 'boka (som) jeg leser'], ['die Stadt, in der ich wohne', 'byen (som) jeg bor i'], ['die Frau, mit der ich sprach', 'kvinnen (som) jeg snakket med'], ['der Film, den ich nicht gesehen habe', 'filmen (som) jeg ikke har sett']]),
       ex=[('Det er den beste boka jeg har lest.', 'Das ist das beste Buch, das ich gelesen habe.'), ('Hun er en person man kan stole på.', 'Sie ist ein Mensch, auf den man sich verlassen kann.'), ('Vennen som hjalp meg, heter Ole.', 'Der Freund, der mir geholfen hat, heißt Ole.')],
       mistakes=[('Huset i som jeg bor …', 'Huset som jeg bor i …', 'Präposition am Ende.'), ('Mannen bor her er lege.', 'Mannen som bor her, er lege.', 'som als Subjekt darf nicht fehlen.'), ('en film som jeg har ikke sett', 'en film som jeg ikke har sett', 'Im Nebensatz: ikke vor dem Verb.')])
L.verb('stole på', 'vertrauen, sich verlassen auf', 'stoler på', 'stolte på', 'har stolt på', 'Du kan stole på meg.', 'Du kannst dich auf mich verlassen.')
L.verb('være glad i', 'mögen, lieb haben', 'er glad i', 'var glad i', 'har vært glad i', 'Byen jeg er mest glad i, er Bergen.', 'Die Stadt, die ich am meisten mag, ist Bergen.')
L.verb('vokse opp', 'aufwachsen', 'vokser opp', 'vokste opp', 'har vokst opp', 'Huset jeg vokste opp i, er solgt.', 'Das Haus, in dem ich aufgewachsen bin, ist verkauft.')
L.verb('snakke om', 'sprechen über', 'snakker om', 'snakket om', 'har snakket om', 'Filmen vi snakket om, går på kino nå.', 'Der Film, über den wir sprachen, läuft jetzt im Kino.')
L.noun('kollega', 'm', 'Kollege, Kollegin', 'kollegaen', 'kolleger', 'kollegene', 'Kollegaen jeg deler kontor med, er fra Polen.', 'Der Kollege, mit dem ich das Büro teile, ist aus Polen.')
L.noun('nabolag', 'n', 'Nachbarschaft, Viertel', 'nabolaget', 'nabolag', 'nabolagene', 'Nabolaget vi bor i, er rolig.', 'Das Viertel, in dem wir wohnen, ist ruhig.')
L.verb('dele', 'teilen', 'deler', 'delte', 'har delt', 'Leiligheten jeg deler med to andre, er stor.', 'Die Wohnung, die ich mit zwei anderen teile, ist groß.')
L.adj('pålitelig', 'zuverlässig', 'pålitelig', 'pålitelige', 'en pålitelig kollega', 'ein zuverlässiger Kollege')
L.examples([('Byen jeg vokste opp i, har forandret seg mye.', 'Die Stadt, in der ich aufgewachsen bin, hat sich sehr verändert.'), ('Har du funnet nøklene du lette etter?', 'Hast du die Schlüssel gefunden, die du gesucht hast?'),
            ('Det er noe jeg ikke forstår.', 'Das ist etwas, was ich nicht verstehe.'), ('Læreren som underviste oss i fjor, har sluttet.', 'Die Lehrerin, die uns letztes Jahr unterrichtet hat, hat aufgehört.'), ('Hun er en kollega alle stoler på.', 'Sie ist eine Kollegin, der alle vertrauen.')])
L.reading('Gata der jeg vokste opp', [('Gata jeg vokste opp i, ligger i en liten by på Vestlandet.', 'Die Straße, in der ich aufgewachsen bin, liegt in einer kleinen Stadt in Westnorwegen.'),
                                     ('Huset vi bodde i, var gult og hadde en stor hage som mor elsket.', 'Das Haus, in dem wir wohnten, war gelb und hatte einen großen Garten, den Mutter liebte.'),
                                     ('Ved siden av bodde en gammel mann som alle barna var litt redde for.', 'Nebenan wohnte ein alter Mann, vor dem alle Kinder ein bisschen Angst hatten.'),
                                     ('Men han var egentlig en snill mann som ga oss epler fra treet sitt.', 'Aber er war eigentlich ein freundlicher Mann, der uns Äpfel von seinem Baum gab.'),
                                     ('Butikken vi kjøpte godteri i, finnes ikke lenger. Nå er det en pizzarestaurant der.', 'Das Geschäft, in dem wir Süßigkeiten kauften, gibt es nicht mehr. Jetzt ist dort eine Pizzeria.')],
          [('Welche Farbe hatte das Haus?', ['Gelb', 'Rot', 'Weiß'], 'Gelb'),
           ('Was gab der alte Mann den Kindern?', ['Äpfel', 'Süßigkeiten', 'Geld'], 'Äpfel'),
           ('Was ist heute dort, wo früher das Geschäft war?', ['Eine Pizzeria', 'Ein Café', 'Nichts'], 'Eine Pizzeria')])
L.cw('Mannen ___ bor her, er lege.', 'Der Mann, der hier wohnt, ist Arzt.', ['som', '–', 'hvem'], 'som', 'B1-som-objekt')
L.cw('Huset jeg bor ___, er gammelt.', 'Das Haus, in dem ich wohne, ist alt.', ['i', 'på', 'som'], 'i', 'B1-som-objekt')
L.cw('Personen jeg snakket ___, var hyggelig.', 'Die Person, mit der ich sprach, war nett.', ['med', 'til', 'om'], 'med', 'B1-som-objekt')
L.cw('Det er en film som jeg ___ har sett.', 'Das ist ein Film, den ich nicht gesehen habe.', ['ikke', 'har ikke', 'ikke ikke'], 'ikke', 'B1-som-objekt')
L.cw('Hun er en person man kan stole ___.', 'Sie ist ein Mensch, auf den man sich verlassen kann.', ['på', 'i', 'med'], 'på', 'B1-som-objekt')
L.cw('Filmen vi snakket ___, går på kino nå.', 'Der Film, über den wir sprachen, läuft jetzt im Kino.', ['om', 'over', 'på'], 'om', 'B1-som-objekt')
L.fix('Byen i som jeg bor, er liten.', 'Byen som jeg bor i, er liten.', 'order', 'Präposition ans Ende.', 'B1-som-objekt')
L.fix('Kvinnen jobber her, er sjefen min.', 'Kvinnen som jobber her, er sjefen min.', 'missing', 'som als Subjekt muss stehen.', 'B1-som-objekt')
L.fix('Det er en bok som jeg har ikke lest.', 'Det er en bok som jeg ikke har lest.', 'order', 'Im Relativsatz: ikke vor dem Verb.', 'B1-som-objekt')
L.pick('In welchem Satz kann man «som» weglassen?', ['Boka som jeg leser, er spennende.', 'Boka som ligger på bordet, er min.', 'Mannen som ringte, var sint.'], 'Boka som jeg leser, er spennende.', prompt='som weglassen?', rule='B1-som-objekt')
L.build('Die Stadt, in der ich aufgewachsen bin, ist klein.', 'Byen jeg vokste opp i , er liten .', ['som i', 'hvor'], 'B1-som-objekt')
L.mq('Jeg bor i et hus. Huset er rødt.', ['Huset jeg bor i, er rødt.', 'Huset som jeg bor i, er rødt.'], 'Verbinde zu einem Satz mit Relativsatz.', 'Relativsatz', 'B1-som-objekt')
L.mq('Jeg snakket med en mann. Mannen var fra Bergen.', ['Mannen jeg snakket med, var fra Bergen.', 'Mannen som jeg snakket med, var fra Bergen.'], 'Verbinde zu einem Satz mit Relativsatz.', 'Relativsatz', 'B1-som-objekt')
L.tno('Das Haus, in dem ich wohne, ist alt.', ['Huset jeg bor i, er gammelt.', 'Huset som jeg bor i, er gammelt.'], 'B1-som-objekt')
L.tno('Hast du die Schlüssel gefunden, die du gesucht hast?', ['Har du funnet nøklene du lette etter?', 'Har du funnet nøklene som du lette etter?'], 'B1-som-objekt')
L.tno('Das ist etwas, was ich nicht verstehe.', ['Det er noe jeg ikke forstår.', 'Det er noe som jeg ikke forstår.'], 'B1-som-objekt')
L.tde('Byen jeg vokste opp i, har forandret seg mye.', ['Die Stadt, in der ich aufgewachsen bin, hat sich sehr verändert.'], 'B1-som-objekt')
L.word_in('vertrauen, sich verlassen auf', 'stole på', None, 'B1-som-objekt')
L.word_in('zuverlässig', 'pålitelig', None, 'B1-som-objekt')
L.listen('Vor wem hatten die Kinder Angst?', 'Ved siden av bodde en gammel mann som alle barna var litt redde for.', ['Vor dem alten Nachbarn', 'Vor dem Hund', 'Vor dem Lehrer'], 'Vor dem alten Nachbarn')
L.listen('Was liebte die Mutter?', 'Huset vi bodde i, var gult og hadde en stor hage som mor elsket.', ['Den Garten', 'Das gelbe Haus', 'Den Apfelbaum'], 'Den Garten')
L.dict('Byen jeg vokste opp i, har forandret seg mye.', 'Die Stadt, in der ich aufgewachsen bin, hat sich sehr verändert.')
L.dict('Hun er en kollega alle stoler på.', 'Sie ist eine Kollegin, der alle vertrauen.')
L.describe('Beschreibe die Straße oder das Haus, in dem du aufgewachsen bist (6–8 Sätze). Benutze mindestens fünf Relativsätze, davon zwei mit Präposition am Ende.',
           ['huset jeg bodde i', 'naboen som', 'butikken vi … i', 'en person som', 'noe jeg'],
           'Huset jeg vokste opp i, lå i en liten landsby nær Freiburg. Det var et gammelt hus som bestefar hadde bygd. Naboen som bodde ved siden av, hadde tre hester. Skolen jeg gikk på, lå bare fem minutter unna. Det fantes et bakeri vi kjøpte brød i hver morgen. Det er noe jeg savner i dag.',
           ['som als Subjekt nie weggelassen.', 'Präpositionen am Ende.'])
L.speak('Huset jeg vokste opp i, var gult og hadde en stor hage.', 'Das Haus, in dem ich aufgewachsen bin, war gelb und hatte einen großen Garten.')
L.save()

# ---------------- L02 der, da, hvor, hvis ----------------
L = Lesson('B1-M08-L02', 'Stedet der vi møttes: der, da, hvis',
           ['Relativsätze für Ort (der/hvor) und Zeit (da/når) bilden', 'Besitz in Relativsätzen ausdrücken (hvis / som … sin)', 'Formelle und informelle Varianten unterscheiden'], 'B1-M08-L01')
L.rule('B1-relativ-der-da', 'Relativ: der/hvor (Ort), da (Zeit), hvis (Besitz)',
       ['Ort: der oder hvor (wo): Byen der jeg vokste opp. = Byen (som) jeg vokste opp i. Alle drei Varianten sind korrekt.',
        'Zeit: da (als/an dem) für Vergangenheit: Den dagen da vi møttes, regnet det. Auch: Den dagen (som) vi møttes. – når für Zukunft/allgemein: Neste gang når du kommer …',
        'Besitz (dessen/deren): hvis – sehr formell: Forfatteren, hvis bok vant prisen, … Im Alltag umschreibt man: Forfatteren som skrev boka som vant prisen …, oder: Mannen som har bilen …',
        'Zusammenfassung: «som» deckt fast alles ab und klingt immer natürlich.'],
       table=(['Funktion', 'formell', 'alltäglich'], [['Ort', 'byen hvor/der jeg bor', 'byen jeg bor i'], ['Zeit', 'dagen da vi møttes', 'dagen vi møttes'], ['Besitz', 'mannen hvis bil står her', 'mannen som eier bilen her']]),
       ex=[('Det er kafeen der vi møttes første gang.', 'Das ist das Café, in dem wir uns zum ersten Mal trafen.'), ('Jeg husker godt dagen da hun ble født.', 'Ich erinnere mich gut an den Tag, an dem sie geboren wurde.'), ('Forfatteren, hvis roman ble filmatisert, holder foredrag i kveld.', 'Der Autor, dessen Roman verfilmt wurde, hält heute Abend einen Vortrag.')],
       mistakes=[('Byen hvor jeg bor i.', 'Byen hvor jeg bor. / Byen jeg bor i.', 'Nicht beides: hvor UND Präposition.'), ('Dagen når vi giftet oss …', 'Dagen da vi giftet oss …', 'Vergangenheit: da.'), ('Mannen som sin bil står her …', 'Mannen som eier bilen her … / Mannen hvis bil står her …', '«som sin» geht nicht.')])
L.word('der', 'wo (relativ); dort', 'adverb', 'Hytta der vi bodde, var liten.', 'Die Hütte, in der wir wohnten, war klein.')
L.word('hvis', 'dessen, deren (formell)', 'pronoun', 'Kunstneren, hvis bilder henger her, er fra Bergen.', 'Der Künstler, dessen Bilder hier hängen, ist aus Bergen.')
L.verb('eie', 'besitzen', 'eier', 'eide', 'har eid', 'Mannen som eier huset, bor i Spania.', 'Der Mann, dem das Haus gehört, wohnt in Spanien.')
L.verb('filmatisere', 'verfilmen', 'filmatiserer', 'filmatiserte', 'har filmatisert', 'Boka ble filmatisert i 2010.', 'Das Buch wurde 2010 verfilmt.')
L.noun('forfatter', 'm', 'Autor(in)', 'forfatteren', 'forfattere', 'forfatterne', 'Forfatteren kommer fra Tromsø.', 'Die Autorin kommt aus Tromsø.')
L.noun('foredrag', 'n', 'Vortrag', 'foredraget', 'foredrag', 'foredragene', 'Foredraget begynner klokka sju.', 'Der Vortrag beginnt um sieben.')
L.noun('øyeblikk', 'n', 'Augenblick', 'øyeblikket', 'øyeblikk', 'øyeblikkene', 'Det var øyeblikket da alt forandret seg.', 'Das war der Augenblick, in dem sich alles veränderte.')
L.noun('eier', 'm', 'Besitzer(in)', 'eieren', 'eiere', 'eierne', 'Eieren av hunden må betale.', 'Der Besitzer des Hundes muss zahlen.')
L.examples([('Jeg vil vise deg stedet der jeg fridde til henne.', 'Ich will dir den Ort zeigen, an dem ich ihr einen Antrag gemacht habe.'), ('Året da jeg kom til Norge, var det rekordmye snø.', 'In dem Jahr, als ich nach Norwegen kam, gab es Rekordschnee.'),
            ('Eieren av bilen som står i innkjørselen, må flytte den.', 'Der Besitzer des Autos, das in der Einfahrt steht, muss es wegfahren.'), ('Det var øyeblikket da alt forandret seg.', 'Das war der Augenblick, in dem sich alles veränderte.'), ('Landet hvor hun er født, ligger i Sør-Amerika.', 'Das Land, in dem sie geboren ist, liegt in Südamerika.')])
L.dialog('Gamle minner', 'Ein Paar fährt durch die Stadt, in der sie sich kennengelernt haben.', ('Kjersti', 'Pål'), [
    ('A', 'Se, der er kafeen der vi møttes første gang!', 'Schau, da ist das Café, in dem wir uns zum ersten Mal getroffen haben!'),
    ('B', 'Jeg husker dagen da jeg sølte kaffe på jakka di.', 'Ich erinnere mich an den Tag, an dem ich Kaffee auf deine Jacke geschüttet habe.'),
    ('A', 'Og du betalte for rensingen. Det var øyeblikket da jeg skjønte at du var snill.', 'Und du hast die Reinigung bezahlt. Das war der Moment, in dem mir klar wurde, dass du nett bist.'),
    ('B', 'Og der borte er leiligheten hvor jeg bodde som student.', 'Und da drüben ist die Wohnung, in der ich als Student gewohnt habe.'),
    ('A', 'Den med den sure huseieren, hvis katt alltid satt i vinduet?', 'Die mit dem mürrischen Hausbesitzer, dessen Katze immer im Fenster saß?'),
    ('B', 'Akkurat den! Tenk at det er tjue år siden.', 'Genau die! Stell dir vor, das ist zwanzig Jahre her.')])
L.cw('Det er kafeen ___ vi møttes.', 'Das ist das Café, in dem wir uns trafen.', ['der', 'da', 'hvis'], 'der', 'B1-relativ-der-da')
L.cw('Jeg husker dagen ___ hun ble født.', 'Ich erinnere mich an den Tag, an dem sie geboren wurde.', ['da', 'der', 'når'], 'da', 'B1-relativ-der-da')
L.cw('Forfatteren, ___ bok vant prisen, kommer fra Bodø.', 'Der Autor, dessen Buch den Preis gewann, kommt aus Bodø.', ['hvis', 'som', 'sin'], 'hvis', 'B1-relativ-der-da')
L.cw('Byen ___ jeg bor, er fin.', 'Die Stadt, in der ich wohne, ist schön.', ['hvor', 'hva', 'hvis'], 'hvor', 'B1-relativ-der-da')
L.cw('Mannen som ___ huset, bor i Spania.', 'Der Mann, dem das Haus gehört, wohnt in Spanien.', ['eier', 'eie', 'eid'], 'eier', 'B1-relativ-der-da')
L.cw('Det var øyeblikket ___ alt forandret seg.', 'Das war der Augenblick, in dem sich alles veränderte.', ['da', 'der', 'hvor'], 'da', 'B1-relativ-der-da')
L.fix('Huset hvor jeg bor i er gammelt.', 'Huset hvor jeg bor, er gammelt.', 'extra', 'Bei «hvor» keine zusätzliche Präposition.', 'B1-relativ-der-da')
L.fix('Jeg husker året når vi flyttet.', 'Jeg husker året da vi flyttet.', 'word', 'Vergangenheit: da.', 'B1-relativ-der-da')
L.pick('Welcher Satz klingt am natürlichsten im Alltag?', ['Huset jeg bor i, er gammelt.', 'Huset, hvis eier jeg er, er gammelt.', 'Huset i hvilket jeg bor, er gammelt.'], 'Huset jeg bor i, er gammelt.', prompt='Register', rule='B1-relativ-der-da')
L.mq('Byen jeg bor i, er liten. (hvor)', ['Byen hvor jeg bor, er liten.'], 'Formuliere mit «hvor».', 'Ort', 'B1-relativ-der-da')
L.mq('Vi møttes på en fest. Det var i 2015.', ['Året da vi møttes, var 2015.', 'Året vi møttes, var 2015.'], 'Formuliere mit «Året da …».', 'Zeit', 'B1-relativ-der-da')
L.tno('Das ist der Ort, an dem wir uns kennengelernt haben.', ['Det er stedet der vi møttes.', 'Det er stedet hvor vi møttes.', 'Det er stedet vi møttes.', 'Det er stedet der vi traff hverandre.'], 'B1-relativ-der-da')
L.tno('Ich erinnere mich an den Tag, an dem du geboren wurdest.', ['Jeg husker dagen da du ble født.', 'Jeg husker dagen du ble født.'], 'B1-relativ-der-da')
L.tno('Der Besitzer des Hundes muss zahlen.', ['Eieren av hunden må betale.'], 'B1-relativ-der-da')
L.tde('Året da jeg kom til Norge, var det rekordmye snø.', ['In dem Jahr, als ich nach Norwegen kam, gab es Rekordschnee.', 'In dem Jahr, in dem ich nach Norwegen kam, gab es Rekordschnee.'], 'B1-relativ-der-da')
L.word_in('Autor', 'forfatter', None, 'B1-relativ-der-da')
L.word_in('Vortrag', 'foredrag', None, 'B1-relativ-der-da')
L.word_in('besitzen', 'eie', None, 'B1-relativ-der-da')
L.listen('Was passierte im Café?', 'Jeg husker dagen da jeg sølte kaffe på jakka di.', ['Er schüttete Kaffee auf ihre Jacke.', 'Sie verlor ihre Jacke.', 'Er bezahlte nicht.'], 'Er schüttete Kaffee auf ihre Jacke.')
L.listen('Wie lange ist das her?', 'Tenk at det er tjue år siden.', ['Zwanzig Jahre', 'Zwölf Jahre', 'Zwei Jahre'], 'Zwanzig Jahre')
L.dict('Det er kafeen der vi møttes første gang.', 'Das ist das Café, in dem wir uns zum ersten Mal trafen.')
L.dict('Jeg husker godt dagen da hun ble født.', 'Ich erinnere mich gut an den Tag, an dem sie geboren wurde.')
L.open('Beschreibe einen Ort, der dir wichtig ist, und einen besonderen Tag dort (5–7 Sätze). Benutze «der/hvor», «da» und mindestens einen Relativsatz mit «som».',
       ['stedet der', 'dagen da', 'som', 'øyeblikket da'],
       'Det finnes en liten strand på Sørlandet der vi har feriert hver sommer i ti år. Det er stedet hvor barna lærte å svømme. Jeg husker spesielt dagen da sønnen min svømte alene for første gang. Det var et øyeblikk da jeg var veldig stolt. Hytta som vi leier, ligger rett ved vannet.',
       ['der/hvor, da, som korrekt.', 'Keine doppelte Präposition.'])
L.speak('Det er kafeen der vi møttes, og jeg husker dagen da det skjedde.', 'Das ist das Café, in dem wir uns trafen, und ich erinnere mich an den Tag, an dem es passierte.')
L.save()

# ---------------- L03 det som, alt som, noe som ----------------
L = Lesson('B1-M08-L03', 'Alt som skjedde: det som, noe som, hva',
           ['«det som», «alt som», «noe som» richtig verwenden', 'Mit «noe som» einen ganzen Satz kommentieren', '«hva» und «det som» unterscheiden'], 'B1-M08-L02')
L.rule('B1-det-som', 'det som / alt som / noe som / hva',
       ['det som = das, was: Det som skjedde, var trist. Jeg forstår ikke det (som) du sier.',
        'alt (som) = alles, was: Alt (som) hun sa, var sant.',
        'noe som = was (bezieht sich auf den ganzen vorigen Satz): Han kom for sent, noe som irriterte sjefen. (…, was den Chef ärgerte.)',
        'hva = was – nur in (indirekten) Fragen: Jeg vet ikke hva han vil. (Ich weiß nicht, was er will.) Aber Relativ: Jeg skjønner det (som) han sier. NICHT: Jeg skjønner hva han sier (gesprochen möglich, schriftlich vermeiden).',
        'det eneste (som) = das Einzige, was; det beste (som) = das Beste, was.'],
       table=(['Deutsch', 'Norwegisch'], [['das, was passierte', 'det som skjedde'], ['alles, was sie sagte', 'alt (som) hun sa'], ['…, was mich freut', '…, noe som gleder meg'], ['das Einzige, was ich will', 'det eneste jeg vil'], ['Ich weiß nicht, was er will.', 'Jeg vet ikke hva han vil.']]),
       ex=[('Det som overrasket meg mest, var vennligheten.', 'Was mich am meisten überraschte, war die Freundlichkeit.'), ('Toget var i rute, noe som er sjeldent.', 'Der Zug war pünktlich, was selten ist.'), ('Alt du trenger, finner du i skapet.', 'Alles, was du brauchst, findest du im Schrank.')],
       mistakes=[('Hva som skjedde, var trist.', 'Det som skjedde, var trist.', 'Relativ: det som.'), ('Han kom sent, som irriterte meg.', 'Han kom sent, noe som irriterte meg.', 'Bezug auf ganzen Satz: noe som.'), ('Jeg vet ikke det han vil.', 'Jeg vet ikke hva han vil.', 'Indirekte Frage: hva.')])
L.phrase('det som', 'das, was', 'Det som er viktig, er helsa.', 'Was wichtig ist, ist die Gesundheit.')
L.phrase('noe som', 'was (bezogen auf den ganzen Satz)', 'Det regnet, noe som var bra for hagen.', 'Es regnete, was gut für den Garten war.')
L.phrase('det eneste', 'das Einzige', 'Det eneste jeg vil, er å sove.', 'Das Einzige, was ich will, ist schlafen.')
L.verb('overraske', 'überraschen', 'overrasker', 'overrasket', 'har overrasket', 'Det overrasket meg.', 'Das hat mich überrascht.')
L.verb('irritere', 'ärgern, irritieren', 'irriterer', 'irriterte', 'har irritert', 'Bråket irriterer naboene.', 'Der Lärm ärgert die Nachbarn.')
L.verb('glede', 'freuen', 'gleder', 'gledet', 'har gledet', 'Det gleder meg å høre.', 'Es freut mich, das zu hören.')
L.noun('vennlighet', 'm', 'Freundlichkeit', 'vennligheten', 'vennligheter', 'vennlighetene', 'Vennligheten overrasket meg.', 'Die Freundlichkeit überraschte mich.')
L.adj('sjelden', 'selten', 'sjeldent', 'sjeldne', 'Det er sjeldent at toget er i rute.', 'Es ist selten, dass der Zug pünktlich ist.')
L.adj('sann', 'wahr', 'sant', 'sanne', 'Alt hun sa, var sant.', 'Alles, was sie sagte, war wahr.')
L.examples([('Det jeg liker best med Norge, er naturen.', 'Was mir an Norwegen am besten gefällt, ist die Natur.'), ('Han fikk jobben, noe som gledet hele familien.', 'Er bekam die Stelle, was die ganze Familie freute.'),
            ('Gjør alt du kan!', 'Tu alles, was du kannst!'), ('Jeg forstår ikke hva du mener.', 'Ich verstehe nicht, was du meinst.'), ('Det eneste vi trenger nå, er litt flaks.', 'Das Einzige, was wir jetzt brauchen, ist ein bisschen Glück.')])
L.reading('Mitt første år i Norge', [('Det som overrasket meg mest i Norge, var hvor stille det er på bussen.', 'Was mich in Norwegen am meisten überraschte, war, wie still es im Bus ist.'),
                                     ('Ingen snakker med fremmede, noe som først virket kaldt på meg.', 'Niemand spricht mit Fremden, was auf mich zuerst kalt wirkte.'),
                                     ('Men alt jeg hadde hørt om norsk uvennlighet, viste seg å være feil.', 'Aber alles, was ich über norwegische Unfreundlichkeit gehört hatte, stellte sich als falsch heraus.'),
                                     ('Når man først blir kjent med nordmenn, er de veldig lojale venner.', 'Wenn man Norweger erst einmal kennenlernt, sind sie sehr treue Freunde.'),
                                     ('Det eneste jeg fortsatt ikke har vent meg til, er prisene på øl!', 'Das Einzige, woran ich mich immer noch nicht gewöhnt habe, sind die Bierpreise!')],
          [('Was überraschte die Person am meisten?', ['Wie still es im Bus ist', 'Das Wetter', 'Das Essen'], 'Wie still es im Bus ist'),
           ('Wie wirkte das zuerst?', ['Kalt', 'Lustig', 'Normal'], 'Kalt'),
           ('Woran hat sie sich nicht gewöhnt?', ['An die Bierpreise', 'An die Dunkelheit', 'An die Sprache'], 'An die Bierpreise')])
L.cw('Det ___ skjedde, var trist.', 'Was passiert ist, war traurig.', ['som', 'hva', 'noe'], 'som', 'B1-det-som')
L.cw('Han kom for sent, ___ som irriterte sjefen.', 'Er kam zu spät, was den Chef ärgerte.', ['noe', 'det', 'hva'], 'noe', 'B1-det-som')
L.cw('Jeg vet ikke ___ han vil.', 'Ich weiß nicht, was er will.', ['hva', 'det som', 'noe som'], 'hva', 'B1-det-som')
L.cw('___ du trenger, finner du i skapet.', 'Alles, was du brauchst, findest du im Schrank.', ['Alt', 'Hva', 'Noe'], 'Alt', 'B1-det-som')
L.cw('Det ___ jeg vil, er å sove.', 'Das Einzige, was ich will, ist schlafen.', ['eneste', 'ene', 'enkelt'], 'eneste', 'B1-det-som')
L.cw('Toget var i rute, noe som er ___.', 'Der Zug war pünktlich, was selten ist.', ['sjeldent', 'sjelden', 'sjeldne'], 'sjeldent', 'B1-det-som')
L.fix('Hva som skjedde i går, var rart.', 'Det som skjedde i går, var rart.', 'word', 'Relativ: det som.', 'B1-det-som')
L.fix('Hun bestod eksamen, som gledet foreldrene.', 'Hun bestod eksamen, noe som gledet foreldrene.', 'missing', 'Bezug auf den ganzen Satz: noe som.', 'B1-det-som')
L.fix('Jeg forstår ikke det du mener? (Frage)', 'Jeg forstår ikke hva du mener.', 'word', 'Indirekte Frage: hva.', 'B1-det-som')
L.mq('Bussen var gratis. Det var fint.', ['Bussen var gratis, noe som var fint.'], 'Verbinde mit «noe som».', 'noe som', 'B1-det-som')
L.tno('Was mich überraschte, war die Freundlichkeit.', ['Det som overrasket meg, var vennligheten.'], 'B1-det-som')
L.tno('Alles, was sie sagte, war wahr.', ['Alt hun sa, var sant.', 'Alt som hun sa, var sant.'], 'B1-det-som')
L.tno('Es regnete, was gut für den Garten war.', ['Det regnet, noe som var bra for hagen.', 'Det regnet, noe som var godt for hagen.'], 'B1-det-som')
L.tde('Det eneste vi trenger nå, er litt flaks.', ['Das Einzige, was wir jetzt brauchen, ist ein bisschen Glück.'], 'B1-det-som')
L.word_in('überraschen', 'overraske', None, 'B1-det-som')
L.word_in('selten', 'sjelden', None, 'B1-det-som')
L.word_in('Freundlichkeit', 'vennlighet', None, 'B1-det-som')
L.listen('Was stellte sich als falsch heraus?', 'Men alt jeg hadde hørt om norsk uvennlighet, viste seg å være feil.', ['Was sie über norwegische Unfreundlichkeit gehört hatte', 'Was sie über das Wetter gelesen hatte', 'Die Busfahrpläne'], 'Was sie über norwegische Unfreundlichkeit gehört hatte')
L.listen('Wie sind Norweger als Freunde?', 'Når man først blir kjent med nordmenn, er de veldig lojale venner.', ['Sehr treu', 'Oberflächlich', 'Kompliziert'], 'Sehr treu')
L.dict('Det som overrasket meg mest, var vennligheten.', 'Was mich am meisten überraschte, war die Freundlichkeit.')
L.dict('Han fikk jobben, noe som gledet hele familien.', 'Er bekam die Stelle, was die ganze Familie freute.')
L.essay('«Det som overrasket meg mest …» – Schreibe über Überraschungen in einem neuen Land, einer neuen Stadt oder einem neuen Job (80–100 Wörter). Benutze «det som», «alt (som)», «noe som» und «det eneste».',
        ['det som overrasket meg', 'noe som', 'alt jeg', 'det eneste', 'hva'],
        'Det som overrasket meg mest da jeg begynte i ny jobb, var hvor flat strukturen er. Alle sier «du» til sjefen, noe som var uvant for meg. Alt jeg hadde lært om hierarki i Tyskland, gjaldt ikke her. Møtene starter presis, men slutter også presis, noe som jeg setter stor pris på. Det eneste jeg fortsatt ikke forstår, er hva folk snakker om i lunsjen når de bruker dialekt.',
        ['det som / noe som / alt richtig.', 'hva nur in indirekten Fragen.'], minWords=80)
L.speak('Det som overrasket meg mest, var hvor stille det er på bussen.', 'Was mich am meisten überraschte, war, wie still es im Bus ist.')
L.save()
