import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Lange Sätze entwirren ----------------
L = Lesson('B2-M17-L01', 'Lange setninger: den Kern finden',
           ['In langen, verschachtelten Sätzen Hauptsatz, Subjekt und Verb finden', 'Eingeschobene Nebensätze und Partizipialgruppen erkennen', 'Komplexe Sätze vereinfacht wiedergeben'], 'B2-M16-L03')
L.rule('B2-lange-setninger', 'Lange Sätze verstehen',
       ['Strategie: 1. Finde das finite Verb des Hauptsatzes (meist an zweiter Stelle). 2. Finde das Subjekt. 3. Klammere Nebensätze (som, at, fordi, selv om …) und Einschübe in Kommas aus. 4. Lies den Kern zuerst.',
        'Beispiel: «Rapporten, som ble lagt fram i går etter to års arbeid, viser at mange unge som bor i distriktene, ønsker å flytte.» – Kern: Rapporten viser at mange unge ønsker å flytte.',
        'Lange Subjekte: «Det at så mange unge flytter fra bygdene, er et problem.» – Subjekt = «Det at … bygdene», Verb = er.',
        'Einschübe mit Kommas können übersprungen werden: «Statsministeren, som var på besøk i Tromsø, lovet mer penger.»',
        'Beim Wiedergeben: lange Sätze in zwei oder drei kurze Sätze teilen.'],
       table=(['Schritt', 'Frage'], [['1', 'Wo ist das finite Verb?'], ['2', 'Wer/was ist das Subjekt?'], ['3', 'Welche Teile sind Nebensätze/Einschübe?'], ['4', 'Was ist der Kern?'], ['5', 'Wie kann ich ihn in kurzen Sätzen sagen?']]),
       ex=[('Kommunen, som har slitt med økonomien i mange år, må nå kutte i skolebudsjettet.', 'Die Gemeinde, die seit vielen Jahren mit den Finanzen kämpft, muss nun beim Schulbudget kürzen.'),
           ('Kern: Kommunen må kutte i skolebudsjettet.', 'Kern: Die Gemeinde muss beim Schulbudget kürzen.'),
           ('Det at strømmen ble så dyr, overrasket mange.', 'Dass der Strom so teuer wurde, überraschte viele.')],
       mistakes=[('Rapporten som ble lagt fram, viser … → Subjekt = «fram»', 'Subjekt = «Rapporten (som ble lagt fram)»', 'Nebensatz gehört zum Subjekt.'), ('Jedes Wort übersetzen', 'Erst den Kern finden', 'Strategie!')])
L.noun('kjerne', 'm', 'Kern', 'kjernen', 'kjerner', 'kjernene', 'Hva er kjernen i saken?', 'Was ist der Kern der Sache?')
L.noun('distrikt', 'n', 'ländliche Gegend, Bezirk', 'distriktet', 'distrikter', 'distriktene', 'Mange unge flytter fra distriktene.', 'Viele junge Leute ziehen aus den ländlichen Gegenden weg.')
L.noun('innskudd', 'n', 'Einschub; Einzahlung', 'innskuddet', 'innskudd', 'innskuddene', 'Setningen har et langt innskudd.', 'Der Satz hat einen langen Einschub.')
L.verb('slite med', 'kämpfen mit', 'sliter med', 'slet med', 'har slitt med', 'Mange sliter med høye priser.', 'Viele kämpfen mit hohen Preisen.')
L.verb('legge fram', 'vorlegen', 'legger fram', 'la fram', 'har lagt fram', 'Regjeringen la fram budsjettet.', 'Die Regierung legte den Haushalt vor.')
L.verb('forenkle', 'vereinfachen', 'forenkler', 'forenklet', 'har forenklet', 'Kan du forenkle setningen?', 'Kannst du den Satz vereinfachen?')
L.verb('overraske', 'überraschen', 'overrasker', 'overrasket', 'har overrasket', 'Resultatet overrasket alle.', 'Das Ergebnis überraschte alle.')
L.adj('innviklet', 'verwickelt, kompliziert', 'innviklet', 'innviklede', 'Teksten er veldig innviklet.', 'Der Text ist sehr kompliziert.')
L.adj('omstendelig', 'umständlich', 'omstendelig', 'omstendelige', 'Han skriver veldig omstendelig.', 'Er schreibt sehr umständlich.')
L.phrase('det at', 'die Tatsache, dass; dass', 'Det at han kom, gledet alle.', 'Dass er kam, freute alle.')
L.examples([('Forslaget, som ble lagt fram av opposisjonen i forrige uke, fikk ikke flertall.', 'Der Vorschlag, der letzte Woche von der Opposition vorgelegt wurde, bekam keine Mehrheit.'),
            ('Det at så mange sliter med å finne bolig, er et stort problem.', 'Dass so viele Schwierigkeiten haben, eine Wohnung zu finden, ist ein großes Problem.'),
            ('Teksten er innviklet, men kjernen er enkel.', 'Der Text ist kompliziert, aber der Kern ist einfach.'),
            ('Kan du forenkle denne setningen?', 'Kannst du diesen Satz vereinfachen?'),
            ('Resultatet, som ingen hadde ventet, overrasket alle.', 'Das Ergebnis, das niemand erwartet hatte, überraschte alle.')])
L.reading('En lang setning fra en utredning', [('«Utvalget, som har vurdert hvordan kommunene kan sikre gode tjenester i en tid der stadig flere blir eldre og færre er i arbeid, anbefaler at små kommuner som ikke klarer å rekruttere nok fagfolk, slår seg sammen.»', '«Der Ausschuss, der geprüft hat, wie die Gemeinden in einer Zeit, in der immer mehr Menschen älter werden und weniger arbeiten, gute Dienstleistungen sichern können, empfiehlt, dass kleine Gemeinden, die nicht genug Fachkräfte gewinnen können, fusionieren.»'),
                                           ('Kjernen er: Utvalget anbefaler at små kommuner slår seg sammen.', 'Der Kern ist: Der Ausschuss empfiehlt, dass kleine Gemeinden fusionieren.'),
                                           ('Hvorfor? Fordi flere blir eldre, færre jobber, og små kommuner finner ikke nok fagfolk.', 'Warum? Weil mehr Menschen älter werden, weniger arbeiten und kleine Gemeinden nicht genug Fachkräfte finden.')],
          [('Wer empfiehlt etwas?', ['Der Ausschuss', 'Die Gemeinden', 'Die Fachkräfte'], 'Der Ausschuss'),
           ('Was wird empfohlen?', ['Dass kleine Gemeinden fusionieren', 'Mehr Steuern', 'Neue Krankenhäuser'], 'Dass kleine Gemeinden fusionieren'),
           ('Welches Problem haben kleine Gemeinden?', ['Sie finden nicht genug Fachkräfte.', 'Sie haben zu viel Geld.', 'Sie sind zu groß.'], 'Sie finden nicht genug Fachkräfte.')])
L.pick('Was ist das Subjekt? «Mannen som jeg møtte på toget i går, var lege.»', ['Mannen som jeg møtte på toget i går', 'jeg', 'toget'], 'Mannen som jeg møtte på toget i går', prompt='Subjekt', rule='B2-lange-setninger')
L.pick('Was ist das finite Verb des Hauptsatzes? «Boka, som kom ut i fjor, har solgt over 100 000 eksemplarer.»', ['har', 'kom', 'solgt'], 'har', prompt='Verb', rule='B2-lange-setninger')
L.pick('Was ist der Kern? «Det at mange unge, særlig i byene, ikke har råd til egen bolig, bekymrer politikerne.»', ['Det bekymrer politikerne.', 'Mange unge bor i byene.', 'Politikerne har ikke råd.'], 'Det bekymrer politikerne.', prompt='Kern', rule='B2-lange-setninger')
L.pick('Was ist der Kern? «Statsministeren, som var på besøk i Tromsø for å åpne et nytt forskningssenter, lovet mer penger til nordområdene.»', ['Statsministeren lovet mer penger til nordområdene.', 'Statsministeren var i Tromsø.', 'Et forskningssenter ble åpnet.'], 'Statsministeren lovet mer penger til nordområdene.', prompt='Kern', rule='B2-lange-setninger')
L.cw('Hva er ___ i saken?', 'Was ist der Kern der Sache?', ['kjernen', 'kjerne', 'kjernene'], 'kjernen', 'B2-lange-setninger')
L.cw('Mange ___ med høye priser.', 'Viele kämpfen mit hohen Preisen.', ['sliter', 'slet', 'slitt'], 'sliter', 'B2-lange-setninger')
L.cw('Regjeringen ___ fram budsjettet.', 'Die Regierung legte den Haushalt vor.', ['la', 'lagde', 'legte'], 'la', 'B2-lange-setninger')
L.cw('___ at han kom, gledet alle.', 'Dass er kam, freute alle.', ['Det', 'Den', 'At'], 'Det', 'B2-lange-setninger')
L.cw('Teksten er veldig ___.', 'Der Text ist sehr kompliziert.', ['innviklet', 'innvikle', 'innvikler'], 'innviklet', 'B2-lange-setninger')
L.mq('Rapporten, som ble lagt fram i går etter to års arbeid av et stort utvalg, viser at mange unge vil flytte.', ['Rapporten viser at mange unge vil flytte.'], 'Schreibe nur den Kern des Satzes.', 'Kern', 'B2-lange-setninger')
L.mq('Kommunen, som har slitt med økonomien i mange år, må nå kutte i skolebudsjettet.', ['Kommunen må kutte i skolebudsjettet.', 'Kommunen må nå kutte i skolebudsjettet.'], 'Schreibe nur den Kern des Satzes.', 'Kern', 'B2-lange-setninger')
L.fix('Det at han kom, det gledet alle.', 'Det at han kom, gledet alle.', 'extra', 'Subjekt nicht doppeln.', 'B2-lange-setninger')
L.fix('Boka, som kom ut i fjor, den har solgt godt.', 'Boka, som kom ut i fjor, har solgt godt.', 'extra', 'Subjekt nicht doppeln.', 'B2-lange-setninger')
L.tno('Dass der Strom so teuer wurde, überraschte viele.', ['Det at strømmen ble så dyr, overrasket mange.'], 'B2-lange-setninger')
L.tno('Kannst du den Satz vereinfachen?', ['Kan du forenkle setningen?'], 'B2-lange-setninger')
L.tno('Viele junge Leute ziehen aus den ländlichen Gegenden weg.', ['Mange unge flytter fra distriktene.'], 'B2-lange-setninger')
L.tde('Forslaget, som ble lagt fram av opposisjonen i forrige uke, fikk ikke flertall.', ['Der Vorschlag, der letzte Woche von der Opposition vorgelegt wurde, bekam keine Mehrheit.'], 'B2-lange-setninger')
L.word_in('Kern', 'kjerne', None, 'B2-lange-setninger')
L.word_in('vereinfachen', 'forenkle', None, 'B2-lange-setninger')
L.word_in('vorlegen', 'legge fram', None, 'B2-lange-setninger')
L.listen('Was ist der Kern des Satzes?', 'Kommunen, som har slitt med økonomien i mange år, må nå kutte i skolebudsjettet.', ['Die Gemeinde muss beim Schulbudget kürzen.', 'Die Gemeinde hat viel Geld.', 'Die Schule wird neu gebaut.'], 'Die Gemeinde muss beim Schulbudget kürzen.')
L.listen('Was überraschte alle?', 'Resultatet, som ingen hadde ventet, overrasket alle.', ['Das Ergebnis', 'Das Wetter', 'Der Gast'], 'Das Ergebnis')
L.dict('Det at så mange sliter med å finne bolig, er et stort problem.', 'Dass so viele Schwierigkeiten haben, eine Wohnung zu finden, ist ein großes Problem.')
L.dict('Teksten er innviklet, men kjernen er enkel.', 'Der Text ist kompliziert, aber der Kern ist einfach.')
L.retell('Gib den langen Satz aus der Utredning in 3–4 kurzen, einfachen Sätzen wieder.',
         ['Utvalget', 'anbefaler', 'fordi', 'flere', 'færre'],
         'Et utvalg har undersøkt kommunene. Stadig flere blir eldre, og færre er i arbeid. Små kommuner klarer ikke å finne nok fagfolk. Derfor anbefaler utvalget at de slår seg sammen.',
         ['Kern korrekt.', 'Kurze Sätze.', 'Alle Informationen.'],
         text=['Utvalget, som har vurdert hvordan kommunene kan sikre gode tjenester i en tid der stadig flere blir eldre og færre er i arbeid, anbefaler at små kommuner som ikke klarer å rekruttere nok fagfolk, slår seg sammen.'])
L.speak('Rapporten, som ble lagt fram i går, viser at mange unge vil flytte.', 'Der Bericht, der gestern vorgelegt wurde, zeigt, dass viele junge Leute umziehen wollen.')
L.save()

# ---------------- L02 Textverweise ----------------
L = Lesson('B2-M17-L02', 'Førstnevnte og sistnevnte: Verweise im Text',
           ['Verweiswörter (dette, denne, disse, førstnevnte, sistnevnte, henholdsvis) verstehen', 'Rückverweise einem Bezugswort zuordnen', 'Wiederholungen durch Verweise vermeiden'], 'B2-M17-L01')
L.rule('B2-tekstreferanse', 'Verweise im Text',
       ['Rückverweis auf einen ganzen Satz: dette / det: Prisene steg kraftig. Dette førte til protester.',
        'Auf ein Substantiv: denne (m/f), dette (n), disse (Pl.): Regjeringen la fram en plan. Denne planen … / Denne ble kritisert.',
        'Bei zwei Elementen: førstnevnte (der/die/das Erstgenannte) und sistnevnte (Letztgenannte): Norge og Sverige … Førstnevnte har olje, sistnevnte har skog.',
        'henholdsvis (beziehungsweise, in dieser Reihenfolge): Lise og Per er henholdsvis 30 og 35 år. (Lise 30, Per 35)',
        'Weitere: slik / på denne måten (so, auf diese Weise), ovennevnte (oben genannt), nevnte (genannt), den/det samme (derselbe/dasselbe).',
        'Beim Lesen: Frage dich bei jedem Verweis: Worauf bezieht er sich?'],
       table=(['Verweis', 'bezieht sich auf'], [['dette (Satz)', 'den ganzen vorigen Gedanken'], ['denne / dette / disse', 'ein Substantiv'], ['førstnevnte', 'das erste von zwei'], ['sistnevnte', 'das letzte von zwei'], ['henholdsvis', 'Reihenfolge'], ['på denne måten', 'die beschriebene Art']]),
       ex=[('Mange unge flytter til byene. Dette skaper problemer for bygdene.', 'Viele junge Leute ziehen in die Städte. Das schafft Probleme für die Dörfer.'),
           ('Oslo og Bergen er Norges største byer. Førstnevnte er hovedstaden.', 'Oslo und Bergen sind Norwegens größte Städte. Erstere ist die Hauptstadt.'),
           ('Kursene koster henholdsvis 2000 og 3500 kroner.', 'Die Kurse kosten 2000 beziehungsweise 3500 Kronen.')],
       mistakes=[('Regjeringen la fram en plan. Dette planen …', 'Regjeringen la fram en plan. Denne planen …', 'plan ist maskulin: denne.'), ('Lise og Per er 30 og 35 år henholdsvis.', 'Lise og Per er henholdsvis 30 og 35 år.', 'henholdsvis vor den Werten.')])
L.word('henholdsvis', 'beziehungsweise (in dieser Reihenfolge)', 'adv', 'De er henholdsvis 20 og 25 år.', 'Sie sind 20 bzw. 25 Jahre alt.')
L.word('førstnevnte', 'Erstgenannte(r/s)', 'pron', 'Førstnevnte er billigere.', 'Ersteres ist billiger.')
L.word('sistnevnte', 'Letztgenannte(r/s)', 'pron', 'Sistnevnte er raskere.', 'Letzteres ist schneller.')
L.word('ovennevnte', 'oben genannt', 'adj', 'Se ovennevnte punkt.', 'Siehe oben genannten Punkt.')
L.phrase('på denne måten', 'auf diese Weise', 'På denne måten sparer vi tid.', 'Auf diese Weise sparen wir Zeit.')
L.verb('henvise til', 'verweisen auf', 'henviser til', 'henviste til', 'har henvist til', 'Ordet «dette» henviser til forrige setning.', 'Das Wort «dette» verweist auf den vorigen Satz.')
L.verb('skape', 'schaffen, erzeugen', 'skaper', 'skapte', 'har skapt', 'Dette skaper problemer.', 'Das schafft Probleme.')
L.noun('hovedstad', 'm', 'Hauptstadt', 'hovedstaden', 'hovedsteder', 'hovedstedene', 'Oslo er Norges hovedstad.', 'Oslo ist Norwegens Hauptstadt.')
L.noun('gjentakelse', 'm', 'Wiederholung', 'gjentakelsen', 'gjentakelser', 'gjentakelsene', 'Unngå unødvendige gjentakelser.', 'Vermeide unnötige Wiederholungen.')
L.noun('henvisning', 'm', 'Verweis', 'henvisningen', 'henvisninger', 'henvisningene', 'Teksten har mange henvisninger.', 'Der Text hat viele Verweise.')
L.examples([('Strømprisene steg. Dette rammet særlig pensjonistene.', 'Die Strompreise stiegen. Das traf besonders die Rentner.'),
            ('Kommunen fikk to søknader. Disse blir behandlet i mai.', 'Die Gemeinde bekam zwei Anträge. Diese werden im Mai bearbeitet.'),
            ('Tog og fly ble sammenlignet. Sistnevnte var raskest, førstnevnte mest miljøvennlig.', 'Zug und Flugzeug wurden verglichen. Letzteres war am schnellsten, Ersterer am umweltfreundlichsten.'),
            ('Billettene koster henholdsvis 150 og 300 kroner for barn og voksne.', 'Die Karten kosten 150 bzw. 300 Kronen für Kinder und Erwachsene.'),
            ('Vi delte oppgaven i tre deler. På denne måten ble den enklere.', 'Wir teilten die Aufgabe in drei Teile. Auf diese Weise wurde sie einfacher.')])
L.reading('To løsninger for byen', [('Bystyret diskuterte to løsninger for trafikken: en ny bomring og en ny trikkelinje.', 'Der Stadtrat diskutierte zwei Lösungen für den Verkehr: einen neuen Mautring und eine neue Straßenbahnlinie.'),
                                    ('Førstnevnte vil gi kommunen inntekter, mens sistnevnte vil koste rundt to milliarder kroner.', 'Ersterer wird der Gemeinde Einnahmen bringen, während Letztere rund zwei Milliarden Kronen kosten wird.'),
                                    ('Dette gjorde valget vanskelig.', 'Das machte die Entscheidung schwierig.'),
                                    ('I en meningsmåling støttet henholdsvis 35 og 55 prosent de to forslagene.', 'In einer Umfrage unterstützten 35 bzw. 55 Prozent die beiden Vorschläge.'),
                                    ('Bystyret valgte til slutt å gjøre begge deler. På denne måten håper de å få både penger og bedre kollektivtrafikk.', 'Der Stadtrat entschied sich schließlich, beides zu tun. Auf diese Weise hoffen sie, sowohl Geld als auch einen besseren Nahverkehr zu bekommen.')],
          [('Was bringt der Gemeinde Einnahmen?', ['Der Mautring', 'Die Straßenbahn', 'Beides'], 'Der Mautring'),
           ('Wie viel Prozent unterstützten die Straßenbahn?', ['55 Prozent', '35 Prozent', '90 Prozent'], '55 Prozent'),
           ('Worauf bezieht sich «Dette» im dritten Satz?', ['Auf die Kosten und Einnahmen der beiden Lösungen', 'Auf den Stadtrat', 'Auf die Umfrage'], 'Auf die Kosten und Einnahmen der beiden Lösungen')])
L.cw('Regjeringen la fram en plan. ___ planen ble kritisert.', 'Die Regierung legte einen Plan vor. Dieser Plan wurde kritisiert.', ['Denne', 'Dette', 'Disse'], 'Denne', 'B2-tekstreferanse')
L.cw('Kommunen fikk to søknader. ___ blir behandlet i mai.', 'Die Gemeinde bekam zwei Anträge. Diese werden im Mai bearbeitet.', ['Disse', 'Denne', 'Dette'], 'Disse', 'B2-tekstreferanse')
L.cw('Oslo og Bergen er store byer. ___ er hovedstaden.', 'Oslo und Bergen sind große Städte. Erstere ist die Hauptstadt.', ['Førstnevnte', 'Sistnevnte', 'Henholdsvis'], 'Førstnevnte', 'B2-tekstreferanse')
L.cw('De er ___ 20 og 25 år.', 'Sie sind 20 bzw. 25 Jahre alt.', ['henholdsvis', 'førstnevnte', 'ovennevnte'], 'henholdsvis', 'B2-tekstreferanse')
L.cw('På denne ___ sparer vi tid.', 'Auf diese Weise sparen wir Zeit.', ['måten', 'måte', 'veien'], 'måten', 'B2-tekstreferanse')
L.cw('Prisene steg. ___ førte til protester.', 'Die Preise stiegen. Das führte zu Protesten.', ['Dette', 'Denne', 'Disse'], 'Dette', 'B2-tekstreferanse')
L.pick('«Kaffe og te ble testet. Sistnevnte inneholdt mindre koffein.» Was enthielt weniger Koffein?', ['Tee', 'Kaffee', 'Beide'], 'Tee', prompt='Verweis', rule='B2-tekstreferanse')
L.pick('«Anna og Ola tjener henholdsvis 500 000 og 600 000 kroner.» Wie viel verdient Ola?', ['600 000 Kronen', '500 000 Kronen', '1,1 Millionen'], '600 000 Kronen', prompt='Verweis', rule='B2-tekstreferanse')
L.fix('Vi kjøpte et hus. Denne huset er gammelt.', 'Vi kjøpte et hus. Dette huset er gammelt.', 'gender', 'hus ist Neutrum: dette.', 'B2-tekstreferanse')
L.fix('Lise og Per er 30 og 35 år gamle henholdsvis.', 'Lise og Per er henholdsvis 30 og 35 år gamle.', 'order', 'henholdsvis vor den Werten.', 'B2-tekstreferanse')
L.fix('Tog og buss: Sistnevnt er billigst.', 'Tog og buss: Sistnevnte er billigst.', 'spelling', 'sistnevnte.', 'B2-tekstreferanse')
L.tno('Das schafft Probleme für die Dörfer.', ['Dette skaper problemer for bygdene.', 'Det skaper problemer for bygdene.'], 'B2-tekstreferanse')
L.tno('Auf diese Weise sparen wir Zeit.', ['På denne måten sparer vi tid.'], 'B2-tekstreferanse')
L.tno('Vermeide unnötige Wiederholungen.', ['Unngå unødvendige gjentakelser.'], 'B2-tekstreferanse')
L.tde('Tog og fly ble sammenlignet. Sistnevnte var raskest, førstnevnte mest miljøvennlig.', ['Zug und Flugzeug wurden verglichen. Letzteres war am schnellsten, Ersterer am umweltfreundlichsten.', 'Zug und Flugzeug wurden verglichen. Das Flugzeug war am schnellsten, der Zug am umweltfreundlichsten.'], 'B2-tekstreferanse')
L.word_in('beziehungsweise', 'henholdsvis', None, 'B2-tekstreferanse')
L.word_in('Hauptstadt', 'hovedstad', None, 'B2-tekstreferanse')
L.word_in('verweisen auf', 'henvise til', None, 'B2-tekstreferanse')
L.listen('Was kostet die Straßenbahn?', 'Sistnevnte vil koste rundt to milliarder kroner.', ['Rund zwei Milliarden Kronen', 'Zwei Millionen', 'Nichts'], 'Rund zwei Milliarden Kronen')
L.listen('Was entschied der Stadtrat?', 'Bystyret valgte til slutt å gjøre begge deler.', ['Beides zu tun', 'Nichts zu tun', 'Nur die Straßenbahn'], 'Beides zu tun')
L.dict('Mange unge flytter til byene. Dette skaper problemer for bygdene.', 'Viele junge Leute ziehen in die Städte. Das schafft Probleme für die Dörfer.')
L.dict('Kursene koster henholdsvis 2000 og 3500 kroner.', 'Die Kurse kosten 2000 beziehungsweise 3500 Kronen.')
L.open('Verbessere diesen Text, indem du Wiederholungen durch Verweise ersetzt (dette, denne, disse, førstnevnte, sistnevnte, henholdsvis): «Familien vurderte et hus i Lillehammer og en leilighet i Oslo. Huset i Lillehammer kostet 4 millioner, og leiligheten i Oslo kostet 6 millioner. Huset i Lillehammer hadde stor hage. Leiligheten i Oslo lå nær jobben. At leiligheten lå nær jobben, var viktig for foreldrene.»',
       ['førstnevnte', 'sistnevnte', 'henholdsvis', 'dette'],
       'Familien vurderte et hus i Lillehammer og en leilighet i Oslo. Disse kostet henholdsvis 4 og 6 millioner kroner. Førstnevnte hadde stor hage, mens sistnevnte lå nær jobben. Dette var viktig for foreldrene.',
       ['Wiederholungen ersetzt.', 'Verweise eindeutig.'])
L.speak('Førstnevnte er billigere, men sistnevnte er raskere.', 'Ersteres ist billiger, aber Letzteres ist schneller.')
L.save()

# ---------------- L03 Zwischen den Zeilen lesen ----------------
L = Lesson('B2-M17-L03', 'Mellom linjene: Ironie und Andeutungen',
           ['Ironie und Sarkasmus in Texten und Gesprächen erkennen', 'Andeutungen und Untertreibungen richtig deuten', 'Die Haltung des Autors aus Wortwahl und Ton erschließen'], 'B2-M17-L02')
L.rule('B2-implisitt', 'Zwischen den Zeilen lesen',
       ['Ironie: Man sagt das Gegenteil dessen, was man meint. Signale: übertriebenes Lob in einer schlechten Situation, Ton, Anführungszeichen. – (Es regnet seit drei Wochen:) «Herlig sommer, dette!»',
        'Typisch norwegisch ironisch: «Det var jo flott.» / «Ja, takk for den.» / «Supert.» (bei schlechten Nachrichten). «Javel, ja» = skeptisch.',
        'Andeutung: Man sagt etwas indirekt: «Det er visst noen som ikke har tatt oppvasken.» = Du hast nicht abgewaschen!',
        'Untertreibung: «Det var ikke helt optimalt.» = Es war eine Katastrophe. – «Han er ikke akkurat den mest punktlige.» = Er ist immer zu spät.',
        'Anführungszeichen markieren oft Distanz: Den «gratis» appen koster 99 kroner i måneden.',
        'Strategie: Passt die Aussage zur Situation? Wenn nicht → wahrscheinlich ironisch oder eine Andeutung.'],
       table=(['gesagt', 'gemeint'], [['Herlig vær! (bei Sturm)', 'Furchtbares Wetter.'], ['Ja, takk for den.', 'Das war unangenehm.'], ['ikke akkurat billig', 'sehr teuer'], ['ikke helt optimalt', 'ziemlich schlecht'], ['Det er visst noen som …', 'Du hast …'], ['den «gratis» appen', 'nicht wirklich gratis']]),
       ex=[('– Toget er innstilt igjen. – Supert. Akkurat det jeg trengte.', '– Der Zug fällt wieder aus. – Super. Genau das, was ich brauchte.'),
           ('Restauranten var ikke akkurat billig.', 'Das Restaurant war nicht gerade billig.'),
           ('Det er visst noen som har spist opp all sjokoladen …', 'Da hat wohl jemand die ganze Schokolade aufgegessen …')],
       mistakes=[('«Herlig vær!» (bei Sturm) → Die Person mag Sturm.', 'Die Person ist ironisch.', 'Situation beachten.'), ('«Ikke akkurat billig» → billig', '«Ikke akkurat billig» → teuer', 'Untertreibung.')])
L.adj('ironisk', 'ironisch', 'ironisk', 'ironiske', 'Han mente det ironisk.', 'Er meinte es ironisch.')
L.adj('sarkastisk', 'sarkastisch', 'sarkastisk', 'sarkastiske', 'Ikke vær så sarkastisk!', 'Sei nicht so sarkastisch!')
L.adj('optimal', 'optimal', 'optimalt', 'optimale', 'Det var ikke helt optimalt.', 'Das war nicht ganz optimal.')
L.adj('punktlig', 'pünktlich', 'punktlig', 'punktlige', 'Han er ikke akkurat punktlig.', 'Er ist nicht gerade pünktlich.')
L.mass('ironi', 'm', 'Ironie', 'Hørte du ironien i stemmen hans?', 'Hast du die Ironie in seiner Stimme gehört?')
L.noun('hentydning', 'm', 'Andeutung', 'hentydningen', 'hentydninger', 'hentydningene', 'Det var en tydelig hentydning.', 'Das war eine deutliche Andeutung.')
L.noun('undertone', 'm', 'Unterton', 'undertonen', 'undertoner', 'undertonene', 'Det var en kritisk undertone i brevet.', 'Im Brief lag ein kritischer Unterton.')
L.verb('antyde', 'andeuten', 'antyder', 'antydet', 'har antydet', 'Hun antydet at hun var misfornøyd.', 'Sie deutete an, dass sie unzufrieden war.')
L.phrase('lese mellom linjene', 'zwischen den Zeilen lesen', 'Man må lese mellom linjene.', 'Man muss zwischen den Zeilen lesen.')
L.phrase('ikke akkurat', 'nicht gerade', 'Det var ikke akkurat gøy.', 'Das war nicht gerade lustig.')
L.examples([('– Jeg har mistet nøklene igjen. – Ja, det var jo flott.', '– Ich habe die Schlüssel wieder verloren. – Na, das ist ja toll.'),
            ('Sjefen antydet at det kan bli kutt.', 'Der Chef deutete an, dass es Kürzungen geben könnte.'),
            ('Den «gratis» appen koster 99 kroner i måneden.', 'Die «kostenlose» App kostet 99 Kronen im Monat.'),
            ('Det var en kritisk undertone i talen hans.', 'In seiner Rede lag ein kritischer Unterton.'),
            ('Hun er ikke akkurat den mest tålmodige personen jeg kjenner.', 'Sie ist nicht gerade der geduldigste Mensch, den ich kenne.')])
L.reading('Kommentar: Ny rekord på jernbanen', [('Gratulerer, jernbanen! I år har dere satt ny rekord.', 'Gratulation, Bahn! Dieses Jahr habt ihr einen neuen Rekord aufgestellt.'),
                                             ('Aldri før har så mange tog vært forsinket.', 'Noch nie waren so viele Züge verspätet.'),
                                             ('Det «moderne» signalanlegget fra 1970-tallet fungerer omtrent like godt som det alltid har gjort.', 'Die «moderne» Signalanlage aus den 1970ern funktioniert ungefähr so gut, wie sie es immer getan hat.'),
                                             ('Pendlerne er ikke akkurat i jubelstemning.', 'Die Pendler sind nicht gerade in Jubelstimmung.'),
                                             ('Men det er visst noen i departementet som mener at alt går etter planen.', 'Aber es gibt wohl jemanden im Ministerium, der meint, dass alles nach Plan läuft.')],
          [('Ist der Text ein Lob für die Bahn?', ['Nein, er ist ironisch.', 'Ja, ein ehrliches Lob.', 'Er ist neutral.'], 'Nein, er ist ironisch.'),
           ('Was bedeutet «den moderne signalanlegget» in Anführungszeichen?', ['Die Anlage ist eigentlich alt.', 'Die Anlage ist neu.', 'Die Anlage ist kaputt und neu.'], 'Die Anlage ist eigentlich alt.'),
           ('Wie geht es den Pendlern?', ['Sie sind unzufrieden.', 'Sie jubeln.', 'Sie sind gleichgültig.'], 'Sie sind unzufrieden.')])
L.cw('Han mente det ___.', 'Er meinte es ironisch.', ['ironisk', 'ironi', 'ironiske'], 'ironisk', 'B2-implisitt')
L.cw('Det var ikke ___ billig.', 'Das war nicht gerade billig.', ['akkurat', 'akkurate', 'nøyaktig'], 'akkurat', 'B2-implisitt')
L.cw('Man må lese mellom ___.', 'Man muss zwischen den Zeilen lesen.', ['linjene', 'linjer', 'linjen'], 'linjene', 'B2-implisitt')
L.cw('Hun ___ at hun var misfornøyd.', 'Sie deutete an, dass sie unzufrieden war.', ['antydet', 'antydning', 'antyde'], 'antydet', 'B2-implisitt')
L.cw('Det var en kritisk ___ i brevet.', 'Im Brief lag ein kritischer Unterton.', ['undertone', 'undertoner', 'undertonen'], 'undertone', 'B2-implisitt')
L.cw('Ikke vær så ___!', 'Sei nicht so sarkastisch!', ['sarkastisk', 'sarkasme', 'sarkastiske'], 'sarkastisk', 'B2-implisitt')
L.pick('Es regnet seit Tagen. Jemand sagt: «Fantastisk sommer!» Was meint die Person?', ['Der Sommer ist schlecht.', 'Der Sommer ist wunderbar.', 'Sie mag Regen sehr.'], 'Der Sommer ist schlecht.', prompt='Ironie', rule='B2-implisitt')
L.pick('Was meint: «Det er visst noen som ikke har tømt søpla.»?', ['Du hast den Müll nicht rausgebracht!', 'Jemand Fremdes war hier.', 'Der Müll ist leer.'], 'Du hast den Müll nicht rausgebracht!', prompt='Andeutung', rule='B2-implisitt')
L.pick('Was meint: «Middagen var ikke helt optimal.»?', ['Das Essen war ziemlich schlecht.', 'Das Essen war perfekt.', 'Es gab kein Essen.'], 'Das Essen war ziemlich schlecht.', prompt='Untertreibung', rule='B2-implisitt')
L.cont('Flyet er forsinket med fem timer.', 'Der Flug hat fünf Stunden Verspätung.', ['Supert. Akkurat det jeg trengte.', 'Gratulerer med dagen!', 'God bedring!'], 'Supert. Akkurat det jeg trengte.', rule='B2-implisitt')
L.fix('Han er ikke akkurat punktlig, så han kommer alltid tidlig.', 'Han er ikke akkurat punktlig, så han kommer alltid for sent.', 'meaning', 'Untertreibung = unpünktlich.', 'B2-implisitt')
L.fix('Man må lese mellom linjer.', 'Man må lese mellom linjene.', 'form', 'Feste Wendung.', 'B2-implisitt')
L.tno('Das war nicht gerade lustig.', ['Det var ikke akkurat gøy.', 'Det var ikke akkurat morsomt.'], 'B2-implisitt')
L.tno('Man muss zwischen den Zeilen lesen.', ['Man må lese mellom linjene.'], 'B2-implisitt')
L.tno('Der Chef deutete an, dass es Kürzungen geben könnte.', ['Sjefen antydet at det kan bli kutt.', 'Sjefen antydet at det kunne bli kutt.'], 'B2-implisitt')
L.tde('Det er visst noen som har spist opp all sjokoladen …', ['Da hat wohl jemand die ganze Schokolade aufgegessen …', 'Da hat anscheinend jemand die ganze Schokolade aufgegessen …'], 'B2-implisitt')
L.word_in('Andeutung', 'hentydning', None, 'B2-implisitt')
L.word_in('andeuten', 'antyde', None, 'B2-implisitt')
L.word_in('Unterton', 'undertone', None, 'B2-implisitt')
L.listen('Welchen «Rekord» hat die Bahn?', 'Aldri før har så mange tog vært forsinket.', ['Die meisten Verspätungen', 'Die meisten Fahrgäste', 'Die schnellsten Züge'], 'Die meisten Verspätungen')
L.listen('Wie sind die Pendler gestimmt?', 'Pendlerne er ikke akkurat i jubelstemning.', ['Unzufrieden', 'Begeistert', 'Gleichgültig'], 'Unzufrieden')
L.dict('Restauranten var ikke akkurat billig.', 'Das Restaurant war nicht gerade billig.')
L.dict('Man må lese mellom linjene.', 'Man muss zwischen den Zeilen lesen.')
L.message('Schreibe eine kurze ironische Kolumne (60–80 Wörter) über etwas Alltägliches, das schlecht funktioniert (WLAN, Bus, Wetter, Baustelle). Benutze mindestens drei Mittel: übertriebenes Lob, Anführungszeichen, «ikke akkurat», «det er visst noen som …».',
          ['ironisches Lob', 'Anführungszeichen', 'ikke akkurat', 'det er visst noen som'],
          'For en fantastisk nyhet: Veiarbeidet utenfor huset mitt er forlenget med «bare» seks måneder! Jeg har jo så lyst til å våkne av en gravemaskin klokka sju hver morgen. Den «midlertidige» omkjøringen har nå vart i to år. Naboene er ikke akkurat begeistret. Men det er visst noen i kommunen som mener at prosjektet går etter planen. Gratulerer, så flott!',
          ['Drei ironische Mittel.', 'Erkennbar ironischer Ton.'], minWords=60)
L.speak('Restauranten var ikke akkurat billig, og maten var ikke helt optimal.', 'Das Restaurant war nicht gerade billig, und das Essen war nicht ganz optimal.')
L.save()
