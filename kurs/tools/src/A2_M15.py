import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Ort und Richtung ----------------
L = Lesson('A2-M15-L01', 'Hjemme oder hjem? Ort und Richtung',
           ['Ortsadverbien (wo?) und Richtungsadverbien (wohin?) unterscheiden', 'Paare wie inne/inn, ute/ut, oppe/opp sicher benutzen', 'til und fra mit Orten kombinieren'], 'A2-M14-L03')
L.rule('A2-sted-retning', 'Wo? – Wohin?',
       ['Das Norwegische unterscheidet streng zwischen Ort (wo?) und Richtung (wohin?) – wie im Deutschen «drinnen/hinein», «zu Hause/nach Hause».',
        'Ort (Ruhe, mit «være», «bo», «sitte» …): hjemme, inne, ute, oppe, nede, borte, her, der.',
        'Richtung (Bewegung, mit «gå», «komme», «reise» …): hjem, inn, ut, opp, ned, bort, hit, dit.',
        'Merkhilfe: Die Ortsform ist meist länger (-e am Ende): hjemme – hjem, inne – inn, ute – ut, oppe – opp, nede – ned, borte – bort.',
        'Frage: Hvor er du? (wo) – Hvor skal du? / Hvor går du? (wohin). Hvor kommer du fra? (woher).'],
       table=(['Ort (wo?)', 'Richtung (wohin?)', 'Deutsch'], [['hjemme', 'hjem', 'zu Hause / nach Hause'], ['inne', 'inn', 'drinnen / hinein'], ['ute', 'ut', 'draußen / hinaus'], ['oppe', 'opp', 'oben / hinauf'],
                                                          ['nede', 'ned', 'unten / hinunter'], ['borte', 'bort', 'weg, drüben / weg, hinüber'], ['her / der', 'hit / dit', 'hier, dort / hierher, dorthin']]),
       ex=[('Barna er ute og leker.', 'Die Kinder sind draußen und spielen.'), ('Kom inn, det er kaldt!', 'Komm herein, es ist kalt!'), ('Jeg går hjem nå. – Er du hjemme i kveld?', 'Ich gehe jetzt nach Hause. – Bist du heute Abend zu Hause?')],
       mistakes=[('Jeg er hjem.', 'Jeg er hjemme.', 'Ort → hjemme.'), ('Vi går hjemme.', 'Vi går hjem.', 'Richtung → hjem.'), ('Kom her!', 'Kom hit!', 'Richtung → hit.'), ('Han er ut.', 'Han er ute.', 'Ort → ute.')])
for w, tr, ex, extr in [('hjemme', 'zu Hause', 'Er du hjemme?', 'Bist du zu Hause?'), ('hjem', 'nach Hause', 'Når kommer du hjem?', 'Wann kommst du nach Hause?'), ('inne', 'drinnen', 'Det er varmt inne.', 'Drinnen ist es warm.'),
                        ('inn', 'hinein, herein', 'Kom inn!', 'Komm herein!'), ('ute', 'draußen', 'Barna er ute.', 'Die Kinder sind draußen.'), ('ut', 'hinaus, heraus', 'Vi går ut i kveld.', 'Wir gehen heute Abend aus.'),
                        ('oppe', 'oben', 'Soverommet er oppe.', 'Das Schlafzimmer ist oben.'), ('opp', 'hinauf', 'Hun gikk opp trappa.', 'Sie ging die Treppe hinauf.'), ('nede', 'unten', 'Vi venter nede.', 'Wir warten unten.'),
                        ('ned', 'hinunter', 'Kom ned!', 'Komm herunter!'), ('borte', 'weg; drüben', 'Nøklene er borte!', 'Die Schlüssel sind weg!'), ('bort', 'weg (Richtung)', 'Gå bort!', 'Geh weg!')]:
    L.word(w, tr, 'adverb', ex, extr)
L.noun('trapp', 'f', 'Treppe', 'trappa', 'trapper', 'trappene', 'Han løp ned trappa.', 'Er rannte die Treppe hinunter.')
L.examples([('Er mamma hjemme? – Nei, hun er ute med hunden.', 'Ist Mama zu Hause? – Nein, sie ist draußen mit dem Hund.'), ('Kom inn og sett deg!', 'Komm herein und setz dich!'),
            ('Vi bor oppe i fjerde etasje.', 'Wir wohnen oben im vierten Stock.'), ('Kan du komme hit et øyeblikk?', 'Kannst du kurz herkommen?'), ('Jeg har vært borte i to uker.', 'Ich war zwei Wochen weg.')])
L.dialog('Hvor er du?', 'Ein Vater ruft seine Tochter an.', ('Pappa', 'Ida'), [
    ('A', 'Hei, hvor er du? Er du hjemme?', 'Hallo, wo bist du? Bist du zu Hause?'),
    ('B', 'Nei, jeg er ute med Sara. Vi er nede ved sjøen.', 'Nein, ich bin draußen mit Sara. Wir sind unten am Meer.'),
    ('A', 'Når kommer du hjem? Middagen er snart klar.', 'Wann kommst du nach Hause? Das Abendessen ist bald fertig.'),
    ('B', 'Om tjue minutter. Kan Sara bli med hit?', 'In zwanzig Minuten. Darf Sara mit herkommen?'),
    ('A', 'Selvfølgelig. Når dere kommer inn, må dere ta av skoene.', 'Natürlich. Wenn ihr hereinkommt, müsst ihr die Schuhe ausziehen.'),
    ('B', 'Ja ja. Vi går opp nå.', 'Ja ja. Wir gehen jetzt hoch.')])
L.cw('Er du ___ i kveld?', 'Bist du heute Abend zu Hause?', ['hjemme', 'hjem'], 'hjemme', 'A2-sted-retning')
L.cw('Når kommer du ___?', 'Wann kommst du nach Hause?', ['hjem', 'hjemme'], 'hjem', 'A2-sted-retning')
L.cw('Kom ___, det er kaldt!', 'Komm herein, es ist kalt!', ['inn', 'inne'], 'inn', 'A2-sted-retning')
L.cw('Barna leker ___.', 'Die Kinder spielen draußen.', ['ute', 'ut'], 'ute', 'A2-sted-retning')
L.cw('Kan du komme ___?', 'Kannst du herkommen?', ['hit', 'her'], 'hit', 'A2-sted-retning')
L.cw('Soverommet er ___ i andre etasje.', 'Das Schlafzimmer ist oben im ersten Stock.', ['oppe', 'opp'], 'oppe', 'A2-sted-retning')
L.cw('Vi går ___ til stranda.', 'Wir gehen hinunter zum Strand.', ['ned', 'nede'], 'ned', 'A2-sted-retning')
L.cw('Nøklene mine er ___!', 'Meine Schlüssel sind weg!', ['borte', 'bort'], 'borte', 'A2-sted-retning')
L.fix('Jeg er hjem nå.', 'Jeg er hjemme nå.', 'word', 'Ort → hjemme.', 'A2-sted-retning')
L.fix('Vi skal gå ute i kveld.', 'Vi skal gå ut i kveld.', 'word', 'Richtung → ut.', 'A2-sted-retning')
L.fix('Kom her!', 'Kom hit!', 'word', 'Richtung → hit.', 'A2-sted-retning')
L.tno('Die Kinder sind draußen.', 'Barna er ute.', 'A2-sted-retning')
L.tno('Ich gehe jetzt nach Hause.', ['Jeg går hjem nå.', 'Nå går jeg hjem.'], 'A2-sted-retning', [('hjemme', 'word', 'Richtung → hjem.')])
L.tno('Komm herunter!', 'Kom ned!', 'A2-sted-retning')
L.tno('Wir wohnen oben im vierten Stock.', 'Vi bor oppe i fjerde etasje.', 'A2-sted-retning')
L.tde('Jeg har vært borte i to uker.', 'Ich war zwei Wochen weg.', 'A2-sted-retning')
L.listen('Wo ist Ida?', 'Nei, jeg er ute med Sara. Vi er nede ved sjøen.', ['Unten am Meer', 'Zu Hause', 'Oben bei Sara'], 'Unten am Meer')
L.listen('Was müssen die Mädchen drinnen tun?', 'Når dere kommer inn, må dere ta av skoene.', ['Die Schuhe ausziehen', 'Die Hände waschen', 'Leise sein'], 'Die Schuhe ausziehen')
L.dict('Er mamma hjemme? – Nei, hun er ute med hunden.', 'Ist Mama zu Hause? – Nein, sie ist draußen mit dem Hund.')
L.dict('Kan du komme hit et øyeblikk?', 'Kannst du kurz herkommen?')
L.describe('Beschreibe, was in deinem Haus oder deiner Straße gerade passiert: Wer ist wo, wer geht wohin? (5 Sätze, mindestens 3 Paare: hjemme/hjem, ute/ut, oppe/opp …)',
           ['hjemme', 'hjem', 'ute', 'ut', 'oppe', 'ned', 'inn'],
           'Mannen min er hjemme og lager mat. Barna er ute i hagen. Naboen går ut med hunden. Katten sitter oppe på taket. Snart kommer alle inn og spiser.',
           ['Ort bei Ruhe, Richtung bei Bewegung.'])
L.speak('Jeg er ute nå, men jeg kommer hjem om tjue minutter.', 'Ich bin gerade draußen, aber ich komme in zwanzig Minuten nach Hause.')
L.save()

# ---------------- L02 Zeitpräpositionen ----------------
L = Lesson('A2-M15-L02', 'Zeitpräpositionen: i, på, om, for … siden',
           ['Zeitpräpositionen für Vergangenheit, Gegenwart und Zukunft richtig wählen', 'i, på, om, til, fra … til, i løpet av, innen benutzen', 'Typische Fehler mit «in» und «vor» vermeiden'], 'A2-M15-L01')
L.rule('A2-tidsprep2', 'Zeitangaben im Überblick',
       ['Jahre, Monate, Jahreszeiten, Feste: i 2020, i mai, i sommer (dieser Sommer), om sommeren (immer im Sommer), i jula / i påsken.',
        'Wochentage: på mandag (dieser Montag), på mandager / om mandagen (montags immer), i helga (am/dieses Wochenende).',
        'Dauer: i to timer (zwei Stunden lang). Zukunft «in»: om to timer. Vergangenheit «vor»: for to timer siden.',
        'i løpet av = im Laufe von, innerhalb: i løpet av dagen. innen = bis spätestens: innen fredag. fra … til = von … bis: fra ni til fire.',
        'i går, i dag, i morgen, i kveld, i natt, i morges (heute früh, vergangen), i ettermiddag.'],
       table=(['Deutsch', 'Norwegisch'], [['in zwei Wochen', 'om to uker'], ['vor zwei Wochen', 'for to uker siden'], ['zwei Wochen lang', 'i to uker'], ['innerhalb einer Woche', 'i løpet av en uke'],
                                         ['bis spätestens Freitag', 'innen fredag'], ['montags', 'på mandager / om mandagen'], ['im Sommer (immer)', 'om sommeren'], ['im Mai', 'i mai']]),
       ex=[('Vi flyttet hit for tre år siden.', 'Wir sind vor drei Jahren hierher gezogen.'), ('Søknaden må sendes innen fredag.', 'Die Bewerbung muss bis Freitag abgeschickt werden.'), ('Jeg jobber fra ni til fire.', 'Ich arbeite von neun bis vier.')],
       mistakes=[('i to uker (= in zwei Wochen)', 'om to uker', 'Zukunft «in» = om.'), ('før to år', 'for to år siden', '«vor» (zeitlich) = for … siden.'), ('på mai', 'i mai', 'Monate: i.')])
L.word('i løpet av', 'im Laufe von, innerhalb', 'preposition', 'Jeg ringer i løpet av dagen.', 'Ich rufe im Laufe des Tages an.')
L.word('innen', 'bis (spätestens)', 'preposition', 'Svar innen mandag.', 'Antworte bis Montag.')
L.word('i morges', 'heute früh (vergangen)', 'adverb', 'I morges regnet det.', 'Heute früh hat es geregnet.')
L.word('i ettermiddag', 'heute Nachmittag', 'adverb', 'Jeg er ledig i ettermiddag.', 'Ich habe heute Nachmittag frei.')
L.word('om mandagen', 'montags', 'adverb', 'Om mandagen har jeg norskkurs.', 'Montags habe ich Norwegischkurs.')
L.word('fra … til', 'von … bis', 'preposition', 'Butikken er åpen fra ti til seks.', 'Der Laden ist von zehn bis sechs geöffnet.')
L.noun('time', 'm', 'Stunde; Termin', 'timen', 'timer', 'timene', 'Jeg har time hos legen.', 'Ich habe einen Termin beim Arzt.')
L.noun('kvarter', 'n', 'Viertelstunde', 'kvarteret', 'kvarter', 'kvarterene', 'Vi ses om et kvarter.', 'Wir sehen uns in einer Viertelstunde.')
L.examples([('Jeg kommer om et kvarter.', 'Ich komme in einer Viertelstunde.'), ('Hun ringte for en time siden.', 'Sie hat vor einer Stunde angerufen.'), ('Vi var i Spania i tre uker.', 'Wir waren drei Wochen in Spanien.'),
            ('Pakken kommer i løpet av uka.', 'Das Paket kommt im Laufe der Woche.'), ('Om vinteren er det mørkt om ettermiddagen.', 'Im Winter ist es nachmittags dunkel.')])
L.dialog('Timebestilling', 'Ein Patient ruft beim Arzt an.', ('Pasient', 'Sekretær'), [
    ('A', 'Hei, jeg vil gjerne bestille time hos doktor Lie.', 'Hallo, ich möchte gern einen Termin bei Doktor Lie.'),
    ('B', 'Hun er dessverre borte i to uker. Kan du vente til etter ferien?', 'Sie ist leider zwei Wochen weg. Kannst du bis nach dem Urlaub warten?'),
    ('A', 'Nei, helst ikke. Jeg har hatt vondt i halsen i en uke.', 'Nein, lieber nicht. Ich habe seit einer Woche Halsschmerzen.'),
    ('B', 'Da kan du få time hos doktor Berg i morgen, fra halv ni til ni.', 'Dann kannst du morgen einen Termin bei Doktor Berg bekommen, von halb neun bis neun.'),
    ('A', 'Flott. Må jeg sende noe på forhånd?', 'Toll. Muss ich vorher etwas schicken?'),
    ('B', 'Ja, fyll ut skjemaet på nett innen i kveld.', 'Ja, füll das Formular bis heute Abend online aus.')])
L.prep('Jeg kommer ___ ti minutter.', 'Ich komme in zehn Minuten.', ['om', 'i', 'for'], 'om', 'A2-tidsprep2')
L.prep('Hun ringte ___ en time siden.', 'Sie hat vor einer Stunde angerufen.', ['for', 'om', 'før'], 'for', 'A2-tidsprep2')
L.prep('Vi var i Spania ___ tre uker.', 'Wir waren drei Wochen in Spanien.', ['i', 'om', 'på'], 'i', 'A2-tidsprep2')
L.prep('Svar ___ fredag, er du snill.', 'Antworte bitte bis Freitag.', ['innen', 'om', 'i'], 'innen', 'A2-tidsprep2')
L.prep('Vi har norskkurs ___ tirsdager.', 'Wir haben dienstags Norwegischkurs.', ['på', 'i', 'om'], 'på', 'A2-tidsprep2')
L.prep('Bursdagen min er ___ mai.', 'Mein Geburtstag ist im Mai.', ['i', 'på', 'om'], 'i', 'A2-tidsprep2')
L.prep('Pakken kommer i løpet ___ uka.', 'Das Paket kommt im Laufe der Woche.', ['av', 'på', 'i'], 'av', 'A2-tidsprep2')
L.prep('___ sommeren bader vi i sjøen.', 'Im Sommer (immer) baden wir im Meer.', ['Om', 'I', 'På'], 'Om', 'A2-tidsprep2')
L.fix('Vi flyttet hit før tre år.', 'Vi flyttet hit for tre år siden.', 'preposition', '«vor drei Jahren» = for tre år siden.', 'A2-tidsprep2')
L.fix('Jeg er ferdig i en time (= in einer Stunde).', 'Jeg er ferdig om en time.', 'preposition', 'Zukunft «in» = om.', 'A2-tidsprep2')
L.tno('Ich komme in einer Viertelstunde.', 'Jeg kommer om et kvarter.', 'A2-tidsprep2')
L.tno('Wir sind vor drei Jahren hierher gezogen.', 'Vi flyttet hit for tre år siden.', 'A2-tidsprep2', [('før', 'preposition', '«vor … Jahren» = for … siden.')])
L.tno('Ich arbeite von neun bis vier.', ['Jeg jobber fra ni til fire.', 'Jeg arbeider fra ni til fire.'], 'A2-tidsprep2')
L.tno('Die Bewerbung muss bis Freitag abgeschickt werden.', ['Søknaden må sendes innen fredag.', 'Søknaden må sendes inn innen fredag.'], 'A2-tidsprep2')
L.tde('Om vinteren er det mørkt om ettermiddagen.', 'Im Winter ist es nachmittags dunkel.', 'A2-tidsprep2')
L.listen('Wie lange ist Doktor Lie weg?', 'Hun er dessverre borte i to uker.', ['Zwei Wochen', 'Eine Woche', 'Bis morgen'], 'Zwei Wochen')
L.listen('Bis wann muss das Formular ausgefüllt sein?', 'Ja, fyll ut skjemaet på nett innen i kveld.', ['Bis heute Abend', 'Bis morgen', 'In einer Woche'], 'Bis heute Abend')
L.dict('Hun ringte for en time siden.', 'Sie hat vor einer Stunde angerufen.')
L.dict('Pakken kommer i løpet av uka.', 'Das Paket kommt im Laufe der Woche.')
L.open('Beschreibe deine Woche: feste Termine (på mandager …), was du vor kurzem gemacht hast (for … siden) und was du bald machst (om …). 5 Sätze.',
       ['på mandager', 'om morgenen', 'for … siden', 'om … dager', 'fra … til', 'innen'],
       'På mandager og onsdager har jeg norskkurs fra fem til sju. Om morgenen trener jeg. For to dager siden var jeg hos tannlegen. Om tre dager reiser jeg til Bergen. Jeg må levere oppgaven innen fredag.',
       ['om = in (Zukunft), for … siden = vor.', 'i/på/om richtig.'])
L.speak('Jeg kommer om et kvarter, og jeg har vært her i to år.', 'Ich komme in einer Viertelstunde, und ich bin seit zwei Jahren hier.')
L.save()

# ---------------- L03 Verben mit Präposition ----------------
L = Lesson('A2-M15-L03', 'Verben mit festen Präpositionen',
           ['Häufige Verben mit fester Präposition lernen', 'Unterschiede zum Deutschen erkennen (vente på = warten auf)', 'Fragen mit Präposition am Ende bilden'], 'A2-M15-L02')
L.rule('A2-verb-prep', 'Verb + Präposition',
       ['Viele Verben haben eine feste Präposition – oft eine andere als im Deutschen. Man lernt sie am besten zusammen.',
        'tenke på (denken an), vente på (warten auf), høre på (zuhören), se på (anschauen), passe på (aufpassen auf), tro på (glauben an), lete etter (suchen), spørre om (fragen nach), snakke om (sprechen über), drømme om (träumen von), være glad i (gernhaben), være redd for (Angst haben vor), være interessert i (interessiert sein an), være fornøyd med (zufrieden sein mit).',
        'In Fragen und Relativsätzen steht die Präposition am Ende: Hva tenker du på? (Woran denkst du?) Hvem venter du på? Det er filmen jeg snakket om.'],
       table=(['Norwegisch', 'Deutsch'], [['tenke på', 'denken an'], ['vente på', 'warten auf'], ['lete etter', 'suchen'], ['være glad i', 'gernhaben'], ['være redd for', 'Angst haben vor'], ['være fornøyd med', 'zufrieden sein mit'], ['drømme om', 'träumen von']]),
       ex=[('Jeg venter på bussen.', 'Ich warte auf den Bus.'), ('Hva leter du etter?', 'Was suchst du?'), ('Hun er glad i barna sine.', 'Sie hat ihre Kinder gern.')],
       mistakes=[('Jeg venter for bussen.', 'Jeg venter på bussen.', 'vente PÅ.'), ('Jeg tenker om deg.', 'Jeg tenker på deg.', 'tenke PÅ.'), ('På hva tenker du?', 'Hva tenker du på?', 'Präposition ans Ende.')])
for w, tr, ex, extr in [('tenke på', 'denken an', 'Jeg tenker ofte på deg.', 'Ich denke oft an dich.'), ('vente på', 'warten auf', 'Vi venter på toget.', 'Wir warten auf den Zug.'),
                        ('lete etter', 'suchen', 'Jeg leter etter nøklene.', 'Ich suche die Schlüssel.'), ('tro på', 'glauben an', 'Tror du på spøkelser?', 'Glaubst du an Gespenster?'),
                        ('drømme om', 'träumen von', 'Jeg drømmer om et hus ved sjøen.', 'Ich träume von einem Haus am Meer.'), ('spørre om', 'fragen nach', 'Han spurte om veien.', 'Er fragte nach dem Weg.')]:
    L.phrase(w, tr, ex, extr)
for w, tr, ex, extr in [('være glad i', 'gernhaben, lieben', 'Jeg er glad i deg.', 'Ich hab dich lieb.'), ('være redd for', 'Angst haben vor', 'Hun er redd for hunder.', 'Sie hat Angst vor Hunden.'),
                        ('være interessert i', 'interessiert sein an', 'Er du interessert i jobben?', 'Bist du an der Stelle interessiert?'), ('være fornøyd med', 'zufrieden sein mit', 'Jeg er fornøyd med resultatet.', 'Ich bin mit dem Ergebnis zufrieden.')]:
    L.phrase(w, tr, ex, extr)
L.noun('spøkelse', 'n', 'Gespenst', 'spøkelset', 'spøkelser', 'spøkelsene', 'Det finnes ingen spøkelser.', 'Es gibt keine Gespenster.')
L.noun('resultat', 'n', 'Ergebnis', 'resultatet', 'resultater', 'resultatene', 'Er du fornøyd med resultatet?', 'Bist du mit dem Ergebnis zufrieden?')
L.examples([('Hva tenker du på?', 'Woran denkst du?'), ('Vi har ventet på deg i en halvtime!', 'Wir warten seit einer halben Stunde auf dich!'), ('Hun er redd for å fly.', 'Sie hat Flugangst.'),
            ('Jeg er veldig fornøyd med den nye leiligheten.', 'Ich bin sehr zufrieden mit der neuen Wohnung.'), ('Hvem snakker dere om?', 'Über wen redet ihr?')])
L.dialog('Etter jobbintervjuet', 'Eine Freundin fragt nach dem Vorstellungsgespräch.', ('Kari', 'Lena'), [
    ('A', 'Hvordan gikk intervjuet? Hva spurte de om?', 'Wie lief das Gespräch? Wonach haben sie gefragt?'),
    ('B', 'De spurte om erfaringen min og hva jeg er interessert i.', 'Sie haben nach meiner Erfahrung gefragt und wofür ich mich interessiere.'),
    ('A', 'Er du fornøyd med svarene dine?', 'Bist du mit deinen Antworten zufrieden?'),
    ('B', 'Ganske. Men jeg var redd for norsktesten.', 'Ziemlich. Aber ich hatte Angst vor dem Norwegischtest.'),
    ('A', 'Når får du svar?', 'Wann bekommst du eine Antwort?'),
    ('B', 'I løpet av uka. Nå venter jeg bare på telefonen.', 'Im Laufe der Woche. Jetzt warte ich nur auf den Anruf.')])
L.prep('Jeg venter ___ bussen.', 'Ich warte auf den Bus.', ['på', 'for', 'til'], 'på', 'A2-verb-prep')
L.prep('Jeg tenker ofte ___ deg.', 'Ich denke oft an dich.', ['på', 'om', 'til'], 'på', 'A2-verb-prep')
L.prep('Hun leter ___ brillene sine.', 'Sie sucht ihre Brille.', ['etter', 'på', 'for'], 'etter', 'A2-verb-prep')
L.prep('Er du redd ___ edderkopper?', 'Hast du Angst vor Spinnen?', ['for', 'av', 'på'], 'for', 'A2-verb-prep')
L.prep('Jeg er glad ___ deg.', 'Ich hab dich lieb.', ['i', 'på', 'for'], 'i', 'A2-verb-prep')
L.prep('Vi er fornøyd ___ hotellet.', 'Wir sind mit dem Hotel zufrieden.', ['med', 'over', 'av'], 'med', 'A2-verb-prep')
L.prep('Hun drømmer ___ å bli lege.', 'Sie träumt davon, Ärztin zu werden.', ['om', 'på', 'av'], 'om', 'A2-verb-prep')
L.prep('Er du interessert ___ kunst?', 'Interessierst du dich für Kunst?', ['i', 'for', 'på'], 'i', 'A2-verb-prep')
L.mq('Jeg venter på Ola.', 'Hvem venter du på?', 'Frage nach der Person', rule='A2-verb-prep')
L.mq('Jeg tenker på ferien.', 'Hva tenker du på?', 'Frage nach der Sache', rule='A2-verb-prep')
L.mq('Hun leter etter nøklene.', 'Hva leter hun etter?', 'Frage nach der Sache', rule='A2-verb-prep')
L.fix('På hvem venter du?', 'Hvem venter du på?', 'order', 'Präposition ans Ende.', 'A2-verb-prep')
L.fix('Jeg søker etter nøklene mine.', 'Jeg leter etter nøklene mine.', 'word', 'Etwas Verlorenes suchen = lete etter.', 'A2-verb-prep')
L.tno('Woran denkst du?', 'Hva tenker du på?', 'A2-verb-prep')
L.tno('Wir warten auf den Zug.', 'Vi venter på toget.', 'A2-verb-prep', [('for toget', 'preposition', 'vente PÅ.')])
L.tno('Sie hat Angst vor Hunden.', 'Hun er redd for hunder.', 'A2-verb-prep')
L.tno('Ich bin mit dem Ergebnis zufrieden.', 'Jeg er fornøyd med resultatet.', 'A2-verb-prep')
L.tde('Jeg drømmer om et hus ved sjøen.', 'Ich träume von einem Haus am Meer.', 'A2-verb-prep')
L.listen('Wonach wurde Lena gefragt?', 'De spurte om erfaringen min og hva jeg er interessert i.', ['Nach Erfahrung und Interessen', 'Nach dem Gehalt', 'Nach ihrer Familie'], 'Nach Erfahrung und Interessen')
L.listen('Wovor hatte Lena Angst?', 'Men jeg var redd for norsktesten.', ['Vor dem Norwegischtest', 'Vor dem Chef', 'Vor dem Gespräch'], 'Vor dem Norwegischtest')
L.dict('Vi har ventet på deg i en halvtime!', 'Wir warten seit einer halben Stunde auf dich!')
L.dict('Jeg er veldig fornøyd med den nye leiligheten.', 'Ich bin sehr zufrieden mit der neuen Wohnung.')
L.open('Schreibe 6 Sätze über dich mit: tenke på, drømme om, være redd for, være glad i, være interessert i, være fornøyd med.',
       ['tenke på', 'drømme om', 'være redd for', 'være glad i', 'være interessert i', 'være fornøyd med'],
       'Jeg tenker ofte på familien min i Polen. Jeg drømmer om å reise til Japan. Jeg er redd for høyder. Jeg er glad i katten min. Jeg er interessert i historie. Jeg er fornøyd med norskkurset.',
       ['Richtige Präposition.', 'Fragen: Präposition am Ende.'])
L.speak('Hva tenker du på? – Jeg venter bare på telefonen.', 'Woran denkst du? – Ich warte nur auf den Anruf.')
L.save()
