import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Zusammenfassung ----------------
L = Lesson('B2-M29-L01', 'Sammendrag: Sachtexte zusammenfassen',
           ['Einen Sachtext in eigenen Worten zusammenfassen', 'Hauptaussagen von Details unterscheiden', 'Mit Redemitteln die Quelle markieren (Artikkelen handler om …, Forfatteren peker på …)'], 'B2-M28-L03')
L.rule('B2-sammendrag', 'Regeln für eine Zusammenfassung',
       ['Ein sammendrag ist kurz (etwa ein Viertel bis ein Drittel des Originals), sachlich und in eigenen Worten.',
        'Einleitungssatz: Artikkelen «…» av … (navn), publisert i … (dato), handler om … – Teksten tar opp … (behandelt)',
        'Hauptaussagen wiedergeben: Forfatteren hevder / mener / peker på at … (weist darauf hin) – Ifølge artikkelen … – Hovedpoenget er at … – Videre skriver hun at … – Avslutningsvis konkluderer forfatteren med at …',
        'Zeit: Präsens (Forfatteren skriver …), auch wenn der Text alt ist.',
        'Weglassen: Beispiele, Zitate, Zahlen im Detail, Wiederholungen – und deine eigene Meinung!',
        'Verdichten: Statt «Lena, Ali og Per syklet, gikk eller tok bussen» → «Flere elever brukte miljøvennlig transport.»'],
       table=(['Funktion', 'Redemittel'], [['Thema', 'Artikkelen handler om …'], ['Hauptaussage', 'Hovedpoenget er at …'], ['Autorposition', 'Forfatteren peker på at …'], ['Weiterführung', 'Videre skriver hun at …'], ['Schluss', 'Forfatteren konkluderer med at …']]),
       ex=[('Artikkelen «Ungdom sover for lite» fra Aftenposten handler om søvnvaner blant tenåringer.', 'Der Artikel «Jugendliche schlafen zu wenig» aus der Aftenposten handelt von Schlafgewohnheiten Jugendlicher.'),
           ('Forfatteren peker på at skjermbruk om kvelden er en viktig årsak.', 'Die Autorin weist darauf hin, dass Bildschirmnutzung am Abend eine wichtige Ursache ist.'),
           ('Avslutningsvis konkluderer hun med at skolen bør starte senere.', 'Abschließend kommt sie zu dem Schluss, dass die Schule später beginnen sollte.')],
       mistakes=[('Jeg synes artikkelen er bra og at forfatteren har rett.', 'Forfatteren mener at …', 'Keine eigene Meinung im Sammendrag.'), ('Forfatteren skrev at …', 'Forfatteren skriver at …', 'Präsens.')])
L.noun('sammendrag', 'n', 'Zusammenfassung', 'sammendraget', 'sammendrag', 'sammendragene', 'Skriv et sammendrag på 100 ord.', 'Schreibe eine Zusammenfassung von 100 Wörtern.')
L.noun('hovedpoeng', 'n', 'Hauptpunkt', 'hovedpoenget', 'hovedpoeng', 'hovedpoengene', 'Hva er hovedpoenget i teksten?', 'Was ist der Hauptpunkt des Textes?')
L.noun('forfatter', 'm', 'Autor(in), Verfasser(in)', 'forfatteren', 'forfattere', 'forfatterne', 'Forfatteren er lege.', 'Die Verfasserin ist Ärztin.')
L.noun('detalj', 'm', 'Detail', 'detaljen', 'detaljer', 'detaljene', 'Hopp over detaljene.', 'Lass die Details weg.')
L.noun('fagtekst', 'm', 'Sachtext', 'fagteksten', 'fagtekster', 'fagtekstene', 'En fagtekst skal informere.', 'Ein Sachtext soll informieren.')
L.verb('peke på', 'hinweisen auf', 'peker på', 'pekte på', 'har pekt på', 'Hun peker på flere årsaker.', 'Sie weist auf mehrere Ursachen hin.')
L.verb('sammenfatte', 'zusammenfassen', 'sammenfatter', 'sammenfattet', 'har sammenfattet', 'Kan du sammenfatte teksten i tre setninger?', 'Kannst du den Text in drei Sätzen zusammenfassen?')
L.verb('ta opp', 'aufgreifen, behandeln', 'tar opp', 'tok opp', 'har tatt opp', 'Artikkelen tar opp et viktig tema.', 'Der Artikel greift ein wichtiges Thema auf.')
L.verb('utelate', 'weglassen', 'utelater', 'utelot', 'har utelatt', 'Utelat eksemplene.', 'Lass die Beispiele weg.')
L.adj('saklig', 'sachlich', 'saklig', 'saklige', 'Et sammendrag skal være saklig.', 'Eine Zusammenfassung soll sachlich sein.')
L.phrase('med egne ord', 'mit eigenen Worten', 'Skriv med egne ord.', 'Schreib mit eigenen Worten.')
L.examples([('Teksten tar opp hvordan klimaendringer påvirker fiskeriene.', 'Der Text behandelt, wie Klimaveränderungen die Fischerei beeinflussen.'),
            ('Ifølge artikkelen har torsken flyttet nordover.', 'Laut dem Artikel ist der Kabeljau nach Norden gewandert.'),
            ('Videre skriver forfatteren at mange små fiskevær kan forsvinne.', 'Weiter schreibt der Verfasser, dass viele kleine Fischerdörfer verschwinden könnten.'),
            ('Hovedpoenget er at næringen må tilpasse seg.', 'Der Hauptpunkt ist, dass sich die Branche anpassen muss.'),
            ('Et sammendrag skal ikke inneholde egne meninger.', 'Eine Zusammenfassung soll keine eigenen Meinungen enthalten.')])
L.reading('Originaltekst: Firedagersuke', [('Tidligere i år testet 30 norske bedrifter fire dagers arbeidsuke i seks måneder, med full lønn.', 'Anfang des Jahres testeten 30 norwegische Unternehmen sechs Monate lang die Vier-Tage-Woche bei vollem Lohn.'),
                                            ('Ifølge forskeren Ingrid Lie, som har ledet prosjektet, gikk sykefraværet ned med nesten en tredjedel, og de ansatte rapporterte mindre stress.', 'Laut der Forscherin Ingrid Lie, die das Projekt geleitet hat, sank der Krankenstand um fast ein Drittel, und die Beschäftigten berichteten von weniger Stress.'),
                                            ('Produktiviteten holdt seg stort sett stabil, men i bedrifter med kundekontakt, som butikker og sykehjem, ble det vanskelig å få turnusen til å gå opp.', 'Die Produktivität blieb im Großen und Ganzen stabil, aber in Unternehmen mit Kundenkontakt wie Läden und Pflegeheimen war es schwierig, den Schichtplan aufgehen zu lassen.'),
                                            ('Lie mener derfor at ordningen passer best for kontorarbeid.', 'Lie meint daher, dass die Regelung am besten für Büroarbeit passt.'),
                                            ('Hun konkluderer med at firedagersuka ikke er en løsning for alle, men at flere bør få prøve den.', 'Sie kommt zu dem Schluss, dass die Vier-Tage-Woche keine Lösung für alle ist, aber mehr Betriebe sie ausprobieren sollten.')],
          [('Was ist die wichtigste Aussage?', ['Die Vier-Tage-Woche hat Vorteile, passt aber nicht für alle.', 'Alle sollten sofort vier Tage arbeiten.', 'Die Vier-Tage-Woche ist gescheitert.'], 'Die Vier-Tage-Woche hat Vorteile, passt aber nicht für alle.'),
           ('Welches Detail würde man in einer kurzen Zusammenfassung eher weglassen?', ['Dass es Läden und Pflegeheime waren', 'Dass der Krankenstand sank', 'Das Fazit der Forscherin'], 'Dass es Läden und Pflegeheime waren'),
           ('Wo passt die Regelung laut Lie am besten?', ['Bei Büroarbeit', 'In Pflegeheimen', 'In Läden'], 'Bei Büroarbeit')])
L.cw('Artikkelen ___ om søvnvaner.', 'Der Artikel handelt von Schlafgewohnheiten.', ['handler', 'handlet', 'handles'], 'handler', 'B2-sammendrag')
L.cw('Forfatteren peker ___ flere årsaker.', 'Die Verfasserin weist auf mehrere Ursachen hin.', ['på', 'til', 'om'], 'på', 'B2-sammendrag')
L.cw('___ er at næringen må tilpasse seg.', 'Der Hauptpunkt ist, dass sich die Branche anpassen muss.', ['Hovedpoenget', 'Hovedpoeng', 'Hovedpunktene'], 'Hovedpoenget', 'B2-sammendrag')
L.cw('Hun konkluderer ___ at ordningen bør utvides.', 'Sie kommt zu dem Schluss, dass die Regelung ausgeweitet werden sollte.', ['med', 'om', 'til'], 'med', 'B2-sammendrag')
L.cw('Et sammendrag skal være ___.', 'Eine Zusammenfassung soll sachlich sein.', ['saklig', 'saklige', 'sakte'], 'saklig', 'B2-sammendrag')
L.cw('___ eksemplene.', 'Lass die Beispiele weg.', ['Utelat', 'Utelate', 'Utelot'], 'Utelat', 'B2-sammendrag')
L.pick('Welcher Satz passt in ein Sammendrag?', ['Forfatteren mener at ordningen passer best for kontorarbeid.', 'Jeg er helt enig med forfatteren.', 'Dette er en fantastisk artikkel!'], 'Forfatteren mener at ordningen passer best for kontorarbeid.', prompt='Sammendrag', rule='B2-sammendrag')
L.pick('Welche Zeitform benutzt man in einem Sammendrag?', ['Präsens', 'Präteritum', 'Futur'], 'Präsens', prompt='Zeitform', rule='B2-sammendrag')
L.fix('Forfatteren skrev at sykefraværet gikk ned.', 'Forfatteren skriver at sykefraværet gikk ned.', 'form', 'Präsens für den Autor.', 'B2-sammendrag')
L.fix('Artikkelen handler om firedagersuke, og jeg synes det er en kjempegod idé.', 'Artikkelen handler om firedagersuke.', 'extra', 'Keine eigene Meinung.', 'B2-sammendrag')
L.fix('Forfatteren peker til at stress er farlig.', 'Forfatteren peker på at stress er farlig.', 'preposition', 'peke på.', 'B2-sammendrag')
L.tno('Was ist der Hauptpunkt des Textes?', ['Hva er hovedpoenget i teksten?', 'Hva er hovedpoenget med teksten?'], 'B2-sammendrag')
L.tno('Schreib mit eigenen Worten.', ['Skriv med egne ord.', 'Skriv med dine egne ord.'], 'B2-sammendrag')
L.tno('Der Artikel greift ein wichtiges Thema auf.', ['Artikkelen tar opp et viktig tema.'], 'B2-sammendrag')
L.tde('Videre skriver forfatteren at mange små fiskevær kan forsvinne.', ['Weiter schreibt der Verfasser, dass viele kleine Fischerdörfer verschwinden könnten.', 'Weiter schreibt die Verfasserin, dass viele kleine Fischerdörfer verschwinden können.'], 'B2-sammendrag')
L.word_in('Zusammenfassung', 'sammendrag', None, 'B2-sammendrag')
L.word_in('sachlich', 'saklig', None, 'B2-sammendrag')
L.word_in('weglassen', 'utelate', None, 'B2-sammendrag')
L.listen('Wie viele Unternehmen nahmen teil?', 'Tidligere i år testet 30 norske bedrifter fire dagers arbeidsuke.', ['30', '13', '300'], '30')
L.listen('Um wie viel sank der Krankenstand?', 'Sykefraværet gikk ned med nesten en tredjedel.', ['Um fast ein Drittel', 'Um die Hälfte', 'Gar nicht'], 'Um fast ein Drittel')
L.dict('Artikkelen handler om søvnvaner blant tenåringer.', 'Der Artikel handelt von Schlafgewohnheiten Jugendlicher.')
L.dict('Hovedpoenget er at næringen må tilpasse seg.', 'Der Hauptpunkt ist, dass sich die Branche anpassen muss.')
L.retell('Fasse den Text über die Vier-Tage-Woche in 50–70 Wörtern zusammen: Einleitungssatz, Hauptergebnisse, Fazit der Forscherin. Keine eigene Meinung.',
         ['teksten handler om', 'ifølge', 'videre', 'hun konkluderer med at'],
         'Teksten handler om et forsøk der 30 norske bedrifter prøvde fire dagers arbeidsuke med full lønn i et halvt år. Ifølge forskeren Ingrid Lie gikk sykefraværet ned, og de ansatte opplevde mindre stress, mens produktiviteten holdt seg stabil. Videre peker hun på at ordningen var vanskelig å gjennomføre i yrker med kundekontakt. Hun konkluderer med at firedagersuka ikke passer for alle, men at flere bør få prøve den.',
         ['Kurz.', 'Eigene Worte.', 'Präsens, keine Meinung.'],
         text=['Tidligere i år testet 30 norske bedrifter fire dagers arbeidsuke i seks måneder, med full lønn.', 'Ifølge forskeren Ingrid Lie, som har ledet prosjektet, gikk sykefraværet ned med nesten en tredjedel, og de ansatte rapporterte mindre stress.', 'Produktiviteten holdt seg stort sett stabil, men i bedrifter med kundekontakt, som butikker og sykehjem, ble det vanskelig å få turnusen til å gå opp.', 'Lie mener derfor at ordningen passer best for kontorarbeid.', 'Hun konkluderer med at firedagersuka ikke er en løsning for alle, men at flere bør få prøve den.'])
L.speak('Artikkelen handler om firedagersuke. Hovedpoenget er at den ikke passer for alle.', 'Der Artikel handelt von der Vier-Tage-Woche. Der Hauptpunkt ist, dass sie nicht für alle passt.')
L.save()

# ---------------- L02 Zeitverschiebung in der Redewiedergabe ----------------
L = Lesson('B2-M29-L02', 'Hun sa at hun skulle komme dagen etter: Gespräche wiedergeben',
           ['Gespräche mit der richtigen Zeitverschiebung wiedergeben', 'Zeit- und Ortsangaben in der indirekten Rede anpassen (i går → dagen før)', 'Entscheiden, wann man die Zeit verschiebt und wann nicht'], 'B2-M29-L01')
L.rule('B2-tidsforskyvning', 'Zeitverschiebung bei der Wiedergabe',
       ['Steht das Einleitungsverb in der Vergangenheit (sa, fortalte, spurte), wird die Zeit meist «nach hinten» verschoben: er → var, har vært → hadde vært, kommer → kom, skal → skulle, vil → ville, kan → kunne.',
        '«Jeg er syk.» → Hun sa at hun var syk. – «Jeg har ringt.» → Han sa at han hadde ringt. – «Vi skal reise.» → De sa at de skulle reise.',
        'Ausnahme: Ist etwas immer noch wahr, darf das Präsens bleiben: Han sa at han bor i Bergen. (wohnt dort immer noch) – Læreren sa at jorda er rund.',
        'Zeit- und Ortsangaben anpassen, wenn man später/woanders erzählt: i dag → den dagen – i går → dagen før – i morgen → dagen etter – nå → da – her → der – denne uka → den uka – neste år → året etter.',
        'Pronomen anpassen: «Jeg ringer deg.» → Hun sa at hun skulle ringe meg.'],
       table=(['Direkt', 'Indirekt (später erzählt)'], [['i dag', 'den dagen'], ['i går', 'dagen før'], ['i morgen', 'dagen etter'], ['nå', 'da'], ['her', 'der'], ['er', 'var'], ['har gjort', 'hadde gjort'], ['skal', 'skulle']]),
       ex=[('«Jeg kommer i morgen.» → Hun sa at hun skulle komme dagen etter.', '«Ich komme morgen.» → Sie sagte, dass sie am nächsten Tag kommen würde.'),
           ('«Jeg har vært her før.» → Han sa at han hadde vært der før.', '«Ich war schon einmal hier.» → Er sagte, dass er schon einmal dort gewesen sei.'),
           ('«Vi bor i Tromsø.» → De fortalte at de bor i Tromsø. (immer noch)', '«Wir wohnen in Tromsø.» → Sie erzählten, dass sie in Tromsø wohnen. (immer noch)')],
       mistakes=[('Hun sa at hun kommer i morgen (Erzählung eine Woche später).', 'Hun sa at hun skulle komme dagen etter.', 'Zeit und Angabe anpassen.'), ('Han sa at han har vært syk i går.', 'Han sa at han hadde vært syk dagen før.', 'Plusquamperfekt + dagen før.')])
L.verb('fortelle', 'erzählen', 'forteller', 'fortalte', 'har fortalt', 'Hun fortalte at hun hadde flyttet.', 'Sie erzählte, dass sie umgezogen war.')
L.verb('nevne', 'erwähnen', 'nevner', 'nevnte', 'har nevnt', 'Han nevnte at han skulle slutte.', 'Er erwähnte, dass er aufhören würde.')
L.verb('forsikre', 'versichern', 'forsikrer', 'forsikret', 'har forsikret', 'Hun forsikret meg om at alt var i orden.', 'Sie versicherte mir, dass alles in Ordnung war.')
L.verb('love', 'versprechen', 'lover', 'lovet', 'har lovet', 'Han lovet at han skulle ringe.', 'Er versprach, dass er anrufen würde.')
L.verb('spørre', 'fragen', 'spør', 'spurte', 'har spurt', 'Hun spurte om jeg hadde tid.', 'Sie fragte, ob ich Zeit hätte.')
L.verb('påpeke', 'darauf hinweisen', 'påpeker', 'påpekte', 'har påpekt', 'Legen påpekte at det var viktig å hvile.', 'Die Ärztin wies darauf hin, dass es wichtig sei, sich auszuruhen.')
L.phrase('dagen før', 'am Tag zuvor', 'Han sa at han hadde vært syk dagen før.', 'Er sagte, dass er am Tag zuvor krank gewesen war.')
L.phrase('dagen etter', 'am nächsten Tag', 'Hun lovet å komme dagen etter.', 'Sie versprach, am nächsten Tag zu kommen.')
L.phrase('den dagen', 'an jenem Tag', 'Han sa at han var trøtt den dagen.', 'Er sagte, dass er an jenem Tag müde war.')
L.phrase('året etter', 'im folgenden Jahr', 'De sa at de skulle gifte seg året etter.', 'Sie sagten, dass sie im folgenden Jahr heiraten würden.')
L.examples([('Hun spurte om jeg kunne hjelpe henne dagen etter.', 'Sie fragte, ob ich ihr am nächsten Tag helfen könnte.'),
            ('Sjefen sa at møtet var flyttet til uka etter.', 'Der Chef sagte, dass die Besprechung auf die folgende Woche verschoben worden war.'),
            ('De fortalte at de hadde bodd der i ti år.', 'Sie erzählten, dass sie dort zehn Jahre gewohnt hatten.'),
            ('Han lovet at han skulle betale tilbake pengene.', 'Er versprach, dass er das Geld zurückzahlen würde.'),
            ('Læreren minnet oss på at prøven er på fredag.', 'Die Lehrerin erinnerte uns daran, dass der Test am Freitag ist.')])
L.dialog('Hva sa hun?', 'Mari erzählt ihrem Mann eine Woche später von einem Telefonat mit der Vermieterin.', ('Mari', 'Erik'), [
    ('B', 'Hva sa utleieren egentlig da hun ringte forrige uke?', 'Was hat die Vermieterin eigentlich gesagt, als sie letzte Woche angerufen hat?'),
    ('A', 'Hun sa at hun skulle komme for å se på vannlekkasjen dagen etter.', 'Sie sagte, dass sie am nächsten Tag kommen würde, um sich das Wasserleck anzusehen.'),
    ('B', 'Men hun kom jo aldri.', 'Aber sie ist ja nie gekommen.'),
    ('A', 'Nei. Hun hadde også sagt at rørleggeren hadde vært der uka før, men det stemmer ikke.', 'Nein. Sie hatte auch gesagt, dass der Klempner in der Woche davor da gewesen war, aber das stimmt nicht.'),
    ('B', 'Og leia? Sa hun noe om den?', 'Und die Miete? Hat sie etwas dazu gesagt?'),
    ('A', 'Ja, hun nevnte at leia skulle øke året etter, men at hun ville gi oss beskjed i god tid.', 'Ja, sie erwähnte, dass die Miete im folgenden Jahr steigen würde, aber dass sie uns rechtzeitig Bescheid geben würde.')])
L.cw('«Jeg er syk.» → Hun sa at hun ___ syk.', '«Ich bin krank.» → Sie sagte, dass sie krank sei.', ['var', 'er', 'har vært'], 'var', 'B2-tidsforskyvning')
L.cw('«Jeg har ringt.» → Han sa at han ___ ringt.', '«Ich habe angerufen.» → Er sagte, dass er angerufen habe.', ['hadde', 'har', 'skulle'], 'hadde', 'B2-tidsforskyvning')
L.cw('«Vi skal reise.» → De sa at de ___ reise.', '«Wir werden reisen.» → Sie sagten, dass sie reisen würden.', ['skulle', 'skal', 'ville ha'], 'skulle', 'B2-tidsforskyvning')
L.cw('«Jeg kommer i morgen.» → Hun sa at hun skulle komme ___.', '«Ich komme morgen.» → Sie sagte, sie würde am nächsten Tag kommen.', ['dagen etter', 'i morgen', 'dagen før'], 'dagen etter', 'B2-tidsforskyvning')
L.cw('«Jeg var der i går.» → Han sa at han hadde vært der ___.', '«Ich war gestern dort.» → Er sagte, er sei am Tag zuvor dort gewesen.', ['dagen før', 'i går', 'dagen etter'], 'dagen før', 'B2-tidsforskyvning')
L.cw('«Jeg kan hjelpe.» → Hun sa at hun ___ hjelpe.', '«Ich kann helfen.» → Sie sagte, dass sie helfen könne.', ['kunne', 'kan', 'kunnet'], 'kunne', 'B2-tidsforskyvning')
L.mq('«Jeg flytter til Oslo neste år.» – Gib es wieder (Erzählung viel später): Hun sa at …', ['Hun sa at hun skulle flytte til Oslo året etter.', 'Hun sa at hun flyttet til Oslo året etter.'], 'skulle + året etter.', prompt='Indirekte Rede', rule='B2-tidsforskyvning')
L.mq('«Vi har bodd her i ti år.» – Gib es wieder: De fortalte at …', ['De fortalte at de hadde bodd der i ti år.'], 'hadde bodd + der.', prompt='Indirekte Rede', rule='B2-tidsforskyvning')
L.pick('Wann darf in der indirekten Rede das Präsens bleiben?', ['Wenn die Aussage immer noch gilt', 'Nie', 'Immer'], 'Wenn die Aussage immer noch gilt', prompt='Regel', rule='B2-tidsforskyvning')
L.fix('Han sa at han har vært syk i går.', 'Han sa at han hadde vært syk dagen før.', 'form', 'Zeitverschiebung + dagen før.', 'B2-tidsforskyvning')
L.fix('Hun sa at hun skulle komme i morgen. (eine Woche später erzählt)', 'Hun sa at hun skulle komme dagen etter.', 'word', 'i morgen → dagen etter.', 'B2-tidsforskyvning')
L.fix('Hun spurte om jeg har tid.', 'Hun spurte om jeg hadde tid.', 'form', 'Zeitverschiebung.', 'B2-tidsforskyvning')
L.tno('Er versprach, dass er anrufen würde.', ['Han lovet at han skulle ringe.', 'Han lovte at han skulle ringe.'], 'B2-tidsforskyvning')
L.tno('Sie fragte, ob ich Zeit hätte.', ['Hun spurte om jeg hadde tid.'], 'B2-tidsforskyvning')
L.tno('Sie erzählten, dass sie dort zehn Jahre gewohnt hatten.', ['De fortalte at de hadde bodd der i ti år.'], 'B2-tidsforskyvning')
L.tde('Sjefen sa at møtet var flyttet til uka etter.', ['Der Chef sagte, dass die Besprechung auf die folgende Woche verschoben worden war.', 'Die Chefin sagte, die Besprechung sei auf die Woche danach verschoben worden.'], 'B2-tidsforskyvning')
L.word_in('erwähnen', 'nevne', None, 'B2-tidsforskyvning')
L.word_in('versichern', 'forsikre', None, 'B2-tidsforskyvning')
L.word_in('am nächsten Tag', 'dagen etter', None, 'B2-tidsforskyvning')
L.listen('Wann wollte die Vermieterin kommen?', 'Hun sa at hun skulle komme for å se på vannlekkasjen dagen etter.', ['Am nächsten Tag', 'Am Tag zuvor', 'Im nächsten Jahr'], 'Am nächsten Tag')
L.listen('Was soll im folgenden Jahr passieren?', 'Hun nevnte at leia skulle øke året etter.', ['Die Miete steigt.', 'Sie verkauft die Wohnung.', 'Der Klempner kommt.'], 'Die Miete steigt.')
L.dict('Hun sa at hun skulle komme dagen etter.', 'Sie sagte, dass sie am nächsten Tag kommen würde.')
L.dict('Han fortalte at han hadde bodd der i ti år.', 'Er erzählte, dass er dort zehn Jahre gewohnt hatte.')
L.retell('Gib dieses Gespräch von letzter Woche in indirekter Rede wieder (60–80 Wörter). Sjef: «Jeg er fornøyd med deg. Du har gjort en god jobb i år. Neste år skal du få mer ansvar, og i morgen sender jeg deg en ny kontrakt. Kan du begynne i det nye teamet her i januar?»',
         ['sa at', 'hadde gjort', 'året etter', 'dagen etter', 'spurte om', 'der'],
         'Sjefen min sa at hun var fornøyd med meg, og at jeg hadde gjort en god jobb det året. Hun fortalte at jeg skulle få mer ansvar året etter, og at hun skulle sende meg en ny kontrakt dagen etter. Til slutt spurte hun om jeg kunne begynne i det nye teamet der i januar. Jeg ble selvfølgelig veldig glad.',
         ['Zeitverschiebung.', 'Zeit- und Ortsangaben angepasst.', 'Pronomen angepasst.'],
         text=['Jeg er fornøyd med deg.', 'Du har gjort en god jobb i år.', 'Neste år skal du få mer ansvar, og i morgen sender jeg deg en ny kontrakt.', 'Kan du begynne i det nye teamet her i januar?'])
L.speak('Hun sa at hun skulle komme dagen etter, men hun kom aldri.', 'Sie sagte, dass sie am nächsten Tag kommen würde, aber sie kam nie.')
L.save()

# ---------------- L03 Mündlich nacherzählen ----------------
L = Lesson('B2-M29-L03', 'Kort fortalt: Mündlich nacherzählen',
           ['Eine Geschichte, einen Film oder ein Erlebnis mündlich knapp nacherzählen', 'Erzählmarker für Anfang, Verlauf und Ende verwenden', 'Lange Handlungen auf das Wesentliche verdichten'], 'B2-M29-L02')
L.rule('B2-gjenfortelle', 'Knapp nacherzählen',
       ['Einstieg: Kort fortalt handler det om … (Kurz gesagt …) – I korte trekk … (In groben Zügen) – Det er en historie om …',
        'Anfang: Det hele begynner med at … – Utgangspunktet er at … (Ausgangspunkt) – I starten …',
        'Verlauf: Etter hvert … (nach und nach) – Plutselig … – Det viser seg at … (es stellt sich heraus) – Samtidig … – Dette fører til at …',
        'Ende: Til slutt … – Det ender med at … – Uten å røpe for mye kan jeg si at … (ohne zu viel zu verraten)',
        'Verdichten: nur Hauptfiguren nennen, Nebenhandlungen weglassen, mehrere Ereignisse zusammenfassen («Etter flere mislykkede forsøk …»).',
        'Zeit: In der mündlichen Nacherzählung ist das Präsens üblich (siehe auch historisches Präsens).'],
       table=(['Teil', 'Marker'], [['Überblick', 'Kort fortalt handler det om …'], ['Anfang', 'Det hele begynner med at …'], ['Wendung', 'Det viser seg at …'], ['Verlauf', 'Etter hvert …'], ['Ende', 'Det ender med at …'], ['Spoiler vermeiden', 'Uten å røpe for mye …']]),
       ex=[('Kort fortalt handler det om en jente som flytter fra Somalia til en liten bygd i Nord-Norge.', 'Kurz gesagt geht es um ein Mädchen, das von Somalia in ein kleines Dorf in Nordnorwegen zieht.'),
           ('Det viser seg at naboen er faren hennes.', 'Es stellt sich heraus, dass der Nachbar ihr Vater ist.'),
           ('Det ender med at hele bygda samles til fest.', 'Es endet damit, dass sich das ganze Dorf zu einem Fest versammelt.')],
       mistakes=[('Det hele begynner at …', 'Det hele begynner med at …', 'begynne med at.'), ('Det ender at …', 'Det ender med at …', 'ende med at.')])
L.phrase('kort fortalt', 'kurz gesagt', 'Kort fortalt handler det om en mann som mister alt.', 'Kurz gesagt geht es um einen Mann, der alles verliert.')
L.phrase('i korte trekk', 'in groben Zügen', 'Kan du fortelle i korte trekk hva som skjedde?', 'Kannst du in groben Zügen erzählen, was passiert ist?')
L.phrase('det viser seg', 'es stellt sich heraus', 'Det viser seg at hun har løyet.', 'Es stellt sich heraus, dass sie gelogen hat.')
L.phrase('etter hvert', 'nach und nach', 'Etter hvert blir de venner.', 'Nach und nach werden sie Freunde.')
L.noun('utgangspunkt', 'n', 'Ausgangspunkt', 'utgangspunktet', 'utgangspunkter', 'utgangspunktene', 'Utgangspunktet er et mord.', 'Ausgangspunkt ist ein Mord.')
L.noun('vending', 'm', 'Wendung', 'vendingen', 'vendinger', 'vendingene', 'Historien tar en uventet vending.', 'Die Geschichte nimmt eine unerwartete Wendung.')
L.noun('biperson', 'm', 'Nebenfigur', 'bipersonen', 'bipersoner', 'bipersonene', 'Bipersonene er ofte morsomme.', 'Die Nebenfiguren sind oft lustig.')
L.noun('forsøk', 'n', 'Versuch', 'forsøket', 'forsøk', 'forsøkene', 'Etter flere mislykkede forsøk gir han opp.', 'Nach mehreren gescheiterten Versuchen gibt er auf.')
L.verb('ende', 'enden', 'ender', 'endte', 'har endt', 'Det ender med at de gifter seg.', 'Es endet damit, dass sie heiraten.')
L.verb('oppdage', 'entdecken', 'oppdager', 'oppdaget', 'har oppdaget', 'Hun oppdager en hemmelighet.', 'Sie entdeckt ein Geheimnis.')
L.adj('mislykket', 'gescheitert, misslungen', 'mislykket', 'mislykkede', 'Det var et mislykket forsøk.', 'Das war ein gescheiterter Versuch.')
L.examples([('Utgangspunktet er at en ung lege får jobb på et lite sykehus i Finnmark.', 'Ausgangspunkt ist, dass eine junge Ärztin eine Stelle in einem kleinen Krankenhaus in der Finnmark bekommt.'),
            ('Etter hvert oppdager hun at noe er galt.', 'Nach und nach entdeckt sie, dass etwas nicht stimmt.'),
            ('Historien tar en uventet vending i midten.', 'Die Geschichte nimmt in der Mitte eine unerwartete Wendung.'),
            ('Uten å røpe for mye kan jeg si at slutten er overraskende.', 'Ohne zu viel zu verraten, kann ich sagen, dass das Ende überraschend ist.'),
            ('Dette fører til at hele familien må flykte.', 'Das führt dazu, dass die ganze Familie fliehen muss.')])
L.reading('Nacherzählung: «Kon-Tiki»', [('Kort fortalt handler filmen om Thor Heyerdahl og hans reise over Stillehavet i 1947.', 'Kurz gesagt handelt der Film von Thor Heyerdahl und seiner Reise über den Pazifik im Jahr 1947.'),
                                         ('Utgangspunktet er at Heyerdahl tror at Polynesia ble befolket fra Sør-Amerika, men ingen forskere tar ham på alvor.', 'Ausgangspunkt ist, dass Heyerdahl glaubt, Polynesien sei von Südamerika aus besiedelt worden, aber kein Forscher nimmt ihn ernst.'),
                                         ('For å bevise teorien bygger han en flåte av balsatre og seiler av gårde med fem andre menn.', 'Um die Theorie zu beweisen, baut er ein Floß aus Balsaholz und segelt mit fünf anderen Männern los.'),
                                         ('Etter hvert møter de stormer, haier og tvil, og det viser seg at flåten tar inn vann.', 'Nach und nach begegnen sie Stürmen, Haien und Zweifeln, und es stellt sich heraus, dass das Floß Wasser aufnimmt.'),
                                         ('Uten å røpe for mye: Det ender med at de etter 101 dager når land.', 'Ohne zu viel zu verraten: Es endet damit, dass sie nach 101 Tagen Land erreichen.')],
          [('Was will Heyerdahl beweisen?', ['Dass Polynesien von Südamerika aus besiedelt wurde', 'Dass Flöße schneller sind als Schiffe', 'Dass es Haie gibt'], 'Dass Polynesien von Südamerika aus besiedelt wurde'),
           ('Woraus ist das Floß gebaut?', ['Aus Balsaholz', 'Aus Plastik', 'Aus Metall'], 'Aus Balsaholz'),
           ('Wie lange dauert die Reise?', ['101 Tage', '47 Tage', 'Ein Jahr'], '101 Tage')])
L.cw('Kort ___ handler det om en mann som mister alt.', 'Kurz gesagt geht es um einen Mann, der alles verliert.', ['fortalt', 'fortelle', 'fortalte'], 'fortalt', 'B2-gjenfortelle')
L.cw('Det hele begynner ___ at hun mister jobben.', 'Alles beginnt damit, dass sie den Job verliert.', ['med', 'på', 'for'], 'med', 'B2-gjenfortelle')
L.cw('Det ___ seg at hun har løyet.', 'Es stellt sich heraus, dass sie gelogen hat.', ['viser', 'ser', 'vise'], 'viser', 'B2-gjenfortelle')
L.cw('Etter ___ blir de venner.', 'Nach und nach werden sie Freunde.', ['hvert', 'hver', 'hverandre'], 'hvert', 'B2-gjenfortelle')
L.cw('Det ender ___ at de gifter seg.', 'Es endet damit, dass sie heiraten.', ['med', 'til', 'på'], 'med', 'B2-gjenfortelle')
L.cw('Historien tar en uventet ___.', 'Die Geschichte nimmt eine unerwartete Wendung.', ['vending', 'vendt', 'vei'], 'vending', 'B2-gjenfortelle')
L.pick('Wie verrätst du das Ende NICHT?', ['Uten å røpe for mye kan jeg si at slutten er overraskende.', 'Til slutt dør hovedpersonen.', 'Det ender med at morderen er naboen.'], 'Uten å røpe for mye kan jeg si at slutten er overraskende.', prompt='Spoiler', rule='B2-gjenfortelle')
L.pick('Welcher Satz verdichtet am besten?', ['Etter flere mislykkede forsøk lykkes han.', 'Først prøver han, så prøver han igjen, så prøver han en tredje gang, og så lykkes han.', 'Han prøver.'], 'Etter flere mislykkede forsøk lykkes han.', prompt='Verdichten', rule='B2-gjenfortelle')
L.fix('Det hele begynner at hun flytter.', 'Det hele begynner med at hun flytter.', 'missing', 'begynne med at.', 'B2-gjenfortelle')
L.fix('Det ender at alle blir glade.', 'Det ender med at alle blir glade.', 'missing', 'ende med at.', 'B2-gjenfortelle')
L.fix('Etter hver blir de forelsket.', 'Etter hvert blir de forelsket.', 'spelling', 'etter hvert.', 'B2-gjenfortelle')
L.tno('Ausgangspunkt ist ein Mord.', ['Utgangspunktet er et mord.'], 'B2-gjenfortelle')
L.tno('Kannst du in groben Zügen erzählen, was passiert ist?', ['Kan du fortelle i korte trekk hva som skjedde?', 'Kan du fortelle i korte trekk hva som har skjedd?'], 'B2-gjenfortelle')
L.tno('Nach und nach entdeckt sie, dass etwas nicht stimmt.', ['Etter hvert oppdager hun at noe er galt.', 'Etter hvert oppdager hun at noe ikke stemmer.'], 'B2-gjenfortelle')
L.tde('Uten å røpe for mye kan jeg si at slutten er overraskende.', ['Ohne zu viel zu verraten, kann ich sagen, dass das Ende überraschend ist.'], 'B2-gjenfortelle')
L.word_in('Ausgangspunkt', 'utgangspunkt', None, 'B2-gjenfortelle')
L.word_in('Wendung', 'vending', None, 'B2-gjenfortelle')
L.word_in('entdecken', 'oppdage', None, 'B2-gjenfortelle')
L.listen('Wie viele Männer segeln mit Heyerdahl?', 'Han seiler av gårde med fem andre menn.', ['Fünf', 'Zehn', 'Zwei'], 'Fünf')
L.listen('Was stellt sich heraus?', 'Det viser seg at flåten tar inn vann.', ['Das Floß nimmt Wasser auf.', 'Die Männer sind krank.', 'Sie haben kein Essen.'], 'Das Floß nimmt Wasser auf.')
L.dict('Kort fortalt handler filmen om en reise over Stillehavet.', 'Kurz gesagt handelt der Film von einer Reise über den Pazifik.')
L.dict('Det viser seg at naboen er faren hennes.', 'Es stellt sich heraus, dass der Nachbar ihr Vater ist.')
L.speak('Kort fortalt handler det om en jente som flytter til en liten bygd. Det ender med at hun blir der.', 'Kurz gesagt geht es um ein Mädchen, das in ein kleines Dorf zieht. Es endet damit, dass sie dort bleibt.')
L.retell('Erzähle einen Film, ein Buch oder ein Märchen, das du gut kennst, knapp nach (70–90 Wörter). Verwende die Erzählmarker und verrate das Ende nicht.',
         ['kort fortalt', 'det hele begynner med at', 'etter hvert', 'det viser seg at', 'uten å røpe for mye'],
         'Kort fortalt handler «Askepott» om en ung jente som blir behandlet dårlig av stemoren og stesøstrene sine. Det hele begynner med at kongen inviterer alle unge kvinner til ball, men Askepott får ikke lov til å gå. Etter hvert dukker det opp en fe som gir henne en vakker kjole og en vogn. På ballet blir prinsen forelsket i henne, men hun må dra før midnatt. Det viser seg at hun har mistet en sko. Uten å røpe for mye kan jeg si at skoen blir viktig.',
         ['Erzählmarker.', 'Verdichtet.', 'Ende nicht verraten.'])
L.save()
