import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Verhandeln ----------------
L = Lesson('B2-M26-L01', 'Møtes på halvveien: Verhandeln',
           ['Bei Gehalts- und Preisverhandlungen Forderungen höflich stellen', 'Angebote an Bedingungen knüpfen (forutsatt at, på betingelse av at)', 'Kompromisse vorschlagen und Grenzen benennen'], 'B2-M25-L03')
L.rule('B2-forhandling', 'Verhandeln: Forderung, Bedingung, Kompromiss',
       ['Forderung höflich: Jeg hadde sett for meg … (Ich hatte mir … vorgestellt) – Jeg mener det er rimelig med … (angemessen) – Basert på erfaringen min forventer jeg …',
        'Bedingung: forutsatt at (vorausgesetzt, dass) – på betingelse av at (unter der Bedingung, dass) – så lenge (solange) – hvis dere til gjengjeld … (wenn ihr im Gegenzug …)',
        'Kompromiss: Hva om vi møtes på halvveien? (auf halbem Weg treffen) – Det kan jeg strekke meg til. (So weit kann ich gehen.) – Kan vi bli enige om …? – Jeg kan gå med på det hvis … (zustimmen)',
        'Grenze: Det er dessverre min smertegrense. (meine Schmerzgrenze) – Lenger kan jeg ikke gå. – Da må jeg takke nei.',
        'Zeit gewinnen: Det må jeg tenke over. – Kan jeg komme tilbake til deg i morgen? – La meg sjekke med ledelsen.'],
       table=(['Funktion', 'Ausdruck'], [['Forderung', 'Jeg hadde sett for meg …'], ['Bedingung', 'forutsatt at …'], ['Gegenleistung', 'til gjengjeld'], ['Kompromiss', 'møtes på halvveien'], ['Zustimmung', 'gå med på'], ['Grenze', 'Det er min smertegrense.']]),
       ex=[('Jeg hadde sett for meg en lønn på 620 000 kroner.', 'Ich hatte mir ein Gehalt von 620 000 Kronen vorgestellt.'),
           ('Vi kan gi 10 prosent rabatt, forutsatt at dere bestiller 500 stykker.', 'Wir können 10 Prozent Rabatt geben, vorausgesetzt, dass Sie 500 Stück bestellen.'),
           ('Hva om vi møtes på halvveien og sier 600 000?', 'Wie wäre es, wenn wir uns auf halbem Weg treffen und 600 000 sagen?')],
       mistakes=[('forutsatt om at …', 'forutsatt at …', 'Ohne «om».'), ('Vi møtes i halvveien.', 'Vi møtes på halvveien.', 'på halvveien.')])
L.noun('forhandling', 'm', 'Verhandlung', 'forhandlingen', 'forhandlinger', 'forhandlingene', 'Forhandlingene tok to uker.', 'Die Verhandlungen dauerten zwei Wochen.', defSgAlt='forhandlinga')
L.noun('tilbud', 'n', 'Angebot', 'tilbudet', 'tilbud', 'tilbudene', 'Vi har fått et godt tilbud.', 'Wir haben ein gutes Angebot bekommen.')
L.noun('betingelse', 'm', 'Bedingung', 'betingelsen', 'betingelser', 'betingelsene', 'Hva er betingelsene?', 'Was sind die Bedingungen?')
L.noun('rabatt', 'm', 'Rabatt', 'rabatten', 'rabatter', 'rabattene', 'Kan vi få rabatt?', 'Können wir Rabatt bekommen?')
L.noun('smertegrense', 'm', 'Schmerzgrenze', 'smertegrensen', 'smertegrenser', 'smertegrensene', 'Det er min smertegrense.', 'Das ist meine Schmerzgrenze.')
L.adj('rimelig', 'angemessen; günstig', 'rimelig', 'rimelige', 'Det er et rimelig krav.', 'Das ist eine angemessene Forderung.')
L.verb('gå med på', 'zustimmen, eingehen auf', 'går med på', 'gikk med på', 'har gått med på', 'Sjefen gikk med på forslaget.', 'Die Chefin ging auf den Vorschlag ein.')
L.verb('strekke seg', 'entgegenkommen, sich strecken', 'strekker seg', 'strakk seg', 'har strukket seg', 'Vi har strukket oss langt.', 'Wir sind weit entgegengekommen.')
L.verb('takke nei', 'ablehnen', 'takker nei', 'takket nei', 'har takket nei', 'Hun takket nei til tilbudet.', 'Sie lehnte das Angebot ab.')
L.phrase('forutsatt at', 'vorausgesetzt, dass', 'Det går fint, forutsatt at du er ferdig i tide.', 'Das geht, vorausgesetzt, dass du rechtzeitig fertig bist.')
L.phrase('til gjengjeld', 'im Gegenzug', 'Til gjengjeld jobber jeg hjemmefra på fredager.', 'Im Gegenzug arbeite ich freitags von zu Hause.')
L.examples([('Basert på erfaringen min mener jeg det er rimelig med en høyere lønn.', 'Aufgrund meiner Erfahrung halte ich ein höheres Gehalt für angemessen.'),
            ('Jeg kan gå med på det hvis jeg får en ekstra ferieuke til gjengjeld.', 'Ich kann dem zustimmen, wenn ich im Gegenzug eine zusätzliche Urlaubswoche bekomme.'),
            ('Det må jeg tenke over. Kan jeg komme tilbake til deg i morgen?', 'Darüber muss ich nachdenken. Kann ich mich morgen bei Ihnen melden?'),
            ('Lenger kan vi dessverre ikke gå.', 'Weiter können wir leider nicht gehen.'),
            ('Da har vi en avtale.', 'Dann haben wir eine Vereinbarung.')])
L.dialog('Lønnsforhandlingen', 'Eine Ingenieurin verhandelt nach dem Jobangebot über ihr Gehalt.', ('HR', 'Søker'), [
    ('A', 'Vi kan tilby deg en startlønn på 580 000 kroner.', 'Wir können Ihnen ein Anfangsgehalt von 580 000 Kronen anbieten.'),
    ('B', 'Takk for tilbudet. Basert på erfaringen min hadde jeg sett for meg 640 000.', 'Danke für das Angebot. Aufgrund meiner Erfahrung hatte ich mir 640 000 vorgestellt.'),
    ('A', 'Det er mer enn vi har budsjettert med. Hva om vi møtes på halvveien og sier 610 000?', 'Das ist mehr, als wir eingeplant haben. Wie wäre es, wenn wir uns auf halbem Weg treffen und 610 000 sagen?'),
    ('B', 'Jeg kan gå med på 610 000, forutsatt at vi tar en ny lønnssamtale etter seks måneder.', 'Ich kann 610 000 zustimmen, vorausgesetzt, dass wir nach sechs Monaten ein neues Gehaltsgespräch führen.'),
    ('A', 'Det kan vi strekke oss til. Da har vi en avtale.', 'Dazu können wir uns bereit erklären. Dann haben wir eine Vereinbarung.'),
    ('B', 'Flott, da ser jeg fram til å begynne.', 'Prima, dann freue ich mich darauf anzufangen.')])
L.cw('Jeg hadde sett ___ meg en lønn på 620 000.', 'Ich hatte mir ein Gehalt von 620 000 vorgestellt.', ['for', 'på', 'til'], 'for', 'B2-forhandling')
L.cw('Hva om vi møtes på ___?', 'Wie wäre es, wenn wir uns auf halbem Weg treffen?', ['halvveien', 'halvveis', 'halve veien'], 'halvveien', 'B2-forhandling')
L.cw('Vi gir rabatt, ___ at dere bestiller 500 stykker.', 'Wir geben Rabatt, vorausgesetzt, dass Sie 500 Stück bestellen.', ['forutsatt', 'forutsett', 'forutsetning'], 'forutsatt', 'B2-forhandling')
L.cw('Sjefen gikk med ___ forslaget.', 'Die Chefin ging auf den Vorschlag ein.', ['på', 'til', 'for'], 'på', 'B2-forhandling')
L.cw('Til ___ jobber jeg hjemmefra på fredager.', 'Im Gegenzug arbeite ich freitags von zu Hause.', ['gjengjeld', 'gjeld', 'gjengivelse'], 'gjengjeld', 'B2-forhandling')
L.cw('Hun takket ___ til tilbudet.', 'Sie lehnte das Angebot ab.', ['nei', 'ja', 'av'], 'nei', 'B2-forhandling')
L.pick('Welcher Satz knüpft ein Angebot an eine Bedingung?', ['Vi kan gi rabatt, forutsatt at dere betaler i dag.', 'Vi gir rabatt.', 'Det er min smertegrense.'], 'Vi kan gi rabatt, forutsatt at dere betaler i dag.', prompt='Funktion', rule='B2-forhandling')
L.pick('Wie gewinnst du höflich Zeit?', ['Det må jeg tenke over. Kan jeg komme tilbake til deg i morgen?', 'Nei!', 'Ja, greit, uansett.'], 'Det må jeg tenke over. Kan jeg komme tilbake til deg i morgen?', prompt='Strategie', rule='B2-forhandling')
L.fix('Vi gir rabatt forutsatt om at dere bestiller mye.', 'Vi gir rabatt forutsatt at dere bestiller mye.', 'extra', 'forutsatt at – ohne «om».', 'B2-forhandling')
L.fix('Hva om vi møtes i halvveien?', 'Hva om vi møtes på halvveien?', 'preposition', 'på halvveien.', 'B2-forhandling')
L.fix('Jeg kan gå med til det.', 'Jeg kan gå med på det.', 'preposition', 'gå med på.', 'B2-forhandling')
L.tno('Was sind die Bedingungen?', ['Hva er betingelsene?'], 'B2-forhandling')
L.tno('Das ist eine angemessene Forderung.', ['Det er et rimelig krav.'], 'B2-forhandling')
L.tno('Weiter können wir leider nicht gehen.', ['Lenger kan vi dessverre ikke gå.', 'Vi kan dessverre ikke gå lenger.'], 'B2-forhandling')
L.tde('Jeg kan gå med på det hvis jeg får en ekstra ferieuke til gjengjeld.', ['Ich kann dem zustimmen, wenn ich im Gegenzug eine zusätzliche Urlaubswoche bekomme.'], 'B2-forhandling')
L.word_in('Angebot', 'tilbud', None, 'B2-forhandling')
L.word_in('Bedingung', 'betingelse', None, 'B2-forhandling')
L.word_in('angemessen', 'rimelig', None, 'B2-forhandling')
L.cont('Vi kan tilby 550 000 kroner.', 'Wir können 550 000 Kronen anbieten.', ['Takk. Jeg hadde sett for meg noe høyere, rundt 600 000.', 'Nei, det er for lite, ha det.', 'Ja, uansett hva.'], 'Takk. Jeg hadde sett for meg noe høyere, rundt 600 000.', rule='B2-forhandling')
L.listen('Welches Gehalt bietet HR zuerst an?', 'Vi kan tilby deg en startlønn på 580 000 kroner.', ['580 000', '610 000', '640 000'], '580 000')
L.listen('Welche Bedingung stellt die Bewerberin?', 'Forutsatt at vi tar en ny lønnssamtale etter seks måneder.', ['Ein neues Gehaltsgespräch nach sechs Monaten', 'Mehr Urlaub', 'Ein Firmenauto'], 'Ein neues Gehaltsgespräch nach sechs Monaten')
L.dict('Hva om vi møtes på halvveien?', 'Wie wäre es, wenn wir uns auf halbem Weg treffen?')
L.dict('Vi kan gi rabatt, forutsatt at dere bestiller fem hundre stykker.', 'Wir können Rabatt geben, vorausgesetzt, dass Sie fünfhundert Stück bestellen.')
L.dbuild('Schreibe ein Verhandlungsgespräch (8–10 Repliken): Du willst eine Wohnung mieten; die Miete ist 14 000 kr, du bietest 12 500. Ihr findet einen Kompromiss mit einer Bedingung.',
         ['jeg hadde sett for meg', 'møtes på halvveien', 'forutsatt at', 'til gjengjeld', 'gå med på'],
         'L: Leien er 14 000 kroner i måneden. – S: Leiligheten er fin, men jeg hadde sett for meg rundt 12 500. – L: Det er litt lavt. Andre leiligheter i området koster mer. – S: Det forstår jeg. Til gjengjeld kan jeg skrive under på tre år. – L: Hmm. Hva om vi møtes på halvveien og sier 13 300? – S: Jeg kan gå med på 13 300, forutsatt at strøm og internett er inkludert. – L: Internett kan jeg inkludere, men ikke strømmen. Det er min smertegrense. – S: Greit, da har vi en avtale. – L: Flott, jeg sender kontrakten i dag.',
         ['Forderung, Bedingung, Kompromiss.', 'Natürliche Verhandlungssprache.'])
L.speak('Jeg kan gå med på det, forutsatt at vi tar en ny samtale om et halvt år.', 'Ich kann dem zustimmen, vorausgesetzt, dass wir in einem halben Jahr erneut sprechen.')
L.save()

# ---------------- L02 Reklamation ----------------
L = Lesson('B2-M26-L02', 'Jeg har krav på …: Reklamieren mit Rechten',
           ['Mündlich und schriftlich reklamieren und sich auf seine Rechte berufen', 'Die Begriffe des Verbraucherrechts kennen (reklamasjon, retting, omlevering, prisavslag, heving)', 'Bei Ablehnung bestimmt, aber höflich bleiben'], 'B2-M26-L01')
L.rule('B2-reklamasjon', 'Reklamation und Verbraucherrechte',
       ['Reklamationsfrist in Norwegen (forbrukerkjøpsloven): 2 Jahre, bei Waren, die länger halten sollen (Handy, PC, Waschmaschine), 5 Jahre.',
        'Ansprüche in Reihenfolge: retting (Reparatur) oder omlevering (Ersatzlieferung) – prisavslag (Preisminderung) – heving (Rücktritt vom Kauf, Geld zurück) – erstatning (Schadensersatz).',
        'Wichtig: Angrerett (Widerrufsrecht, 14 Tage) gilt nur beim Online- oder Haustürkauf, nicht im Laden. Im Laden hat man bytterett (Umtausch) nur, wenn der Laden es anbietet.',
        'Sich auf Rechte berufen: Ifølge forbrukerkjøpsloven har jeg krav på … – Varen har en mangel. (einen Mangel) – Jeg ber om at dere retter feilen innen rimelig tid.',
        'Bei Ablehnung: Jeg forstår, men jeg er ikke enig. – Jeg vil gjerne snakke med en leder. – Ellers kommer jeg til å kontakte Forbrukerrådet. (sachlich, nicht drohend)'],
       table=(['Begriff', 'Deutsch'], [['reklamasjon', 'Reklamation'], ['mangel', 'Mangel'], ['retting', 'Nachbesserung'], ['omlevering', 'Ersatzlieferung'], ['prisavslag', 'Preisminderung'], ['heving', 'Rücktritt vom Kauf'], ['angrerett', 'Widerrufsrecht']]),
       ex=[('Telefonen sluttet å virke etter 18 måneder, så jeg vil reklamere.', 'Das Handy funktionierte nach 18 Monaten nicht mehr, also möchte ich reklamieren.'),
           ('Ifølge forbrukerkjøpsloven har jeg fem års reklamasjonsrett på en PC.', 'Laut Verbraucherkaufgesetz habe ich fünf Jahre Reklamationsrecht bei einem PC.'),
           ('Hvis dere ikke kan reparere den, krever jeg heving av kjøpet.', 'Wenn Sie es nicht reparieren können, verlange ich den Rücktritt vom Kauf.')],
       mistakes=[('Jeg har krav for å få pengene tilbake.', 'Jeg har krav på å få pengene tilbake.', 'krav på.'), ('Garantien er bare ett år, så jeg har ingen rettigheter.', 'Garantien er ett år, men reklamasjonsretten er to eller fem år.', 'Garantie ≠ Reklamationsrecht.')])
L.noun('reklamasjon', 'm', 'Reklamation', 'reklamasjonen', 'reklamasjoner', 'reklamasjonene', 'Jeg har sendt en reklamasjon.', 'Ich habe eine Reklamation geschickt.')
L.noun('mangel', 'm', 'Mangel', 'mangelen', 'mangler', 'manglene', 'Varen har en mangel.', 'Die Ware hat einen Mangel.')
L.noun('kvittering', 'm', 'Quittung, Kassenbon', 'kvitteringen', 'kvitteringer', 'kvitteringene', 'Har du kvitteringen?', 'Hast du den Kassenbon?')
L.noun('garanti', 'm', 'Garantie', 'garantien', 'garantier', 'garantiene', 'Garantien gjelder i ett år.', 'Die Garantie gilt ein Jahr.')
L.mass('angrerett', 'm', 'Widerrufsrecht', 'Du har 14 dagers angrerett når du handler på nett.', 'Du hast 14 Tage Widerrufsrecht, wenn du online einkaufst.')
L.mass('prisavslag', 'n', 'Preisminderung', 'Vi kan tilby et prisavslag på 20 prosent.', 'Wir können eine Preisminderung von 20 Prozent anbieten.')
L.verb('reklamere', 'reklamieren', 'reklamerer', 'reklamerte', 'har reklamert', 'Du må reklamere innen rimelig tid.', 'Du musst innerhalb angemessener Zeit reklamieren.')
L.verb('reparere', 'reparieren', 'reparerer', 'reparerte', 'har reparert', 'Kan dere reparere den?', 'Können Sie es reparieren?')
L.verb('heve', 'zurücktreten (vom Kauf); heben', 'hever', 'hevet', 'har hevet', 'Jeg vil heve kjøpet.', 'Ich möchte vom Kauf zurücktreten.')
L.verb('kreve', 'verlangen, fordern', 'krever', 'krevde', 'har krevd', 'Jeg krever pengene tilbake.', 'Ich verlange das Geld zurück.')
L.phrase('ha krav på', 'Anspruch haben auf', 'Du har krav på en ny vare.', 'Du hast Anspruch auf eine neue Ware.')
L.examples([('Jeg kjøpte vaskemaskinen for tre år siden, og nå lekker den.', 'Ich habe die Waschmaschine vor drei Jahren gekauft, und jetzt leckt sie.'),
            ('Det er ikke en brukerfeil; det er en produksjonsfeil.', 'Das ist kein Bedienungsfehler; es ist ein Herstellungsfehler.'),
            ('Jeg ber om at dere retter feilen innen to uker.', 'Ich bitte darum, dass Sie den Fehler innerhalb von zwei Wochen beheben.'),
            ('Jeg forstår, men jeg er ikke enig. Kan jeg snakke med en leder?', 'Ich verstehe, aber ich bin nicht einverstanden. Kann ich mit einer Führungskraft sprechen?'),
            ('Ellers kommer jeg til å kontakte Forbrukerrådet.', 'Andernfalls werde ich mich an den Verbraucherrat wenden.')])
L.dialog('I butikken', 'Ein Kunde reklamiert einen defekten Laptop.', ('Kunde', 'Butikk'), [
    ('A', 'Hei. Jeg kjøpte denne PC-en her for to og et halvt år siden, og nå starter den ikke.', 'Hallo. Ich habe diesen PC vor zweieinhalb Jahren hier gekauft, und jetzt startet er nicht mehr.'),
    ('B', 'Beklager, men garantien er bare to år.', 'Tut mir leid, aber die Garantie beträgt nur zwei Jahre.'),
    ('A', 'Det forstår jeg, men ifølge forbrukerkjøpsloven har jeg fem års reklamasjonsrett på en PC.', 'Das verstehe ich, aber laut Verbraucherkaufgesetz habe ich fünf Jahre Reklamationsrecht bei einem PC.'),
    ('B', 'Det stemmer. Men da må vi sjekke at det ikke er en brukerfeil.', 'Das stimmt. Aber dann müssen wir prüfen, dass es kein Bedienungsfehler ist.'),
    ('A', 'Selvfølgelig. Hvis det er en produksjonsfeil, ønsker jeg at dere reparerer den eller gir meg en ny.', 'Selbstverständlich. Wenn es ein Herstellungsfehler ist, möchte ich, dass Sie ihn reparieren oder mir einen neuen geben.'),
    ('B', 'Det ordner vi. Har du kvitteringen?', 'Das regeln wir. Haben Sie den Kassenbon?')])
L.cw('Varen har en ___.', 'Die Ware hat einen Mangel.', ['mangel', 'mangler', 'manglende'], 'mangel', 'B2-reklamasjon')
L.prep('Du har krav ___ en ny vare.', 'Du hast Anspruch auf eine neue Ware.', ['på', 'for', 'til'], 'på', 'B2-reklamasjon')
L.cw('Jeg vil ___ kjøpet.', 'Ich möchte vom Kauf zurücktreten.', ['heve', 'løfte', 'hente'], 'heve', 'B2-reklamasjon')
L.cw('Du har 14 dagers ___ når du handler på nett.', 'Du hast 14 Tage Widerrufsrecht, wenn du online einkaufst.', ['angrerett', 'byttetid', 'garanti'], 'angrerett', 'B2-reklamasjon')
L.cw('Har du ___?', 'Hast du den Kassenbon?', ['kvitteringen', 'kvittering', 'kvitteret'], 'kvitteringen', 'B2-reklamasjon')
L.cw('Jeg ___ pengene tilbake.', 'Ich verlange das Geld zurück.', ['krever', 'kreve', 'krav'], 'krever', 'B2-reklamasjon')
L.pick('Wie lange ist die Reklamationsfrist für eine Waschmaschine in Norwegen?', ['5 Jahre', '1 Jahr', '14 Tage'], '5 Jahre', prompt='Landeskunde', rule='B2-reklamasjon')
L.pick('Wann gilt das «angrerett»?', ['Beim Online-Kauf', 'Bei jedem Kauf im Laden', 'Nur bei Lebensmitteln'], 'Beim Online-Kauf', prompt='Landeskunde', rule='B2-reklamasjon')
L.fix('Jeg har krav for en ny telefon.', 'Jeg har krav på en ny telefon.', 'preposition', 'krav på.', 'B2-reklamasjon')
L.fix('Garantien er ute, så jeg kan ikke reklamere.', 'Garantien er ute, men jeg kan fortsatt reklamere.', 'meaning', 'Reklamationsrecht gilt länger als Garantie.', 'B2-reklamasjon')
L.fix('Jeg vil reklamasjon på denne jakken.', 'Jeg vil reklamere på denne jakken.', 'form', 'Verb: reklamere.', 'B2-reklamasjon')
L.tno('Können Sie es reparieren?', ['Kan dere reparere den?', 'Kan dere reparere det?', 'Kan du reparere den?'], 'B2-reklamasjon')
L.tno('Die Garantie gilt ein Jahr.', ['Garantien gjelder i ett år.', 'Garantien gjelder ett år.'], 'B2-reklamasjon')
L.tno('Ich habe eine Reklamation geschickt.', ['Jeg har sendt en reklamasjon.', 'Jeg sendte en reklamasjon.'], 'B2-reklamasjon')
L.tde('Det er ikke en brukerfeil; det er en produksjonsfeil.', ['Das ist kein Bedienungsfehler; es ist ein Herstellungsfehler.'], 'B2-reklamasjon')
L.word_in('Mangel', 'mangel', None, 'B2-reklamasjon')
L.word_in('Preisminderung', 'prisavslag', None, 'B2-reklamasjon')
L.word_in('Quittung', 'kvittering', None, 'B2-reklamasjon')
L.cont('Beklager, garantien er bare ett år.', 'Tut mir leid, die Garantie beträgt nur ein Jahr.', ['Det forstår jeg, men reklamasjonsretten er to år.', 'Ok, ha det.', 'Da kjøper jeg en ny.'], 'Det forstår jeg, men reklamasjonsretten er to år.', rule='B2-reklamasjon')
L.listen('Wie alt ist der PC?', 'Jeg kjøpte denne PC-en for to og et halvt år siden.', ['Zweieinhalb Jahre', 'Ein halbes Jahr', 'Fünf Jahre'], 'Zweieinhalb Jahre')
L.listen('Was muss der Laden prüfen?', 'Vi må sjekke at det ikke er en brukerfeil.', ['Dass es kein Bedienungsfehler ist', 'Ob der Kunde bezahlt hat', 'Ob der PC gestohlen ist'], 'Dass es kein Bedienungsfehler ist')
L.dict('Ifølge forbrukerkjøpsloven har jeg krav på retting eller omlevering.', 'Laut Verbraucherkaufgesetz habe ich Anspruch auf Nachbesserung oder Ersatzlieferung.')
L.dict('Jeg ber om at dere retter feilen innen to uker.', 'Ich bitte darum, dass Sie den Fehler innerhalb von zwei Wochen beheben.')
L.letter('Schreibe eine Reklamations-E-Mail (90–110 Wörter): Deine Waschmaschine (gekauft vor 3 Jahren für 7 990 kr) leckt. Der Laden hat am Telefon gesagt, die Garantie sei abgelaufen. Berufe dich auf dein Recht und stelle eine Forderung mit Frist.',
         ['reklamasjon', 'forbrukerkjøpsloven', 'mangel', 'ha krav på', 'innen', 'Forbrukerrådet'],
         'Emne: Reklamasjon – vaskemaskin kjøpt 12. mai 2022. Hei. Jeg kjøpte en vaskemaskin hos dere i mai 2022 for 7 990 kroner. Kvittering er vedlagt. Maskinen har nå begynt å lekke, selv om den er brukt normalt. Da jeg ringte, fikk jeg beskjed om at garantien er utløpt. Ifølge forbrukerkjøpsloven er reklamasjonsfristen imidlertid fem år for varer som skal vare lenge. Jeg har derfor krav på retting eller omlevering. Jeg ber om at dere reparerer maskinen innen tre uker. Hvis det ikke er mulig, krever jeg heving av kjøpet. Hvis jeg ikke hører fra dere, vil jeg kontakte Forbrukerrådet. Med vennlig hilsen Jonas Berg',
         ['Sachverhalt.', 'Rechtsgrundlage.', 'Forderung mit Frist.', 'Höflich und bestimmt.'], minWords=80)
L.speak('Ifølge forbrukerkjøpsloven har jeg krav på at dere reparerer den.', 'Laut Verbraucherkaufgesetz habe ich Anspruch darauf, dass Sie es reparieren.')
L.save()

# ---------------- L03 Schlichtung ----------------
L = Lesson('B2-M26-L03', 'Hva skal til?: Zwischen Streitenden vermitteln',
           ['In einem Konflikt zwischen anderen vermitteln', 'Standpunkte neutral zusammenfassen und umformulieren', 'Mit Fragen zu einer Lösung führen (Hva skal til for at …?)'], 'B2-M26-L02')
L.rule('B2-mekling', 'Vermitteln: Umformulieren und lösungsorientiert fragen',
       ['Neutral zusammenfassen: Hvis jeg forstår deg riktig, er du opptatt av at … – Så for deg er det viktigste … – Det jeg hører, er at dere begge ønsker …',
        'Gemeinsamkeiten betonen: Dere er altså enige om at … – Begge ønsker egentlig det samme: …',
        'Lösungsorientiert fragen: Hva skal til for at du blir fornøyd? (Was braucht es, damit …) – Hva er viktigst for deg? – Hvilke alternativer ser dere? – Kan du leve med en slik løsning? (damit leben)',
        'Regeln aufstellen: La oss avtale at én snakker om gangen. – Prøv å beskrive hva du trenger, ikke hva den andre gjør galt.',
        'Abschluss: Da har vi kommet fram til at … – Hvordan følger vi opp dette? – Skal vi møtes igjen om en måned og se hvordan det går?'],
       table=(['Funktion', 'Ausdruck'], [['umformulieren', 'Hvis jeg forstår deg riktig, …'], ['Gemeinsames', 'Dere er altså enige om at …'], ['Bedürfnis', 'Hva er viktigst for deg?'], ['Bedingung', 'Hva skal til for at …?'], ['Akzeptanz', 'Kan du leve med det?'], ['Ergebnis', 'Da har vi kommet fram til at …']]),
       ex=[('Hvis jeg forstår deg riktig, er du mest opptatt av at det skal være stille etter klokka 22.', 'Wenn ich dich richtig verstehe, ist dir am wichtigsten, dass es nach 22 Uhr ruhig ist.'),
           ('Hva skal til for at dere kan bo ved siden av hverandre uten konflikt?', 'Was braucht es, damit ihr ohne Konflikt nebeneinander wohnen könnt?'),
           ('Kan du leve med at festene slutter klokka 23 i helgene?', 'Kannst du damit leben, dass die Feiern am Wochenende um 23 Uhr enden?')],
       mistakes=[('Hva skal til at du blir fornøyd?', 'Hva skal til for at du blir fornøyd?', 'skal til for at.'), ('Kan du leve av den løsningen?', 'Kan du leve med den løsningen?', 'leve med.')])
L.noun('mekler', 'm', 'Vermittler(in), Schlichter(in)', 'mekleren', 'meklere', 'meklerne', 'En nøytral mekler hjalp partene.', 'Ein neutraler Vermittler half den Parteien.')
L.mass('mekling', 'm', 'Schlichtung, Mediation', 'Saken ble løst gjennom mekling.', 'Die Sache wurde durch Mediation gelöst.')
L.noun('part', 'm', 'Partei (in einem Konflikt)', 'parten', 'parter', 'partene', 'Begge parter må bli hørt.', 'Beide Parteien müssen gehört werden.')
L.noun('standpunkt', 'n', 'Standpunkt', 'standpunktet', 'standpunkter', 'standpunktene', 'Jeg forstår standpunktet ditt.', 'Ich verstehe deinen Standpunkt.')
L.noun('alternativ', 'n', 'Alternative', 'alternativet', 'alternativer', 'alternativene', 'Hvilke alternativer ser dere?', 'Welche Alternativen seht ihr?')
L.adj('nøytral', 'neutral', 'nøytralt', 'nøytrale', 'Mekleren må være nøytral.', 'Der Vermittler muss neutral sein.')
L.phrase('være opptatt av', 'Wert legen auf, wichtig finden', 'Hun er opptatt av rettferdighet.', 'Gerechtigkeit ist ihr wichtig.')
L.verb('mekle', 'vermitteln, schlichten', 'mekler', 'meklet', 'har meklet', 'Rektor meklet mellom elevene.', 'Die Schulleiterin vermittelte zwischen den Schülern.')
L.verb('komme fram til', 'zu etwas gelangen', 'kommer fram til', 'kom fram til', 'har kommet fram til', 'Vi kom fram til en løsning.', 'Wir sind zu einer Lösung gekommen.')
L.phrase('skal til', 'nötig sein, brauchen', 'Hva skal til for at du blir fornøyd?', 'Was braucht es, damit du zufrieden bist?')
L.phrase('leve med', 'damit leben, akzeptieren', 'Det kan jeg leve med.', 'Damit kann ich leben.')
L.examples([('Det jeg hører, er at dere begge ønsker et godt naboskap.', 'Was ich höre, ist, dass ihr beide eine gute Nachbarschaft wollt.'),
            ('La oss avtale at én snakker om gangen.', 'Lasst uns vereinbaren, dass immer nur einer spricht.'),
            ('Prøv å beskrive hva du trenger, ikke hva den andre gjør galt.', 'Versuch zu beschreiben, was du brauchst, nicht was der andere falsch macht.'),
            ('Da har vi kommet fram til at hekken klippes to ganger i året.', 'Dann sind wir zu dem Ergebnis gekommen, dass die Hecke zweimal im Jahr geschnitten wird.'),
            ('Skal vi møtes igjen om en måned og se hvordan det går?', 'Sollen wir uns in einem Monat wieder treffen und schauen, wie es läuft?')])
L.dialog('Nabokonflikten', 'Die Vorsitzende der Wohnungsgenossenschaft vermittelt zwischen zwei Nachbarn wegen Lärm.', ('Styreleder', 'Nabo'), [
    ('A', 'Takk for at dere kom. La oss avtale at én snakker om gangen. Per, vil du begynne?', 'Danke, dass ihr gekommen seid. Lasst uns vereinbaren, dass immer nur einer spricht. Per, möchtest du anfangen?'),
    ('B', 'Jeg jobber tidlig og må sove klokka ti. Men nesten hver helg er det fest over meg til langt på natt.', 'Ich arbeite früh und muss um zehn schlafen. Aber fast jedes Wochenende ist über mir bis spät in die Nacht Party.'),
    ('A', 'Hvis jeg forstår deg riktig, er du mest opptatt av å få sove på hverdager. Stemmer det?', 'Wenn ich dich richtig verstehe, ist dir am wichtigsten, unter der Woche schlafen zu können. Stimmt das?'),
    ('B', 'Ja, og at helgefestene ikke varer hele natta.', 'Ja, und dass die Wochenendfeiern nicht die ganze Nacht dauern.'),
    ('A', 'Lise har sagt at hun gjerne vil kunne ha venner på besøk. Hva skal til for at dere begge kan leve med situasjonen?', 'Lise hat gesagt, dass sie gerne Freunde zu Besuch haben möchte. Was braucht es, damit ihr beide mit der Situation leben könnt?'),
    ('B', 'Hvis det er stille etter klokka 23 i helgene og hun sier fra på forhånd, kan jeg leve med det.', 'Wenn es am Wochenende nach 23 Uhr ruhig ist und sie vorher Bescheid sagt, kann ich damit leben.')])
L.cw('Hvis jeg forstår deg ___, er du opptatt av ro.', 'Wenn ich dich richtig verstehe, ist dir Ruhe wichtig.', ['riktig', 'rett', 'riktige'], 'riktig', 'B2-mekling')
L.cw('Hva skal til ___ at du blir fornøyd?', 'Was braucht es, damit du zufrieden bist?', ['for', 'til', 'om'], 'for', 'B2-mekling')
L.cw('Det kan jeg leve ___.', 'Damit kann ich leben.', ['med', 'av', 'for'], 'med', 'B2-mekling')
L.cw('Vi kom ___ til en løsning.', 'Wir sind zu einer Lösung gekommen.', ['fram', 'fra', 'opp'], 'fram', 'B2-mekling')
L.cw('Begge ___ må bli hørt.', 'Beide Parteien müssen gehört werden.', ['parter', 'partier', 'partene'], 'parter', 'B2-mekling')
L.cw('Hun er ___ av rettferdighet.', 'Gerechtigkeit ist ihr wichtig.', ['opptatt', 'opptatte', 'oppta'], 'opptatt', 'B2-mekling')
L.pick('Welche Äußerung ist für einen Vermittler am besten geeignet?', ['Det jeg hører, er at dere begge ønsker ro og orden.', 'Per har rett, Lise tar feil.', 'Dere er begge umulige.'], 'Det jeg hører, er at dere begge ønsker ro og orden.', prompt='Neutralität', rule='B2-mekling')
L.pick('Was bedeutet «Hva skal til for at …?»', ['Was braucht es, damit …?', 'Wohin soll das führen?', 'Was soll das?'], 'Was braucht es, damit …?', prompt='Bedeutung', rule='B2-mekling')
L.fix('Hva skal til at dere blir enige?', 'Hva skal til for at dere blir enige?', 'missing', 'skal til for at.', 'B2-mekling')
L.fix('Kan du leve av en slik løsning?', 'Kan du leve med en slik løsning?', 'preposition', 'leve med.', 'B2-mekling')
L.fix('Lise har feil, men hva mener du, Per?', 'Hva er viktigst for deg, Per?', 'style', 'Neutral bleiben.', 'B2-mekling')
L.tno('Ich verstehe deinen Standpunkt.', ['Jeg forstår standpunktet ditt.', 'Jeg forstår ditt standpunkt.'], 'B2-mekling')
L.tno('Welche Alternativen seht ihr?', ['Hvilke alternativer ser dere?'], 'B2-mekling')
L.tno('Lasst uns vereinbaren, dass immer nur einer spricht.', ['La oss avtale at én snakker om gangen.', 'La oss avtale at bare én snakker om gangen.'], 'B2-mekling')
L.tde('Prøv å beskrive hva du trenger, ikke hva den andre gjør galt.', ['Versuch zu beschreiben, was du brauchst, nicht was der andere falsch macht.'], 'B2-mekling')
L.word_in('Standpunkt', 'standpunkt', None, 'B2-mekling')
L.word_in('neutral', 'nøytral', None, 'B2-mekling')
L.word_in('Vermittler', 'mekler', None, 'B2-mekling')
L.cont('Hun bråker hele tiden, og jeg er lei!', 'Sie macht die ganze Zeit Lärm, und ich habe es satt!', ['Det høres slitsomt ut. Hva er det viktigste som må endre seg?', 'Ja, hun er forferdelig.', 'Det er ikke mitt problem.'], 'Det høres slitsomt ut. Hva er det viktigste som må endre seg?', rule='B2-mekling')
L.listen('Wann muss Per schlafen?', 'Jeg jobber tidlig og må sove klokka ti.', ['Um zehn Uhr', 'Um elf Uhr', 'Um Mitternacht'], 'Um zehn Uhr')
L.listen('Ab wann soll es am Wochenende ruhig sein?', 'Hvis det er stille etter klokka 23 i helgene, kan jeg leve med det.', ['Ab 23 Uhr', 'Ab 22 Uhr', 'Ab Mitternacht'], 'Ab 23 Uhr')
L.dict('Hva skal til for at dere kan bo ved siden av hverandre uten konflikt?', 'Was braucht es, damit ihr ohne Konflikt nebeneinander wohnen könnt?')
L.dict('Det jeg hører, er at dere begge ønsker et godt naboskap.', 'Was ich höre, ist, dass ihr beide eine gute Nachbarschaft wollt.')
L.retell('Fasse das Schlichtungsgespräch zwischen Per und Lise als neutrales Ergebnisprotokoll zusammen (60–80 Wörter): Problem, Bedürfnisse beider Seiten, Lösung, Nachverfolgung.',
         ['partene', 'opptatt av', 'kom fram til', 'leve med', 'følge opp'],
         'Partene, Per og Lise, møttes for å løse en konflikt om støy. Per jobber tidlig og er opptatt av å få sove på hverdager og at festene i helgene ikke varer hele natta. Lise ønsker å kunne ha venner på besøk. Partene kom fram til at det skal være stille etter klokka 23 i helgene, og at Lise sier fra på forhånd når hun skal ha gjester. Begge kan leve med løsningen. Styret følger opp med et nytt møte om en måned.',
         ['Neutral.', 'Bedürfnisse beider Seiten.', 'Ergebnis klar.'],
         text=['Jeg jobber tidlig og må sove klokka ti. Men nesten hver helg er det fest over meg til langt på natt.', 'Hvis jeg forstår deg riktig, er du mest opptatt av å få sove på hverdager.', 'Lise har sagt at hun gjerne vil kunne ha venner på besøk.', 'Hvis det er stille etter klokka 23 i helgene og hun sier fra på forhånd, kan jeg leve med det.'])
L.speak('Hva skal til for at dere begge kan leve med denne løsningen?', 'Was braucht es, damit ihr beide mit dieser Lösung leben könnt?')
L.save()
