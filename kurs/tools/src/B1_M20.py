import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Behördensprache ----------------
L = Lesson('B1-M20-L01', 'NAV, Skatteetaten og skjemaer',
           ['Die wichtigsten norwegischen Behörden kennen', 'Behördensprache verstehen (Nominalstil, innen, i henhold til)', 'Ein Formular ausfüllen'], 'B1-M19-L03')
L.rule('B1-nominalstil', 'Behördensprache: Nominalstil',
       ['Behörden benutzen viele Substantive statt Verben: søke → søknad, betale → betaling, endre → endring, flytte → flytting, melde → melding.',
        'Typische Ausdrücke: innen (bis spätestens): Søknaden må sendes innen 1. mai. – i henhold til (gemäß) – på grunn av (wegen) – ved (bei): ved flytting.',
        'Oft Passiv: Skjemaet fylles ut og sendes til NAV. – Søknaden blir behandlet innen fire uker.',
        'Umformen hilft beim Verstehen: «Ved endring av adresse må melding sendes» = «Når du flytter, må du si fra».',
        'Wichtige Behörden: NAV (Arbeit und Soziales), Skatteetaten (Steuer, Folkeregister), UDI (Einwanderung), kommunen (Gemeinde), politiet (Pass).'],
       table=(['Verb', 'Substantiv', 'Behördensatz'], [['søke', 'en søknad', 'Søknaden behandles innen fire uker.'], ['betale', 'en betaling', 'Betaling skjer innen forfall.'], ['endre', 'en endring', 'Ved endring må du gi beskjed.'], ['flytte', 'en flytting', 'Flytting meldes til Folkeregisteret.'], ['melde', 'en melding', 'Send melding via Altinn.']]),
       ex=[('Søknaden må sendes innen 15. april.', 'Der Antrag muss bis spätestens 15. April geschickt werden.'), ('Ved flytting må du melde ny adresse til Skatteetaten.', 'Bei einem Umzug musst du die neue Adresse beim Finanzamt melden.'), ('Skjemaet fylles ut elektronisk.', 'Das Formular wird elektronisch ausgefüllt.')],
       mistakes=[('Søknaden må sendes til 15. april. (spätestens)', 'Søknaden må sendes innen 15. april.', 'spätestens bis = innen.'), ('Ved flytte …', 'Ved flytting …', 'Nach ved ein Substantiv.'), ('Skjemaet fyller ut.', 'Skjemaet fylles ut.', 's-Passiv.')])
L.noun('skjema', 'n', 'Formular', 'skjemaet', 'skjemaer', 'skjemaene', 'Fyll ut skjemaet med blokkbokstaver.', 'Füll das Formular in Druckbuchstaben aus.')
L.noun('etat', 'm', 'Behörde, Amt', 'etaten', 'etater', 'etatene', 'Skatteetaten sender skattemeldingen i mars.', 'Das Finanzamt schickt die Steuererklärung im März.')
L.noun('endring', 'm', 'Änderung', 'endringen', 'endringer', 'endringene', 'Har det vært noen endringer?', 'Gab es Änderungen?')
L.noun('melding', 'm', 'Meldung, Nachricht', 'meldingen', 'meldinger', 'meldingene', 'Du får melding når søknaden er behandlet.', 'Du bekommst Bescheid, wenn der Antrag bearbeitet ist.')
L.noun('vedtak', 'n', 'Bescheid, Beschluss', 'vedtaket', 'vedtak', 'vedtakene', 'Du kan klage på vedtaket.', 'Du kannst gegen den Bescheid Einspruch erheben.')
L.noun('klage', 'm', 'Beschwerde, Einspruch', 'klagen', 'klager', 'klagene', 'Klagen må sendes innen tre uker.', 'Der Einspruch muss innerhalb von drei Wochen geschickt werden.')
L.verb('fylle ut', 'ausfüllen', 'fyller ut', 'fylte ut', 'har fylt ut', 'Har du fylt ut skjemaet?', 'Hast du das Formular ausgefüllt?')
L.verb('behandle', 'bearbeiten; behandeln', 'behandler', 'behandlet', 'har behandlet', 'Søknaden din blir behandlet nå.', 'Dein Antrag wird gerade bearbeitet.')
L.word('innen', 'bis spätestens, innerhalb', 'prep', 'Svar innen fredag.', 'Antworte bis spätestens Freitag.')
L.phrase('i henhold til', 'gemäß', 'I henhold til loven har du rett til tolk.', 'Gemäß dem Gesetz hast du Anspruch auf einen Dolmetscher.')
L.examples([('Vedtaket ble sendt til deg i posten.', 'Der Bescheid wurde dir per Post geschickt.'), ('Du kan klage på vedtaket innen tre uker.', 'Du kannst innerhalb von drei Wochen gegen den Bescheid Einspruch erheben.'),
            ('Alle endringer må meldes til NAV.', 'Alle Änderungen müssen dem NAV gemeldet werden.'), ('Skattemeldingen må leveres innen 30. april.', 'Die Steuererklärung muss bis spätestens 30. April abgegeben werden.'), ('Behandlingstiden er cirka seks uker.', 'Die Bearbeitungszeit beträgt etwa sechs Wochen.')])
L.reading('Brev fra NAV', [('Vi har mottatt søknaden din om dagpenger.', 'Wir haben deinen Antrag auf Arbeitslosengeld erhalten.'),
                           ('Søknaden vil bli behandlet innen fire uker.', 'Der Antrag wird innerhalb von vier Wochen bearbeitet.'),
                           ('For at vi skal kunne behandle søknaden, må du sende oss arbeidsavtalen og siste lønnsslipp.', 'Damit wir den Antrag bearbeiten können, musst du uns den Arbeitsvertrag und die letzte Gehaltsabrechnung schicken.'),
                           ('Dokumentasjonen må lastes opp på nav.no innen 14 dager.', 'Die Unterlagen müssen innerhalb von 14 Tagen auf nav.no hochgeladen werden.'),
                           ('Ved endringer i situasjonen din, for eksempel ny jobb, må du gi beskjed med en gang.', 'Bei Änderungen deiner Situation, zum Beispiel einer neuen Stelle, musst du sofort Bescheid geben.'),
                           ('Hvis du er uenig i vedtaket, har du rett til å klage.', 'Wenn du mit dem Bescheid nicht einverstanden bist, hast du das Recht, Einspruch zu erheben.')],
          [('Wofür ist der Antrag?', ['Arbeitslosengeld', 'Kindergeld', 'Wohngeld'], 'Arbeitslosengeld'),
           ('Was muss geschickt werden?', ['Arbeitsvertrag und Gehaltsabrechnung', 'Pass und Foto', 'Mietvertrag'], 'Arbeitsvertrag und Gehaltsabrechnung'),
           ('Bis wann?', ['Innerhalb von 14 Tagen', 'Innerhalb von vier Wochen', 'Sofort'], 'Innerhalb von 14 Tagen')])
L.cw('Søknaden må sendes ___ 1. mai.', 'Der Antrag muss bis spätestens 1. Mai geschickt werden.', ['innen', 'til', 'før at'], 'innen', 'B1-nominalstil')
L.cw('Ved ___ må du melde ny adresse.', 'Bei einem Umzug musst du die neue Adresse melden.', ['flytting', 'flytte', 'flyttet'], 'flytting', 'B1-nominalstil')
L.cw('Skjemaet ___ ut elektronisk.', 'Das Formular wird elektronisch ausgefüllt.', ['fylles', 'fyller', 'fylt'], 'fylles', 'B1-nominalstil')
L.cw('Du kan klage på ___.', 'Du kannst gegen den Bescheid Einspruch erheben.', ['vedtaket', 'skjemaet', 'etaten'], 'vedtaket', 'B1-nominalstil')
L.cw('Søknaden din blir ___ nå.', 'Dein Antrag wird gerade bearbeitet.', ['behandlet', 'behandler', 'behandle'], 'behandlet', 'B1-nominalstil')
L.cw('___ loven har du rett til tolk.', 'Gemäß dem Gesetz hast du Anspruch auf einen Dolmetscher.', ['I henhold til', 'Innen', 'Ved'], 'I henhold til', 'B1-nominalstil')
L.mq('endre', ['endring', 'en endring'], 'Bilde das Substantiv.', 'Nominalstil', 'B1-nominalstil')
L.mq('betale', ['betaling', 'en betaling'], 'Bilde das Substantiv.', 'Nominalstil', 'B1-nominalstil')
L.mq('Når du flytter, må du si fra.', ['Ved flytting må du si fra.', 'Ved flytting må du gi beskjed.', 'Ved flytting må det gis beskjed.'], 'Formuliere im Behördenstil mit «Ved …».', 'Nominalstil', 'B1-nominalstil')
L.fix('Klagen må sendes til tre uker.', 'Klagen må sendes innen tre uker.', 'preposition', 'innerhalb von = innen.', 'B1-nominalstil')
L.fix('Skjemaet fyller ut på nett.', 'Skjemaet fylles ut på nett.', 'form', 's-Passiv.', 'B1-nominalstil')
L.fix('Ved endre av adresse …', 'Ved endring av adresse …', 'form', 'Nach ved: Substantiv.', 'B1-nominalstil')
L.tno('Hast du das Formular ausgefüllt?', ['Har du fylt ut skjemaet?'], 'B1-nominalstil')
L.tno('Antworte bis spätestens Freitag.', ['Svar innen fredag.'], 'B1-nominalstil')
L.tno('Gab es Änderungen?', ['Har det vært noen endringer?', 'Har det vært endringer?'], 'B1-nominalstil')
L.tde('Alle endringer må meldes til NAV.', ['Alle Änderungen müssen dem NAV gemeldet werden.', 'Alle Änderungen müssen an NAV gemeldet werden.'], 'B1-nominalstil')
L.word_in('Formular', 'skjema', None, 'B1-nominalstil')
L.word_in('Bescheid', 'vedtak', None, 'B1-nominalstil')
L.word_in('Einspruch, Beschwerde', 'klage', None, 'B1-nominalstil')
L.listen('Wie lange dauert die Bearbeitung?', 'Søknaden vil bli behandlet innen fire uker.', ['Bis zu vier Wochen', 'Zwei Tage', 'Drei Monate'], 'Bis zu vier Wochen')
L.listen('Was hat man, wenn man nicht einverstanden ist?', 'Hvis du er uenig i vedtaket, har du rett til å klage.', ['Das Recht auf Einspruch', 'Keine Möglichkeit', 'Einen Termin'], 'Das Recht auf Einspruch')
L.dict('Søknaden må sendes innen 15. april.', 'Der Antrag muss bis spätestens 15. April geschickt werden.')
L.dict('Du kan klage på vedtaket innen tre uker.', 'Du kannst innerhalb von drei Wochen Einspruch einlegen.')
L.open('«Übersetze» diese Behördensätze in einfaches Norwegisch (Verben statt Substantive): 1. Ved endring av adresse må melding sendes til Folkeregisteret. 2. Betaling skjer innen forfall. 3. Søknaden behandles i henhold til gjeldende regler. 4. Ved sykdom må arbeidsgiver varsles.',
       ['når du flytter', 'du må betale', 'vi behandler', 'når du er syk'],
       '1. Når du flytter, må du si fra til Folkeregisteret. 2. Du må betale før fristen. 3. Vi behandler søknaden etter de reglene som gjelder nå. 4. Når du er syk, må du si fra til sjefen din.',
       ['Inhalt korrekt.', 'Einfache Verbalsätze.'])
L.speak('Søknaden må sendes innen fredag, og skjemaet fylles ut på nett.', 'Der Antrag muss bis Freitag geschickt werden, und das Formular wird online ausgefüllt.')
L.save()

# ---------------- L02 Daten und Termine ----------------
L = Lesson('B1-M20-L02', 'Personnummer og timeavtale',
           ['Datum, Ordinalzahlen und Uhrzeiten formell angeben', 'Persönliche Daten am Telefon buchstabieren und nennen', 'Einen Termin bei einer Behörde vereinbaren'], 'B1-M20-L01')
L.rule('B1-dato-tall', 'Datum, Ordinalzahlen, Uhrzeit',
       ['Datum: den femte mai / 5. mai; mit Jahr: 5. mai 2026 (to tusen og tjueseks). Tag vor Monat, Monate klein geschrieben.',
        'Ordinalzahlen: første, andre, tredje, fjerde, femte, sjette, sjuende/syvende, åttende, niende, tiende, ellevte, tolvte … tjuende, tjueførste, trettiende.',
        'Geburtsdatum: Jeg er født 3. juli 1988 (den tredje juli nittenåttiåtte). – Jahreszahlen vor 2000: nitten hundre og åttiåtte oder nittenåttiåtte.',
        'Uhrzeit formell: kl. 14.30 (klokka fjorten tretti). Alltag: halv tre.',
        'Personnummer: elf Ziffern = fødselsdato (6) + personnummer (5). Telefonnummern liest man paarweise: 91 23 45 67 = nittien tjuetre førtifem sekstisju.'],
       table=(['Zahl', 'Ordinal', 'Datum'], [['1', 'første', '1. januar'], ['2', 'andre', '2. februar'], ['3', 'tredje', '3. mars'], ['7', 'sjuende / syvende', '7. juli'], ['12', 'tolvte', '12. desember'], ['21', 'tjueførste', '21. juni'], ['30', 'trettiende', '30. april']]),
       ex=[('Jeg er født den tjueandre august nittenåttifem.', 'Ich bin am zweiundzwanzigsten August 1985 geboren.'), ('Timen er tirsdag 4. mars klokka 10.15.', 'Der Termin ist Dienstag, 4. März, um 10.15 Uhr.'), ('Nummeret mitt er 98 76 54 32.', 'Meine Nummer ist 98 76 54 32.')],
       mistakes=[('den andrede mai', 'den andre mai', 'Ordinal 2: andre.'), ('Mai 5.', '5. mai', 'Tag vor Monat.'), ('i 5. mai', '5. mai / den 5. mai', 'Datum ohne Präposition.')])
L.noun('personnummer', 'n', 'Personennummer', 'personnummeret', 'personnummer', 'personnumrene', 'Kan jeg få personnummeret ditt?', 'Kann ich deine Personennummer haben?')
L.noun('fødselsdato', 'm', 'Geburtsdatum', 'fødselsdatoen', 'fødselsdatoer', 'fødselsdatoene', 'Skriv fødselsdatoen din her.', 'Schreib dein Geburtsdatum hier.')
L.noun('timeavtale', 'm', 'Termin', 'timeavtalen', 'timeavtaler', 'timeavtalene', 'Jeg vil gjerne bestille en timeavtale.', 'Ich möchte gern einen Termin vereinbaren.')
L.noun('saksnummer', 'n', 'Aktenzeichen', 'saksnummeret', 'saksnummer', 'saksnumrene', 'Har du saksnummeret?', 'Hast du das Aktenzeichen?')
L.noun('legitimasjon', 'm', 'Ausweis', 'legitimasjonen', 'legitimasjoner', 'legitimasjonene', 'Husk å ta med legitimasjon.', 'Denk daran, einen Ausweis mitzubringen.')
L.verb('stave', 'buchstabieren', 'staver', 'stavet', 'har stavet', 'Kan du stave etternavnet ditt?', 'Kannst du deinen Nachnamen buchstabieren?')
L.word('tredje', 'dritte', 'num', 'Det er tredje gang jeg ringer.', 'Es ist das dritte Mal, dass ich anrufe.')
L.word('femte', 'fünfte', 'num', 'Vi bor i femte etasje.', 'Wir wohnen im fünften Stock.')
L.word('tolvte', 'zwölfte', 'num', 'Den tolvte desember har hun bursdag.', 'Am zwölften Dezember hat sie Geburtstag.')
L.word('tjueførste', 'einundzwanzigste', 'num', 'Den tjueførste juni er den lengste dagen.', 'Der einundzwanzigste Juni ist der längste Tag.')
L.examples([('Jeg har fått en time den niende oktober klokka ni.', 'Ich habe einen Termin am neunten Oktober um neun Uhr.'), ('Kan du gjenta nummeret, vær så snill?', 'Kannst du die Nummer bitte wiederholen?'),
            ('Etternavnet mitt staves M-Ü-L-L-E-R.', 'Mein Nachname wird M-Ü-L-L-E-R buchstabiert.'), ('Ta med pass eller annen gyldig legitimasjon.', 'Bring einen Pass oder einen anderen gültigen Ausweis mit.'), ('Saksnummeret står øverst i brevet.', 'Das Aktenzeichen steht oben im Brief.')])
L.dialog('Telefon til politiet: passtime', 'Eine Frau ruft wegen eines Passtermins an.', ('Politiet', 'Julia'), [
    ('A', 'Politiet, passkontoret. Hva kan jeg hjelpe deg med?', 'Polizei, Passbüro. Womit kann ich dir helfen?'),
    ('B', 'Jeg vil gjerne bestille time for å fornye passet mitt.', 'Ich möchte gern einen Termin vereinbaren, um meinen Pass zu erneuern.'),
    ('A', 'Kan jeg få fødselsnummeret ditt?', 'Kann ich deine Personennummer haben?'),
    ('B', 'Ja, det er 030788 12345. Etternavnet mitt er Schröder, det staves S-C-H-R-Ø-D-E-R.', 'Ja, das ist 030788 12345. Mein Nachname ist Schröder, das buchstabiert man S-C-H-R-Ø-D-E-R.'),
    ('A', 'Takk. Første ledige time er onsdag den tolvte mars klokka 13.45.', 'Danke. Der erste freie Termin ist Mittwoch, der zwölfte März, um 13.45 Uhr.'),
    ('B', 'Det passer fint. Må jeg ta med noe?', 'Das passt gut. Muss ich etwas mitbringen?'),
    ('A', 'Ja, det gamle passet og bankkort for betaling.', 'Ja, den alten Pass und eine Bankkarte zum Bezahlen.')])
L.cw('Jeg er født den ___ juli. (3.)', 'Ich bin am dritten Juli geboren.', ['tredje', 'tredde', 'tre'], 'tredje', 'B1-dato-tall')
L.cw('Vi bor i ___ etasje. (5.)', 'Wir wohnen im fünften Stock.', ['femte', 'femtende', 'fem'], 'femte', 'B1-dato-tall')
L.cw('Det er ___ gang jeg ringer. (2.)', 'Es ist das zweite Mal, dass ich anrufe.', ['andre', 'annen', 'toende'], 'andre', 'B1-dato-tall')
L.cw('Kan du ___ navnet ditt?', 'Kannst du deinen Namen buchstabieren?', ['stave', 'skrive', 'si'], 'stave', 'B1-dato-tall')
L.cw('Husk å ta med ___.', 'Denk daran, einen Ausweis mitzubringen.', ['legitimasjon', 'personnummer', 'saksnummer'], 'legitimasjon', 'B1-dato-tall')
L.word_in('12. (Ordinalzahl)', 'tolvte', None, 'B1-dato-tall')
L.word_in('21. (Ordinalzahl)', 'tjueførste', None, 'B1-dato-tall')
L.word_in('7. (Ordinalzahl)', ['sjuende', 'syvende'], None, 'B1-dato-tall')
L.word_in('9. (Ordinalzahl)', 'niende', None, 'B1-dato-tall')
L.fix('Timen er i 4. mars.', ['Timen er 4. mars.', 'Timen er den 4. mars.', 'Timen er den fjerde mars.'], 'extra', 'Datum ohne Präposition.', 'B1-dato-tall')
L.fix('Jeg er født den toende mai.', ['Jeg er født den andre mai.'], 'form', '2. = andre.', 'B1-dato-tall')
L.fix('Hun har bursdag Mars 3.', ['Hun har bursdag 3. mars.', 'Hun har bursdag den tredje mars.'], 'order', 'Tag vor Monat, Monat klein.', 'B1-dato-tall')
L.tno('Ich habe einen Termin am neunten Oktober.', ['Jeg har en time den niende oktober.', 'Jeg har time den niende oktober.', 'Jeg har en time 9. oktober.', 'Jeg har time 9. oktober.'], 'B1-dato-tall')
L.tno('Hast du das Aktenzeichen?', ['Har du saksnummeret?'], 'B1-dato-tall')
L.tno('Kannst du die Nummer bitte wiederholen?', ['Kan du gjenta nummeret, vær så snill?', 'Kan du være så snill å gjenta nummeret?', 'Kan du gjenta nummeret?'], 'B1-dato-tall')
L.tde('Første ledige time er onsdag klokka 13.45.', ['Der erste freie Termin ist Mittwoch um 13.45 Uhr.'], 'B1-dato-tall')
L.listen('Was möchte Julia?', 'Jeg vil gjerne bestille time for å fornye passet mitt.', ['Den Pass erneuern', 'Einen Ausweis abholen', 'Eine Anzeige machen'], 'Den Pass erneuern')
L.listen('Wann ist der Termin?', 'Første ledige time er onsdag den tolvte mars klokka 13.45.', ['Mittwoch, 12. März, 13.45', 'Dienstag, 2. März, 15.45', 'Mittwoch, 20. März, 13.15'], 'Mittwoch, 12. März, 13.45')
L.listen_in('Schreibe die Zahl als Ziffern: Datum (Tag.)', 'Den tjuefjerde desember.', ['24.', '24', '24. desember'])
L.listen_in('Schreibe die Telefonnummer (8 Ziffern, ohne Leerzeichen).', 'Nittien tjuetre førtifem sekstisju.', ['91234567', '91 23 45 67'])
L.dict('Timen er tirsdag fjerde mars klokka ti.', 'Der Termin ist Dienstag, vierter März, um zehn Uhr.')
L.dict('Kan du stave etternavnet ditt?', 'Kannst du deinen Nachnamen buchstabieren?')
L.dbuild('Schreibe ein Telefongespräch (8–10 Zeilen): Du rufst beim Finanzamt (Skatteetaten) an, weil du umgezogen bist. Nenne Geburtsdatum, buchstabiere deinen Namen, nenne die neue Adresse und ein Datum (Umzugstag).',
          ['fødselsdato', 'stave', 'den … (Datum)', 'flytting', 'saksnummer'],
          'A: Skatteetaten, du snakker med Ole.\nB: Hei, jeg heter Anna Kowalski. Jeg har flyttet og vil melde ny adresse.\nA: Kan jeg få fødselsnummeret ditt?\nB: Ja, jeg er født fjortende februar nittennittito, og personnummeret er 23456.\nA: Kan du stave etternavnet?\nB: K-O-W-A-L-S-K-I.\nA: Takk. Hva er den nye adressen?\nB: Storgata 12 B, 7010 Trondheim. Jeg flyttet den første oktober.\nA: Da er det registrert. Du får et saksnummer på SMS.\nB: Tusen takk for hjelpen!',
          ['Datum korrekt.', 'Buchstabieren.', 'Höflicher Ton.'])
L.speak('Jeg er født den tredje juli nittenåttiåtte.', 'Ich bin am dritten Juli 1988 geboren.')
L.save()

# ---------------- L03 Demokratie und Mitbestimmung ----------------
L = Lesson('B1-M20-L03', 'Demokrati og stemmerett',
           ['Über das politische System Norwegens sprechen', 'Allgemeine Aussagen mit man und det er + Adjektiv + å formulieren', 'Rechte und Pflichten als Einwohner beschreiben'], 'B1-M20-L02')
L.rule('B1-generell', 'Allgemeine Aussagen: man, en, det er … å',
       ['man = man (Subjekt): Man må betale skatt. – Objektform: en: Det gjør en glad. Possessiv: sin/ens: Man må passe på sine ting.',
        'Statt man oft: du (allgemein) oder Passiv: Du må betale skatt. / Skatt må betales.',
        'det er + Adjektiv + å + Infinitiv: Det er viktig å stemme. Det er lov å demonstrere. Det er forbudt å kjøre fort.',
        'Verneint: Det er ikke lov å … / Det er ikke nødvendig å …',
        'Mit Subjekt für wen: Det er viktig for meg å bli hørt.'],
       table=(['Struktur', 'Beispiel'], [['man', 'Man kan stemme fra man er 18.'], ['du (generisch)', 'I Norge betaler du skatt av alt.'], ['Passiv', 'Skjemaet må leveres.'], ['det er + adj + å', 'Det er viktig å stemme.'], ['det er lov å', 'Det er lov å demonstrere.']]),
       ex=[('Man har stemmerett fra man er 18 år.', 'Man hat ab 18 Jahren das Wahlrecht.'), ('Det er viktig å bruke stemmeretten.', 'Es ist wichtig, das Wahlrecht zu nutzen.'), ('Det er ikke lov å stemme to ganger.', 'Es ist nicht erlaubt, zweimal zu wählen.')],
       mistakes=[('Det er viktig at stemme.', 'Det er viktig å stemme.', 'det er + adj + å.'), ('Man må passe på hans ting.', 'Man må passe på sine ting.', 'Possessiv zu man: sin.'), ('Det er viktig for meg stemme.', 'Det er viktig for meg å stemme.', 'å nicht vergessen.')])
L.noun('valg', 'n', 'Wahl', 'valget', 'valg', 'valgene', 'Det er valg i september.', 'Im September ist Wahl.')
L.noun('stemmerett', 'm', 'Wahlrecht', 'stemmeretten', 'stemmeretter', 'stemmerettene', 'Kvinner fikk stemmerett i 1913.', 'Frauen bekamen 1913 das Wahlrecht.')
L.noun('parti', 'n', 'Partei', 'partiet', 'partier', 'partiene', 'Hvilket parti stemmer du på?', 'Welche Partei wählst du?')
L.noun('regjering', 'm', 'Regierung', 'regjeringen', 'regjeringer', 'regjeringene', 'Regjeringen la fram budsjettet.', 'Die Regierung legte den Haushalt vor.')
L.noun('statsminister', 'm', 'Ministerpräsident(in)', 'statsministeren', 'statsministre', 'statsministrene', 'Statsministeren holdt tale.', 'Der Ministerpräsident hielt eine Rede.')
L.noun('kommunestyre', 'n', 'Gemeinderat', 'kommunestyret', 'kommunestyrer', 'kommunestyrene', 'Kommunestyret møtes hver måned.', 'Der Gemeinderat trifft sich jeden Monat.')
L.verb('stemme', 'wählen, abstimmen', 'stemmer', 'stemte', 'har stemt', 'Har du stemt ennå?', 'Hast du schon gewählt?')
L.verb('demonstrere', 'demonstrieren', 'demonstrerer', 'demonstrerte', 'har demonstrert', 'Tusenvis demonstrerte for klimaet.', 'Tausende demonstrierten für das Klima.')
L.phrase('Stortinget', 'das norwegische Parlament', 'Stortinget har 169 representanter.', 'Das Storting hat 169 Abgeordnete.')
L.adj('forbudt', 'verboten', 'forbudt', 'forbudte', 'Det er forbudt å røyke her.', 'Es ist verboten, hier zu rauchen.')
L.examples([('I Norge er det stortingsvalg hvert fjerde år.', 'In Norwegen ist alle vier Jahre Parlamentswahl.'), ('Utenlandske statsborgere kan stemme ved kommunevalget etter tre år.', 'Ausländische Staatsbürger können nach drei Jahren bei der Kommunalwahl wählen.'),
            ('Det er viktig for meg å si min mening.', 'Es ist mir wichtig, meine Meinung zu sagen.'), ('Man kan forhåndsstemme hvis man er bortreist.', 'Man kann vorab wählen, wenn man verreist ist.'), ('Det er lov å demonstrere fredelig.', 'Es ist erlaubt, friedlich zu demonstrieren.')])
L.reading('Hvordan styres Norge?', [('Norge er et kongerike med et demokratisk styresett.', 'Norwegen ist ein Königreich mit einer demokratischen Regierungsform.'),
                                    ('Kongen har en symbolsk rolle, mens Stortinget vedtar lovene.', 'Der König hat eine symbolische Rolle, während das Storting die Gesetze beschließt.'),
                                    ('Regjeringen med statsministeren styrer landet.', 'Die Regierung mit dem Ministerpräsidenten regiert das Land.'),
                                    ('Stortingsvalg og kommunevalg holdes hvert fjerde år, men ikke samme år, så det er valg annethvert år.', 'Parlaments- und Kommunalwahlen finden alle vier Jahre statt, aber nicht im selben Jahr, also gibt es alle zwei Jahre eine Wahl.'),
                                    ('Hvis man har bodd lovlig i Norge i tre år, har man stemmerett ved kommunevalget, selv om man ikke er norsk statsborger.', 'Wenn man drei Jahre legal in Norwegen gewohnt hat, hat man bei der Kommunalwahl Wahlrecht, auch wenn man kein norwegischer Staatsbürger ist.'),
                                    ('Valgdeltakelsen er vanligvis rundt 75 prosent.', 'Die Wahlbeteiligung liegt normalerweise bei etwa 75 Prozent.')],
          [('Wer beschließt die Gesetze?', ['Das Storting', 'Der König', 'Die Gemeinden'], 'Das Storting'),
           ('Wann dürfen Ausländer bei der Kommunalwahl wählen?', ['Nach drei Jahren legalem Aufenthalt', 'Sofort', 'Nie'], 'Nach drei Jahren legalem Aufenthalt'),
           ('Wie hoch ist die Wahlbeteiligung?', ['Etwa 75 %', 'Etwa 50 %', 'Etwa 95 %'], 'Etwa 75 %')])
L.cw('Det er viktig ___ stemme.', 'Es ist wichtig zu wählen.', ['å', 'at', 'og'], 'å', 'B1-generell')
L.cw('___ kan stemme fra man er 18.', 'Man kann ab 18 wählen.', ['Man', 'En', 'Den'], 'Man', 'B1-generell')
L.cw('Man må passe på ___ ting.', 'Man muss auf seine Sachen aufpassen.', ['sine', 'hans', 'deres'], 'sine', 'B1-generell')
L.cw('Det er ___ å røyke på restauranter.', 'Es ist verboten, in Restaurants zu rauchen.', ['forbudt', 'forbud', 'forby'], 'forbudt', 'B1-generell')
L.cw('Hvilket ___ stemmer du på?', 'Welche Partei wählst du?', ['parti', 'valg', 'regjering'], 'parti', 'B1-generell')
L.cw('Kvinner fikk ___ i 1913.', 'Frauen bekamen 1913 das Wahlrecht.', ['stemmerett', 'stemme', 'valg'], 'stemmerett', 'B1-generell')
L.build('Es ist erlaubt, zu demonstrieren.', 'Det er lov å demonstrere .', ['at'], 'B1-generell')
L.build('Es ist mir wichtig, gehört zu werden.', 'Det er viktig for meg å bli hørt .', ['at'], 'B1-generell')
L.fix('Det er viktig at stemme.', 'Det er viktig å stemme.', 'grammar', 'det er + Adjektiv + å.', 'B1-generell')
L.fix('Man må ta med hans pass.', ['Man må ta med sitt pass.', 'Man må ta med passet sitt.'], 'form', 'Possessiv zu man: sin/sitt/sine.', 'B1-generell')
L.fix('Det er ikke lov røyke her.', 'Det er ikke lov å røyke her.', 'missing', 'å fehlt.', 'B1-generell')
L.tno('Es ist wichtig, zu wählen.', ['Det er viktig å stemme.'], 'B1-generell')
L.tno('Hast du schon gewählt?', ['Har du stemt ennå?', 'Har du allerede stemt?'], 'B1-generell')
L.tno('Man kann vorab wählen.', ['Man kan forhåndsstemme.'], 'B1-generell')
L.tde('Kongen har en symbolsk rolle, mens Stortinget vedtar lovene.', ['Der König hat eine symbolische Rolle, während das Storting die Gesetze beschließt.'], 'B1-generell')
L.word_in('Regierung', 'regjering', None, 'B1-generell')
L.word_in('Gemeinderat', 'kommunestyre', None, 'B1-generell')
L.word_in('verboten', 'forbudt', None, 'B1-generell')
L.listen('Welche Rolle hat der König?', 'Kongen har en symbolsk rolle.', ['Eine symbolische', 'Die wichtigste', 'Gar keine'], 'Eine symbolische')
L.listen('Wie oft gibt es eine Wahl?', 'Det er valg annethvert år.', ['Alle zwei Jahre', 'Jedes Jahr', 'Alle vier Jahre'], 'Alle zwei Jahre')
L.dict('Det er viktig å bruke stemmeretten.', 'Es ist wichtig, das Wahlrecht zu nutzen.')
L.dict('Man har stemmerett fra man er 18 år.', 'Man hat ab 18 Jahren das Wahlrecht.')
L.essay('Sollten alle Einwohner – auch ohne norwegische Staatsbürgerschaft – bei der Parlamentswahl wählen dürfen? Schreibe deine Meinung (100–120 Wörter) mit Argumenten. Benutze man, det er viktig/lov/rettferdig å und Strukturwörter.',
        ['man', 'det er viktig å', 'det er rettferdig å', 'for det første', 'på den andre siden'],
        'I dag kan man bare stemme ved stortingsvalget hvis man er norsk statsborger. Jeg mener at dette bør endres. For det første betaler alle som bor her, skatt. Da er det rettferdig å få være med og bestemme hvordan pengene brukes. For det andre er det viktig å føle seg som en del av samfunnet. Når man kan stemme, blir man mer interessert i politikk. På den andre siden kan noen si at man bør kjenne landet godt før man stemmer. Det er et godt poeng. Derfor kunne man for eksempel kreve at man har bodd i Norge i fem år. Alt i alt tror jeg at flere stemmer gir et sterkere demokrati.',
        ['Allgemeine Strukturen korrekt.', 'Argumentation klar.'], minWords=100)
L.speak('Det er viktig å stemme, og man kan forhåndsstemme hvis man er bortreist.', 'Es ist wichtig zu wählen, und man kann vorab wählen, wenn man verreist ist.')
L.save()
