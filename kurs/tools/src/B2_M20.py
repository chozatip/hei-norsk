import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Wirtschaft in den Nachrichten ----------------
L = Lesson('B2-M20-L01', 'Renten og kronekursen: Wirtschaftsnachrichten',
           ['Wirtschaftsnachrichten über Zinsen, Inflation und Wechselkurs verstehen', 'Ursache-Wirkungs-Ketten in der Wirtschaft beschreiben', 'Die Rolle von Norges Bank und dem Ölfonds erklären'], 'B2-M19-L03')
L.rule('B2-okonomi-kjede', 'Wirtschaftliche Zusammenhänge beschreiben',
       ['Ursache → Wirkung: fører til (führt zu), medfører (bringt mit sich), gir (ergibt), resulterer i, slår ut i (schlägt sich nieder in).',
        'Wirkung ← Ursache: som følge av (infolge), på grunn av, skyldes (ist zurückzuführen auf), henger sammen med.',
        'Ketten bilden: Høy prisvekst fører til at Norges Bank setter opp renten. Det medfører høyere boliglånsrenter, som igjen gir lavere forbruk.',
        'Zentrale Begriffe: renten / styringsrenten (Leitzins), prisvekst = inflasjon, kronekursen (Wechselkurs), statsbudsjettet, oljefondet (offiziell: Statens pensjonsfond utland), arbeidsledighet, konjunktur (Konjunktur), lavkonjunktur / høykonjunktur.',
        'Norges Bank er sentralbanken. Målet er en prisvekst på rundt 2 prosent. Handlingsregelen bestemmer hvor mye av oljefondet staten kan bruke hvert år (rund 3 prosent).',
        'Zinsen: sette opp / heve renten (erhöhen) – sette ned / senke renten – holde renten uendret.'],
       table=(['Ausdruck', 'Deutsch'], [['fører til at …', 'führt dazu, dass …'], ['medfører', 'bringt mit sich'], ['som følge av', 'infolge'], ['sette opp renten', 'den Zins erhöhen'], ['holde renten uendret', 'den Zins unverändert lassen'], ['svak krone', 'schwache Krone']]),
       ex=[('Norges Bank satte opp styringsrenten til 4,5 prosent.', 'Norges Bank erhöhte den Leitzins auf 4,5 Prozent.'),
           ('En svak krone fører til at importvarer blir dyrere.', 'Eine schwache Krone führt dazu, dass Importwaren teurer werden.'),
           ('Som følge av høyere renter falt boligprisene.', 'Infolge höherer Zinsen fielen die Wohnungspreise.')],
       mistakes=[('Det fører at prisene stiger.', 'Det fører til at prisene stiger.', 'føre til at.'), ('Som følge for krigen …', 'Som følge av krigen …', 'som følge av.')])
L.mass('rente', 'm', 'Zins(en)', 'Renten er høy for tiden.', 'Der Zins ist derzeit hoch.')
L.mass('prisvekst', 'm', 'Preissteigerung, Inflation', 'Prisveksten var 4 prosent i fjor.', 'Die Preissteigerung lag letztes Jahr bei 4 Prozent.')
L.mass('arbeidsledighet', 'm', 'Arbeitslosigkeit', 'Arbeidsledigheten er lav i Norge.', 'Die Arbeitslosigkeit ist in Norwegen niedrig.')
L.noun('kronekurs', 'm', 'Kronenkurs, Wechselkurs', 'kronekursen', 'kronekurser', 'kronekursene', 'Kronekursen har svekket seg.', 'Der Kronenkurs hat sich abgeschwächt.')
L.noun('statsbudsjett', 'n', 'Staatshaushalt', 'statsbudsjettet', 'statsbudsjetter', 'statsbudsjettene', 'Statsbudsjettet legges fram i oktober.', 'Der Staatshaushalt wird im Oktober vorgelegt.')
L.noun('sentralbank', 'm', 'Zentralbank', 'sentralbanken', 'sentralbanker', 'sentralbankene', 'Sentralbanken styrer renten.', 'Die Zentralbank steuert den Zins.')
L.noun('lavkonjunktur', 'm', 'Konjunkturabschwung, Rezession', 'lavkonjunkturen', 'lavkonjunkturer', 'lavkonjunkturene', 'Landet er i en lavkonjunktur.', 'Das Land befindet sich in einem Abschwung.')
L.verb('medføre', 'mit sich bringen', 'medfører', 'medførte', 'har medført', 'Endringen medfører høyere kostnader.', 'Die Änderung bringt höhere Kosten mit sich.')
L.verb('svekke', 'schwächen', 'svekker', 'svekket', 'har svekket', 'Krisen svekket økonomien.', 'Die Krise schwächte die Wirtschaft.')
L.verb('styrke', 'stärken', 'styrker', 'styrket', 'har styrket', 'Kronen har styrket seg mot euro.', 'Die Krone hat sich gegenüber dem Euro gestärkt.')
L.phrase('som følge av', 'infolge', 'Som følge av stormen ble flyene innstilt.', 'Infolge des Sturms wurden die Flüge gestrichen.')
L.examples([('Prisveksten har falt, og Norges Bank holder renten uendret.', 'Die Inflation ist gesunken, und Norges Bank lässt den Zins unverändert.'),
            ('Høyere renter medfører at mange får dårligere råd.', 'Höhere Zinsen bringen mit sich, dass viele weniger Geld zur Verfügung haben.'),
            ('Oljefondet er verdt over 20 000 milliarder kroner.', 'Der Ölfonds ist über 20 000 Milliarden Kronen wert.'),
            ('Krona svekket seg kraftig i fjor.', 'Die Krone schwächte sich letztes Jahr stark ab.'),
            ('Lavere oljepris kan føre til at arbeidsledigheten øker på Vestlandet.', 'Ein niedrigerer Ölpreis kann dazu führen, dass die Arbeitslosigkeit an der Westküste steigt.')])
L.reading('Rentemøtet', [('Norges Bank holder styringsrenten uendret på 4,5 prosent, opplyste sentralbanksjefen torsdag.', 'Norges Bank lässt den Leitzins unverändert bei 4,5 Prozent, teilte der Zentralbankchef am Donnerstag mit.'),
                         ('Prisveksten er fortsatt over målet på 2 prosent, blant annet som følge av en svak krone.', 'Die Inflation liegt weiterhin über dem Ziel von 2 Prozent, unter anderem infolge einer schwachen Krone.'),
                         ('En svak krone fører til at importerte varer, som klær og elektronikk, blir dyrere.', 'Eine schwache Krone führt dazu, dass importierte Waren wie Kleidung und Elektronik teurer werden.'),
                         ('Samtidig merker mange husholdninger de høye rentene, og forbruket har falt.', 'Gleichzeitig spüren viele Haushalte die hohen Zinsen, und der Konsum ist gesunken.'),
                         ('Sentralbanken venter at renten blir satt ned i løpet av neste år.', 'Die Zentralbank erwartet, dass der Zins im Laufe des nächsten Jahres gesenkt wird.')],
          [('Was macht Norges Bank mit dem Zins?', ['Sie lässt ihn unverändert.', 'Sie erhöht ihn.', 'Sie senkt ihn.'], 'Sie lässt ihn unverändert.'),
           ('Warum ist die Inflation noch hoch?', ['Unter anderem wegen der schwachen Krone', 'Wegen zu niedriger Zinsen', 'Wegen des Ölfonds'], 'Unter anderem wegen der schwachen Krone'),
           ('Was wird für nächstes Jahr erwartet?', ['Eine Zinssenkung', 'Eine Zinserhöhung', 'Eine neue Währung'], 'Eine Zinssenkung')])
L.cw('En svak krone fører ___ at importvarer blir dyrere.', 'Eine schwache Krone führt dazu, dass Importwaren teurer werden.', ['til', 'på', 'av'], 'til', 'B2-okonomi-kjede')
L.cw('Som følge ___ høyere renter falt boligprisene.', 'Infolge höherer Zinsen fielen die Wohnungspreise.', ['av', 'for', 'til'], 'av', 'B2-okonomi-kjede')
L.cw('Norges Bank satte ___ renten.', 'Norges Bank erhöhte den Zins.', ['opp', 'ut', 'på'], 'opp', 'B2-okonomi-kjede')
L.cw('Norges Bank holder renten ___.', 'Norges Bank lässt den Zins unverändert.', ['uendret', 'uendra', 'endret'], 'uendret', 'B2-okonomi-kjede')
L.cw('Endringen ___ høyere kostnader.', 'Die Änderung bringt höhere Kosten mit sich.', ['medfører', 'medføre', 'fører med'], 'medfører', 'B2-okonomi-kjede')
L.cw('Kronen har ___ seg mot euro.', 'Die Krone hat sich gegenüber dem Euro gestärkt.', ['styrket', 'sterket', 'styrke'], 'styrket', 'B2-okonomi-kjede')
L.pick('Was passiert normalerweise, wenn die Zentralbank den Zins erhöht?', ['Kredite werden teurer, der Konsum sinkt.', 'Kredite werden billiger.', 'Die Inflation steigt sofort.'], 'Kredite werden teurer, der Konsum sinkt.', prompt='Zusammenhang', rule='B2-okonomi-kjede')
L.pick('Was regelt die «handlingsregel»?', ['Wie viel Geld aus dem Ölfonds der Staat jährlich nutzen darf', 'Wie hoch der Leitzins ist', 'Wie viel Steuern man zahlt'], 'Wie viel Geld aus dem Ölfonds der Staat jährlich nutzen darf', prompt='Landeskunde', rule='B2-okonomi-kjede')
L.fix('Det fører at prisene stiger.', 'Det fører til at prisene stiger.', 'missing', 'føre til at.', 'B2-okonomi-kjede')
L.fix('Som følge for krigen steg prisene.', 'Som følge av krigen steg prisene.', 'preposition', 'som følge av.', 'B2-okonomi-kjede')
L.fix('Norges Bank satte renten opp med 4,5 prosent (auf 4,5 %).', 'Norges Bank satte opp renten til 4,5 prosent.', 'preposition', 'til = auf (Endwert); med = um (Differenz).', 'B2-okonomi-kjede')
L.tno('Die Arbeitslosigkeit ist in Norwegen niedrig.', ['Arbeidsledigheten er lav i Norge.', 'I Norge er arbeidsledigheten lav.'], 'B2-okonomi-kjede')
L.tno('Der Staatshaushalt wird im Oktober vorgelegt.', ['Statsbudsjettet legges fram i oktober.', 'Statsbudsjettet blir lagt fram i oktober.'], 'B2-okonomi-kjede')
L.tno('Die Krise schwächte die Wirtschaft.', ['Krisen svekket økonomien.'], 'B2-okonomi-kjede')
L.tde('Høyere renter medfører at mange får dårligere råd.', ['Höhere Zinsen bringen mit sich, dass viele weniger Geld zur Verfügung haben.', 'Höhere Zinsen führen dazu, dass viele weniger Geld haben.'], 'B2-okonomi-kjede')
L.word_in('Zins', 'rente', None, 'B2-okonomi-kjede')
L.word_in('Zentralbank', 'sentralbank', None, 'B2-okonomi-kjede')
L.word_in('Arbeitslosigkeit', 'arbeidsledighet', None, 'B2-okonomi-kjede')
L.listen('Wie hoch ist der Leitzins?', 'Norges Bank holder styringsrenten uendret på 4,5 prosent.', ['4,5 Prozent', '2 Prozent', '5,4 Prozent'], '4,5 Prozent')
L.listen('Was ist mit dem Konsum passiert?', 'Mange husholdninger merker de høye rentene, og forbruket har falt.', ['Er ist gesunken.', 'Er ist gestiegen.', 'Er ist gleich geblieben.'], 'Er ist gesunken.')
L.dict('En svak krone fører til at importerte varer blir dyrere.', 'Eine schwache Krone führt dazu, dass importierte Waren teurer werden.')
L.dict('Som følge av høyere renter falt boligprisene.', 'Infolge höherer Zinsen fielen die Wohnungspreise.')
L.open('Erkläre in 80–100 Wörtern eine wirtschaftliche Kette: Was passiert, wenn die Krone schwach ist und die Inflation steigt? Verwende mindestens vier Kausalausdrücke.',
       ['fører til at', 'medfører', 'som følge av', 'skyldes', 'som igjen'],
       'Når kronen er svak, blir varer fra utlandet dyrere. Det fører til at prisveksten øker, fordi Norge importerer mye mat, klær og elektronikk. Som følge av høy prisvekst setter Norges Bank opp renten. Høyere rente medfører at boliglån blir dyrere, som igjen gir husholdningene mindre penger å bruke. Når folk bruker mindre, faller prisveksten etter hvert. At kronen er svak, skyldes ofte lav rente eller lav oljepris. Det er altså mange faktorer som henger sammen.',
       ['Logische Kette.', 'Kausalausdrücke korrekt.'])
L.speak('Høy prisvekst fører til at Norges Bank setter opp renten.', 'Hohe Inflation führt dazu, dass Norges Bank den Zins erhöht.')
L.save()

# ---------------- L02 Privatfinanzen ----------------
L = Lesson('B2-M20-L02', 'Boliglån og budsjett: Privatfinanzen',
           ['Über Kredite, Sparen und Haushaltsbudget sprechen', 'Partikelverben aus dem Finanzbereich verwenden', 'Ein Bankgespräch führen'], 'B2-M20-L01')
L.rule('B2-privatokonomi', 'Partikelverben rund ums Geld',
       ['Viele Finanzverben haben eine Partikel: betale ned (abbezahlen, tilgen) – spare opp (ansparen) – sette av (zurücklegen) – låne ut (verleihen) – ta opp lån (einen Kredit aufnehmen) – gå med overskudd / underskudd (Gewinn / Verlust machen) – komme seg ut av gjeld (aus den Schulden kommen).',
        'Mit Objektpronomen steht die Partikel nach dem Pronomen: Jeg betaler ned lånet. → Jeg betaler det ned.',
        'Begriffe: boliglån (Hypothek), forbrukslån (Konsumkredit), egenkapital (Eigenkapital; in Norwegen meist 10 % beim Wohnungskauf), avdrag (Tilgungsrate), renter (Zinsen), nedbetalingstid (Laufzeit), BSU (Bausparkonto für junge Leute), gjeld (Schulden), inkasso (Inkasso).',
        'Haushalt: Jeg har dårlig / god råd. (wenig / genug Geld) – Pengene strekker ikke til. (reicht nicht) – å leve over evne (über seine Verhältnisse leben) – å stramme inn (den Gürtel enger schnallen).'],
       table=(['Partikelverb', 'Deutsch'], [['betale ned', 'abbezahlen'], ['spare opp', 'ansparen'], ['sette av', 'zurücklegen'], ['ta opp lån', 'Kredit aufnehmen'], ['låne ut', 'verleihen'], ['stramme inn', 'sparen, kürzen']]),
       ex=[('Vi setter av 3000 kroner i måneden til ferie.', 'Wir legen jeden Monat 3000 Kronen für den Urlaub zurück.'),
           ('Det tar 25 år å betale ned boliglånet.', 'Es dauert 25 Jahre, die Hypothek abzubezahlen.'),
           ('Banken krever ti prosent egenkapital.', 'Die Bank verlangt zehn Prozent Eigenkapital.')],
       mistakes=[('Jeg betaler ned det.', 'Jeg betaler det ned.', 'Pronomen vor der Partikel.'), ('Jeg har dårlig penger.', 'Jeg har dårlig råd.', 'Feste Wendung: ha dårlig råd.')])
L.noun('boliglån', 'n', 'Hypothek, Wohnungskredit', 'boliglånet', 'boliglån', 'boliglånene', 'Vi har et boliglån på tre millioner.', 'Wir haben eine Hypothek von drei Millionen.')
L.mass('egenkapital', 'm', 'Eigenkapital', 'Har du nok egenkapital?', 'Hast du genug Eigenkapital?')
L.mass('gjeld', 'm', 'Schulden', 'Mange unge har mye gjeld.', 'Viele junge Leute haben viele Schulden.')
L.noun('avdrag', 'n', 'Tilgungsrate', 'avdraget', 'avdrag', 'avdragene', 'Vi betaler avdrag hver måned.', 'Wir zahlen jeden Monat eine Tilgungsrate.')
L.noun('budsjett', 'n', 'Budget', 'budsjettet', 'budsjetter', 'budsjettene', 'Vi har laget et budsjett for familien.', 'Wir haben ein Budget für die Familie gemacht.')
L.noun('forbrukslån', 'n', 'Konsumkredit', 'forbrukslånet', 'forbrukslån', 'forbrukslånene', 'Forbrukslån har svært høy rente.', 'Konsumkredite haben einen sehr hohen Zins.')
L.verb('betale ned', 'abbezahlen, tilgen', 'betaler ned', 'betalte ned', 'har betalt ned', 'Vi har betalt ned studielånet.', 'Wir haben den Studienkredit abbezahlt.')
L.verb('sette av', 'zurücklegen', 'setter av', 'satte av', 'har satt av', 'Hun setter av penger hver måned.', 'Sie legt jeden Monat Geld zurück.')
L.verb('stramme inn', 'sparen, kürzen', 'strammer inn', 'strammet inn', 'har strammet inn', 'Vi må stramme inn i høst.', 'Wir müssen diesen Herbst sparen.')
L.phrase('ha dårlig råd', 'knapp bei Kasse sein', 'Som student hadde jeg dårlig råd.', 'Als Student war ich knapp bei Kasse.')
L.phrase('ta opp lån', 'einen Kredit aufnehmen', 'De tok opp lån for å kjøpe bil.', 'Sie nahmen einen Kredit auf, um ein Auto zu kaufen.')
L.examples([('Pengene strekker ikke til, så vi må stramme inn.', 'Das Geld reicht nicht, also müssen wir sparen.'),
            ('Hun sparer opp egenkapital på en BSU-konto.', 'Sie spart Eigenkapital auf einem BSU-Konto an.'),
            ('Han levde over evne og havnet i inkasso.', 'Er lebte über seine Verhältnisse und landete beim Inkasso.'),
            ('Har du råd til en ny bil?', 'Kannst du dir ein neues Auto leisten?'),
            ('Jeg lånte ut 500 kroner til broren min, men han har ikke betalt dem tilbake.', 'Ich habe meinem Bruder 500 Kronen geliehen, aber er hat sie nicht zurückgezahlt.')])
L.dialog('I banken', 'Ein junges Paar spricht mit einer Kundenberaterin über einen Wohnungskauf.', ('Rådgiver', 'Kunde'), [
    ('B', 'Vi vurderer å kjøpe en leilighet til 3,5 millioner. Hvor mye kan vi låne?', 'Wir überlegen, eine Wohnung für 3,5 Millionen zu kaufen. Wie viel können wir leihen?'),
    ('A', 'Dere må ha minst ti prosent egenkapital, altså 350 000 kroner. Har dere det?', 'Sie brauchen mindestens zehn Prozent Eigenkapital, also 350 000 Kronen. Haben Sie das?'),
    ('B', 'Vi har spart opp 280 000 på BSU, og foreldrene mine kan hjelpe med resten.', 'Wir haben 280 000 auf dem BSU angespart, und meine Eltern können mit dem Rest helfen.'),
    ('A', 'Bra. Med 25 års nedbetalingstid blir de månedlige kostnadene rundt 20 000 kroner med renter og avdrag.', 'Gut. Bei 25 Jahren Laufzeit liegen die monatlichen Kosten mit Zinsen und Tilgung bei etwa 20 000 Kronen.'),
    ('B', 'Det er mye. Hva skjer hvis renten stiger?', 'Das ist viel. Was passiert, wenn der Zins steigt?'),
    ('A', 'Vi regner alltid med en renteøkning på tre prosentpoeng. Dere må tåle det før vi kan gi lånet.', 'Wir rechnen immer mit einem Zinsanstieg von drei Prozentpunkten. Das müssen Sie verkraften können, bevor wir den Kredit geben.')])
L.cw('Det tar 25 år å betale ___ lånet.', 'Es dauert 25 Jahre, den Kredit abzubezahlen.', ['ned', 'opp', 'ut'], 'ned', 'B2-privatokonomi')
L.cw('Vi setter ___ 3000 kroner i måneden.', 'Wir legen jeden Monat 3000 Kronen zurück.', ['av', 'på', 'opp'], 'av', 'B2-privatokonomi')
L.cw('Jeg lånte ___ bilen min til naboen.', 'Ich habe dem Nachbarn mein Auto geliehen.', ['ut', 'bort', 'ned'], 'ut', 'B2-privatokonomi')
L.cw('Som student hadde jeg dårlig ___.', 'Als Student war ich knapp bei Kasse.', ['råd', 'penger', 'økonomi'], 'råd', 'B2-privatokonomi')
L.cw('Pengene strekker ikke ___.', 'Das Geld reicht nicht.', ['til', 'ut', 'opp'], 'til', 'B2-privatokonomi')
L.cw('Banken krever ti prosent ___.', 'Die Bank verlangt zehn Prozent Eigenkapital.', ['egenkapital', 'gjeld', 'avdrag'], 'egenkapital', 'B2-privatokonomi')
L.pick('Wo steht die Partikel mit Pronomen?', ['Jeg betaler det ned.', 'Jeg betaler ned det.', 'Jeg ned betaler det.'], 'Jeg betaler det ned.', prompt='Wortstellung', rule='B2-privatokonomi')
L.pick('Was ist ein «forbrukslån»?', ['Ein Kredit für Konsum, oft mit hohem Zins', 'Eine Hypothek', 'Ein Sparkonto'], 'Ein Kredit für Konsum, oft mit hohem Zins', prompt='Begriff', rule='B2-privatokonomi')
L.fix('Vi har betalt ned det.', 'Vi har betalt det ned.', 'order', 'Pronomen vor der Partikel.', 'B2-privatokonomi')
L.fix('Jeg har dårlig penger denne måneden.', 'Jeg har dårlig råd denne måneden.', 'word', 'ha dårlig råd.', 'B2-privatokonomi')
L.fix('Har du råd for en ny bil?', 'Har du råd til en ny bil?', 'preposition', 'ha råd til.', 'B2-privatokonomi')
L.tno('Kannst du dir ein neues Auto leisten?', ['Har du råd til en ny bil?'], 'B2-privatokonomi')
L.tno('Wir müssen diesen Herbst sparen.', ['Vi må stramme inn i høst.', 'Vi må spare i høst.'], 'B2-privatokonomi')
L.tno('Viele junge Leute haben viele Schulden.', ['Mange unge har mye gjeld.', 'Mange unge mennesker har mye gjeld.'], 'B2-privatokonomi')
L.tde('Han levde over evne og havnet i inkasso.', ['Er lebte über seine Verhältnisse und landete beim Inkasso.'], 'B2-privatokonomi')
L.word_in('Schulden', 'gjeld', None, 'B2-privatokonomi')
L.word_in('Eigenkapital', 'egenkapital', None, 'B2-privatokonomi')
L.word_in('Tilgungsrate', 'avdrag', None, 'B2-privatokonomi')
L.cont('Hvor mye egenkapital har dere?', 'Wie viel Eigenkapital haben Sie?', ['Vi har spart opp 300 000 kroner.', 'Vi har lånt ut bilen.', 'Vi har dårlig vær.'], 'Vi har spart opp 300 000 kroner.', rule='B2-privatokonomi')
L.listen('Wie hoch sind die monatlichen Kosten etwa?', 'Med 25 års nedbetalingstid blir de månedlige kostnadene rundt 20 000 kroner.', ['Etwa 20 000 Kronen', 'Etwa 2000 Kronen', 'Etwa 25 000 Kronen'], 'Etwa 20 000 Kronen')
L.listen('Mit welchem Zinsanstieg rechnet die Bank?', 'Vi regner alltid med en renteøkning på tre prosentpoeng.', ['Drei Prozentpunkte', 'Drei Prozent', 'Zehn Prozentpunkte'], 'Drei Prozentpunkte')
L.dict('Vi setter av tre tusen kroner i måneden til ferie.', 'Wir legen jeden Monat dreitausend Kronen für den Urlaub zurück.')
L.dict('Pengene strekker ikke til, så vi må stramme inn.', 'Das Geld reicht nicht, also müssen wir sparen.')
L.message('Eine Freundin hat Schulden durch Konsumkredite und fragt dich um Rat. Schreibe ihr eine Nachricht (60–80 Wörter) mit konkreten Tipps.',
          ['budsjett', 'betale ned', 'sette av', 'stramme inn', 'forbrukslån'],
          'Hei Lene! Først: Du er ikke alene, mange havner i samme situasjon. Jeg ville begynt med å lage et budsjett, så du ser hvor pengene går. Deretter bør du betale ned lånet med høyest rente først, for forbrukslån er veldig dyre. Kanskje banken kan samle lånene dine i ett billigere lån? Prøv å stramme inn på klær og takeaway en stund, og sett av litt hver måned til uforutsette utgifter. Si fra hvis du vil at vi går gjennom det sammen!',
          ['Konkrete Tipps.', 'Partikelverben korrekt.', 'Freundlicher Ton.'], minWords=55)
L.speak('Vi setter av penger hver måned og betaler ned lånet.', 'Wir legen jeden Monat Geld zurück und zahlen den Kredit ab.')
L.save()

# ---------------- L03 Arbeitsleben und Unternehmen ----------------
L = Lesson('B2-M20-L03', 'Trepartssamarbeidet: Arbeitsleben und Unternehmen',
           ['Das norwegische Arbeitsmarktmodell erklären', 'Über Unternehmenszahlen, Tarifverhandlungen und Kündigungen sprechen', 'Fachbegriffe aus Wirtschaftsmeldungen verstehen'], 'B2-M20-L02')
L.rule('B2-arbeidsmodell', 'Die norwegische Arbeitswelt und Unternehmenssprache',
       ['Trepartssamarbeidet: Staat, Arbeitgeber (arbeidsgiverne, z. B. NHO) und Arbeitnehmer (arbeidstakerne, z. B. LO) arbeiten eng zusammen. Etwa die Hälfte der Beschäftigten ist in einer fagforening (Gewerkschaft).',
        'Lohnverhandlungen: lønnsoppgjøret (die jährliche Tarifrunde) – frontfaget (die Exportindustrie gibt den Rahmen vor) – å forhandle – å bli enige – brudd i forhandlingene → mekling (Schlichtung) → streik.',
        'Unternehmenszahlen: omsetning (Umsatz) – overskudd / underskudd (Gewinn / Verlust) – resultat – driftskostnader – aksjekurs. «Bedriften gikk med et overskudd på 12 millioner.»',
        'Personal: ansette (einstellen) – si opp (kündigen) – en oppsigelse – permittere (vorübergehend freistellen; typisch norwegisch) – nedbemanning (Stellenabbau).',
        'Achtung: si opp kann beides heißen: Arbeitgeber kündigt jemanden (Bedriften sa opp 30 ansatte) oder man kündigt selbst (Jeg har sagt opp jobben min).'],
       table=(['Norwegisch', 'Deutsch'], [['omsetning', 'Umsatz'], ['overskudd', 'Gewinn'], ['underskudd', 'Verlust'], ['permittere', 'vorübergehend freistellen'], ['nedbemanning', 'Stellenabbau'], ['lønnsoppgjør', 'Tarifrunde'], ['fagforening', 'Gewerkschaft'], ['mekling', 'Schlichtung']]),
       ex=[('Bedriften gikk med et underskudd på 40 millioner i fjor.', 'Das Unternehmen machte letztes Jahr einen Verlust von 40 Millionen.'),
           ('På grunn av ordremangel blir 50 ansatte permittert.', 'Wegen Auftragsmangels werden 50 Mitarbeiter vorübergehend freigestellt.'),
           ('Partene ble enige i meklingen, og streiken ble avverget.', 'Die Parteien einigten sich in der Schlichtung, und der Streik wurde abgewendet.')],
       mistakes=[('Firmaet hadde en gevinst på 10 millioner.', 'Firmaet hadde et overskudd på 10 millioner.', 'Unternehmensgewinn = overskudd; gevinst = Lottogewinn.'), ('Han ble sagt av.', 'Han ble sagt opp.', 'si opp – ble sagt opp.')])
L.noun('bedrift', 'm', 'Betrieb, Unternehmen', 'bedriften', 'bedrifter', 'bedriftene', 'Hun startet sin egen bedrift.', 'Sie gründete ihr eigenes Unternehmen.')
L.mass('omsetning', 'm', 'Umsatz', 'Omsetningen økte med 8 prosent.', 'Der Umsatz stieg um 8 Prozent.')
L.noun('overskudd', 'n', 'Gewinn, Überschuss', 'overskuddet', 'overskudd', 'overskuddene', 'Bedriften gikk med overskudd.', 'Das Unternehmen machte Gewinn.')
L.noun('fagforening', 'm', 'Gewerkschaft', 'fagforeningen', 'fagforeninger', 'fagforeningene', 'Er du medlem av en fagforening?', 'Bist du Mitglied einer Gewerkschaft?', defSgAlt='fagforeninga')
L.noun('lønnsoppgjør', 'n', 'Tarifrunde, Lohnabschluss', 'lønnsoppgjøret', 'lønnsoppgjør', 'lønnsoppgjørene', 'Årets lønnsoppgjør ga 5 prosent.', 'Der diesjährige Lohnabschluss brachte 5 Prozent.')
L.noun('streik', 'm', 'Streik', 'streiken', 'streiker', 'streikene', 'Streiken varte i to uker.', 'Der Streik dauerte zwei Wochen.')
L.noun('oppsigelse', 'm', 'Kündigung', 'oppsigelsen', 'oppsigelser', 'oppsigelsene', 'Hun fikk oppsigelse etter ti år.', 'Sie bekam nach zehn Jahren die Kündigung.')
L.verb('ansette', 'einstellen', 'ansetter', 'ansatte', 'har ansatt', 'Vi skal ansette fem nye.', 'Wir werden fünf neue Leute einstellen.')
L.verb('si opp', 'kündigen', 'sier opp', 'sa opp', 'har sagt opp', 'Bedriften sa opp 30 ansatte.', 'Das Unternehmen kündigte 30 Mitarbeitern.')
L.verb('permittere', 'vorübergehend freistellen', 'permitterer', 'permitterte', 'har permittert', 'Fabrikken permitterte alle i tre måneder.', 'Die Fabrik stellte alle drei Monate lang frei.')
L.verb('forhandle', 'verhandeln', 'forhandler', 'forhandlet', 'har forhandlet', 'Partene forhandler om lønn.', 'Die Parteien verhandeln über den Lohn.')
L.examples([('LO og NHO forhandler om årets lønnsoppgjør.', 'LO und NHO verhandeln über die diesjährige Tarifrunde.'),
            ('Det ble brudd i forhandlingene, og saken går til mekling.', 'Die Verhandlungen scheiterten, und die Sache geht in die Schlichtung.'),
            ('Selskapet varsler nedbemanning av 200 stillinger.', 'Das Unternehmen kündigt den Abbau von 200 Stellen an.'),
            ('Omsetningen økte, men overskuddet falt på grunn av høye kostnader.', 'Der Umsatz stieg, aber der Gewinn sank wegen hoher Kosten.'),
            ('Jeg har sagt opp jobben min og starter for meg selv.', 'Ich habe meinen Job gekündigt und mache mich selbstständig.')])
L.reading('Kvartalsresultatet', [('Fiskeoppdrettsselskapet Havbruk AS la i dag fram tallene for tredje kvartal.', 'Das Fischzuchtunternehmen Havbruk AS legte heute die Zahlen für das dritte Quartal vor.'),
                                 ('Omsetningen økte med 12 prosent til 1,8 milliarder kroner.', 'Der Umsatz stieg um 12 Prozent auf 1,8 Milliarden Kronen.'),
                                 ('Likevel falt overskuddet, hovedsakelig som følge av den nye grunnrenteskatten og høye fôrpriser.', 'Dennoch sank der Gewinn, hauptsächlich infolge der neuen Grundrentensteuer und hoher Futterpreise.'),
                                 ('Konsernsjefen varsler nedbemanning, men understreker at ingen blir sagt opp før jul.', 'Der Konzernchef kündigt Stellenabbau an, betont aber, dass niemand vor Weihnachten gekündigt wird.'),
                                 ('Fagforeningen er kritisk og krever at de ansatte blir involvert i prosessen.', 'Die Gewerkschaft ist kritisch und fordert, dass die Beschäftigten in den Prozess einbezogen werden.')],
          [('Wie entwickelte sich der Umsatz?', ['Er stieg um 12 Prozent.', 'Er sank um 12 Prozent.', 'Er blieb gleich.'], 'Er stieg um 12 Prozent.'),
           ('Warum sank der Gewinn?', ['Neue Steuer und hohe Futterpreise', 'Weniger Kunden', 'Ein Streik'], 'Neue Steuer und hohe Futterpreise'),
           ('Was fordert die Gewerkschaft?', ['Dass die Beschäftigten einbezogen werden', 'Höhere Steuern', 'Mehr Fisch'], 'Dass die Beschäftigten einbezogen werden')])
L.cw('Bedriften gikk med et ___ på 40 millioner.', 'Das Unternehmen machte einen Verlust von 40 Millionen.', ['underskudd', 'overskudd', 'utgift'], 'underskudd', 'B2-arbeidsmodell')
L.cw('På grunn av ordremangel blir 50 ansatte ___.', 'Wegen Auftragsmangels werden 50 Mitarbeiter vorübergehend freigestellt.', ['permittert', 'permittere', 'permitterer'], 'permittert', 'B2-arbeidsmodell')
L.cw('Bedriften sa ___ 30 ansatte.', 'Das Unternehmen kündigte 30 Mitarbeitern.', ['opp', 'av', 'fra'], 'opp', 'B2-arbeidsmodell')
L.cw('Partene forhandler ___ lønn.', 'Die Parteien verhandeln über den Lohn.', ['om', 'over', 'for'], 'om', 'B2-arbeidsmodell')
L.cw('___ økte med 8 prosent.', 'Der Umsatz stieg um 8 Prozent.', ['Omsetningen', 'Overskuddet', 'Omsettingen'], 'Omsetningen', 'B2-arbeidsmodell')
L.cw('Er du medlem ___ en fagforening?', 'Bist du Mitglied einer Gewerkschaft?', ['av', 'i', 'på'], 'av', 'B2-arbeidsmodell')
L.pick('Was ist «trepartssamarbeidet»?', ['Zusammenarbeit von Staat, Arbeitgebern und Gewerkschaften', 'Eine Koalition aus drei Parteien', 'Ein Unternehmen mit drei Eigentümern'], 'Zusammenarbeit von Staat, Arbeitgebern und Gewerkschaften', prompt='Landeskunde', rule='B2-arbeidsmodell')
L.pick('Was kommt in Norwegen nach einem Scheitern der Verhandlungen, vor einem Streik?', ['mekling', 'permittering', 'ansettelse'], 'mekling', prompt='Ablauf', rule='B2-arbeidsmodell')
L.fix('Firmaet hadde en gevinst på 10 millioner.', 'Firmaet hadde et overskudd på 10 millioner.', 'word', 'Unternehmensgewinn = overskudd.', 'B2-arbeidsmodell')
L.fix('Han ble sagt av etter ti år.', 'Han ble sagt opp etter ti år.', 'word', 'si opp.', 'B2-arbeidsmodell')
L.fix('Partene forhandler over lønn.', 'Partene forhandler om lønn.', 'preposition', 'forhandle om.', 'B2-arbeidsmodell')
L.tno('Sie gründete ihr eigenes Unternehmen.', ['Hun startet sin egen bedrift.', 'Hun startet sitt eget firma.', 'Hun startet sitt eget selskap.'], 'B2-arbeidsmodell')
L.tno('Der Streik dauerte zwei Wochen.', ['Streiken varte i to uker.'], 'B2-arbeidsmodell')
L.tno('Wir werden fünf neue Leute einstellen.', ['Vi skal ansette fem nye.', 'Vi skal ansette fem nye personer.', 'Vi kommer til å ansette fem nye.'], 'B2-arbeidsmodell')
L.tde('Omsetningen økte, men overskuddet falt på grunn av høye kostnader.', ['Der Umsatz stieg, aber der Gewinn sank wegen hoher Kosten.'], 'B2-arbeidsmodell')
L.word_in('Gewerkschaft', 'fagforening', None, 'B2-arbeidsmodell')
L.word_in('Umsatz', 'omsetning', None, 'B2-arbeidsmodell')
L.word_in('Kündigung', 'oppsigelse', None, 'B2-arbeidsmodell')
L.listen('Um wie viel stieg der Umsatz?', 'Omsetningen økte med 12 prosent til 1,8 milliarder kroner.', ['12 Prozent', '18 Prozent', '1,8 Prozent'], '12 Prozent')
L.listen('Was verspricht der Konzernchef?', 'Ingen blir sagt opp før jul.', ['Keine Kündigungen vor Weihnachten', 'Höhere Löhne', 'Neue Stellen'], 'Keine Kündigungen vor Weihnachten')
L.dict('Det ble brudd i forhandlingene, og saken går til mekling.', 'Die Verhandlungen scheiterten, und die Sache geht in die Schlichtung.')
L.dict('Bedriften gikk med et overskudd på tolv millioner.', 'Das Unternehmen machte einen Gewinn von zwölf Millionen.')
L.retell('Fasse die Quartalsmeldung von Havbruk AS in 5–6 Sätzen zusammen: Zahlen, Gründe, Folgen, Reaktion der Gewerkschaft.',
         ['omsetning', 'overskudd', 'som følge av', 'nedbemanning', 'fagforening'],
         'Havbruk AS har lagt fram tallene for tredje kvartal. Omsetningen økte med 12 prosent til 1,8 milliarder kroner. Overskuddet falt likevel, hovedsakelig som følge av en ny skatt og høye fôrpriser. Selskapet varsler derfor nedbemanning, men ingen blir sagt opp før jul. Fagforeningen er kritisk og krever at de ansatte blir involvert.',
         ['Zahlen korrekt.', 'Ursachen und Folgen.', 'Fachwortschatz.'],
         text=['Fiskeoppdrettsselskapet Havbruk AS la i dag fram tallene for tredje kvartal.', 'Omsetningen økte med 12 prosent til 1,8 milliarder kroner.', 'Likevel falt overskuddet, hovedsakelig som følge av den nye grunnrenteskatten og høye fôrpriser.', 'Konsernsjefen varsler nedbemanning, men understreker at ingen blir sagt opp før jul.', 'Fagforeningen er kritisk og krever at de ansatte blir involvert i prosessen.'])
L.speak('Omsetningen økte, men overskuddet falt.', 'Der Umsatz stieg, aber der Gewinn sank.')
L.save()
