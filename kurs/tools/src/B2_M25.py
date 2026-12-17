import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Besprechungen ----------------
L = Lesson('B2-M25-L01', 'Neste punkt på dagsorden: Besprechungen',
           ['Besprechungen leiten und sich aktiv beteiligen', 'Die feste Sprache von Tagesordnung, Protokoll und Aufgabenverteilung verwenden', 'Ergebnisse zusammenfassen und Verantwortliche festlegen'], 'B2-M24-L03')
L.rule('B2-mote', 'Sprache in Besprechungen',
       ['Eröffnen: Velkommen, alle sammen. Vi har en time, så la oss starte. – Har alle fått dagsorden? – Er det noen saker til eventuelt? (Verschiedenes)',
        'Durch die Tagesordnung: Første punkt er … – Da går vi videre til neste punkt. – Det tar vi opp under eventuelt. – Den saken utsetter vi til neste møte.',
        'Beteiligen: Kan jeg få ordet? – Jeg vil gjerne legge til noe. – Bare et kort innspill: … – Hvis jeg kan skyte inn noe … (kurz einwerfen)',
        'Entscheiden und verteilen: Er vi enige om det? – Da konkluderer vi med at … – Hvem tar ansvar for det? – Kari følger opp. – Frist: innen fredag.',
        'Schließen: For å oppsummere: … – Referatet sendes ut i morgen. – Neste møte blir … – Takk for et godt møte.',
        'Norwegische Besprechungskultur: flache Hierarchie, man duzt die Chefin, Pünktlichkeit ist wichtig, und alle sollen zu Wort kommen.'],
       table=(['Funktion', 'Ausdruck'], [['Tagesordnung', 'dagsorden / saksliste'], ['Verschiedenes', 'eventuelt'], ['Protokoll', 'referat'], ['Wort bitten', 'Kan jeg få ordet?'], ['vertagen', 'utsette til neste møte'], ['nachverfolgen', 'følge opp']]),
       ex=[('Da går vi videre til punkt tre på dagsorden.', 'Dann gehen wir weiter zu Punkt drei der Tagesordnung.'),
           ('Hvem tar ansvar for å kontakte kunden?', 'Wer übernimmt die Verantwortung, den Kunden zu kontaktieren?'),
           ('For å oppsummere: Vi lanserer produktet i mai.', 'Zusammenfassend: Wir bringen das Produkt im Mai auf den Markt.')],
       mistakes=[('Kan jeg ta ordet?', 'Kan jeg få ordet?', 'få ordet.'), ('Vi tar det opp under diverse.', 'Vi tar det opp under eventuelt.', 'eventuelt = Verschiedenes.')])
L.noun('møte', 'n', 'Besprechung, Sitzung', 'møtet', 'møter', 'møtene', 'Møtet starter klokka ni.', 'Die Besprechung beginnt um neun Uhr.')
L.noun('dagsorden', 'm', 'Tagesordnung', 'dagsordenen', 'dagsordener', 'dagsordenene', 'Hva står på dagsorden i dag?', 'Was steht heute auf der Tagesordnung?')
L.noun('referat', 'n', 'Protokoll', 'referatet', 'referater', 'referatene', 'Hvem skriver referat?', 'Wer schreibt das Protokoll?')
L.noun('innspill', 'n', 'Beitrag, Anregung', 'innspillet', 'innspill', 'innspillene', 'Takk for et godt innspill.', 'Danke für den guten Beitrag.')
L.noun('frist', 'm', 'Frist', 'fristen', 'frister', 'fristene', 'Fristen er fredag.', 'Die Frist ist Freitag.')
L.noun('møteleder', 'm', 'Sitzungsleiter(in)', 'møtelederen', 'møteledere', 'møtelederne', 'Hun er møteleder i dag.', 'Sie leitet heute die Sitzung.')
L.verb('utsette', 'verschieben, vertagen', 'utsetter', 'utsatte', 'har utsatt', 'Vi utsetter saken til neste møte.', 'Wir vertagen die Sache auf die nächste Sitzung.')
L.verb('følge opp', 'nachverfolgen, sich kümmern um', 'følger opp', 'fulgte opp', 'har fulgt opp', 'Jeg følger opp med kunden.', 'Ich kümmere mich weiter um den Kunden.')
L.verb('oppsummere', 'zusammenfassen', 'oppsummerer', 'oppsummerte', 'har oppsummert', 'Kan du oppsummere?', 'Kannst du zusammenfassen?')
L.verb('konkludere', 'zu einem Schluss kommen', 'konkluderer', 'konkluderte', 'har konkludert', 'Vi konkluderer med at prosjektet fortsetter.', 'Wir kommen zu dem Schluss, dass das Projekt weitergeht.')
L.phrase('få ordet', 'das Wort bekommen', 'Kan jeg få ordet et øyeblikk?', 'Darf ich kurz etwas sagen?')
L.examples([('Er det noen saker til eventuelt?', 'Gibt es Themen unter Verschiedenes?'),
            ('Jeg vil gjerne legge til en ting før vi går videre.', 'Ich möchte gerne noch etwas ergänzen, bevor wir weitergehen.'),
            ('Det tar vi opp under eventuelt.', 'Das besprechen wir unter Verschiedenes.'),
            ('Referatet sendes ut i morgen.', 'Das Protokoll wird morgen verschickt.'),
            ('Da er vi enige. Takk for et godt møte.', 'Dann sind wir uns einig. Danke für die gute Besprechung.')])
L.dialog('Avdelingsmøtet', 'Eine Abteilungsleiterin leitet die Montagsbesprechung.', ('Leder', 'Ansatt'), [
    ('A', 'God morgen, alle sammen. Vi har en halvtime, så la oss starte. Første punkt er kundeundersøkelsen.', 'Guten Morgen, alle zusammen. Wir haben eine halbe Stunde, also fangen wir an. Erster Punkt ist die Kundenumfrage.'),
    ('B', 'Kan jeg få ordet? Resultatene viser at kundene er misfornøyde med svartiden.', 'Darf ich etwas sagen? Die Ergebnisse zeigen, dass die Kunden mit der Antwortzeit unzufrieden sind.'),
    ('A', 'Takk for innspillet. Hvem tar ansvar for å lage et forslag til forbedringer?', 'Danke für den Beitrag. Wer übernimmt es, einen Verbesserungsvorschlag zu machen?'),
    ('B', 'Jeg kan gjøre det, men jeg trenger hjelp fra IT.', 'Ich kann das machen, aber ich brauche Hilfe von der IT.'),
    ('A', 'Fint. Da følger du opp med IT, og fristen er fredag. Budsjettet utsetter vi til neste møte.', 'Gut. Dann kümmerst du dich mit der IT darum, und die Frist ist Freitag. Das Budget vertagen wir auf die nächste Sitzung.'),
    ('A', 'For å oppsummere: Svartiden skal ned, forslaget kommer fredag. Referatet sendes ut i dag. Takk for et godt møte.', 'Zusammenfassend: Die Antwortzeit soll sinken, der Vorschlag kommt am Freitag. Das Protokoll wird heute verschickt. Danke für die gute Besprechung.')])
L.cw('Kan jeg få ___?', 'Darf ich etwas sagen?', ['ordet', 'ord', 'ordene'], 'ordet', 'B2-mote')
L.cw('Det tar vi opp under ___.', 'Das besprechen wir unter Verschiedenes.', ['eventuelt', 'diverse', 'annet'], 'eventuelt', 'B2-mote')
L.cw('Vi ___ saken til neste møte.', 'Wir vertagen die Sache auf die nächste Sitzung.', ['utsetter', 'utsatt', 'setter ut'], 'utsetter', 'B2-mote')
L.cw('Hvem tar ___ for det?', 'Wer übernimmt die Verantwortung dafür?', ['ansvar', 'ansvaret', 'ansvarlig'], 'ansvar', 'B2-mote')
L.cw('Hvem skriver ___?', 'Wer schreibt das Protokoll?', ['referat', 'referanse', 'rapport'], 'referat', 'B2-mote')
L.cw('Jeg følger ___ med kunden.', 'Ich kümmere mich weiter um den Kunden.', ['opp', 'med', 'etter'], 'opp', 'B2-mote')
L.pick('Wie beendet eine Sitzungsleiterin typischerweise die Besprechung?', ['For å oppsummere: … Takk for et godt møte.', 'Kan jeg få ordet?', 'Første punkt er …'], 'For å oppsummere: … Takk for et godt møte.', prompt='Funktion', rule='B2-mote')
L.pick('Was ist typisch für die norwegische Besprechungskultur?', ['Flache Hierarchie, alle sollen zu Wort kommen', 'Nur der Chef spricht', 'Man siezt die Vorgesetzten'], 'Flache Hierarchie, alle sollen zu Wort kommen', prompt='Landeskunde', rule='B2-mote')
L.fix('Kan jeg ta ordet et øyeblikk?', 'Kan jeg få ordet et øyeblikk?', 'word', 'få ordet.', 'B2-mote')
L.fix('Vi utsetter saken på neste møte.', 'Vi utsetter saken til neste møte.', 'preposition', 'utsette til.', 'B2-mote')
L.fix('Vi konkluderer at prosjektet fortsetter.', 'Vi konkluderer med at prosjektet fortsetter.', 'missing', 'konkludere med.', 'B2-mote')
L.tno('Die Frist ist Freitag.', ['Fristen er fredag.', 'Fristen er på fredag.'], 'B2-mote')
L.tno('Das Protokoll wird morgen verschickt.', ['Referatet sendes ut i morgen.', 'Referatet blir sendt ut i morgen.'], 'B2-mote')
L.tno('Kannst du zusammenfassen?', ['Kan du oppsummere?'], 'B2-mote')
L.tde('Jeg vil gjerne legge til en ting før vi går videre.', ['Ich möchte gerne noch etwas ergänzen, bevor wir weitergehen.'], 'B2-mote')
L.word_in('Tagesordnung', ['dagsorden', 'saksliste'], None, 'B2-mote')
L.word_in('Frist', 'frist', None, 'B2-mote')
L.word_in('zusammenfassen', 'oppsummere', None, 'B2-mote')
L.cont('Er det noen saker til eventuelt?', 'Gibt es Themen unter Verschiedenes?', ['Ja, jeg vil gjerne si noe om sommerfesten.', 'Ja, jeg har eventuelt.', 'Kan jeg få referatet?'], 'Ja, jeg vil gjerne si noe om sommerfesten.', rule='B2-mote')
L.listen('Womit sind die Kunden unzufrieden?', 'Resultatene viser at kundene er misfornøyde med svartiden.', ['Mit der Antwortzeit', 'Mit dem Preis', 'Mit der Qualität'], 'Mit der Antwortzeit')
L.listen('Was wird vertagt?', 'Budsjettet utsetter vi til neste møte.', ['Das Budget', 'Die Kundenumfrage', 'Die Sommerfeier'], 'Das Budget')
L.dict('Da går vi videre til punkt tre på dagsorden.', 'Dann gehen wir weiter zu Punkt drei der Tagesordnung.')
L.dict('Hvem tar ansvar for å kontakte kunden?', 'Wer übernimmt die Verantwortung, den Kunden zu kontaktieren?')
L.letter('Schreibe ein kurzes Protokoll (70–90 Wörter) der Abteilungsbesprechung oben: Datum, Teilnehmer, Punkte, Beschlüsse, Verantwortliche, Fristen.',
         ['referat', 'til stede', 'vedtak', 'ansvar', 'frist', 'utsatt'],
         'Referat fra avdelingsmøte, mandag 3. mars. Til stede: Hanne (møteleder), Ali, Sofie og Per. Sak 1: Kundeundersøkelsen. Resultatene viser at kundene er misfornøyde med svartiden. Vedtak: Ali lager et forslag til forbedringer i samarbeid med IT. Ansvar: Ali. Frist: fredag 7. mars. Sak 2: Budsjett. Saken ble utsatt til neste møte. Eventuelt: Ingen saker. Neste møte: mandag 10. mars kl. 09.00. Referent: Sofie.',
         ['Klare Struktur.', 'Beschlüsse und Fristen.', 'Protokollstil.'], minWords=60)
L.speak('Kan jeg få ordet? Jeg vil gjerne legge til noe.', 'Darf ich etwas sagen? Ich möchte gerne etwas ergänzen.')
L.save()

# ---------------- L02 Präsentationen ----------------
L = Lesson('B2-M25-L02', 'Som dere ser av grafen: Präsentationen halten',
           ['Eine Präsentation klar gliedern', 'Signalwörter für Übergänge, Visualisierungen und Schluss verwenden', 'Auf Fragen aus dem Publikum reagieren'], 'B2-M25-L01')
L.rule('B2-presentasjon', 'Präsentationen strukturieren',
       ['Einleitung: I dag skal jeg snakke om … – Presentasjonen består av tre deler. – Først skal jeg …, deretter …, og til slutt …',
        'Übergänge: Dette leder meg over til … (Das führt mich zu …) – La oss nå se på … – Når det gjelder … (Was … betrifft) – Det bringer meg til mitt neste poeng.',
        'Visualisierungen: Som dere ser av grafen … – Her ser dere … – Den blå linjen viser … – Legg merke til at … (Beachten Sie, dass …)',
        'Schluss: Avslutningsvis vil jeg si … – Hovedbudskapet mitt er … (Kernbotschaft) – Takk for oppmerksomheten. – Har dere spørsmål?',
        'Fragen: Takk for et godt spørsmål. – Hvis jeg forstår deg riktig, … – Det vet jeg ikke sikkert, men jeg kan sjekke og komme tilbake til deg.'],
       table=(['Teil', 'Ausdruck'], [['Einleitung', 'I dag skal jeg snakke om …'], ['Gliederung', 'Presentasjonen består av tre deler.'], ['Übergang', 'Dette leder meg over til …'], ['Grafik', 'Som dere ser av grafen …'], ['Schluss', 'Avslutningsvis …'], ['Fragen', 'Har dere spørsmål?']]),
       ex=[('Presentasjonen består av tre deler: bakgrunn, resultater og forslag.', 'Die Präsentation besteht aus drei Teilen: Hintergrund, Ergebnisse und Vorschläge.'),
           ('Som dere ser av grafen, har salget økt jevnt.', 'Wie Sie an der Grafik sehen, ist der Umsatz gleichmäßig gestiegen.'),
           ('Det vet jeg ikke sikkert, men jeg kan komme tilbake til deg.', 'Das weiß ich nicht sicher, aber ich kann mich bei Ihnen melden.')],
       mistakes=[('Som dere ser på grafen …', 'Som dere ser av grafen …', 'se av (an etwas ablesen).'), ('Takk for oppmerksomhet.', 'Takk for oppmerksomheten.', 'Bestimmte Form.')])
L.noun('presentasjon', 'm', 'Präsentation', 'presentasjonen', 'presentasjoner', 'presentasjonene', 'Presentasjonen tar tjue minutter.', 'Die Präsentation dauert zwanzig Minuten.')
L.noun('lysbilde', 'n', 'Folie (Präsentation)', 'lysbildet', 'lysbilder', 'lysbildene', 'På neste lysbilde ser dere tallene.', 'Auf der nächsten Folie sehen Sie die Zahlen.')
L.noun('graf', 'm', 'Grafik, Diagramm', 'grafen', 'grafer', 'grafene', 'Grafen viser utviklingen.', 'Die Grafik zeigt die Entwicklung.')
L.noun('poeng', 'n', 'Punkt, Pointe', 'poenget', 'poeng', 'poengene', 'Det er et viktig poeng.', 'Das ist ein wichtiger Punkt.')
L.noun('hovedbudskap', 'n', 'Kernbotschaft', 'hovedbudskapet', 'hovedbudskap', 'hovedbudskapene', 'Hovedbudskapet mitt er enkelt.', 'Meine Kernbotschaft ist einfach.')
L.mass('oppmerksomhet', 'm', 'Aufmerksamkeit', 'Takk for oppmerksomheten.', 'Danke für Ihre Aufmerksamkeit.')
L.verb('bestå av', 'bestehen aus', 'består av', 'besto av', 'har bestått av', 'Teamet består av fem personer.', 'Das Team besteht aus fünf Personen.')
L.verb('lede over til', 'überleiten zu', 'leder over til', 'ledet over til', 'har ledet over til', 'Dette leder meg over til neste punkt.', 'Das führt mich zum nächsten Punkt.')
L.verb('illustrere', 'veranschaulichen', 'illustrerer', 'illustrerte', 'har illustrert', 'La meg illustrere det med et eksempel.', 'Lassen Sie mich das an einem Beispiel veranschaulichen.')
L.word('avslutningsvis', 'abschließend', 'adv', 'Avslutningsvis vil jeg takke teamet.', 'Abschließend möchte ich dem Team danken.')
L.phrase('når det gjelder', 'was … betrifft', 'Når det gjelder kostnadene, ligger vi under budsjett.', 'Was die Kosten betrifft, liegen wir unter dem Budget.')
L.examples([('I dag skal jeg snakke om hvordan vi kan redusere sykefraværet.', 'Heute spreche ich darüber, wie wir den Krankenstand senken können.'),
            ('La oss nå se på resultatene.', 'Schauen wir uns jetzt die Ergebnisse an.'),
            ('Legg merke til at kurven flater ut etter 2022.', 'Beachten Sie, dass die Kurve nach 2022 abflacht.'),
            ('Hovedbudskapet mitt er at små endringer kan gi store resultater.', 'Meine Kernbotschaft ist, dass kleine Änderungen große Ergebnisse bringen können.'),
            ('Takk for et godt spørsmål.', 'Danke für die gute Frage.')])
L.reading('Presentasjonen', [('God morgen. I dag skal jeg snakke om resultatene fra pilotprosjektet med fire dagers arbeidsuke.', 'Guten Morgen. Heute spreche ich über die Ergebnisse des Pilotprojekts mit der Vier-Tage-Woche.'),
                             ('Presentasjonen består av tre deler: bakgrunn, resultater og anbefaling.', 'Die Präsentation besteht aus drei Teilen: Hintergrund, Ergebnisse und Empfehlung.'),
                             ('Som dere ser av grafen, falt sykefraværet fra 6 til 4 prosent, mens produktiviteten var stabil.', 'Wie Sie an der Grafik sehen, sank der Krankenstand von 6 auf 4 Prozent, während die Produktivität stabil blieb.'),
                             ('Dette leder meg over til anbefalingen: Vi foreslår å forlenge prosjektet med ett år.', 'Das führt mich zur Empfehlung: Wir schlagen vor, das Projekt um ein Jahr zu verlängern.'),
                             ('Avslutningsvis vil jeg takke alle som deltok. Takk for oppmerksomheten – har dere spørsmål?', 'Abschließend möchte ich allen danken, die teilgenommen haben. Danke für Ihre Aufmerksamkeit – haben Sie Fragen?')],
          [('Worum geht es in der Präsentation?', ['Um eine Vier-Tage-Woche', 'Um ein neues Produkt', 'Um Kündigungen'], 'Um eine Vier-Tage-Woche'),
           ('Was passierte mit dem Krankenstand?', ['Er sank von 6 auf 4 Prozent.', 'Er stieg.', 'Er blieb gleich.'], 'Er sank von 6 auf 4 Prozent.'),
           ('Was wird empfohlen?', ['Das Projekt um ein Jahr zu verlängern', 'Das Projekt zu beenden', 'Mehr Leute einzustellen'], 'Das Projekt um ein Jahr zu verlängern')])
L.cw('Presentasjonen ___ av tre deler.', 'Die Präsentation besteht aus drei Teilen.', ['består', 'bestod', 'står'], 'består', 'B2-presentasjon')
L.prep('Som dere ser ___ grafen, har salget økt.', 'Wie Sie an der Grafik sehen, ist der Umsatz gestiegen.', ['av', 'på', 'i'], 'av', 'B2-presentasjon')
L.cw('Dette leder meg ___ til neste punkt.', 'Das führt mich zum nächsten Punkt.', ['over', 'opp', 'ut'], 'over', 'B2-presentasjon')
L.cw('___ vil jeg takke teamet.', 'Abschließend möchte ich dem Team danken.', ['Avslutningsvis', 'Avsluttende', 'Til avslutning av'], 'Avslutningsvis', 'B2-presentasjon')
L.cw('Takk for ___.', 'Danke für Ihre Aufmerksamkeit.', ['oppmerksomheten', 'oppmerksomhet', 'oppmerksom'], 'oppmerksomheten', 'B2-presentasjon')
L.cw('Når det ___ kostnadene, ligger vi under budsjett.', 'Was die Kosten betrifft, liegen wir unter dem Budget.', ['gjelder', 'gjaldt', 'gjeld'], 'gjelder', 'B2-presentasjon')
L.pick('Welcher Satz gehört in die Einleitung?', ['Presentasjonen består av tre deler.', 'Takk for oppmerksomheten.', 'Avslutningsvis …'], 'Presentasjonen består av tre deler.', prompt='Aufbau', rule='B2-presentasjon')
L.pick('Jemand stellt eine Frage, die du nicht beantworten kannst. Was sagst du?', ['Det vet jeg ikke sikkert, men jeg kan sjekke og komme tilbake til deg.', 'Det er et dumt spørsmål.', 'Neste spørsmål.'], 'Det vet jeg ikke sikkert, men jeg kan sjekke og komme tilbake til deg.', prompt='Reaktion', rule='B2-presentasjon')
L.fix('Som dere ser på grafen, går salget opp.', 'Som dere ser av grafen, går salget opp.', 'preposition', 'se av.', 'B2-presentasjon')
L.fix('Presentasjonen består fra tre deler.', 'Presentasjonen består av tre deler.', 'preposition', 'bestå av.', 'B2-presentasjon')
L.fix('Takk for din oppmerksomhet alle sammen.', 'Takk for oppmerksomheten, alle sammen.', 'style', 'Feste Formel.', 'B2-presentasjon')
L.tno('Schauen wir uns jetzt die Ergebnisse an.', ['La oss nå se på resultatene.', 'La oss se på resultatene nå.'], 'B2-presentasjon')
L.tno('Lassen Sie mich das an einem Beispiel veranschaulichen.', ['La meg illustrere det med et eksempel.'], 'B2-presentasjon')
L.tno('Auf der nächsten Folie sehen Sie die Zahlen.', ['På neste lysbilde ser dere tallene.', 'På neste lysbilde ser du tallene.'], 'B2-presentasjon')
L.tde('Hovedbudskapet mitt er at små endringer kan gi store resultater.', ['Meine Kernbotschaft ist, dass kleine Änderungen große Ergebnisse bringen können.'], 'B2-presentasjon')
L.word_in('Folie (Präsentation)', 'lysbilde', None, 'B2-presentasjon')
L.word_in('abschließend', 'avslutningsvis', None, 'B2-presentasjon')
L.word_in('Kernbotschaft', 'hovedbudskap', None, 'B2-presentasjon')
L.listen('Wie viele Teile hat die Präsentation?', 'Presentasjonen består av tre deler: bakgrunn, resultater og anbefaling.', ['Drei', 'Zwei', 'Vier'], 'Drei')
L.listen('Was blieb stabil?', 'Sykefraværet falt, mens produktiviteten var stabil.', ['Die Produktivität', 'Der Krankenstand', 'Die Löhne'], 'Die Produktivität')
L.dict('Som dere ser av grafen, har salget økt jevnt.', 'Wie Sie an der Grafik sehen, ist der Umsatz gleichmäßig gestiegen.')
L.dict('Dette leder meg over til mitt neste poeng.', 'Das führt mich zu meinem nächsten Punkt.')
L.speak('I dag skal jeg snakke om tre ting. Først …, deretter …, og til slutt …', 'Heute spreche ich über drei Dinge. Zuerst …, dann … und zum Schluss …')
L.open('Schreibe das Manuskript für eine kurze Präsentation (100–120 Wörter) über ein Thema aus deinem Beruf oder Alltag. Verwende Einleitung, Gliederung, mindestens zwei Übergänge, einen Verweis auf eine Grafik und einen Schluss.',
       ['I dag skal jeg snakke om', 'består av', 'som dere ser av', 'dette leder meg over til', 'avslutningsvis'],
       'God morgen, alle sammen. I dag skal jeg snakke om hjemmekontor i vår avdeling. Presentasjonen består av tre deler: dagens situasjon, erfaringer og et forslag. Først litt om situasjonen: I dag jobber 60 prosent av oss hjemme minst én dag i uka. Som dere ser av grafen, har andelen økt hvert år siden 2020. La oss nå se på erfaringene. De fleste sier at de jobber mer konsentrert hjemme, men mange savner kollegene. Dette leder meg over til forslaget mitt: faste kontordager tirsdag og torsdag, slik at alle møtes. Avslutningsvis vil jeg si at fleksibilitet og fellesskap ikke trenger å være motsetninger. Takk for oppmerksomheten. Har dere spørsmål?',
       ['Klare Gliederung.', 'Übergänge.', 'Grafikverweis und Schluss.'])
L.save()

# ---------------- L03 Feedback ----------------
L = Lesson('B2-M25-L03', 'Tilbakemeldinger: Feedback geben und annehmen',
           ['Am Arbeitsplatz konstruktives Feedback geben', 'Feedback annehmen und darauf reagieren', 'Höfliche, direkte Bitten im norwegischen Arbeitsstil formulieren'], 'B2-M25-L02')
L.rule('B2-tilbakemelding', 'Feedback und höfliche Direktheit',
       ['Feedback geben: Jeg setter stor pris på … (Ich schätze sehr …) – Det du gjør veldig bra, er … – En ting du kan jobbe videre med, er … – Neste gang kunne du kanskje …',
        'Konkret statt allgemein: nicht «Rapporten var dårlig», sondern «Rapporten manglet en oppsummering, så det var vanskelig å se hovedpoengene.»',
        'Feedback annehmen: Takk for tilbakemeldingen. – Det er nyttig å høre. – Kan du gi et eksempel? – Det skal jeg ta med meg. (Das nehme ich mit.)',
        'Höfliche Bitten (norwegischer Stil: direkt, aber freundlich): Har du mulighet til å …? – Kunne du sett på dette innen fredag? – Det hadde vært fint om … – Gi gjerne beskjed hvis … (Sag gern Bescheid, wenn …)',
        'Arbeitskultur: Man duzt alle, auch die Chefin. Zu viel Förmlichkeit («De», «Høyaktelsesfullt») wirkt altmodisch; sehr direktes Kommandieren wirkt aber unhöflich.'],
       table=(['Funktion', 'Ausdruck'], [['loben', 'Jeg setter stor pris på …'], ['Verbesserung', 'En ting du kan jobbe videre med, er …'], ['vorschlagen', 'Neste gang kunne du kanskje …'], ['bitten', 'Har du mulighet til å …?'], ['annehmen', 'Takk, det skal jeg ta med meg.']]),
       ex=[('Jeg setter stor pris på at du alltid stiller opp.', 'Ich schätze es sehr, dass du immer einspringst.'),
           ('En ting du kan jobbe videre med, er å holde presentasjonene kortere.', 'Etwas, woran du noch arbeiten kannst, ist, die Präsentationen kürzer zu halten.'),
           ('Har du mulighet til å se på dette før lunsj?', 'Hast du die Möglichkeit, dir das vor dem Mittagessen anzusehen?')],
       mistakes=[('Jeg setter pris for hjelpen.', 'Jeg setter pris på hjelpen.', 'sette pris på.'), ('Gjør dette nå!', 'Har du mulighet til å gjøre dette nå?', 'Zu direkt.')])
L.noun('tilbakemelding', 'm', 'Rückmeldung, Feedback', 'tilbakemeldingen', 'tilbakemeldinger', 'tilbakemeldingene', 'Takk for tilbakemeldingen!', 'Danke für das Feedback!', defSgAlt='tilbakemeldinga')
L.noun('medarbeidersamtale', 'm', 'Mitarbeitergespräch', 'medarbeidersamtalen', 'medarbeidersamtaler', 'medarbeidersamtalene', 'Vi har medarbeidersamtale en gang i året.', 'Wir haben einmal im Jahr ein Mitarbeitergespräch.')
L.noun('forbedring', 'm', 'Verbesserung', 'forbedringen', 'forbedringer', 'forbedringene', 'Det er rom for forbedring.', 'Es gibt Raum für Verbesserungen.', defSgAlt='forbedringa')
L.noun('styrke', 'm', 'Stärke', 'styrken', 'styrker', 'styrkene', 'Hva er dine styrker?', 'Was sind deine Stärken?')
L.noun('beskjed', 'm', 'Bescheid, Nachricht', 'beskjeden', 'beskjeder', 'beskjedene', 'Gi beskjed hvis du blir syk.', 'Sag Bescheid, wenn du krank wirst.')
L.adj('nyttig', 'nützlich', 'nyttig', 'nyttige', 'Det var nyttig å høre.', 'Das war nützlich zu hören.')
L.adj('konstruktiv', 'konstruktiv', 'konstruktivt', 'konstruktive', 'Kritikken var konstruktiv.', 'Die Kritik war konstruktiv.')
L.phrase('sette pris på', 'schätzen', 'Jeg setter pris på hjelpen din.', 'Ich schätze deine Hilfe.')
L.phrase('stille opp', 'einspringen, zur Stelle sein', 'Hun stiller alltid opp for kollegene.', 'Sie ist immer für die Kollegen da.')
L.phrase('ta med seg', 'mitnehmen (auch: beherzigen)', 'Det skal jeg ta med meg til neste gang.', 'Das nehme ich mir für das nächste Mal mit.')
L.verb('rose', 'loben', 'roser', 'roste', 'har rost', 'Sjefen roste hele teamet.', 'Die Chefin lobte das ganze Team.')
L.examples([('Det du gjør veldig bra, er å forklare kompliserte ting enkelt.', 'Was du sehr gut machst, ist, komplizierte Dinge einfach zu erklären.'),
            ('Rapporten manglet en oppsummering, så det var vanskelig å se hovedpoengene.', 'Dem Bericht fehlte eine Zusammenfassung, sodass es schwer war, die Hauptpunkte zu sehen.'),
            ('Kan du gi et eksempel?', 'Kannst du ein Beispiel geben?'),
            ('Det hadde vært fint om du sendte agendaen dagen før.', 'Es wäre schön, wenn du die Agenda am Vortag schicken würdest.'),
            ('Gi gjerne beskjed hvis du trenger hjelp.', 'Sag gern Bescheid, wenn du Hilfe brauchst.')])
L.dialog('Medarbeidersamtalen', 'Eine Teamleiterin gibt einer neuen Kollegin Feedback.', ('Leder', 'Ansatt'), [
    ('A', 'Først vil jeg si at jeg setter stor pris på innsatsen din. Kundene er veldig fornøyde med deg.', 'Zuerst möchte ich sagen, dass ich deinen Einsatz sehr schätze. Die Kunden sind sehr zufrieden mit dir.'),
    ('B', 'Takk, det er godt å høre!', 'Danke, das ist schön zu hören!'),
    ('A', 'En ting du kan jobbe videre med, er å si fra tidligere når du har for mye å gjøre.', 'Etwas, woran du noch arbeiten kannst, ist, früher Bescheid zu sagen, wenn du zu viel zu tun hast.'),
    ('B', 'Kan du gi et eksempel?', 'Kannst du ein Beispiel geben?'),
    ('A', 'Forrige uke ble rapporten to dager forsinket, og vi fikk vite det samme dag som fristen.', 'Letzte Woche kam der Bericht zwei Tage zu spät, und wir haben es erst am Tag der Frist erfahren.'),
    ('B', 'Det stemmer. Det skal jeg ta med meg. Neste gang gir jeg beskjed med en gang.', 'Das stimmt. Das nehme ich mir zu Herzen. Nächstes Mal sage ich sofort Bescheid.')])
L.prep('Jeg setter stor pris ___ innsatsen din.', 'Ich schätze deinen Einsatz sehr.', ['på', 'for', 'til'], 'på', 'B2-tilbakemelding')
L.cw('Har du ___ til å se på dette før lunsj?', 'Hast du die Möglichkeit, dir das vor dem Mittagessen anzusehen?', ['mulighet', 'mulig', 'muligens'], 'mulighet', 'B2-tilbakemelding')
L.cw('Takk for ___!', 'Danke für das Feedback!', ['tilbakemeldingen', 'tilbakemelding', 'tilbakemeldt'], 'tilbakemeldingen', 'B2-tilbakemelding')
L.cw('Det skal jeg ta med ___.', 'Das nehme ich mir zu Herzen.', ['meg', 'seg', 'deg'], 'meg', 'B2-tilbakemelding')
L.cw('Det er rom for ___.', 'Es gibt Raum für Verbesserungen.', ['forbedring', 'forbedre', 'forbedret'], 'forbedring', 'B2-tilbakemelding')
L.cw('Gi gjerne ___ hvis du trenger hjelp.', 'Sag gern Bescheid, wenn du Hilfe brauchst.', ['beskjed', 'besked', 'melding om'], 'beskjed', 'B2-tilbakemelding')
L.pick('Welches Feedback ist am konstruktivsten?', ['Rapporten manglet en oppsummering, så hovedpoengene ble uklare.', 'Rapporten var dårlig.', 'Du skriver aldri bra.'], 'Rapporten manglet en oppsummering, så hovedpoengene ble uklare.', prompt='Feedback', rule='B2-tilbakemelding')
L.pick('Welche Bitte passt am besten zum norwegischen Arbeitsstil?', ['Har du mulighet til å sende meg tallene i dag?', 'Send meg tallene!', 'Høyaktelsesfullt ber jeg Dem sende tallene.'], 'Har du mulighet til å sende meg tallene i dag?', prompt='Stil', rule='B2-tilbakemelding')
L.fix('Jeg setter pris for at du hjalp meg.', 'Jeg setter pris på at du hjalp meg.', 'preposition', 'sette pris på.', 'B2-tilbakemelding')
L.fix('Presentasjonen din var dårlig.', 'Presentasjonen din var litt lang; neste gang kunne du kanskje kutte noen lysbilder.', 'style', 'Konkret und konstruktiv.', 'B2-tilbakemelding')
L.fix('Takk for tilbakemelding, det var nyttig å hør.', 'Takk for tilbakemeldingen, det var nyttig å høre.', 'form', 'tilbakemeldingen; å høre.', 'B2-tilbakemelding')
L.tno('Sag Bescheid, wenn du krank wirst.', ['Gi beskjed hvis du blir syk.', 'Si fra hvis du blir syk.'], 'B2-tilbakemelding')
L.tno('Die Chefin lobte das ganze Team.', ['Sjefen roste hele teamet.', 'Sjefen roste hele gruppen.'], 'B2-tilbakemelding')
L.tno('Kannst du ein Beispiel geben?', ['Kan du gi et eksempel?'], 'B2-tilbakemelding')
L.tde('Det hadde vært fint om du sendte agendaen dagen før.', ['Es wäre schön, wenn du die Agenda am Vortag schicken würdest.', 'Es wäre schön, wenn du die Tagesordnung am Tag davor schicken würdest.'], 'B2-tilbakemelding')
L.word_in('Feedback, Rückmeldung', 'tilbakemelding', None, 'B2-tilbakemelding')
L.word_in('loben', 'rose', None, 'B2-tilbakemelding')
L.word_in('Mitarbeitergespräch', 'medarbeidersamtale', None, 'B2-tilbakemelding')
L.cont('En ting du kan jobbe videre med, er å møte presis.', 'Etwas, woran du noch arbeiten kannst, ist, pünktlich zu kommen.', ['Takk, det skal jeg ta med meg.', 'Det er ikke mitt problem.', 'Du er alltid sen selv!'], 'Takk, det skal jeg ta med meg.', rule='B2-tilbakemelding')
L.listen('Womit sind die Kunden zufrieden?', 'Kundene er veldig fornøyde med deg.', ['Mit der neuen Kollegin', 'Mit dem Preis', 'Mit der Lieferzeit'], 'Mit der neuen Kollegin')
L.listen('Wie viel zu spät war der Bericht?', 'Forrige uke ble rapporten to dager forsinket.', ['Zwei Tage', 'Zwei Wochen', 'Zwei Stunden'], 'Zwei Tage')
L.dict('Jeg setter stor pris på at du alltid stiller opp.', 'Ich schätze es sehr, dass du immer einspringst.')
L.dict('Har du mulighet til å se på dette før lunsj?', 'Hast du die Möglichkeit, dir das vor dem Mittagessen anzusehen?')
L.message('Ein Kollege hat dir seinen Projektbericht zur Durchsicht geschickt. Der Inhalt ist gut, aber es fehlt eine Zusammenfassung und er ist zu lang. Schreibe ihm eine freundliche, konstruktive Rückmeldung (60–80 Wörter).',
          ['jeg setter pris på', 'det du gjør bra', 'en ting du kan jobbe videre med', 'kanskje', 'gi beskjed'],
          'Hei Anders! Takk for at jeg fikk lese rapporten. Jeg setter stor pris på hvor grundig du har vært, og det du gjør veldig bra, er analysen av kundetallene. En ting du kan jobbe videre med, er lengden: Rapporten er på 25 sider, og ledelsen leser sjelden så mye. Kanskje du kunne lagt til en kort oppsummering på første side? Gi gjerne beskjed hvis du vil at vi ser på det sammen. Hilsen Nina',
          ['Lob zuerst.', 'Konkrete Verbesserung.', 'Freundlicher Ton.'], minWords=55)
L.speak('Takk for tilbakemeldingen. Det skal jeg ta med meg.', 'Danke für das Feedback. Das nehme ich mir zu Herzen.')
L.save()
