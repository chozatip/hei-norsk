import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Nachrichten: ifølge, skal ha ----------------
L = Lesson('B1-M23-L01', 'Nyhetene: ifølge politiet',
           ['Kurze Nachrichtenmeldungen verstehen', 'Quellen angeben mit ifølge, etter det … kjenner til', 'Unbestätigte Informationen mit «skal ha» + Partizip wiedergeben'], 'B1-M22-L03')
L.rule('B1-skal-ha', 'ifølge und «skal ha» (angeblich)',
       ['ifølge = laut, gemäß: Ifølge politiet kjørte bilen for fort. Ifølge NRK … – ifølge meg ist falsch; sag: etter min mening.',
        '«skal» + Infinitiv Perfekt (ha + Partizip) = angeblich, soll … haben: Mannen skal ha stjålet en bil. (Der Mann soll ein Auto gestohlen haben.)',
        'Präsens: Hun skal være syk. (Sie soll krank sein.) – Ähnlich: visstnok (angeblich), angivelig (angeblich, Pressesprache).',
        'Weitere Quellenformeln: Det opplyser politiet. (Das teilt die Polizei mit.) – Det bekrefter … overfor NTB. – Etter det NRK kjenner til, …',
        'Nachrichtentempus: Einleitung im Perfekt (En mann er arrestert …), Details im Präteritum (Ulykken skjedde klokka tre).'],
       table=(['Struktur', 'Beispiel', 'Bedeutung'], [['ifølge + Quelle', 'Ifølge politiet …', 'laut Polizei'], ['skal ha + Partizip', 'Han skal ha sett tyven.', 'Er soll den Dieb gesehen haben.'], ['skal være', 'Restauranten skal være god.', 'Das Restaurant soll gut sein.'], ['visstnok', 'Han er visstnok syk.', 'Er ist angeblich krank.']]),
       ex=[('Ifølge Meteorologisk institutt kommer det mye snø i natt.', 'Laut dem Meteorologischen Institut kommt heute Nacht viel Schnee.'), ('Tyven skal ha kommet inn gjennom et vindu.', 'Der Dieb soll durch ein Fenster hereingekommen sein.'), ('Ingen ble skadet, opplyser politiet.', 'Niemand wurde verletzt, teilt die Polizei mit.')],
       mistakes=[('Tyven skal har stjålet …', 'Tyven skal ha stjålet …', 'Nach skal: Infinitiv ha.'), ('Ifølge meg er det feil.', 'Etter min mening er det feil.', 'ifølge nur für Quellen.'), ('Han skal stjålet en bil.', 'Han skal ha stjålet en bil.', 'ha nicht vergessen.')])
L.word('ifølge', 'laut, gemäß', 'prep', 'Ifølge avisa er det kø på E18.', 'Laut Zeitung ist Stau auf der E18.')
L.word('visstnok', 'angeblich', 'adv', 'Hun skal visstnok flytte.', 'Sie zieht angeblich um.')
L.word('angivelig', 'angeblich (Pressesprache)', 'adv', 'Mannen er angivelig fra Bergen.', 'Der Mann ist angeblich aus Bergen.')
L.verb('opplyse', 'mitteilen, informieren', 'opplyser', 'opplyste', 'har opplyst', 'Det opplyser politiet til NRK.', 'Das teilt die Polizei NRK mit.')
L.verb('arrestere', 'festnehmen', 'arresterer', 'arresterte', 'har arrestert', 'To personer er arrestert.', 'Zwei Personen sind festgenommen worden.')
L.verb('stjele', 'stehlen', 'stjeler', 'stjal', 'har stjålet', 'Noen har stjålet sykkelen min.', 'Jemand hat mein Fahrrad gestohlen.')
L.adj('skadet', 'verletzt', 'skadet', 'skadede', 'To personer ble lettere skadet.', 'Zwei Personen wurden leicht verletzt.')
L.noun('nyhet', 'm', 'Nachricht', 'nyheten', 'nyheter', 'nyhetene', 'Jeg ser på nyhetene hver kveld.', 'Ich sehe jeden Abend die Nachrichten.')
L.noun('tyv', 'm', 'Dieb(in)', 'tyven', 'tyver', 'tyvene', 'Tyven ble tatt etter en time.', 'Der Dieb wurde nach einer Stunde gefasst.')
L.noun('kilde', 'm', 'Quelle', 'kilden', 'kilder', 'kildene', 'Hvem er kilden til saken?', 'Wer ist die Quelle der Geschichte?')
L.examples([('Ifølge NRK er veien stengt på grunn av ras.', 'Laut NRK ist die Straße wegen eines Erdrutschs gesperrt.'), ('Statsministeren skal ha visst om saken i flere uker.', 'Der Ministerpräsident soll seit mehreren Wochen von der Sache gewusst haben.'),
            ('En mann i 40-årene er arrestert etter ranet.', 'Ein Mann in den Vierzigern ist nach dem Raub festgenommen worden.'), ('Det nye kjøpesenteret skal være det største i Norden.', 'Das neue Einkaufszentrum soll das größte im Norden sein.'), ('Sjekk alltid kildene før du deler en nyhet.', 'Prüfe immer die Quellen, bevor du eine Nachricht teilst.')])
L.reading('Kortnytt', [('Innbrudd i Bergen sentrum: En butikk i Bergen ble utsatt for innbrudd i natt.', 'Einbruch im Zentrum von Bergen: In ein Geschäft in Bergen wurde heute Nacht eingebrochen.'),
                        ('Ifølge politiet skal tyvene ha tatt med seg mobiltelefoner for over 100 000 kroner.', 'Laut Polizei sollen die Diebe Handys im Wert von über 100 000 Kronen mitgenommen haben.'),
                        ('Et vitne skal ha sett to personer løpe fra stedet rundt klokka tre.', 'Ein Zeuge soll gegen drei Uhr zwei Personen vom Tatort weglaufen gesehen haben.'),
                        ('Ingen er foreløpig arrestert, opplyser politiet.', 'Bisher ist niemand festgenommen worden, teilt die Polizei mit.'),
                        ('Stengt vei: E16 over Filefjell er stengt på grunn av uvær.', 'Gesperrte Straße: Die E16 über das Filefjell ist wegen Unwetter gesperrt.'),
                        ('Ifølge Statens vegvesen åpner veien tidligst i morgen ettermiddag.', 'Laut Straßenbehörde öffnet die Straße frühestens morgen Nachmittag.')],
          [('Was wurde gestohlen?', ['Handys', 'Geld', 'Schmuck'], 'Handys'),
           ('Was soll der Zeuge gesehen haben?', ['Zwei weglaufende Personen', 'Ein Auto', 'Nichts'], 'Zwei weglaufende Personen'),
           ('Warum ist die E16 gesperrt?', ['Wegen Unwetter', 'Wegen eines Unfalls', 'Wegen Bauarbeiten'], 'Wegen Unwetter')])
L.cw('___ politiet kjørte bilen for fort.', 'Laut Polizei fuhr das Auto zu schnell.', ['Ifølge', 'Etter', 'Fra'], 'Ifølge', 'B1-skal-ha')
L.cw('Tyven skal ___ kommet inn gjennom vinduet.', 'Der Dieb soll durchs Fenster hereingekommen sein.', ['ha', 'har', 'hadde'], 'ha', 'B1-skal-ha')
L.cw('Restauranten skal ___ veldig god.', 'Das Restaurant soll sehr gut sein.', ['være', 'er', 'ha vært'], 'være', 'B1-skal-ha')
L.cw('Ingen ble skadet, ___ politiet.', 'Niemand wurde verletzt, teilt die Polizei mit.', ['opplyser', 'forteller seg', 'mener'], 'opplyser', 'B1-skal-ha')
L.cw('Noen har ___ sykkelen min.', 'Jemand hat mein Fahrrad gestohlen.', ['stjålet', 'stjal', 'stjelet'], 'stjålet', 'B1-skal-ha')
L.cw('Sjekk alltid ___ før du deler.', 'Prüfe immer die Quellen, bevor du teilst.', ['kildene', 'nyhetene', 'tyvene'], 'kildene', 'B1-skal-ha')
L.mq('Politiet sier at mannen stjal en bil.', ['Mannen skal ha stjålet en bil.', 'Ifølge politiet skal mannen ha stjålet en bil.'], 'Formuliere als unbestätigte Information mit «skal ha».', 'Pressesprache', 'B1-skal-ha')
L.mq('Folk sier at hotellet er dyrt.', ['Hotellet skal være dyrt.'], 'Formuliere mit «skal være».', 'Pressesprache', 'B1-skal-ha')
L.fix('Han skal har sett ulykken.', 'Han skal ha sett ulykken.', 'form', 'Nach skal: ha.', 'B1-skal-ha')
L.fix('Ifølge meg er filmen kjedelig.', ['Etter min mening er filmen kjedelig.', 'Jeg synes filmen er kjedelig.'], 'word', 'ifølge nur für Quellen.', 'B1-skal-ha')
L.fix('Hun skal flyttet til Tromsø.', 'Hun skal ha flyttet til Tromsø.', 'missing', 'skal ha + Partizip.', 'B1-skal-ha')
L.vconj('stjele – Präteritum', 'unregelmäßig', ['stjal'], 'B1-skal-ha')
L.vconj('stjele – Perfekt', 'unregelmäßig', ['har stjålet'], 'B1-skal-ha')
L.tno('Laut Zeitung ist Stau.', ['Ifølge avisa er det kø.', 'Ifølge avisen er det kø.'], 'B1-skal-ha')
L.tno('Er soll den Dieb gesehen haben.', ['Han skal ha sett tyven.'], 'B1-skal-ha')
L.tno('Zwei Personen wurden leicht verletzt.', ['To personer ble lettere skadet.'], 'B1-skal-ha')
L.tde('Statsministeren skal ha visst om saken i flere uker.', ['Der Ministerpräsident soll seit mehreren Wochen von der Sache gewusst haben.'], 'B1-skal-ha')
L.word_in('Quelle', 'kilde', None, 'B1-skal-ha')
L.word_in('festnehmen', 'arrestere', None, 'B1-skal-ha')
L.word_in('angeblich', ['visstnok', 'angivelig'], None, 'B1-skal-ha')
L.listen('Wann soll der Zeuge die Personen gesehen haben?', 'Et vitne skal ha sett to personer løpe fra stedet rundt klokka tre.', ['Gegen drei Uhr', 'Um Mitternacht', 'Am Morgen'], 'Gegen drei Uhr')
L.listen('Wann öffnet die Straße frühestens?', 'Veien åpner tidligst i morgen ettermiddag.', ['Morgen Nachmittag', 'Heute Abend', 'Nächste Woche'], 'Morgen Nachmittag')
L.dict('Ifølge politiet kjørte bilen for fort.', 'Laut Polizei fuhr das Auto zu schnell.')
L.dict('Tyven skal ha kommet inn gjennom et vindu.', 'Der Dieb soll durch ein Fenster hereingekommen sein.')
L.open('Schreibe eine kurze Nachrichtenmeldung (5–7 Sätze) über ein erfundenes Ereignis in deiner Stadt (Brand, Unfall, Diebstahl …). Benutze ifølge, skal ha + Partizip, opplyser und das Perfekt in der Einleitung.',
       ['ifølge', 'skal ha', 'opplyser', 'er arrestert / har skjedd'],
       'Brann i leilighet på Grünerløkka. En leilighet i tredje etasje har brent i natt. Ifølge brannvesenet startet brannen på kjøkkenet rundt klokka to. En nabo skal ha hørt røykvarsleren og ringt 110. Alle beboerne kom seg ut, og ingen ble skadet, opplyser politiet. Leiligheten er totalskadet. Årsaken er foreløpig ukjent.',
       ['Pressesprache.', 'skal ha korrekt.'])
L.speak('Ifølge politiet skal tyven ha kommet inn gjennom et vindu.', 'Laut Polizei soll der Dieb durch ein Fenster hereingekommen sein.')
L.save()

# ---------------- L02 Internet und soziale Medien ----------------
L = Lesson('B1-M23-L02', 'Å google, å dele, å laste ned',
           ['Über Internet und soziale Medien sprechen', 'Lehnwörter aus dem Englischen norwegisch beugen', 'Vor- und Nachteile sozialer Medien diskutieren'], 'B1-M23-L01')
L.rule('B1-laanord', 'Lehnwörter und Internetverben',
       ['Englische Verben bekommen norwegische Endungen (meist -et/-a): google – googler – googlet – har googlet; chatte – chatter – chattet; streame – streamet.',
        'Norwegische Wörter werden oft bevorzugt: laste ned (herunterladen), laste opp (hochladen), dele (teilen), lagre (speichern), logge inn/ut, abonnere på.',
        'Substantive bekommen Genus: en app – appen – apper; en e-post; en lenke (Link); et passord; en nettside; et innlegg (Post).',
        'Schreibung angepasst: mobil, sjekke (check), streame/strømme, mail = e-post, epost.',
        'Wichtige Präpositionen: på nett, på Instagram, på skjermen, i appen, legge ut på (posten auf).'],
       table=(['Englisch', 'Norwegisch', 'Formen'], [['google', 'google', 'googler – googlet – har googlet'], ['download', 'laste ned', 'laster ned – lastet ned'], ['share', 'dele', 'deler – delte – har delt'], ['save', 'lagre', 'lagrer – lagret – har lagret'], ['post', 'legge ut', 'legger ut – la ut – har lagt ut'], ['subscribe', 'abonnere på', 'abonnerer – abonnerte']]),
       ex=[('Jeg googlet adressen før jeg dro.', 'Ich habe die Adresse gegoogelt, bevor ich losgefahren bin.'), ('Hun la ut et bilde på Instagram.', 'Sie hat ein Bild auf Instagram gepostet.'), ('Husk å lagre dokumentet!', 'Denk daran, das Dokument zu speichern!')],
       mistakes=[('Jeg har googled det.', 'Jeg har googlet det.', 'Norwegische Endung -et.'), ('Jeg downloadet appen.', 'Jeg lastet ned appen.', 'Besser norwegisch: laste ned.'), ('på internettet', 'på nett / på Internett', 'Feste Wendung: på nett.')])
L.verb('google', 'googeln', 'googler', 'googlet', 'har googlet', 'Jeg googler alt.', 'Ich google alles.')
L.verb('laste ned', 'herunterladen', 'laster ned', 'lastet ned', 'har lastet ned', 'Last ned appen gratis.', 'Lade die App kostenlos herunter.')
L.verb('dele', 'teilen', 'deler', 'delte', 'har delt', 'Hun delte lenken med meg.', 'Sie hat den Link mit mir geteilt.')
L.verb('lagre', 'speichern', 'lagrer', 'lagret', 'har lagret', 'Har du lagret filen?', 'Hast du die Datei gespeichert?')
L.verb('legge ut', 'posten, veröffentlichen', 'legger ut', 'la ut', 'har lagt ut', 'Ikke legg ut bilder av barna!', 'Poste keine Bilder von den Kindern!')
L.noun('app', 'm', 'App', 'appen', 'apper', 'appene', 'Jeg betaler med appen.', 'Ich bezahle mit der App.')
L.noun('lenke', 'm', 'Link', 'lenken', 'lenker', 'lenkene', 'Trykk på lenken.', 'Klick auf den Link.')
L.noun('passord', 'n', 'Passwort', 'passordet', 'passord', 'passordene', 'Jeg har glemt passordet.', 'Ich habe das Passwort vergessen.')
L.noun('innlegg', 'n', 'Beitrag, Post', 'innlegget', 'innlegg', 'innleggene', 'Innlegget fikk tusen likerklikk.', 'Der Beitrag bekam tausend Likes.')
L.noun('skjerm', 'm', 'Bildschirm', 'skjermen', 'skjermer', 'skjermene', 'Barna sitter for mye foran skjermen.', 'Die Kinder sitzen zu viel vor dem Bildschirm.')
L.examples([('Har du lastet ned den nye versjonen?', 'Hast du die neue Version heruntergeladen?'), ('Jeg abonnerer på en podkast om historie.', 'Ich habe einen Podcast über Geschichte abonniert.'),
            ('Mange unge bruker over fire timer på skjermen hver dag.', 'Viele junge Menschen verbringen täglich über vier Stunden vor dem Bildschirm.'), ('Velg et sterkt passord.', 'Wähle ein starkes Passwort.'), ('Han streamet kampen på mobilen.', 'Er hat das Spiel auf dem Handy gestreamt.')])
L.dialog('Glemt passord', 'Eine Frau hilft ihrem Vater am Telefon.', ('Datter', 'Far'), [
    ('A', 'Hei pappa, hva er problemet?', 'Hallo Papa, was ist das Problem?'),
    ('B', 'Jeg får ikke logget inn i nettbanken. Jeg har glemt passordet.', 'Ich kann mich nicht ins Online-Banking einloggen. Ich habe das Passwort vergessen.'),
    ('A', 'Har du lastet ned BankID-appen?', 'Hast du die BankID-App heruntergeladen?'),
    ('B', 'Ja, i går. Men nå står det «feil kode» på skjermen.', 'Ja, gestern. Aber jetzt steht «falscher Code» auf dem Bildschirm.'),
    ('A', 'Trykk på «Glemt passord», så får du en lenke på SMS.', 'Drück auf «Passwort vergessen», dann bekommst du einen Link per SMS.'),
    ('B', 'Ah, nå fungerte det! Men husk at jeg googlet alt først, ikke sant?', 'Ah, jetzt hat es funktioniert! Aber denk dran, dass ich zuerst alles gegoogelt habe, nicht wahr?')])
L.cw('Jeg har ___ adressen.', 'Ich habe die Adresse gegoogelt.', ['googlet', 'googled', 'googla seg'], 'googlet', 'B1-laanord')
L.cw('Hun ___ et bilde på Instagram i går.', 'Sie hat gestern ein Bild auf Instagram gepostet.', ['la ut', 'legget ut', 'la opp'], 'la ut', 'B1-laanord')
L.cw('Husk å ___ dokumentet.', 'Denk daran, das Dokument zu speichern.', ['lagre', 'lage', 'legge'], 'lagre', 'B1-laanord')
L.cw('Last ___ appen gratis!', 'Lade die App kostenlos herunter!', ['ned', 'opp', 'ut'], 'ned', 'B1-laanord')
L.cw('Trykk på ___.', 'Klick auf den Link.', ['lenken', 'linken', 'lenka'], 'lenken', 'B1-laanord')
L.cw('Jeg abonnerer ___ en podkast.', 'Ich habe einen Podcast abonniert.', ['på', 'til', 'om'], 'på', 'B1-laanord')
L.vconj('dele – Präteritum', 'regelmäßig', ['delte'], 'B1-laanord')
L.vconj('legge ut – Präteritum', 'unregelmäßig', ['la ut'], 'B1-laanord')
L.vconj('chatte – Perfekt', 'Lehnwort', ['har chattet'], 'B1-laanord')
L.fix('Jeg har downloadet filen.', ['Jeg har lastet ned filen.'], 'word', 'Norwegisch: laste ned.', 'B1-laanord')
L.fix('Han har shared lenken.', ['Han har delt lenken.'], 'word', 'dele – delte – delt.', 'B1-laanord')
L.fix('Jeg fant det på internettet.', ['Jeg fant det på nett.', 'Jeg fant det på nettet.', 'Jeg fant det på Internett.'], 'word', 'på nett.', 'B1-laanord')
L.tno('Ich habe das Passwort vergessen.', ['Jeg har glemt passordet.'], 'B1-laanord')
L.tno('Hast du die Datei gespeichert?', ['Har du lagret filen?', 'Har du lagret fila?'], 'B1-laanord')
L.tno('Poste keine Bilder von den Kindern!', ['Ikke legg ut bilder av barna!'], 'B1-laanord')
L.tde('Mange unge bruker over fire timer på skjermen hver dag.', ['Viele junge Menschen verbringen täglich über vier Stunden vor dem Bildschirm.'], 'B1-laanord')
L.word_in('Bildschirm', 'skjerm', None, 'B1-laanord')
L.word_in('Beitrag, Post', 'innlegg', None, 'B1-laanord')
L.word_in('Passwort', 'passord', None, 'B1-laanord')
L.listen('Was hat der Vater vergessen?', 'Jeg har glemt passordet.', ['Das Passwort', 'Das Handy', 'Die Bankkarte'], 'Das Passwort')
L.listen('Wie bekommt er den Link?', 'Så får du en lenke på SMS.', ['Per SMS', 'Per E-Mail', 'Per Post'], 'Per SMS')
L.dict('Hun la ut et bilde på Instagram.', 'Sie hat ein Bild auf Instagram gepostet.')
L.dict('Har du lastet ned den nye versjonen?', 'Hast du die neue Version heruntergeladen?')
L.essay('Soziale Medien: Fluch oder Segen? Schreibe 100–120 Wörter mit Vor- und Nachteilen und deiner Meinung. Benutze mindestens fünf Internetverben (google, dele, legge ut, laste ned, lagre …).',
        ['dele', 'legge ut', 'laste ned', 'skjerm', 'på den ene siden', 'alt i alt'],
        'I dag bruker nesten alle sosiale medier hver dag. På den ene siden er det praktisk. Man kan dele bilder med familien, holde kontakten med venner i andre land og finne informasjon raskt. Jeg har for eksempel lastet ned en app der jeg lærer norsk. På den andre siden bruker mange altfor mye tid foran skjermen. Noen legger ut alt fra livet sitt, og det kan gi stress og dårlig selvtillit, særlig hos unge. Dessuten deler folk ofte falske nyheter uten å sjekke kildene. Alt i alt mener jeg at sosiale medier er nyttige, men at man må bruke dem med omtanke.',
        ['Verben korrekt gebeugt.', 'Argumentation.'], minWords=100)
L.speak('Jeg har lastet ned appen og delt lenken med deg.', 'Ich habe die App heruntergeladen und den Link mit dir geteilt.')
L.save()

# ---------------- L03 Schlagzeilen und Zeitungsartikel ----------------
L = Lesson('B1-M23-L03', 'Overskrifter og avisartikler',
           ['Schlagzeilen verstehen und selbst formulieren', 'Den Aufbau eines Zeitungsartikels erkennen', 'Einen Artikel kurz zusammenfassen'], 'B1-M23-L02')
L.rule('B1-overskrift', 'Die Sprache der Schlagzeilen',
       ['Schlagzeilen sind kurz: oft ohne Artikel und Hilfsverb: «Mann arrestert etter ran» (= En mann er arrestert …).',
        'Präsens statt Perfekt für aktuelle Ereignisse: «Statsministeren går av» (tritt zurück).',
        'Doppelpunkt nennt die Quelle oder Person: «Lege: – Sov mer!» / «NAV: Flere får jobb».',
        'Passivpartizip allein: «Vei stengt», «Tyv tatt», «Skole lagt ned».',
        'Artikelaufbau: Overskrift – ingress (fett gedruckter Einleitungssatz mit dem Wichtigsten) – brødtekst (Details) – Zitate mit Gedankenstrich: – Vi er glade, sier ordføreren.',
        'Zitate werden im Norwegischen oft mit Gedankenstrich (–) statt Anführungszeichen eingeleitet.'],
       table=(['Schlagzeile', 'Ganzer Satz'], [['Mann arrestert etter ran', 'En mann er arrestert etter et ran.'], ['Vei stengt', 'Veien er stengt.'], ['Ordfører går av', 'Ordføreren går av.'], ['Lege: – Sov mer!', 'En lege sier: Sov mer!'], ['Rekordvarme i Oslo', 'Det er rekordvarme i Oslo.']]),
       ex=[('«Tyv tatt på fersken» betyr at tyven ble tatt mens han stjal.', '«Dieb auf frischer Tat ertappt» bedeutet, dass der Dieb beim Stehlen erwischt wurde.'), ('– Dette er en stor dag for byen, sier ordføreren.', '– Das ist ein großer Tag für die Stadt, sagt der Bürgermeister.'), ('Ingressen forteller det viktigste i én eller to setninger.', 'Der Vorspann erzählt das Wichtigste in ein oder zwei Sätzen.')],
       mistakes=[('Skole er blitt lagt ned i går (Schlagzeile)', 'Skole lagt ned', 'Schlagzeile: kurz, ohne Hilfsverb.'), ('«Vi er glade» sier han.', '– Vi er glade, sier han.', 'Zitat mit Gedankenstrich und Komma.'), ('Ordføreren gikk av i dag (Schlagzeile)', 'Ordfører går av', 'Schlagzeile im Präsens.')])
L.noun('overskrift', 'm', 'Überschrift, Schlagzeile', 'overskriften', 'overskrifter', 'overskriftene', 'Overskriften var helt misvisende.', 'Die Schlagzeile war völlig irreführend.')
L.noun('ingress', 'm', 'Vorspann (Lead)', 'ingressen', 'ingresser', 'ingressene', 'Les ingressen først.', 'Lies zuerst den Vorspann.')
L.noun('artikkel', 'm', 'Artikel', 'artikkelen', 'artikler', 'artiklene', 'Har du lest artikkelen om skolen?', 'Hast du den Artikel über die Schule gelesen?')
L.noun('avis', 'm', 'Zeitung', 'avisen', 'aviser', 'avisene', 'Jeg leser avisa på mobilen.', 'Ich lese die Zeitung auf dem Handy.', defSgAlt='avisa')
L.noun('ordfører', 'm', 'Bürgermeister(in)', 'ordføreren', 'ordførere', 'ordførerne', 'Ordføreren åpnet den nye brua.', 'Der Bürgermeister eröffnete die neue Brücke.')
L.noun('journalist', 'm', 'Journalist(in)', 'journalisten', 'journalister', 'journalistene', 'Journalisten intervjuet naboene.', 'Die Journalistin interviewte die Nachbarn.')
L.noun('ran', 'n', 'Raub(überfall)', 'ranet', 'ran', 'ranene', 'Ranet skjedde i går kveld.', 'Der Raub geschah gestern Abend.')
L.verb('gå av', 'zurücktreten', 'går av', 'gikk av', 'har gått av', 'Ministeren gikk av etter skandalen.', 'Der Minister trat nach dem Skandal zurück.')
L.adj('misvisende', 'irreführend', 'misvisende', 'misvisende', 'Tittelen er misvisende.', 'Der Titel ist irreführend.')
L.phrase('på fersken', 'auf frischer Tat', 'Hun ble tatt på fersken.', 'Sie wurde auf frischer Tat ertappt.')
L.examples([('Overskriften lover mer enn artikkelen holder.', 'Die Schlagzeile verspricht mehr, als der Artikel hält.'), ('– Vi har ventet på dette i ti år, sier en fornøyd ordfører.', '– Wir haben zehn Jahre darauf gewartet, sagt ein zufriedener Bürgermeister.'),
            ('Lokalavisa skrev om dugnaden vår.', 'Die Lokalzeitung schrieb über unseren Arbeitseinsatz.'), ('Ranerne ble tatt på fersken.', 'Die Räuber wurden auf frischer Tat ertappt.'), ('Journalisten har snakket med flere vitner.', 'Der Journalist hat mit mehreren Zeugen gesprochen.')])
L.reading('Avisartikkel: Ny bybro åpnet', [('Ny bybro åpnet – syklister jubler', 'Neue Stadtbrücke eröffnet – Radfahrer jubeln'),
                                            ('Etter tre års bygging ble den nye gang- og sykkelbrua over elva åpnet i går.', 'Nach drei Jahren Bauzeit wurde gestern die neue Fußgänger- und Fahrradbrücke über den Fluss eröffnet.'),
                                            ('Brua kostet 120 millioner kroner og skal gjøre det tryggere å sykle til sentrum.', 'Die Brücke kostete 120 Millionen Kronen und soll das Radfahren ins Zentrum sicherer machen.'),
                                            ('– Dette er en stor dag for alle som sykler i byen, sa ordføreren da hun klippet snoren.', '– Das ist ein großer Tag für alle, die in der Stadt Rad fahren, sagte die Bürgermeisterin, als sie das Band durchschnitt.'),
                                            ('Ikke alle er fornøyde. Ifølge noen naboer er brua for stygg og for dyr.', 'Nicht alle sind zufrieden. Laut einigen Nachbarn ist die Brücke zu hässlich und zu teuer.'),
                                            ('– Pengene kunne vært brukt på skolene, sier Arne Lie (67).', '– Das Geld hätte für die Schulen verwendet werden können, sagt Arne Lie (67).')],
          [('Wie lange wurde gebaut?', ['Drei Jahre', 'Ein Jahr', 'Zehn Jahre'], 'Drei Jahre'),
           ('Was kostete die Brücke?', ['120 Millionen Kronen', '12 Millionen Kronen', '1,2 Milliarden Kronen'], '120 Millionen Kronen'),
           ('Was kritisiert Arne Lie?', ['Das Geld hätte den Schulen gehört.', 'Die Brücke ist zu schmal.', 'Die Eröffnung war zu spät.'], 'Das Geld hätte den Schulen gehört.')])
L.cw('Les ___ først – den forteller det viktigste.', 'Lies zuerst den Vorspann – er erzählt das Wichtigste.', ['ingressen', 'overskriften', 'avisen'], 'ingressen', 'B1-overskrift')
L.cw('Ministeren ___ av etter skandalen.', 'Der Minister trat nach dem Skandal zurück.', ['gikk', 'gått', 'går'], 'gikk', 'B1-overskrift')
L.cw('Tyven ble tatt på ___.', 'Der Dieb wurde auf frischer Tat ertappt.', ['fersken', 'fakta', 'friske'], 'fersken', 'B1-overskrift')
L.cw('Overskriften er ___.', 'Die Schlagzeile ist irreführend.', ['misvisende', 'misforstått', 'misfornøyd'], 'misvisende', 'B1-overskrift')
L.cw('___ åpnet den nye brua.', 'Der Bürgermeister eröffnete die neue Brücke.', ['Ordføreren', 'Ordførere', 'Ordføreret'], 'Ordføreren', 'B1-overskrift')
L.pick('Welche Schlagzeile passt zu: «Veien over fjellet er stengt på grunn av snø»?', ['Fjellovergang stengt av snø', 'Fjellovergangen er blitt stengt i går på grunn av snø', 'Snø!'], 'Fjellovergang stengt av snø', prompt='Schlagzeile', rule='B1-overskrift')
L.pick('Was bedeutet «Statsministeren går av»?', ['Der Ministerpräsident tritt zurück.', 'Der Ministerpräsident geht spazieren.', 'Der Ministerpräsident steigt aus dem Bus.'], 'Der Ministerpräsident tritt zurück.', prompt='Bedeutung', rule='B1-overskrift')
L.mq('En mann er arrestert etter et ran i Bergen.', ['Mann arrestert etter ran i Bergen'], 'Mache daraus eine Schlagzeile (ohne Artikel und Hilfsverb).', 'Schlagzeile', 'B1-overskrift')
L.mq('Skolen på Bakken er lagt ned.', ['Skole lagt ned på Bakken', 'Bakken skole lagt ned'], 'Mache daraus eine Schlagzeile.', 'Schlagzeile', 'B1-overskrift')
L.mq('Vei stengt', ['Veien er stengt.'], 'Schreibe die Schlagzeile als ganzen Satz.', 'Vollständiger Satz', 'B1-overskrift')
L.fix('«Vi er glade» sier ordføreren.', ['– Vi er glade, sier ordføreren.'], 'style', 'Norwegisches Zitat: Gedankenstrich und Komma.', 'B1-overskrift')
L.tno('Hast du den Artikel gelesen?', ['Har du lest artikkelen?'], 'B1-overskrift')
L.tno('Ich lese die Zeitung auf dem Handy.', ['Jeg leser avisa på mobilen.', 'Jeg leser avisen på mobilen.'], 'B1-overskrift')
L.tno('Die Journalistin interviewte die Nachbarn.', ['Journalisten intervjuet naboene.'], 'B1-overskrift')
L.tde('Overskriften lover mer enn artikkelen holder.', ['Die Schlagzeile verspricht mehr, als der Artikel hält.'], 'B1-overskrift')
L.word_in('Raub(überfall)', 'ran', None, 'B1-overskrift')
L.word_in('Bürgermeister', 'ordfører', None, 'B1-overskrift')
L.word_in('Zeitung', 'avis', None, 'B1-overskrift')
L.listen('Wie reagieren die Radfahrer?', 'Ny bybro åpnet – syklister jubler.', ['Sie jubeln.', 'Sie protestieren.', 'Sie sind gleichgültig.'], 'Sie jubeln.')
L.listen('Was sagen einige Nachbarn?', 'Ifølge noen naboer er brua for stygg og for dyr.', ['Zu hässlich und zu teuer', 'Zu klein', 'Sehr schön'], 'Zu hässlich und zu teuer')
L.dict('Dette er en stor dag for byen, sier ordføreren.', 'Das ist ein großer Tag für die Stadt, sagt der Bürgermeister.')
L.dict('Ingressen forteller det viktigste i én eller to setninger.', 'Der Vorspann erzählt das Wichtigste in ein oder zwei Sätzen.')
L.retell('Fasse den Artikel über die neue Brücke in 5–6 Sätzen zusammen (wer, was, wann, Kosten, Reaktionen). Schreibe dann eine eigene, alternative Schlagzeile.',
          ['ifølge', 'ordføreren', 'kostet', 'noen naboer', 'overskrift'],
          'I går ble en ny gang- og sykkelbru over elva åpnet. Den har tatt tre år å bygge og kostet 120 millioner kroner. Ordføreren klippet snoren og sa at det var en stor dag for syklistene. Brua skal gjøre det tryggere å sykle til sentrum. Men noen naboer er misfornøyde. De mener at brua er stygg og for dyr, og at pengene heller burde gått til skolene. – Min overskrift: «Dyr bru deler byen».',
          ['Vollständige Zusammenfassung.', 'Passende Schlagzeile.'])
L.speak('Vei stengt, mann arrestert, rekordvarme i Oslo.', 'Straße gesperrt, Mann festgenommen, Rekordhitze in Oslo.')
L.save()
