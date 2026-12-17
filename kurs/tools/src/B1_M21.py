import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Bank, Beträge ----------------
L = Lesson('B1-M21-L01', 'Banken, Vipps og regninger',
           ['Bankgeschäfte und Zahlungen im Alltag erledigen', 'Beträge, Dezimalzahlen und Prozente richtig sagen und schreiben', 'Rechnungen und Kontoauszüge verstehen'], 'B1-M20-L03')
L.rule('B1-belop', 'Beträge, Dezimalzahlen, Prozent',
       ['Dezimalzahlen mit Komma: 2,5 = to komma fem. Tausender mit Leerzeichen oder Punkt: 12 500 / 12.500 kr.',
        'Geld: 149,50 kr = hundre og førtini kroner og femti øre (oder: hundreogførtini femti). Kurz: kr 149,50.',
        'prosent: Renten er 5,2 prosent (fem komma to prosent). – Prisen steg med ti prosent. – en prosent / to prosent (ohne Plural-s).',
        'Brüche: en halv, en tredjedel, en firedel/fjerdedel, tre firedeler; halvparten av (die Hälfte von).',
        'Große Zahlen: tusen, en million, to millioner, en milliard. – 1,5 millioner = halvannen million.',
        'Verben: betale (bezahlen), overføre (überweisen), ta ut (abheben), sette inn (einzahlen), låne (leihen), skylde (schulden).'],
       table=(['Schrift', 'Gesprochen'], [['2,5 %', 'to komma fem prosent'], ['kr 149,50', 'hundre og førtini kroner og femti øre'], ['1 500', 'ett tusen fem hundre / femten hundre'], ['½', 'en halv'], ['¼', 'en firedel / en kvart'], ['1,5 mill.', 'halvannen million']]),
       ex=[('Jeg overførte 2 500 kroner til kontoen din.', 'Ich habe 2 500 Kronen auf dein Konto überwiesen.'), ('Renten har økt til 5,5 prosent.', 'Der Zinssatz ist auf 5,5 Prozent gestiegen.'), ('Halvparten av lønna går til husleie.', 'Die Hälfte des Gehalts geht für die Miete drauf.')],
       mistakes=[('2.5 prosent', '2,5 prosent', 'Dezimalkomma.'), ('fem prosents', 'fem prosent', 'Kein Plural-s.'), ('en og en halv million', 'halvannen million', 'Norwegisch: halvannen.')])
L.noun('konto', 'm', 'Konto', 'kontoen', 'kontoer', 'kontoene', 'Pengene står på kontoen.', 'Das Geld ist auf dem Konto.')
L.noun('regning', 'm', 'Rechnung', 'regningen', 'regninger', 'regningene', 'Har du betalt strømregningen?', 'Hast du die Stromrechnung bezahlt?')
L.noun('rente', 'm', 'Zins(satz)', 'renten', 'renter', 'rentene', 'Rentene er høye nå.', 'Die Zinsen sind jetzt hoch.')
L.noun('lån', 'n', 'Kredit, Darlehen', 'lånet', 'lån', 'lånene', 'Vi har tatt opp lån i banken.', 'Wir haben bei der Bank einen Kredit aufgenommen.')
L.noun('kontonummer', 'n', 'Kontonummer', 'kontonummeret', 'kontonummer', 'kontonumrene', 'Hva er kontonummeret ditt?', 'Was ist deine Kontonummer?')
L.noun('prosent', 'm', 'Prozent', 'prosenten', 'prosent', 'prosentene', 'Prisen økte med tre prosent.', 'Der Preis stieg um drei Prozent.')
L.noun('halvpart', 'm', 'Hälfte', 'halvparten', 'halvparter', 'halvpartene', 'Halvparten av klassen var syk.', 'Die Hälfte der Klasse war krank.')
L.verb('overføre', 'überweisen', 'overfører', 'overførte', 'har overført', 'Jeg overfører pengene i kveld.', 'Ich überweise das Geld heute Abend.')
L.verb('skylde', 'schulden', 'skylder', 'skyldte', 'har skyldt', 'Du skylder meg 200 kroner.', 'Du schuldest mir 200 Kronen.')
L.verb('vippse', 'per Vipps bezahlen', 'vippser', 'vippset', 'har vippset', 'Jeg vippser deg for pizzaen.', 'Ich schicke dir das Geld für die Pizza per Vipps.')
L.examples([('Kan du vippse meg 150 kroner?', 'Kannst du mir 150 Kronen per Vipps schicken?'), ('Regningen forfaller 20. mai.', 'Die Rechnung ist am 20. Mai fällig.'),
            ('Lånet har en rente på 5,1 prosent.', 'Der Kredit hat einen Zinssatz von 5,1 Prozent.'), ('En tredjedel av lønna går til skatt.', 'Ein Drittel des Gehalts geht an die Steuer.'), ('Huset kostet halvannen million kroner.', 'Das Haus kostete anderthalb Millionen Kronen.')])
L.dialog('I banken', 'Ein Kunde spricht mit der Bankberaterin.', ('Rådgiver', 'Mehmet'), [
    ('A', 'Hva kan jeg hjelpe deg med i dag?', 'Womit kann ich dir heute helfen?'),
    ('B', 'Jeg vil gjerne opprette en sparekonto. Hva er renten?', 'Ich möchte gern ein Sparkonto eröffnen. Wie hoch ist der Zinssatz?'),
    ('A', 'Akkurat nå er den 4,2 prosent hvis du ikke tar ut penger mer enn tre ganger i året.', 'Im Moment sind es 4,2 Prozent, wenn du nicht mehr als dreimal im Jahr Geld abhebst.'),
    ('B', 'Fint. Kan jeg sette opp en fast overføring fra lønnskontoen?', 'Gut. Kann ich einen Dauerauftrag vom Gehaltskonto einrichten?'),
    ('A', 'Selvfølgelig. Hvor mye vil du spare i måneden?', 'Selbstverständlich. Wie viel willst du pro Monat sparen?'),
    ('B', 'Omtrent en tidel av lønna, altså 3 500 kroner.', 'Etwa ein Zehntel des Gehalts, also 3 500 Kronen.')])
L.cw('Renten er fem ___ to prosent.', 'Der Zinssatz ist fünf Komma zwei Prozent.', ['komma', 'punkt', 'og'], 'komma', 'B1-belop')
L.cw('___ av lønna går til husleie.', 'Die Hälfte des Gehalts geht für die Miete drauf.', ['Halvparten', 'Halve', 'Halv'], 'Halvparten', 'B1-belop')
L.cw('Huset koster ___ million.', 'Das Haus kostet anderthalb Millionen.', ['halvannen', 'en og halv', 'halv to'], 'halvannen', 'B1-belop')
L.cw('Jeg ___ pengene til kontoen din i går.', 'Ich habe das Geld gestern auf dein Konto überwiesen.', ['overførte', 'overfører', 'overført'], 'overførte', 'B1-belop')
L.cw('Du ___ meg 200 kroner.', 'Du schuldest mir 200 Kronen.', ['skylder', 'låner', 'betaler'], 'skylder', 'B1-belop')
L.cw('Prisen økte med tre ___.', 'Der Preis stieg um drei Prozent.', ['prosent', 'prosenter', 'prosents'], 'prosent', 'B1-belop')
L.listen_in('Schreibe den Betrag als Zahl (z. B. 149,50).', 'Hundre og førtini kroner og femti øre.', ['149,50', '149,50 kr', 'kr 149,50'])
L.listen_in('Schreibe den Prozentsatz als Zahl (z. B. 2,5).', 'Fem komma fem prosent.', ['5,5', '5,5 %', '5,5 prosent'])
L.listen_in('Schreibe die Zahl.', 'Tolv tusen fem hundre.', ['12500', '12 500', '12.500'])
L.fix('Renten er 4.5 prosent.', 'Renten er 4,5 prosent.', 'spelling', 'Dezimalkomma.', 'B1-belop')
L.fix('Prisen steg med ti prosents.', 'Prisen steg med ti prosent.', 'form', 'Kein Plural-s.', 'B1-belop')
L.fix('Det kostet en og en halv million.', 'Det kostet halvannen million.', 'word', 'halvannen.', 'B1-belop')
L.tno('Kannst du mir 100 Kronen per Vipps schicken?', ['Kan du vippse meg 100 kroner?', 'Kan du vippse meg hundre kroner?'], 'B1-belop')
L.tno('Hast du die Stromrechnung bezahlt?', ['Har du betalt strømregningen?'], 'B1-belop')
L.tno('Was ist deine Kontonummer?', ['Hva er kontonummeret ditt?'], 'B1-belop')
L.tde('En tredjedel av lønna går til skatt.', ['Ein Drittel des Gehalts geht an die Steuer.', 'Ein Drittel des Lohns geht an die Steuer.'], 'B1-belop')
L.word_in('Zins(satz)', 'rente', None, 'B1-belop')
L.word_in('Kredit, Darlehen', 'lån', None, 'B1-belop')
L.word_in('überweisen', 'overføre', None, 'B1-belop')
L.listen('Wie hoch ist der Zinssatz?', 'Akkurat nå er den 4,2 prosent.', ['4,2 %', '2,4 %', '4,5 %'], '4,2 %')
L.listen('Wie viel will Mehmet sparen?', 'Omtrent en tidel av lønna, altså 3 500 kroner.', ['3 500 Kronen', '35 000 Kronen', '350 Kronen'], '3 500 Kronen')
L.dict('Lånet har en rente på fem komma en prosent.', 'Der Kredit hat einen Zinssatz von fünf Komma eins Prozent.')
L.dict('Kan du vippse meg hundre og femti kroner?', 'Kannst du mir 150 Kronen per Vipps schicken?')
L.describe('Beschreibe in 6–8 Sätzen, wie du deine Finanzen im Alltag organisierst: Wie bezahlst du Rechnungen? Wie viel Prozent sparst du ungefähr? Welcher Anteil geht für Miete und Essen drauf? Benutze Prozente, Brüche und die Verben der Lektion.',
           ['prosent', 'halvparten', 'en tredjedel', 'overføre', 'regning', 'konto'],
           'Jeg får lønn den tolvte hver måned. Nesten halvparten går til husleie og strøm. Omtrent en firedel bruker jeg på mat og transport. Jeg har avtalegiro for de faste regningene, så jeg slipper å tenke på dem. Hver måned overfører jeg ti prosent av lønna til en sparekonto. Renten der er rundt fire prosent. Når jeg spiser ute med venner, vippser vi hverandre. Jeg prøver å ikke skylde noen penger.',
           ['Zahlen korrekt gesagt/geschrieben.', 'Wortschatz Bank.'])
L.speak('Renten er fire komma to prosent, og halvparten av lønna går til husleie.', 'Der Zinssatz ist vier Komma zwei Prozent, und die Hälfte des Gehalts geht für die Miete drauf.')
L.save()

# ---------------- L02 Budget und Sparen ----------------
L = Lesson('B1-M21-L02', 'Jo mer man sparer …: Budget',
           ['Ein Haushaltsbudget besprechen', 'Proportionale Vergleiche mit jo … desto/jo ausdrücken', 'dobbelt så, halvparten så, like … som benutzen'], 'B1-M21-L01')
L.rule('B1-jo-desto', 'jo … jo / jo … desto; dobbelt så',
       ['jo + Komparativ …, jo/desto + Komparativ … = je …, desto …: Jo mer du sparer, jo mer får du. (Jo tidligere, desto bedre.)',
        'Wortstellung: 1. Teil = Nebensatz (Subjekt – Verb), 2. Teil = Inversion (Verb – Subjekt): Jo eldre jeg blir, jo mer forstår jeg.',
        'dobbelt så + Adjektiv + som = doppelt so … wie: Strømmen er dobbelt så dyr som i fjor.',
        'halvparten så / tre ganger så: Leiligheten er tre ganger så stor.',
        'like + Adjektiv + som = genauso … wie; ikke så … som = nicht so … wie.'],
       table=(['Struktur', 'Beispiel'], [['jo … jo', 'Jo mer man tjener, jo mer betaler man i skatt.'], ['jo … desto', 'Jo før, desto bedre.'], ['dobbelt så … som', 'Det er dobbelt så dyrt som i Tyskland.'], ['like … som', 'Melk er like dyrt som juice.'], ['ikke så … som', 'Bussen er ikke så rask som toget.']]),
       ex=[('Jo mer du sparer nå, jo bedre har du det senere.', 'Je mehr du jetzt sparst, desto besser hast du es später.'), ('Maten i Norge er nesten dobbelt så dyr som i Tyskland.', 'Das Essen in Norwegen ist fast doppelt so teuer wie in Deutschland.'), ('Jo før, desto bedre.', 'Je früher, desto besser.')],
       mistakes=[('Jo mer man tjener, jo man betaler mer.', 'Jo mer man tjener, jo mer betaler man.', 'Zweiter Teil: Komparativ + Verb + Subjekt.'), ('dobbelt så dyr enn', 'dobbelt så dyr som', 'så … som.'), ('Jo mer tjener man …', 'Jo mer man tjener …', 'Erster Teil: Subjekt vor Verb.')])
L.noun('budsjett', 'n', 'Budget, Haushalt', 'budsjettet', 'budsjetter', 'budsjettene', 'Vi har laget et budsjett for året.', 'Wir haben ein Budget für das Jahr gemacht.')
L.noun('utgift', 'm', 'Ausgabe', 'utgiften', 'utgifter', 'utgiftene', 'De faste utgiftene er høye.', 'Die festen Ausgaben sind hoch.')
L.noun('inntekt', 'm', 'Einkommen', 'inntekten', 'inntekter', 'inntektene', 'Inntekten vår har gått ned.', 'Unser Einkommen ist gesunken.')
L.noun('sparekonto', 'm', 'Sparkonto', 'sparekontoen', 'sparekontoer', 'sparekontoene', 'Jeg har litt penger på sparekontoen.', 'Ich habe etwas Geld auf dem Sparkonto.')
L.mass('strøm', 'm', 'Strom', 'Strømmen er dyr om vinteren.', 'Der Strom ist im Winter teuer.')
L.verb('spare', 'sparen', 'sparer', 'sparte', 'har spart', 'Vi sparer til en ny bil.', 'Wir sparen auf ein neues Auto.')
L.verb('tjene', 'verdienen', 'tjener', 'tjente', 'har tjent', 'Hun tjener godt.', 'Sie verdient gut.')
L.verb('kutte', 'kürzen, streichen', 'kutter', 'kuttet', 'har kuttet', 'Vi må kutte ned på utgiftene.', 'Wir müssen die Ausgaben kürzen.')
L.phrase('dobbelt så', 'doppelt so', 'Det er dobbelt så dyrt.', 'Das ist doppelt so teuer.')
L.phrase('jo før, desto bedre', 'je früher, desto besser', 'Send søknaden – jo før, desto bedre.', 'Schick den Antrag – je früher, desto besser.')
L.examples([('Jo mindre vi kjører bil, jo mer sparer vi.', 'Je weniger wir Auto fahren, desto mehr sparen wir.'), ('Strømmen var tre ganger så dyr i desember.', 'Der Strom war im Dezember dreimal so teuer.'),
            ('Vi må kutte ned på restaurantbesøk.', 'Wir müssen bei Restaurantbesuchen sparen.'), ('Utgiftene er større enn inntektene.', 'Die Ausgaben sind größer als die Einnahmen.'), ('Kaffe på kafé er ikke så billig som hjemme.', 'Kaffee im Café ist nicht so billig wie zu Hause.')])
L.reading('Familien Haugen lager budsjett', [('Familien Haugen har en samlet inntekt på 75 000 kroner i måneden etter skatt.', 'Familie Haugen hat ein Gesamteinkommen von 75 000 Kronen pro Monat nach Steuern.'),
                                             ('Lånet på huset er den største utgiften, og den er blitt nesten dobbelt så høy etter at rentene steg.', 'Der Hauskredit ist die größte Ausgabe, und sie ist fast doppelt so hoch geworden, nachdem die Zinsen gestiegen sind.'),
                                             ('Nå må de kutte ned på andre ting.', 'Jetzt müssen sie bei anderen Dingen kürzen.'),
                                             ('De handler mat for en uke om gangen og lager matpakke i stedet for å kjøpe lunsj.', 'Sie kaufen Essen für eine Woche auf einmal und machen Brotdosen, statt Mittagessen zu kaufen.'),
                                             ('«Jo bedre vi planlegger, jo mindre kaster vi», sier mora.', '«Je besser wir planen, desto weniger werfen wir weg», sagt die Mutter.'),
                                             ('Målet er å spare 5 000 kroner i måneden til en ferie neste sommer.', 'Das Ziel ist, 5 000 Kronen pro Monat für einen Urlaub nächsten Sommer zu sparen.')],
          [('Was ist die größte Ausgabe?', ['Der Hauskredit', 'Das Essen', 'Das Auto'], 'Der Hauskredit'),
           ('Was machen sie statt Mittagessen zu kaufen?', ['Brotdosen', 'Sie essen nichts', 'Sie essen in der Kantine'], 'Brotdosen'),
           ('Wofür sparen sie?', ['Für einen Urlaub', 'Für ein Auto', 'Für ein Haus'], 'Für einen Urlaub')])
L.cw('Jo mer du sparer, ___ mer får du.', 'Je mehr du sparst, desto mehr bekommst du.', ['jo', 'så', 'enn'], 'jo', 'B1-jo-desto')
L.cw('Jo før, ___ bedre.', 'Je früher, desto besser.', ['desto', 'dess', 'deste'], 'desto', 'B1-jo-desto')
L.cw('Strømmen er dobbelt så dyr ___ i fjor.', 'Der Strom ist doppelt so teuer wie letztes Jahr.', ['som', 'enn', 'like'], 'som', 'B1-jo-desto')
L.cw('Bussen er ikke så rask ___ toget.', 'Der Bus ist nicht so schnell wie der Zug.', ['som', 'enn', 'så'], 'som', 'B1-jo-desto')
L.cw('Vi må ___ ned på utgiftene.', 'Wir müssen die Ausgaben kürzen.', ['kutte', 'spare', 'tjene'], 'kutte', 'B1-jo-desto')
L.cw('Hun ___ godt som lege.', 'Sie verdient gut als Ärztin.', ['tjener', 'sparer', 'skylder'], 'tjener', 'B1-jo-desto')
L.build('Je älter ich werde, desto mehr verstehe ich.', 'Jo eldre jeg blir , jo mer forstår jeg .', ['jo mer jeg forstår', 'blir jeg'], 'B1-jo-desto')
L.build('Je weniger wir fahren, desto mehr sparen wir.', 'Jo mindre vi kjører , jo mer sparer vi .', ['vi sparer', 'kjører vi'], 'B1-jo-desto')
L.build('Das ist dreimal so teuer.', 'Det er tre ganger så dyrt .', ['enn'], 'B1-jo-desto')
L.fix('Jo mer man jobber, jo man tjener mer.', 'Jo mer man jobber, jo mer tjener man.', 'order', 'jo + Komparativ + Verb + Subjekt.', 'B1-jo-desto')
L.fix('Det er dobbelt så dyrt enn hjemme.', 'Det er dobbelt så dyrt som hjemme.', 'word', 'så … som.', 'B1-jo-desto')
L.fix('Jo tidligere kommer du, jo bedre er det.', 'Jo tidligere du kommer, jo bedre er det.', 'order', 'Erster Teil: Subjekt vor Verb.', 'B1-jo-desto')
L.tno('Je früher, desto besser.', ['Jo før, desto bedre.', 'Jo før, jo bedre.', 'Jo tidligere, desto bedre.', 'Jo tidligere, jo bedre.'], 'B1-jo-desto')
L.tno('Das Essen ist doppelt so teuer wie in Deutschland.', ['Maten er dobbelt så dyr som i Tyskland.'], 'B1-jo-desto')
L.tno('Wir sparen auf ein neues Auto.', ['Vi sparer til en ny bil.'], 'B1-jo-desto')
L.tde('Utgiftene er større enn inntektene.', ['Die Ausgaben sind größer als die Einnahmen.', 'Die Ausgaben sind höher als das Einkommen.'], 'B1-jo-desto')
L.word_in('Ausgabe', 'utgift', None, 'B1-jo-desto')
L.word_in('Einkommen', 'inntekt', None, 'B1-jo-desto')
L.word_in('verdienen', 'tjene', None, 'B1-jo-desto')
L.listen('Was sagt die Mutter?', 'Jo bedre vi planlegger, jo mindre kaster vi.', ['Je besser wir planen, desto weniger werfen wir weg.', 'Wir müssen mehr kaufen.', 'Planen ist zu schwer.'], 'Je besser wir planen, desto weniger werfen wir weg.')
L.listen('Wie viel wollen sie monatlich sparen?', 'Målet er å spare 5 000 kroner i måneden.', ['5 000 Kronen', '500 Kronen', '50 000 Kronen'], '5 000 Kronen')
L.dict('Jo mer du sparer nå, jo bedre har du det senere.', 'Je mehr du jetzt sparst, desto besser hast du es später.')
L.dict('Strømmen var tre ganger så dyr i desember.', 'Der Strom war im Dezember dreimal so teuer.')
L.open('Gib einem Freund fünf Spartipps für den Alltag in Norwegen. Benutze mindestens zweimal «jo … jo/desto» und einmal «dobbelt så» oder «ikke så … som».',
       ['jo … jo', 'jo … desto', 'dobbelt så', 'ikke så … som', 'kutte ned på'],
       '1. Lag matpakke: Lunsj på kafé er nesten dobbelt så dyrt som å ta med mat hjemmefra. 2. Jo mer du sykler, jo mindre bruker du på buss og bensin. 3. Kjøp klær på gjenbruk – det er ikke så dyrt som nytt. 4. Planlegg middagene for hele uka. Jo bedre du planlegger, desto mindre mat kaster du. 5. Kutt ned på strømmen: Senk temperaturen om natta.',
       ['Strukturen korrekt.', 'Wortstellung im jo-Satz.'])
L.speak('Jo mer vi sparer nå, jo bedre ferie får vi neste sommer.', 'Je mehr wir jetzt sparen, desto besseren Urlaub haben wir nächsten Sommer.')
L.save()

# ---------------- L03 Wohnung, Kredit, egal wie ----------------
L = Lesson('B1-M21-L03', 'Boligmarkedet: uansett hva det koster',
           ['Über Wohnungskauf und -miete sprechen', '«uansett» + Fragewort (egal wie/was/wann) benutzen', 'Die Wörter depositum, egenkapital und budrunde verstehen'], 'B1-M21-L02')
L.rule('B1-uansett', 'uansett + Fragewort = egal …',
       ['uansett hva = egal was: Uansett hva det koster, vil vi bo her.',
        'uansett hvor (mye/lenge/stor) = egal wo / wie viel / wie lange: Uansett hvor mye jeg sparer, er det ikke nok.',
        'uansett hvem / når / hvordan = egal wer / wann / wie.',
        'Wortstellung: Der uansett-Teil ist ein Nebensatz (Subjekt vor Verb). Danach folgt der Hauptsatz – oft MIT Inversion, aber auch ohne ist möglich: Uansett hva du sier, gjør jeg det. / Uansett hva du sier, jeg gjør det. (Umgangssprache)',
        'Allein: uansett = sowieso, auf jeden Fall: Jeg kommer uansett. (Ich komme auf jeden Fall.)',
        'Ähnlich: hva som enn skjer (was auch immer passiert), hvor enn du er (wo immer du bist).'],
       table=(['Norwegisch', 'Deutsch'], [['uansett hva', 'egal was'], ['uansett hvor mye', 'egal wie viel'], ['uansett når', 'egal wann'], ['uansett hvem', 'egal wer'], ['uansett', 'sowieso, auf jeden Fall']]),
       ex=[('Uansett hvor mye vi byr, får vi ikke leiligheten.', 'Egal wie viel wir bieten, wir bekommen die Wohnung nicht.'), ('Uansett hva som skjer, ringer jeg deg.', 'Egal was passiert, ich rufe dich an.'), ('Det blir dyrt uansett.', 'Es wird sowieso teuer.')],
       mistakes=[('Uansett hva koster det …', 'Uansett hva det koster …', 'Nebensatz: Subjekt vor Verb.'), ('Uansett hva skjer …', 'Uansett hva som skjer …', 'hva als Subjekt braucht «som».'), ('Egal hva …', 'Uansett hva …', 'egal ist kein norwegisches Wort.')])
L.word('uansett', 'egal; sowieso', 'adv', 'Jeg kommer uansett.', 'Ich komme auf jeden Fall.')
L.noun('bolig', 'm', 'Wohnung, Wohnraum', 'boligen', 'boliger', 'boligene', 'Boligprisene stiger.', 'Die Wohnungspreise steigen.')
L.noun('depositum', 'n', 'Kaution', 'depositumet', 'depositum', 'depositumene', 'Depositumet er tre måneders leie.', 'Die Kaution beträgt drei Monatsmieten.')
L.mass('egenkapital', 'm', 'Eigenkapital', 'Du trenger ti prosent egenkapital.', 'Du brauchst zehn Prozent Eigenkapital.')
L.noun('visning', 'm', 'Besichtigung', 'visningen', 'visninger', 'visningene', 'Det var femti personer på visningen.', 'Bei der Besichtigung waren fünfzig Personen.')
L.noun('budrunde', 'm', 'Bieterrunde', 'budrunden', 'budrunder', 'budrundene', 'Budrunden var veldig spennende.', 'Die Bieterrunde war sehr spannend.')
L.noun('megler', 'm', 'Makler(in)', 'megleren', 'meglere', 'meglerne', 'Megleren ringte meg i går.', 'Der Makler hat mich gestern angerufen.')
L.noun('leie', 'm', 'Miete', 'leien', 'leier', 'leiene', 'Leien er 14 000 kroner i måneden.', 'Die Miete beträgt 14 000 Kronen im Monat.', defSgAlt='leia')
L.verb('by', 'bieten', 'byr', 'bød', 'har budt', 'Vi bød 3,2 millioner.', 'Wir boten 3,2 Millionen.')
L.verb('stige', 'steigen', 'stiger', 'steg', 'har steget', 'Prisene har steget mye.', 'Die Preise sind stark gestiegen.')
L.examples([('Uansett hvor man bor i Oslo, er det dyrt.', 'Egal wo man in Oslo wohnt, es ist teuer.'), ('Vi var på fem visninger før vi fant leiligheten.', 'Wir waren bei fünf Besichtigungen, bevor wir die Wohnung fanden.'),
            ('Banken krever ti prosent egenkapital.', 'Die Bank verlangt zehn Prozent Eigenkapital.'), ('Megleren sa at budrunden starter i morgen klokka tolv.', 'Der Makler sagte, dass die Bieterrunde morgen um zwölf beginnt.'), ('Hun vil flytte uansett.', 'Sie will sowieso umziehen.')])
L.reading('Å kjøpe bolig i Norge', [('Rundt 80 prosent av nordmenn eier boligen de bor i.', 'Rund 80 Prozent der Norweger besitzen die Wohnung, in der sie wohnen.'),
                                    ('Mange mener at det lønner seg å kjøpe, uansett hvor høye rentene er.', 'Viele meinen, dass es sich lohnt zu kaufen, egal wie hoch die Zinsen sind.'),
                                    ('For å få lån må man ha minst ti prosent egenkapital.', 'Um einen Kredit zu bekommen, muss man mindestens zehn Prozent Eigenkapital haben.'),
                                    ('Når man har funnet en bolig, går man på visning og legger inn bud via megleren.', 'Wenn man eine Wohnung gefunden hat, geht man zur Besichtigung und gibt über den Makler ein Gebot ab.'),
                                    ('I populære områder kan budrunden bli svært stressende, og prisen ender ofte over prisantydningen.', 'In beliebten Gegenden kann die Bieterrunde sehr stressig werden, und der Preis endet oft über dem Angebotspreis.'),
                                    ('De som leier, må vanligvis betale et depositum på tre måneders leie.', 'Wer mietet, muss normalerweise eine Kaution von drei Monatsmieten zahlen.')],
          [('Wie viele Norweger besitzen ihre Wohnung?', ['Rund 80 %', 'Rund 50 %', 'Rund 30 %'], 'Rund 80 %'),
           ('Wie viel Eigenkapital braucht man?', ['Mindestens 10 %', 'Mindestens 50 %', 'Keins'], 'Mindestens 10 %'),
           ('Wie hoch ist die Kaution beim Mieten normalerweise?', ['Drei Monatsmieten', 'Eine Monatsmiete', 'Zehn Prozent'], 'Drei Monatsmieten')])
L.cw('___ hva det koster, vil vi bo her.', 'Egal was es kostet, wir wollen hier wohnen.', ['Uansett', 'Egal', 'Selv om'], 'Uansett', 'B1-uansett')
L.cw('Uansett hva ___ skjer, ringer jeg deg.', 'Egal was passiert, ich rufe dich an.', ['som', 'det', 'at'], 'som', 'B1-uansett')
L.cw('Jeg kommer ___.', 'Ich komme auf jeden Fall.', ['uansett', 'likevel at', 'egal'], 'uansett', 'B1-uansett')
L.cw('Depositumet er tre måneders ___.', 'Die Kaution beträgt drei Monatsmieten.', ['leie', 'lån', 'rente'], 'leie', 'B1-uansett')
L.cw('Vi ___ 3,2 millioner for leiligheten.', 'Wir boten 3,2 Millionen für die Wohnung.', ['bød', 'byd', 'budde'], 'bød', 'B1-uansett')
L.cw('Prisene har ___ mye.', 'Die Preise sind stark gestiegen.', ['steget', 'steg', 'stiget'], 'steget', 'B1-uansett')
L.build('Egal wie viel ich spare, es reicht nicht.', 'Uansett hvor mye jeg sparer , er det ikke nok .', ['sparer jeg'], 'B1-uansett')
L.build('Egal wer kommt, wir fangen um acht an.', 'Uansett hvem som kommer , begynner vi klokka åtte .', ['hvem kommer'], 'B1-uansett')
L.fix('Uansett hva koster det, kjøper vi det.', 'Uansett hva det koster, kjøper vi det.', 'order', 'Nebensatz: Subjekt vor Verb.', 'B1-uansett')
L.fix('Uansett hva skjer, er jeg her.', 'Uansett hva som skjer, er jeg her.', 'missing', 'hva als Subjekt: hva som.', 'B1-uansett')
L.fix('Egal hvor du bor, er det dyrt.', 'Uansett hvor du bor, er det dyrt.', 'word', 'uansett statt egal.', 'B1-uansett')
L.vconj('by – Präteritum', 'unregelmäßig', ['bød'], 'B1-uansett')
L.vconj('stige – Präteritum', 'unregelmäßig', ['steg'], 'B1-uansett')
L.tno('Egal was passiert, ich rufe dich an.', ['Uansett hva som skjer, ringer jeg deg.'], 'B1-uansett')
L.tno('Es wird sowieso teuer.', ['Det blir dyrt uansett.', 'Det blir uansett dyrt.'], 'B1-uansett')
L.tno('Bei der Besichtigung waren viele Leute.', ['Det var mange folk på visningen.', 'Det var mange på visningen.'], 'B1-uansett')
L.tde('Banken krever ti prosent egenkapital.', ['Die Bank verlangt zehn Prozent Eigenkapital.'], 'B1-uansett')
L.word_in('Kaution', 'depositum', None, 'B1-uansett')
L.word_in('Besichtigung', 'visning', None, 'B1-uansett')
L.word_in('Makler', 'megler', None, 'B1-uansett')
L.listen('Was muss man für einen Kredit haben?', 'For å få lån må man ha minst ti prosent egenkapital.', ['Zehn Prozent Eigenkapital', 'Einen festen Job', 'Ein Auto'], 'Zehn Prozent Eigenkapital')
L.listen('Wo endet der Preis oft?', 'Prisen ender ofte over prisantydningen.', ['Über dem Angebotspreis', 'Unter dem Angebotspreis', 'Genau beim Angebotspreis'], 'Über dem Angebotspreis')
L.dict('Uansett hvor mye vi byr, får vi ikke leiligheten.', 'Egal wie viel wir bieten, wir bekommen die Wohnung nicht.')
L.dict('Banken krever ti prosent egenkapital.', 'Die Bank verlangt zehn Prozent Eigenkapital.')
L.essay('Kaufen oder mieten? Schreibe deine Meinung (100–120 Wörter) über den Wohnungsmarkt. Benutze mindestens zweimal «uansett», Wörter der Lektion (egenkapital, depositum, rente, visning) und «jo … jo».',
        ['uansett', 'egenkapital', 'depositum', 'rente', 'jo … jo'],
        'I Norge er det nesten en tradisjon å eie sin egen bolig. Mange sier at man bør kjøpe uansett hva det koster, fordi leie bare er «å kaste bort penger». Jeg er ikke helt enig. For å kjøpe trenger man minst ti prosent egenkapital, og når rentene stiger, blir lånet fort dyrt. Jo høyere rentene er, jo mindre penger har man igjen til andre ting. Å leie er mer fleksibelt: Man betaler et depositum, og man kan flytte når man vil. Uansett hva man velger, er det viktig å lage et realistisk budsjett. For meg passer det best å leie noen år til før jeg bestemmer meg.',
        ['uansett korrekt.', 'Argumente.'], minWords=100)
L.speak('Uansett hvor mye vi sparer, er leilighetene i Oslo for dyre.', 'Egal wie viel wir sparen, die Wohnungen in Oslo sind zu teuer.')
L.save()
