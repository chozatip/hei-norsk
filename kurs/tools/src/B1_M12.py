import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bedeutung ----------------
L = Lesson('B1-M12-L01', 'Finne ut, gi opp, legge merke til',
           ['Häufige Partikelverben und ihre Bedeutung kennen', 'Verstehen, dass die Partikel die Bedeutung stark verändert', 'Partikelverben in allen Zeiten benutzen'], 'B1-M11-L03')
L.rule('B1-partikkelverb', 'Partikelverben: Verb + betonte Partikel',
       ['Ein Partikelverb besteht aus Verb + Partikel (opp, ut, ned, inn, på, av, til, fram, igjen …). Die Partikel ist betont und verändert oft die Bedeutung: finne (finden) – finne ut (herausfinden); gi (geben) – gi opp (aufgeben).',
        'Die Partikel bleibt in allen Zeiten getrennt nach dem Verb: Jeg fant ut – Jeg har funnet ut.',
        'Wichtige Verben: finne ut, gi opp, slå opp (nachschlagen; Schluss machen), se ut (aussehen), se opp (aufpassen), legge merke til (bemerken), ta opp (aufnehmen; ansprechen), holde opp (aufhören), komme an på (abhängen von), gå ut (ausgehen; ablaufen), stå opp, legge seg, kle på seg, slå av/på (aus-/einschalten).',
        'Viele entsprechen deutschen trennbaren Verben (aufgeben, ausschalten) – aber nicht alle!'],
       table=(['Partikelverb', 'Deutsch'], [['finne ut', 'herausfinden'], ['gi opp', 'aufgeben'], ['slå opp', 'nachschlagen / Schluss machen'], ['legge merke til', 'bemerken'], ['ta opp', 'aufnehmen / ansprechen'], ['holde opp', 'aufhören'], ['gå ut', 'ablaufen (Frist)'], ['se opp', 'aufpassen']]),
       ex=[('Jeg har funnet ut hvorfor maskinen ikke virker.', 'Ich habe herausgefunden, warum die Maschine nicht funktioniert.'), ('Ikke gi opp!', 'Gib nicht auf!'), ('La du merke til den nye frisyren hennes?', 'Hast du ihre neue Frisur bemerkt?')],
       mistakes=[('Jeg utfant det.', 'Jeg fant det ut.', 'Kein Präfix, sondern Partikel; Pronomen vor der Partikel.'), ('Passet går ut av neste måned.', 'Passet går ut neste måned.', 'gå ut = ablaufen, ohne «av».'), ('Hun la merke det.', 'Hun la merke til det.', 'legge merke til.')])
L.verb('finne ut', 'herausfinden', 'finner ut', 'fant ut', 'har funnet ut', 'Vi må finne ut hva som skjedde.', 'Wir müssen herausfinden, was passiert ist.')
L.verb('gi opp', 'aufgeben', 'gir opp', 'ga opp', 'har gitt opp', 'Hun ga aldri opp.', 'Sie gab nie auf.')
L.verb('slå opp', 'nachschlagen; Schluss machen', 'slår opp', 'slo opp', 'har slått opp', 'Slå opp ordet i ordboka. / Hun slo opp med kjæresten.', 'Schlag das Wort im Wörterbuch nach. / Sie machte mit ihrem Freund Schluss.')
L.verb('legge merke til', 'bemerken', 'legger merke til', 'la merke til', 'har lagt merke til', 'Jeg la ikke merke til noe.', 'Ich habe nichts bemerkt.')
L.verb('ta opp', 'aufnehmen; ansprechen', 'tar opp', 'tok opp', 'har tatt opp', 'Jeg vil ta opp et problem.', 'Ich möchte ein Problem ansprechen.')
L.verb('holde opp', 'aufhören', 'holder opp', 'holdt opp', 'har holdt opp', 'Det har holdt opp å regne.', 'Es hat aufgehört zu regnen.')
L.verb('se opp', 'aufpassen', 'ser opp', 'så opp', 'har sett opp', 'Se opp for bilene!', 'Pass auf die Autos auf!')
L.verb('gå ut', 'ablaufen; ausgehen', 'går ut', 'gikk ut', 'har gått ut', 'Fristen går ut på fredag.', 'Die Frist läuft am Freitag ab.')
L.verb('komme an på', 'abhängen von', 'kommer an på', 'kom an på', 'har kommet an på', 'Det kommer an på været.', 'Das hängt vom Wetter ab.')
L.noun('ordbok', 'm', 'Wörterbuch', 'ordboka', 'ordbøker', 'ordbøkene', 'Har du en norsk-tysk ordbok?', 'Hast du ein norwegisch-deutsches Wörterbuch?', defSgAlt='ordboken')
L.examples([('Jeg slo opp ordet, men fant det ikke.', 'Ich schlug das Wort nach, fand es aber nicht.'), ('Har du lagt merke til at det er lysere om morgenen nå?', 'Hast du bemerkt, dass es morgens jetzt heller ist?'),
            ('Førerkortet mitt går ut neste år.', 'Mein Führerschein läuft nächstes Jahr ab.'), ('Kan vi ta opp dette på neste møte?', 'Können wir das in der nächsten Besprechung ansprechen?'), ('Hold opp med det der!', 'Hör auf damit!')])
L.dialog('På kontoret', 'Zwei Kollegen sprechen über ein Problem.', ('Aksel', 'Rita'), [
    ('A', 'Har du funnet ut hvorfor skriveren ikke virker?', 'Hast du herausgefunden, warum der Drucker nicht funktioniert?'),
    ('B', 'Nei, jeg ga opp etter en time. Jeg la merke til at den blinker rødt.', 'Nein, ich habe nach einer Stunde aufgegeben. Mir ist aufgefallen, dass er rot blinkt.'),
    ('A', 'Har du slått den av og på igjen?', 'Hast du ihn aus- und wieder eingeschaltet?'),
    ('B', 'Selvfølgelig. Jeg tror garantien har gått ut.', 'Natürlich. Ich glaube, die Garantie ist abgelaufen.'),
    ('A', 'Da tar jeg det opp med sjefen på møtet i morgen.', 'Dann spreche ich es morgen in der Besprechung beim Chef an.'),
    ('B', 'Bra. Det kommer an på budsjettet om vi får ny.', 'Gut. Ob wir einen neuen bekommen, hängt vom Budget ab.')])
L.cw('Jeg har funnet ___ hvorfor den ikke virker.', 'Ich habe herausgefunden, warum er nicht funktioniert.', ['ut', 'opp', 'på'], 'ut', 'B1-partikkelverb')
L.cw('Ikke gi ___!', 'Gib nicht auf!', ['opp', 'ut', 'av'], 'opp', 'B1-partikkelverb')
L.cw('Jeg la ikke merke ___ noe.', 'Ich habe nichts bemerkt.', ['til', 'på', 'av'], 'til', 'B1-partikkelverb')
L.cw('Passet mitt går ___ i mai.', 'Mein Pass läuft im Mai ab.', ['ut', 'av', 'opp'], 'ut', 'B1-partikkelverb')
L.cw('Det har holdt ___ å regne.', 'Es hat aufgehört zu regnen.', ['opp', 'ut', 'på'], 'opp', 'B1-partikkelverb')
L.cw('Slå ___ ordet i ordboka.', 'Schlag das Wort im Wörterbuch nach.', ['opp', 'ut', 'ned'], 'opp', 'B1-partikkelverb')
L.cw('Det kommer an ___ været.', 'Das hängt vom Wetter ab.', ['på', 'av', 'til'], 'på', 'B1-partikkelverb')
L.fix('Hun la merke det med en gang.', 'Hun la merke til det med en gang.', 'missing', 'legge merke til.', 'B1-partikkelverb')
L.fix('Fristen går ut av på fredag.', 'Fristen går ut på fredag.', 'extra', 'gå ut = ablaufen.', 'B1-partikkelverb')
L.pick('Was bedeutet «Hun slo opp med kjæresten»?', ['Sie machte mit ihrem Freund Schluss.', 'Sie schlug ihren Freund.', 'Sie schlug mit ihrem Freund etwas nach.'], 'Sie machte mit ihrem Freund Schluss.', prompt='Bedeutung', rule='B1-partikkelverb')
L.pick('Was bedeutet «Se opp!»?', ['Pass auf!', 'Schau nach oben!', 'Sieh nach!'], 'Pass auf!', prompt='Bedeutung', rule='B1-partikkelverb')
L.tno('Wir müssen herausfinden, was passiert ist.', ['Vi må finne ut hva som skjedde.', 'Vi må finne ut hva som har skjedd.'], 'B1-partikkelverb')
L.tno('Ich möchte ein Problem ansprechen.', ['Jeg vil ta opp et problem.', 'Jeg vil gjerne ta opp et problem.'], 'B1-partikkelverb')
L.tno('Hör auf damit!', ['Hold opp med det!', 'Hold opp med det der!', 'Slutt med det!'], 'B1-partikkelverb')
L.tde('Førerkortet mitt går ut neste år.', ['Mein Führerschein läuft nächstes Jahr ab.'], 'B1-partikkelverb')
L.word_in('herausfinden', 'finne ut', None, 'B1-partikkelverb')
L.word_in('aufgeben', 'gi opp', None, 'B1-partikkelverb')
L.word_in('bemerken', 'legge merke til', None, 'B1-partikkelverb')
L.listen('Was hat Rita bemerkt?', 'Jeg la merke til at den blinker rødt.', ['Dass er rot blinkt', 'Dass kein Papier drin ist', 'Dass er kaputt ist'], 'Dass er rot blinkt')
L.listen('Was ist mit der Garantie?', 'Jeg tror garantien har gått ut.', ['Sie ist abgelaufen.', 'Sie gilt noch.', 'Es gibt keine.'], 'Sie ist abgelaufen.')
L.dict('Jeg har funnet ut hvorfor maskinen ikke virker.', 'Ich habe herausgefunden, warum die Maschine nicht funktioniert.')
L.dict('Kan vi ta opp dette på neste møte?', 'Können wir das in der nächsten Besprechung ansprechen?')
L.open('Erzähle von einem Problem (Technik, Wohnung, Arbeit), das du lösen musstest. 5–7 Sätze mit mindestens fünf Partikelverben (finne ut, gi opp, legge merke til, ta opp, slå av/på, holde opp …).',
       ['jeg la merke til', 'jeg prøvde å finne ut', 'jeg ga nesten opp', 'jeg tok det opp med', 'det holdt opp'],
       'En morgen la jeg merke til at det dryppet vann fra taket på badet. Jeg prøvde å finne ut hvor det kom fra, men jeg ga opp etter en time. Jeg slo av vannet og ringte utleieren. Han tok det opp med naboen ovenpå. Det viste seg at vaskemaskinen hans lakk. Etter at rørleggeren hadde vært der, holdt det opp å dryppe.',
       ['Partikelverben korrekt.', 'Zeiten korrekt.'])
L.speak('Jeg ga ikke opp før jeg hadde funnet ut hva problemet var.', 'Ich gab nicht auf, bevor ich herausgefunden hatte, was das Problem war.')
L.save()

# ---------------- L02 Wortstellung ----------------
L = Lesson('B1-M12-L02', 'Ta den på! Wortstellung bei Partikelverben',
           ['Die Stellung von Objekt und Partikel richtig wählen', 'Pronomen VOR die Partikel setzen', '«ikke» und Adverbien bei Partikelverben richtig platzieren'], 'B1-M12-L01')
L.rule('B1-partikkel-ordstilling', 'Wortstellung: Substantiv – Pronomen – Partikel',
       ['Substantiv als Objekt steht meist NACH der Partikel: Ta på jakka! Slå av lyset! Skru ned musikken!',
        'Unbetontes Pronomen steht VOR der Partikel: Ta den på! Slå det av! Skru den ned!',
        'Nicht: *Ta på den! (außer betont / kontrastiv: «Ta på DEN, ikke den andre!»)',
        '«ikke» und Satzadverbien stehen nach dem finiten Verb, vor der Partikel: Han ga ikke opp. Jeg slo aldri av lyset.',
        'Im Perfekt: Partikel nach dem Partizip: Jeg har ikke slått av lyset. / Jeg har ikke slått det av.',
        'Reflexiv: Pronomen vor Partikel: Kle på deg! Hun la seg ned.'],
       table=(['Substantiv', 'Pronomen'], [['Ta på jakka!', 'Ta den på!'], ['Slå av TV-en!', 'Slå den av!'], ['Jeg fant ut svaret.', 'Jeg fant det ut.'], ['Hun tok opp problemet.', 'Hun tok det opp.'], ['Kast ut søpla!', 'Kast den ut!']]),
       ex=[('Kan du skru ned volumet? – Ja, jeg skal skru det ned.', 'Kannst du die Lautstärke leiser machen? – Ja, ich mache sie leiser.'), ('Han ga ikke opp.', 'Er gab nicht auf.'), ('Kle på deg, det er kaldt!', 'Zieh dich an, es ist kalt!')],
       mistakes=[('Slå av det!', 'Slå det av!', 'Pronomen vor der Partikel.'), ('Han ga opp ikke.', 'Han ga ikke opp.', '«ikke» vor der Partikel.')])
L.verb('slå av', 'ausschalten', 'slår av', 'slo av', 'har slått av', 'Husk å slå av lyset.', 'Denk daran, das Licht auszuschalten.')
L.verb('slå på', 'einschalten', 'slår på', 'slo på', 'har slått på', 'Slå på radioen!', 'Schalt das Radio ein!')
L.verb('skru ned', 'leiser drehen, herunterdrehen', 'skrur ned', 'skrudde ned', 'har skrudd ned', 'Skru ned varmen.', 'Dreh die Heizung herunter.')
L.verb('kaste ut', 'wegwerfen; hinauswerfen', 'kaster ut', 'kastet ut', 'har kastet ut', 'Kast ut den gamle maten.', 'Wirf das alte Essen weg.')
L.verb('kle på seg', 'sich anziehen', 'kler på seg', 'kledde på seg', 'har kledd på seg', 'Kle på deg, vi skal gå!', 'Zieh dich an, wir gehen!')
L.verb('ta av', 'ausziehen (Kleidung); abheben (Flugzeug)', 'tar av', 'tok av', 'har tatt av', 'Ta av deg skoene.', 'Zieh die Schuhe aus.')
L.verb('henge opp', 'aufhängen', 'henger opp', 'hengte opp', 'har hengt opp', 'Heng opp jakka di.', 'Häng deine Jacke auf.')
L.verb('rydde bort', 'wegräumen', 'rydder bort', 'ryddet bort', 'har ryddet bort', 'Rydd bort lekene!', 'Räum das Spielzeug weg!')
L.noun('volum', 'n', 'Lautstärke, Volumen', 'volumet', 'volum', 'volumene', 'Kan du skru opp volumet?', 'Kannst du die Lautstärke erhöhen?')
L.examples([('Ta av deg skoene i gangen, takk.', 'Zieh bitte die Schuhe im Flur aus.'), ('Har du slått av komfyren? – Ja, jeg slo den av.', 'Hast du den Herd ausgeschaltet? – Ja, ich habe ihn ausgeschaltet.'),
            ('Barna ryddet ikke bort lekene.', 'Die Kinder haben das Spielzeug nicht weggeräumt.'), ('Heng den opp, ikke legg den på gulvet!', 'Häng sie auf, leg sie nicht auf den Boden!'), ('Flyet tok av klokka seks.', 'Das Flugzeug hob um sechs ab.')])
L.dialog('Morgenstress', 'Ein Vater und sein Kind am Morgen.', ('Pappa', 'Emil'), [
    ('A', 'Emil, kle på deg! Bussen går om ti minutter.', 'Emil, zieh dich an! Der Bus fährt in zehn Minuten.'),
    ('B', 'Jeg finner ikke genseren min.', 'Ich finde meinen Pullover nicht.'),
    ('A', 'Den henger i gangen. Ta den på, og slå av TV-en!', 'Er hängt im Flur. Zieh ihn an und schalt den Fernseher aus!'),
    ('B', 'Jeg har slått den av allerede.', 'Ich habe ihn schon ausgeschaltet.'),
    ('A', 'Bra. Og ta med matpakka – ikke glem den igjen!', 'Gut. Und nimm die Brotdose mit – vergiss sie nicht wieder!'),
    ('B', 'Jeg har puttet den i sekken. Ha det!', 'Ich habe sie in den Rucksack gesteckt. Tschüss!')])
L.cw('Slå ___ av!', 'Schalt es aus!', ['det', 'den på', 'av det'], 'det', 'B1-partikkel-ordstilling')
L.cw('Ta ___ jakka!', 'Zieh die Jacke an!', ['på', 'den på', 'jakka på'], 'på', 'B1-partikkel-ordstilling')
L.cw('Han ga ___ opp.', 'Er gab nicht auf.', ['ikke', 'opp ikke', 'aldri ikke'], 'ikke', 'B1-partikkel-ordstilling')
L.cw('Kle på ___, det er kaldt!', 'Zieh dich an, es ist kalt!', ['deg', 'seg', 'du'], 'deg', 'B1-partikkel-ordstilling')
L.cw('Jeg har ikke ___ av lyset.', 'Ich habe das Licht nicht ausgeschaltet.', ['slått', 'slo', 'slå'], 'slått', 'B1-partikkel-ordstilling')
L.cw('Skru ___ ned, er du snill!', 'Dreh sie bitte leiser!', ['den', 'ned den', 'det ned'], 'den', 'B1-partikkel-ordstilling')
L.fix('Ta på den!', 'Ta den på!', 'order', 'Unbetontes Pronomen vor der Partikel.', 'B1-partikkel-ordstilling')
L.fix('Hun slo av ikke lyset.', 'Hun slo ikke av lyset.', 'order', '«ikke» vor der Partikel.', 'B1-partikkel-ordstilling')
L.fix('Jeg fant ut det.', 'Jeg fant det ut.', 'order', 'Pronomen vor der Partikel.', 'B1-partikkel-ordstilling')
L.mq('Slå av TV-en! (Pronomen)', ['Slå den av!'], 'Ersetze das Objekt durch ein Pronomen.', 'Pronomen', 'B1-partikkel-ordstilling')
L.mq('Hun tok opp problemet. (Pronomen)', ['Hun tok det opp.'], 'Ersetze das Objekt durch ein Pronomen.', 'Pronomen', 'B1-partikkel-ordstilling')
L.mq('Kast ut avisene! (Pronomen)', ['Kast dem ut!'], 'Ersetze das Objekt durch ein Pronomen.', 'Pronomen', 'B1-partikkel-ordstilling')
L.build('Hast du ihn ausgeschaltet?', 'Har du slått den av ?', ['av den'], 'B1-partikkel-ordstilling')
L.tno('Zieh die Schuhe aus.', ['Ta av deg skoene.', 'Ta av skoene.'], 'B1-partikkel-ordstilling')
L.tno('Häng sie auf! (die Jacke)', ['Heng den opp!'], 'B1-partikkel-ordstilling')
L.tno('Die Kinder haben das Spielzeug nicht weggeräumt.', ['Barna ryddet ikke bort lekene.', 'Barna har ikke ryddet bort lekene.'], 'B1-partikkel-ordstilling')
L.tde('Flyet tok av klokka seks.', ['Das Flugzeug hob um sechs ab.', 'Das Flugzeug ist um sechs gestartet.'], 'B1-partikkel-ordstilling')
L.word_in('ausschalten', 'slå av', None, 'B1-partikkel-ordstilling')
L.word_in('sich anziehen', 'kle på seg', None, 'B1-partikkel-ordstilling')
L.word_in('wegwerfen', 'kaste ut', None, 'B1-partikkel-ordstilling')
L.listen('Wo ist der Pullover?', 'Den henger i gangen.', ['Im Flur', 'Im Rucksack', 'Im Bad'], 'Im Flur')
L.listen('Was hat Emil schon gemacht?', 'Jeg har slått den av allerede.', ['Den Fernseher ausgeschaltet', 'Sich angezogen', 'Gefrühstückt'], 'Den Fernseher ausgeschaltet')
L.dict('Ta av deg skoene i gangen, takk.', 'Zieh bitte die Schuhe im Flur aus.')
L.dict('Har du slått av komfyren? Ja, jeg slo den av.', 'Hast du den Herd ausgeschaltet? Ja, ich habe ihn ausgeschaltet.')
L.dbuild('Schreibe einen Dialog (8 Zeilen): Zwei Mitbewohner bereiten die Wohnung für Gäste vor. Benutze mindestens sechs Partikelverben, auch mit Pronomen (Ta den …, Slå det …).',
         ['rydd bort', 'heng den opp', 'slå av / på', 'kast ut', 'skru ned / opp'],
         ['A: Gjestene kommer om en time! Kan du rydde bort klærne dine?', 'B: Jeg har ryddet dem bort allerede.', 'A: Bra. Og jakka di ligger på sofaen. Heng den opp!', 'B: Ok. Skal jeg kaste ut de gamle avisene?', 'A: Ja, kast dem ut. Og slå på oppvaskmaskinen.', 'B: Den er full, jeg slår den på nå.', 'A: Det er litt kaldt her. Kan du skru opp varmen?', 'B: Jeg skrur den opp. Slapp av, vi rekker det!'],
         ['Pronomen vor der Partikel.', 'Imperative korrekt.'])
L.speak('Slå av TV-en! – Jeg har slått den av allerede.', 'Schalt den Fernseher aus! – Ich habe ihn schon ausgeschaltet.')
L.save()

# ---------------- L03 Präfix oder Partikel ----------------
L = Lesson('B1-M12-L03', 'Oppdage eller finne ut? Präfixverben und Partikelverben',
           ['Präfixverben (oppdage, avlyse) und Partikelverben (finne ut, lyse av) unterscheiden', 'Formelle und informelle Varianten wählen', 'Partizipien von Partikelverben als Adjektive benutzen (en avlyst konsert)'], 'B1-M12-L02')
L.rule('B1-prefiks-partikkel', 'Präfix- und Partikelverben, Partizip als Adjektiv',
       ['Präfixverben: Das Präfix ist fest mit dem Verb verbunden: oppdage (entdecken), avlyse (absagen), utvikle (entwickeln), innføre (einführen), overføre (überweisen), fortsette (fortsetzen).',
        'Manche Paare: Partikelverb (Alltag) – Präfixverb (formell, oft übertragen): skrive under – underskrive (unterschreiben), legge fram – framlegge (vorlegen), sette opp – oppsette (selten). Bei Partizipien wird die Partikel oft vorangestellt: en underskrevet kontrakt, en påslått PC.',
        'Partizip als Adjektiv: avlyst (abgesagt), utsolgt (ausverkauft), påskrudd (eingeschaltet), avslått (ausgeschaltet/abgelehnt), ødelagt (kaputt).',
        'Bedeutung kann sich unterscheiden: slå av (ausschalten) – avslå (ablehnen); holde ut (aushalten) – utholde (formell, ertragen).'],
       table=(['Partikelverb', 'Präfixverb / Partizip', 'Deutsch'], [['skrive under', 'underskrive, underskrevet', 'unterschreiben'], ['slå av', 'avslått', 'ausschalten / ausgeschaltet'], ['slå av (et tilbud)', 'avslå', 'ablehnen'], ['legge fram', 'framlegge', 'vorlegen'], ['sette i gang', 'igangsette', 'in Gang setzen']]),
       ex=[('Søknaden ble avslått.', 'Der Antrag wurde abgelehnt.'), ('Kontrakten er underskrevet.', 'Der Vertrag ist unterschrieben.'), ('Vi oppdaget en feil i regningen.', 'Wir entdeckten einen Fehler in der Rechnung.')],
       mistakes=[('Søknaden ble slått av.', 'Søknaden ble avslått.', 'Ablehnen = avslå.'), ('en skrevet under kontrakt', 'en underskrevet kontrakt', 'Partizip als Adjektiv: Partikel vorne.')])
L.verb('oppdage', 'entdecken', 'oppdager', 'oppdaget', 'har oppdaget', 'Vi oppdaget en feil.', 'Wir entdeckten einen Fehler.')
L.verb('avslå', 'ablehnen', 'avslår', 'avslo', 'har avslått', 'De avslo tilbudet.', 'Sie lehnten das Angebot ab.')
L.verb('utvikle', 'entwickeln', 'utvikler', 'utviklet', 'har utviklet', 'Firmaet utvikler apper.', 'Die Firma entwickelt Apps.')
L.verb('innføre', 'einführen', 'innfører', 'innførte', 'har innført', 'Regjeringen innførte nye regler.', 'Die Regierung führte neue Regeln ein.')
L.verb('underskrive', 'unterschreiben', 'underskriver', 'underskrev', 'har underskrevet', 'Begge parter har underskrevet.', 'Beide Parteien haben unterschrieben.')
L.verb('igangsette', 'in Gang setzen, starten', 'igangsetter', 'igangsatte', 'har igangsatt', 'Prosjektet ble igangsatt i mai.', 'Das Projekt wurde im Mai gestartet.')
L.adj('ødelagt', 'kaputt', 'ødelagt', 'ødelagte', 'Telefonen er ødelagt.', 'Das Telefon ist kaputt.')
L.adj('påslått', 'eingeschaltet', 'påslått', 'påslåtte', 'Ikke la komfyren stå påslått.', 'Lass den Herd nicht eingeschaltet.')
L.adj('avlyst', 'abgesagt', 'avlyst', 'avlyste', 'Alle avlyste fly står på skjermen.', 'Alle gestrichenen Flüge stehen auf dem Bildschirm.')
L.examples([('Søknaden din om permisjon er dessverre avslått.', 'Dein Antrag auf Freistellung ist leider abgelehnt.'), ('Forskerne oppdaget en ny art.', 'Die Forscher entdeckten eine neue Art.'),
            ('Vi har innført nye rutiner på jobben.', 'Wir haben bei der Arbeit neue Abläufe eingeführt.'), ('Den ødelagte telefonen ligger i skuffen.', 'Das kaputte Telefon liegt in der Schublade.'), ('Etter at kontrakten var underskrevet, ble arbeidet igangsatt.', 'Nachdem der Vertrag unterschrieben war, wurde mit der Arbeit begonnen.')])
L.reading('Brev fra kommunen', [('Vi viser til din søknad om plass i barnehage datert 3. februar.', 'Wir beziehen uns auf Ihren Antrag auf einen Kindergartenplatz vom 3. Februar.'),
                                ('Søknaden om plass i Solsikken barnehage er dessverre avslått, da alle plasser er fylt opp.', 'Der Antrag auf einen Platz im Kindergarten Solsikken ist leider abgelehnt, da alle Plätze belegt sind.'),
                                ('Barnet ditt har i stedet fått tilbud om plass i Blåbærskogen barnehage fra 1. august.', 'Ihr Kind hat stattdessen das Angebot eines Platzes im Kindergarten Blåbærskogen ab 1. August erhalten.'),
                                ('Tilbudet må bekreftes innen tre uker. Underskrevet kontrakt sendes til kommunen.', 'Das Angebot muss innerhalb von drei Wochen bestätigt werden. Der unterschriebene Vertrag wird an die Gemeinde geschickt.'),
                                ('Dersom du ønsker å klage på vedtaket, må klagen leveres innen samme frist.', 'Falls Sie gegen den Bescheid Widerspruch einlegen möchten, muss dieser innerhalb derselben Frist eingereicht werden.')],
          [('Warum wurde der Antrag abgelehnt?', ['Alle Plätze sind belegt.', 'Der Antrag kam zu spät.', 'Das Kind ist zu jung.'], 'Alle Plätze sind belegt.'),
           ('Was bekommt das Kind stattdessen?', ['Einen Platz in einem anderen Kindergarten', 'Nichts', 'Einen Platz im nächsten Jahr'], 'Einen Platz in einem anderen Kindergarten'),
           ('Was muss man an die Gemeinde schicken?', ['Den unterschriebenen Vertrag', 'Eine Geburtsurkunde', 'Eine Gebühr'], 'Den unterschriebenen Vertrag')])
L.cw('Søknaden ble dessverre ___.', 'Der Antrag wurde leider abgelehnt.', ['avslått', 'slått av', 'avslo'], 'avslått', 'B1-prefiks-partikkel')
L.cw('Vi ___ en feil i regningen.', 'Wir entdeckten einen Fehler in der Rechnung.', ['oppdaget', 'dagte opp', 'oppdage'], 'oppdaget', 'B1-prefiks-partikkel')
L.cw('Kontrakten er ___.', 'Der Vertrag ist unterschrieben.', ['underskrevet', 'skrevet under', 'underskrev'], 'underskrevet', 'B1-prefiks-partikkel')
L.cw('Telefonen er ___.', 'Das Telefon ist kaputt.', ['ødelagt', 'lagt øde', 'ødelegge'], 'ødelagt', 'B1-prefiks-partikkel')
L.cw('Regjeringen ___ nye regler i fjor.', 'Die Regierung führte letztes Jahr neue Regeln ein.', ['innførte', 'førte inn', 'innfører'], 'innførte', 'B1-prefiks-partikkel')
L.cw('Husk å ___ av lyset.', 'Denk daran, das Licht auszuschalten.', ['slå', 'avslå', 'slått'], 'slå', 'B1-prefiks-partikkel')
L.fix('De slo av tilbudet mitt. (ablehnen)', 'De avslo tilbudet mitt.', 'word', 'Ablehnen = avslå.', 'B1-prefiks-partikkel')
L.fix('Vi fant opp en feil.', ['Vi oppdaget en feil.', 'Vi fant en feil.'], 'word', 'entdecken = oppdage / finne.', 'B1-prefiks-partikkel')
L.pick('Welcher Satz bedeutet «Er schaltete den Computer aus»?', ['Han slo av PC-en.', 'Han avslo PC-en.', 'Han slo PC-en.'], 'Han slo av PC-en.', prompt='Bedeutung', rule='B1-prefiks-partikkel')
L.tno('Der Antrag wurde abgelehnt.', ['Søknaden ble avslått.', 'Søknaden er avslått.'], 'B1-prefiks-partikkel')
L.tno('Die Firma entwickelt neue Produkte.', ['Firmaet utvikler nye produkter.', 'Bedriften utvikler nye produkter.'], 'B1-prefiks-partikkel')
L.tno('Lass den Herd nicht eingeschaltet.', ['Ikke la komfyren stå påslått.', 'Ikke la komfyren være påslått.'], 'B1-prefiks-partikkel')
L.tde('Etter at kontrakten var underskrevet, ble arbeidet igangsatt.', ['Nachdem der Vertrag unterschrieben war, wurde mit der Arbeit begonnen.', 'Nachdem der Vertrag unterschrieben war, wurde die Arbeit gestartet.'], 'B1-prefiks-partikkel')
L.word_in('entdecken', 'oppdage', None, 'B1-prefiks-partikkel')
L.word_in('ablehnen', 'avslå', None, 'B1-prefiks-partikkel')
L.word_in('kaputt', 'ødelagt', None, 'B1-prefiks-partikkel')
L.listen('Ab wann gilt der neue Platz?', 'Barnet ditt har i stedet fått tilbud om plass i Blåbærskogen barnehage fra 1. august.', ['Ab 1. August', 'Ab 3. Februar', 'Sofort'], 'Ab 1. August')
L.listen('Wie lange hat man Zeit zu bestätigen?', 'Tilbudet må bekreftes innen tre uker.', ['Drei Wochen', 'Drei Tage', 'Einen Monat'], 'Drei Wochen')
L.dict('Søknaden din om permisjon er dessverre avslått.', 'Dein Antrag auf Freistellung ist leider abgelehnt.')
L.dict('Vi har innført nye rutiner på jobben.', 'Wir haben bei der Arbeit neue Abläufe eingeführt.')
L.letter('Du hast den Brief der Gemeinde (Kindergartenplatz) bekommen. Schreibe eine formelle Antwort: Du nimmst das Angebot an ODER legst Widerspruch ein und begründest. Benutze Wörter der Lektion (avslått, underskrevet, oppdaget …).',
         ['jeg viser til', 'vedtaket', 'underskrevet kontrakt', 'jeg ønsker å klage', 'med vennlig hilsen'],
         'Emne: Klage på vedtak om barnehageplass\n\nHei,\n\njeg viser til brevet deres datert 20. mars. Jeg ønsker å klage på vedtaket om å avslå søknaden om plass i Solsikken barnehage. Blåbærskogen ligger åtte kilometer fra hjemmet vårt, og vi har ikke bil. Jeg har dessuten oppdaget at to familier i nabolaget har fått plass i Solsikken etter oss. Jeg ber derfor om at saken blir vurdert på nytt.\n\nMed vennlig hilsen\nAnna Weber',
         ['Formeller Aufbau.', 'Präfixverben korrekt.', 'Begründung klar.'], minWords=70)
L.speak('Søknaden ble avslått, men vi oppdaget en feil i vedtaket.', 'Der Antrag wurde abgelehnt, aber wir entdeckten einen Fehler im Bescheid.')
L.save()
