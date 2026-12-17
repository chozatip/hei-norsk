import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Das politische System ----------------
L = Lesson('B2-M19-L01', 'Storting og regjering: das politische System',
           ['Das politische System Norwegens beschreiben', 'Den Wortschatz zu Wahlen, Parteien und Mehrheiten verwenden', 'Politische Nachrichten über Abstimmungen verstehen'], 'B2-M18-L03')
L.rule('B2-politisk-system', 'Das politische System Norwegens',
       ['Norwegen ist ein konstitutionelles Königreich (konstitusjonelt monarki) mit parlamentarischer Demokratie. Der König hat vor allem eine symbolische Rolle.',
        'Stortinget (das Parlament) hat 169 representanter. Es wird alle vier Jahre gewählt (stortingsvalg) und kann nicht vorzeitig aufgelöst werden. Dazwischen liegen kommunevalg og fylkestingsvalg.',
        'Regjeringen (die Regierung) wird vom statsminister geleitet; die Minister heißen statsråder und leiten ein departement (Ministerium).',
        'Mehrheiten: flertall (Mehrheit) – mindretall (Minderheit) – flertallsregjering / mindretallsregjering – koalisjon (Koalition) – å danne regjering (eine Regierung bilden) – å gå av (zurücktreten).',
        'Abstimmungen: Forslaget ble vedtatt / nedstemt (angenommen / abgelehnt). – Partiet stemte for / mot. – Et mistillitsforslag (Misstrauensantrag).',
        'Gesetzgebung: et lovforslag → behandles i Stortinget → vedtas → loven trer i kraft (tritt in Kraft).'],
       table=(['Norwegisch', 'Deutsch'], [['Stortinget', 'das Parlament'], ['regjeringen', 'die Regierung'], ['statsminister', 'Regierungschef(in)'], ['statsråd', 'Minister(in)'], ['departement', 'Ministerium'], ['flertall / mindretall', 'Mehrheit / Minderheit'], ['vedta / nedstemme', 'beschließen / ablehnen'], ['tre i kraft', 'in Kraft treten']]),
       ex=[('Regjeringen har ikke flertall i Stortinget.', 'Die Regierung hat keine Mehrheit im Parlament.'),
           ('Forslaget ble vedtatt med 90 mot 79 stemmer.', 'Der Antrag wurde mit 90 zu 79 Stimmen angenommen.'),
           ('Den nye loven trer i kraft 1. januar.', 'Das neue Gesetz tritt am 1. Januar in Kraft.')],
       mistakes=[('Stortinget ble oppløst og det ble nyvalg.', 'Stortinget kan ikke oppløses; det velges hvert fjerde år.', 'Keine vorzeitigen Neuwahlen in Norwegen.'), ('Loven går i kraft.', 'Loven trer i kraft.', 'tre i kraft.')])
L.noun('valg', 'n', 'Wahl', 'valget', 'valg', 'valgene', 'Valget er i september.', 'Die Wahl ist im September.')
L.noun('parti', 'n', 'Partei', 'partiet', 'partier', 'partiene', 'Hvilket parti stemte du på?', 'Welche Partei hast du gewählt?')
L.noun('flertall', 'n', 'Mehrheit', 'flertallet', 'flertall', 'flertallene', 'Forslaget fikk flertall.', 'Der Antrag bekam eine Mehrheit.')
L.noun('regjering', 'm', 'Regierung', 'regjeringen', 'regjeringer', 'regjeringene', 'Regjeringen la fram budsjettet.', 'Die Regierung legte den Haushalt vor.', defSgAlt='regjeringa')
L.noun('lovforslag', 'n', 'Gesetzentwurf', 'lovforslaget', 'lovforslag', 'lovforslagene', 'Lovforslaget skal behandles i Stortinget.', 'Der Gesetzentwurf soll im Parlament behandelt werden.')
L.noun('representant', 'm', 'Abgeordnete(r)', 'representanten', 'representanter', 'representantene', 'Stortinget har 169 representanter.', 'Das Parlament hat 169 Abgeordnete.')
L.noun('departement', 'n', 'Ministerium', 'departementet', 'departementer', 'departementene', 'Hun jobber i Finansdepartementet.', 'Sie arbeitet im Finanzministerium.')
L.verb('vedta', 'beschließen', 'vedtar', 'vedtok', 'har vedtatt', 'Stortinget vedtok loven i går.', 'Das Parlament hat das Gesetz gestern beschlossen.')
L.verb('stemme', 'abstimmen, wählen', 'stemmer', 'stemte', 'har stemt', 'Partiet stemte mot forslaget.', 'Die Partei stimmte gegen den Antrag.')
L.verb('danne', 'bilden', 'danner', 'dannet', 'har dannet', 'Tre partier dannet regjering.', 'Drei Parteien bildeten eine Regierung.')
L.phrase('gå av', 'zurücktreten', 'Statsråden måtte gå av etter skandalen.', 'Die Ministerin musste nach dem Skandal zurücktreten.')
L.examples([('Valgdeltakelsen var 78 prosent.', 'Die Wahlbeteiligung lag bei 78 Prozent.'),
            ('Arbeiderpartiet ble det største partiet.', 'Die Arbeiterpartei wurde die größte Partei.'),
            ('En mindretallsregjering må samarbeide med andre partier.', 'Eine Minderheitsregierung muss mit anderen Parteien zusammenarbeiten.'),
            ('Forslaget ble nedstemt.', 'Der Antrag wurde abgelehnt.'),
            ('Statsministeren ledet regjeringen i åtte år.', 'Der Ministerpräsident leitete die Regierung acht Jahre lang.')])
L.reading('Et budsjettforlik', [('Regjeringen er en mindretallsregjering og har bare 76 av 169 representanter.', 'Die Regierung ist eine Minderheitsregierung und hat nur 76 von 169 Abgeordneten.'),
                               ('For å få budsjettet vedtatt trenger den støtte fra minst ett parti til.', 'Um den Haushalt beschließen zu lassen, braucht sie die Unterstützung mindestens einer weiteren Partei.'),
                               ('Etter lange forhandlinger ble regjeringen enig med Senterpartiet natt til torsdag.', 'Nach langen Verhandlungen einigte sich die Regierung in der Nacht zu Donnerstag mit der Zentrumspartei.'),
                               ('I forliket får Senterpartiet mer penger til landbruket, mens regjeringen får gjennomslag for skattekutt.', 'Im Kompromiss bekommt die Zentrumspartei mehr Geld für die Landwirtschaft, während die Regierung Steuersenkungen durchsetzt.'),
                               ('Budsjettet skal vedtas i Stortinget i desember og trer i kraft 1. januar.', 'Der Haushalt soll im Dezember im Parlament beschlossen werden und tritt am 1. Januar in Kraft.')],
          [('Warum braucht die Regierung eine andere Partei?', ['Sie hat keine eigene Mehrheit.', 'Sie hat zu viele Abgeordnete.', 'Der König verlangt es.'], 'Sie hat keine eigene Mehrheit.'),
           ('Was bekommt die Zentrumspartei?', ['Mehr Geld für die Landwirtschaft', 'Steuersenkungen', 'Einen Ministerposten'], 'Mehr Geld für die Landwirtschaft'),
           ('Wann tritt der Haushalt in Kraft?', ['Am 1. Januar', 'Im Dezember', 'Am Donnerstag'], 'Am 1. Januar')])
L.cw('Regjeringen har ikke ___ i Stortinget.', 'Die Regierung hat keine Mehrheit im Parlament.', ['flertall', 'flertallet', 'mindretall'], 'flertall', 'B2-politisk-system')
L.cw('Stortinget ___ loven i går.', 'Das Parlament beschloss das Gesetz gestern.', ['vedtok', 'vedtar', 'vedtatt'], 'vedtok', 'B2-politisk-system')
L.cw('Den nye loven ___ i kraft 1. januar.', 'Das neue Gesetz tritt am 1. Januar in Kraft.', ['trer', 'går', 'kommer'], 'trer', 'B2-politisk-system')
L.cw('Partiet stemte ___ forslaget.', 'Die Partei stimmte gegen den Antrag.', ['mot', 'imot til', 'ned'], 'mot', 'B2-politisk-system')
L.cw('Tre partier ___ regjering.', 'Drei Parteien bildeten eine Regierung.', ['dannet', 'laget', 'bygde'], 'dannet', 'B2-politisk-system')
L.cw('Statsråden måtte gå ___.', 'Die Ministerin musste zurücktreten.', ['av', 'ut', 'bort'], 'av', 'B2-politisk-system')
L.pick('Wie oft wird das Storting gewählt?', ['Alle vier Jahre', 'Alle fünf Jahre', 'Wann die Regierung will'], 'Alle vier Jahre', prompt='Landeskunde', rule='B2-politisk-system')
L.pick('Wie heißt ein Minister in Norwegen offiziell?', ['statsråd', 'stortingsrepresentant', 'ordfører'], 'statsråd', prompt='Begriff', rule='B2-politisk-system')
L.fix('Loven går i kraft neste år.', 'Loven trer i kraft neste år.', 'word', 'tre i kraft.', 'B2-politisk-system')
L.fix('Forslaget ble vedtok.', 'Forslaget ble vedtatt.', 'form', 'ble + Partizip.', 'B2-politisk-system')
L.fix('Hvilket parti stemte du for i valget?', 'Hvilket parti stemte du på i valget?', 'preposition', 'stemme på et parti (wählen); stemme for et forslag.', 'B2-politisk-system')
L.tno('Die Wahl ist im September.', ['Valget er i september.'], 'B2-politisk-system')
L.tno('Der Antrag wurde abgelehnt.', ['Forslaget ble nedstemt.', 'Forslaget ble stemt ned.'], 'B2-politisk-system')
L.tno('Das Parlament hat 169 Abgeordnete.', ['Stortinget har 169 representanter.'], 'B2-politisk-system')
L.tde('En mindretallsregjering må samarbeide med andre partier.', ['Eine Minderheitsregierung muss mit anderen Parteien zusammenarbeiten.'], 'B2-politisk-system')
L.word_in('Mehrheit', 'flertall', None, 'B2-politisk-system')
L.word_in('beschließen', 'vedta', None, 'B2-politisk-system')
L.word_in('Ministerium', 'departement', None, 'B2-politisk-system')
L.listen('Mit welcher Partei einigte sich die Regierung?', 'Regjeringen ble enig med Senterpartiet natt til torsdag.', ['Mit der Zentrumspartei', 'Mit der Arbeiterpartei', 'Mit niemandem'], 'Mit der Zentrumspartei')
L.listen_in('Wie viele Stimmen bekam der Antrag? Schreibe die erste Zahl.', 'Forslaget ble vedtatt med 90 mot 79 stemmer.', ['90', 'nitti'])
L.dict('Regjeringen har ikke flertall i Stortinget.', 'Die Regierung hat keine Mehrheit im Parlament.')
L.dict('Den nye loven trer i kraft første januar.', 'Das neue Gesetz tritt am ersten Januar in Kraft.')
L.open('Vergleiche das politische System Norwegens mit dem deines Landes (80–100 Wörter): Parlament, Wahlen, Regierung, Staatsoberhaupt.',
       ['Stortinget', 'flertall', 'regjering', 'velges hvert fjerde år', 'i motsetning til'],
       'I Norge velges Stortinget hvert fjerde år, og det kan ikke oppløses. I Tyskland velges Forbundsdagen også hvert fjerde år, men der kan det i spesielle tilfeller bli nyvalg. Begge land har parlamentarisme: Regjeringen må ha støtte fra et flertall i parlamentet, eller i hvert fall ikke et flertall mot seg. I Norge er kongen statsoverhode, mens Tyskland har en forbundspresident. Begge har en mest symbolsk rolle. Et annet likhetstrekk er at det ofte er koalisjonsregjeringer, fordi ett parti sjelden får flertall alene.',
       ['Korrekte Fachbegriffe.', 'Klarer Vergleich.'])
L.speak('Forslaget ble vedtatt med flertall i Stortinget.', 'Der Antrag wurde mit Mehrheit im Parlament angenommen.')
L.save()

# ---------------- L02 Wohlfahrtsstaat ----------------
L = Lesson('B2-M19-L02', 'Velferdsstaten: Rechte, Steuern, Gemeinschaft',
           ['Über den norwegischen Wohlfahrtsstaat sprechen', 'Feste Verb-Präpositions-Verbindungen aus der Gesellschaftsdebatte verwenden', 'Vor- und Nachteile des Systems abwägen'], 'B2-M19-L01')
L.rule('B2-samfunnsverb', 'Gesellschaftsdebatte: feste Verbindungen',
       ['Velferdsstaten bygger på at alle betaler skatt etter evne og får hjelp etter behov. Wichtige Einrichtungen: NAV (Arbeits- und Sozialverwaltung), folketrygden (Sozialversicherung), fastlegen, gratis skole.',
        'Feste Verbindungen: ha krav på (Anspruch haben auf) – være avhengig av (abhängig sein von) – bidra til (beitragen zu) – gå til (verwendet werden für) – satse på (setzen auf) – prioritere (priorisieren) – ta ansvar for – stille krav til (Anforderungen stellen an).',
        'Geld: Pengene går til eldreomsorg. (fließen in) – Staten bruker mer på helse. – Det koster samfunnet milliarder.',
        'Begriffe: likestilling (Gleichstellung), likeverd (Gleichwertigkeit), tillit (Vertrauen), dugnad (gemeinsamer Arbeitseinsatz), fellesskap (Gemeinschaft), utenforskap (Ausgrenzung).',
        'Bewerten: Ordningen er bærekraftig / ikke bærekraftig (tragfähig). – Systemet er sårbart (anfällig).'],
       table=(['Ausdruck', 'Deutsch'], [['ha krav på noe', 'Anspruch auf etwas haben'], ['være avhengig av', 'abhängig sein von'], ['bidra til', 'beitragen zu'], ['pengene går til', 'das Geld fließt in'], ['satse på', 'setzen auf'], ['stille krav til', 'Anforderungen stellen an']]),
       ex=[('Alle har krav på en fastlege.', 'Alle haben Anspruch auf einen Hausarzt.'),
           ('En stor del av skattepengene går til helse og omsorg.', 'Ein großer Teil der Steuergelder fließt in Gesundheit und Pflege.'),
           ('Høy tillit bidrar til et velfungerende samfunn.', 'Hohes Vertrauen trägt zu einer funktionierenden Gesellschaft bei.')],
       mistakes=[('Jeg har krav for sykepenger.', 'Jeg har krav på sykepenger.', 'krav på.'), ('Han er avhengig fra hjelp.', 'Han er avhengig av hjelp.', 'avhengig av.')])
L.mass('velferd', 'm', 'Wohlfahrt', 'Velferd koster penger.', 'Wohlfahrt kostet Geld.')
L.mass('skatt', 'm', 'Steuer(n)', 'Vi betaler mye skatt i Norge.', 'Wir zahlen in Norwegen viel Steuern.')
L.mass('tillit', 'm', 'Vertrauen', 'Nordmenn har høy tillit til myndighetene.', 'Norweger haben hohes Vertrauen in die Behörden.')
L.mass('likestilling', 'm', 'Gleichstellung', 'Norge er kjent for likestilling.', 'Norwegen ist für Gleichstellung bekannt.')
L.noun('dugnad', 'm', 'gemeinsamer Arbeitseinsatz', 'dugnaden', 'dugnader', 'dugnadene', 'Borettslaget har dugnad på lørdag.', 'Die Wohnungsgenossenschaft hat am Samstag einen Arbeitseinsatz.')
L.noun('ordning', 'm', 'Regelung, System', 'ordningen', 'ordninger', 'ordningene', 'Ordningen gjelder for alle.', 'Die Regelung gilt für alle.', defSgAlt='ordninga')
L.noun('fellesskap', 'n', 'Gemeinschaft', 'fellesskapet', 'fellesskap', 'fellesskapene', 'Vi betaler inn til fellesskapet.', 'Wir zahlen in die Gemeinschaft ein.')
L.adj('avhengig', 'abhängig', 'avhengig', 'avhengige', 'Mange er avhengige av hjelp.', 'Viele sind auf Hilfe angewiesen.')
L.adj('bærekraftig', 'nachhaltig, tragfähig', 'bærekraftig', 'bærekraftige', 'Er pensjonssystemet bærekraftig?', 'Ist das Rentensystem tragfähig?')
L.verb('bidra', 'beitragen', 'bidrar', 'bidro', 'har bidratt', 'Alle må bidra.', 'Alle müssen beitragen.')
L.verb('satse', 'setzen auf, investieren', 'satser', 'satset', 'har satset', 'Kommunen satser på barnehager.', 'Die Gemeinde setzt auf Kindergärten.')
L.examples([('Hvis du blir syk, har du krav på sykepenger fra første dag.', 'Wenn du krank wirst, hast du ab dem ersten Tag Anspruch auf Krankengeld.'),
            ('Velferdsstaten er avhengig av at mange er i arbeid.', 'Der Wohlfahrtsstaat ist davon abhängig, dass viele Menschen arbeiten.'),
            ('Regjeringen vil satse mer på psykisk helse.', 'Die Regierung will mehr auf psychische Gesundheit setzen.'),
            ('Pengene fra oljefondet går blant annet til skole og helse.', 'Das Geld aus dem Ölfonds fließt unter anderem in Schule und Gesundheit.'),
            ('Arbeidsgiveren stiller krav til språkkunnskaper.', 'Der Arbeitgeber stellt Anforderungen an die Sprachkenntnisse.')])
L.reading('Er velferdsstaten bærekraftig?', [('Den norske velferdsstaten bygger på et enkelt prinsipp: Alle bidrar etter evne, og alle får hjelp etter behov.', 'Der norwegische Wohlfahrtsstaat beruht auf einem einfachen Prinzip: Alle tragen nach ihren Möglichkeiten bei, und alle bekommen Hilfe nach Bedarf.'),
                                         ('Systemet er avhengig av høy sysselsetting og høy tillit.', 'Das System ist abhängig von hoher Beschäftigung und hohem Vertrauen.'),
                                         ('Men befolkningen blir eldre, og flere vil ha krav på pensjon og pleie.', 'Aber die Bevölkerung wird älter, und mehr Menschen werden Anspruch auf Rente und Pflege haben.'),
                                         ('Samtidig blir det færre i arbeid per pensjonist.', 'Gleichzeitig gibt es weniger Erwerbstätige pro Rentner.'),
                                         ('Mange økonomer mener derfor at vi må satse på at flere jobber lenger, mens andre vil prioritere innvandring av arbeidskraft.', 'Viele Ökonomen meinen daher, dass wir darauf setzen müssen, dass mehr Menschen länger arbeiten, während andere die Zuwanderung von Arbeitskräften priorisieren wollen.')],
          [('Auf welchem Prinzip beruht der Wohlfahrtsstaat?', ['Alle tragen nach Möglichkeiten bei und bekommen nach Bedarf.', 'Nur Reiche zahlen.', 'Jeder zahlt für sich selbst.'], 'Alle tragen nach Möglichkeiten bei und bekommen nach Bedarf.'),
           ('Was ist das Problem?', ['Die Bevölkerung wird älter.', 'Es gibt zu viele Kinder.', 'Das Vertrauen steigt.'], 'Die Bevölkerung wird älter.'),
           ('Welche zwei Lösungen werden genannt?', ['Länger arbeiten und Arbeitsmigration', 'Steuern abschaffen und Schulen schließen', 'Renten erhöhen und weniger arbeiten'], 'Länger arbeiten und Arbeitsmigration')])
L.prep('Alle har krav ___ en fastlege.', 'Alle haben Anspruch auf einen Hausarzt.', ['på', 'for', 'til'], 'på', 'B2-samfunnsverb')
L.prep('Systemet er avhengig ___ høy tillit.', 'Das System ist von hohem Vertrauen abhängig.', ['av', 'fra', 'på'], 'av', 'B2-samfunnsverb')
L.prep('Høy tillit bidrar ___ et godt samfunn.', 'Hohes Vertrauen trägt zu einer guten Gesellschaft bei.', ['til', 'med', 'på'], 'til', 'B2-samfunnsverb')
L.prep('Kommunen satser ___ barnehager.', 'Die Gemeinde setzt auf Kindergärten.', ['på', 'til', 'for'], 'på', 'B2-samfunnsverb')
L.prep('Pengene går ___ eldreomsorg.', 'Das Geld fließt in die Altenpflege.', ['til', 'i', 'på'], 'til', 'B2-samfunnsverb')
L.prep('Arbeidsgiveren stiller krav ___ språkkunnskaper.', 'Der Arbeitgeber stellt Anforderungen an die Sprachkenntnisse.', ['til', 'på', 'om'], 'til', 'B2-samfunnsverb')
L.cw('Nordmenn har høy ___ til myndighetene.', 'Norweger haben hohes Vertrauen in die Behörden.', ['tillit', 'tro', 'tillatelse'], 'tillit', 'B2-samfunnsverb')
L.pick('Was bedeutet «dugnad»?', ['Ein gemeinsamer, unbezahlter Arbeitseinsatz', 'Eine Steuer', 'Eine Wahl'], 'Ein gemeinsamer, unbezahlter Arbeitseinsatz', prompt='Landeskunde', rule='B2-samfunnsverb')
L.fix('Jeg har krav for sykepenger.', 'Jeg har krav på sykepenger.', 'preposition', 'krav på.', 'B2-samfunnsverb')
L.fix('Han er avhengig fra hjelp.', 'Han er avhengig av hjelp.', 'preposition', 'avhengig av.', 'B2-samfunnsverb')
L.fix('Alle må bidra med et bedre samfunn.', 'Alle må bidra til et bedre samfunn.', 'preposition', 'bidra til (zu etwas); bidra med (mit etwas).', 'B2-samfunnsverb')
L.tno('Alle müssen beitragen.', ['Alle må bidra.'], 'B2-samfunnsverb')
L.tno('Ist das Rentensystem tragfähig?', ['Er pensjonssystemet bærekraftig?'], 'B2-samfunnsverb')
L.tno('Die Regelung gilt für alle.', ['Ordningen gjelder for alle.', 'Ordninga gjelder for alle.'], 'B2-samfunnsverb')
L.tde('Velferdsstaten er avhengig av at mange er i arbeid.', ['Der Wohlfahrtsstaat ist davon abhängig, dass viele Menschen arbeiten.', 'Der Wohlfahrtsstaat hängt davon ab, dass viele in Arbeit sind.'], 'B2-samfunnsverb')
L.word_in('Vertrauen', 'tillit', None, 'B2-samfunnsverb')
L.word_in('Gleichstellung', 'likestilling', None, 'B2-samfunnsverb')
L.word_in('Gemeinschaft', 'fellesskap', None, 'B2-samfunnsverb')
L.listen('Wovon ist das System abhängig?', 'Systemet er avhengig av høy sysselsetting og høy tillit.', ['Von hoher Beschäftigung und Vertrauen', 'Von Öl allein', 'Vom Wetter'], 'Von hoher Beschäftigung und Vertrauen')
L.listen('Worauf will die Regierung setzen?', 'Regjeringen vil satse mer på psykisk helse.', ['Psychische Gesundheit', 'Straßenbau', 'Militär'], 'Psychische Gesundheit')
L.dict('Alle har krav på en fastlege.', 'Alle haben Anspruch auf einen Hausarzt.')
L.dict('Høy tillit bidrar til et velfungerende samfunn.', 'Hohes Vertrauen trägt zu einer funktionierenden Gesellschaft bei.')
L.essay('Ist der norwegische Wohlfahrtsstaat ein Vorbild? Schreibe einen kurzen argumentierenden Text (120–150 Wörter) mit Vorteilen, Nachteilen und eigener Meinung.',
        ['ha krav på', 'være avhengig av', 'bidra til', 'satse på', 'bærekraftig', 'tillit'],
        'Den norske velferdsstaten blir ofte trukket fram som et forbilde. Den største fordelen er trygghet: Alle har krav på helsehjelp, utdanning og økonomisk støtte hvis de blir syke eller arbeidsløse. Dette bidrar til små forskjeller og høy tillit mellom folk. På den andre siden er systemet dyrt, og skattene er høye. Det er også avhengig av at mange er i arbeid. Når befolkningen blir eldre, er det ikke sikkert at ordningene er bærekraftige på lang sikt. Etter min mening er velferdsstaten likevel et godt forbilde, men den må tilpasses. Jeg tror vi må satse på at flere kommer i jobb, og at folk som kan, jobber litt lenger.',
        ['Vor- und Nachteile.', 'Feste Verbindungen korrekt.', 'Klare Meinung am Schluss.'], minWords=110)
L.speak('Velferdsstaten bygger på at alle bidrar etter evne og får hjelp etter behov.', 'Der Wohlfahrtsstaat beruht darauf, dass alle nach ihren Möglichkeiten beitragen und Hilfe nach Bedarf bekommen.')
L.save()

# ---------------- L03 Verallgemeinerungen ----------------
L = Lesson('B2-M19-L03', 'Integrering: Nuanciert über Gruppen sprechen',
           ['Über Migration und Integration sachlich sprechen', 'Verallgemeinerungen vermeiden und Mengen genau angeben', 'Vorurteile höflich zurückweisen'], 'B2-M19-L02')
L.rule('B2-generalisering', 'Nuanciert verallgemeinern',
       ['Statt pauschal «alle» oder «de» zu sagen, genau dosieren: alle → de fleste (die meisten) → mange → en god del / en del (ein Teil) → noen → enkelte (einzelne) → få (wenige) → ingen.',
        'Abschwächen: i stor grad (weitgehend), i noen grad (teilweise), ofte, gjerne (gern, oft), som regel (in der Regel), stort sett (im Großen und Ganzen).',
        'Vorurteile zurückweisen: Det er ikke slik at alle … – Man kan ikke skjære alle over én kam. (alle über einen Kamm scheren) – Det varierer veldig fra person til person. – Det finnes store forskjeller innad i gruppen.',
        'Begriffe: innvandrer (Einwanderer), flyktning (Flüchtling), asylsøker, arbeidsinnvandrer, norskfødte med innvandrerforeldre, integrering, mangfold (Vielfalt), fordom (Vorurteil), diskriminering.',
        'Sachlich bleiben: Tall fra SSB viser at … – Forskning tyder på at …'],
       table=(['Pauschal', 'Nuanciert'], [['Alle innvandrere …', 'Mange innvandrere …'], ['Nordmenn er kalde.', 'Enkelte opplever nordmenn som reserverte.'], ['De lærer aldri norsk.', 'De fleste lærer norsk etter noen år.'], ['Det er alltid sånn.', 'Det er som regel sånn.']]),
       ex=[('De fleste flyktninger er i jobb eller utdanning etter fem år.', 'Die meisten Flüchtlinge sind nach fünf Jahren in Arbeit oder Ausbildung.'),
           ('Man kan ikke skjære alle over én kam.', 'Man kann nicht alle über einen Kamm scheren.'),
           ('Enkelte opplever diskriminering på boligmarkedet.', 'Einzelne erleben Diskriminierung auf dem Wohnungsmarkt.')],
       mistakes=[('De fleste av innvandrere …', 'De fleste innvandrere … / De fleste av innvandrerne …', '«av» nur mit bestimmter Form.'), ('Enkelt personer mener …', 'Enkelte personer mener …', 'enkelte = einzelne.')])
L.noun('innvandrer', 'm', 'Einwanderer, Einwanderin', 'innvandreren', 'innvandrere', 'innvandrerne', 'Hun er innvandrer fra Polen.', 'Sie ist Einwanderin aus Polen.')
L.noun('flyktning', 'm', 'Flüchtling', 'flyktningen', 'flyktninger', 'flyktningene', 'Kommunen tar imot 30 flyktninger i år.', 'Die Gemeinde nimmt dieses Jahr 30 Flüchtlinge auf.')
L.noun('fordom', 'm', 'Vorurteil', 'fordommen', 'fordommer', 'fordommene', 'Det er en vanlig fordom.', 'Das ist ein verbreitetes Vorurteil.')
L.mass('mangfold', 'n', 'Vielfalt', 'Mangfold gjør samfunnet rikere.', 'Vielfalt macht die Gesellschaft reicher.')
L.mass('integrering', 'm', 'Integration', 'Språk er nøkkelen til integrering.', 'Sprache ist der Schlüssel zur Integration.')
L.mass('diskriminering', 'm', 'Diskriminierung', 'Diskriminering er forbudt ved lov.', 'Diskriminierung ist gesetzlich verboten.')
L.word('enkelte', 'einzelne', 'pron', 'Enkelte mener noe annet.', 'Einzelne meinen etwas anderes.')
L.phrase('de fleste', 'die meisten', 'De fleste er fornøyde.', 'Die meisten sind zufrieden.')
L.phrase('stort sett', 'im Großen und Ganzen', 'Det går stort sett bra.', 'Im Großen und Ganzen läuft es gut.')
L.phrase('skjære alle over én kam', 'alle über einen Kamm scheren', 'Vi bør ikke skjære alle over én kam.', 'Wir sollten nicht alle über einen Kamm scheren.')
L.verb('variere', 'variieren', 'varierer', 'varierte', 'har variert', 'Det varierer fra person til person.', 'Das variiert von Person zu Person.')
L.examples([('Tall fra SSB viser at de fleste innvandrere bor i byene.', 'Zahlen von Statistik Norwegen zeigen, dass die meisten Einwanderer in den Städten wohnen.'),
            ('Det er ikke slik at alle nordmenn går på ski.', 'Es ist nicht so, dass alle Norweger Ski fahren.'),
            ('Det finnes store forskjeller innad i gruppen.', 'Es gibt große Unterschiede innerhalb der Gruppe.'),
            ('Som regel tar det noen år å lære et nytt språk godt.', 'In der Regel dauert es einige Jahre, eine neue Sprache gut zu lernen.'),
            ('En del opplever at det er vanskelig å få venner.', 'Ein Teil erlebt, dass es schwer ist, Freunde zu finden.')])
L.dialog('I lunsjpausen', 'Zwei Kollegen sprechen über Integration.', ('Geir', 'Amina'), [
    ('A', 'Innvandrere vil jo ikke lære norsk.', 'Einwanderer wollen ja kein Norwegisch lernen.'),
    ('B', 'Det er ikke helt riktig. De fleste jeg kjenner, har gått på norskkurs i flere år.', 'Das stimmt nicht ganz. Die meisten, die ich kenne, haben jahrelang Norwegischkurse besucht.'),
    ('A', 'Ja, men enkelte snakker fortsatt nesten ikke norsk.', 'Ja, aber einzelne sprechen immer noch fast kein Norwegisch.'),
    ('B', 'Det stemmer, men det varierer veldig. Noen har ikke gått på skole før, andre er leger.', 'Das stimmt, aber es variiert sehr. Manche sind vorher nie zur Schule gegangen, andere sind Ärzte.'),
    ('A', 'Du har kanskje rett. Man kan ikke skjære alle over én kam.', 'Vielleicht hast du recht. Man kann nicht alle über einen Kamm scheren.')])
L.cw('___ flyktninger er i jobb etter fem år.', 'Die meisten Flüchtlinge sind nach fünf Jahren in Arbeit.', ['De fleste', 'Den fleste', 'Flest'], 'De fleste', 'B2-generalisering')
L.cw('___ opplever diskriminering.', 'Einzelne erleben Diskriminierung.', ['Enkelte', 'Enkelt', 'Enkle'], 'Enkelte', 'B2-generalisering')
L.cw('Det ___ fra person til person.', 'Das variiert von Person zu Person.', ['varierer', 'variere', 'variert'], 'varierer', 'B2-generalisering')
L.cw('Man kan ikke skjære alle over én ___.', 'Man kann nicht alle über einen Kamm scheren.', ['kam', 'kniv', 'kant'], 'kam', 'B2-generalisering')
L.cw('Det går ___ sett bra.', 'Im Großen und Ganzen läuft es gut.', ['stort', 'store', 'storte'], 'stort', 'B2-generalisering')
L.cw('Det er en vanlig ___.', 'Das ist ein verbreitetes Vorurteil.', ['fordom', 'fordel', 'fornuft'], 'fordom', 'B2-generalisering')
L.pick('Welcher Satz ist am nuanciertesten?', ['Mange innvandrere opplever at det tar tid å få jobb.', 'Innvandrere får aldri jobb.', 'Alle innvandrere har jobb.'], 'Mange innvandrere opplever at det tar tid å få jobb.', prompt='Nuance', rule='B2-generalisering')
L.pick('«Nordmenn er kalde.» – Wie antwortest du nuanciert?', ['Enkelte opplever nordmenn som reserverte, men det varierer.', 'Ja, alle nordmenn er kalde.', 'Nei, nordmenn er varme.'], 'Enkelte opplever nordmenn som reserverte, men det varierer.', prompt='Reaktion', rule='B2-generalisering')
L.fix('De fleste av innvandrere bor i byene.', 'De fleste innvandrere bor i byene.', 'extra', 'Ohne «av» bei unbestimmter Form.', 'B2-generalisering')
L.fix('Enkelt personer mener noe annet.', 'Enkelte personer mener noe annet.', 'form', 'enkelte = einzelne.', 'B2-generalisering')
L.fix('Alle innvandrere snakker dårlig norsk.', 'Noen innvandrere snakker dårlig norsk.', 'meaning', 'Keine Pauschalisierung.', 'B2-generalisering')
L.tno('Die meisten sind zufrieden.', ['De fleste er fornøyde.', 'De fleste er fornøyd.'], 'B2-generalisering')
L.tno('Es ist nicht so, dass alle Norweger Ski fahren.', ['Det er ikke slik at alle nordmenn går på ski.', 'Det er ikke sånn at alle nordmenn går på ski.'], 'B2-generalisering')
L.tno('Sprache ist der Schlüssel zur Integration.', ['Språk er nøkkelen til integrering.', 'Språket er nøkkelen til integrering.'], 'B2-generalisering')
L.tde('Det finnes store forskjeller innad i gruppen.', ['Es gibt große Unterschiede innerhalb der Gruppe.'], 'B2-generalisering')
L.word_in('Vorurteil', 'fordom', None, 'B2-generalisering')
L.word_in('Vielfalt', 'mangfold', None, 'B2-generalisering')
L.word_in('Flüchtling', 'flyktning', None, 'B2-generalisering')
L.cont('Innvandrere vil jo ikke jobbe.', 'Einwanderer wollen ja nicht arbeiten.', ['Det er ikke slik at alle er like. De fleste jobber.', 'Ja, det er sant.', 'Jeg liker ikke kaffe.'], 'Det er ikke slik at alle er like. De fleste jobber.', rule='B2-generalisering')
L.listen('Was sagt Amina über die Menschen, die sie kennt?', 'De fleste jeg kjenner, har gått på norskkurs i flere år.', ['Die meisten haben jahrelang Kurse besucht.', 'Keiner spricht Norwegisch.', 'Alle sind Ärzte.'], 'Die meisten haben jahrelang Kurse besucht.')
L.listen('Was zeigen die Zahlen?', 'Tall fra SSB viser at de fleste innvandrere bor i byene.', ['Die meisten Einwanderer wohnen in Städten.', 'Die meisten wohnen auf dem Land.', 'Alle wohnen in Oslo.'], 'Die meisten Einwanderer wohnen in Städten.')
L.dict('Man kan ikke skjære alle over én kam.', 'Man kann nicht alle über einen Kamm scheren.')
L.dict('Det varierer veldig fra person til person.', 'Das variiert sehr von Person zu Person.')
L.message('Ein Bekannter schreibt in einem Forum: «Utlendinger blir aldri en del av Norge.» Antworte höflich und nuanciert (60–80 Wörter).',
          ['det er ikke slik at', 'de fleste', 'enkelte', 'det varierer', 'skjære alle over én kam'],
          'Jeg forstår at du har opplevd noe som gjør deg skeptisk, men det er ikke slik at alle utlendinger står utenfor. De fleste jeg kjenner, jobber, betaler skatt og har norske venner. Enkelte sliter nok mer, for eksempel med språket, men det varierer veldig fra person til person. Tall fra SSB viser også at mange barn av innvandrere tar høyere utdanning. Vi bør derfor ikke skjære alle over én kam.',
          ['Höflich.', 'Genau dosierte Mengenangaben.', 'Ein Beleg.'], minWords=55)
L.speak('Det er ikke slik at alle er like. Det varierer fra person til person.', 'Es ist nicht so, dass alle gleich sind. Das variiert von Person zu Person.')
L.save()
