import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Briefe an Behörden ----------------
L = Lesson('B2-M27-L01', 'Jeg viser til …: Briefe an Behörden',
           ['Briefe und Nachrichten an Behörden (NAV, Skatteetaten, kommunen) korrekt aufbauen', 'Feste Formeln für Bezug, Anliegen, Anlagen und Schluss verwenden', 'Ein Anliegen knapp und sachlich formulieren'], 'B2-M26-L03')
L.rule('B2-offentlig-brev', 'Formeln für Schreiben an Behörden',
       ['Kopf: Navn, adresse, fødselsnummer (nur wenn nötig, sicher über Portal senden), dato. – Saksnummer / Deres referanse: 24/1234 (Aktenzeichen).',
        'Betreff: «Vedrørende …» oder «Ang. …» (betreffend) – z. B. Vedrørende søknad om bostøtte, saksnummer 24/1234.',
        'Bezug: Jeg viser til brev av 3. mars. (Ich beziehe mich auf Ihr Schreiben vom 3. März.) – Jeg viser til telefonsamtale med saksbehandler Lunde i går.',
        'Anliegen: Jeg henvender meg til dere fordi … (Ich wende mich an Sie, weil …) – Jeg ber om at … – Jeg ber om å få opplyst … (um Auskunft bitten)',
        'Anlagen: Vedlagt følger kopi av … (Anbei finden Sie …) – Se vedlegg.',
        'Schluss: Jeg ser fram til et snarlig svar. – Ta gjerne kontakt hvis dere trenger flere opplysninger. – Med vennlig hilsen (Standard; «Høyaktelsesfullt» ist veraltet).',
        'Behörden in Norwegen kommuniziert man oft digital: via Altinn, NAV.no oder «Digipost». Sensible Daten nie in normaler E-Mail.'],
       table=(['Teil', 'Formel'], [['Betreff', 'Vedrørende …'], ['Bezug', 'Jeg viser til brev av …'], ['Anliegen', 'Jeg henvender meg til dere fordi …'], ['Bitte', 'Jeg ber om at …'], ['Anlage', 'Vedlagt følger …'], ['Schluss', 'Jeg ser fram til et snarlig svar.']]),
       ex=[('Jeg viser til brev av 3. mars om tilbakebetaling av bostøtte.', 'Ich beziehe mich auf Ihr Schreiben vom 3. März zur Rückzahlung des Wohngelds.'),
           ('Vedlagt følger kopi av arbeidskontrakten.', 'Anbei finden Sie eine Kopie des Arbeitsvertrags.'),
           ('Jeg ber om å få opplyst hvor lang saksbehandlingstiden er.', 'Ich bitte um Auskunft, wie lange die Bearbeitungszeit ist.')],
       mistakes=[('Jeg viser på brevet deres.', 'Jeg viser til brevet deres.', 'vise til.'), ('Hei NAV! Hva skjer med saken min?', 'Jeg ber om å få opplyst status i saken min, saksnummer 24/1234.', 'Sachlich, mit Aktenzeichen.')])
L.noun('saksnummer', 'n', 'Aktenzeichen', 'saksnummeret', 'saksnummer', 'saksnumrene', 'Oppgi alltid saksnummeret.', 'Gib immer das Aktenzeichen an.')
L.noun('saksbehandler', 'm', 'Sachbearbeiter(in)', 'saksbehandleren', 'saksbehandlere', 'saksbehandlerne', 'Saksbehandleren ringte meg i går.', 'Die Sachbearbeiterin rief mich gestern an.')
L.noun('vedlegg', 'n', 'Anlage, Anhang', 'vedlegget', 'vedlegg', 'vedleggene', 'Se vedlegg.', 'Siehe Anlage.')
L.noun('opplysning', 'm', 'Auskunft, Angabe', 'opplysningen', 'opplysninger', 'opplysningene', 'Vi trenger flere opplysninger.', 'Wir brauchen weitere Angaben.')
L.noun('etat', 'm', 'Behörde, Amt', 'etaten', 'etater', 'etatene', 'Skatteetaten sender skattemeldingen i mars.', 'Das Steueramt verschickt die Steuererklärung im März.')
L.mass('saksbehandlingstid', 'm', 'Bearbeitungszeit', 'Saksbehandlingstiden er åtte uker.', 'Die Bearbeitungszeit beträgt acht Wochen.')
L.verb('henvende seg', 'sich wenden an', 'henvender seg', 'henvendte seg', 'har henvendt seg', 'Jeg henvender meg til dere angående bostøtte.', 'Ich wende mich wegen des Wohngelds an Sie.')
L.verb('vise til', 'sich beziehen auf', 'viser til', 'viste til', 'har vist til', 'Jeg viser til samtalen vår.', 'Ich beziehe mich auf unser Gespräch.')
L.word('vedrørende', 'betreffend, bezüglich', 'prep', 'Vedrørende søknaden din: Vi trenger mer dokumentasjon.', 'Bezüglich deines Antrags: Wir brauchen mehr Unterlagen.')
L.word('snarlig', 'baldig', 'adj', 'Jeg ser fram til et snarlig svar.', 'Ich freue mich auf eine baldige Antwort.')
L.examples([('Jeg henvender meg til dere fordi jeg ikke har mottatt svar på søknaden min.', 'Ich wende mich an Sie, weil ich keine Antwort auf meinen Antrag erhalten habe.'),
            ('Søknaden ble sendt 10. januar via Altinn.', 'Der Antrag wurde am 10. Januar über Altinn gesendet.'),
            ('Ta gjerne kontakt hvis dere trenger flere opplysninger.', 'Melden Sie sich gerne, wenn Sie weitere Angaben benötigen.'),
            ('Jeg ber om at saken behandles så snart som mulig.', 'Ich bitte darum, dass die Sache so bald wie möglich bearbeitet wird.'),
            ('Med vennlig hilsen Anna Kowalski', 'Mit freundlichen Grüßen Anna Kowalski')])
L.reading('Brev til kommunen', [('Vedrørende søknad om barnehageplass, saksnummer 24/5521.', 'Betreff: Antrag auf einen Kindergartenplatz, Aktenzeichen 24/5521.'),
                                ('Jeg viser til søknaden min av 15. februar og til brevet deres av 2. april.', 'Ich beziehe mich auf meinen Antrag vom 15. Februar und auf Ihr Schreiben vom 2. April.'),
                                ('I brevet står det at vi har fått plass i Solbakken barnehage fra august, men vi har ikke mottatt noe kontraktsforslag.', 'Im Schreiben steht, dass wir ab August einen Platz im Kindergarten Solbakken bekommen haben, aber wir haben keinen Vertragsentwurf erhalten.'),
                                ('Jeg ber derfor om å få opplyst når kontrakten blir sendt, og om oppstartsdatoen er bekreftet.', 'Ich bitte daher um Auskunft, wann der Vertrag verschickt wird und ob das Startdatum bestätigt ist.'),
                                ('Vedlagt følger kopi av brevet. Jeg ser fram til et snarlig svar.', 'Anbei finden Sie eine Kopie des Schreibens. Ich freue mich auf eine baldige Antwort.')],
          [('Worum geht es?', ['Um einen Kindergartenplatz', 'Um Wohngeld', 'Um Steuern'], 'Um einen Kindergartenplatz'),
           ('Was fehlt der Familie?', ['Ein Vertragsentwurf', 'Der Platz selbst', 'Das Aktenzeichen'], 'Ein Vertragsentwurf'),
           ('Was liegt dem Brief bei?', ['Eine Kopie des Schreibens der Gemeinde', 'Ein Arbeitsvertrag', 'Nichts'], 'Eine Kopie des Schreibens der Gemeinde')])
L.prep('Jeg viser ___ brev av 3. mars.', 'Ich beziehe mich auf Ihr Schreiben vom 3. März.', ['til', 'på', 'om'], 'til', 'B2-offentlig-brev')
L.cw('___ følger kopi av kontrakten.', 'Anbei finden Sie eine Kopie des Vertrags.', ['Vedlagt', 'Vedlegg', 'Vedla'], 'Vedlagt', 'B2-offentlig-brev')
L.cw('Jeg ___ meg til dere angående bostøtte.', 'Ich wende mich wegen des Wohngelds an Sie.', ['henvender', 'vender', 'henviser'], 'henvender', 'B2-offentlig-brev')
L.cw('Jeg ser fram til et ___ svar.', 'Ich freue mich auf eine baldige Antwort.', ['snarlig', 'snart', 'snarest'], 'snarlig', 'B2-offentlig-brev')
L.cw('Oppgi alltid ___.', 'Gib immer das Aktenzeichen an.', ['saksnummeret', 'saksnummer', 'sakens nummer'], 'saksnummeret', 'B2-offentlig-brev')
L.cw('Jeg ber om å få ___ status i saken.', 'Ich bitte um Auskunft über den Stand der Sache.', ['opplyst', 'opplyse', 'oppleve'], 'opplyst', 'B2-offentlig-brev')
L.pick('Welche Grußformel ist heute in Norwegen Standard?', ['Med vennlig hilsen', 'Høyaktelsesfullt', 'Kos og klem'], 'Med vennlig hilsen', prompt='Stil', rule='B2-offentlig-brev')
L.pick('Welcher Betreff ist am besten?', ['Vedrørende søknad om bostøtte, saksnummer 24/1234', 'Hei!', 'Spørsmål'], 'Vedrørende søknad om bostøtte, saksnummer 24/1234', prompt='Betreff', rule='B2-offentlig-brev')
L.fix('Jeg viser på brevet av 3. mars.', 'Jeg viser til brevet av 3. mars.', 'preposition', 'vise til.', 'B2-offentlig-brev')
L.fix('Vedlegg følger kopi av passet.', 'Vedlagt følger kopi av passet.', 'form', 'Vedlagt følger …', 'B2-offentlig-brev')
L.fix('Hei NAV, hva skjer med saken min?', 'Jeg ber om å få opplyst status i saken min.', 'style', 'Sachlich-formell.', 'B2-offentlig-brev')
L.tno('Siehe Anlage.', ['Se vedlegg.', 'Se vedlagt.'], 'B2-offentlig-brev')
L.tno('Wir brauchen weitere Angaben.', ['Vi trenger flere opplysninger.', 'Vi trenger mer informasjon.'], 'B2-offentlig-brev')
L.tno('Die Bearbeitungszeit beträgt acht Wochen.', ['Saksbehandlingstiden er åtte uker.', 'Saksbehandlingstiden er på åtte uker.'], 'B2-offentlig-brev')
L.tde('Ta gjerne kontakt hvis dere trenger flere opplysninger.', ['Melden Sie sich gerne, wenn Sie weitere Angaben benötigen.', 'Kontaktieren Sie uns gerne, wenn Sie weitere Informationen brauchen.'], 'B2-offentlig-brev')
L.word_in('Aktenzeichen', 'saksnummer', None, 'B2-offentlig-brev')
L.word_in('Anlage, Anhang', 'vedlegg', None, 'B2-offentlig-brev')
L.word_in('Sachbearbeiter', 'saksbehandler', None, 'B2-offentlig-brev')
L.listen('Wann wurde der Antrag gesendet?', 'Søknaden ble sendt 10. januar via Altinn.', ['Am 10. Januar', 'Am 15. Februar', 'Am 2. April'], 'Am 10. Januar')
L.listen('Wie lange ist die Bearbeitungszeit?', 'Saksbehandlingstiden er åtte uker.', ['Acht Wochen', 'Acht Tage', 'Acht Monate'], 'Acht Wochen')
L.dict('Jeg viser til brev av tredje mars.', 'Ich beziehe mich auf Ihr Schreiben vom dritten März.')
L.dict('Vedlagt følger kopi av arbeidskontrakten.', 'Anbei finden Sie eine Kopie des Arbeitsvertrags.')
L.letter('Schreibe an Skatteetaten (80–100 Wörter): Du bist im Oktober nach Bergen gezogen, aber die Steuerkarte ist noch auf die alte Gemeinde ausgestellt, und du zahlst zu viel Steuer. Beziehe dich auf ein Telefonat, bitte um Korrektur und lege die Mietvertragskopie bei.',
         ['vedrørende', 'jeg viser til', 'jeg henvender meg', 'jeg ber om at', 'vedlagt følger', 'snarlig svar'],
         'Vedrørende skattekort for 2025. Jeg viser til telefonsamtale med Skatteetaten 12. november. Jeg henvender meg til dere fordi jeg flyttet fra Ålesund til Bergen 1. oktober, men skattekortet mitt er fortsatt registrert på Ålesund kommune. Siden skattetrekket er for høyt, betaler jeg mer skatt enn nødvendig hver måned. Jeg ber derfor om at skattekortet endres så snart som mulig. Vedlagt følger kopi av leiekontrakten. Ta gjerne kontakt hvis dere trenger flere opplysninger. Jeg ser fram til et snarlig svar. Med vennlig hilsen Anna Kowalski',
         ['Aufbau korrekt.', 'Feste Formeln.', 'Sachlich und knapp.'], minWords=70)
L.speak('Jeg viser til brev av tredje mars og ber om et snarlig svar.', 'Ich beziehe mich auf Ihr Schreiben vom dritten März und bitte um eine baldige Antwort.')
L.save()

# ---------------- L02 Widerspruch ----------------
L = Lesson('B2-M27-L02', 'Jeg klager herved på vedtaket: Widerspruch einlegen',
           ['Gegen einen Bescheid einer Behörde Widerspruch einlegen', 'Einen Widerspruch klar begründen (feil faktum, feil regelbruk)', 'Die Begriffe vedtak, klagefrist, omgjøre, begrunnelse sicher verwenden'], 'B2-M27-L01')
L.rule('B2-klage-vedtak', 'Widerspruch gegen einen Bescheid',
       ['Ein «vedtak» ist ein behördlicher Bescheid. Laut forvaltningsloven darf man fast immer «klage» (Widerspruch einlegen). Die klagefrist ist meist 3 uker (drei Wochen) ab Erhalt.',
        'Aufbau: 1. Hvilket vedtak? (Datum, Aktenzeichen) – 2. Jeg klager herved på … – 3. Begrunnelse: Warum ist der Bescheid falsch? – 4. Hva ønsker du? (Jeg ber om at vedtaket omgjøres.) – 5. Dokumentation.',
        'Typische Begründungen: Vedtaket bygger på feil opplysninger / feil faktum. – Det er ikke tatt hensyn til … – Dere har lagt til grunn at …, men det stemmer ikke. (Sie sind davon ausgegangen, dass …)',
        'Wünsche: Jeg ber om at vedtaket omgjøres. (geändert / aufgehoben wird) – Jeg ber om utsatt iverksettelse. (Aufschub der Vollziehung) – Jeg ber om innsyn i saksdokumentene. (Akteneinsicht)',
        'Wenn die Frist knapp ist: Jeg ber om utsatt klagefrist. – Eine kurze Klage einreichen und die Begründung nachreichen.'],
       table=(['Begriff', 'Deutsch'], [['vedtak', 'Bescheid'], ['klage på et vedtak', 'Widerspruch einlegen'], ['klagefrist', 'Widerspruchsfrist'], ['begrunnelse', 'Begründung'], ['omgjøre', 'ändern, aufheben'], ['innsyn', 'Einsicht'], ['avslag', 'Ablehnung']]),
       ex=[('Jeg klager herved på vedtaket av 4. mai om avslag på bostøtte.', 'Hiermit lege ich Widerspruch gegen den Bescheid vom 4. Mai über die Ablehnung des Wohngelds ein.'),
           ('Vedtaket bygger på feil opplysninger om inntekten min.', 'Der Bescheid beruht auf falschen Angaben zu meinem Einkommen.'),
           ('Jeg ber om at vedtaket omgjøres.', 'Ich bitte darum, dass der Bescheid geändert wird.')],
       mistakes=[('Jeg klager over vedtaket.', 'Jeg klager på vedtaket.', 'klage på et vedtak.'), ('Jeg ber om at vedtaket gjøres om igjen.', 'Jeg ber om at vedtaket omgjøres.', 'omgjøres.')])
L.noun('vedtak', 'n', 'Bescheid, Beschluss', 'vedtaket', 'vedtak', 'vedtakene', 'Vi har mottatt vedtaket.', 'Wir haben den Bescheid erhalten.')
L.noun('klagefrist', 'm', 'Widerspruchsfrist', 'klagefristen', 'klagefrister', 'klagefristene', 'Klagefristen er tre uker.', 'Die Widerspruchsfrist beträgt drei Wochen.')
L.noun('begrunnelse', 'm', 'Begründung', 'begrunnelsen', 'begrunnelser', 'begrunnelsene', 'Vedtaket mangler begrunnelse.', 'Dem Bescheid fehlt eine Begründung.')
L.noun('avslag', 'n', 'Ablehnung', 'avslaget', 'avslag', 'avslagene', 'Jeg fikk avslag på søknaden.', 'Mein Antrag wurde abgelehnt.')
L.mass('innsyn', 'n', 'Einsicht', 'Jeg ber om innsyn i saken.', 'Ich bitte um Akteneinsicht.')
L.mass('dokumentasjon', 'm', 'Unterlagen, Nachweis', 'Send dokumentasjon på inntekten.', 'Schicke einen Einkommensnachweis.')
L.verb('omgjøre', 'ändern, aufheben', 'omgjør', 'omgjorde', 'har omgjort', 'NAV omgjorde vedtaket.', 'NAV änderte den Bescheid.')
L.verb('begrunne', 'begründen', 'begrunner', 'begrunnet', 'har begrunnet', 'Klagen må begrunnes.', 'Der Widerspruch muss begründet werden.')
L.verb('avslå', 'ablehnen', 'avslår', 'avslo', 'har avslått', 'Søknaden ble avslått.', 'Der Antrag wurde abgelehnt.')
L.word('herved', 'hiermit', 'adv', 'Jeg klager herved på vedtaket.', 'Hiermit lege ich Widerspruch gegen den Bescheid ein.')
L.phrase('legge til grunn', 'zugrunde legen, davon ausgehen', 'Dere har lagt til grunn at jeg jobber fullt.', 'Sie sind davon ausgegangen, dass ich Vollzeit arbeite.')
L.examples([('Klagen må sendes innen tre uker etter at du mottok vedtaket.', 'Der Widerspruch muss innerhalb von drei Wochen nach Erhalt des Bescheids gesendet werden.'),
            ('Dere har lagt til grunn at jeg bor alene, men vi er tre i husstanden.', 'Sie sind davon ausgegangen, dass ich allein wohne, aber wir sind drei im Haushalt.'),
            ('Det er ikke tatt hensyn til at jeg var sykmeldt i perioden.', 'Es wurde nicht berücksichtigt, dass ich in dem Zeitraum krankgeschrieben war.'),
            ('Jeg ber om innsyn i saksdokumentene.', 'Ich bitte um Einsicht in die Akten.'),
            ('Hvis vedtaket ikke omgjøres, sendes klagen videre til klageinstansen.', 'Wenn der Bescheid nicht geändert wird, wird der Widerspruch an die Widerspruchsbehörde weitergeleitet.')])
L.reading('Klage på avslag', [('Jeg klager herved på NAVs vedtak av 4. mai, saksnummer 24/7781, om avslag på arbeidsavklaringspenger.', 'Hiermit lege ich Widerspruch gegen den Bescheid von NAV vom 4. Mai, Aktenzeichen 24/7781, über die Ablehnung des Arbeitsabklärungsgeldes ein.'),
                              ('I vedtaket legger NAV til grunn at jeg kan jobbe fullt.', 'Im Bescheid geht NAV davon aus, dass ich Vollzeit arbeiten kann.'),
                              ('Dette stemmer ikke. Det er ikke tatt hensyn til den nye legeerklæringen av 20. april, som viser at jeg maksimalt kan jobbe 50 prosent.', 'Das stimmt nicht. Die neue ärztliche Bescheinigung vom 20. April wurde nicht berücksichtigt, die zeigt, dass ich maximal 50 Prozent arbeiten kann.'),
                              ('Vedtaket bygger dermed på feil faktum.', 'Der Bescheid beruht damit auf einem falschen Sachverhalt.'),
                              ('Jeg ber om at vedtaket omgjøres. Legeerklæringen følger vedlagt.', 'Ich bitte darum, dass der Bescheid geändert wird. Die ärztliche Bescheinigung liegt bei.')],
          [('Wogegen legt die Person Widerspruch ein?', ['Gegen eine Ablehnung von NAV', 'Gegen eine Steuerforderung', 'Gegen eine Kündigung'], 'Gegen eine Ablehnung von NAV'),
           ('Wovon ging NAV aus?', ['Dass die Person Vollzeit arbeiten kann', 'Dass die Person krank ist', 'Dass die Person umgezogen ist'], 'Dass die Person Vollzeit arbeiten kann'),
           ('Was wurde nicht berücksichtigt?', ['Eine neue ärztliche Bescheinigung', 'Der Arbeitsvertrag', 'Die Miete'], 'Eine neue ärztliche Bescheinigung')])
L.prep('Jeg klager herved ___ vedtaket.', 'Hiermit lege ich Widerspruch gegen den Bescheid ein.', ['på', 'over', 'mot'], 'på', 'B2-klage-vedtak')
L.cw('Jeg ber om at vedtaket ___.', 'Ich bitte darum, dass der Bescheid geändert wird.', ['omgjøres', 'omgjør', 'omgjort'], 'omgjøres', 'B2-klage-vedtak')
L.cw('___ er tre uker.', 'Die Widerspruchsfrist beträgt drei Wochen.', ['Klagefristen', 'Klagefrist', 'Klagetiden er'], 'Klagefristen', 'B2-klage-vedtak')
L.cw('Søknaden ble ___.', 'Der Antrag wurde abgelehnt.', ['avslått', 'avslo', 'avslag'], 'avslått', 'B2-klage-vedtak')
L.cw('Dere har lagt til ___ at jeg bor alene.', 'Sie sind davon ausgegangen, dass ich allein wohne.', ['grunn', 'grunnen', 'grunns'], 'grunn', 'B2-klage-vedtak')
L.cw('Jeg ber om ___ i saksdokumentene.', 'Ich bitte um Einsicht in die Akten.', ['innsyn', 'innsikt', 'oversyn'], 'innsyn', 'B2-klage-vedtak')
L.pick('Was ist die übliche Widerspruchsfrist in Norwegen?', ['Drei Wochen', 'Drei Monate', 'Ein Jahr'], 'Drei Wochen', prompt='Landeskunde', rule='B2-klage-vedtak')
L.pick('Welche Begründung ist am stärksten?', ['Vedtaket bygger på feil opplysninger: Inntekten min var 280 000, ikke 380 000.', 'Jeg synes vedtaket er urettferdig.', 'Jeg trenger pengene.'], 'Vedtaket bygger på feil opplysninger: Inntekten min var 280 000, ikke 380 000.', prompt='Begründung', rule='B2-klage-vedtak')
L.fix('Jeg klager over vedtaket av 4. mai.', 'Jeg klager på vedtaket av 4. mai.', 'preposition', 'klage på.', 'B2-klage-vedtak')
L.fix('Jeg ber om at vedtaket blir gjort om igjen.', 'Jeg ber om at vedtaket omgjøres.', 'style', 'Fachbegriff: omgjøres.', 'B2-klage-vedtak')
L.fix('Vedtaket bygger på feile opplysninger.', 'Vedtaket bygger på feil opplysninger.', 'form', 'feil ist unveränderlich.', 'B2-klage-vedtak')
L.tno('Mein Antrag wurde abgelehnt.', ['Jeg fikk avslag på søknaden.', 'Søknaden min ble avslått.'], 'B2-klage-vedtak')
L.tno('Der Widerspruch muss begründet werden.', ['Klagen må begrunnes.', 'Klagen må bli begrunnet.'], 'B2-klage-vedtak')
L.tno('Dem Bescheid fehlt eine Begründung.', ['Vedtaket mangler begrunnelse.', 'Vedtaket mangler en begrunnelse.'], 'B2-klage-vedtak')
L.tde('Det er ikke tatt hensyn til at jeg var sykmeldt i perioden.', ['Es wurde nicht berücksichtigt, dass ich in dem Zeitraum krankgeschrieben war.'], 'B2-klage-vedtak')
L.word_in('Bescheid', 'vedtak', None, 'B2-klage-vedtak')
L.word_in('Begründung', 'begrunnelse', None, 'B2-klage-vedtak')
L.word_in('hiermit', 'herved', None, 'B2-klage-vedtak')
L.listen('Wie viel kann die Person maximal arbeiten?', 'Legeerklæringen viser at jeg maksimalt kan jobbe 50 prosent.', ['50 Prozent', '100 Prozent', '20 Prozent'], '50 Prozent')
L.listen('Wohin geht der Widerspruch, wenn der Bescheid nicht geändert wird?', 'Hvis vedtaket ikke omgjøres, sendes klagen videre til klageinstansen.', ['An die Widerspruchsbehörde', 'An die Polizei', 'Zurück an den Absender'], 'An die Widerspruchsbehörde')
L.dict('Jeg klager herved på vedtaket av fjerde mai.', 'Hiermit lege ich Widerspruch gegen den Bescheid vom vierten Mai ein.')
L.dict('Vedtaket bygger på feil opplysninger om inntekten min.', 'Der Bescheid beruht auf falschen Angaben zu meinem Einkommen.')
L.letter('Schreibe einen Widerspruch (100–120 Wörter): Die Gemeinde hat deinen Antrag auf einen Parkausweis für Behinderte (parkeringstillatelse for forflytningshemmede) abgelehnt, weil «keine Dokumentation» vorlag. Du hattest aber eine ärztliche Bescheinigung geschickt.',
         ['jeg klager herved på', 'saksnummer', 'legge til grunn', 'feil faktum', 'omgjøres', 'vedlagt følger'],
         'Klage på vedtak om parkeringstillatelse, saksnummer 25/0342. Jeg klager herved på vedtaket av 2. juni, der søknaden min om parkeringstillatelse for forflytningshemmede ble avslått. I vedtaket legger kommunen til grunn at søknaden manglet dokumentasjon. Dette stemmer ikke. Jeg sendte legeerklæring fra fastlegen min sammen med søknaden 10. mai, og jeg fikk bekreftelse på at den var mottatt. Vedtaket bygger derfor på feil faktum. Legeerklæringen viser at jeg ikke kan gå mer enn 100 meter. Jeg ber om at vedtaket omgjøres og at jeg får parkeringstillatelse. Vedlagt følger en ny kopi av legeerklæringen og mottaksbekreftelsen. Med vennlig hilsen Leif Olsen',
         ['Bescheid genau benannt.', 'Klare Begründung.', 'Forderung und Anlage.'], minWords=85)
L.speak('Jeg klager herved på vedtaket og ber om at det omgjøres.', 'Hiermit lege ich Widerspruch gegen den Bescheid ein und bitte um Änderung.')
L.save()

# ---------------- L03 Anträge ----------------
L = Lesson('B2-M27-L03', 'Jeg søker herved om …: Anträge stellen',
           ['Formelle Anträge an Behörden, Arbeitgeber oder Schulen schreiben', 'Einen Antrag überzeugend begründen', 'Die Begriffe innvilge, avslå, permisjon, tillatelse, støtte verwenden'], 'B2-M27-L02')
L.rule('B2-soknad-tillatelse', 'Anträge: Aufbau und Begründung',
       ['Einleitung: Jeg søker herved om … (Hiermit beantrage ich …) – søke om permisjon (Freistellung), studiestøtte, byggetillatelse, oppholdstillatelse, fritak (Befreiung), utsettelse (Aufschub).',
        'Begründung: Søknaden begrunnes med at … – Bakgrunnen for søknaden er … – Dette er nødvendig fordi … – Jeg oppfyller vilkårene, fordi … (erfülle die Voraussetzungen)',
        'Konkrete Angaben: tidsrom (fra … til …), beløp, adresse, gårds- og bruksnummer (Grundstücksnummer) usw.',
        'Antwort der Behörde: Søknaden er innvilget (bewilligt) / avslått (abgelehnt) / delvis innvilget. – Søknaden er under behandling.',
        'Schluss: Jeg håper på en positiv behandling av søknaden. – Dokumentasjon følger vedlagt.'],
       table=(['Ausdruck', 'Deutsch'], [['søke om', 'beantragen'], ['innvilge', 'bewilligen'], ['avslå', 'ablehnen'], ['vilkår', 'Voraussetzung, Bedingung'], ['permisjon', 'Freistellung, Urlaub'], ['fritak', 'Befreiung'], ['utsettelse', 'Aufschub']]),
       ex=[('Jeg søker herved om ulønnet permisjon fra 1. september til 31. desember.', 'Hiermit beantrage ich unbezahlten Urlaub vom 1. September bis 31. Dezember.'),
           ('Søknaden begrunnes med at jeg skal ta videreutdanning.', 'Der Antrag wird damit begründet, dass ich eine Weiterbildung machen werde.'),
           ('Søknaden ble delvis innvilget.', 'Der Antrag wurde teilweise bewilligt.')],
       mistakes=[('Jeg søker herved for permisjon.', 'Jeg søker herved om permisjon.', 'søke om.'), ('Søknaden ble innvilgt.', 'Søknaden ble innvilget.', 'innvilget.')])
L.noun('permisjon', 'm', 'Freistellung, (Sonder-)Urlaub', 'permisjonen', 'permisjoner', 'permisjonene', 'Hun har permisjon i et år.', 'Sie ist ein Jahr lang freigestellt.')
L.noun('tillatelse', 'm', 'Genehmigung, Erlaubnis', 'tillatelsen', 'tillatelser', 'tillatelsene', 'Du trenger tillatelse fra kommunen.', 'Du brauchst eine Genehmigung der Gemeinde.')
L.noun('vilkår', 'n', 'Voraussetzung, Bedingung', 'vilkåret', 'vilkår', 'vilkårene', 'Du oppfyller ikke vilkårene.', 'Du erfüllst die Voraussetzungen nicht.')
L.noun('fritak', 'n', 'Befreiung', 'fritaket', 'fritak', 'fritakene', 'Han søkte om fritak fra eksamen.', 'Er beantragte eine Befreiung von der Prüfung.')
L.noun('utsettelse', 'm', 'Aufschub', 'utsettelsen', 'utsettelser', 'utsettelsene', 'Kan jeg få utsettelse på innleveringen?', 'Kann ich einen Aufschub für die Abgabe bekommen?')
L.mass('studiestøtte', 'm', 'Studienförderung', 'Lånekassen gir studiestøtte.', 'Die staatliche Ausbildungskasse gewährt Studienförderung.')
L.verb('innvilge', 'bewilligen', 'innvilger', 'innvilget', 'har innvilget', 'Søknaden er innvilget.', 'Der Antrag ist bewilligt.')
L.verb('oppfylle', 'erfüllen', 'oppfyller', 'oppfylte', 'har oppfylt', 'Jeg oppfyller alle vilkårene.', 'Ich erfülle alle Voraussetzungen.')
L.verb('søke om', 'beantragen', 'søker om', 'søkte om', 'har søkt om', 'Vi har søkt om byggetillatelse.', 'Wir haben eine Baugenehmigung beantragt.')
L.phrase('under behandling', 'in Bearbeitung', 'Søknaden din er under behandling.', 'Dein Antrag ist in Bearbeitung.')
L.phrase('begrunnes med at', 'wird damit begründet, dass', 'Søknaden begrunnes med at moren min er syk.', 'Der Antrag wird damit begründet, dass meine Mutter krank ist.')
L.examples([('Bakgrunnen for søknaden er at jeg skal flytte til Tromsø.', 'Der Hintergrund des Antrags ist, dass ich nach Tromsø ziehen werde.'),
            ('Jeg oppfyller vilkårene, fordi jeg har bodd i Norge i tre år.', 'Ich erfülle die Voraussetzungen, weil ich seit drei Jahren in Norwegen wohne.'),
            ('Søknaden ble avslått fordi den kom for sent.', 'Der Antrag wurde abgelehnt, weil er zu spät kam.'),
            ('Jeg håper på en positiv behandling av søknaden.', 'Ich hoffe auf eine positive Bearbeitung des Antrags.'),
            ('Dokumentasjon følger vedlagt.', 'Unterlagen liegen bei.')])
L.reading('Søknad om utsettelse', [('Til Universitetet i Oslo, eksamenskontoret.', 'An die Universität Oslo, Prüfungsamt.'),
                                   ('Jeg søker herved om utsettelse av innleveringsfristen for masteroppgaven min fra 15. mai til 15. august.', 'Hiermit beantrage ich einen Aufschub der Abgabefrist meiner Masterarbeit vom 15. Mai auf den 15. August.'),
                                   ('Søknaden begrunnes med at jeg har vært sykmeldt i seks uker i vår etter en operasjon.', 'Der Antrag wird damit begründet, dass ich im Frühjahr nach einer Operation sechs Wochen krankgeschrieben war.'),
                                   ('Ifølge reglementet kan studenter få utsettelse ved dokumentert sykdom, så jeg mener at jeg oppfyller vilkårene.', 'Laut Prüfungsordnung können Studierende bei nachgewiesener Krankheit einen Aufschub bekommen, also meine ich, dass ich die Voraussetzungen erfülle.'),
                                   ('Sykmeldingen følger vedlagt. Jeg håper på en positiv behandling av søknaden.', 'Die Krankschreibung liegt bei. Ich hoffe auf eine positive Bearbeitung des Antrags.')],
          [('Was wird beantragt?', ['Ein Aufschub der Abgabefrist', 'Studienförderung', 'Eine Befreiung von der Prüfung'], 'Ein Aufschub der Abgabefrist'),
           ('Wie wird der Antrag begründet?', ['Mit einer Krankheit', 'Mit einem Umzug', 'Mit einem Job'], 'Mit einer Krankheit'),
           ('Was liegt bei?', ['Die Krankschreibung', 'Die Masterarbeit', 'Ein Mietvertrag'], 'Die Krankschreibung')])
L.prep('Jeg søker herved ___ permisjon.', 'Hiermit beantrage ich eine Freistellung.', ['om', 'for', 'på'], 'om', 'B2-soknad-tillatelse')
L.cw('Søknaden er ___.', 'Der Antrag ist bewilligt.', ['innvilget', 'innvilgt', 'innvilge'], 'innvilget', 'B2-soknad-tillatelse')
L.cw('Du oppfyller ikke ___.', 'Du erfüllst die Voraussetzungen nicht.', ['vilkårene', 'vilkår', 'vilkåret'], 'vilkårene', 'B2-soknad-tillatelse')
L.cw('Søknaden ___ med at moren min er syk.', 'Der Antrag wird damit begründet, dass meine Mutter krank ist.', ['begrunnes', 'begrunner', 'begrunnet'], 'begrunnes', 'B2-soknad-tillatelse')
L.cw('Søknaden din er under ___.', 'Dein Antrag ist in Bearbeitung.', ['behandling', 'behandlet', 'handling'], 'behandling', 'B2-soknad-tillatelse')
L.cw('Kan jeg få ___ på innleveringen?', 'Kann ich einen Aufschub für die Abgabe bekommen?', ['utsettelse', 'utsetting', 'utsatt'], 'utsettelse', 'B2-soknad-tillatelse')
L.pick('Was bedeutet «Søknaden ble delvis innvilget»?', ['Der Antrag wurde teilweise bewilligt.', 'Der Antrag wurde abgelehnt.', 'Der Antrag ist in Bearbeitung.'], 'Der Antrag wurde teilweise bewilligt.', prompt='Bedeutung', rule='B2-soknad-tillatelse')
L.pick('Was braucht man, um in Norwegen ein Gartenhaus über einer bestimmten Größe zu bauen?', ['byggetillatelse', 'permisjon', 'fritak'], 'byggetillatelse', prompt='Begriff', rule='B2-soknad-tillatelse')
L.fix('Jeg søker herved for studiestøtte.', 'Jeg søker herved om studiestøtte.', 'preposition', 'søke om.', 'B2-soknad-tillatelse')
L.fix('Søknaden ble innvilgt i går.', 'Søknaden ble innvilget i går.', 'spelling', 'innvilget.', 'B2-soknad-tillatelse')
L.fix('Jeg oppfyller vilkårene fordi har jeg bodd her lenge.', 'Jeg oppfyller vilkårene fordi jeg har bodd her lenge.', 'order', 'Nebensatz: Subjekt vor Verb.', 'B2-soknad-tillatelse')
L.tno('Wir haben eine Baugenehmigung beantragt.', ['Vi har søkt om byggetillatelse.', 'Vi har søkt om en byggetillatelse.'], 'B2-soknad-tillatelse')
L.tno('Ich erfülle alle Voraussetzungen.', ['Jeg oppfyller alle vilkårene.', 'Jeg oppfyller alle vilkår.'], 'B2-soknad-tillatelse')
L.tno('Der Antrag wurde abgelehnt, weil er zu spät kam.', ['Søknaden ble avslått fordi den kom for sent.', 'Søknaden ble avslått fordi den kom inn for sent.'], 'B2-soknad-tillatelse')
L.tde('Bakgrunnen for søknaden er at jeg skal flytte til Tromsø.', ['Der Hintergrund des Antrags ist, dass ich nach Tromsø ziehen werde.'], 'B2-soknad-tillatelse')
L.word_in('bewilligen', 'innvilge', None, 'B2-soknad-tillatelse')
L.word_in('Voraussetzung', 'vilkår', None, 'B2-soknad-tillatelse')
L.word_in('Genehmigung', 'tillatelse', None, 'B2-soknad-tillatelse')
L.listen('Bis wann soll die Frist verschoben werden?', 'Jeg søker om utsettelse fra 15. mai til 15. august.', ['Bis 15. August', 'Bis 15. Mai', 'Bis Weihnachten'], 'Bis 15. August')
L.listen('Wie lange war die Person krankgeschrieben?', 'Jeg har vært sykmeldt i seks uker i vår.', ['Sechs Wochen', 'Sechs Tage', 'Sechs Monate'], 'Sechs Wochen')
L.dict('Jeg søker herved om ulønnet permisjon.', 'Hiermit beantrage ich unbezahlten Urlaub.')
L.dict('Søknaden begrunnes med at jeg skal ta videreutdanning.', 'Der Antrag wird damit begründet, dass ich eine Weiterbildung machen werde.')
L.letter('Schreibe an deine Arbeitgeberin einen Antrag auf drei Monate unbezahlte Freistellung (90–110 Wörter), weil du deinen kranken Vater in Deutschland pflegen willst. Nenne Zeitraum, Begründung und biete eine Übergabe an.',
         ['jeg søker herved om', 'fra … til', 'søknaden begrunnes med at', 'vedlagt', 'jeg håper på en positiv behandling'],
         'Søknad om ulønnet permisjon. Jeg søker herved om ulønnet permisjon fra 1. februar til 30. april 2026. Søknaden begrunnes med at faren min, som bor i Hamburg, har fått en alvorlig diagnose og trenger hjelp i hverdagen den nærmeste tiden. Jeg er hans eneste barn. Jeg har jobbet i bedriften i seks år og har ikke hatt permisjon tidligere. Før permisjonen vil jeg sørge for en grundig overlevering til kollegene mine, og jeg er tilgjengelig på e-post ved behov. Legeerklæring følger vedlagt. Jeg håper på en positiv behandling av søknaden. Med vennlig hilsen Katrin Weber',
         ['Klarer Antrag.', 'Begründung.', 'Konkrete Angaben.'], minWords=80)
L.speak('Jeg søker herved om permisjon fra første februar til trettiende april.', 'Hiermit beantrage ich eine Freistellung vom ersten Februar bis zum dreißigsten April.')
L.save()
