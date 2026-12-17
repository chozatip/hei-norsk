import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Antonyme durch Wortbildung ----------------
L = Lesson('B2-M10-L01', 'Lykkelig – ulykkelig: Gegensätze bilden',
           ['Antonyme mit u-, mis-, -løs und ikke- bilden', 'Untertreibung (Litotes) mit «lite» und «ikke u-» verstehen', 'Gegensatzpaare im Wortschatz systematisch lernen'], 'B2-M09-L03')
L.rule('B2-antonym-prefiks', 'Gegensätze durch Präfixe und Suffixe',
       ['u- (= un-): lykkelig → ulykkelig, mulig → umulig, vanlig → uvanlig, rettferdig → urettferdig, enig → uenig.',
        'mis- (= miss-, falsch): forstå → misforstå, fornøyd → misfornøyd, bruke → misbruke, tillit → mistillit.',
        '-løs (= -los) vs. -full / -som: håpløs ↔ håpefull, hjelpeløs ↔ hjelpsom, arbeidsløs (arbeitslos), meningsløs ↔ meningsfull.',
        'ikke- vor Substantiven: ikke-røyker (Nichtraucher), ikke-medlem.',
        'Litotes (verneinte Untertreibung): «ikke uvanlig» = ziemlich häufig; «lite sannsynlig» = unwahrscheinlich; «ikke ubetydelig» = ziemlich bedeutend. Typisch in Nachrichten und Behördensprache.',
        'Nicht jedes Wort nimmt u-: «ugod» gibt es nicht – man sagt dårlig. Lerne die Paare.'],
       table=(['Wort', 'Gegenteil', 'Deutsch'], [['lykkelig', 'ulykkelig', 'glücklich – unglücklich'], ['fornøyd', 'misfornøyd', 'zufrieden – unzufrieden'], ['håpefull', 'håpløs', 'hoffnungsvoll – hoffnungslos'], ['hjelpsom', 'hjelpeløs', 'hilfsbereit – hilflos'], ['sannsynlig', 'lite sannsynlig', 'wahrscheinlich – unwahrscheinlich'], ['røyker', 'ikke-røyker', 'Raucher – Nichtraucher']]),
       ex=[('Mange er misfornøyde med det nye systemet.', 'Viele sind mit dem neuen System unzufrieden.'),
           ('Det er ikke uvanlig at det snør i mai i Tromsø.', 'Es ist nicht ungewöhnlich, dass es im Mai in Tromsø schneit.'),
           ('Situasjonen virket håpløs.', 'Die Situation wirkte hoffnungslos.')],
       mistakes=[('Han er ufornøyd.', 'Han er misfornøyd.', 'Unzufrieden: misfornøyd.'), ('Hun er veldig hjelpeløs og hjelper alle. (gemeint: hilfsbereit)', 'Hun er veldig hjelpsom og hjelper alle.', 'hjelpsom = hilfsbereit.')])
L.adj('ulykkelig', 'unglücklich', 'ulykkelig', 'ulykkelige', 'Han var ulykkelig forelsket.', 'Er war unglücklich verliebt.')
L.adj('misfornøyd', 'unzufrieden', 'misfornøyd', 'misfornøyde', 'Kundene er misfornøyde.', 'Die Kunden sind unzufrieden.')
L.adj('håpløs', 'hoffnungslos', 'håpløst', 'håpløse', 'Det er et håpløst tilfelle.', 'Das ist ein hoffnungsloser Fall.')
L.adj('håpefull', 'hoffnungsvoll', 'håpefullt', 'håpefulle', 'Vi er håpefulle.', 'Wir sind hoffnungsvoll.')
L.adj('hjelpeløs', 'hilflos', 'hjelpeløst', 'hjelpeløse', 'Jeg følte meg hjelpeløs.', 'Ich fühlte mich hilflos.')
L.adj('urettferdig', 'ungerecht', 'urettferdig', 'urettferdige', 'Det er urettferdig!', 'Das ist ungerecht!')
L.adj('meningsløs', 'sinnlos', 'meningsløst', 'meningsløse', 'Det føles meningsløst.', 'Es fühlt sich sinnlos an.')
L.verb('misforstå', 'missverstehen', 'misforstår', 'misforsto', 'har misforstått', 'Du har misforstått meg.', 'Du hast mich missverstanden.')
L.verb('misbruke', 'missbrauchen', 'misbruker', 'misbrukte', 'har misbrukt', 'Han misbrukte tilliten hennes.', 'Er missbrauchte ihr Vertrauen.')
L.mass('mistillit', 'm', 'Misstrauen', 'Det er stor mistillit til politikerne.', 'Es gibt großes Misstrauen gegenüber den Politikern.')
L.examples([('Det er lite sannsynlig at vi vinner.', 'Es ist unwahrscheinlich, dass wir gewinnen.'),
            ('Kostnadene var ikke ubetydelige.', 'Die Kosten waren nicht unerheblich.'),
            ('Beklager, jeg misforsto spørsmålet.', 'Entschuldigung, ich habe die Frage missverstanden.'),
            ('Restauranten er bare for ikke-røykere.', 'Das Restaurant ist nur für Nichtraucher.'),
            ('Det var en urettferdig dom.', 'Es war ein ungerechtes Urteil.')])
L.reading('Leserbrev: Busstilbudet', [('Jeg er svært misfornøyd med det nye busstilbudet i bydelen vår.', 'Ich bin sehr unzufrieden mit dem neuen Busangebot in unserem Stadtteil.'),
                                      ('Det er ikke uvanlig at bussen er en halvtime forsinket.', 'Es ist nicht ungewöhnlich, dass der Bus eine halbe Stunde Verspätung hat.'),
                                      ('Eldre og funksjonshemmede står hjelpeløse i kulda.', 'Ältere und Menschen mit Behinderung stehen hilflos in der Kälte.'),
                                      ('Det føles urettferdig at vi betaler mer for et dårligere tilbud.', 'Es fühlt sich ungerecht an, dass wir mehr für ein schlechteres Angebot zahlen.'),
                                      ('Jeg er likevel håpefull: Kanskje lytter politikerne denne gangen.', 'Ich bin trotzdem hoffnungsvoll: Vielleicht hören die Politiker diesmal zu.')],
          [('Womit ist die Person unzufrieden?', ['Mit dem Busangebot', 'Mit den Straßen', 'Mit den Steuern'], 'Mit dem Busangebot'),
           ('Was bedeutet «ikke uvanlig» hier?', ['Es kommt oft vor.', 'Es kommt nie vor.', 'Es ist neu.'], 'Es kommt oft vor.'),
           ('Wie endet der Brief?', ['Hoffnungsvoll', 'Wütend', 'Hoffnungslos'], 'Hoffnungsvoll')])
L.cw('Kundene er ___ med servicen.', 'Die Kunden sind unzufrieden mit dem Service.', ['misfornøyde', 'ufornøyde', 'ikke-fornøyde'], 'misfornøyde', 'B2-antonym-prefiks')
L.cw('Du har ___ meg.', 'Du hast mich missverstanden.', ['misforstått', 'uforstått', 'ikke-forstått'], 'misforstått', 'B2-antonym-prefiks')
L.cw('Det er ___ sannsynlig at det regner.', 'Es ist unwahrscheinlich, dass es regnet.', ['lite', 'u', 'mis'], 'lite', 'B2-antonym-prefiks')
L.cw('Situasjonen virket ___.', 'Die Situation wirkte hoffnungslos.', ['håpløs', 'uhåpefull', 'mishåpefull'], 'håpløs', 'B2-antonym-prefiks')
L.cw('Hun er veldig ___ og hjelper alle.', 'Sie ist sehr hilfsbereit und hilft allen.', ['hjelpsom', 'hjelpeløs', 'uhjelpsom'], 'hjelpsom', 'B2-antonym-prefiks')
L.cw('Det er stor ___ til politikerne.', 'Es gibt großes Misstrauen gegenüber den Politikern.', ['mistillit', 'utillit', 'tillitløs'], 'mistillit', 'B2-antonym-prefiks')
L.word_in('Gegenteil von «rettferdig»', 'urettferdig', 'u-', 'B2-antonym-prefiks')
L.word_in('Gegenteil von «meningsfull»', 'meningsløs', '-løs', 'B2-antonym-prefiks')
L.word_in('Gegenteil von «enig»', 'uenig', 'u-', 'B2-antonym-prefiks')
L.pick('Was bedeutet «Kostnadene var ikke ubetydelige»?', ['Die Kosten waren ziemlich hoch.', 'Die Kosten waren niedrig.', 'Es gab keine Kosten.'], 'Die Kosten waren ziemlich hoch.', prompt='Litotes', rule='B2-antonym-prefiks')
L.fix('Jeg er ufornøyd med resultatet.', 'Jeg er misfornøyd med resultatet.', 'word', 'misfornøyd.', 'B2-antonym-prefiks')
L.fix('Han er arbeidsfull og leter etter jobb.', ['Han er arbeidsløs og leter etter jobb.', 'Han er arbeidsledig og leter etter jobb.'], 'word', 'arbeitslos: arbeidsløs/arbeidsledig.', 'B2-antonym-prefiks')
L.fix('Maten var ugod.', 'Maten var dårlig.', 'word', '«ugod» gibt es nicht.', 'B2-antonym-prefiks')
L.tno('Ich fühlte mich hilflos.', ['Jeg følte meg hjelpeløs.'], 'B2-antonym-prefiks')
L.tno('Das ist ungerecht!', ['Det er urettferdig!'], 'B2-antonym-prefiks')
L.tno('Es ist nicht ungewöhnlich.', ['Det er ikke uvanlig.'], 'B2-antonym-prefiks')
L.tde('Kostnadene var ikke ubetydelige.', ['Die Kosten waren nicht unerheblich.', 'Die Kosten waren nicht unbedeutend.'], 'B2-antonym-prefiks')
L.listen('Wie oft hat der Bus Verspätung?', 'Det er ikke uvanlig at bussen er en halvtime forsinket.', ['Ziemlich oft', 'Nie', 'Einmal im Jahr'], 'Ziemlich oft')
L.listen('Wie fühlt sich die Person am Ende?', 'Jeg er likevel håpefull.', ['Hoffnungsvoll', 'Hilflos', 'Unglücklich'], 'Hoffnungsvoll')
L.dict('Mange er misfornøyde med det nye systemet.', 'Viele sind mit dem neuen System unzufrieden.')
L.dict('Det er lite sannsynlig at vi rekker det.', 'Es ist unwahrscheinlich, dass wir es schaffen.')
L.letter('Schreibe einen Leserbrief (80–100 Wörter) über etwas, womit du unzufrieden bist (Straßen, Öffnungszeiten, Lärm …). Benutze mindestens fünf Antonyme mit u-, mis-, -løs und eine Litotes (ikke uvanlig, lite sannsynlig, ikke ubetydelig).',
         ['misfornøyd', 'urettferdig', 'håpløs', 'ikke uvanlig', 'lite sannsynlig'],
         'Jeg er svært misfornøyd med veiene i kommunen vår. Hullene i asfalten blir større for hver vinter, og det er ikke uvanlig at bilister må bytte dekk etter å ha kjørt i et hull. Som syklist føler jeg meg ofte hjelpeløs i trafikken. Det er urettferdig at vi betaler høye skatter, men får så lite igjen. Kommunen sier at det er lite sannsynlig at veiene blir reparert i år. Det høres håpløst ut. Jeg håper politikerne ikke misforstår meg: Dette handler om sikkerhet, ikke om komfort.',
         ['Fünf Antonyme.', 'Eine Litotes.', 'Leserbriefstil.'], minWords=80)
L.speak('Jeg er ikke misfornøyd, men det er lite sannsynlig at jeg kommer tilbake.', 'Ich bin nicht unzufrieden, aber es ist unwahrscheinlich, dass ich zurückkomme.')
L.save()

# ---------------- L02 Polysemie bei Verben ----------------
L = Lesson('B2-M10-L02', 'Ta, slå, holde: Verben mit vielen Bedeutungen',
           ['Häufige mehrdeutige Verben in festen Verbindungen verstehen', 'Die richtige Bedeutung aus dem Kontext erschließen', 'Feste Verbindungen mit ta, slå, holde und gå aktiv verwenden'], 'B2-M10-L01')
L.rule('B2-polysemi', 'Ein Verb – viele Bedeutungen',
       ['ta: ta bussen (den Bus nehmen) – ta feil (sich irren) – ta det rolig (es ruhig angehen) – ta seg av (sich kümmern um) – ta opp (ansprechen; aufnehmen) – ta igjen (einholen).',
        'slå: slå (schlagen) – slå på/av (einschalten/ausschalten) – slå opp (nachschlagen; Schluss machen) – slå seg ned (sich niederlassen) – slå til (zuschlagen, ein Angebot annehmen).',
        'holde: holde (halten) – holde på med (beschäftigt sein mit) – holde ut (aushalten) – holde med (zustimmen; unterstützen, Sport) – holde seg (sich halten, bleiben).',
        'gå: gå (gehen) – gå ut på (hinauslaufen auf) – gå an (möglich sein: Det går ikke an!) – gå ut (ablaufen: Fristen går ut) – gå opp for (klar werden: Det gikk opp for meg).',
        'Tipp: Die Partikel entscheidet oft über die Bedeutung. Lerne immer Verb + Partikel + Beispielsatz.'],
       table=(['Verbindung', 'Deutsch'], [['ta feil', 'sich irren'], ['ta opp', 'ansprechen'], ['slå opp (med noen)', 'Schluss machen'], ['slå seg ned', 'sich niederlassen'], ['holde ut', 'aushalten'], ['holde med', 'zustimmen; Fan sein von'], ['det går ikke an', 'das geht nicht'], ['det gikk opp for meg', 'mir wurde klar']]),
       ex=[('Du tar feil – møtet er i morgen.', 'Du irrst dich – die Besprechung ist morgen.'),
           ('Jeg holder ikke ut denne støyen lenger!', 'Ich halte diesen Lärm nicht mehr aus!'),
           ('Plutselig gikk det opp for meg at jeg hadde glemt passet.', 'Plötzlich wurde mir klar, dass ich den Pass vergessen hatte.')],
       mistakes=[('Jeg tar en feil.', 'Jeg tar feil.', 'ta feil ohne Artikel.'), ('Hun slo opp i ordboka med ham.', 'Hun slo opp med ham.', 'Zwei Bedeutungen nicht mischen.')])
L.phrase('ta feil', 'sich irren', 'Beklager, jeg tok feil.', 'Entschuldigung, ich habe mich geirrt.')
L.phrase('ta opp', 'ansprechen; aufnehmen', 'Jeg vil ta opp et problem.', 'Ich möchte ein Problem ansprechen.')
L.phrase('ta seg av', 'sich kümmern um', 'Hvem tar seg av hunden?', 'Wer kümmert sich um den Hund?')
L.phrase('slå opp', 'nachschlagen; Schluss machen', 'Hun slo opp med kjæresten.', 'Sie hat mit ihrem Freund Schluss gemacht.')
L.phrase('slå seg ned', 'sich niederlassen', 'De slo seg ned i Ålesund.', 'Sie ließen sich in Ålesund nieder.')
L.phrase('holde ut', 'aushalten', 'Jeg holder ikke ut mer!', 'Ich halte es nicht mehr aus!')
L.phrase('holde med', 'zustimmen; Fan sein von', 'Jeg holder med Rosenborg.', 'Ich bin Rosenborg-Fan.')
L.phrase('gå an', 'möglich sein, angehen', 'Det går ikke an å parkere her.', 'Hier zu parken, geht nicht.')
L.phrase('gå opp for', 'klar werden', 'Det gikk opp for meg at hun hadde rett.', 'Mir wurde klar, dass sie recht hatte.')
L.phrase('slå til', 'zuschlagen (Angebot)', 'Tilbudet var så godt at vi slo til.', 'Das Angebot war so gut, dass wir zugeschlagen haben.')
L.examples([('Kan du ta deg av barna i kveld?', 'Kannst du dich heute Abend um die Kinder kümmern?'),
            ('Slå opp ordet i ordboka.', 'Schlag das Wort im Wörterbuch nach.'),
            ('Hva holder du på med?', 'Womit bist du gerade beschäftigt?'),
            ('Fristen går ut på fredag.', 'Die Frist läuft am Freitag ab.'),
            ('Det går ikke an å behandle folk sånn!', 'So kann man Leute nicht behandeln!')])
L.dialog('På pauserommet', 'Zwei Kolleginnen in der Kaffeepause.', ('Kari', 'Nina'), [
    ('A', 'Hva holder du på med for tiden?', 'Womit bist du zurzeit beschäftigt?'),
    ('B', 'Jeg prøver å holde ut til ferien. Den nye sjefen er umulig.', 'Ich versuche, bis zum Urlaub durchzuhalten. Der neue Chef ist unmöglich.'),
    ('A', 'Har du tatt det opp med ham?', 'Hast du das mit ihm angesprochen?'),
    ('B', 'Nei, men det gikk opp for meg i går at jeg må gjøre det.', 'Nein, aber gestern wurde mir klar, dass ich es tun muss.'),
    ('A', 'Ta det rolig, men ikke vent for lenge. Det går ikke an å ha det sånn.', 'Bleib ruhig, aber warte nicht zu lange. So kann es nicht weitergehen.'),
    ('B', 'Du har rett. Jeg holder med deg.', 'Du hast recht. Ich stimme dir zu.')])
L.cw('Du ___ feil – møtet er i morgen.', 'Du irrst dich – die Besprechung ist morgen.', ['tar', 'gjør', 'har'], 'tar', 'B2-polysemi')
L.cw('Jeg holder ikke ___ denne støyen!', 'Ich halte diesen Lärm nicht aus!', ['ut', 'med', 'på'], 'ut', 'B2-polysemi')
L.cw('Hun slo ___ med kjæresten.', 'Sie hat mit ihrem Freund Schluss gemacht.', ['opp', 'av', 'til'], 'opp', 'B2-polysemi')
L.cw('Det gikk ___ for meg at jeg hadde glemt passet.', 'Mir wurde klar, dass ich den Pass vergessen hatte.', ['opp', 'an', 'ut'], 'opp', 'B2-polysemi')
L.cw('Hvem tar seg ___ hunden?', 'Wer kümmert sich um den Hund?', ['av', 'om', 'til'], 'av', 'B2-polysemi')
L.cw('Det går ikke ___ å parkere her.', 'Hier zu parken, geht nicht.', ['an', 'ut', 'opp'], 'an', 'B2-polysemi')
L.pick('Was bedeutet «De slo seg ned i Bodø»?', ['Sie ließen sich in Bodø nieder.', 'Sie schlugen sich in Bodø.', 'Sie fielen in Bodø hin.'], 'Sie ließen sich in Bodø nieder.', prompt='Bedeutung', rule='B2-polysemi')
L.pick('Was bedeutet «Jeg holder med Brann»?', ['Ich bin Fan von Brann.', 'Ich halte einen Brand.', 'Ich arbeite bei Brann.'], 'Ich bin Fan von Brann.', prompt='Bedeutung', rule='B2-polysemi')
L.pick('Was bedeutet «Fristen går ut i morgen»?', ['Die Frist läuft morgen ab.', 'Die Frist geht morgen spazieren.', 'Die Frist beginnt morgen.'], 'Die Frist läuft morgen ab.', prompt='Bedeutung', rule='B2-polysemi')
L.fix('Beklager, jeg tok en feil.', 'Beklager, jeg tok feil.', 'extra', 'ta feil ohne Artikel.', 'B2-polysemi')
L.fix('Kan du ta deg om barna?', 'Kan du ta deg av barna?', 'preposition', 'ta seg av.', 'B2-polysemi')
L.fix('Jeg holder ikke av mer!', 'Jeg holder ikke ut mer!', 'preposition', 'aushalten: holde ut.', 'B2-polysemi')
L.tno('Ich möchte ein Problem ansprechen.', ['Jeg vil ta opp et problem.', 'Jeg vil gjerne ta opp et problem.'], 'B2-polysemi')
L.tno('Womit bist du gerade beschäftigt?', ['Hva holder du på med?'], 'B2-polysemi')
L.tno('Das Angebot war so gut, dass wir zugeschlagen haben.', ['Tilbudet var så godt at vi slo til.'], 'B2-polysemi')
L.tde('Det går ikke an å behandle folk sånn!', ['So kann man Leute nicht behandeln!', 'Man kann Leute nicht so behandeln!'], 'B2-polysemi')
L.word_in('sich irren', 'ta feil', None, 'B2-polysemi')
L.word_in('aushalten', 'holde ut', None, 'B2-polysemi')
L.word_in('sich niederlassen', 'slå seg ned', None, 'B2-polysemi')
L.listen('Was versucht Nina?', 'Jeg prøver å holde ut til ferien.', ['Bis zum Urlaub durchzuhalten', 'Einen neuen Job zu finden', 'Den Chef zu überzeugen'], 'Bis zum Urlaub durchzuhalten')
L.listen('Was wurde Nina gestern klar?', 'I går gikk det opp for meg at jeg må snakke med ham.', ['Dass sie mit dem Chef reden muss', 'Dass sie kündigen muss', 'Dass sie Urlaub braucht'], 'Dass sie mit dem Chef reden muss')
L.dict('Plutselig gikk det opp for meg at jeg tok feil.', 'Plötzlich wurde mir klar, dass ich mich geirrt hatte.')
L.dict('Kan du ta deg av hunden i helgen?', 'Kannst du dich am Wochenende um den Hund kümmern?')
L.open('Schreibe zu jeder Verbindung einen eigenen Satz, der die Bedeutung klar macht: ta feil, ta opp, slå opp (Wörterbuch), slå opp (Beziehung), holde ut, gå an, gå opp for.',
       ['ta feil', 'ta opp', 'slå opp', 'holde ut', 'gå an', 'gå opp for'],
       'Jeg trodde det var tirsdag, men jeg tok feil. – På møtet tok jeg opp problemet med parkeringen. – Jeg slo opp ordet i ordboka. – Etter tre år slo hun opp med ham. – Jeg holder ikke ut varmen i Spania. – Det går ikke an å komme så sent. – Det gikk opp for meg at jeg hadde glemt bursdagen hennes.',
       ['Sieben korrekte Sätze.', 'Bedeutung klar erkennbar.'])
L.speak('Det gikk opp for meg at jeg tok feil, så jeg tok det opp med sjefen.', 'Mir wurde klar, dass ich mich geirrt hatte, also sprach ich es beim Chef an.')
L.save()

# ---------------- L03 Homonyme und falsche Freunde ----------------
L = Lesson('B2-M10-L03', 'Rar, snill, gift: falsche Freunde',
           ['Häufige falsche Freunde zwischen Deutsch und Norwegisch erkennen', 'Homonyme (gleiche Form, andere Bedeutung) aus dem Kontext verstehen', 'Peinliche Missverständnisse vermeiden'], 'B2-M10-L02')
L.rule('B2-homonym', 'Falsche Freunde und Homonyme',
       ['Falsche Freunde (Deutsch ≠ Norwegisch): rar = seltsam (nicht: selten → sjelden); snill = nett, lieb (nicht: schnell → rask); slem = gemein, böse (nicht: schlimm → ille); fersk = frisch; gift = verheiratet (aber auch: Gift; giftig = giftig).',
        'Weitere: frisk = gesund (nicht: frisch → fersk) – fast = fest, fixiert (Bordet står fast); das deutsche «fast» = nesten – ille = schlimm.',
        'Homonyme (gleiche Schreibung, andere Bedeutung): tak (Dach / Griff), vår (Frühling / unser), fly (Flugzeug / fliehen), lyse (leuchten / hell, Plural), rett (Gericht, Speise / richtig / Recht), lag (Mannschaft / Schicht).',
        'Der Kontext klärt die Bedeutung: «Taket lekker» (Dach) – «Jeg fikk ikke tak i ham» (erreichen). «Vår er min favorittårstid» – «vår hund».',
        'Tipp: Wenn ein norwegisches Wort genau wie ein deutsches aussieht, prüfe die Bedeutung lieber zweimal.'],
       table=(['Norwegisch', 'heißt', 'nicht'], [['rar', 'seltsam', 'selten (sjelden)'], ['snill', 'nett, lieb', 'schnell (rask)'], ['slem', 'gemein', 'schlimm (ille)'], ['frisk', 'gesund', 'frisch (fersk)'], ['fast', 'fest', 'fast (nesten)'], ['gift', 'verheiratet; Gift', '–']]),
       ex=[('Han er litt rar, men veldig snill.', 'Er ist etwas seltsam, aber sehr nett.'),
           ('Er du frisk igjen?', 'Bist du wieder gesund?'),
           ('Vi har vært gift i tjue år.', 'Wir sind seit zwanzig Jahren verheiratet.')],
       mistakes=[('Bussen var veldig snill i dag. (gemeint: schnell)', 'Bussen var veldig rask i dag.', 'schnell = rask.'), ('Brødet er friskt. (gemeint: frisch)', 'Brødet er ferskt.', 'frisch = fersk.'), ('Jeg er fast ferdig. (gemeint: fast)', 'Jeg er nesten ferdig.', 'fast = nesten.')])
L.adj('rar', 'seltsam, komisch', 'rart', 'rare', 'For en rar lyd!', 'Was für ein seltsames Geräusch!')
L.adj('slem', 'gemein, böse', 'slemt', 'slemme', 'Ikke vær slem mot broren din!', 'Sei nicht gemein zu deinem Bruder!')
L.adj('frisk', 'gesund', 'friskt', 'friske', 'Er du frisk nå?', 'Bist du jetzt gesund?')
L.adj('fersk', 'frisch', 'ferskt', 'ferske', 'Vi kjøpte fersk fisk.', 'Wir kauften frischen Fisch.')
L.adj('giftig', 'giftig', 'giftig', 'giftige', 'Soppen er giftig.', 'Der Pilz ist giftig.')
L.adj('ille', 'schlimm', 'ille', 'ille', 'Det var ikke så ille.', 'Es war nicht so schlimm.')
L.word('sjelden', 'selten', 'adv', 'Vi ser hverandre sjelden.', 'Wir sehen uns selten.')
L.word('nesten', 'fast, beinahe', 'adv', 'Jeg er nesten ferdig.', 'Ich bin fast fertig.')
L.noun('rett', 'm', 'Gericht, Speise', 'retten', 'retter', 'rettene', 'Fårikål er en norsk rett.', 'Fårikål ist ein norwegisches Gericht.')
L.noun('lag', 'n', 'Mannschaft; Schicht', 'laget', 'lag', 'lagene', 'Laget vant kampen.', 'Die Mannschaft gewann das Spiel.')
L.examples([('Det er rart at hun ikke har ringt.', 'Es ist seltsam, dass sie nicht angerufen hat.'),
            ('Barna har vært veldig snille i dag.', 'Die Kinder waren heute sehr lieb.'),
            ('Det er sjelden vi får så fint vær.', 'Wir haben selten so schönes Wetter.'),
            ('Vi fikk fersk fisk rett fra båten.', 'Wir bekamen frischen Fisch direkt vom Boot.'),
            ('Flyet til Bergen bruker en time, men toget bruker sju.', 'Das Flugzeug nach Bergen braucht eine Stunde, aber der Zug sieben.')])
L.reading('Misforståelser', [('Da Thomas kom til Norge, sa han til vertinnen: – Maten er veldig rar!', 'Als Thomas nach Norwegen kam, sagte er zur Gastgeberin: – Das Essen ist sehr seltsam!'),
                             ('Han mente at den var sjelden og spesiell, men hun ble fornærmet.', 'Er meinte, dass es selten und besonders sei, aber sie war beleidigt.'),
                             ('Neste dag fortalte han at sjefen hans var veldig snill – han mente at han jobbet raskt.', 'Am nächsten Tag erzählte er, dass sein Chef sehr nett sei – er meinte, dass er schnell arbeite.'),
                             ('Og da kollegaen var syk, spurte Thomas om hun var fersk igjen.', 'Und als die Kollegin krank war, fragte Thomas, ob sie wieder «frisch» (gemeint: gesund) sei.'),
                             ('Nå ler de alle av det. Thomas sier: – Falske venner er de verste vennene!', 'Jetzt lachen alle darüber. Thomas sagt: – Falsche Freunde sind die schlimmsten Freunde!')],
          [('Was wollte Thomas über das Essen sagen?', ['Dass es selten und besonders ist', 'Dass es schlecht ist', 'Dass es kalt ist'], 'Dass es selten und besonders ist'),
           ('Was meinte er mit «snill» über den Chef?', ['Dass er schnell arbeitet', 'Dass er nett ist', 'Dass er streng ist'], 'Dass er schnell arbeitet'),
           ('Welches Wort hätte er für «gesund» benutzen müssen?', ['frisk', 'fersk', 'snill'], 'frisk')])
L.cw('Han er litt ___, men veldig hyggelig.', 'Er ist etwas seltsam, aber sehr freundlich.', ['rar', 'sjelden', 'snill'], 'rar', 'B2-homonym')
L.cw('Vi ser hverandre ___.', 'Wir sehen uns selten.', ['sjelden', 'rart', 'rar'], 'sjelden', 'B2-homonym')
L.cw('Er du ___ igjen etter influensaen?', 'Bist du nach der Grippe wieder gesund?', ['frisk', 'fersk', 'fast'], 'frisk', 'B2-homonym')
L.cw('Vi kjøpte ___ brød.', 'Wir kauften frisches Brot.', ['ferskt', 'friskt', 'snilt'], 'ferskt', 'B2-homonym')
L.cw('Jeg er ___ ferdig.', 'Ich bin fast fertig.', ['nesten', 'fast', 'snart'], 'nesten', 'B2-homonym')
L.cw('Det var ikke så ___.', 'Es war nicht so schlimm.', ['ille', 'slemt', 'slem'], 'ille', 'B2-homonym')
L.pick('Was bedeutet «Taket lekker»?', ['Das Dach ist undicht.', 'Der Griff ist kaputt.', 'Der Dank ist groß.'], 'Das Dach ist undicht.', prompt='Homonym', rule='B2-homonym')
L.pick('Was bedeutet «vår» in «Vår er fin i Norge»?', ['Frühling', 'unser', 'wahr'], 'Frühling', prompt='Homonym', rule='B2-homonym')
L.pick('Was bedeutet «Hun er gift»?', ['Sie ist verheiratet.', 'Sie ist giftig.', 'Sie ist begabt.'], 'Sie ist verheiratet.', prompt='Falscher Freund', rule='B2-homonym')
L.fix('Toget var veldig snilt i dag. (gemeint: schnell)', 'Toget var veldig raskt i dag.', 'word', 'schnell = rask.', 'B2-homonym')
L.fix('Fisken er frisk fra i dag.', 'Fisken er fersk fra i dag.', 'word', 'frisch = fersk.', 'B2-homonym')
L.fix('Det skjer rart at vi ser nordlys her.', 'Det skjer sjelden at vi ser nordlys her.', 'word', 'selten = sjelden.', 'B2-homonym')
L.tno('Was für ein seltsames Geräusch!', ['For en rar lyd!', 'Hvilken rar lyd!'], 'B2-homonym')
L.tno('Sei nicht gemein zu deiner Schwester!', ['Ikke vær slem mot søsteren din!', 'Ikke vær slem mot søstera di!'], 'B2-homonym')
L.tno('Wir sind seit zehn Jahren verheiratet.', ['Vi har vært gift i ti år.'], 'B2-homonym')
L.tde('Barna har vært veldig snille i dag.', ['Die Kinder waren heute sehr lieb.', 'Die Kinder waren heute sehr brav.'], 'B2-homonym')
L.word_in('selten', 'sjelden', None, 'B2-homonym')
L.word_in('gesund', 'frisk', None, 'B2-homonym')
L.word_in('frisch (Lebensmittel)', 'fersk', None, 'B2-homonym')
L.listen('Wie fand Thomas das Essen (laut Gastgeberin)?', 'Maten er veldig rar!', ['Seltsam', 'Selten', 'Lecker'], 'Seltsam')
L.listen('Was sagt Thomas am Ende?', 'Falske venner er de verste vennene!', ['Falsche Freunde sind die schlimmsten Freunde.', 'Freunde sind wichtig.', 'Er hat keine Freunde.'], 'Falsche Freunde sind die schlimmsten Freunde.')
L.dict('Han er litt rar, men veldig snill.', 'Er ist etwas seltsam, aber sehr nett.')
L.dict('Vi kjøpte fersk fisk rett fra båten.', 'Wir kauften frischen Fisch direkt vom Boot.')
L.open('Schreibe 6 Sätze, die jeweils ein Paar falscher Freunde richtig verwenden: rar/sjelden, snill/rask, frisk/fersk, slem/ille, fast/nesten, gift (verheiratet).',
       ['rar', 'sjelden', 'snill', 'rask', 'frisk', 'fersk', 'slem', 'ille', 'nesten', 'gift'],
       '1. Det er rart at vi så sjelden ser hverandre. 2. Naboen er snill, og han sykler veldig raskt. 3. Jeg er frisk igjen og har kjøpt ferske jordbær. 4. Katten var slem mot hunden, men det var ikke så ille. 5. Bordet står fast, og jeg er nesten ferdig. 6. Søsteren min er gift med en nordmann.',
       ['Alle Paare korrekt.', 'Sinnvolle Sätze.'])
L.speak('Han er litt rar, men snill, og vi ser ham sjelden.', 'Er ist etwas seltsam, aber nett, und wir sehen ihn selten.')
L.save()
