import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Vorstellungsgespräch ----------------
L = Lesson('B1-M19-L01', 'Jobbintervjuet',
           ['Über Ausbildung und Berufserfahrung sprechen', 'Zeitdauer mit i, siden und for … siden korrekt angeben', 'Typische Fragen im Vorstellungsgespräch beantworten'], 'B1-M18-L03')
L.rule('B1-tidsrom', 'Zeitdauer: i, siden, for … siden',
       ['i + Zeitraum = seit/für (Dauer, noch nicht abgeschlossen) mit Perfekt: Jeg har jobbet som sykepleier i fem år. (… seit fünf Jahren)',
        'siden + Zeitpunkt = seit: Jeg har bodd i Norge siden 2019. – siden jeg var 18.',
        'for … siden = vor (Zeitpunkt in der Vergangenheit) mit Präteritum: Jeg kom til Norge for tre år siden.',
        'i + Zeitraum mit Präteritum = abgeschlossene Dauer: Jeg studerte i fire år. (Ich habe vier Jahre lang studiert.)',
        'Achtung Deutsch: «seit fünf Jahren» = i fem år (nicht *siden fem år).',
        'Frage: Hvor lenge har du …? – Når begynte du …?'],
       table=(['Deutsch', 'Norwegisch', 'Zeit'], [['seit fünf Jahren', 'i fem år', 'Perfekt'], ['seit 2019', 'siden 2019', 'Perfekt'], ['vor drei Jahren', 'for tre år siden', 'Präteritum'], ['vier Jahre lang (vorbei)', 'i fire år', 'Präteritum']]),
       ex=[('Jeg har jobbet i barnehage i seks år.', 'Ich arbeite seit sechs Jahren im Kindergarten.'), ('Jeg tok bachelorgraden for to år siden.', 'Ich habe vor zwei Jahren den Bachelor gemacht.'), ('Jeg har lært norsk siden januar.', 'Ich lerne seit Januar Norwegisch.')],
       mistakes=[('Jeg jobber her siden fem år.', 'Jeg har jobbet her i fem år.', 'Dauer: i + Perfekt.'), ('Jeg kom for tre år.', 'Jeg kom for tre år siden.', 'for … siden.'), ('Jeg har kommet for to år siden.', 'Jeg kom for to år siden.', 'Zeitpunkt → Präteritum.')])
L.noun('jobbintervju', 'n', 'Vorstellungsgespräch', 'jobbintervjuet', 'jobbintervjuer', 'jobbintervjuene', 'Jeg har jobbintervju på tirsdag.', 'Ich habe am Dienstag ein Vorstellungsgespräch.')
L.noun('søknad', 'm', 'Bewerbung; Antrag', 'søknaden', 'søknader', 'søknadene', 'Søknadsfristen er 1. mars.', 'Bewerbungsschluss ist der 1. März.')
L.noun('erfaring', 'm', 'Erfahrung', 'erfaringen', 'erfaringer', 'erfaringene', 'Har du erfaring med kundeservice?', 'Hast du Erfahrung im Kundenservice?')
L.noun('utdanning', 'm', 'Ausbildung', 'utdanningen', 'utdanninger', 'utdanningene', 'Hva slags utdanning har du?', 'Was für eine Ausbildung hast du?')
L.noun('stilling', 'm', 'Stelle, Position', 'stillingen', 'stillinger', 'stillingene', 'Jeg søker på stillingen som lærer.', 'Ich bewerbe mich auf die Stelle als Lehrer.')
L.noun('lønn', 'm', 'Lohn, Gehalt', 'lønnen', 'lønninger', 'lønningene', 'Hva er lønnen?', 'Wie hoch ist das Gehalt?', defSgAlt='lønna')
L.noun('styrke', 'm', 'Stärke', 'styrken', 'styrker', 'styrkene', 'Hva er dine styrker?', 'Was sind deine Stärken?')
L.verb('søke på', 'sich bewerben auf', 'søker på', 'søkte på', 'har søkt på', 'Hun søkte på ti jobber.', 'Sie bewarb sich auf zehn Stellen.')
L.adj('kvalifisert', 'qualifiziert', 'kvalifisert', 'kvalifiserte', 'Hun er godt kvalifisert.', 'Sie ist gut qualifiziert.')
L.adj('fleksibel', 'flexibel', 'fleksibelt', 'fleksible', 'Jeg er fleksibel med arbeidstid.', 'Ich bin bei der Arbeitszeit flexibel.')
L.examples([('Hvorfor søkte du på denne stillingen?', 'Warum hast du dich auf diese Stelle beworben?'), ('Jeg har jobbet med regnskap i ti år.', 'Ich arbeite seit zehn Jahren im Rechnungswesen.'),
            ('Jeg flyttet til Norge for fire år siden.', 'Ich bin vor vier Jahren nach Norwegen gezogen.'), ('En av mine styrker er at jeg er strukturert.', 'Eine meiner Stärken ist, dass ich strukturiert bin.'), ('Når kan du begynne?', 'Wann kannst du anfangen?')])
L.dialog('Intervju på apoteket', 'Eine Bewerberin im Vorstellungsgespräch.', ('Leder', 'Elena'), [
    ('A', 'Velkommen! Kan du fortelle litt om deg selv?', 'Willkommen! Kannst du ein bisschen von dir erzählen?'),
    ('B', 'Jeg heter Elena og er utdannet farmasøyt. Jeg kom til Norge for tre år siden.', 'Ich heiße Elena und bin ausgebildete Pharmazeutin. Ich bin vor drei Jahren nach Norwegen gekommen.'),
    ('A', 'Hvilken erfaring har du?', 'Welche Erfahrung hast du?'),
    ('B', 'Jeg jobbet på et apotek i Spania i seks år, og her har jeg jobbet på sykehuset siden 2023.', 'Ich habe sechs Jahre in einer Apotheke in Spanien gearbeitet, und hier arbeite ich seit 2023 im Krankenhaus.'),
    ('A', 'Hva er dine styrker?', 'Was sind deine Stärken?'),
    ('B', 'Jeg er nøyaktig og liker å hjelpe folk. Dessuten er jeg fleksibel med arbeidstid.', 'Ich bin genau und helfe gern Menschen. Außerdem bin ich bei der Arbeitszeit flexibel.')])
L.cw('Jeg har jobbet her ___ fem år.', 'Ich arbeite seit fünf Jahren hier.', ['i', 'siden', 'for'], 'i', 'B1-tidsrom')
L.cw('Jeg har bodd i Bergen ___ 2020.', 'Ich wohne seit 2020 in Bergen.', ['siden', 'i', 'for'], 'siden', 'B1-tidsrom')
L.cw('Jeg kom til Norge for to år ___.', 'Ich bin vor zwei Jahren nach Norwegen gekommen.', ['siden', 'før', 'tilbake'], 'siden', 'B1-tidsrom')
L.cw('Hun ___ i Tyskland i fire år, men nå bor hun her.', 'Sie studierte vier Jahre in Deutschland, aber jetzt wohnt sie hier.', ['studerte', 'har studert', 'studerer'], 'studerte', 'B1-tidsrom')
L.cw('Har du ___ med kundeservice?', 'Hast du Erfahrung im Kundenservice?', ['erfaring', 'utdanning', 'stilling'], 'erfaring', 'B1-tidsrom')
L.cw('Jeg søker ___ stillingen som lærer.', 'Ich bewerbe mich auf die Stelle als Lehrer.', ['på', 'om', 'etter'], 'på', 'B1-tidsrom')
L.pick('«Ich lerne seit einem Jahr Norwegisch.»', ['Jeg har lært norsk i ett år.', 'Jeg lærer norsk siden ett år.', 'Jeg lærte norsk for ett år siden.'], 'Jeg har lært norsk i ett år.', prompt='Übersetzung', rule='B1-tidsrom')
L.fix('Jeg jobber som kokk siden ti år.', 'Jeg har jobbet som kokk i ti år.', 'grammar', 'Dauer bis jetzt: Perfekt + i.', 'B1-tidsrom')
L.fix('Vi har flyttet hit for to år siden.', 'Vi flyttet hit for to år siden.', 'form', 'Zeitpunkt in der Vergangenheit → Präteritum.', 'B1-tidsrom')
L.fix('Jeg begynte for tre måneder.', 'Jeg begynte for tre måneder siden.', 'missing', 'for … siden.', 'B1-tidsrom')
L.tno('Ich wohne seit sechs Jahren in Norwegen.', ['Jeg har bodd i Norge i seks år.'], 'B1-tidsrom')
L.tno('Ich bin vor zwei Jahren gekommen.', ['Jeg kom for to år siden.'], 'B1-tidsrom')
L.tno('Wann kannst du anfangen?', ['Når kan du begynne?', 'Når kan du starte?'], 'B1-tidsrom')
L.tno('Was sind deine Stärken?', ['Hva er dine styrker?', 'Hva er styrkene dine?'], 'B1-tidsrom')
L.tde('Hvorfor søkte du på denne stillingen?', ['Warum hast du dich auf diese Stelle beworben?'], 'B1-tidsrom')
L.word_in('Bewerbung', 'søknad', None, 'B1-tidsrom')
L.word_in('Ausbildung', 'utdanning', None, 'B1-tidsrom')
L.word_in('qualifiziert', 'kvalifisert', None, 'B1-tidsrom')
L.cont('Hvor lenge har du bodd i Norge?', 'Wie lange wohnst du schon in Norwegen?', ['Jeg har bodd her i fire år.', 'Jeg bor her siden fire år.', 'Jeg bodde her for fire år.'], 'Jeg har bodd her i fire år.', rule='B1-tidsrom')
L.listen('Wann kam Elena nach Norwegen?', 'Jeg kom til Norge for tre år siden.', ['Vor drei Jahren', 'Seit drei Jahren', 'Vor sechs Jahren'], 'Vor drei Jahren')
L.listen('Wie lange arbeitete sie in Spanien?', 'Jeg jobbet på et apotek i Spania i seks år.', ['Sechs Jahre', 'Drei Jahre', 'Zehn Jahre'], 'Sechs Jahre')
L.dict('Jeg har jobbet i barnehage i seks år.', 'Ich arbeite seit sechs Jahren im Kindergarten.')
L.dict('Jeg tok bachelorgraden for to år siden.', 'Ich habe vor zwei Jahren den Bachelor gemacht.')
L.open('Bereite dich auf ein Vorstellungsgespräch vor. Beantworte schriftlich: 1. Fortell litt om deg selv. 2. Hvilken utdanning og erfaring har du? 3. Hvorfor søker du på denne stillingen? 4. Hva er dine styrker og svakheter? 5. Når kan du begynne?',
       ['for … siden', 'i … år', 'siden', 'erfaring', 'styrker'],
       '1. Jeg heter Thomas, er 34 år og kommer fra Leipzig. Jeg flyttet til Trondheim for to år siden. 2. Jeg er utdannet elektriker og har jobbet i faget i tolv år. Her i Norge har jeg jobbet i et byggfirma siden 2024. 3. Jeg søker fordi jeg vil jobbe mer med solcelleanlegg. 4. En av mine styrker er at jeg er nøyaktig. En svakhet er at norsken min ikke er perfekt ennå, men jeg tar kurs. 5. Jeg kan begynne 1. mai.',
       ['Zeitangaben korrekt.', 'Vollständige Antworten.'])
L.speak('Jeg har jobbet som elektriker i tolv år og kom til Norge for to år siden.', 'Ich arbeite seit zwölf Jahren als Elektriker und bin vor zwei Jahren nach Norwegen gekommen.')
L.save()

# ---------------- L02 formelle E-Mail ----------------
L = Lesson('B1-M19-L02', 'Viser til møtet: formelle E-Mails',
           ['Eine formelle berufliche E-Mail aufbauen', 'Feste Formeln (Viser til …, Vedlagt følger …, Ta gjerne kontakt) benutzen', 'Den richtigen Ton zwischen formell und freundlich treffen'], 'B1-M19-L01')
L.rule('B1-formell-epost', 'Formelle E-Mails',
       ['Anrede: Hei Kari! / Hei, Kari (normal im Berufsleben) – formeller: Til … / God dag. «Kjære» nur für private oder sehr festliche Briefe.',
        'Bezug: Viser til telefonsamtalen i går / møtet 3. mai. (Bezugnehmend auf …) – Takk for e-posten din.',
        'Anliegen: Jeg skriver for å … – Jeg vil gjerne vite om … – Kunne du sende meg …?',
        'Anhang: Vedlagt følger CV og attester. / Se vedlagt fil. (Anbei …)',
        'Schluss: Ta gjerne kontakt hvis du har spørsmål. – Jeg ser frem til å høre fra deg. – Med vennlig hilsen (MVH) + Name, Titel, Telefon.',
        'Norwegischer Stil: kurz, direkt, freundlich; man duzt fast immer (auch Vorgesetzte und Behörden). «De» als Höflichkeitsform ist heute veraltet.'],
       table=(['Teil', 'Formel'], [['Betreff', 'Emne: Spørsmål om faktura 2041'], ['Anrede', 'Hei Kari,'], ['Bezug', 'Viser til møtet i går.'], ['Anhang', 'Vedlagt følger rapporten.'], ['Schluss', 'Ta gjerne kontakt ved spørsmål.'], ['Gruß', 'Med vennlig hilsen']]),
       ex=[('Viser til samtalen vår på telefon i dag.', 'Bezugnehmend auf unser heutiges Telefonat.'), ('Vedlagt følger søknaden min og CV.', 'Anbei sende ich meine Bewerbung und meinen Lebenslauf.'), ('Jeg ser frem til å høre fra deg.', 'Ich freue mich darauf, von dir zu hören.')],
       mistakes=[('Sehr geehrte Frau Hansen → Kjære fru Hansen', 'Hei, Kari Hansen / Hei Kari', 'Im Norwegischen normal: Hei + Name.'), ('Jeg ser frem til å høre fra Dem.', 'Jeg ser frem til å høre fra deg.', 'Man duzt.'), ('Vedlagt følger meg CV.', 'Vedlagt følger CV-en min.', 'Possessiv nachgestellt.')])
L.noun('e-post', 'm', 'E-Mail', 'e-posten', 'e-poster', 'e-postene', 'Takk for e-posten din.', 'Danke für deine E-Mail.')
L.noun('vedlegg', 'n', 'Anhang, Anlage', 'vedlegget', 'vedlegg', 'vedleggene', 'Se vedlegget.', 'Siehe Anhang.')
L.noun('emne', 'n', 'Betreff; Thema', 'emnet', 'emner', 'emnene', 'Skriv et kort emne.', 'Schreib einen kurzen Betreff.')
L.noun('faktura', 'm', 'Rechnung', 'fakturaen', 'fakturaer', 'fakturaene', 'Fakturaen er betalt.', 'Die Rechnung ist bezahlt.')
L.noun('frist', 'm', 'Frist', 'fristen', 'frister', 'fristene', 'Fristen er fredag.', 'Die Frist ist Freitag.')
L.noun('henvendelse', 'm', 'Anfrage', 'henvendelsen', 'henvendelser', 'henvendelsene', 'Takk for henvendelsen.', 'Danke für Ihre Anfrage.')
L.verb('vise til', 'sich beziehen auf', 'viser til', 'viste til', 'har vist til', 'Jeg viser til brevet ditt.', 'Ich beziehe mich auf deinen Brief.')
L.verb('bekrefte', 'bestätigen', 'bekrefter', 'bekreftet', 'har bekreftet', 'Kan du bekrefte at du har mottatt pakken?', 'Kannst du bestätigen, dass du das Paket erhalten hast?')
L.verb('motta', 'erhalten', 'mottar', 'mottok', 'har mottatt', 'Vi har mottatt søknaden din.', 'Wir haben deine Bewerbung erhalten.')
L.phrase('med vennlig hilsen', 'mit freundlichen Grüßen', 'Med vennlig hilsen, Anna Berg', 'Mit freundlichen Grüßen, Anna Berg')
L.examples([('Takk for henvendelsen. Vi svarer innen tre dager.', 'Danke für Ihre Anfrage. Wir antworten innerhalb von drei Tagen.'), ('Kan du bekrefte at møtet blir på tirsdag?', 'Kannst du bestätigen, dass die Besprechung am Dienstag ist?'),
            ('Fristen for å levere rapporten er forlenget.', 'Die Frist für die Abgabe des Berichts ist verlängert.'), ('Vi har ikke mottatt betaling for faktura nr. 2041.', 'Wir haben keine Zahlung für Rechnung Nr. 2041 erhalten.'), ('Ta gjerne kontakt hvis noe er uklart.', 'Melde dich gerne, wenn etwas unklar ist.')])
L.reading('E-post: Purring', [('Emne: Faktura 2041 – ikke betalt', 'Betreff: Rechnung 2041 – nicht bezahlt'),
                              ('Hei Lars, viser til faktura nr. 2041 som vi sendte 1. mars.', 'Hallo Lars, bezugnehmend auf Rechnung Nr. 2041, die wir am 1. März geschickt haben.'),
                              ('Fristen for betaling var 15. mars, men vi har dessverre ikke mottatt betaling ennå.', 'Die Zahlungsfrist war der 15. März, aber wir haben leider noch keine Zahlung erhalten.'),
                              ('Vedlagt følger fakturaen på nytt.', 'Anbei erneut die Rechnung.'),
                              ('Kan du bekrefte når beløpet vil bli betalt? Ta gjerne kontakt hvis det har skjedd en feil.', 'Kannst du bestätigen, wann der Betrag bezahlt wird? Melde dich gern, falls ein Fehler passiert ist.'),
                              ('Med vennlig hilsen, Siri Dahl, økonomiavdelingen', 'Mit freundlichen Grüßen, Siri Dahl, Buchhaltung')],
          [('Worum geht es in der E-Mail?', ['Eine unbezahlte Rechnung', 'Eine Einladung', 'Eine Bewerbung'], 'Eine unbezahlte Rechnung'),
           ('Wann war die Frist?', ['15. März', '1. März', '15. April'], '15. März'),
           ('Was liegt bei?', ['Die Rechnung', 'Ein Vertrag', 'Ein Lebenslauf'], 'Die Rechnung')])
L.cw('___ til møtet i går.', 'Bezugnehmend auf die Besprechung gestern.', ['Viser', 'Ser', 'Peker'], 'Viser', 'B1-formell-epost')
L.cw('___ følger CV og attester.', 'Anbei Lebenslauf und Zeugnisse.', ['Vedlagt', 'Vedlegg', 'Lagt ved'], 'Vedlagt', 'B1-formell-epost')
L.cw('Takk for ___.', 'Danke für die Anfrage.', ['henvendelsen', 'henvendelse', 'henvendingen'], 'henvendelsen', 'B1-formell-epost')
L.cw('Vi har ___ søknaden din.', 'Wir haben deine Bewerbung erhalten.', ['mottatt', 'mottok', 'motta'], 'mottatt', 'B1-formell-epost')
L.cw('Kan du ___ datoen?', 'Kannst du das Datum bestätigen?', ['bekrefte', 'motta', 'vise til'], 'bekrefte', 'B1-formell-epost')
L.cw('Med vennlig ___', 'Mit freundlichen Grüßen', ['hilsen', 'hilsener', 'hils'], 'hilsen', 'B1-formell-epost')
L.pick('Welche Anrede ist in einer beruflichen E-Mail in Norwegen am üblichsten?', ['Hei Kari,', 'Kjære fru Hansen,', 'Høyt ærede Kari Hansen,'], 'Hei Kari,', prompt='Stil', rule='B1-formell-epost')
L.pick('Wie spricht man eine Behörde an?', ['Mit «du» (oder neutral ohne Pronomen)', 'Immer mit «De»', 'Mit «dere» im Singular'], 'Mit «du» (oder neutral ohne Pronomen)', prompt='Stil', rule='B1-formell-epost')
L.fix('Vedlagt følger meg CV.', ['Vedlagt følger CV-en min.', 'Vedlagt følger min CV.'], 'form', 'Possessiv: min.', 'B1-formell-epost')
L.fix('Jeg ser frem til å høre fra Dem.', 'Jeg ser frem til å høre fra deg.', 'style', 'Heute duzt man.', 'B1-formell-epost')
L.fix('Vi har motta pakken.', 'Vi har mottatt pakken.', 'form', 'Partizip: mottatt.', 'B1-formell-epost')
L.vconj('motta – Präteritum', 'unregelmäßig', ['mottok'], 'B1-formell-epost')
L.vconj('motta – Perfekt', 'unregelmäßig', ['har mottatt'], 'B1-formell-epost')
L.tno('Danke für deine E-Mail.', ['Takk for e-posten din.', 'Takk for e-posten.'], 'B1-formell-epost')
L.tno('Melde dich gern, wenn du Fragen hast.', ['Ta gjerne kontakt hvis du har spørsmål.', 'Ta gjerne kontakt om du har spørsmål.'], 'B1-formell-epost')
L.tno('Die Frist ist Freitag.', ['Fristen er fredag.', 'Fristen er på fredag.'], 'B1-formell-epost')
L.tde('Vi har ikke mottatt betaling for fakturaen.', ['Wir haben keine Zahlung für die Rechnung erhalten.'], 'B1-formell-epost')
L.word_in('Anhang', 'vedlegg', None, 'B1-formell-epost')
L.word_in('Rechnung', 'faktura', None, 'B1-formell-epost')
L.word_in('Betreff', 'emne', None, 'B1-formell-epost')
L.listen('Was ist der Betreff?', 'Emne: Faktura 2041 – ikke betalt.', ['Rechnung 2041 nicht bezahlt', 'Bestellung 2041', 'Besprechung am 20.4.'], 'Rechnung 2041 nicht bezahlt')
L.listen('Was soll Lars bestätigen?', 'Kan du bekrefte når beløpet vil bli betalt?', ['Wann bezahlt wird', 'Ob er die Rechnung bekommen hat', 'Seine Adresse'], 'Wann bezahlt wird')
L.dict('Vedlagt følger søknaden min og CV.', 'Anbei meine Bewerbung und mein Lebenslauf.')
L.dict('Ta gjerne kontakt hvis noe er uklart.', 'Melde dich gern, wenn etwas unklar ist.')
L.letter('Du hattest gestern ein Vorstellungsgespräch. Schreibe eine E-Mail an die Leiterin (70–90 Wörter): Bedanke dich für das Gespräch, beziehe dich darauf (Viser til …), schicke die gewünschten Zeugnisse (Vedlagt følger …), stelle eine Frage zum Startdatum und schließe formell.',
           ['viser til', 'vedlagt følger', 'ta gjerne kontakt', 'jeg ser frem til', 'med vennlig hilsen'],
           'Emne: Attester etter intervjuet\n\nHei Marit,\n\nViser til intervjuet i går, og tusen takk for en hyggelig samtale. Det var spennende å høre mer om stillingen og teamet.\n\nVedlagt følger attestene fra mine to siste arbeidsgivere, slik vi avtalte. Jeg lurer også på når en eventuell oppstart ville være. Jeg har en oppsigelsestid på én måned.\n\nTa gjerne kontakt hvis du trenger mer informasjon. Jeg ser frem til å høre fra deg.\n\nMed vennlig hilsen\nThomas Weber\nTlf. 912 34 567',
           ['Aufbau vollständig.', 'Formeln korrekt.', 'Norwegischer Ton (du).'], minWords=70)
L.speak('Viser til møtet i går. Vedlagt følger rapporten.', 'Bezugnehmend auf die Besprechung gestern. Anbei der Bericht.')
L.save()

# ---------------- L03 Pflichten und Rechte am Arbeitsplatz ----------------
L = Lesson('B1-M19-L03', 'Ansvar og rettigheter på jobben',
           ['Über Pflichten und Rechte bei der Arbeit sprechen', 'være nødt til, ha lov til, slippe å, ha ansvar for richtig benutzen', 'Arbeitsbedingungen in Norwegen kennenlernen'], 'B1-M19-L02')
L.rule('B1-plikt-rett', 'Pflicht, Erlaubnis, Befreiung',
       ['være nødt til å = gezwungen sein, müssen (stärker als må): Vi er nødt til å spare penger.',
        'ha lov til å = dürfen: Har vi lov til å jobbe hjemmefra? – ikke ha lov til = nicht dürfen.',
        'slippe å = nicht müssen (Erleichterung!): Jeg slipper å jobbe i helga. (Ich muss am Wochenende nicht arbeiten – zum Glück.)',
        'ha ansvar for = verantwortlich sein für: Hun har ansvar for opplæringen.',
        'ha rett til = Anspruch haben auf: Alle har rett til fem ukers ferie.',
        'Achtung: «må ikke» = darf nicht! Für «muss nicht» sagt man «trenger ikke» oder «slipper å»: Du trenger ikke komme. / Du slipper å komme.'],
       table=(['Deutsch', 'Norwegisch'], [['müssen (gezwungen)', 'være nødt til å'], ['dürfen', 'ha lov til å'], ['nicht müssen (zum Glück)', 'slippe å'], ['nicht müssen (neutral)', 'trenger ikke (å)'], ['nicht dürfen', 'må ikke / har ikke lov til å'], ['Anspruch haben auf', 'ha rett til']]),
       ex=[('Du må ikke røyke her.', 'Du darfst hier nicht rauchen.'), ('Du trenger ikke komme før ni.', 'Du musst nicht vor neun kommen.'), ('Endelig slipper jeg å jobbe natt!', 'Endlich muss ich keine Nachtschicht mehr machen!')],
       mistakes=[('Du må ikke komme i morgen. (= musst nicht)', 'Du trenger ikke komme i morgen.', 'må ikke = darf nicht.'), ('Jeg har lov å parkere her.', 'Jeg har lov til å parkere her.', 'ha lov til å.'), ('Jeg slipper jobbe.', 'Jeg slipper å jobbe.', 'slippe å.')])
L.verb('slippe', 'nicht müssen; loslassen', 'slipper', 'slapp', 'har sluppet', 'Vi slapp å vente.', 'Wir mussten nicht warten.')
L.phrase('være nødt til å', 'gezwungen sein zu', 'Vi var nødt til å avlyse festen.', 'Wir mussten das Fest absagen.')
L.phrase('ha lov til å', 'dürfen', 'Har jeg lov til å ta med hunden?', 'Darf ich den Hund mitnehmen?')
L.phrase('ha ansvar for', 'verantwortlich sein für', 'Hvem har ansvar for nøklene?', 'Wer ist für die Schlüssel verantwortlich?')
L.phrase('ha rett til', 'Anspruch haben auf', 'Du har rett til sykepenger.', 'Du hast Anspruch auf Krankengeld.')
L.noun('arbeidstid', 'm', 'Arbeitszeit', 'arbeidstiden', 'arbeidstider', 'arbeidstidene', 'Vi har fleksibel arbeidstid.', 'Wir haben flexible Arbeitszeiten.')
L.noun('overtid', 'm', 'Überstunden', 'overtiden', 'overtider', 'overtidene', 'Jeg jobbet overtid hele uka.', 'Ich habe die ganze Woche Überstunden gemacht.')
L.noun('kontrakt', 'm', 'Vertrag', 'kontrakten', 'kontrakter', 'kontraktene', 'Les kontrakten nøye.', 'Lies den Vertrag genau.')
L.phrase('en tillitsvalgt', 'Gewerkschaftsvertreter(in), Vertrauensperson', 'Snakk med den tillitsvalgte.', 'Sprich mit dem Gewerkschaftsvertreter.')
L.noun('fagforening', 'm', 'Gewerkschaft', 'fagforeningen', 'fagforeninger', 'fagforeningene', 'Er du med i en fagforening?', 'Bist du in einer Gewerkschaft?')
L.examples([('Alle arbeidstakere har rett til en skriftlig kontrakt.', 'Alle Arbeitnehmer haben Anspruch auf einen schriftlichen Vertrag.'), ('Hvis du jobber overtid, har du rett til ekstra betalt.', 'Wenn du Überstunden machst, hast du Anspruch auf Zusatzvergütung.'),
            ('Vi er nødt til å levere prosjektet før jul.', 'Wir müssen das Projekt vor Weihnachten abliefern.'), ('Med hjemmekontor slipper jeg å pendle.', 'Mit Homeoffice muss ich nicht pendeln.'), ('Den tillitsvalgte har ansvar for å hjelpe de ansatte.', 'Der Gewerkschaftsvertreter ist dafür verantwortlich, den Angestellten zu helfen.')])
L.reading('Arbeidsliv i Norge', [('I Norge er det vanlig å jobbe 37,5 timer i uka.', 'In Norwegen ist es üblich, 37,5 Stunden pro Woche zu arbeiten.'),
                                 ('Alle har rett til fem ukers ferie, og mange slipper å jobbe på fredag ettermiddag om sommeren.', 'Alle haben Anspruch auf fünf Wochen Urlaub, und viele müssen im Sommer am Freitagnachmittag nicht arbeiten.'),
                                 ('Arbeidsgiveren er nødt til å gi deg en skriftlig kontrakt, og du har ikke lov til å jobbe mer enn et visst antall timer overtid.', 'Der Arbeitgeber muss dir einen schriftlichen Vertrag geben, und du darfst nicht mehr als eine bestimmte Anzahl Überstunden machen.'),
                                 ('Omtrent halvparten av arbeidstakerne er med i en fagforening.', 'Etwa die Hälfte der Arbeitnehmer ist in einer Gewerkschaft.'),
                                 ('På mange arbeidsplasser har en tillitsvalgt ansvar for å følge opp de ansattes rettigheter.', 'An vielen Arbeitsplätzen ist ein Gewerkschaftsvertreter dafür verantwortlich, die Rechte der Angestellten zu überwachen.')],
          [('Wie viele Stunden arbeitet man üblicherweise?', ['37,5 pro Woche', '40 pro Woche', '35 pro Woche'], '37,5 pro Woche'),
           ('Wie viel Urlaub hat man?', ['Fünf Wochen', 'Vier Wochen', 'Sechs Wochen'], 'Fünf Wochen'),
           ('Wie viele sind in einer Gewerkschaft?', ['Etwa die Hälfte', 'Fast alle', 'Sehr wenige'], 'Etwa die Hälfte')])
L.cw('Du ___ ikke røyke her.', 'Du darfst hier nicht rauchen.', ['må', 'trenger', 'slipper'], 'må', 'B1-plikt-rett')
L.cw('Du ___ ikke komme før ni.', 'Du musst nicht vor neun kommen.', ['trenger', 'må', 'har lov'], 'trenger', 'B1-plikt-rett')
L.cw('Jeg ___ å jobbe i helga – heldigvis!', 'Ich muss am Wochenende nicht arbeiten – zum Glück!', ['slipper', 'må ikke', 'har lov til'], 'slipper', 'B1-plikt-rett')
L.cw('Har vi lov ___ å parkere her?', 'Dürfen wir hier parken?', ['til', 'for', 'med'], 'til', 'B1-plikt-rett')
L.cw('Hun har ansvar ___ opplæringen.', 'Sie ist für die Einarbeitung verantwortlich.', ['for', 'til', 'på'], 'for', 'B1-plikt-rett')
L.cw('Vi er ___ til å spare penger.', 'Wir sind gezwungen, Geld zu sparen.', ['nødt', 'nød', 'nødvendig'], 'nødt', 'B1-plikt-rett')
L.pick('«Du musst morgen nicht kommen.»', ['Du trenger ikke komme i morgen.', 'Du må ikke komme i morgen.', 'Du har ikke lov til å komme i morgen.'], 'Du trenger ikke komme i morgen.', prompt='Übersetzung', rule='B1-plikt-rett')
L.pick('«Hier darf man nicht parken.»', ['Man må ikke parkere her.', 'Man trenger ikke parkere her.', 'Man slipper å parkere her.'], 'Man må ikke parkere her.', prompt='Übersetzung', rule='B1-plikt-rett')
L.fix('Jeg har lov å ta pause nå.', 'Jeg har lov til å ta pause nå.', 'missing', 'ha lov til å.', 'B1-plikt-rett')
L.fix('Heldigvis slipper jeg jobbe natt.', 'Heldigvis slipper jeg å jobbe natt.', 'missing', 'slippe å + Infinitiv.', 'B1-plikt-rett')
L.fix('Alle har rett på fem ukers ferie.', 'Alle har rett til fem ukers ferie.', 'preposition', 'ha rett til.', 'B1-plikt-rett')
L.vconj('slippe – Präteritum', 'unregelmäßig', ['slapp'], 'B1-plikt-rett')
L.vconj('slippe – Perfekt', 'unregelmäßig', ['har sluppet'], 'B1-plikt-rett')
L.tno('Darf ich den Hund mitnehmen?', ['Har jeg lov til å ta med hunden?', 'Har jeg lov til å ta med meg hunden?'], 'B1-plikt-rett')
L.tno('Wir mussten nicht warten.', ['Vi slapp å vente.', 'Vi trengte ikke å vente.', 'Vi trengte ikke vente.'], 'B1-plikt-rett')
L.tno('Wer ist für die Schlüssel verantwortlich?', ['Hvem har ansvar for nøklene?', 'Hvem har ansvaret for nøklene?'], 'B1-plikt-rett')
L.tno('Lies den Vertrag genau.', ['Les kontrakten nøye.'], 'B1-plikt-rett')
L.tde('Hvis du jobber overtid, har du rett til ekstra betalt.', ['Wenn du Überstunden machst, hast du Anspruch auf Zusatzvergütung.', 'Wenn du Überstunden machst, hast du ein Recht auf zusätzliche Bezahlung.'], 'B1-plikt-rett')
L.word_in('Gewerkschaft', 'fagforening', None, 'B1-plikt-rett')
L.word_in('Überstunden', 'overtid', None, 'B1-plikt-rett')
L.word_in('Vertrag', 'kontrakt', None, 'B1-plikt-rett')
L.listen('Wie viele Wochen Urlaub hat man?', 'Alle har rett til fem ukers ferie.', ['Fünf', 'Vier', 'Drei'], 'Fünf')
L.listen('Was muss der Arbeitgeber geben?', 'Arbeidsgiveren er nødt til å gi deg en skriftlig kontrakt.', ['Einen schriftlichen Vertrag', 'Ein Firmenauto', 'Einen Bonus'], 'Einen schriftlichen Vertrag')
L.dict('Du trenger ikke komme før ni.', 'Du musst nicht vor neun kommen.')
L.dict('Alle har rett til fem ukers ferie.', 'Alle haben Anspruch auf fünf Wochen Urlaub.')
L.essay('Vergleiche die Arbeitsbedingungen in deinem Heimatland mit Norwegen (90–110 Wörter): Arbeitszeit, Urlaub, Überstunden, Rechte. Benutze være nødt til, ha lov til, slippe å, trenger ikke und ha rett til.',
        ['være nødt til', 'ha lov til', 'slippe å', 'trenger ikke', 'ha rett til'],
        'I Tyskland jobber mange 40 timer i uka, mens man i Norge vanligvis jobber 37,5 timer. I begge land har man rett til minst fire ukers ferie, men i Norge er det fem. Jeg synes det er fint at man ofte slipper å jobbe lenge på fredager om sommeren. I Tyskland er man noen ganger nødt til å jobbe overtid uten ekstra betalt. Her har man ikke lov til å jobbe ubegrenset overtid, og man har rett til betaling for den. En stor forskjell er også at man ikke trenger å si «De» til sjefen. Alt i alt liker jeg det norske arbeidslivet bedre.',
        ['Modalausdrücke korrekt.', 'Vergleich klar.'], minWords=90)
L.speak('Heldigvis slipper jeg å jobbe overtid, og jeg har rett til fem ukers ferie.', 'Zum Glück muss ich keine Überstunden machen, und ich habe Anspruch auf fünf Wochen Urlaub.')
L.save()
