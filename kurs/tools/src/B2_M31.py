import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Umschreiben und Selbstkorrektur ----------------
L = Lesson('B2-M31-L01', 'Hva heter det igjen?: Umschreiben und sich korrigieren',
           ['Fehlende Wörter flüssig umschreiben', 'Sich selbst im Gespräch korrigieren und präzisieren', 'Zeit gewinnen, ohne ins Deutsche zu wechseln'], 'B2-M30-L03')
L.rule('B2-omskrivning', 'Umschreiben, korrigieren, präzisieren',
       ['Wortsuche: Hva heter det igjen? – Jeg kommer ikke på ordet. (Mir fällt das Wort nicht ein.) – Det ligger på tunga. (Es liegt mir auf der Zunge.)',
        'Umschreiben: en sånn ting man bruker til å … (so ein Ding, mit dem man …) – et sted der man … – en person som … – Det er litt som …, bare … – Det motsatte av …',
        'Selbstkorrektur: eller, jeg mener … – nei vent, … – unnskyld, jeg mente … – altså … (also, genauer gesagt)',
        'Präzisieren: det vil si (das heißt) – med andre ord (mit anderen Worten) – eller rettere sagt (oder besser gesagt) – for å si det enkelt …',
        'Nachfragen beim Gegenüber: Skjønner du hva jeg mener? – Du vet, den der … (Du weißt schon, der/die/das …)'],
       table=(['Situation', 'Ausdruck'], [['Wort fehlt', 'Hva heter det igjen?'], ['umschreiben', 'en sånn ting man bruker til å …'], ['korrigieren', 'eller, jeg mener …'], ['präzisieren', 'eller rettere sagt …'], ['erklären', 'det vil si …'], ['absichern', 'Skjønner du hva jeg mener?']]),
       ex=[('Jeg trenger en sånn ting man bruker til å åpne flasker med – en flaskeåpner!', 'Ich brauche so ein Ding, mit dem man Flaschen öffnet – einen Flaschenöffner!'),
           ('Vi møtes på tirsdag, eller, jeg mener onsdag.', 'Wir treffen uns am Dienstag, oder, ich meine Mittwoch.'),
           ('Hun er sjef, eller rettere sagt avdelingsleder.', 'Sie ist Chefin, oder besser gesagt Abteilungsleiterin.')],
       mistakes=[('Jeg kommer ikke på ordet ... Wie heißt das?', 'Jeg kommer ikke på ordet. Det er en sånn ting som …', 'Nicht ins Deutsche wechseln.'), ('en sånn ting man bruker for å åpne med', 'en sånn ting man bruker til å åpne med', 'bruke til å.')])
L.phrase('komme på', 'einfallen', 'Jeg kommer ikke på navnet hennes.', 'Mir fällt ihr Name nicht ein.')
L.phrase('det vil si', 'das heißt', 'Vi drar i morgen, det vil si fredag.', 'Wir fahren morgen, das heißt Freitag.')
L.phrase('eller rettere sagt', 'oder besser gesagt', 'Han er lærer, eller rettere sagt rektor.', 'Er ist Lehrer, oder besser gesagt Schulleiter.')
L.phrase('med andre ord', 'mit anderen Worten', 'Med andre ord: Vi må spare.', 'Mit anderen Worten: Wir müssen sparen.')
L.phrase('ligge på tunga', 'auf der Zunge liegen', 'Ordet ligger på tunga!', 'Das Wort liegt mir auf der Zunge!')
L.noun('stikkord', 'n', 'Stichwort', 'stikkordet', 'stikkord', 'stikkordene', 'Skriv ned noen stikkord før du snakker.', 'Schreib dir ein paar Stichwörter auf, bevor du sprichst.')
L.noun('omskrivning', 'm', 'Umschreibung', 'omskrivningen', 'omskrivninger', 'omskrivningene', 'Bruk en omskrivning når du mangler et ord.', 'Benutze eine Umschreibung, wenn dir ein Wort fehlt.')
L.verb('omformulere', 'umformulieren', 'omformulerer', 'omformulerte', 'har omformulert', 'Kan du omformulere spørsmålet?', 'Kannst du die Frage umformulieren?')
L.verb('presisere', 'präzisieren', 'presiserer', 'presiserte', 'har presisert', 'La meg presisere: Jeg mente ikke deg.', 'Lass mich präzisieren: Ich meinte nicht dich.')
L.word('altså', 'also, genauer gesagt', 'adv', 'Det var i 2019, altså før pandemien.', 'Das war 2019, also vor der Pandemie.')
L.examples([('Det er et sted der man kan låne bøker – et bibliotek.', 'Das ist ein Ort, an dem man Bücher leihen kann – eine Bibliothek.'),
            ('Det er litt som en sykkel, bare med motor.', 'Das ist ein bisschen wie ein Fahrrad, nur mit Motor.'),
            ('Hva heter det igjen, den tingen på taket som tar imot TV-signaler?', 'Wie heißt das noch mal, das Ding auf dem Dach, das Fernsehsignale empfängt?'),
            ('Nei vent, det var ikke i går, det var i forgårs.', 'Nein, warte, das war nicht gestern, das war vorgestern.'),
            ('Skjønner du hva jeg mener?', 'Verstehst du, was ich meine?')])
L.dialog('På jernvarehandelen', 'Ein Kunde sucht im Baumarkt etwas, kennt aber das Wort nicht.', ('Kunde', 'Ansatt'), [
    ('A', 'Hei, jeg trenger en … hva heter det igjen … en sånn ting man bruker til å henge bilder på veggen med.', 'Hallo, ich brauche ein … wie heißt das noch mal … so ein Ding, mit dem man Bilder an der Wand aufhängt.'),
    ('B', 'En spiker? Eller en krok?', 'Einen Nagel? Oder einen Haken?'),
    ('A', 'Ja, en krok, men ikke en vanlig en. Den skal klebes, altså uten å bore.', 'Ja, einen Haken, aber keinen normalen. Er soll geklebt werden, also ohne zu bohren.'),
    ('B', 'Å, du mener selvklebende kroker. De står i hylle fire.', 'Ach, Sie meinen selbstklebende Haken. Die stehen in Regal vier.'),
    ('A', 'Akkurat! Og så trenger jeg … nei vent, det har jeg hjemme. Takk!', 'Genau! Und dann brauche ich … nein, warte, das habe ich zu Hause. Danke!')])
L.cw('Jeg kommer ikke ___ ordet.', 'Mir fällt das Wort nicht ein.', ['på', 'til', 'om'], 'på', 'B2-omskrivning')
L.cw('Det er en sånn ting man bruker ___ å åpne flasker.', 'Das ist so ein Ding, mit dem man Flaschen öffnet.', ['til', 'for', 'på'], 'til', 'B2-omskrivning')
L.cw('Hun er sjef, eller ___ sagt avdelingsleder.', 'Sie ist Chefin, oder besser gesagt Abteilungsleiterin.', ['rettere', 'riktig', 'bedre'], 'rettere', 'B2-omskrivning')
L.cw('Vi drar i morgen, det vil ___ fredag.', 'Wir fahren morgen, das heißt Freitag.', ['si', 'sie', 'sier'], 'si', 'B2-omskrivning')
L.cw('Ordet ligger på ___!', 'Das Wort liegt mir auf der Zunge!', ['tunga', 'munnen', 'leppene'], 'tunga', 'B2-omskrivning')
L.cw('Det er litt ___ en sykkel, bare med motor.', 'Das ist ein bisschen wie ein Fahrrad, nur mit Motor.', ['som', 'enn', 'lik'], 'som', 'B2-omskrivning')
L.pick('Dir fehlt das Wort «Kühlschrank». Was sagst du?', ['Det er en sånn ting på kjøkkenet der man holder maten kald.', 'Jeg vet ikke.', 'Kühlschrank!'], 'Det er en sånn ting på kjøkkenet der man holder maten kald.', prompt='Umschreiben', rule='B2-omskrivning')
L.pick('Wie korrigierst du dich selbst?', ['Vi møtes klokka fem, eller, jeg mener seks.', 'Vi møtes klokka fem. Feil.', 'Glem det.'], 'Vi møtes klokka fem, eller, jeg mener seks.', prompt='Selbstkorrektur', rule='B2-omskrivning')
L.fix('Det er en ting man bruker for å skru med.', 'Det er en ting man bruker til å skru med.', 'preposition', 'bruke til å.', 'B2-omskrivning')
L.fix('Jeg kommer ikke til ordet.', 'Jeg kommer ikke på ordet.', 'preposition', 'komme på.', 'B2-omskrivning')
L.fix('Han er lærer, eller riktigere sagt rektor.', 'Han er lærer, eller rettere sagt rektor.', 'word', 'eller rettere sagt.', 'B2-omskrivning')
L.tno('Mir fällt ihr Name nicht ein.', ['Jeg kommer ikke på navnet hennes.'], 'B2-omskrivning')
L.tno('Verstehst du, was ich meine?', ['Skjønner du hva jeg mener?', 'Forstår du hva jeg mener?'], 'B2-omskrivning')
L.tno('Mit anderen Worten: Wir müssen sparen.', ['Med andre ord: Vi må spare.', 'Med andre ord må vi spare.'], 'B2-omskrivning')
L.tde('Det er et sted der man kan låne bøker.', ['Das ist ein Ort, an dem man Bücher leihen kann.', 'Es ist ein Ort, wo man Bücher leihen kann.'], 'B2-omskrivning')
L.word_in('Umschreibung', 'omskrivning', None, 'B2-omskrivning')
L.word_in('umformulieren', 'omformulere', None, 'B2-omskrivning')
L.word_in('also, genauer gesagt', 'altså', None, 'B2-omskrivning')
L.cont('Hva er det du leter etter?', 'Was suchst du?', ['En sånn ting man bruker til å lage hull i papir med … en hullmaskin!', 'Ich weiß nicht.', 'Ingenting, ha det.'], 'En sånn ting man bruker til å lage hull i papir med … en hullmaskin!', rule='B2-omskrivning')
L.listen('Was sucht der Kunde?', 'En sånn ting man bruker til å henge bilder på veggen med.', ['Etwas zum Aufhängen von Bildern', 'Farbe', 'Einen Bilderrahmen'], 'Etwas zum Aufhängen von Bildern')
L.listen('Wo stehen die Haken?', 'De står i hylle fire.', ['In Regal vier', 'An der Kasse', 'Im Lager'], 'In Regal vier')
L.dict('Jeg kommer ikke på ordet, men det er en sånn ting man bruker til å åpne flasker.', 'Mir fällt das Wort nicht ein, aber es ist so ein Ding, mit dem man Flaschen öffnet.')
L.dict('Vi møtes på tirsdag, eller, jeg mener onsdag.', 'Wir treffen uns am Dienstag, oder, ich meine Mittwoch.')
L.open('Umschreibe fünf Dinge, ohne ihr Wort zu nennen (je ein Satz), z. B. einen Regenschirm, eine Apotheke, einen Zahnarzt, einen Toaster, eine Fähre.',
       ['en sånn ting man bruker til å', 'et sted der man', 'en person som', 'det er litt som … bare'],
       '1. Det er en sånn ting man bruker til å holde seg tørr når det regner. 2. Det er et sted der man kjøper medisiner. 3. Det er en person som tar seg av tennene dine. 4. Det er en sånn ting på kjøkkenet man bruker til å gjøre brødet sprøtt. 5. Det er litt som en buss, bare at den går på vannet og kan ta med biler.',
       ['Verständliche Umschreibungen.', 'Verschiedene Muster.'])
L.speak('Hva heter det igjen? Det er en sånn ting man bruker til å åpne flasker.', 'Wie heißt das noch mal? Das ist so ein Ding, mit dem man Flaschen öffnet.')
L.save()

# ---------------- L02 Rückmeldesignale ----------------
L = Lesson('B2-M31-L02', 'Å ja? Sier du det?: Aktiv zuhören',
           ['Im Gespräch mit kurzen Signalen Interesse zeigen', 'Überraschung, Mitgefühl und Zustimmung spontan ausdrücken', 'Den Gesprächspartner zum Weitererzählen bringen'], 'B2-M31-L01')
L.rule('B2-responssignaler', 'Rückmeldesignale im Gespräch',
       ['Norweger zeigen Zuhören oft mit kurzen Signalen. Wer schweigt, wirkt desinteressiert.',
        'Ich höre zu: Mm. – Ja. – Ja vel. – Akkurat. – Nettopp.',
        'Überraschung: Å ja? – Sier du det? (Ach was?) – Seriøst? – Nei, er det sant? – Det hadde jeg ikke trodd.',
        'Mitgefühl: Å nei! – Så kjipt! (Wie blöd!) – Uff da. – Det var leit å høre. (Das tut mir leid zu hören.)',
        'Freude: Så bra! – Så gøy! – Gratulerer! – Det var på tide! (Wurde auch Zeit!)',
        'Zum Weitererzählen: Og hva skjedde så? – Hva sa hun da? – Fortell! – Og?',
        'Typisch norwegisch: das eingeatmete «ja» (ein kurzes Einatmen mit «ja») bedeutet einfach Zustimmung.'],
       table=(['Funktion', 'Signal'], [['zuhören', 'Mm. / Ja vel. / Akkurat.'], ['Überraschung', 'Sier du det? / Seriøst?'], ['Mitgefühl', 'Så kjipt! / Det var leit å høre.'], ['Freude', 'Så bra! / Så gøy!'], ['weiter', 'Og hva skjedde så?']]),
       ex=[('– Jeg har fått ny jobb! – Nei, sier du det? Gratulerer!', '– Ich habe einen neuen Job! – Ach was? Glückwunsch!'),
           ('– Bilen min ble stjålet. – Å nei, så kjipt!', '– Mein Auto wurde gestohlen. – Oh nein, wie blöd!'),
           ('– Og da sa sjefen at … – Ja? Og hva skjedde så?', '– Und dann sagte der Chef, dass … – Ja? Und was passierte dann?')],
       mistakes=[('– Moren min er syk. – Så gøy!', '– Moren min er syk. – Det var leit å høre.', 'Passendes Signal wählen.'), ('Sier du dette?', 'Sier du det?', 'Feste Wendung.')])
L.phrase('sier du det', 'ach was, wirklich?', 'Sier du det? Det visste jeg ikke.', 'Ach was? Das wusste ich nicht.')
L.phrase('ja vel', 'aha, ach so', 'Ja vel, da forstår jeg.', 'Aha, dann verstehe ich.')
L.phrase('så kjipt', 'wie blöd, wie schade', 'Så kjipt at du ikke kan komme!', 'Wie schade, dass du nicht kommen kannst!')
L.phrase('det var leit å høre', 'das tut mir leid zu hören', 'Det var leit å høre at du har vært syk.', 'Es tut mir leid zu hören, dass du krank warst.')
L.phrase('det var på tide', 'wurde auch Zeit', 'Endelig ferie! Det var på tide.', 'Endlich Urlaub! Wurde auch Zeit.')
L.word('akkurat', 'genau', 'adv', 'Akkurat, det var det jeg mente.', 'Genau, das meinte ich.')
L.word('nettopp', 'eben, genau', 'adv', 'Nettopp! Du har helt rett.', 'Genau! Du hast völlig recht.')
L.word('uff', 'ach, oje', 'interj', 'Uff, for en dag!', 'Ach, was für ein Tag!')
L.adj('kjip', 'blöd, mies (umgangssprachlich)', 'kjipt', 'kjipe', 'Det var en kjip dag.', 'Das war ein mieser Tag.')
L.adj('leit', 'schade, traurig', 'leit', 'leie', 'Det er leit at du må dra.', 'Es ist schade, dass du gehen musst.')
L.verb('fortsette', 'fortsetzen', 'fortsetter', 'fortsatte', 'har fortsatt', 'Fortsett, jeg hører på!', 'Mach weiter, ich höre zu!')
L.examples([('Mm, akkurat. Og hva gjorde du da?', 'Mhm, genau. Und was hast du dann gemacht?'),
            ('Seriøst? Det hadde jeg ikke trodd om ham.', 'Echt? Das hätte ich nicht von ihm gedacht.'),
            ('Uff da, det høres slitsomt ut.', 'Oje, das klingt anstrengend.'),
            ('Så gøy at dere kommer!', 'Wie schön, dass ihr kommt!'),
            ('Fortell! Hva sa hun da?', 'Erzähl! Was hat sie dann gesagt?')])
L.dialog('Kaffepraten', 'Zwei Kolleginnen unterhalten sich in der Kaffeeküche.', ('Ingrid', 'Mette'), [
    ('A', 'Du, vet du hva? Jeg har fått leilighet i Bergen!', 'Du, weißt du was? Ich habe eine Wohnung in Bergen bekommen!'),
    ('B', 'Nei, sier du det? Så bra! Det var på tide, du har lett lenge.', 'Ach was? Wie toll! Wurde auch Zeit, du hast lange gesucht.'),
    ('A', 'Ja, men det er en hake. Den er i femte etasje uten heis.', 'Ja, aber es gibt einen Haken. Sie ist im fünften Stock ohne Aufzug.'),
    ('B', 'Uff da. Og hva sa samboeren din til det?', 'Oje. Und was hat dein Partner dazu gesagt?'),
    ('A', 'Han sa at det er gratis trening.', 'Er sagte, das sei kostenloses Training.'),
    ('B', 'Ha ha, akkurat! Det er jo en måte å se det på.', 'Haha, genau! So kann man es auch sehen.')])
L.cw('– Jeg har fått ny jobb! – Nei, ___ du det?', '– Ich habe einen neuen Job! – Ach was?', ['sier', 'si', 'sa'], 'sier', 'B2-responssignaler')
L.cw('– Bilen ble stjålet. – Å nei, så ___!', '– Das Auto wurde gestohlen. – Oh nein, wie blöd!', ['kjipt', 'kjip', 'gøy'], 'kjipt', 'B2-responssignaler')
L.cw('Det var ___ å høre at du har vært syk.', 'Es tut mir leid zu hören, dass du krank warst.', ['leit', 'lei', 'leie'], 'leit', 'B2-responssignaler')
L.cw('Endelig ferie! Det var på ___.', 'Endlich Urlaub! Wurde auch Zeit.', ['tide', 'tid', 'tiden'], 'tide', 'B2-responssignaler')
L.cw('Og hva skjedde ___?', 'Und was passierte dann?', ['så', 'da så', 'etter'], 'så', 'B2-responssignaler')
L.cw('___, du har helt rett.', 'Genau, du hast völlig recht.', ['Nettopp', 'Nett', 'Nettop'], 'Nettopp', 'B2-responssignaler')
L.pick('– Hunden min døde i går. Was antwortest du?', ['Å nei, det var leit å høre.', 'Så gøy!', 'Det var på tide.'], 'Å nei, det var leit å høre.', prompt='Reaktion', rule='B2-responssignaler')
L.pick('– Vi skal gifte oss! Was antwortest du?', ['Nei, sier du det? Gratulerer!', 'Uff da.', 'Så kjipt.'], 'Nei, sier du det? Gratulerer!', prompt='Reaktion', rule='B2-responssignaler')
L.pick('Du willst, dass jemand weitererzählt. Was sagst du?', ['Fortell! Hva skjedde så?', 'Ja vel. Ha det.', 'Nettopp.'], 'Fortell! Hva skjedde så?', prompt='Reaktion', rule='B2-responssignaler')
L.fix('– Jeg har fått barn! – Så kjipt!', '– Jeg har fått barn! – Så gøy! Gratulerer!', 'meaning', 'Passendes Signal: Freude.', 'B2-responssignaler')
L.fix('Sier du dette? Utrolig!', 'Sier du det? Utrolig!', 'word', 'Feste Wendung: Sier du det?', 'B2-responssignaler')
L.fix('Det var leie å høre.', 'Det var leit å høre.', 'form', 'Neutrum: leit.', 'B2-responssignaler')
L.tno('Wie schön, dass ihr kommt!', ['Så gøy at dere kommer!', 'Så hyggelig at dere kommer!'], 'B2-responssignaler')
L.tno('Erzähl! Was hat sie dann gesagt?', ['Fortell! Hva sa hun da?', 'Fortell! Hva sa hun så?'], 'B2-responssignaler')
L.tno('Oje, das klingt anstrengend.', ['Uff da, det høres slitsomt ut.', 'Uff, det høres slitsomt ut.'], 'B2-responssignaler')
L.tde('Seriøst? Det hadde jeg ikke trodd om ham.', ['Echt? Das hätte ich nicht von ihm gedacht.', 'Im Ernst? Das hätte ich ihm nicht zugetraut.'], 'B2-responssignaler')
L.word_in('genau', ['akkurat', 'nettopp'], None, 'B2-responssignaler')
L.word_in('fortsetzen', 'fortsette', None, 'B2-responssignaler')
L.word_in('blöd, mies', 'kjip', None, 'B2-responssignaler')
L.cont('Jeg falt av sykkelen i går og brakk armen.', 'Ich bin gestern vom Fahrrad gefallen und habe mir den Arm gebrochen.', ['Å nei, så kjipt! Hvordan skjedde det?', 'Så gøy!', 'Nettopp.'], 'Å nei, så kjipt! Hvordan skjedde det?', rule='B2-responssignaler')
L.listen('Was ist der Haken an der Wohnung?', 'Den er i femte etasje uten heis.', ['Fünfter Stock ohne Aufzug', 'Sie ist zu teuer', 'Sie ist zu klein'], 'Fünfter Stock ohne Aufzug')
L.listen('Was sagte der Partner?', 'Han sa at det er gratis trening.', ['Das sei kostenloses Training.', 'Das sei zu anstrengend.', 'Sie sollten umziehen.'], 'Das sei kostenloses Training.')
L.dict('Nei, sier du det? Så bra!', 'Ach was? Wie toll!')
L.dict('Det var leit å høre at du har vært syk.', 'Es tut mir leid zu hören, dass du krank warst.')
L.dbuild('Schreibe ein Gespräch (8–10 Repliken), in dem eine Person von einem Erlebnis erzählt (z. B. einer verpassten Fähre, einem Lottogewinn, einem Unfall) und die andere mit passenden Rückmeldesignalen reagiert und nachfragt.',
         ['sier du det', 'så kjipt / så gøy', 'og hva skjedde så', 'akkurat', 'uff da'],
         'A: Du vil ikke tro hva som skjedde i går. – B: Fortell! – A: Jeg skulle ta ferja til Stord, men jeg kom to minutter for sent. – B: Uff da, så kjipt! – A: Ja, og neste ferje gikk først om to timer. – B: Seriøst? Hva gjorde du da? – A: Jeg satte meg på kafeen og der møtte jeg en gammel venn fra videregående. – B: Nei, sier du det? Og hva skjedde så? – A: Vi pratet i to timer og har avtalt å gå på tur neste helg. – B: Så gøy! Da var det jo flaks at du kom for sent.',
         ['Passende Signale.', 'Nachfragen.', 'Natürlicher Ablauf.'])
L.speak('Nei, sier du det? Så gøy! Og hva skjedde så?', 'Ach was? Wie schön! Und was passierte dann?')
L.save()

# ---------------- L03 Ellipse ----------------
L = Lesson('B2-M31-L03', 'Kaffe? – Gjerne.: Verkürzte Sätze im Gespräch',
           ['Elliptische Sätze der gesprochenen Sprache verstehen', 'Selbst natürlich kurz antworten (Gjerne. – Ikke jeg heller. – Vet ikke.)', 'Unterscheiden, wann Verkürzungen passen und wann nicht'], 'B2-M31-L02')
L.rule('B2-ellipse', 'Ellipsen: was im Gespräch wegfällt',
       ['In spontaner Rede lässt man oft weg, was aus dem Kontext klar ist: Kaffe? (= Vil du ha kaffe?) – Gjerne. (= Ja, gjerne.) – Kommer du? – Kanskje.',
        'Subjekt «jeg» fällt oft weg: Vet ikke. – Skjønner. – Husker ikke. – Tror det. – Håper det.',
        'Hilfsverb am Fragesatzanfang fällt weg: Sett den nye filmen? (= Har du sett …?) – Vært i Tromsø? – Spist?',
        'Kurzantworten mit «det»: – Er du sulten? – Ja, det er jeg. – Kommer hun? – Nei, det gjør hun ikke. – Tror du det? – Ja, det tror jeg.',
        '«auch/auch nicht»: – Jeg er trøtt. – Jeg også. / Det er jeg også. – Jeg liker ikke fisk. – Ikke jeg heller. (Ich auch nicht.)',
        'In formellen Texten und E-Mails schreibt man vollständige Sätze!'],
       table=(['Vollständig', 'Elliptisch'], [['Vil du ha kaffe?', 'Kaffe?'], ['Jeg vet ikke.', 'Vet ikke.'], ['Har du sett filmen?', 'Sett filmen?'], ['Jeg liker det ikke heller.', 'Ikke jeg heller.'], ['Ja, jeg kommer.', 'Ja, det gjør jeg.']]),
       ex=[('– Te eller kaffe? – Kaffe, takk.', '– Tee oder Kaffee? – Kaffee, bitte.'),
           ('– Jeg orker ikke å jobbe i dag. – Ikke jeg heller.', '– Ich habe heute keine Lust zu arbeiten. – Ich auch nicht.'),
           ('– Kommer du på festen? – Ja, det gjør jeg.', '– Kommst du zur Party? – Ja, mache ich.')],
       mistakes=[('– Jeg liker ikke kaffe. – Jeg også.', '– Jeg liker ikke kaffe. – Ikke jeg heller.', 'Verneinung: ikke … heller.'), ('– Kommer du? – Ja, jeg gjør.', '– Kommer du? – Ja, det gjør jeg.', 'det gjør jeg.')])
L.phrase('ikke jeg heller', 'ich auch nicht', '– Jeg skjønner ingenting. – Ikke jeg heller.', '– Ich verstehe gar nichts. – Ich auch nicht.')
L.phrase('det gjør jeg', 'das tue ich, ja', '– Liker du jazz? – Ja, det gjør jeg.', '– Magst du Jazz? – Ja, tu ich.')
L.phrase('tror det', 'glaube schon', '– Kommer bussen snart? – Tror det.', '– Kommt der Bus bald? – Glaube schon.')
L.phrase('håper det', 'hoffentlich', '– Blir det fint vær? – Håper det.', '– Wird das Wetter schön? – Hoffentlich.')
L.phrase('vet ikke', 'weiß nicht', '– Hvor er nøklene? – Vet ikke.', '– Wo sind die Schlüssel? – Weiß nicht.')
L.word('heller', 'auch (nicht); lieber', 'adv', 'Jeg har ikke tid heller.', 'Ich habe auch keine Zeit.')
L.word('gjerne', 'gern', 'adv', '– Vil du ha mer? – Gjerne.', '– Möchtest du mehr? – Gern.')
L.noun('ellipse', 'm', 'Ellipse, Auslassung', 'ellipsen', 'ellipser', 'ellipsene', 'Ellipser er vanlige i muntlig språk.', 'Ellipsen sind in der gesprochenen Sprache häufig.')
L.adj('spontan', 'spontan', 'spontant', 'spontane', 'Spontan tale er ofte kort.', 'Spontane Rede ist oft kurz.')
L.adj('fullstendig', 'vollständig', 'fullstendig', 'fullstendige', 'Skriv fullstendige setninger i e-posten.', 'Schreibe in der E-Mail vollständige Sätze.')
L.verb('sløyfe', 'weglassen', 'sløyfer', 'sløyfet', 'har sløyfet', 'I muntlig språk sløyfer vi ofte subjektet.', 'In der gesprochenen Sprache lassen wir oft das Subjekt weg.')
L.examples([('– Sett den nye serien? – Ja, to episoder.', '– Die neue Serie gesehen? – Ja, zwei Folgen.'),
            ('– Spist? – Nei, ikke ennå.', '– Schon gegessen? – Nein, noch nicht.'),
            ('– Skal vi gå? – Klar.', '– Sollen wir gehen? – Fertig.'),
            ('– Er du sulten? – Ja, det er jeg.', '– Hast du Hunger? – Ja, hab ich.'),
            ('– Jeg har aldri vært i Tromsø. – Ikke jeg heller.', '– Ich war noch nie in Tromsø. – Ich auch nicht.')])
L.dialog('I gangen', 'Zwei Mitbewohner unterhalten sich morgens kurz im Flur.', ('Kim', 'Sara'), [
    ('A', 'Morn. Sovet godt?', 'Morgen. Gut geschlafen?'),
    ('B', 'Nei, ikke egentlig. Naboen hadde fest.', 'Nein, nicht wirklich. Der Nachbar hatte eine Party.'),
    ('A', 'Hørte det. Kaffe?', 'Hab ich gehört. Kaffee?'),
    ('B', 'Gjerne. Har du sett nøklene mine?', 'Gern. Hast du meine Schlüssel gesehen?'),
    ('A', 'Vet ikke. Sjekket jakka?', 'Weiß nicht. In der Jacke geschaut?'),
    ('B', 'Å, der var de. Takk! Kommer du hjem til middag?', 'Oh, da sind sie. Danke! Kommst du zum Abendessen nach Hause?'),
    ('A', 'Tror det. Ses!', 'Glaube schon. Bis dann!')])
L.cw('– Jeg liker ikke fisk. – Ikke jeg ___.', '– Ich mag keinen Fisch. – Ich auch nicht.', ['heller', 'også', 'enten'], 'heller', 'B2-ellipse')
L.cw('– Kommer du? – Ja, det ___ jeg.', '– Kommst du? – Ja, mache ich.', ['gjør', 'kommer', 'er'], 'gjør', 'B2-ellipse')
L.cw('– Er du sulten? – Ja, det ___ jeg.', '– Hast du Hunger? – Ja, hab ich.', ['er', 'gjør', 'har'], 'er', 'B2-ellipse')
L.cw('– Hvor er nøklene? – Vet ___.', '– Wo sind die Schlüssel? – Weiß nicht.', ['ikke', 'ingen', 'ikkje'], 'ikke', 'B2-ellipse')
L.cw('– Vil du ha mer? – ___.', '– Möchtest du mehr? – Gern.', ['Gjerne', 'Gjern', 'Gjerna'], 'Gjerne', 'B2-ellipse')
L.cw('– Har du vært i Paris? – Ja, det ___ jeg.', '– Warst du in Paris? – Ja, war ich.', ['har', 'er', 'gjør'], 'har', 'B2-ellipse')
L.pick('Was bedeutet «Sett filmen?»', ['Har du sett filmen?', 'Sett deg ned!', 'Filmen er satt.'], 'Har du sett filmen?', prompt='Ellipse', rule='B2-ellipse')
L.pick('– Jeg er trøtt. Was antwortest du, wenn du auch müde bist?', ['Jeg også.', 'Ikke jeg heller.', 'Jeg heller.'], 'Jeg også.', prompt='Kurzantwort', rule='B2-ellipse')
L.pick('Wo sind Ellipsen wie «Vet ikke.» NICHT angebracht?', ['In einer formellen E-Mail an eine Behörde', 'Im Gespräch mit Freunden', 'In einer SMS an die Schwester'], 'In einer formellen E-Mail an eine Behörde', prompt='Register', rule='B2-ellipse')
L.fix('– Jeg har ikke tid. – Jeg også.', '– Jeg har ikke tid. – Ikke jeg heller.', 'word', 'Verneinung: ikke … heller.', 'B2-ellipse')
L.fix('– Kommer du? – Ja, jeg gjør.', '– Kommer du? – Ja, det gjør jeg.', 'missing', 'det gjør jeg.', 'B2-ellipse')
L.fix('Hei Kari, vet ikke om jeg kan komme på møtet. (an die Chefin)', 'Hei Kari, jeg vet ikke om jeg kan komme på møtet.', 'style', 'Formell: vollständiger Satz.', 'B2-ellipse')
L.tno('Ich auch nicht.', ['Ikke jeg heller.', 'Jeg heller ikke.'], 'B2-ellipse')
L.tno('Glaube schon.', ['Tror det.', 'Jeg tror det.', 'Jeg tror det, ja.'], 'B2-ellipse')
L.tno('– Magst du Jazz? – Ja, tu ich.', ['– Liker du jazz? – Ja, det gjør jeg.', 'Liker du jazz? Ja, det gjør jeg.'], 'B2-ellipse')
L.tde('I muntlig språk sløyfer vi ofte subjektet.', ['In der gesprochenen Sprache lassen wir oft das Subjekt weg.'], 'B2-ellipse')
L.word_in('weglassen', 'sløyfe', None, 'B2-ellipse')
L.word_in('vollständig', 'fullstendig', None, 'B2-ellipse')
L.word_in('spontan', 'spontan', None, 'B2-ellipse')
L.cont('Kaffe?', 'Kaffee?', ['Gjerne, takk.', 'Jeg er en kaffe.', 'Kaffe er.'], 'Gjerne, takk.', rule='B2-ellipse')
L.listen('Warum hat Sara schlecht geschlafen?', 'Naboen hadde fest.', ['Der Nachbar hatte eine Party.', 'Sie war krank.', 'Es war zu warm.'], 'Der Nachbar hatte eine Party.')
L.listen('Wo waren die Schlüssel?', 'Å, der var de, i jakka.', ['In der Jacke', 'In der Küche', 'Im Auto'], 'In der Jacke')
L.dict('Jeg har aldri vært i Tromsø. Ikke jeg heller.', 'Ich war noch nie in Tromsø. Ich auch nicht.')
L.dict('Kommer du på festen? Ja, det gjør jeg.', 'Kommst du zur Party? Ja, mache ich.')
L.dbuild('Schreibe ein kurzes, natürliches Gespräch (8–10 Repliken) zwischen zwei Freunden, die sich nach der Arbeit treffen. Verwende mindestens fünf Ellipsen oder Kurzantworten.',
         ['Vet ikke.', 'Tror det.', 'Ikke jeg heller.', 'Ja, det gjør jeg.', 'Gjerne.'],
         'A: Hei! Lang dag? – B: Ja, altfor lang. Du? – A: Samme her. Øl? – B: Gjerne. Har du hørt fra Lars? – A: Nei. Kommer han i kveld? – B: Vet ikke. Tror det. – A: Jeg orker ikke å lage middag i dag. – B: Ikke jeg heller. Pizza? – A: Ja! Liker du fortsatt ananas på pizza? – B: Ja, det gjør jeg, dessverre for deg.',
         ['Mindestens fünf Ellipsen.', 'Natürlich.'])
L.speak('Ikke jeg heller. Kaffe? Gjerne.', 'Ich auch nicht. Kaffee? Gern.')
L.save()
