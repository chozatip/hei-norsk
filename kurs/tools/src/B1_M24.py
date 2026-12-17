import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 private Nachrichten ----------------
L = Lesson('B1-M24-L01', 'Gratulerer og kondolerer: private Nachrichten',
           ['Glückwünsche, Dank und Beileid passend formulieren', 'Informelle Anreden, Grüße und Abkürzungen kennen', 'Den Ton einer privaten Nachricht treffen'], 'B1-M23-L03')
L.rule('B1-hilsen', 'Private Nachrichten: Formeln',
       ['Glückwunsch: Gratulerer med dagen! (Geburtstag) – Gratulerer med nytt barn / med ny jobb / med bryllupet! – Hjertelig til lykke! (feierlich)',
        'Dank: Tusen takk for sist! (Danke für das letzte Treffen – sehr norwegisch!) – Takk for gaven / for hjelpen. – Det setter jeg stor pris på.',
        'Beileid: Jeg er så lei for det. – Mine dypeste kondolanser. – Jeg tenker på deg/dere. – Vi deler sorgen.',
        'Gute Besserung: God bedring! – Viel Glück: Lykke til! – Gute Reise: God tur! – Frohe Weihnachten: God jul!',
        'Gruß am Ende: Klem (Umarmung, vertraut), Hilsen (neutral), Mvh (formell), Ha det fint! – Abkürzungen: mvh, ift. (i forhold til), evt. (eventuelt), btw.',
        'Anrede: Hei! / Hei Kari! / Kjære Kari (herzlich, z. B. Beileid).'],
       table=(['Anlass', 'Formel'], [['Geburtstag', 'Gratulerer med dagen!'], ['Nach einem Treffen', 'Takk for sist!'], ['Krankheit', 'God bedring!'], ['Prüfung', 'Lykke til!'], ['Todesfall', 'Jeg er så lei for det. Jeg tenker på deg.'], ['Schluss vertraut', 'Klem fra …']]),
       ex=[('Gratulerer med 40-årsdagen! Håper du får en fin dag.', 'Herzlichen Glückwunsch zum 40.! Ich hoffe, du hast einen schönen Tag.'), ('Takk for sist! Det var så hyggelig å se dere.', 'Danke für den schönen Abend! Es war so nett, euch zu sehen.'), ('Kjære Ola, jeg er så lei for at faren din er død.', 'Lieber Ola, es tut mir so leid, dass dein Vater gestorben ist.')],
       mistakes=[('Gratulerer til bursdagen!', 'Gratulerer med bursdagen!', 'gratulere MED.'), ('God bedrning!', 'God bedring!', 'Schreibung.'), ('Jeg er lei deg.', 'Jeg er lei for det.', 'være lei for = bedauern; lei av = satt haben!')])
L.verb('gratulere', 'gratulieren', 'gratulerer', 'gratulerte', 'har gratulert', 'Vi gratulerer med bryllupet!', 'Wir gratulieren zur Hochzeit!')
L.verb('kondolere', 'kondolieren', 'kondolerer', 'kondolerte', 'har kondolert', 'Jeg vil kondolere.', 'Ich möchte mein Beileid aussprechen.')
L.phrase('takk for sist', 'danke für das letzte Mal', 'Hei, og takk for sist!', 'Hallo, und danke für das letzte Treffen!')
L.phrase('god bedring', 'gute Besserung', 'God bedring – håper du blir frisk snart!', 'Gute Besserung – ich hoffe, du wirst bald gesund!')
L.phrase('lykke til', 'viel Glück', 'Lykke til på eksamen!', 'Viel Glück bei der Prüfung!')
L.phrase('være lei for', 'bedauern, leidtun', 'Jeg er lei for at jeg glemte det.', 'Es tut mir leid, dass ich es vergessen habe.')
L.phrase('sette pris på', 'schätzen, zu schätzen wissen', 'Jeg setter stor pris på hjelpen.', 'Ich weiß die Hilfe sehr zu schätzen.')
L.noun('klem', 'm', 'Umarmung', 'klemmen', 'klemmer', 'klemmene', 'Stor klem fra oss alle!', 'Eine große Umarmung von uns allen!')
L.noun('sorg', 'm', 'Trauer', 'sorgen', 'sorger', 'sorgene', 'Vi deler sorgen med dere.', 'Wir teilen eure Trauer.')
L.noun('bryllup', 'n', 'Hochzeit', 'bryllupet', 'bryllup', 'bryllupene', 'Bryllupet er i august.', 'Die Hochzeit ist im August.')
L.examples([('Lykke til med den nye jobben!', 'Viel Glück mit der neuen Stelle!'), ('Jeg setter stor pris på at du kom.', 'Ich schätze es sehr, dass du gekommen bist.'),
            ('Vi tenker på dere i denne tunge tiden.', 'Wir denken in dieser schweren Zeit an euch.'), ('Tusen takk for den fine gaven!', 'Tausend Dank für das schöne Geschenk!'), ('Ha en fin helg! Klem, Ida', 'Hab ein schönes Wochenende! Umarmung, Ida')])
L.reading('Tre meldinger', [('Hei Mari! Gratulerer så mye med dagen! Håper du blir feiret skikkelig. Klem fra Tone', 'Hallo Mari! Herzlichen Glückwunsch zum Geburtstag! Ich hoffe, du wirst richtig gefeiert. Umarmung, Tone'),
                            ('Hei alle sammen, takk for sist! Det var en kjempefin kveld. Neste gang er det hos oss. Hilsen Jonas', 'Hallo zusammen, danke für den letzten Abend! Es war ein super Abend. Nächstes Mal bei uns. Gruß, Jonas'),
                            ('Kjære Liv, jeg ble så lei meg da jeg hørte at moren din er død.', 'Liebe Liv, ich war so traurig, als ich hörte, dass deine Mutter gestorben ist.'),
                            ('Hun var en varm og morsom person, og jeg husker godt alle kakene hennes.', 'Sie war ein warmherziger und lustiger Mensch, und ich erinnere mich gut an all ihre Kuchen.'),
                            ('Jeg tenker på deg og familien. Si fra hvis jeg kan hjelpe med noe.', 'Ich denke an dich und die Familie. Sag Bescheid, wenn ich bei etwas helfen kann.'),
                            ('Varme hilsener fra Eva', 'Herzliche Grüße von Eva')],
          [('Warum schreibt Tone?', ['Geburtstag', 'Hochzeit', 'Neue Stelle'], 'Geburtstag'),
           ('Wofür bedankt sich Jonas?', ['Für einen schönen Abend', 'Für ein Geschenk', 'Für Hilfe beim Umzug'], 'Für einen schönen Abend'),
           ('Was bietet Eva an?', ['Hilfe', 'Geld', 'Ein Treffen'], 'Hilfe')])
L.cw('Gratulerer ___ dagen!', 'Herzlichen Glückwunsch zum Geburtstag!', ['med', 'til', 'for'], 'med', 'B1-hilsen')
L.cw('Takk for ___!', 'Danke für das letzte Treffen!', ['sist', 'siste', 'sist gang'], 'sist', 'B1-hilsen')
L.cw('God ___!', 'Gute Besserung!', ['bedring', 'bedre', 'helse'], 'bedring', 'B1-hilsen')
L.cw('___ til på eksamen!', 'Viel Glück bei der Prüfung!', ['Lykke', 'Hell', 'Glede'], 'Lykke', 'B1-hilsen')
L.cw('Jeg er så lei ___ det.', 'Es tut mir so leid.', ['for', 'av', 'med'], 'for', 'B1-hilsen')
L.cw('Jeg setter stor pris ___ hjelpen.', 'Ich weiß die Hilfe sehr zu schätzen.', ['på', 'for', 'til'], 'på', 'B1-hilsen')
L.cont('Jeg har eksamen i morgen.', 'Ich habe morgen Prüfung.', ['Lykke til!', 'God bedring!', 'Takk for sist!'], 'Lykke til!', rule='B1-hilsen')
L.cont('Jeg ligger hjemme med influensa.', 'Ich liege mit Grippe zu Hause.', ['God bedring!', 'Gratulerer!', 'God tur!'], 'God bedring!', rule='B1-hilsen')
L.cont('Bestefaren min døde i helgen.', 'Mein Großvater ist am Wochenende gestorben.', ['Å, jeg er så lei for det.', 'Gratulerer med det!', 'Lykke til!'], 'Å, jeg er så lei for det.', rule='B1-hilsen')
L.cont('Vi har fått en liten gutt!', 'Wir haben einen kleinen Jungen bekommen!', ['Gratulerer så mye!', 'God bedring!', 'Mine kondolanser.'], 'Gratulerer så mye!', rule='B1-hilsen')
L.fix('Gratulerer til bryllupet!', 'Gratulerer med bryllupet!', 'preposition', 'gratulere med.', 'B1-hilsen')
L.fix('Jeg er lei av at faren din døde.', 'Jeg er lei for at faren din døde.', 'preposition', 'lei av = genug haben; lei for = bedauern.', 'B1-hilsen')
L.tno('Viel Glück mit der neuen Stelle!', ['Lykke til med den nye jobben!', 'Lykke til med ny jobb!'], 'B1-hilsen')
L.tno('Tausend Dank für das Geschenk!', ['Tusen takk for gaven!'], 'B1-hilsen')
L.tno('Wir denken an euch.', ['Vi tenker på dere.'], 'B1-hilsen')
L.tde('Si fra hvis jeg kan hjelpe med noe.', ['Sag Bescheid, wenn ich bei etwas helfen kann.'], 'B1-hilsen')
L.word_in('Hochzeit', 'bryllup', None, 'B1-hilsen')
L.word_in('Trauer', 'sorg', None, 'B1-hilsen')
L.word_in('Umarmung', 'klem', None, 'B1-hilsen')
L.listen('Was wünscht Tone?', 'Håper du blir feiret skikkelig.', ['Dass Mari richtig gefeiert wird', 'Gute Besserung', 'Eine gute Reise'], 'Dass Mari richtig gefeiert wird')
L.listen('Wo ist das nächste Treffen?', 'Neste gang er det hos oss.', ['Bei Jonas', 'Bei Mari', 'Im Restaurant'], 'Bei Jonas')
L.dict('Takk for sist! Det var så hyggelig å se dere.', 'Danke für das letzte Treffen! Es war so nett, euch zu sehen.')
L.dict('Jeg setter stor pris på at du kom.', 'Ich schätze es sehr, dass du gekommen bist.')
L.message('Schreibe drei kurze Nachrichten (je 2–3 Sätze): 1. Glückwunsch an eine Kollegin, die ein Baby bekommen hat. 2. Dank an Freunde für ein Abendessen am Samstag. 3. Gute Besserung an einen Nachbarn im Krankenhaus.',
          ['gratulerer med', 'takk for sist', 'god bedring', 'klem / hilsen'],
          '1. Hei Silje! Gratulerer så mye med den lille jenta! Håper dere har det fint og får sove litt. Klem fra Anna\n2. Hei Per og Kari, takk for sist! Maten var nydelig, og det var en veldig hyggelig kveld. Neste gang inviterer vi. Hilsen Anna og Mark\n3. Hei Olav, jeg hørte at du er på sykehuset. God bedring! Si fra hvis jeg skal vanne blomstene dine. Hilsen Anna i 2. etasje',
          ['Formeln korrekt.', 'Passender Ton.'], minWords=50)
L.speak('Gratulerer med dagen, og takk for sist!', 'Herzlichen Glückwunsch zum Geburtstag, und danke für das letzte Treffen!')
L.save()

# ---------------- L02 Beschwerde ----------------
L = Lesson('B1-M24-L02', 'Et klagebrev',
           ['Eine schriftliche Beschwerde sachlich aufbauen', 'Forderungen höflich, aber bestimmt formulieren', 'Rechte als Kunde (reklamasjon, angrerett) kennen'], 'B1-M24-L01')
L.rule('B1-klage', 'Sich schriftlich beschweren',
       ['Aufbau: 1. Bezug (Jeg kjøpte … den …, ordrenummer …). 2. Problem (Dessverre viste det seg at …). 3. Was du schon getan hast. 4. Forderung. 5. Frist. 6. Gruß.',
        'Problem sachlich: Dessverre fungerer ikke … – Varen var skadet da jeg mottok den. – Jeg er ikke fornøyd med …',
        'Forderung höflich: Jeg ber om at … (Ich bitte darum, dass …) – Jeg forventer at … – Jeg ville satt pris på om dere kunne …',
        'Bestimmt: Jeg krever pengene tilbake. – I henhold til forbrukerkjøpsloven har jeg rett til …',
        'Frist: Jeg ber om svar innen 14 dager.',
        'Rechte: reklamasjon (Mängelrüge, bis 2–5 Jahre), angrerett (Widerrufsrecht 14 Tage beim Onlinekauf), heve kjøpet (vom Kauf zurücktreten).'],
       table=(['Funktion', 'Formulierung'], [['Bezug', 'Jeg viser til ordre nr. 12345.'], ['Problem', 'Dessverre viste det seg at …'], ['Bitte', 'Jeg ber om at dere …'], ['Forderung', 'Jeg krever å få pengene tilbake.'], ['Höflich', 'Jeg ville satt pris på om …'], ['Frist', 'Jeg ber om svar innen 14 dager.']]),
       ex=[('Dessverre viste det seg at jakken hadde et hull.', 'Leider stellte sich heraus, dass die Jacke ein Loch hatte.'), ('Jeg ber om at dere sender en ny vare.', 'Ich bitte darum, dass Sie eine neue Ware schicken.'), ('Jeg ville satt pris på et raskt svar.', 'Ich würde mich über eine schnelle Antwort freuen.')],
       mistakes=[('Jeg ber om at dere sender ikke …', 'Jeg ber om at dere ikke sender …', 'Nebensatz: ikke vor dem Verb.'), ('Jeg krever pengene mine tilbake nå!!!', 'Jeg krever å få pengene tilbake.', 'Sachlich bleiben.'), ('Jeg ville sette pris på …', 'Jeg ville satt pris på …', 'Konditional: ville + Partizip.')])
L.noun('reklamasjon', 'm', 'Mängelrüge, Reklamation', 'reklamasjonen', 'reklamasjoner', 'reklamasjonene', 'Jeg har sendt en reklamasjon.', 'Ich habe eine Reklamation geschickt.')
L.noun('angrerett', 'm', 'Widerrufsrecht', 'angreretten', 'angreretter', 'angrerettene', 'Du har 14 dagers angrerett.', 'Du hast 14 Tage Widerrufsrecht.')
L.noun('vare', 'm', 'Ware', 'varen', 'varer', 'varene', 'Varen kom i ødelagt emballasje.', 'Die Ware kam in beschädigter Verpackung.')
L.noun('kvittering', 'm', 'Quittung, Kassenbon', 'kvitteringen', 'kvitteringer', 'kvitteringene', 'Ta vare på kvitteringen.', 'Bewahre die Quittung auf.')
L.noun('erstatning', 'm', 'Ersatz, Entschädigung', 'erstatningen', 'erstatninger', 'erstatningene', 'Jeg ber om erstatning.', 'Ich bitte um Entschädigung.')
L.noun('kundeservice', 'm', 'Kundenservice', 'kundeservicen', 'kundeservicer', 'kundeservicene', 'Kundeservice svarer ikke.', 'Der Kundenservice antwortet nicht.')
L.verb('kreve', 'fordern, verlangen', 'krever', 'krevde', 'har krevd', 'Jeg krever å få pengene tilbake.', 'Ich verlange, das Geld zurückzubekommen.')
L.verb('be om', 'bitten um', 'ber om', 'ba om', 'har bedt om', 'Jeg ba om en ny vare.', 'Ich bat um eine neue Ware.')
L.verb('forvente', 'erwarten', 'forventer', 'forventet', 'har forventet', 'Jeg forventer et svar innen fredag.', 'Ich erwarte eine Antwort bis Freitag.')
L.adj('mangelfull', 'mangelhaft', 'mangelfullt', 'mangelfulle', 'Varen var mangelfull.', 'Die Ware war mangelhaft.')
L.examples([('Jeg viser til ordre nr. 48211 fra 3. februar.', 'Ich beziehe mich auf Bestellung Nr. 48211 vom 3. Februar.'), ('Jeg har allerede kontaktet kundeservice to ganger.', 'Ich habe den Kundenservice bereits zweimal kontaktiert.'),
            ('Jeg ber om å få en ny vare eller pengene tilbake.', 'Ich bitte darum, eine neue Ware oder das Geld zurückzubekommen.'), ('Vedlagt følger kopi av kvitteringen og bilder av skaden.', 'Anbei eine Kopie der Quittung und Fotos des Schadens.'), ('Jeg forventer svar innen 14 dager.', 'Ich erwarte eine Antwort innerhalb von 14 Tagen.')])
L.reading('Klage på hotellopphold', [('Emne: Klage på opphold 12.–14. juli, bestillingsnummer 7731', 'Betreff: Beschwerde über den Aufenthalt 12.–14. Juli, Buchungsnummer 7731'),
                                     ('Hei, jeg viser til oppholdet mitt på hotellet deres i juli.', 'Hallo, ich beziehe mich auf meinen Aufenthalt in Ihrem Hotel im Juli.'),
                                     ('Jeg hadde bestilt et rom med havutsikt, men fikk et rom mot parkeringsplassen.', 'Ich hatte ein Zimmer mit Meerblick gebucht, bekam aber ein Zimmer zum Parkplatz.'),
                                     ('Dessuten fungerte ikke dusjen, og resepsjonen gjorde ingenting selv om jeg klaget to ganger.', 'Außerdem funktionierte die Dusche nicht, und die Rezeption tat nichts, obwohl ich mich zweimal beschwert habe.'),
                                     ('Jeg ber derfor om å få tilbake prisforskjellen og en rabatt for dusjen, totalt 1 200 kroner.', 'Ich bitte daher um Erstattung der Preisdifferenz und einen Rabatt für die Dusche, insgesamt 1 200 Kronen.'),
                                     ('Jeg ber om svar innen 14 dager. Med vennlig hilsen, Klaus Becker', 'Ich bitte um Antwort innerhalb von 14 Tagen. Mit freundlichen Grüßen, Klaus Becker')],
          [('Was hatte Klaus gebucht?', ['Ein Zimmer mit Meerblick', 'Ein Zimmer zum Parkplatz', 'Eine Suite'], 'Ein Zimmer mit Meerblick'),
           ('Was funktionierte nicht?', ['Die Dusche', 'Das WLAN', 'Die Heizung'], 'Die Dusche'),
           ('Wie viel fordert er?', ['1 200 Kronen', '12 000 Kronen', 'Den ganzen Preis'], '1 200 Kronen')])
L.cw('___ viste det seg at varen var skadet.', 'Leider stellte sich heraus, dass die Ware beschädigt war.', ['Dessverre', 'Heldigvis', 'Derfor'], 'Dessverre', 'B1-klage')
L.cw('Jeg ___ om at dere sender en ny.', 'Ich bitte darum, dass Sie eine neue schicken.', ['ber', 'spør', 'krever'], 'ber', 'B1-klage')
L.cw('Jeg ville ___ pris på et raskt svar.', 'Ich würde mich über eine schnelle Antwort freuen.', ['satt', 'sette', 'satte'], 'satt', 'B1-klage')
L.cw('Du har 14 dagers ___.', 'Du hast 14 Tage Widerrufsrecht.', ['angrerett', 'reklamasjon', 'erstatning'], 'angrerett', 'B1-klage')
L.cw('Ta vare på ___.', 'Bewahre die Quittung auf.', ['kvitteringen', 'varen', 'kundeservice'], 'kvitteringen', 'B1-klage')
L.cw('Jeg ___ et svar innen fredag.', 'Ich erwarte eine Antwort bis Freitag.', ['forventer', 'ber', 'venter'], 'forventer', 'B1-klage')
L.vconj('be – Präteritum', 'unregelmäßig', ['ba'], 'B1-klage')
L.vconj('be – Perfekt', 'unregelmäßig', ['har bedt'], 'B1-klage')
L.fix('Jeg ber om at dere ringer ikke etter klokka åtte.', 'Jeg ber om at dere ikke ringer etter klokka åtte.', 'order', 'Nebensatz: ikke vor dem Verb.', 'B1-klage')
L.fix('Jeg ville sette pris på et svar.', 'Jeg ville satt pris på et svar.', 'form', 'ville + Partizip (satt).', 'B1-klage')
L.fix('Jeg krevde å fått pengene tilbake.', 'Jeg krevde å få pengene tilbake.', 'form', 'å + Infinitiv.', 'B1-klage')
L.mq('Send meg pengene tilbake!', ['Jeg ber om å få pengene tilbake.', 'Jeg ber om at dere sender pengene tilbake.', 'Jeg ville satt pris på om dere sendte pengene tilbake.'], 'Formuliere höflich und sachlich.', 'Höflichkeit', 'B1-klage')
L.tno('Ich bitte um Entschädigung.', ['Jeg ber om erstatning.'], 'B1-klage')
L.tno('Die Ware war mangelhaft.', ['Varen var mangelfull.'], 'B1-klage')
L.tno('Ich habe den Kundenservice zweimal kontaktiert.', ['Jeg har kontaktet kundeservice to ganger.'], 'B1-klage')
L.tde('Vedlagt følger kopi av kvitteringen og bilder av skaden.', ['Anbei eine Kopie der Quittung und Fotos des Schadens.', 'Anbei finden Sie eine Kopie der Quittung und Bilder des Schadens.'], 'B1-klage')
L.word_in('Ware', 'vare', None, 'B1-klage')
L.word_in('Reklamation', 'reklamasjon', None, 'B1-klage')
L.word_in('fordern, verlangen', 'kreve', None, 'B1-klage')
L.listen('Was für ein Zimmer bekam Klaus?', 'Jeg fikk et rom mot parkeringsplassen.', ['Zum Parkplatz', 'Mit Meerblick', 'Ohne Fenster'], 'Zum Parkplatz')
L.listen('Wie oft hat er sich beschwert?', 'Selv om jeg klaget to ganger.', ['Zweimal', 'Einmal', 'Nie'], 'Zweimal')
L.dict('Dessverre viste det seg at jakken hadde et hull.', 'Leider stellte sich heraus, dass die Jacke ein Loch hatte.')
L.dict('Jeg ber om svar innen fjorten dager.', 'Ich bitte um Antwort innerhalb von vierzehn Tagen.')
L.letter('Du hast online einen Staubsauger (støvsuger) gekauft. Nach drei Wochen funktioniert er nicht mehr, und der Kundenservice antwortet nicht. Schreibe eine Beschwerde (100–120 Wörter) mit allen Teilen: Bezug, Problem, was du getan hast, Forderung, Frist, Gruß.',
           ['jeg viser til', 'dessverre', 'jeg ber om', 'reklamasjon', 'innen', 'vedlagt følger'],
           'Emne: Reklamasjon – ordre nr. 55102\n\nHei,\n\njeg viser til ordre nr. 55102 fra 2. mars, der jeg kjøpte en støvsuger av merket CleanMax for 2 499 kroner. Dessverre sluttet støvsugeren å fungere etter bare tre uker. Den starter ikke, selv om den er fulladet. Jeg har sendt to e-poster til kundeservice, men har ikke fått noe svar. I henhold til forbrukerkjøpsloven har jeg rett til reklamasjon. Jeg ber derfor om at dere sender meg en ny støvsuger eller betaler tilbake hele beløpet. Vedlagt følger kopi av kvitteringen. Jeg ber om svar innen 14 dager.\n\nMed vennlig hilsen\nSabine Wolf',
           ['Vollständiger Aufbau.', 'Sachlicher Ton.', 'Wortstellung im Nebensatz.'], minWords=100)
L.speak('Dessverre fungerer ikke varen. Jeg ber om å få pengene tilbake.', 'Leider funktioniert die Ware nicht. Ich bitte darum, das Geld zurückzubekommen.')
L.save()

# ---------------- L03 Bewerbungsschreiben ----------------
L = Lesson('B1-M24-L03', 'Søknadsbrevet',
           ['Ein Bewerbungsschreiben (søknadsbrev) aufbauen', 'Eigene Kompetenzen überzeugend beschreiben', 'Formelle und informelle Sprache bewusst wählen'], 'B1-M24-L02')
L.rule('B1-soknad', 'Bewerbungsschreiben',
       ['Einleitung mit Bezug: Jeg viser til annonsen på finn.no og søker herved på stillingen som …',
        'Motivation: Jeg søker fordi … – Stillingen passer godt til min bakgrunn.',
        'Kompetenz mit Beispielen: Jeg har god erfaring med … – I min nåværende jobb har jeg ansvar for … – Jeg er vant til å … (Ich bin es gewohnt …)',
        'Persönliche Eigenschaften knapp und belegt: Jeg er strukturert og løsningsorientert, noe som … (was …).',
        '«noe som» bezieht sich auf den ganzen vorigen Satz: Jeg snakker fem språk, noe som er nyttig i turistbransjen.',
        'Schluss: Jeg ser frem til å høre fra dere og stiller gjerne til intervju. – Med vennlig hilsen. Länge: max. eine Seite. Norwegisch: eher bescheiden, keine Übertreibungen.'],
       table=(['Teil', 'Formulierung'], [['Bezug', 'Jeg viser til annonsen …'], ['Bewerbung', '… og søker herved på stillingen som …'], ['Erfahrung', 'Jeg har god erfaring med …'], ['Gewohnheit', 'Jeg er vant til å …'], ['Relativ auf Satz', '…, noe som …'], ['Schluss', 'Jeg stiller gjerne til intervju.']]),
       ex=[('Jeg viser til annonsen i Adresseavisen og søker herved på stillingen som sykepleier.', 'Ich beziehe mich auf die Anzeige in der Adresseavisen und bewerbe mich hiermit auf die Stelle als Krankenpflegerin.'), ('Jeg er vant til å jobbe under press.', 'Ich bin es gewohnt, unter Druck zu arbeiten.'), ('Jeg har bodd i tre land, noe som har gjort meg fleksibel.', 'Ich habe in drei Ländern gewohnt, was mich flexibel gemacht hat.')],
       mistakes=[('Jeg er vant med å jobbe.', 'Jeg er vant til å jobbe.', 'vant til.'), ('…, som er nyttig (auf ganzen Satz)', '…, noe som er nyttig', 'Bezug auf ganzen Satz: noe som.'), ('Jeg er den beste kandidaten i verden!', 'Jeg tror jeg kan bidra med …', 'Norwegisch: bescheiden.')])
L.noun('annonse', 'm', 'Anzeige', 'annonsen', 'annonser', 'annonsene', 'Jeg så annonsen på finn.no.', 'Ich habe die Anzeige auf finn.no gesehen.')
L.noun('bakgrunn', 'm', 'Hintergrund', 'bakgrunnen', 'bakgrunner', 'bakgrunnene', 'Jeg har bakgrunn fra hotellbransjen.', 'Ich komme aus der Hotelbranche.')
L.noun('kompetanse', 'm', 'Kompetenz', 'kompetansen', 'kompetanser', 'kompetansene', 'Hvilken kompetanse kan du bidra med?', 'Welche Kompetenz kannst du einbringen?')
L.noun('attest', 'm', 'Arbeitszeugnis', 'attesten', 'attester', 'attestene', 'Attester ettersendes.', 'Zeugnisse werden nachgereicht.')
L.noun('referanse', 'm', 'Referenz', 'referansen', 'referanser', 'referansene', 'Kan du oppgi to referanser?', 'Kannst du zwei Referenzen angeben?')
L.verb('bidra', 'beitragen', 'bidrar', 'bidro', 'har bidratt', 'Jeg vil gjerne bidra til teamet.', 'Ich möchte gern zum Team beitragen.')
L.adj('vant', 'gewohnt', 'vant', 'vante', 'Jeg er vant til kulde.', 'Ich bin Kälte gewohnt.')
L.adj('løsningsorientert', 'lösungsorientiert', 'løsningsorientert', 'løsningsorienterte', 'Hun er rask og løsningsorientert.', 'Sie ist schnell und lösungsorientiert.')
L.adj('nåværende', 'derzeitig', 'nåværende', 'nåværende', 'Min nåværende arbeidsgiver er Posten.', 'Mein derzeitiger Arbeitgeber ist die Post.')
L.word('herved', 'hiermit', 'adv', 'Jeg søker herved på stillingen.', 'Ich bewerbe mich hiermit auf die Stelle.')
L.examples([('I min nåværende jobb har jeg ansvar for tolv ansatte.', 'In meiner derzeitigen Stelle bin ich für zwölf Angestellte verantwortlich.'), ('Jeg snakker tysk, engelsk og norsk, noe som er nyttig i jobben.', 'Ich spreche Deutsch, Englisch und Norwegisch, was in der Arbeit nützlich ist.'),
            ('Jeg tror jeg kan bidra med erfaring og godt humør.', 'Ich glaube, ich kann Erfahrung und gute Laune einbringen.'), ('Referanser oppgis på forespørsel.', 'Referenzen auf Anfrage.'), ('Jeg stiller gjerne til intervju.', 'Ich komme gern zu einem Vorstellungsgespräch.')])
L.dialog('Tips til søknaden', 'Eine Freundin liest Marcos Bewerbung.', ('Hilde', 'Marco'), [
    ('A', 'Søknaden din er fin, men litt lang. Den bør ikke være mer enn én side.', 'Deine Bewerbung ist gut, aber etwas lang. Sie sollte nicht mehr als eine Seite sein.'),
    ('B', 'Ok. Og hva med setningen «Jeg er den beste kokken i byen»?', 'Okay. Und was ist mit dem Satz «Ich bin der beste Koch der Stadt»?'),
    ('A', 'Det er litt for mye for nordmenn. Skriv heller hva du har gjort.', 'Das ist für Norweger etwas zu viel. Schreib lieber, was du gemacht hast.'),
    ('B', 'For eksempel: «Jeg har ledet kjøkkenet på en restaurant med 80 plasser»?', 'Zum Beispiel: «Ich habe die Küche eines Restaurants mit 80 Plätzen geleitet»?'),
    ('A', 'Akkurat! Og skriv at du er vant til å jobbe raskt, noe som er viktig i en travel restaurant.', 'Genau! Und schreib, dass du es gewohnt bist, schnell zu arbeiten, was in einem vollen Restaurant wichtig ist.'),
    ('B', 'Takk, det setter jeg stor pris på!', 'Danke, das weiß ich sehr zu schätzen!')])
L.cw('Jeg viser til ___ på finn.no.', 'Ich beziehe mich auf die Anzeige auf finn.no.', ['annonsen', 'attesten', 'referansen'], 'annonsen', 'B1-soknad')
L.cw('Jeg søker ___ på stillingen som lærer.', 'Ich bewerbe mich hiermit auf die Stelle als Lehrer.', ['herved', 'derfor', 'hermed'], 'herved', 'B1-soknad')
L.cw('Jeg er vant ___ å jobbe i team.', 'Ich bin es gewohnt, im Team zu arbeiten.', ['til', 'med', 'på'], 'til', 'B1-soknad')
L.cw('Jeg snakker fire språk, ___ er nyttig i jobben.', 'Ich spreche vier Sprachen, was in der Arbeit nützlich ist.', ['noe som', 'som', 'hva'], 'noe som', 'B1-soknad')
L.cw('Jeg vil gjerne ___ til teamet.', 'Ich möchte gern zum Team beitragen.', ['bidra', 'bidrar', 'bidro'], 'bidra', 'B1-soknad')
L.cw('Min ___ arbeidsgiver er kommunen.', 'Mein derzeitiger Arbeitgeber ist die Gemeinde.', ['nåværende', 'tidligere', 'nylig'], 'nåværende', 'B1-soknad')
L.pick('Welcher Satz passt am besten in ein norwegisches Bewerbungsschreiben?', ['Jeg har fem års erfaring som regnskapsfører.', 'Jeg er uten tvil den beste regnskapsføreren i Norge.', 'Dere må ansette meg!'], 'Jeg har fem års erfaring som regnskapsfører.', prompt='Stil', rule='B1-soknad')
L.fix('Jeg er vant med å jobbe skift.', 'Jeg er vant til å jobbe skift.', 'preposition', 'vant til.', 'B1-soknad')
L.fix('Jeg har bodd i mange land, som har gjort meg åpen.', 'Jeg har bodd i mange land, noe som har gjort meg åpen.', 'word', 'Bezug auf den ganzen Satz: noe som.', 'B1-soknad')
L.fix('Jeg ser frem til å høre fra Dem.', 'Jeg ser frem til å høre fra dere.', 'style', 'An eine Firma: dere.', 'B1-soknad')
L.tno('Ich bin es gewohnt, unter Druck zu arbeiten.', ['Jeg er vant til å jobbe under press.'], 'B1-soknad')
L.tno('Ich komme gern zu einem Vorstellungsgespräch.', ['Jeg stiller gjerne til intervju.'], 'B1-soknad')
L.tno('Zeugnisse werden nachgereicht.', ['Attester ettersendes.', 'Attestene ettersendes.'], 'B1-soknad')
L.tde('Jeg tror jeg kan bidra med erfaring og godt humør.', ['Ich glaube, ich kann Erfahrung und gute Laune einbringen.'], 'B1-soknad')
L.word_in('Anzeige', 'annonse', None, 'B1-soknad')
L.word_in('Kompetenz', 'kompetanse', None, 'B1-soknad')
L.word_in('Arbeitszeugnis', 'attest', None, 'B1-soknad')
L.listen('Wie lang sollte die Bewerbung sein?', 'Den bør ikke være mer enn én side.', ['Höchstens eine Seite', 'Zwei Seiten', 'Egal'], 'Höchstens eine Seite')
L.listen('Was hat Marco geleitet?', 'Jeg har ledet kjøkkenet på en restaurant med 80 plasser.', ['Eine Restaurantküche', 'Ein Hotel', 'Eine Kantine'], 'Eine Restaurantküche')
L.dict('Jeg er vant til å jobbe under press.', 'Ich bin es gewohnt, unter Druck zu arbeiten.')
L.dict('Jeg stiller gjerne til intervju.', 'Ich komme gern zu einem Vorstellungsgespräch.')
L.letter('Bewirb dich auf diese Anzeige: «Butikkmedarbeider i sportsbutikk, 80 %. Vi søker en serviceinnstilt person med interesse for friluftsliv.» Schreibe ein Bewerbungsschreiben (120–150 Wörter).',
           ['jeg viser til', 'søker herved', 'jeg har erfaring med', 'jeg er vant til', 'noe som', 'jeg stiller gjerne til intervju'],
           'Søknad på stilling som butikkmedarbeider\n\nJeg viser til annonsen på finn.no og søker herved på stillingen som butikkmedarbeider i 80 prosent.\n\nJeg er 29 år og kommer fra Østerrike. De siste tre årene har jeg jobbet i en klesbutikk i Trondheim, der jeg har ansvar for kundeservice og varebestilling. Jeg er vant til å jobbe i et travelt miljø og liker å gi kundene gode råd.\n\nFriluftsliv er min store hobby. Jeg går på ski hele vinteren og har gått på mange fjellturer i Norge, noe som gjør at jeg kjenner utstyret godt. Jeg snakker tysk, engelsk og norsk, noe som er nyttig med mange turister i byen.\n\nJeg tror jeg kan bidra med erfaring og godt humør. Jeg ser frem til å høre fra dere og stiller gjerne til intervju.\n\nMed vennlig hilsen\nLena Gruber',
           ['Aufbau vollständig.', 'Kompetenzen mit Beispielen.', 'Bescheidener Ton.'], minWords=120)
L.speak('Jeg er vant til å jobbe i team, noe som er viktig i denne stillingen.', 'Ich bin es gewohnt, im Team zu arbeiten, was in dieser Stelle wichtig ist.')
L.save()
