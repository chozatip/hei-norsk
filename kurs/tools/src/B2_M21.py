import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Forschung ----------------
L = Lesson('B2-M21-L01', 'Ny studie viser …: Forschung verstehen',
           ['Berichte über Studien und Forschung verstehen', 'Den Ablauf einer Untersuchung beschreiben', 'Ergebnisse mit den passenden Verben wiedergeben (påvise, bekrefte, avkrefte)'], 'B2-M20-L03')
L.rule('B2-forskning', 'Forschung beschreiben',
       ['Ablauf: Forskerne stilte en hypotese (Hypothese) → gjennomførte en undersøkelse / et eksperiment → samlet inn data → analyserte resultatene → publiserte studien i et tidsskrift.',
        'Ergebnisverben: påvise (nachweisen), bekrefte (bestätigen), avkrefte (widerlegen), indikere / tyde på (hindeuten auf), finne støtte for (Belege finden für), ikke finne noen sammenheng.',
        'Studientypen: spørreundersøkelse (Umfrage), eksperiment, langtidsstudie (Langzeitstudie), metastudie, kontrollgruppe (Kontrollgruppe), utvalg (Stichprobe).',
        'Qualität beurteilen: Utvalget var lite / stort / representativt. – Studien er fagfellevurdert (peer-reviewed). – Resultatene er (ikke) signifikante. – Studien er finansiert av …',
        'Typischer Nachrichtenanfang: Ny studie viser at … – Ifølge en fersk undersøkelse fra … – Forskere ved Universitetet i Bergen har funnet ut at …'],
       table=(['Verb', 'Deutsch', 'Sicherheit'], [['påvise', 'nachweisen', 'hoch'], ['bekrefte', 'bestätigen', 'hoch'], ['avkrefte', 'widerlegen', 'hoch'], ['tyde på', 'hindeuten auf', 'mittel'], ['indikere', 'andeuten', 'mittel'], ['antyde', 'vermuten lassen', 'niedrig']]),
       ex=[('Studien bekrefter hypotesen.', 'Die Studie bestätigt die Hypothese.'),
           ('Forskerne fant ingen sammenheng mellom mobilbruk og kreft.', 'Die Forscher fanden keinen Zusammenhang zwischen Handynutzung und Krebs.'),
           ('Utvalget var for lite til å trekke sikre konklusjoner.', 'Die Stichprobe war zu klein, um sichere Schlüsse zu ziehen.')],
       mistakes=[('Studien avkreftet at kaffe er sunt (= bestätigt).', 'Studien bekreftet at kaffe er sunt.', 'avkrefte = widerlegen.'), ('De gjorde en undersøkning.', 'De gjennomførte en undersøkelse.', 'undersøkelse; gjennomføre.')])
L.noun('studie', 'm', 'Studie', 'studien', 'studier', 'studiene', 'Studien ble publisert i går.', 'Die Studie wurde gestern veröffentlicht.')
L.noun('undersøkelse', 'm', 'Untersuchung, Umfrage', 'undersøkelsen', 'undersøkelser', 'undersøkelsene', 'Undersøkelsen omfattet 2000 personer.', 'Die Untersuchung umfasste 2000 Personen.')
L.noun('hypotese', 'm', 'Hypothese', 'hypotesen', 'hypoteser', 'hypotesene', 'Hypotesen ble bekreftet.', 'Die Hypothese wurde bestätigt.')
L.noun('forsker', 'm', 'Forscher(in)', 'forskeren', 'forskere', 'forskerne', 'Forskerne er overrasket.', 'Die Forscher sind überrascht.')
L.noun('utvalg', 'n', 'Stichprobe; Auswahl', 'utvalget', 'utvalg', 'utvalgene', 'Utvalget var representativt.', 'Die Stichprobe war repräsentativ.')
L.noun('tidsskrift', 'n', 'Fachzeitschrift', 'tidsskriftet', 'tidsskrifter', 'tidsskriftene', 'Artikkelen sto i et medisinsk tidsskrift.', 'Der Artikel erschien in einer medizinischen Fachzeitschrift.')
L.verb('gjennomføre', 'durchführen', 'gjennomfører', 'gjennomførte', 'har gjennomført', 'Vi gjennomførte en spørreundersøkelse.', 'Wir führten eine Umfrage durch.')
L.verb('påvise', 'nachweisen', 'påviser', 'påviste', 'har påvist', 'Forskerne påviste bakterier i vannet.', 'Die Forscher wiesen Bakterien im Wasser nach.')
L.verb('avkrefte', 'widerlegen, dementieren', 'avkrefter', 'avkreftet', 'har avkreftet', 'Studien avkrefter myten.', 'Die Studie widerlegt den Mythos.')
L.verb('publisere', 'veröffentlichen', 'publiserer', 'publiserte', 'har publisert', 'Resultatene publiseres neste år.', 'Die Ergebnisse werden nächstes Jahr veröffentlicht.')
L.adj('representativ', 'repräsentativ', 'representativt', 'representative', 'Er undersøkelsen representativ?', 'Ist die Untersuchung repräsentativ?')
L.examples([('Ny studie viser at nordmenn sover mindre enn før.', 'Eine neue Studie zeigt, dass Norweger weniger schlafen als früher.'),
            ('Forskere ved NTNU har funnet ut at …', 'Forscher an der NTNU haben herausgefunden, dass …'),
            ('Deltakerne ble delt inn i to grupper: en forsøksgruppe og en kontrollgruppe.', 'Die Teilnehmer wurden in zwei Gruppen eingeteilt: eine Versuchsgruppe und eine Kontrollgruppe.'),
            ('Studien er finansiert av sukkerindustrien, så vi bør være skeptiske.', 'Die Studie wurde von der Zuckerindustrie finanziert, also sollten wir skeptisch sein.'),
            ('Resultatene må bekreftes av flere studier.', 'Die Ergebnisse müssen durch weitere Studien bestätigt werden.')])
L.reading('Skjerm og søvn', [('Forskere ved Universitetet i Bergen har undersøkt sammenhengen mellom skjermbruk og søvn hos ungdom.', 'Forscher der Universität Bergen haben den Zusammenhang zwischen Bildschirmnutzung und Schlaf bei Jugendlichen untersucht.'),
                             ('Studien omfattet nesten 10 000 elever og ble publisert i et internasjonalt tidsskrift.', 'Die Studie umfasste fast 10 000 Schüler und wurde in einer internationalen Fachzeitschrift veröffentlicht.'),
                             ('Resultatene tyder på at elever som bruker skjerm etter leggetid, sover nesten en time mindre.', 'Die Ergebnisse deuten darauf hin, dass Schüler, die nach der Schlafenszeit Bildschirme nutzen, fast eine Stunde weniger schlafen.'),
                             ('Hypotesen om at det blå lyset er hovedårsaken, ble imidlertid ikke bekreftet.', 'Die Hypothese, dass das blaue Licht die Hauptursache ist, wurde allerdings nicht bestätigt.'),
                             ('Forskerne mener heller at det er innholdet som holder ungdommene våkne, og etterlyser flere studier.', 'Die Forscher meinen eher, dass es der Inhalt ist, der die Jugendlichen wach hält, und fordern weitere Studien.')],
          [('Wie viele Schüler nahmen teil?', ['Fast 10 000', 'Etwa 1000', '100'], 'Fast 10 000'),
           ('Was wurde NICHT bestätigt?', ['Dass blaues Licht die Hauptursache ist', 'Dass sie weniger schlafen', 'Dass die Studie veröffentlicht wurde'], 'Dass blaues Licht die Hauptursache ist'),
           ('Was vermuten die Forscher stattdessen?', ['Der Inhalt hält die Jugendlichen wach.', 'Die Schule ist zu früh.', 'Sport hält wach.'], 'Der Inhalt hält die Jugendlichen wach.')])
L.cw('Studien ___ hypotesen.', 'Die Studie bestätigt die Hypothese.', ['bekrefter', 'avkrefter', 'antyder'], 'bekrefter', 'B2-forskning')
L.cw('Studien ___ myten.', 'Die Studie widerlegt den Mythos.', ['avkrefter', 'bekrefter', 'påviser'], 'avkrefter', 'B2-forskning')
L.cw('Vi ___ en spørreundersøkelse.', 'Wir führten eine Umfrage durch.', ['gjennomførte', 'gjennomgikk', 'gjorde gjennom'], 'gjennomførte', 'B2-forskning')
L.cw('Forskerne ___ bakterier i vannet.', 'Die Forscher wiesen Bakterien im Wasser nach.', ['påviste', 'påvist', 'påvise'], 'påviste', 'B2-forskning')
L.cw('___ var for lite.', 'Die Stichprobe war zu klein.', ['Utvalget', 'Utvalgen', 'Utvelgelsen'], 'Utvalget', 'B2-forskning')
L.cw('Resultatene ___ neste år.', 'Die Ergebnisse werden nächstes Jahr veröffentlicht.', ['publiseres', 'publiserer', 'publisert'], 'publiseres', 'B2-forskning')
L.pick('Welches Verb drückt die geringste Sicherheit aus?', ['antyde', 'påvise', 'bekrefte'], 'antyde', prompt='Sicherheit', rule='B2-forskning')
L.pick('Wann sollte man bei einer Studie besonders skeptisch sein?', ['Wenn die Stichprobe sehr klein ist', 'Wenn sie peer-reviewed ist', 'Wenn sie repräsentativ ist'], 'Wenn die Stichprobe sehr klein ist', prompt='Bewertung', rule='B2-forskning')
L.fix('De gjorde en undersøkning blant studenter.', 'De gjennomførte en undersøkelse blant studenter.', 'word', 'undersøkelse; gjennomføre.', 'B2-forskning')
L.fix('Studien har publisert i et tidsskrift.', 'Studien er publisert i et tidsskrift.', 'grammar', 'Passiv: er publisert.', 'B2-forskning')
L.fix('Forskerne fant ikke noen sammenheng ingen.', 'Forskerne fant ingen sammenheng.', 'extra', 'Doppelte Verneinung.', 'B2-forskning')
L.tno('Die Studie wurde gestern veröffentlicht.', ['Studien ble publisert i går.', 'Studien ble offentliggjort i går.'], 'B2-forskning')
L.tno('Die Forscher fanden keinen Zusammenhang.', ['Forskerne fant ingen sammenheng.', 'Forskerne fant ikke noen sammenheng.'], 'B2-forskning')
L.tno('Die Ergebnisse müssen durch weitere Studien bestätigt werden.', ['Resultatene må bekreftes av flere studier.', 'Resultatene må bli bekreftet av flere studier.'], 'B2-forskning')
L.tde('Utvalget var for lite til å trekke sikre konklusjoner.', ['Die Stichprobe war zu klein, um sichere Schlüsse zu ziehen.'], 'B2-forskning')
L.word_in('Untersuchung', 'undersøkelse', None, 'B2-forskning')
L.word_in('widerlegen', 'avkrefte', None, 'B2-forskning')
L.word_in('Fachzeitschrift', 'tidsskrift', None, 'B2-forskning')
L.listen('Wie viel weniger schlafen die Schüler?', 'Elever som bruker skjerm etter leggetid, sover nesten en time mindre.', ['Fast eine Stunde', 'Zehn Minuten', 'Drei Stunden'], 'Fast eine Stunde')
L.listen('Wer hat die Studie finanziert?', 'Studien er finansiert av sukkerindustrien, så vi bør være skeptiske.', ['Die Zuckerindustrie', 'Der Staat', 'Eine Universität'], 'Die Zuckerindustrie')
L.dict('Studien omfattet nesten ti tusen elever.', 'Die Studie umfasste fast zehntausend Schüler.')
L.dict('Hypotesen ble ikke bekreftet.', 'Die Hypothese wurde nicht bestätigt.')
L.retell('Fasse die Studie über Bildschirm und Schlaf zusammen (5–6 Sätze): Wer, was, wie viele, Ergebnis, was nicht bestätigt wurde.',
         ['gjennomføre', 'omfatte', 'tyde på', 'bekrefte', 'hypotese'],
         'Forskere i Bergen har gjennomført en studie om skjermbruk og søvn. Studien omfattet nesten 10 000 elever. Resultatene tyder på at elever som bruker skjerm etter leggetid, sover nesten en time mindre. Hypotesen om at det blå lyset er årsaken, ble ikke bekreftet. Forskerne tror heller at innholdet holder ungdommene våkne.',
         ['Forschungswortschatz.', 'Ergebnis vs. Hypothese klar.'],
         text=['Forskere ved Universitetet i Bergen har undersøkt sammenhengen mellom skjermbruk og søvn hos ungdom.', 'Studien omfattet nesten 10 000 elever og ble publisert i et internasjonalt tidsskrift.', 'Resultatene tyder på at elever som bruker skjerm etter leggetid, sover nesten en time mindre.', 'Hypotesen om at det blå lyset er hovedårsaken, ble imidlertid ikke bekreftet.', 'Forskerne mener heller at det er innholdet som holder ungdommene våkne, og etterlyser flere studier.'])
L.speak('Resultatene tyder på en sammenheng, men hypotesen ble ikke bekreftet.', 'Die Ergebnisse deuten auf einen Zusammenhang hin, aber die Hypothese wurde nicht bestätigt.')
L.save()

# ---------------- L02 Künstliche Intelligenz ----------------
L = Lesson('B2-M21-L02', 'Kunstig intelligens: Chancen und Risiken',
           ['Über neue Technologien und künstliche Intelligenz diskutieren', 'Möglichkeiten und Risiken präzise ausdrücken', 'Ausdrücke wie «innebære», «gjøre det mulig å», «utgjøre en trussel» verwenden'], 'B2-M21-L01')
L.rule('B2-mulighet-risiko', 'Chancen und Risiken ausdrücken',
       ['Möglichkeit: gjøre det mulig å (es ermöglichen zu) – åpne for (eröffnen) – legge til rette for (die Voraussetzungen schaffen für) – ha potensial til å.',
        'Folgen: innebære (bedeuten, mit sich bringen) – føre med seg (nach sich ziehen) – få konsekvenser for.',
        'Risiko: utgjøre en trussel mot (eine Bedrohung darstellen für) – innebære en risiko for – risikere å (riskieren zu) – det er fare for at … (es besteht die Gefahr, dass …).',
        'Beachte: «gjøre det mulig å» braucht «det»: KI gjør det mulig å oversette raskt. (nicht: gjør mulig å)',
        'Wortschatz: kunstig intelligens (KI), algoritme, personvern (Datenschutz), automatisering, overvåking (Überwachung), datasikkerhet, digitalisering, språkmodell.'],
       table=(['Ausdruck', 'Deutsch'], [['gjøre det mulig å', 'ermöglichen'], ['legge til rette for', 'Voraussetzungen schaffen'], ['innebære', 'bedeuten, mit sich bringen'], ['utgjøre en trussel mot', 'eine Bedrohung darstellen für'], ['det er fare for at', 'es besteht die Gefahr, dass'], ['risikere å', 'riskieren']]),
       ex=[('KI gjør det mulig å stille diagnoser raskere.', 'KI ermöglicht es, Diagnosen schneller zu stellen.'),
           ('Automatisering innebærer at mange jobber forsvinner.', 'Automatisierung bedeutet, dass viele Jobs verschwinden.'),
           ('Det er fare for at falske bilder påvirker valg.', 'Es besteht die Gefahr, dass gefälschte Bilder Wahlen beeinflussen.')],
       mistakes=[('KI gjør mulig å oversette.', 'KI gjør det mulig å oversette.', '«det» nicht vergessen.'), ('Det utgjør en trussel for demokratiet.', 'Det utgjør en trussel mot demokratiet.', 'trussel mot.')])
L.mass('kunstig intelligens', 'm', 'künstliche Intelligenz', 'Kunstig intelligens endrer arbeidslivet.', 'Künstliche Intelligenz verändert das Arbeitsleben.')
L.mass('personvern', 'n', 'Datenschutz', 'Personvern er viktig for mange.', 'Datenschutz ist vielen wichtig.')
L.mass('overvåking', 'm', 'Überwachung', 'Mange er redde for overvåking.', 'Viele haben Angst vor Überwachung.')
L.noun('algoritme', 'm', 'Algorithmus', 'algoritmen', 'algoritmer', 'algoritmene', 'Algoritmen bestemmer hva du ser.', 'Der Algorithmus bestimmt, was du siehst.')
L.noun('trussel', 'm', 'Bedrohung', 'trusselen', 'trusler', 'truslene', 'Er KI en trussel?', 'Ist KI eine Bedrohung?')
L.noun('konsekvens', 'm', 'Konsequenz, Folge', 'konsekvensen', 'konsekvenser', 'konsekvensene', 'Det kan få store konsekvenser.', 'Das kann große Folgen haben.')
L.verb('innebære', 'bedeuten, mit sich bringen', 'innebærer', 'innebar', 'har innebåret', 'Hva innebærer det for oss?', 'Was bedeutet das für uns?')
L.verb('utgjøre', 'darstellen, ausmachen', 'utgjør', 'utgjorde', 'har utgjort', 'Det utgjør en stor risiko.', 'Das stellt ein großes Risiko dar.')
L.verb('risikere', 'riskieren', 'risikerer', 'risikerte', 'har risikert', 'Vi risikerer å miste kontrollen.', 'Wir riskieren, die Kontrolle zu verlieren.')
L.verb('erstatte', 'ersetzen', 'erstatter', 'erstattet', 'har erstattet', 'Kan maskiner erstatte lærere?', 'Können Maschinen Lehrer ersetzen?')
L.phrase('legge til rette for', 'die Voraussetzungen schaffen für', 'Skolen legger til rette for digital læring.', 'Die Schule schafft die Voraussetzungen für digitales Lernen.')
L.examples([('Teknologien åpner for helt nye muligheter i helsevesenet.', 'Die Technologie eröffnet ganz neue Möglichkeiten im Gesundheitswesen.'),
            ('Hvis vi ikke regulerer KI, risikerer vi å miste kontrollen.', 'Wenn wir KI nicht regulieren, riskieren wir, die Kontrolle zu verlieren.'),
            ('Ansiktsgjenkjenning kan utgjøre en trussel mot personvernet.', 'Gesichtserkennung kann eine Bedrohung für den Datenschutz darstellen.'),
            ('Det er fare for at elever slutter å tenke selv.', 'Es besteht die Gefahr, dass Schüler aufhören, selbst zu denken.'),
            ('Digitalisering innebærer både muligheter og utfordringer.', 'Digitalisierung bringt sowohl Chancen als auch Herausforderungen mit sich.')])
L.dialog('KI i skolen', 'Eine Lehrerin und ein Vater diskutieren auf einem Elternabend.', ('Lærer', 'Far'), [
    ('B', 'Jeg er bekymret. Hvis barna bruker KI til leksene, lærer de jo ingenting.', 'Ich bin besorgt. Wenn die Kinder KI für die Hausaufgaben nutzen, lernen sie ja nichts.'),
    ('A', 'Det er en reell fare for det, ja. Men KI gjør det også mulig å få forklaringer tilpasset hver elev.', 'Die Gefahr besteht tatsächlich, ja. Aber KI ermöglicht es auch, Erklärungen zu bekommen, die an jeden Schüler angepasst sind.'),
    ('B', 'Og hva med personvernet? Hvem eier dataene?', 'Und was ist mit dem Datenschutz? Wem gehören die Daten?'),
    ('A', 'Det er et godt poeng. Vi bruker bare verktøy som er godkjent av kommunen.', 'Das ist ein guter Punkt. Wir nutzen nur Werkzeuge, die von der Gemeinde genehmigt sind.'),
    ('B', 'Så dere forbyr det ikke?', 'Sie verbieten es also nicht?'),
    ('A', 'Nei, vi vil heller legge til rette for at elevene lærer å bruke det kritisk.', 'Nein, wir wollen lieber die Voraussetzungen schaffen, dass die Schüler lernen, es kritisch zu nutzen.')])
L.cw('KI gjør ___ mulig å oversette raskt.', 'KI ermöglicht es, schnell zu übersetzen.', ['det', 'seg', 'den'], 'det', 'B2-mulighet-risiko')
L.cw('Det utgjør en trussel ___ demokratiet.', 'Das stellt eine Bedrohung für die Demokratie dar.', ['mot', 'for', 'til'], 'mot', 'B2-mulighet-risiko')
L.cw('Hva ___ det for oss?', 'Was bedeutet das für uns?', ['innebærer', 'inneholder', 'innfører'], 'innebærer', 'B2-mulighet-risiko')
L.cw('Vi ___ å miste kontrollen.', 'Wir riskieren, die Kontrolle zu verlieren.', ['risikerer', 'risikoen', 'risikabel'], 'risikerer', 'B2-mulighet-risiko')
L.cw('Det er ___ for at elever slutter å tenke selv.', 'Es besteht die Gefahr, dass Schüler aufhören, selbst zu denken.', ['fare', 'farlig', 'farer'], 'fare', 'B2-mulighet-risiko')
L.cw('Skolen legger til ___ for digital læring.', 'Die Schule schafft die Voraussetzungen für digitales Lernen.', ['rette', 'rett', 'retning'], 'rette', 'B2-mulighet-risiko')
L.pick('Welcher Satz drückt ein Risiko aus?', ['Det er fare for at jobber forsvinner.', 'KI gjør det mulig å spare tid.', 'Teknologien åpner for nye muligheter.'], 'Det er fare for at jobber forsvinner.', prompt='Funktion', rule='B2-mulighet-risiko')
L.pick('Was bedeutet «personvern»?', ['Datenschutz', 'Personalabteilung', 'Personenschutz durch Polizei'], 'Datenschutz', prompt='Begriff', rule='B2-mulighet-risiko')
L.fix('KI gjør mulig å skrive tekster raskt.', 'KI gjør det mulig å skrive tekster raskt.', 'missing', 'gjøre det mulig å.', 'B2-mulighet-risiko')
L.fix('Overvåking utgjør en trussel for personvernet.', 'Overvåking utgjør en trussel mot personvernet.', 'preposition', 'trussel mot.', 'B2-mulighet-risiko')
L.fix('Vi risikerer at miste jobben.', 'Vi risikerer å miste jobben.', 'form', 'risikere å + Infinitiv.', 'B2-mulighet-risiko')
L.tno('Können Maschinen Lehrer ersetzen?', ['Kan maskiner erstatte lærere?'], 'B2-mulighet-risiko')
L.tno('KI ermöglicht es, Diagnosen schneller zu stellen.', ['KI gjør det mulig å stille diagnoser raskere.', 'Kunstig intelligens gjør det mulig å stille diagnoser raskere.'], 'B2-mulighet-risiko')
L.tno('Das kann große Folgen haben.', ['Det kan få store konsekvenser.', 'Det kan ha store konsekvenser.'], 'B2-mulighet-risiko')
L.tde('Digitalisering innebærer både muligheter og utfordringer.', ['Digitalisierung bringt sowohl Chancen als auch Herausforderungen mit sich.', 'Digitalisierung bedeutet sowohl Chancen als auch Herausforderungen.'], 'B2-mulighet-risiko')
L.word_in('Datenschutz', 'personvern', None, 'B2-mulighet-risiko')
L.word_in('Überwachung', 'overvåking', None, 'B2-mulighet-risiko')
L.word_in('ersetzen', 'erstatte', None, 'B2-mulighet-risiko')
L.cont('Er ikke KI farlig?', 'Ist KI nicht gefährlich?', ['Den innebærer risiko, men den gjør det også mulig å løse store problemer.', 'Ja, KI er en fugl.', 'Jeg har ikke tid til det.'], 'Den innebærer risiko, men den gjør det også mulig å løse store problemer.', rule='B2-mulighet-risiko')
L.listen('Welches Werkzeug nutzt die Schule?', 'Vi bruker bare verktøy som er godkjent av kommunen.', ['Nur von der Gemeinde genehmigte', 'Alle, die es gibt', 'Gar keine'], 'Nur von der Gemeinde genehmigte')
L.listen('Was riskieren wir laut dem Satz?', 'Hvis vi ikke regulerer KI, risikerer vi å miste kontrollen.', ['Die Kontrolle zu verlieren', 'Geld zu verlieren', 'Die Wahl zu verlieren'], 'Die Kontrolle zu verlieren')
L.dict('Kunstig intelligens gjør det mulig å stille diagnoser raskere.', 'Künstliche Intelligenz ermöglicht es, Diagnosen schneller zu stellen.')
L.dict('Det er fare for at falske bilder påvirker valg.', 'Es besteht die Gefahr, dass gefälschte Bilder Wahlen beeinflussen.')
L.essay('Soll künstliche Intelligenz in der Schule erlaubt sein? Schreibe einen argumentierenden Text (120–150 Wörter) mit Chancen, Risiken und deiner Meinung.',
        ['gjøre det mulig å', 'innebære', 'det er fare for at', 'utgjøre en trussel mot', 'legge til rette for'],
        'Kunstig intelligens er allerede en del av hverdagen til mange elever. Spørsmålet er derfor ikke om KI skal brukes, men hvordan. På den ene siden gjør KI det mulig å få forklaringer tilpasset hver enkelt elev, og den kan hjelpe svake elever å følge med. På den andre siden er det fare for at elevene slutter å tenke selv og bare kopierer svar. I tillegg kan enkelte verktøy utgjøre en trussel mot personvernet, fordi de samler inn data. Etter min mening bør skolen ikke forby KI, men legge til rette for at elevene lærer å bruke den kritisk. Det innebærer at lærerne også må få opplæring.',
        ['Chancen und Risiken.', 'Ausdrücke korrekt.', 'Klare Meinung.'], minWords=110)
L.speak('Teknologien innebærer både muligheter og risiko.', 'Die Technologie bringt sowohl Chancen als auch Risiken mit sich.')
L.save()

# ---------------- L03 Prozesse beschreiben ----------------
L = Lesson('B2-M21-L03', 'Slik fungerer det: Prozesse beschreiben',
           ['Technische und natürliche Prozesse Schritt für Schritt beschreiben', 'Mittel und Zweck ausdrücken (ved å, slik at, for å)', 'Das s-Passiv in Prozessbeschreibungen verwenden'], 'B2-M21-L02')
L.rule('B2-prosess', 'Prozesse beschreiben: Mittel, Zweck, Reihenfolge',
       ['Mittel (wie?): ved å + Infinitiv = indem / dadurch, dass. Strøm produseres ved å utnytte vannkraft.',
        'Zweck (wozu?): for å + Infinitiv (um zu) – slik at / så (at) + Satz (sodass, damit). Vannet ledes gjennom rør slik at turbinene begynner å gå.',
        'Reihenfolge: Først … – Deretter / Så … – Når … er …, … – Etter at … har …, … – Til slutt …',
        'In Prozessbeschreibungen steht oft das s-Passiv im Präsens: Vannet samles i en demning. Melken varmes opp. Plasten sorteres.',
        'Bei «når» und «etter at» steht oft Perfekt im Nebensatz: Når vannet har passert turbinen, renner det ut i elva.'],
       table=(['Funktion', 'Ausdruck', 'Beispiel'], [['Mittel', 'ved å', 'ved å brenne gass'], ['Zweck', 'for å', 'for å spare energi'], ['Folge', 'slik at', 'slik at det blir varmt'], ['Reihenfolge', 'deretter', 'Deretter tørkes det.'], ['Abschluss', 'til slutt', 'Til slutt pakkes det.']]),
       ex=[('Norge produserer nesten all strøm ved å utnytte vannkraft.', 'Norwegen produziert fast den gesamten Strom, indem es Wasserkraft nutzt.'),
           ('Vannet samles i en demning høyt oppe i fjellet.', 'Das Wasser wird in einem Stausee hoch oben in den Bergen gesammelt.'),
           ('Det ledes ned gjennom rør, slik at det får stor fart.', 'Es wird durch Rohre hinuntergeleitet, sodass es große Geschwindigkeit bekommt.')],
       mistakes=[('Man sparer energi med å slå av lyset.', 'Man sparer energi ved å slå av lyset.', 'Mittel: ved å.'), ('Vi isolerer huset for at spare energi.', 'Vi isolerer huset for å spare energi.', 'for å + Infinitiv.')])
L.noun('prosess', 'm', 'Prozess, Vorgang', 'prosessen', 'prosesser', 'prosessene', 'Prosessen tar flere uker.', 'Der Vorgang dauert mehrere Wochen.')
L.mass('vannkraft', 'm', 'Wasserkraft', 'Norge er rik på vannkraft.', 'Norwegen ist reich an Wasserkraft.')
L.noun('demning', 'm', 'Staudamm', 'demningen', 'demninger', 'demningene', 'Demningen er 100 meter høy.', 'Der Staudamm ist 100 Meter hoch.')
L.noun('rør', 'n', 'Rohr', 'røret', 'rør', 'rørene', 'Vannet går gjennom et rør.', 'Das Wasser fließt durch ein Rohr.')
L.noun('turbin', 'm', 'Turbine', 'turbinen', 'turbiner', 'turbinene', 'Turbinen driver en generator.', 'Die Turbine treibt einen Generator an.')
L.mass('råstoff', 'n', 'Rohstoff', 'Treet er et viktig råstoff.', 'Holz ist ein wichtiger Rohstoff.')
L.verb('utnytte', 'nutzen, ausnutzen', 'utnytter', 'utnyttet', 'har utnyttet', 'Vi må utnytte ressursene bedre.', 'Wir müssen die Ressourcen besser nutzen.')
L.verb('lede', 'leiten', 'leder', 'ledet', 'har ledet', 'Vannet ledes ned i dalen.', 'Das Wasser wird ins Tal geleitet.')
L.verb('omdanne', 'umwandeln', 'omdanner', 'omdannet', 'har omdannet', 'Generatoren omdanner bevegelse til strøm.', 'Der Generator wandelt Bewegung in Strom um.')
L.verb('sortere', 'sortieren', 'sorterer', 'sorterte', 'har sortert', 'Plasten sorteres maskinelt.', 'Das Plastik wird maschinell sortiert.')
L.verb('smelte', 'schmelzen', 'smelter', 'smeltet', 'har smeltet', 'Plasten smeltes og formes på nytt.', 'Das Plastik wird geschmolzen und neu geformt.')
L.examples([('Først samles avfallet inn fra husholdningene.', 'Zuerst wird der Abfall aus den Haushalten eingesammelt.'),
            ('Deretter sorteres plasten etter type.', 'Danach wird das Plastik nach Sorte sortiert.'),
            ('Når plasten er vasket, smeltes den til små korn.', 'Wenn das Plastik gewaschen ist, wird es zu kleinen Körnern geschmolzen.'),
            ('Til slutt brukes kornene til å lage nye produkter.', 'Schließlich werden die Körner verwendet, um neue Produkte herzustellen.'),
            ('Vi kan redusere avfall ved å kjøpe mindre.', 'Wir können Abfall reduzieren, indem wir weniger kaufen.')])
L.reading('Fra fjell til stikkontakt', [('Nesten 90 prosent av strømmen i Norge kommer fra vannkraft.', 'Fast 90 Prozent des Stroms in Norwegen kommen aus Wasserkraft.'),
                                        ('Først samles regn- og smeltevann i store magasiner bak en demning i fjellet.', 'Zuerst wird Regen- und Schmelzwasser in großen Speichern hinter einem Staudamm im Gebirge gesammelt.'),
                                        ('Deretter ledes vannet ned gjennom tunneler og rør, slik at det får høy fart og stort trykk.', 'Danach wird das Wasser durch Tunnel und Rohre hinuntergeleitet, sodass es hohe Geschwindigkeit und großen Druck bekommt.'),
                                        ('Vannet driver en turbin, og en generator omdanner bevegelsen til elektrisk strøm.', 'Das Wasser treibt eine Turbine an, und ein Generator wandelt die Bewegung in elektrischen Strom um.'),
                                        ('Når vannet har passert turbinen, renner det ut i elva igjen, og strømmen sendes ut i nettet.', 'Wenn das Wasser die Turbine passiert hat, fließt es wieder in den Fluss, und der Strom wird ins Netz geschickt.')],
          [('Wie viel Strom in Norwegen kommt aus Wasserkraft?', ['Fast 90 Prozent', 'Etwa 50 Prozent', '10 Prozent'], 'Fast 90 Prozent'),
           ('Warum wird das Wasser durch Rohre geleitet?', ['Damit es Geschwindigkeit und Druck bekommt', 'Damit es sauber wird', 'Damit es warm wird'], 'Damit es Geschwindigkeit und Druck bekommt'),
           ('Was macht der Generator?', ['Er wandelt Bewegung in Strom um.', 'Er sammelt Wasser.', 'Er reinigt das Wasser.'], 'Er wandelt Bewegung in Strom um.')])
L.cw('Strøm produseres ___ å utnytte vannkraft.', 'Strom wird erzeugt, indem man Wasserkraft nutzt.', ['ved', 'med', 'for'], 'ved', 'B2-prosess')
L.cw('Vi isolerer huset ___ å spare energi.', 'Wir dämmen das Haus, um Energie zu sparen.', ['for', 'ved', 'til'], 'for', 'B2-prosess')
L.cw('Vannet ledes gjennom rør, ___ at det får høy fart.', 'Das Wasser wird durch Rohre geleitet, sodass es hohe Geschwindigkeit bekommt.', ['slik', 'sånne', 'som'], 'slik', 'B2-prosess')
L.cw('Plasten ___ maskinelt.', 'Das Plastik wird maschinell sortiert.', ['sorteres', 'sorterer', 'sortert'], 'sorteres', 'B2-prosess')
L.cw('Generatoren ___ bevegelse til strøm.', 'Der Generator wandelt Bewegung in Strom um.', ['omdanner', 'omdannes', 'omdanne'], 'omdanner', 'B2-prosess')
L.cw('Når vannet ___ passert turbinen, renner det ut i elva.', 'Wenn das Wasser die Turbine passiert hat, fließt es in den Fluss.', ['har', 'er', 'blir'], 'har', 'B2-prosess')
L.build('Zuerst wird der Abfall eingesammelt.', 'Først samles avfallet inn .', ['blir', 'samler'], 'B2-prosess')
L.build('Wir sparen Energie, indem wir das Licht ausschalten.', 'Vi sparer energi ved å slå av lyset .', ['med', 'for'], 'B2-prosess')
L.fix('Man sparer penger med å lage mat selv.', 'Man sparer penger ved å lage mat selv.', 'preposition', 'Mittel: ved å.', 'B2-prosess')
L.fix('Vi sorterer avfallet for at gjenvinne det.', 'Vi sorterer avfallet for å gjenvinne det.', 'word', 'for å + Infinitiv.', 'B2-prosess')
L.fix('Deretter plasten smeltes.', 'Deretter smeltes plasten.', 'order', 'V2: Verb an zweiter Stelle.', 'B2-prosess')
L.tno('Norwegen ist reich an Wasserkraft.', ['Norge er rik på vannkraft.'], 'B2-prosess')
L.tno('Danach wird das Plastik sortiert.', ['Deretter sorteres plasten.', 'Så sorteres plasten.', 'Deretter blir plasten sortert.'], 'B2-prosess')
L.tno('Wir können Abfall reduzieren, indem wir weniger kaufen.', ['Vi kan redusere avfall ved å kjøpe mindre.', 'Vi kan redusere avfallet ved å kjøpe mindre.'], 'B2-prosess')
L.tde('Når plasten er vasket, smeltes den til små korn.', ['Wenn das Plastik gewaschen ist, wird es zu kleinen Körnern geschmolzen.'], 'B2-prosess')
L.word_in('Staudamm', 'demning', None, 'B2-prosess')
L.word_in('umwandeln', 'omdanne', None, 'B2-prosess')
L.word_in('Rohstoff', 'råstoff', None, 'B2-prosess')
L.listen('Wo wird das Wasser gesammelt?', 'Først samles regn- og smeltevann i store magasiner bak en demning i fjellet.', ['Hinter einem Staudamm in den Bergen', 'Im Meer', 'In einem Tank im Haus'], 'Hinter einem Staudamm in den Bergen')
L.listen('Was passiert zuletzt mit dem Plastik?', 'Til slutt brukes kornene til å lage nye produkter.', ['Neue Produkte werden hergestellt.', 'Es wird verbrannt.', 'Es wird ins Meer geworfen.'], 'Neue Produkte werden hergestellt.')
L.dict('Norge produserer nesten all strøm ved å utnytte vannkraft.', 'Norwegen produziert fast den gesamten Strom, indem es Wasserkraft nutzt.')
L.dict('Deretter ledes vannet ned gjennom rør.', 'Danach wird das Wasser durch Rohre hinuntergeleitet.')
L.describe('Beschreibe einen Prozess, den du gut kennst (z. B. wie Brot gebacken, Kaffee hergestellt oder Papier recycelt wird), in 80–100 Wörtern. Verwende s-Passiv und Reihenfolgewörter.',
           ['først', 'deretter', 'når … har', 'ved å', 'slik at', 'til slutt'],
           'Papir gjenvinnes i flere trinn. Først samles papiret inn fra husholdninger og bedrifter. Deretter fraktes det til en fabrikk, der det sorteres etter kvalitet. Så blandes papiret med vann, slik at fibrene løses opp og det blir en grøt. Blekket fjernes ved å blåse luft gjennom blandingen. Når massen har blitt renset, presses den ut i tynne lag og tørkes. Til slutt rulles det nye papiret opp og sendes til kunder. Slik kan papirfibrene brukes opptil sju ganger.',
           ['Logische Reihenfolge.', 's-Passiv.', 'Mittel und Zweck korrekt.'])
L.speak('Først samles vannet i en demning, deretter ledes det ned gjennom rør.', 'Zuerst wird das Wasser in einem Staudamm gesammelt, dann wird es durch Rohre hinuntergeleitet.')
L.save()
