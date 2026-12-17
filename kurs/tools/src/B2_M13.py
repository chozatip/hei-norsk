import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Anrede und Höflichkeit ----------------
L = Lesson('B2-M13-L01', 'Du, De eller dere? Anrede im Norwegischen',
           ['Die norwegische Du-Kultur und ihre Ausnahmen verstehen', 'Anrede, Gruß und Abschluss in E-Mails passend wählen', 'Höflichkeit ohne «Sie» ausdrücken'], 'B2-M12-L03')
L.rule('B2-tiltale', 'Anrede und Höflichkeit',
       ['In Norwegen duzt man fast alle: Kollegen, Chefs, Ärzte, Lehrer, Behörden. Man benutzt meist den Vornamen.',
        '«De» (groß geschrieben, = Sie) ist heute sehr selten: nur noch in sehr formellen Briefen, gegenüber sehr alten Menschen oder bei der Königsfamilie. Viele junge Norweger empfinden «De» als steif.',
        '«dere» = ihr (Plural) – auch höflich gegenüber einer Firma oder Gruppe: Takk for at dere tok kontakt.',
        'Höflichkeit entsteht durch andere Mittel: Modalverben (Kunne du …?), «gjerne», «vær så snill», Präteritum (Jeg skulle gjerne …), «takk» – und durch einen freundlichen Ton.',
        'E-Mail-Anrede: Hei! / Hei, Kari! (Standard) – Kjære Kari (persönlich, warm) – God dag (formell, selten). Abschluss: Hilsen / Vennlig hilsen / Med vennlig hilsen (formell).',
        'Titel (herr, fru, doktor) benutzt man im Alltag kaum. «Herr Hansen» klingt altmodisch oder ironisch.'],
       table=(['Situation', 'Anrede', 'Abschluss'], [['Kollege', 'Hei, Ola!', 'Hilsen Kari'], ['Behörde (unbekannt)', 'Hei!', 'Vennlig hilsen'], ['sehr formell', 'God dag / Til …', 'Med vennlig hilsen'], ['Freund', 'Hei! / Heisann!', 'Klem / Snakkes!'], ['Firma', 'Hei! (… dere …)', 'Med vennlig hilsen']]),
       ex=[('Hei, Lise! Kunne du sende meg rapporten i dag?', 'Hallo Lise! Könntest du mir heute den Bericht schicken?'),
           ('Takk for at dere svarte så raskt.', 'Danke, dass Sie (Ihre Firma) so schnell geantwortet haben.'),
           ('Kunne De vennligst bekrefte mottakelsen?', 'Könnten Sie bitte den Empfang bestätigen? (sehr formell)')],
       mistakes=[('Sehr geehrter Herr Hansen → Høyt ærede herr Hansen', 'Hei, Per! / God dag!', 'Wörtliche Übersetzung wirkt seltsam.'), ('Kan De hjelpe meg? (zu einer Kollegin)', 'Kan du hjelpe meg?', 'Kolleginnen duzt man.')])
L.phrase('vær så snill', 'bitte (Bitte)', 'Kan du hjelpe meg, vær så snill?', 'Kannst du mir bitte helfen?')
L.phrase('vennligst', 'bitte (formell, schriftlich)', 'Vennligst svar innen fredag.', 'Bitte antworten Sie bis Freitag.')
L.phrase('med vennlig hilsen', 'mit freundlichen Grüßen', 'Med vennlig hilsen, Kari Nordmann', 'Mit freundlichen Grüßen, Kari Nordmann')
L.phrase('klem', 'Umarmung; liebe Grüße (unter Freunden)', 'Gleder meg til å se deg! Klem, Siri', 'Freue mich, dich zu sehen! Liebe Grüße, Siri')
L.phrase('snakkes', 'bis bald, man hört sich', 'Ha det, snakkes!', 'Tschüss, bis bald!')
L.noun('tiltale', 'm', 'Anrede', 'tiltalen', 'tiltaler', 'tiltalene', 'Hvilken tiltale bruker man i e-post?', 'Welche Anrede benutzt man in E-Mails?')
L.noun('mottaker', 'm', 'Empfänger(in)', 'mottakeren', 'mottakere', 'mottakerne', 'Skriv navnet på mottakeren.', 'Schreib den Namen des Empfängers.')
L.adj('stiv', 'steif', 'stivt', 'stive', 'Det høres litt stivt ut.', 'Das klingt etwas steif.')
L.adj('uformell', 'informell', 'uformelt', 'uformelle', 'Tonen er uformell på kontoret.', 'Der Ton im Büro ist informell.')
L.phrase('være dus', 'per du sein', 'Vi er dus med sjefen.', 'Wir duzen den Chef.')
L.examples([('I Norge er man dus med nesten alle.', 'In Norwegen duzt man fast alle.'),
            ('Hei! Jeg lurer på om dere har ledige rom i juli.', 'Hallo! Ich wollte fragen, ob Sie im Juli freie Zimmer haben.'),
            ('Vennligst ta med legitimasjon.', 'Bitte bringen Sie einen Ausweis mit.'),
            ('Tusen takk for hjelpen! Hilsen Jan', 'Vielen Dank für die Hilfe! Gruß Jan'),
            ('«De» høres stivt ut for mange unge.', '«De» klingt für viele junge Leute steif.')])
L.reading('Kulturforskjeller', [('Da Laura begynte å jobbe i Oslo, skrev hun «Sehr geehrte Frau Berg» på norsk: «Høyt ærede fru Berg».', 'Als Laura in Oslo zu arbeiten anfing, schrieb sie «Sehr geehrte Frau Berg» auf Norwegisch: «Høyt ærede fru Berg».'),
                                ('Kollegaen hennes lo: – Her sier vi bare «Hei, Anne!»', 'Ihre Kollegin lachte: – Hier sagen wir einfach «Hei, Anne!»'),
                                ('Laura syntes det var uhøflig å bruke fornavn til sjefen.', 'Laura fand es unhöflich, die Chefin mit Vornamen anzusprechen.'),
                                ('Men hun lærte fort at høflighet i Norge ligger i tonen, ikke i titlene.', 'Aber sie lernte schnell, dass Höflichkeit in Norwegen im Ton liegt, nicht in den Titeln.'),
                                ('Nå skriver hun «Hei, Anne! Kunne du se på dette når du har tid? Hilsen Laura».', 'Jetzt schreibt sie «Hallo Anne! Könntest du dir das ansehen, wenn du Zeit hast? Gruß Laura».')],
          [('Wie schrieb Laura zuerst?', ['Sehr förmlich', 'Sehr locker', 'Auf Deutsch'], 'Sehr förmlich'),
           ('Was fand Laura unhöflich?', ['Die Chefin mit Vornamen anzusprechen', 'Lange E-Mails', 'Keine Grüße'], 'Die Chefin mit Vornamen anzusprechen'),
           ('Wo liegt Höflichkeit in Norwegen laut Text?', ['Im Ton', 'In den Titeln', 'In langen Sätzen'], 'Im Ton')])
L.cw('Takk for at ___ svarte så raskt. (an eine Firma)', 'Danke, dass Sie so schnell geantwortet haben.', ['dere', 'De', 'du'], 'dere', 'B2-tiltale')
L.cw('___ svar innen fredag. (formell, schriftlich)', 'Bitte antworten Sie bis Freitag.', ['Vennligst', 'Snakkes', 'Klem'], 'Vennligst', 'B2-tiltale')
L.cw('Vi er ___ med sjefen.', 'Wir duzen den Chef.', ['dus', 'du', 'dusse'], 'dus', 'B2-tiltale')
L.cw('Det høres litt ___ ut.', 'Das klingt etwas steif.', ['stivt', 'stiv', 'stive'], 'stivt', 'B2-tiltale')
L.cw('Med vennlig ___', 'Mit freundlichen Grüßen', ['hilsen', 'hilse', 'hils'], 'hilsen', 'B2-tiltale')
L.cw('Ha det, ___!', 'Tschüss, bis bald!', ['snakkes', 'snakker', 'snakk'], 'snakkes', 'B2-tiltale')
L.pick('Wie beginnt man eine E-Mail an eine unbekannte Sachbearbeiterin bei NAV?', ['Hei!', 'Høyt ærede frue!', 'Heisann, jenta mi!'], 'Hei!', prompt='Anrede', rule='B2-tiltale')
L.pick('Welcher Abschluss passt an einen guten Freund?', ['Klem', 'Med vennlig hilsen', 'Vennligst'], 'Klem', prompt='Abschluss', rule='B2-tiltale')
L.pick('Wann benutzt man heute noch «De»?', ['In sehr formellen Briefen', 'Mit Kollegen', 'Beim Arzt'], 'In sehr formellen Briefen', prompt='Gebrauch', rule='B2-tiltale')
L.fix('Høyt ærede herr Olsen, jeg søker jobben.', ['Hei! Jeg søker stillingen.', 'Hei, Per! Jeg søker stillingen.'], 'style', 'Keine wörtliche deutsche Anrede.', 'B2-tiltale')
L.fix('Kan De gi meg saltet? (beim Familienessen)', 'Kan du sende meg saltet?', 'style', 'Familie: du.', 'B2-tiltale')
L.fix('Med vennlig hilsen og klem, Ola (E-Mail an die Bank)', 'Med vennlig hilsen, Ola', 'style', 'Kein «klem» an die Bank.', 'B2-tiltale')
L.tno('Könntest du mir heute den Bericht schicken?', ['Kunne du sende meg rapporten i dag?'], 'B2-tiltale')
L.tno('Bitte bringen Sie einen Ausweis mit.', ['Vennligst ta med legitimasjon.', 'Ta med legitimasjon, er du snill.'], 'B2-tiltale')
L.tno('In Norwegen duzt man fast alle.', ['I Norge er man dus med nesten alle.', 'I Norge sier man du til nesten alle.'], 'B2-tiltale')
L.tde('Høflighet i Norge ligger i tonen, ikke i titlene.', ['Höflichkeit liegt in Norwegen im Ton, nicht in den Titeln.', 'In Norwegen liegt Höflichkeit im Ton, nicht in den Titeln.'], 'B2-tiltale')
L.word_in('Anrede', 'tiltale', None, 'B2-tiltale')
L.word_in('Empfänger', 'mottaker', None, 'B2-tiltale')
L.word_in('informell', 'uformell', None, 'B2-tiltale')
L.listen('Was sagte die Kollegin zu Laura?', 'Her sier vi bare «Hei, Anne!»', ['Hier sagt man einfach «Hei, Anne!»', 'Schreib förmlicher!', 'Benutz «De»!'], 'Hier sagt man einfach «Hei, Anne!»')
L.listen('Wie bittet Laura heute?', 'Kunne du se på dette når du har tid?', ['Könntest du dir das ansehen?', 'Mach das sofort!', 'Ich brauche das jetzt.'], 'Könntest du dir das ansehen?')
L.dict('I Norge er man dus med nesten alle.', 'In Norwegen duzt man fast alle.')
L.dict('Takk for at dere svarte så raskt.', 'Danke, dass Sie so schnell geantwortet haben.')
L.message('Schreibe drei kurze E-Mails (je 2–3 Sätze) mit passender Anrede und passendem Abschluss: 1. an deine Kollegin Marte (Bitte um Unterlagen), 2. an ein Hotel (Frage nach freien Zimmern), 3. an eine Freundin (Einladung zum Essen).',
          ['Hei, …!', 'Kunne du …', 'dere', 'Vennlig hilsen', 'Klem'],
          '1. Hei, Marte! Kunne du sende meg referatet fra møtet i går? Takk! Hilsen Jan. – 2. Hei! Jeg lurer på om dere har et ledig dobbeltrom fra 12. til 14. juli. Hva koster det per natt? Vennlig hilsen Jan Weber. – 3. Hei, Silje! Har du lyst til å komme på middag på lørdag? Jeg lager lasagne. Klem, Jan',
          ['Passende Anrede.', 'Passender Abschluss.', 'Höflich ohne «De».'], minWords=40)
L.speak('Hei, Kari! Kunne du sende meg rapporten? Vennlig hilsen Jan.', 'Hallo Kari! Könntest du mir den Bericht schicken? Freundliche Grüße, Jan.')
L.save()

# ---------------- L02 Wortpaare formell / informell ----------------
L = Lesson('B2-M13-L02', 'Få eller motta? Wörter in zwei Registern',
           ['Formelle und informelle Synonyme unterscheiden', 'Wörter passend für Behördenbrief oder Gespräch wählen', 'Formelle Texte verstehen und in Alltagssprache übertragen'], 'B2-M13-L01')
L.rule('B2-register-ord', 'Formelle und informelle Wortpaare',
       ['Viele Alltagswörter haben ein formelleres Gegenstück: få → motta (erhalten), kjøpe → anskaffe (anschaffen), hjelpe → bistå (beistehen), begynne → påbegynne (beginnen), slutte → avslutte (beenden), spørre → forespørre (anfragen).',
        'Weitere: før → tidligere / forut for; nå → for tiden / per i dag; fordi → ettersom / da; men → imidlertid; derfor → følgelig; om → angående / vedrørende (betreffend).',
        'Das formelle Register findet man in Gesetzen, Behördenbriefen, Verträgen und wissenschaftlichen Texten.',
        'Im modernen Norwegisch (Klarspråk) bevorzugt man auch in offiziellen Texten oft die einfache Form. Zu viele formelle Wörter wirken bürokratisch.',
        'Für B2 wichtig: die formellen Wörter VERSTEHEN und in eigenen formellen Texten gezielt (nicht übertrieben) einsetzen.'],
       table=(['informell', 'formell', 'Deutsch'], [['få', 'motta', 'erhalten'], ['hjelpe', 'bistå', 'unterstützen'], ['kjøpe', 'anskaffe', 'anschaffen'], ['om', 'angående / vedrørende', 'betreffend'], ['men', 'imidlertid', 'jedoch'], ['derfor', 'følgelig', 'folglich']]),
       ex=[('Vi har mottatt Deres henvendelse angående husleie.', 'Wir haben Ihre Anfrage bezüglich der Miete erhalten.'),
           ('Kommunen kan bistå med søknaden.', 'Die Gemeinde kann beim Antrag unterstützen.'),
           ('Søknaden ble imidlertid avslått.', 'Der Antrag wurde jedoch abgelehnt.')],
       mistakes=[('Hei Ola! Jeg har mottatt meldingen din vedrørende pizza i kveld.', 'Hei Ola! Jeg fikk meldingen din om pizza i kveld.', 'Formelle Wörter wirken unter Freunden komisch.'), ('Imidlertid jeg er syk.', 'Jeg er imidlertid syk.', 'imidlertid steht meist im Mittelfeld.')])
L.verb('motta', 'erhalten (formell)', 'mottar', 'mottok', 'har mottatt', 'Vi har mottatt betalingen.', 'Wir haben die Zahlung erhalten.')
L.verb('bistå', 'beistehen, unterstützen', 'bistår', 'bisto', 'har bistått', 'Advokaten bistår deg i saken.', 'Der Anwalt unterstützt dich in dem Fall.')
L.verb('anskaffe', 'anschaffen', 'anskaffer', 'anskaffet', 'har anskaffet', 'Skolen skal anskaffe nye PC-er.', 'Die Schule soll neue PCs anschaffen.')
L.verb('avslutte', 'beenden, abschließen', 'avslutter', 'avsluttet', 'har avsluttet', 'Møtet ble avsluttet klokka tre.', 'Die Sitzung wurde um drei beendet.')
L.verb('avslå', 'ablehnen', 'avslår', 'avslo', 'har avslått', 'Søknaden ble avslått.', 'Der Antrag wurde abgelehnt.')
L.word('imidlertid', 'jedoch', 'adv', 'Det er imidlertid for sent.', 'Es ist jedoch zu spät.')
L.word('følgelig', 'folglich', 'adv', 'Følgelig må vi endre planen.', 'Folglich müssen wir den Plan ändern.')
L.word('angående', 'betreffend, bezüglich', 'prep', 'Jeg skriver angående fakturaen.', 'Ich schreibe bezüglich der Rechnung.')
L.word('ettersom', 'da, weil (formell)', 'konj', 'Ettersom fristen er ute, kan vi ikke behandle saken.', 'Da die Frist abgelaufen ist, können wir den Fall nicht bearbeiten.')
L.noun('henvendelse', 'm', 'Anfrage, Anliegen', 'henvendelsen', 'henvendelser', 'henvendelsene', 'Takk for din henvendelse.', 'Danke für Ihre Anfrage.')
L.examples([('Ettersom du ikke har betalt, sender vi en purring.', 'Da Sie nicht bezahlt haben, schicken wir eine Mahnung.'),
            ('Angående møtet: Vi flytter det til torsdag.', 'Bezüglich der Besprechung: Wir verlegen sie auf Donnerstag.'),
            ('Kurset avsluttes med en eksamen.', 'Der Kurs schließt mit einer Prüfung ab.'),
            ('Vi har imidlertid ikke mottatt dokumentene.', 'Wir haben die Unterlagen jedoch nicht erhalten.'),
            ('Følgelig blir prisen høyere.', 'Folglich wird der Preis höher.')])
L.reading('Brev fra Lånekassen', [('Vi viser til din henvendelse angående tilbakebetaling av studielån.', 'Wir beziehen uns auf Ihre Anfrage bezüglich der Rückzahlung des Studienkredits.'),
                                  ('Vi har mottatt dokumentasjon på at du er arbeidsledig.', 'Wir haben Unterlagen erhalten, dass Sie arbeitslos sind.'),
                                  ('Ettersom inntekten din er lav, kan du søke om betalingsutsettelse.', 'Da Ihr Einkommen niedrig ist, können Sie einen Zahlungsaufschub beantragen.'),
                                  ('Søknaden må imidlertid sendes innen 30 dager.', 'Der Antrag muss jedoch innerhalb von 30 Tagen gesendet werden.'),
                                  ('Har du spørsmål, kan saksbehandleren bistå deg.', 'Wenn Sie Fragen haben, kann der Sachbearbeiter Ihnen helfen.')],
          [('Worum geht es in dem Brief?', ['Um die Rückzahlung eines Studienkredits', 'Um eine Steuererklärung', 'Um eine Wohnung'], 'Um die Rückzahlung eines Studienkredits'),
           ('Was kann man beantragen?', ['Einen Zahlungsaufschub', 'Einen neuen Kredit', 'Ein Stipendium'], 'Einen Zahlungsaufschub'),
           ('Was bedeutet «bistå» hier?', ['helfen', 'ablehnen', 'bezahlen'], 'helfen')])
L.cw('Vi har ___ betalingen. (formell)', 'Wir haben die Zahlung erhalten.', ['mottatt', 'fått tak i', 'tatt'], 'mottatt', 'B2-register-ord')
L.cw('Jeg skriver ___ fakturaen.', 'Ich schreibe bezüglich der Rechnung.', ['angående', 'angå', 'om å'], 'angående', 'B2-register-ord')
L.cw('Søknaden ble ___.', 'Der Antrag wurde abgelehnt.', ['avslått', 'avslutt', 'avslo'], 'avslått', 'B2-register-ord')
L.cw('Det er ___ for sent.', 'Es ist jedoch zu spät.', ['imidlertid', 'følgelig', 'ettersom'], 'imidlertid', 'B2-register-ord')
L.cw('___ fristen er ute, kan vi ikke hjelpe.', 'Da die Frist abgelaufen ist, können wir nicht helfen.', ['Ettersom', 'Imidlertid', 'Angående'], 'Ettersom', 'B2-register-ord')
L.cw('Takk for din ___.', 'Danke für Ihre Anfrage.', ['henvendelse', 'henvisning', 'vending'], 'henvendelse', 'B2-register-ord')
L.word_in('formell für «hjelpe»', 'bistå', 'informell → formell', 'B2-register-ord')
L.word_in('formell für «kjøpe»', 'anskaffe', 'informell → formell', 'B2-register-ord')
L.word_in('formell für «derfor»', 'følgelig', 'informell → formell', 'B2-register-ord')
L.mq('Vi har mottatt Deres henvendelse angående parkering.', ['Vi har fått spørsmålet ditt om parkering.', 'Vi har fått meldingen din om parkering.', 'Vi har fått henvendelsen din om parkering.'], 'Schreibe in Alltagssprache (du-Form).', 'informell', 'B2-register-ord')
L.mq('Ettersom du ikke har betalt, påløper et gebyr.', ['Fordi du ikke har betalt, må du betale et gebyr.', 'Siden du ikke har betalt, må du betale et gebyr.', 'Du har ikke betalt, så du må betale et gebyr.'], 'Schreibe in Alltagssprache.', 'informell', 'B2-register-ord')
L.fix('Hei mamma! Jeg har mottatt pakken din, følgelig er jeg glad.', 'Hei mamma! Jeg har fått pakken din, så jeg er glad.', 'style', 'Familie: informell.', 'B2-register-ord')
L.fix('Imidlertid vi har ikke fått svar.', 'Vi har imidlertid ikke fått svar.', 'order', 'imidlertid im Mittelfeld.', 'B2-register-ord')
L.fix('Jeg skriver angående om leiligheten.', 'Jeg skriver angående leiligheten.', 'extra', 'angående = om.', 'B2-register-ord')
L.tno('Wir haben die Unterlagen jedoch nicht erhalten.', ['Vi har imidlertid ikke mottatt dokumentene.'], 'B2-register-ord')
L.tno('Der Anwalt unterstützt dich.', ['Advokaten bistår deg.'], 'B2-register-ord')
L.tno('Folglich müssen wir den Plan ändern.', ['Følgelig må vi endre planen.'], 'B2-register-ord')
L.tde('Ettersom inntekten din er lav, kan du søke om betalingsutsettelse.', ['Da dein Einkommen niedrig ist, kannst du einen Zahlungsaufschub beantragen.', 'Da Ihr Einkommen niedrig ist, können Sie einen Zahlungsaufschub beantragen.'], 'B2-register-ord')
L.word_in('Anfrage', 'henvendelse', None, 'B2-register-ord')
L.word_in('ablehnen', 'avslå', None, 'B2-register-ord')
L.word_in('jedoch', 'imidlertid', None, 'B2-register-ord')
L.listen('Was kann man laut Brief beantragen?', 'Du kan søke om betalingsutsettelse.', ['Zahlungsaufschub', 'Neues Darlehen', 'Steuerrückzahlung'], 'Zahlungsaufschub')
L.listen('Bis wann muss der Antrag kommen?', 'Søknaden må imidlertid sendes innen 30 dager.', ['Innerhalb von 30 Tagen', 'Innerhalb von 3 Tagen', 'Bis Jahresende'], 'Innerhalb von 30 Tagen')
L.dict('Vi har imidlertid ikke mottatt dokumentene.', 'Wir haben die Unterlagen jedoch nicht erhalten.')
L.dict('Jeg skriver angående fakturaen fra mars.', 'Ich schreibe bezüglich der Rechnung vom März.')
L.retell('Erkläre einer Freundin den Brief von Lånekassen in einfacher Alltagssprache (5–6 Sätze, du-Form, ohne formelle Wörter).',
         ['fått', 'fordi', 'men', 'hjelpe', 'om'],
         'Du har fått et brev fra Lånekassen om studielånet ditt. De har fått papirene som viser at du er arbeidsledig. Fordi du tjener lite nå, kan du søke om å vente med å betale. Men du må sende søknaden innen 30 dager. Hvis du lurer på noe, kan du ringe dem, og de hjelper deg.',
         ['Alle Informationen.', 'Konsequent informell.'],
         text=['Vi viser til din henvendelse angående tilbakebetaling av studielån.', 'Vi har mottatt dokumentasjon på at du er arbeidsledig.', 'Ettersom inntekten din er lav, kan du søke om betalingsutsettelse.', 'Søknaden må imidlertid sendes innen 30 dager.', 'Har du spørsmål, kan saksbehandleren bistå deg.'])
L.speak('Vi har imidlertid ikke mottatt svar angående søknaden.', 'Wir haben jedoch keine Antwort bezüglich des Antrags erhalten.')
L.save()

# ---------------- L03 Stilbrüche vermeiden ----------------
L = Lesson('B2-M13-L03', 'Stilbrudd: den Ton treffen',
           ['Stilbrüche in Texten erkennen', 'Ein Register im ganzen Text konsequent halten', 'Texte gezielt in ein anderes Register übertragen'], 'B2-M13-L02')
L.rule('B2-stilbrudd', 'Stilbrüche vermeiden',
       ['Ein Stilbruch entsteht, wenn formelle und informelle Elemente gemischt werden: «Vi viser til Deres henvendelse og synes det er sykt kult at du tok kontakt.»',
        'Prüfe vor dem Schreiben: Wer liest? (Freund, Kollege, Behörde) – Welche Textsorte? (SMS, E-Mail, Brief, Bericht) – Welcher Zweck? (informieren, bitten, beschweren)',
        'Konsistenz bei: Anrede (du/dere/De), Wortwahl (få/motta), Satzlänge, Füllwörter, Emojis, Abkürzungen, Gruß.',
        'Neutraler Standard (für die meisten E-Mails richtig): du-Form, klare Sätze, keine Slangwörter, keine übertrieben formellen Wörter.',
        'Bewusster Stilbruch ist ein Stilmittel in Werbung, Humor und Kolumnen – aber nur, wenn man das Register sicher beherrscht.'],
       table=(['Element', 'formell', 'neutral', 'informell'], [['Anrede', 'God dag', 'Hei!', 'Heisann!'], ['erhalten', 'motta', 'få', 'få'], ['sehr', 'særdeles', 'veldig', 'sykt'], ['Gruß', 'Med vennlig hilsen', 'Vennlig hilsen', 'Klem'], ['Emoji', 'nein', 'selten', 'ja']]),
       ex=[('Stilbrudd: «Kjære kunde! Takk for ordren din, den er megakul! Med vennlig hilsen»', 'Stilbruch: «Liebe Kundin! Danke für deine Bestellung, die ist megacool! Mit freundlichen Grüßen»'),
           ('Konsistent: «Hei! Takk for bestillingen. Den blir sendt i morgen. Vennlig hilsen»', 'Konsistent: «Hallo! Danke für die Bestellung. Sie wird morgen verschickt. Freundliche Grüße»'),
           ('Konsistent informell: «Hei! Pakka di kommer i morra! Klem»', 'Konsistent informell: «Hey! Dein Paket kommt morgen 😊 Liebe Grüße»')],
       mistakes=[('Ærede mottaker, det var digg å få brevet ditt.', 'Hei! Takk for brevet ditt.', 'Stilmischung.'), ('Hei! Vennligst bekreft deltakelse snarest. Klem', 'Hei! Kan du bekrefte at du kommer? Klem', 'Konsistent informell.')])
L.noun('stilbrudd', 'n', 'Stilbruch', 'stilbruddet', 'stilbrudd', 'stilbruddene', 'Teksten har flere stilbrudd.', 'Der Text hat mehrere Stilbrüche.')
L.noun('register', 'n', 'Register, Sprachebene', 'registeret', 'registre', 'registrene', 'Velg riktig register.', 'Wähle das richtige Register.')
L.noun('tekstsjanger', 'm', 'Textsorte', 'tekstsjangeren', 'tekstsjangre', 'tekstsjangrene', 'E-post er en egen tekstsjanger.', 'E-Mail ist eine eigene Textsorte.')
L.noun('bestilling', 'm', 'Bestellung', 'bestillingen', 'bestillinger', 'bestillingene', 'Takk for bestillingen!', 'Danke für die Bestellung!')
L.adj('konsekvent', 'konsequent', 'konsekvent', 'konsekvente', 'Vær konsekvent i stilen.', 'Sei konsequent im Stil.')
L.adj('nøytral', 'neutral', 'nøytralt', 'nøytrale', 'En nøytral tone passer best.', 'Ein neutraler Ton passt am besten.')
L.adj('passende', 'passend', 'passende', 'passende', 'Finn et passende ord.', 'Finde ein passendes Wort.')
L.verb('blande', 'mischen', 'blander', 'blandet', 'har blandet', 'Ikke bland formelt og uformelt.', 'Misch nicht formell und informell.')
L.verb('tilpasse', 'anpassen', 'tilpasser', 'tilpasset', 'har tilpasset', 'Tilpass språket til mottakeren.', 'Passe die Sprache an den Empfänger an.')
L.phrase('treffe tonen', 'den richtigen Ton treffen', 'Det er ikke lett å treffe tonen.', 'Es ist nicht leicht, den richtigen Ton zu treffen.')
L.examples([('Tilpass språket til mottakeren og situasjonen.', 'Passe die Sprache an den Empfänger und die Situation an.'),
            ('Reklamen bruker bevisst stilbrudd for å være morsom.', 'Die Werbung benutzt bewusst Stilbrüche, um witzig zu sein.'),
            ('I en jobbsøknad bør tonen være nøytral og positiv.', 'In einer Bewerbung sollte der Ton neutral und positiv sein.'),
            ('Han blandet engelsk og norsk i hver setning.', 'Er mischte in jedem Satz Englisch und Norwegisch.'),
            ('Hun traff tonen perfekt i talen.', 'Sie traf in der Rede genau den richtigen Ton.')])
L.reading('En e-post med problemer', [('Ærede kundeservice!', 'Geehrter Kundenservice!'),
                                      ('Jeg har mottatt en pakke fra dere, men den var helt ræva.', 'Ich habe ein Paket von Ihnen erhalten, aber es war total Schrott.'),
                                      ('Imidlertid er jeg sykt skuffa, ass.', 'Jedoch bin ich mega enttäuscht, echt.'),
                                      ('Vennligst send en ny asap!!!', 'Bitte schicken Sie asap ein neues!!!'),
                                      ('Klem fra Kim', 'Liebe Grüße von Kim')],
          [('Was ist das Problem dieser E-Mail?', ['Sie mischt formelle und sehr informelle Sprache.', 'Sie ist zu lang.', 'Sie hat keine Anrede.'], 'Sie mischt formelle und sehr informelle Sprache.'),
           ('Welches Wort ist vulgär?', ['ræva', 'imidlertid', 'vennligst'], 'ræva'),
           ('Welcher Gruß passt besser?', ['Vennlig hilsen Kim', 'Klem fra Kim', 'Snakkes, Kim'], 'Vennlig hilsen Kim')])
L.cw('Teksten har flere ___.', 'Der Text hat mehrere Stilbrüche.', ['stilbrudd', 'stilbrud', 'stilbrytninger'], 'stilbrudd', 'B2-stilbrudd')
L.cw('Tilpass språket til ___.', 'Passe die Sprache an den Empfänger an.', ['mottakeren', 'avsenderen', 'leseren sin'], 'mottakeren', 'B2-stilbrudd')
L.cw('Vær ___ i stilen.', 'Sei konsequent im Stil.', ['konsekvent', 'konsekvens', 'konsekvente'], 'konsekvent', 'B2-stilbrudd')
L.cw('En ___ tone passer best.', 'Ein neutraler Ton passt am besten.', ['nøytral', 'nøytralt', 'nøytrale'], 'nøytral', 'B2-stilbrudd')
L.cw('Ikke ___ formelt og uformelt.', 'Misch nicht formell und informell.', ['bland', 'blande', 'blandet'], 'bland', 'B2-stilbrudd')
L.cw('Det er ikke lett å treffe ___.', 'Es ist nicht leicht, den richtigen Ton zu treffen.', ['tonen', 'tone', 'lyden'], 'tonen', 'B2-stilbrudd')
L.pick('Welcher Satz passt NICHT in einen formellen Brief?', ['Det var helt rått!', 'Vi viser til brevet av 3. mai.', 'Vi ber om svar innen fredag.'], 'Det var helt rått!', prompt='Stilbruch', rule='B2-stilbrudd')
L.pick('Welche E-Mail ist konsistent neutral?', ['Hei! Takk for svaret. Jeg kommer gjerne på møtet. Vennlig hilsen Ola', 'Ærede herr! Takk ass. Klem Ola', 'Heisann! Vi viser til Deres henvendelse. Mvh'], 'Hei! Takk for svaret. Jeg kommer gjerne på møtet. Vennlig hilsen Ola', prompt='Konsistenz', rule='B2-stilbrudd')
L.fix('Vi viser til Deres brev og synes det er sykt kult.', ['Vi viser til Deres brev og setter stor pris på henvendelsen.', 'Vi viser til brevet ditt og setter stor pris på det.'], 'style', 'Stilbruch vermeiden.', 'B2-stilbrudd')
L.fix('Hei Siri! Følgelig blir det fest på lørdag!', 'Hei Siri! Så det blir fest på lørdag!', 'style', 'Informell: så statt følgelig.', 'B2-stilbrudd')
L.fix('Med vennlig hilsen og masse klemmer, direktør Olsen', 'Med vennlig hilsen, Per Olsen', 'style', 'Konsistent formell.', 'B2-stilbrudd')
L.tno('Passe die Sprache an den Empfänger an.', ['Tilpass språket til mottakeren.'], 'B2-stilbrudd')
L.tno('Der Text hat mehrere Stilbrüche.', ['Teksten har flere stilbrudd.'], 'B2-stilbrudd')
L.tno('Danke für die Bestellung!', ['Takk for bestillingen!'], 'B2-stilbrudd')
L.tde('Reklamen bruker bevisst stilbrudd for å være morsom.', ['Die Werbung benutzt bewusst Stilbrüche, um witzig zu sein.'], 'B2-stilbrudd')
L.word_in('Stilbruch', 'stilbrudd', None, 'B2-stilbrudd')
L.word_in('anpassen', 'tilpasse', None, 'B2-stilbrudd')
L.word_in('Textsorte', ['tekstsjanger', 'sjanger'], None, 'B2-stilbrudd')
L.listen('Was will Kim?', 'Vennligst send en ny så snart som mulig.', ['Ein neues Paket', 'Geld zurück', 'Einen Anruf'], 'Ein neues Paket')
L.listen('Was sollte man laut Lektion tun?', 'Tilpass språket til mottakeren og situasjonen.', ['Die Sprache an Empfänger und Situation anpassen', 'Immer formell schreiben', 'Immer Emojis benutzen'], 'Die Sprache an Empfänger und Situation anpassen')
L.dict('Tilpass språket til mottakeren og situasjonen.', 'Passe die Sprache an den Empfänger und die Situation an.')
L.dict('I en jobbsøknad bør tonen være nøytral og positiv.', 'In einer Bewerbung sollte der Ton neutral und positiv sein.')
L.letter('Schreibe die E-Mail von Kim an den Kundenservice neu (60–80 Wörter), konsequent in neutralem, höflichem Stil: Anrede, Problem, Bitte, Gruß.',
         ['Hei!', 'Jeg har fått', 'dessverre', 'Kan dere', 'Vennlig hilsen'],
         'Hei! Jeg har fått pakken med ordrenummer 45821 fra dere, men dessverre var innholdet ødelagt. Kaffetrakteren har en sprekk, og glasskanna er knust. Jeg er ganske skuffet, fordi jeg har ventet på den i to uker. Kan dere sende meg en ny så snart som mulig? Jeg legger ved bilder av skaden. Takk på forhånd for hjelpen. Vennlig hilsen Kim Larsen',
         ['Konsequent neutral.', 'Kein Slang, keine Emojis.', 'Klare Bitte.'], minWords=60)
L.speak('Tilpass språket til mottakeren, og ikke bland formelt og uformelt.', 'Passe die Sprache an den Empfänger an und misch nicht formell und informell.')
L.save()
