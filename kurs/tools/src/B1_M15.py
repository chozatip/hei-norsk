import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 synes, tro, mene ----------------
L = Lesson('B1-M15-L01', 'Jeg synes, jeg tror, jeg mener',
           ['Die Meinungsverben synes, tro, mene und tenke genau unterscheiden', 'Die eigene Meinung höflich und klar ausdrücken', 'Nach der Meinung anderer fragen'], 'B1-M14-L03')
L.rule('B1-mene-synes-tro', 'synes – tro – mene – tenke',
       ['synes = persönlicher Eindruck, Geschmack, Erfahrung: Jeg synes filmen var kjedelig. (Ich habe ihn gesehen.)',
        'tro = vermuten, etwas nicht sicher wissen: Jeg tror det blir regn i morgen. Auch: glauben (religiös): Hun tror på Gud.',
        'mene = eine begründete Meinung, oft zu gesellschaftlichen Fragen: Jeg mener at skolemat bør være gratis.',
        'tenke = denken (Denkprozess), «tenke på» = an etwas denken. NICHT für Meinungen: *Jeg tenker at … klingt englisch; besser: Jeg synes/mener at …',
        'Fragen: Hva synes du om …? – Hva mener du om …? – Hva tror du? (Vermutung)',
        'Verneinung: Jeg synes ikke at … / Jeg tror ikke at … (ikke steht nach dem Meinungsverb).'],
       table=(['Verb', 'Bedeutung', 'Beispiel'], [['synes', 'finden (Eindruck)', 'Jeg synes maten er god.'], ['tro', 'glauben, vermuten', 'Jeg tror han kommer.'], ['mene', 'der Meinung sein', 'Jeg mener at bompenger er rettferdig.'], ['tenke', 'denken, nachdenken', 'Jeg tenker på deg.']]),
       ex=[('Hva synes du om den nye kafeen?', 'Wie findest du das neue Café?'), ('Jeg tror ikke at bussen kommer i tide.', 'Ich glaube nicht, dass der Bus pünktlich kommt.'), ('Jeg mener at alle bør ha rett til barnehageplass.', 'Ich bin der Meinung, dass alle ein Recht auf einen Kindergartenplatz haben sollten.')],
       mistakes=[('Jeg tror filmen var kjedelig. (gesehen)', 'Jeg synes filmen var kjedelig.', 'Eigener Eindruck → synes.'), ('Jeg synes det blir regn.', 'Jeg tror det blir regn.', 'Vermutung → tro.'), ('Jeg tenker at det er bra.', 'Jeg synes/mener at det er bra.', 'tenke nicht für Meinungen.')])
L.verb('synes', 'finden, meinen (Eindruck)', 'synes', 'syntes', 'har syntes', 'Jeg synes boka er spennende.', 'Ich finde das Buch spannend.')
L.verb('tro', 'glauben, vermuten', 'tror', 'trodde', 'har trodd', 'Jeg tror hun er syk.', 'Ich glaube, sie ist krank.')
L.verb('mene', 'meinen, der Meinung sein', 'mener', 'mente', 'har ment', 'Hva mener du om saken?', 'Was meinst du zu der Sache?')
L.verb('tenke', 'denken', 'tenker', 'tenkte', 'har tenkt', 'Jeg tenker ofte på familien min.', 'Ich denke oft an meine Familie.')
L.noun('mening', 'm', 'Meinung; Sinn', 'meningen', 'meninger', 'meningene', 'Alle har rett til å si sin mening.', 'Alle haben das Recht, ihre Meinung zu sagen.')
L.noun('synspunkt', 'n', 'Standpunkt, Sichtweise', 'synspunktet', 'synspunkter', 'synspunktene', 'Det er et interessant synspunkt.', 'Das ist ein interessanter Standpunkt.')
L.noun('inntrykk', 'n', 'Eindruck', 'inntrykket', 'inntrykk', 'inntrykkene', 'Jeg fikk et godt inntrykk av henne.', 'Ich habe einen guten Eindruck von ihr bekommen.')
L.phrase('etter min mening', 'meiner Meinung nach', 'Etter min mening er prisen for høy.', 'Meiner Meinung nach ist der Preis zu hoch.')
L.phrase('slik jeg ser det', 'so wie ich das sehe', 'Slik jeg ser det, har begge rett.', 'So wie ich das sehe, haben beide recht.')
L.phrase('jeg har inntrykk av at', 'ich habe den Eindruck, dass', 'Jeg har inntrykk av at han er stresset.', 'Ich habe den Eindruck, dass er gestresst ist.')
L.examples([('Jeg syntes konserten var litt for lang.', 'Ich fand das Konzert etwas zu lang.'), ('Tror du det blir snø til jul?', 'Glaubst du, dass es zu Weihnachten Schnee gibt?'),
            ('Mange mener at det er for dyrt å bo i Oslo.', 'Viele sind der Meinung, dass es zu teuer ist, in Oslo zu wohnen.'), ('Jeg har tenkt mye på det du sa.', 'Ich habe viel über das nachgedacht, was du gesagt hast.'), ('Etter min mening burde butikkene være åpne på søndager.', 'Meiner Meinung nach sollten die Geschäfte sonntags geöffnet sein.')])
L.dialog('Etter kinoen', 'Zwei Freunde haben gerade einen Film gesehen.', ('Sigrid', 'Ahmed'), [
    ('A', 'Hva syntes du om filmen?', 'Wie fandest du den Film?'),
    ('B', 'Jeg syntes den var spennende, men slutten var litt rar.', 'Ich fand ihn spannend, aber das Ende war etwas seltsam.'),
    ('A', 'Enig. Jeg tror de skal lage en oppfølger.', 'Einverstanden. Ich glaube, sie werden eine Fortsetzung drehen.'),
    ('B', 'Det tror jeg også. Men jeg mener at filmer generelt er blitt for lange.', 'Das glaube ich auch. Aber ich bin der Meinung, dass Filme allgemein zu lang geworden sind.'),
    ('A', 'Slik jeg ser det, er to timer helt greit.', 'So wie ich das sehe, sind zwei Stunden völlig in Ordnung.'),
    ('B', 'Kanskje. Jeg må tenke litt på det.', 'Vielleicht. Ich muss ein bisschen darüber nachdenken.')])
L.cw('Hva ___ du om maten? Smakte den godt?', 'Wie findest du das Essen? Hat es gut geschmeckt?', ['synes', 'tror', 'tenker'], 'synes', 'B1-mene-synes-tro')
L.cw('Jeg ___ det blir regn i morgen.', 'Ich glaube, es regnet morgen.', ['tror', 'synes', 'tenker'], 'tror', 'B1-mene-synes-tro')
L.cw('Partiet ___ at skatten bør senkes.', 'Die Partei ist der Meinung, dass die Steuer gesenkt werden sollte.', ['mener', 'synes', 'tenker'], 'mener', 'B1-mene-synes-tro')
L.cw('Jeg ___ ofte på barndommen min.', 'Ich denke oft an meine Kindheit.', ['tenker', 'synes', 'mener'], 'tenker', 'B1-mene-synes-tro')
L.cw('Jeg ___ konserten var fantastisk!', 'Ich fand das Konzert fantastisch!', ['syntes', 'trodde', 'tenkte'], 'syntes', 'B1-mene-synes-tro')
L.cw('Hun ___ ikke at han kommer.', 'Sie glaubt nicht, dass er kommt.', ['tror', 'synes', 'tenker'], 'tror', 'B1-mene-synes-tro')
L.pick('Du hast das Buch gelesen und es hat dir gefallen. Was sagst du?', ['Jeg synes boka er god.', 'Jeg tror boka er god.', 'Jeg tenker boka er god.'], 'Jeg synes boka er god.', prompt='Situation', rule='B1-mene-synes-tro')
L.pick('Du weißt es nicht sicher, aber vermutlich ist der Laden zu.', ['Jeg tror butikken er stengt.', 'Jeg synes butikken er stengt.', 'Jeg mener butikken er stengt.'], 'Jeg tror butikken er stengt.', prompt='Situation', rule='B1-mene-synes-tro')
L.fix('Jeg tenker at det er en god idé.', ['Jeg synes at det er en god idé.', 'Jeg synes det er en god idé.', 'Jeg mener at det er en god idé.'], 'word', 'tenke nicht für Meinungen.', 'B1-mene-synes-tro')
L.fix('Jeg synes ikke at hun kommer i dag, hun er syk.', ['Jeg tror ikke at hun kommer i dag, hun er syk.', 'Jeg tror ikke hun kommer i dag, hun er syk.'], 'word', 'Vermutung → tro.', 'B1-mene-synes-tro')
L.vconj('synes – Präteritum', 'unregelmäßig', ['syntes'], 'B1-mene-synes-tro')
L.vconj('tro – Präteritum', 'regelmäßig', ['trodde'], 'B1-mene-synes-tro')
L.vconj('mene – Präteritum', 'regelmäßig', ['mente'], 'B1-mene-synes-tro')
L.neg('Jeg synes at filmen er god.', ['Jeg synes ikke at filmen er god.', 'Jeg synes ikke filmen er god.'], 'B1-mene-synes-tro')
L.tno('Wie findest du die neue Wohnung?', ['Hva synes du om den nye leiligheten?'], 'B1-mene-synes-tro')
L.tno('Ich glaube, er hat recht.', ['Jeg tror han har rett.', 'Jeg tror at han har rett.'], 'B1-mene-synes-tro')
L.tno('Meiner Meinung nach ist das zu teuer.', ['Etter min mening er det for dyrt.', 'Etter min mening er dette for dyrt.'], 'B1-mene-synes-tro')
L.tde('Jeg har inntrykk av at han er stresset.', ['Ich habe den Eindruck, dass er gestresst ist.', 'Ich habe den Eindruck, er ist gestresst.'], 'B1-mene-synes-tro')
L.word_in('Standpunkt', 'synspunkt', None, 'B1-mene-synes-tro')
L.word_in('Eindruck', 'inntrykk', None, 'B1-mene-synes-tro')
L.listen('Was hält Ahmed vom Ende des Films?', 'Jeg syntes den var spennende, men slutten var litt rar.', ['Etwas seltsam', 'Sehr gut', 'Zu kurz'], 'Etwas seltsam')
L.listen('Was glaubt Sigrid?', 'Jeg tror de skal lage en oppfølger.', ['Es gibt eine Fortsetzung.', 'Der Film war zu lang.', 'Der Film war schlecht.'], 'Es gibt eine Fortsetzung.')
L.dict('Hva syntes du om filmen?', 'Wie fandest du den Film?')
L.dict('Etter min mening burde butikkene være åpne på søndager.', 'Meiner Meinung nach sollten die Geschäfte sonntags geöffnet sein.')
L.open('Beantworte die Fragen mit je einem Satz und benutze das passende Verb (synes, tro, mene): 1. Wie findest du dein Wohnviertel? 2. Wird es morgen regnen? 3. Sollte der öffentliche Verkehr kostenlos sein? 4. Woran denkst du oft? 5. Welchen Eindruck hast du von Norwegern?',
       ['synes', 'tror', 'mener', 'tenker', 'inntrykk'],
       '1. Jeg synes nabolaget mitt er rolig og fint. 2. Jeg tror ikke det blir regn, værmeldingen sier sol. 3. Jeg mener at kollektivtrafikken bør være gratis, fordi det er bra for miljøet. 4. Jeg tenker ofte på familien min i Tyskland. 5. Jeg har inntrykk av at nordmenn er reserverte i begynnelsen, men veldig hjelpsomme.',
       ['Richtiges Meinungsverb.', 'Wortstellung nach dem Meinungsverb.'])
L.speak('Jeg synes filmen var bra, men jeg tror ikke at den vinner en pris.', 'Ich fand den Film gut, aber ich glaube nicht, dass er einen Preis gewinnt.')
L.save()

# ---------------- L02 Argumentieren ----------------
L = Lesson('B1-M15-L02', 'For og imot: argumentere',
           ['Argumente ordnen (for det første, dessuten, til slutt)', 'Vor- und Nachteile abwägen (på den ene siden – på den andre siden)', 'Eine Schlussfolgerung formulieren'], 'B1-M15-L01')
L.rule('B1-argumentasjon', 'Argumente strukturieren',
       ['Aufzählen: For det første … For det andre … Dessuten … (außerdem) I tillegg … (zusätzlich) Til slutt … (schließlich)',
        'Abwägen: På den ene siden … På den andre siden … – Fordelen er at … Ulempen er at …',
        'Begründen: fordi / siden + Nebensatz; på grunn av + Substantiv; Grunnen er at …',
        'Schließen: Derfor mener jeg at … – Alt i alt … (alles in allem) – Konklusjonen min er at …',
        'Achtung V2: Steht ein Satzadverbial wie «For det første» oder «Dessuten» am Anfang, folgt sofort das Verb: Dessuten ER det billig. Ausnahme: «Fordelen er at …» ist ein ganzer Satz.'],
       table=(['Funktion', 'Norwegisch', 'Deutsch'], [['Start', 'For det første', 'Erstens'], ['Ergänzung', 'Dessuten / I tillegg', 'Außerdem / Zusätzlich'], ['Kontrast', 'På den andre siden', 'Andererseits'], ['Vorteil', 'Fordelen er at …', 'Der Vorteil ist, dass …'], ['Nachteil', 'Ulempen er at …', 'Der Nachteil ist, dass …'], ['Schluss', 'Alt i alt', 'Alles in allem']]),
       ex=[('For det første er det billigere å sykle.', 'Erstens ist es billiger, Rad zu fahren.'), ('Dessuten er det bra for helsa.', 'Außerdem ist es gut für die Gesundheit.'), ('Alt i alt mener jeg at fordelene er størst.', 'Alles in allem bin ich der Meinung, dass die Vorteile überwiegen.')],
       mistakes=[('Dessuten det er billig.', 'Dessuten er det billig.', 'V2: Verb an zweiter Stelle.'), ('For det første jeg vil si …', 'For det første vil jeg si …', 'V2.'), ('På grunn av det er dyrt …', 'Fordi det er dyrt …', 'på grunn av + Substantiv, fordi + Satz.')])
L.noun('fordel', 'm', 'Vorteil', 'fordelen', 'fordeler', 'fordelene', 'Det har mange fordeler å bo på landet.', 'Es hat viele Vorteile, auf dem Land zu wohnen.')
L.noun('ulempe', 'm', 'Nachteil', 'ulempen', 'ulemper', 'ulempene', 'Ulempen er at det tar lang tid.', 'Der Nachteil ist, dass es lange dauert.')
L.noun('argument', 'n', 'Argument', 'argumentet', 'argumenter', 'argumentene', 'Det er et sterkt argument.', 'Das ist ein starkes Argument.')
L.noun('konklusjon', 'm', 'Schlussfolgerung', 'konklusjonen', 'konklusjoner', 'konklusjonene', 'Hva er konklusjonen din?', 'Was ist deine Schlussfolgerung?')
L.phrase('for det første', 'erstens', 'For det første er det for dyrt.', 'Erstens ist es zu teuer.')
L.phrase('dessuten', 'außerdem', 'Dessuten har jeg ikke tid.', 'Außerdem habe ich keine Zeit.')
L.phrase('i tillegg', 'zusätzlich, darüber hinaus', 'I tillegg må vi betale for parkering.', 'Zusätzlich müssen wir fürs Parken bezahlen.')
L.phrase('på den ene siden', 'einerseits', 'På den ene siden er byen spennende.', 'Einerseits ist die Stadt spannend.')
L.phrase('på den andre siden', 'andererseits', 'På den andre siden er den dyr.', 'Andererseits ist sie teuer.')
L.phrase('alt i alt', 'alles in allem', 'Alt i alt var det en fin tur.', 'Alles in allem war es ein schöner Ausflug.')
L.examples([('For det første sparer man penger, og for det andre sparer man tid.', 'Erstens spart man Geld, und zweitens spart man Zeit.'), ('På den ene siden vil jeg bo i byen, på den andre siden elsker jeg naturen.', 'Einerseits möchte ich in der Stadt wohnen, andererseits liebe ich die Natur.'),
            ('Fordelen med hjemmekontor er at man slipper å pendle.', 'Der Vorteil des Homeoffice ist, dass man nicht pendeln muss.'), ('Ulempen er at man kan bli ensom.', 'Der Nachteil ist, dass man einsam werden kann.'), ('Alt i alt tror jeg at en blanding er best.', 'Alles in allem glaube ich, dass eine Mischung am besten ist.')])
L.reading('Hjemmekontor – ja eller nei?', [('Etter pandemien jobber mange nordmenn hjemmefra en eller to dager i uka.', 'Nach der Pandemie arbeiten viele Norweger ein oder zwei Tage pro Woche von zu Hause.'),
                                         ('På den ene siden sparer de tid fordi de slipper å pendle, og mange sier at de får mer gjort.', 'Einerseits sparen sie Zeit, weil sie nicht pendeln müssen, und viele sagen, dass sie mehr schaffen.'),
                                         ('Dessuten blir det mindre trafikk og mindre forurensning.', 'Außerdem gibt es weniger Verkehr und weniger Umweltverschmutzung.'),
                                         ('På den andre siden savner mange kollegaene sine, og noen synes det er vanskelig å skille mellom jobb og fritid.', 'Andererseits vermissen viele ihre Kollegen, und manche finden es schwierig, zwischen Arbeit und Freizeit zu trennen.'),
                                         ('Alt i alt ser det ut til at de fleste foretrekker en blanding av kontor og hjemmekontor.', 'Alles in allem scheint es, dass die meisten eine Mischung aus Büro und Homeoffice bevorzugen.')],
          [('Wie oft arbeiten viele von zu Hause?', ['Ein bis zwei Tage pro Woche', 'Jeden Tag', 'Nie'], 'Ein bis zwei Tage pro Woche'),
           ('Welcher Vorteil wird NICHT genannt?', ['Höheres Gehalt', 'Weniger Verkehr', 'Zeitersparnis'], 'Höheres Gehalt'),
           ('Was bevorzugen die meisten?', ['Eine Mischung', 'Nur Büro', 'Nur Homeoffice'], 'Eine Mischung')])
L.cw('___ er det billigere å sykle.', 'Erstens ist es billiger, Rad zu fahren.', ['For det første', 'Først og fremst at', 'Til slutt'], 'For det første', 'B1-argumentasjon')
L.cw('___ er det bra for helsa.', 'Außerdem ist es gut für die Gesundheit.', ['Dessuten', 'Derimot', 'Selv om'], 'Dessuten', 'B1-argumentasjon')
L.cw('På den ene siden er det praktisk, på den ___ siden er det dyrt.', 'Einerseits ist es praktisch, andererseits ist es teuer.', ['andre', 'annen', 'neste'], 'andre', 'B1-argumentasjon')
L.cw('___ er at man kan bli ensom.', 'Der Nachteil ist, dass man einsam werden kann.', ['Ulempen', 'Fordelen', 'Argumentet'], 'Ulempen', 'B1-argumentasjon')
L.cw('___ var det en vellykket dag.', 'Alles in allem war es ein gelungener Tag.', ['Alt i alt', 'I tillegg', 'For det første'], 'Alt i alt', 'B1-argumentasjon')
L.build('Außerdem ist es billig.', 'Dessuten er det billig .', ['det er'], 'B1-argumentasjon')
L.build('Erstens möchte ich etwas sagen.', 'For det første vil jeg si noe .', ['jeg vil'], 'B1-argumentasjon')
L.build('Alles in allem bin ich zufrieden.', 'Alt i alt er jeg fornøyd .', ['jeg er'], 'B1-argumentasjon')
L.fix('Dessuten det er bra for miljøet.', 'Dessuten er det bra for miljøet.', 'order', 'V2: Verb an zweiter Stelle.', 'B1-argumentasjon')
L.fix('I tillegg vi må betale for parkering.', 'I tillegg må vi betale for parkering.', 'order', 'V2.', 'B1-argumentasjon')
L.fix('På den ene siden det er spennende.', 'På den ene siden er det spennende.', 'order', 'V2.', 'B1-argumentasjon')
L.gap('Vi tok bussen ___ snøstormen.', 'Wir nahmen wegen des Schneesturms den Bus.', 'på grunn av', 'B1-argumentasjon')
L.gap('Vi tok bussen ___ det snødde så mye.', 'Wir nahmen den Bus, weil es so viel schneite.', ['fordi', 'siden'], 'B1-argumentasjon')
L.tno('Der Vorteil ist, dass man Zeit spart.', ['Fordelen er at man sparer tid.', 'Fordelen er at en sparer tid.'], 'B1-argumentasjon')
L.tno('Andererseits ist es teuer.', ['På den andre siden er det dyrt.'], 'B1-argumentasjon')
L.tno('Zusätzlich müssen wir parken.', ['I tillegg må vi parkere.'], 'B1-argumentasjon')
L.tde('Alt i alt tror jeg at en blanding er best.', ['Alles in allem glaube ich, dass eine Mischung am besten ist.'], 'B1-argumentasjon')
L.word_in('Vorteil', 'fordel', None, 'B1-argumentasjon')
L.word_in('Nachteil', 'ulempe', None, 'B1-argumentasjon')
L.listen('Warum sparen sie Zeit?', 'De sparer tid fordi de slipper å pendle.', ['Sie müssen nicht pendeln.', 'Sie arbeiten weniger.', 'Sie haben ein Auto.'], 'Sie müssen nicht pendeln.')
L.listen('Was vermissen viele?', 'På den andre siden savner mange kollegaene sine.', ['Ihre Kollegen', 'Ihr Büro', 'Die Kantine'], 'Ihre Kollegen')
L.dict('Fordelen med hjemmekontor er at man slipper å pendle.', 'Der Vorteil des Homeoffice ist, dass man nicht pendeln muss.')
L.dict('Dessuten blir det mindre trafikk.', 'Außerdem gibt es weniger Verkehr.')
L.essay('Auto oder öffentlicher Verkehr in der Stadt? Schreibe einen argumentierenden Text (100–120 Wörter) mit Einleitung, Vor- und Nachteilen und Schluss. Benutze mindestens fünf Strukturwörter der Lektion.',
        ['for det første', 'dessuten', 'på den ene siden', 'på den andre siden', 'alt i alt'],
        'Mange bruker bil i byen hver dag, men er det lurt? På den ene siden er bilen praktisk. Man kommer seg raskt fra dør til dør, og det er lett å frakte tunge ting. På den andre siden er det mange ulemper. For det første er det dyrt med bompenger og parkering. For det andre skaper bilene kø og forurensning. Dessuten er kollektivtrafikken i de fleste norske byer god og går ofte. I tillegg får man litt mosjon når man går til holdeplassen. Alt i alt mener jeg at man bør la bilen stå i byen og heller ta buss, trikk eller sykkel.',
        ['Klare Struktur.', 'V2 nach Strukturwörtern.', 'Begründungen.'], minWords=100)
L.speak('For det første er det billigere, og dessuten er det bra for miljøet.', 'Erstens ist es billiger, und außerdem ist es gut für die Umwelt.')
L.save()

# ---------------- L03 Leserbrief ----------------
L = Lesson('B1-M15-L03', 'Et leserinnlegg: Meinung schriftlich',
           ['Einen Leserbrief (leserinnlegg) aufbauen', 'Satzadverbien (kanskje, egentlig, faktisk, absolutt) richtig stellen', 'Meinungen verstärken und abschwächen'], 'B1-M15-L02')
L.rule('B1-meningsadverb', 'Meinung verstärken und abschwächen',
       ['Verstärken: absolutt, helt, virkelig, faktisk (tatsächlich), utvilsomt (zweifellos): Det er absolutt nødvendig.',
        'Abschwächen: kanskje, egentlig (eigentlich), nok (wohl), muligens, på en måte (irgendwie): Det er nok for sent.',
        'Stellung im Hauptsatz: nach dem finiten Verb, vor ikke: Jeg er faktisk ikke enig. – Jeg har egentlig aldri likt det.',
        'Stellung im Nebensatz: VOR dem finiten Verb: … at jeg egentlig ikke liker det. … fordi det nok blir dyrt.',
        'Leserinnlegg: Überschrift, These (Jeg mener at …), 2–3 Argumente, Gegenargument (Noen vil kanskje si at …, men …), Schluss/Aufforderung (Derfor bør kommunen …), Name.'],
       table=(['Satzart', 'Wortstellung', 'Beispiel'], [['Hauptsatz', 'Verb – Adverb – ikke', 'Det er egentlig ikke dyrt.'], ['Inversion', 'Verb – Subjekt – Adverb', 'I dag er det faktisk sol.'], ['Nebensatz', 'Subjekt – Adverb – ikke – Verb', '… at det egentlig ikke er dyrt.']]),
       ex=[('Jeg er faktisk helt enig.', 'Ich bin tatsächlich völlig einverstanden.'), ('Det er nok for sent å endre planen.', 'Es ist wohl zu spät, den Plan zu ändern.'), ('Jeg tror at mange egentlig ikke vet hva saken handler om.', 'Ich glaube, dass viele eigentlich nicht wissen, worum es geht.')],
       mistakes=[('Jeg faktisk er enig.', 'Jeg er faktisk enig.', 'Adverb nach dem Verb im Hauptsatz.'), ('… at det er egentlig ikke dyrt.', '… at det egentlig ikke er dyrt.', 'Nebensatz: Adverb vor dem Verb.'), ('Det er ikke nok dyrt.', 'Det er nok ikke dyrt.', 'nok vor ikke.')])
L.word('faktisk', 'tatsächlich, eigentlich', 'adv', 'Det var faktisk ganske morsomt.', 'Es war tatsächlich ziemlich lustig.')
L.word('egentlig', 'eigentlich', 'adv', 'Jeg skulle egentlig jobbe i dag.', 'Ich sollte eigentlich heute arbeiten.')
L.word('absolutt', 'absolut, unbedingt', 'adv', 'Du må absolutt se den filmen.', 'Du musst den Film unbedingt sehen.')
L.word('utvilsomt', 'zweifellos', 'adv', 'Det er utvilsomt den beste løsningen.', 'Das ist zweifellos die beste Lösung.')
L.word('muligens', 'möglicherweise', 'adv', 'Det kan muligens bli forsinket.', 'Es kann möglicherweise verspätet sein.')
L.noun('leserinnlegg', 'n', 'Leserbrief', 'leserinnlegget', 'leserinnlegg', 'leserinnleggene', 'Hun skrev et leserinnlegg i lokalavisa.', 'Sie schrieb einen Leserbrief in der Lokalzeitung.')
L.noun('kommune', 'm', 'Gemeinde', 'kommunen', 'kommuner', 'kommunene', 'Kommunen har vedtatt å legge ned skolen.', 'Die Gemeinde hat beschlossen, die Schule zu schließen.')
L.verb('legge ned', 'schließen, stilllegen', 'legger ned', 'la ned', 'har lagt ned', 'Banken la ned filialen.', 'Die Bank schloss die Filiale.')
L.verb('vedta', 'beschließen', 'vedtar', 'vedtok', 'har vedtatt', 'Stortinget vedtok loven.', 'Das Parlament beschloss das Gesetz.')
L.noun('innbygger', 'm', 'Einwohner(in)', 'innbyggeren', 'innbyggere', 'innbyggerne', 'Kommunen har 5000 innbyggere.', 'Die Gemeinde hat 5000 Einwohner.')
L.examples([('Jeg har egentlig aldri tenkt over det.', 'Ich habe eigentlich nie darüber nachgedacht.'), ('Det blir nok vanskelig å finne en løsning.', 'Es wird wohl schwierig, eine Lösung zu finden.'),
            ('Mange innbyggere er faktisk imot planen.', 'Viele Einwohner sind tatsächlich gegen den Plan.'), ('Jeg håper at kommunen virkelig lytter til oss.', 'Ich hoffe, dass die Gemeinde wirklich auf uns hört.'), ('Noen vil kanskje si at det er for dyrt, men jeg er uenig.', 'Manche werden vielleicht sagen, dass es zu teuer ist, aber ich bin anderer Meinung.')])
L.reading('Leserinnlegg: Ikke legg ned skolen vår!', [('Kommunen vil legge ned Bakken skole for å spare penger.', 'Die Gemeinde will die Bakken-Schule schließen, um Geld zu sparen.'),
                                                       ('Jeg mener at dette er en stor feil.', 'Ich bin der Meinung, dass das ein großer Fehler ist.'),
                                                       ('For det første må barna da ta buss i nesten en time hver vei.', 'Erstens müssen die Kinder dann fast eine Stunde pro Strecke Bus fahren.'),
                                                       ('Dessuten er skolen et viktig møtested for hele bygda.', 'Außerdem ist die Schule ein wichtiger Treffpunkt für das ganze Dorf.'),
                                                       ('Noen vil kanskje si at kommunen ikke har råd, men en levende bygd er faktisk verdt mer enn noen millioner.', 'Manche werden vielleicht sagen, dass die Gemeinde es sich nicht leisten kann, aber ein lebendiges Dorf ist tatsächlich mehr wert als ein paar Millionen.'),
                                                       ('Derfor ber jeg politikerne om å tenke seg om en gang til. – Kari Nilsen, mor til to', 'Deshalb bitte ich die Politiker, es sich noch einmal zu überlegen. – Kari Nilsen, Mutter von zwei Kindern')],
          [('Warum will die Gemeinde die Schule schließen?', ['Um Geld zu sparen', 'Weil zu wenige Kinder da sind', 'Wegen eines Neubaus'], 'Um Geld zu sparen'),
           ('Wie lange müssten die Kinder Bus fahren?', ['Fast eine Stunde pro Strecke', 'Zehn Minuten', 'Zwei Stunden'], 'Fast eine Stunde pro Strecke'),
           ('Welches Gegenargument nennt Kari?', ['Die Gemeinde kann es sich nicht leisten.', 'Die Schule ist zu alt.', 'Die Lehrer wollen umziehen.'], 'Die Gemeinde kann es sich nicht leisten.')])
L.cw('Jeg er ___ helt enig med deg.', 'Ich bin tatsächlich völlig einverstanden mit dir.', ['faktisk', 'fakta', 'faktum'], 'faktisk', 'B1-meningsadverb')
L.cw('Du må ___ se den utstillingen!', 'Du musst diese Ausstellung unbedingt sehen!', ['absolutt', 'muligens', 'egentlig'], 'absolutt', 'B1-meningsadverb')
L.cw('Det blir ___ for sent nå.', 'Es wird jetzt wohl zu spät.', ['nok', 'absolutt', 'utvilsomt'], 'nok', 'B1-meningsadverb')
L.cw('Kommunen vil legge ___ skolen.', 'Die Gemeinde will die Schule schließen.', ['ned', 'av', 'opp'], 'ned', 'B1-meningsadverb')
L.build('Ich bin eigentlich nicht müde.', 'Jeg er egentlig ikke trøtt .', ['ikke egentlig'], 'B1-meningsadverb')
L.build('…, dass er eigentlich nicht kommt.', 'at han egentlig ikke kommer', ['kommer egentlig'], 'B1-meningsadverb')
L.build('…, weil es wohl teuer wird.', 'fordi det nok blir dyrt', ['blir nok'], 'B1-meningsadverb')
L.fix('Jeg faktisk liker vinteren.', 'Jeg liker faktisk vinteren.', 'order', 'Hauptsatz: Adverb nach dem Verb.', 'B1-meningsadverb')
L.fix('Jeg tror at hun er egentlig ikke sint.', 'Jeg tror at hun egentlig ikke er sint.', 'order', 'Nebensatz: Adverb vor dem Verb.', 'B1-meningsadverb')
L.fix('Det er ikke nok mulig.', 'Det er nok ikke mulig.', 'order', 'nok vor ikke.', 'B1-meningsadverb')
L.fix('Han sa at han kommer kanskje.', 'Han sa at han kanskje kommer.', 'order', 'Nebensatz: Adverb vor dem Verb.', 'B1-meningsadverb')
L.tno('Ich habe eigentlich keine Zeit.', ['Jeg har egentlig ikke tid.'], 'B1-meningsadverb')
L.tno('Das ist zweifellos die beste Lösung.', ['Det er utvilsomt den beste løsningen.'], 'B1-meningsadverb')
L.tno('Ich glaube, dass sie eigentlich nicht kommen will.', ['Jeg tror at hun egentlig ikke vil komme.', 'Jeg tror hun egentlig ikke vil komme.'], 'B1-meningsadverb')
L.tde('Noen vil kanskje si at det er for dyrt, men jeg er uenig.', ['Manche werden vielleicht sagen, dass es zu teuer ist, aber ich bin anderer Meinung.', 'Manche werden vielleicht sagen, es sei zu teuer, aber ich bin anderer Meinung.'], 'B1-meningsadverb')
L.word_in('Leserbrief', 'leserinnlegg', None, 'B1-meningsadverb')
L.word_in('Einwohner', 'innbygger', None, 'B1-meningsadverb')
L.word_in('beschließen', 'vedta', None, 'B1-meningsadverb')
L.listen('Was ist die Schule für das Dorf?', 'Dessuten er skolen et viktig møtested for hele bygda.', ['Ein wichtiger Treffpunkt', 'Ein altes Gebäude', 'Ein großer Arbeitgeber'], 'Ein wichtiger Treffpunkt')
L.listen('Worum bittet Kari die Politiker?', 'Derfor ber jeg politikerne om å tenke seg om en gang til.', ['Es sich noch einmal zu überlegen', 'Mehr Geld zu geben', 'Zurückzutreten'], 'Es sich noch einmal zu überlegen')
L.dict('Jeg mener at dette er en stor feil.', 'Ich bin der Meinung, dass das ein großer Fehler ist.')
L.dict('Mange innbyggere er faktisk imot planen.', 'Viele Einwohner sind tatsächlich gegen den Plan.')
L.letter('Die Gemeinde will die Öffnungszeiten der Bibliothek kürzen (nur noch drei Tage pro Woche). Schreibe einen Leserbrief (100–130 Wörter): Überschrift, deine Meinung, zwei bis drei Argumente, ein Gegenargument mit Antwort, eine Aufforderung. Benutze mindestens drei Satzadverbien (faktisk, egentlig, absolutt, nok …).',
           ['jeg mener at', 'for det første', 'dessuten', 'noen vil kanskje si', 'faktisk', 'derfor'],
           'Biblioteket må være åpent!\n\nKommunen har vedtatt at biblioteket bare skal være åpent tre dager i uka. Jeg mener at dette er en dårlig beslutning. For det første er biblioteket faktisk det eneste stedet i byen der man kan være uten å betale. Mange studenter og eldre bruker det hver dag. Dessuten tilbyr biblioteket norskkurs og leksehjelp, som er absolutt nødvendig for mange innvandrere. Noen vil kanskje si at kommunen må spare penger, og det er nok riktig. Men det finnes andre steder å spare. Et bibliotek er egentlig en investering i fremtiden. Derfor ber jeg politikerne om å finne en annen løsning.\n\nMaria Schulz, innbygger og bibliotekbruker',
           ['Aufbau eines Leserbriefs.', 'Adverbstellung korrekt.', 'Gegenargument behandelt.'], minWords=100)
L.speak('Jeg er faktisk ikke enig, fordi det nok blir for dyrt.', 'Ich bin tatsächlich nicht einverstanden, weil es wohl zu teuer wird.')
L.save()
