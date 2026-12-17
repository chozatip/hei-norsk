import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Wohnungssuche ----------------
L = Lesson('A2-M19-L01', 'Leilighet til leie: Wohnungssuche',
           ['Eine Wohnungsanzeige verstehen', 'Bei einer Besichtigung Fragen stellen', 'Über Miete, Kaution und Nebenkosten sprechen'], 'A2-M18-L03')
L.rule('A2-leie', 'Wohnung mieten',
       ['leie (mieten) – leie ut (vermieten). Utleier (Vermieter), leietaker (Mieter).',
        'Kosten: husleie (Miete) per måned, depositum (Kaution, meist drei Monatsmieten), strøm (Strom) – inkludert oder i tillegg (zusätzlich).',
        'Anzeige: 2-roms = Wohnzimmer + 1 Schlafzimmer. Møblert / umøblert, ledig fra 1. mars (frei ab), visning (Besichtigung) på søndag kl. 14.',
        'Vertrag: en husleiekontrakt; oft für drei Jahre. Oppsigelsestid (Kündigungsfrist): meist tre Monate.'],
       table=(['Wort', 'Deutsch'], [['husleie', 'Miete'], ['depositum', 'Kaution'], ['visning', 'Besichtigung'], ['møblert', 'möbliert'], ['ledig fra', 'frei ab'], ['oppsigelsestid', 'Kündigungsfrist']]),
       ex=[('Husleia er 12 000 kroner i måneden.', 'Die Miete beträgt 12 000 Kronen im Monat.'), ('Er strøm inkludert i husleia?', 'Ist der Strom in der Miete enthalten?'), ('Leiligheten er ledig fra 1. april.', 'Die Wohnung ist ab 1. April frei.')],
       mistakes=[('Jeg leier ut en leilighet (als Mieter).', 'Jeg leier en leilighet.', 'leie = mieten, leie ut = vermieten.'), ('en 2-roms med to soverom', 'en 3-roms med to soverom', 'Zimmerzahl inklusive Wohnzimmer.')])
L.mass('husleie', 'm', 'Miete', 'Husleia er høy i Oslo.', 'Die Miete ist hoch in Oslo.')
L.noun('depositum', 'n', 'Kaution', 'depositumet', 'depositum', 'depositumene', 'Depositumet er tre måneders leie.', 'Die Kaution beträgt drei Monatsmieten.')
L.noun('visning', 'm', 'Besichtigung', 'visningen', 'visninger', 'visningene', 'Visningen er på søndag.', 'Die Besichtigung ist am Sonntag.')
L.noun('utleier', 'm', 'Vermieter(in)', 'utleieren', 'utleiere', 'utleierne', 'Jeg må ringe utleieren.', 'Ich muss den Vermieter anrufen.')
L.noun('kontrakt', 'm', 'Vertrag', 'kontrakten', 'kontrakter', 'kontraktene', 'Vi skrev under kontrakten.', 'Wir haben den Vertrag unterschrieben.')
L.mass('strøm', 'm', 'Strom', 'Strømmen er dyr om vinteren.', 'Der Strom ist im Winter teuer.')
L.adj('møblert', 'möbliert', 'møblert', 'møblerte', 'en møblert leilighet', 'eine möblierte Wohnung')
L.adj('ledig', 'frei, verfügbar', 'ledig', 'ledige', 'Rommet er ledig fra mai.', 'Das Zimmer ist ab Mai frei.')
L.verb('leie ut', 'vermieten', 'leier ut', 'leide ut', 'har leid ut', 'De leier ut kjelleren.', 'Sie vermieten den Keller.')
L.verb('skrive under', 'unterschreiben', 'skriver under', 'skrev under', 'har skrevet under', 'Skriv under her.', 'Unterschreiben Sie hier.')
L.examples([('Vi leter etter en 3-roms i nærheten av sentrum.', 'Wir suchen eine Dreizimmerwohnung in der Nähe des Zentrums.'), ('Er det lov å ha husdyr?', 'Sind Haustiere erlaubt?'),
            ('Strøm kommer i tillegg.', 'Strom kommt dazu.'), ('Når kan vi flytte inn?', 'Wann können wir einziehen?'), ('Depositumet settes inn på en egen konto.', 'Die Kaution wird auf ein eigenes Konto eingezahlt.')])
L.reading('Annonse på Finn.no', [('Lys og fin 2-roms leilighet på Grünerløkka til leie.', 'Helle, schöne Zweizimmerwohnung in Grünerløkka zu vermieten.'),
                                 ('Leiligheten er 48 kvadratmeter og ligger i tredje etasje.', 'Die Wohnung hat 48 Quadratmeter und liegt im dritten Stock.'),
                                 ('Husleie: 14 500 kroner per måned. Strøm og internett kommer i tillegg.', 'Miete: 14 500 Kronen pro Monat. Strom und Internet kommen dazu.'),
                                 ('Depositum: tre måneders leie. Ledig fra 1. februar.', 'Kaution: drei Monatsmieten. Frei ab 1. Februar.'),
                                 ('Ikke husdyr, ikke røyking. Visning søndag klokka 13.', 'Keine Haustiere, Nichtraucher. Besichtigung Sonntag um 13 Uhr.')],
          [('Wie groß ist die Wohnung?', ['48 m²', '84 m²', '2 m²'], '48 m²'),
           ('Was ist nicht in der Miete enthalten?', ['Strom und Internet', 'Wasser', 'Alles inklusive'], 'Strom und Internet'),
           ('Wie hoch ist die Kaution?', ['Drei Monatsmieten', 'Eine Monatsmiete', '14 500 Kronen'], 'Drei Monatsmieten')])
L.dialog('På visning', 'Bei einer Wohnungsbesichtigung.', ('Interessent', 'Utleier'), [
    ('A', 'Hei! Er strøm inkludert i husleia?', 'Hallo! Ist der Strom in der Miete enthalten?'),
    ('B', 'Nei, den kommer i tillegg. Vanligvis rundt 800 kroner i måneden.', 'Nein, er kommt dazu. Normalerweise etwa 800 Kronen im Monat.'),
    ('A', 'Og er det lov å ha katt?', 'Und darf man eine Katze haben?'),
    ('B', 'Dessverre ikke. Naboen er allergisk.', 'Leider nicht. Der Nachbar ist allergisch.'),
    ('A', 'Ok. Hvor lang er oppsigelsestiden?', 'Okay. Wie lang ist die Kündigungsfrist?'),
    ('B', 'Tre måneder. Hvis du er interessert, kan du sende meg en melding i kveld.', 'Drei Monate. Wenn du interessiert bist, kannst du mir heute Abend eine Nachricht schicken.')])
L.cw('Er strøm ___ i husleia?', 'Ist der Strom in der Miete enthalten?', ['inkludert', 'i tillegg', 'ledig'], 'inkludert', 'A2-leie')
L.cw('Leiligheten er ___ fra 1. mars.', 'Die Wohnung ist ab 1. März frei.', ['ledig', 'møblert', 'leid'], 'ledig', 'A2-leie')
L.cw('Vi ___ en leilighet i sentrum.', 'Wir mieten eine Wohnung im Zentrum.', ['leier', 'leier ut', 'låner'], 'leier', 'A2-leie')
L.cw('De ___ kjelleren til studenter.', 'Sie vermieten den Keller an Studenten.', ['leier ut', 'leier', 'selger'], 'leier ut', 'A2-leie')
L.word_in('Kaution', 'depositum', None, 'A2-leie')
L.word_in('Besichtigung', 'visning', None, 'A2-leie')
L.word_in('Miete', ['husleie', 'leie'], None, 'A2-leie')
L.cont('Når kan vi flytte inn?', 'Wann können wir einziehen?', ['Leiligheten er ledig fra 1. mai.', 'Leiligheten er ledig om 1. mai.', 'Leiligheten leier ut i mai.'], 'Leiligheten er ledig fra 1. mai.')
L.fix('Jeg leier ut en leilighet hos en gammel dame (ich bin Mieter).', 'Jeg leier en leilighet hos en gammel dame.', 'word', 'Als Mieter: leie.', 'A2-leie')
L.tno('Die Miete beträgt 12 000 Kronen im Monat.', ['Husleia er 12 000 kroner i måneden.', 'Husleien er 12 000 kroner i måneden.', 'Husleia er 12 000 kroner per måned.'], 'A2-leie')
L.tno('Sind Haustiere erlaubt?', 'Er det lov å ha husdyr?', 'A2-leie')
L.tno('Wann können wir einziehen?', 'Når kan vi flytte inn?', 'A2-leie')
L.tde('Strøm kommer i tillegg.', ['Strom kommt dazu.', 'Strom kommt noch hinzu.', 'Strom wird extra berechnet.'], 'A2-leie')
L.listen('Wie viel kostet der Strom ungefähr?', 'Vanligvis rundt 800 kroner i måneden.', ['800 Kronen', '8 000 Kronen', '80 Kronen'], '800 Kronen')
L.listen('Warum ist keine Katze erlaubt?', 'Dessverre ikke. Naboen er allergisk.', ['Der Nachbar ist allergisch.', 'Die Wohnung ist zu klein.', 'Der Vermieter mag keine Katzen.'], 'Der Nachbar ist allergisch.')
L.dict('Er det lov å ha husdyr?', 'Sind Haustiere erlaubt?')
L.dict('Leiligheten er ledig fra 1. april.', 'Die Wohnung ist ab 1. April frei.')
L.message('Schreibe auf eine Wohnungsanzeige: Stelle dich kurz vor, sage, warum du dich interessierst, und stelle drei Fragen (Strom, Haustiere, Einzugstermin).',
          ['jeg er interessert i', 'er strøm inkludert', 'er det lov å', 'når kan jeg flytte inn'],
          'Hei! Jeg heter Paul og er 31 år. Jeg jobber som ingeniør og er interessert i leiligheten på Grünerløkka. Er strøm inkludert i husleia? Er det lov å ha en liten hund? Og når kan jeg flytte inn? Jeg kommer gjerne på visning på søndag. Hilsen Paul',
          ['Höflich, klare Fragen.', 'Wortschatz der Lektion.'], minWords=40)
L.speak('Er strøm inkludert i husleia, og når kan vi flytte inn?', 'Ist der Strom in der Miete enthalten, und wann können wir einziehen?')
L.save()

# ---------------- L02 Hausordnung und Nachbarn ----------------
L = Lesson('A2-M19-L02', 'Naboer og husordensregler',
           ['Hausregeln und Mülltrennung verstehen', 'Höflich mit Nachbarn ein Problem ansprechen', 'Sich entschuldigen und einen Kompromiss finden'], 'A2-M19-L01')
L.rule('A2-nabo', 'Regeln und höfliche Beschwerden',
       ['Regeln: Det er ikke lov å … (Es ist nicht erlaubt, …). Man må … / Man skal … Det skal være ro etter klokka 23 (Ruhe nach 23 Uhr).',
        'man = man: Man sorterer søppel i Norge.',
        'Höflich beschweren: Unnskyld at jeg forstyrrer, men … (Entschuldige die Störung, aber …). Kunne du være så snill å …? (Wärst du so nett, …?)',
        'Entschuldigen: Beklager! Det var ikke meningen. (Das war nicht meine Absicht.) Det skal ikke skje igjen.'],
       ex=[('Kunne du være så snill å skru ned musikken?', 'Wärst du so nett, die Musik leiser zu machen?'), ('Det er ikke lov å sykle i gården.', 'Im Hof ist Radfahren nicht erlaubt.'), ('Beklager, det var ikke meningen.', 'Entschuldigung, das war nicht meine Absicht.')],
       mistakes=[('Kunne du være så snill og skru ned?', 'Kunne du være så snill å skru ned?', 'Schriftsprache: å + Infinitiv (og hört man auch).'), ('Det er ikke lov sykle.', 'Det er ikke lov å sykle.', 'lov å + Infinitiv.')])
L.mass('søppel', 'n', 'Müll', 'Søppelet hentes på tirsdag.', 'Der Müll wird am Dienstag abgeholt.')
L.mass('matavfall', 'n', 'Bioabfall', 'Matavfall skal i grønn pose.', 'Bioabfall kommt in die grüne Tüte.')
L.noun('pose', 'm', 'Tüte, Beutel', 'posen', 'poser', 'posene', 'Plast skal i egen pose.', 'Plastik kommt in eine eigene Tüte.')
L.noun('dugnad', 'm', 'gemeinsame freiwillige Arbeit', 'dugnaden', 'dugnader', 'dugnadene', 'På lørdag er det dugnad i borettslaget.', 'Am Samstag ist Gemeinschaftsarbeit in der Wohnanlage.')
L.noun('borettslag', 'n', 'Wohnungsgenossenschaft', 'borettslaget', 'borettslag', 'borettslagene', 'Vi bor i et borettslag.', 'Wir wohnen in einer Wohnungsgenossenschaft.')
L.noun('gård', 'm', 'Hof; Bauernhof', 'gården', 'gårder', 'gårdene', 'Barna leker i gården.', 'Die Kinder spielen im Hof.')
L.mass('ro', 'm', 'Ruhe', 'Det skal være ro etter klokka elleve.', 'Ab elf Uhr soll Ruhe sein.')
L.verb('sortere', 'sortieren, trennen', 'sorterer', 'sorterte', 'har sortert', 'Vi sorterer plast og papir.', 'Wir trennen Plastik und Papier.')
L.verb('forstyrre', 'stören', 'forstyrrer', 'forstyrret', 'har forstyrret', 'Unnskyld at jeg forstyrrer.', 'Entschuldige die Störung.')
L.verb('skru ned', 'leiser drehen', 'skrur ned', 'skrudde ned', 'har skrudd ned', 'Kan du skru ned musikken?', 'Kannst du die Musik leiser machen?')
L.verb('klage', 'sich beschweren', 'klager', 'klaget', 'har klaget', 'Naboen klaget på bråket.', 'Der Nachbar hat sich über den Lärm beschwert.')
L.examples([('I Norge sorterer man søppel: matavfall, plast, papir og restavfall.', 'In Norwegen trennt man den Müll: Bioabfall, Plastik, Papier und Restmüll.'), ('Unnskyld at jeg forstyrrer, men hunden din bjeffer hele dagen.', 'Entschuldige die Störung, aber dein Hund bellt den ganzen Tag.'),
            ('Det er dugnad på lørdag – alle må hjelpe til.', 'Am Samstag ist Gemeinschaftsarbeit – alle müssen mithelfen.'), ('Det er ikke lov å grille på balkongen.', 'Auf dem Balkon darf man nicht grillen.'), ('Det skal ikke skje igjen.', 'Das wird nicht wieder vorkommen.')])
L.dialog('Bråk om natta', 'Eine Nachbarin klingelt am Sonntagvormittag.', ('Nabo', 'Student'), [
    ('A', 'Hei, unnskyld at jeg forstyrrer. Jeg bor i etasjen under.', 'Hallo, entschuldige die Störung. Ich wohne im Stockwerk darunter.'),
    ('B', 'Hei! Er det noe galt?', 'Hallo! Stimmt etwas nicht?'),
    ('A', 'Det var veldig mye bråk her i natt, til klokka tre. Jeg måtte opp klokka seks.', 'Es war heute Nacht sehr laut hier, bis drei Uhr. Ich musste um sechs aufstehen.'),
    ('B', 'Å, beklager! Vi hadde fest. Det var ikke meningen å vekke deg.', 'Oh, Entschuldigung! Wir hatten eine Party. Es war nicht unsere Absicht, dich zu wecken.'),
    ('A', 'Det går fint én gang, men det skal være ro etter elleve.', 'Einmal ist das okay, aber nach elf soll Ruhe sein.'),
    ('B', 'Det skal ikke skje igjen. Neste gang sier vi fra på forhånd.', 'Das wird nicht wieder vorkommen. Nächstes Mal sagen wir vorher Bescheid.')])
L.cw('Det er ikke lov ___ grille på balkongen.', 'Auf dem Balkon darf man nicht grillen.', ['å', '–', 'til'], 'å', 'A2-nabo')
L.cw('Unnskyld at jeg ___.', 'Entschuldige die Störung.', ['forstyrrer', 'forstyrre', 'stopper'], 'forstyrrer', 'A2-nabo')
L.cw('Kunne du være så snill å ___ ned musikken?', 'Wärst du so nett, die Musik leiser zu machen?', ['skru', 'skrur', 'skrudd'], 'skru', 'A2-nabo')
L.cw('Matavfall skal i den grønne ___.', 'Bioabfall kommt in die grüne Tüte.', ['posen', 'pose', 'poser'], 'posen', 'A2-nabo')
L.cw('I Norge sorterer ___ søppel.', 'In Norwegen trennt man den Müll.', ['man', 'en man', 'de man'], 'man', 'A2-nabo')
L.cont('Det var mye bråk i natt.', 'Es war heute Nacht sehr laut.', ['Beklager, det var ikke meningen.', 'Beklager, det var ikke min mening.', 'Takk, det var en fin fest.'], 'Beklager, det var ikke meningen.', rule='A2-nabo')
L.fix('Det er ikke lov sykle her.', 'Det er ikke lov å sykle her.', 'missing', 'lov å + Infinitiv.', 'A2-nabo')
L.tno('Entschuldige die Störung, aber die Musik ist sehr laut.', ['Unnskyld at jeg forstyrrer, men musikken er veldig høy.', 'Unnskyld at jeg forstyrrer, men musikken er veldig høylytt.'], 'A2-nabo')
L.tno('Das wird nicht wieder vorkommen.', 'Det skal ikke skje igjen.', 'A2-nabo')
L.tno('Wir trennen Plastik und Papier.', 'Vi sorterer plast og papir.', 'A2-nabo')
L.tde('Det er dugnad på lørdag – alle må hjelpe til.', ['Am Samstag ist Gemeinschaftsarbeit – alle müssen mithelfen.', 'Am Samstag ist Dugnad – alle müssen helfen.'], 'A2-nabo')
L.pick('Was ist ein «dugnad»?', ['Gemeinsame freiwillige Arbeit, z. B. im Hof', 'Ein Fest der Nachbarn', 'Eine Hausversammlung mit Strafen'], 'Gemeinsame freiwillige Arbeit, z. B. im Hof', prompt='Landeskunde', rule='A2-nabo')
L.listen('Bis wann war es laut?', 'Det var veldig mye bråk her i natt, til klokka tre.', ['Bis drei Uhr', 'Bis elf Uhr', 'Bis sechs Uhr'], 'Bis drei Uhr')
L.listen('Was versprechen die Studenten?', 'Neste gang sier vi fra på forhånd.', ['Vorher Bescheid zu sagen', 'Keine Partys mehr', 'Leiser zu sein'], 'Vorher Bescheid zu sagen')
L.dict('Det er ikke lov å grille på balkongen.', 'Auf dem Balkon darf man nicht grillen.')
L.dict('Unnskyld at jeg forstyrrer, men hunden din bjeffer hele dagen.', 'Entschuldige die Störung, aber dein Hund bellt den ganzen Tag.')
L.message('Schreibe eine höfliche Nachricht an deinen Nachbarn: Sein Fahrrad steht immer vor deiner Tür. Bitte ihn freundlich, es woanders abzustellen.',
          ['unnskyld at jeg', 'kunne du være så snill å', 'det er ikke lov å', 'takk på forhånd'],
          'Hei! Unnskyld at jeg forstyrrer. Sykkelen din står ofte foran døra mi, og det er vanskelig å komme inn med barnevogna. Kunne du være så snill å sette den i sykkelboden? Det er egentlig ikke lov å ha sykler i gangen. Takk på forhånd! Hilsen Lina, 2. etasje',
          ['Höflicher Ton.', 'å + Infinitiv nach «snill» und «lov».'], minWords=35)
L.speak('Unnskyld at jeg forstyrrer, men kunne du være så snill å skru ned musikken?', 'Entschuldige die Störung, aber wärst du so nett, die Musik leiser zu machen?')
L.save()

# ---------------- L03 Behörden und Bank ----------------
L = Lesson('A2-M19-L03', 'Bank, post og offentlige kontorer',
           ['Ein Konto eröffnen und Bankwörter benutzen', 'Wichtige Behörden kennen (Skatteetaten, NAV, kommunen)', 'Formulare verstehen und ausfüllen'], 'A2-M19-L02')
L.text('Viktige kontorer', ['Skatteetaten: hier meldet man sich beim Einwohnermeldeamt (folkeregisteret) an und bekommt eine Personennummer (fødselsnummer oder D-nummer). Hier gibt es auch die Steuerkarte (skattekort).',
                            'NAV: Arbeitsagentur und Sozialversicherung (Arbeitslosengeld, Kindergeld, Krankengeld).',
                            'Kommunen (Gemeinde): Kindergartenplatz, Schule, Müll, Bauanträge.',
                            'Bank: Für ein Konto braucht man meist eine Personennummer. Mit BankID loggt man sich bei fast allen Behörden online ein.'])
L.rule('A2-skjema', 'Formulare und Ämter',
       ['Formular: fylle ut et skjema (ausfüllen), skrive under (unterschreiben), legge ved (beilegen), sende inn (einreichen).',
        'Felder: fornavn, etternavn, fødselsdato, fødselsnummer, adresse, postnummer, poststed, statsborgerskap, sivilstand (gift / ugift / samboer).',
        'Bank: åpne en konto, kontonummer, overføre penger (überweisen), betale regninger, nettbank, BankID.',
        'Anfragen: Jeg vil gjerne … Hva trenger jeg? Hvilke dokumenter må jeg ta med?'],
       ex=[('Jeg vil gjerne åpne en konto.', 'Ich möchte gern ein Konto eröffnen.'), ('Du må fylle ut skjemaet og legge ved en kopi av passet.', 'Du musst das Formular ausfüllen und eine Kopie des Passes beilegen.')],
       mistakes=[('Jeg vil åpne et konto.', 'Jeg vil åpne en konto.', 'en konto.'), ('fylle inn et skjema', 'fylle ut et skjema', 'ausfüllen = fylle ut.')])
L.noun('konto', 'm', 'Konto', 'kontoen', 'kontoer', 'kontoene', 'Jeg vil åpne en konto.', 'Ich möchte ein Konto eröffnen.')
L.noun('skjema', 'n', 'Formular', 'skjemaet', 'skjemaer', 'skjemaene', 'Fyll ut skjemaet.', 'Füll das Formular aus.')
L.noun('regning', 'm', 'Rechnung', 'regningen', 'regninger', 'regningene', 'Jeg betaler regningene i nettbanken.', 'Ich bezahle die Rechnungen im Onlinebanking.')
L.noun('fødselsnummer', 'n', 'Personennummer (11 Ziffern)', 'fødselsnummeret', 'fødselsnummer', 'fødselsnumrene', 'Hva er fødselsnummeret ditt?', 'Wie ist deine Personennummer?')
L.noun('skattekort', 'n', 'Steuerkarte', 'skattekortet', 'skattekort', 'skattekortene', 'Du må bestille skattekort.', 'Du musst eine Steuerkarte bestellen.')
L.noun('kommune', 'm', 'Gemeinde', 'kommunen', 'kommuner', 'kommunene', 'Kommunen har ansvar for barnehagene.', 'Die Gemeinde ist für die Kindergärten zuständig.')
L.noun('statsborgerskap', 'n', 'Staatsangehörigkeit', 'statsborgerskapet', 'statsborgerskap', 'statsborgerskapene', 'Hvilket statsborgerskap har du?', 'Welche Staatsangehörigkeit hast du?')
L.verb('fylle ut', 'ausfüllen', 'fyller ut', 'fylte ut', 'har fylt ut', 'Har du fylt ut skjemaet?', 'Hast du das Formular ausgefüllt?')
L.verb('overføre', 'überweisen', 'overfører', 'overførte', 'har overført', 'Jeg overførte pengene i går.', 'Ich habe das Geld gestern überwiesen.')
L.verb('legge ved', 'beilegen, anhängen', 'legger ved', 'la ved', 'har lagt ved', 'Legg ved en kopi av passet.', 'Leg eine Kopie des Passes bei.')
L.examples([('Hvilke dokumenter må jeg ta med?', 'Welche Dokumente muss ich mitbringen?'), ('Du kan logge inn med BankID.', 'Du kannst dich mit BankID einloggen.'),
            ('Har du fått fødselsnummer ennå?', 'Hast du schon eine Personennummer bekommen?'), ('Regningen må betales innen den 20.', 'Die Rechnung muss bis zum 20. bezahlt werden.'), ('Jeg har overført husleia.', 'Ich habe die Miete überwiesen.')])
L.dialog('I banken', 'Ein neuer Kunde in der Bank.', ('Kunde', 'Bankansatt'), [
    ('A', 'Hei, jeg vil gjerne åpne en konto.', 'Hallo, ich möchte gern ein Konto eröffnen.'),
    ('B', 'Gjerne. Har du norsk fødselsnummer eller D-nummer?', 'Gern. Hast du eine norwegische Personennummer oder D-Nummer?'),
    ('A', 'Ja, jeg fikk fødselsnummer forrige uke.', 'Ja, ich habe letzte Woche eine Personennummer bekommen.'),
    ('B', 'Flott. Da trenger jeg passet ditt og arbeidskontrakten.', 'Toll. Dann brauche ich deinen Pass und den Arbeitsvertrag.'),
    ('A', 'Her er de. Får jeg BankID også?', 'Hier sind sie. Bekomme ich auch BankID?'),
    ('B', 'Ja, du får et brev med koder i posten om en uke.', 'Ja, du bekommst in einer Woche einen Brief mit Codes per Post.')])
L.cw('Jeg vil gjerne åpne en ___.', 'Ich möchte gern ein Konto eröffnen.', ['konto', 'kontor', 'kort'], 'konto', 'A2-skjema')
L.cw('Du må ___ ut skjemaet.', 'Du musst das Formular ausfüllen.', ['fylle', 'skrive', 'legge'], 'fylle', 'A2-skjema')
L.cw('Legg ___ en kopi av passet.', 'Leg eine Kopie des Passes bei.', ['ved', 'til', 'inn'], 'ved', 'A2-skjema')
L.cw('Jeg ___ pengene i går.', 'Ich habe das Geld gestern überwiesen.', ['overførte', 'overfører', 'overført'], 'overførte', 'A2-skjema')
L.pick('Wo bekommt man in Norwegen eine Personennummer?', ['Bei Skatteetaten', 'Bei NAV', 'Bei der Bank'], 'Bei Skatteetaten', prompt='Landeskunde', rule='A2-skjema')
L.pick('Wer ist für Kindergartenplätze zuständig?', ['Die Gemeinde (kommunen)', 'NAV', 'Skatteetaten'], 'Die Gemeinde (kommunen)', prompt='Landeskunde', rule='A2-skjema')
L.word_in('Formular', 'skjema', None, 'A2-skjema')
L.word_in('Rechnung', 'regning', None, 'A2-skjema')
L.word_in('überweisen', 'overføre', None, 'A2-skjema')
L.fix('Jeg har fylt inn skjemaet.', 'Jeg har fylt ut skjemaet.', 'word', 'ausfüllen = fylle ut.', 'A2-skjema')
L.tno('Welche Dokumente muss ich mitbringen?', 'Hvilke dokumenter må jeg ta med?', 'A2-skjema')
L.tno('Ich möchte gern ein Konto eröffnen.', 'Jeg vil gjerne åpne en konto.', 'A2-skjema')
L.tno('Du kannst dich mit BankID einloggen.', 'Du kan logge inn med BankID.', 'A2-skjema')
L.tde('Regningen må betales innen den 20.', ['Die Rechnung muss bis zum 20. bezahlt werden.', 'Die Rechnung muss bis zum Zwanzigsten bezahlt werden.'], 'A2-skjema')
L.listen('Was braucht die Bank?', 'Da trenger jeg passet ditt og arbeidskontrakten.', ['Pass und Arbeitsvertrag', 'Nur den Pass', 'Mietvertrag'], 'Pass und Arbeitsvertrag')
L.listen('Wann kommt der Brief mit den Codes?', 'Ja, du får et brev med koder i posten om en uke.', ['In einer Woche', 'Morgen', 'In einem Monat'], 'In einer Woche')
L.dict('Hvilke dokumenter må jeg ta med?', 'Welche Dokumente muss ich mitbringen?')
L.dict('Jeg har overført husleia.', 'Ich habe die Miete überwiesen.')
L.open('Fülle ein Anmeldeformular für einen Norwegischkurs mit deinen (oder ausgedachten) Daten aus und schreibe einen Satz, warum du den Kurs machen willst. Schreibe in ganzen Sätzen.',
       ['Fornavnet mitt er', 'Jeg er født', 'Adressen min er', 'Statsborgerskap', 'Jeg vil ta kurset fordi'],
       'Fornavnet mitt er Julia, og etternavnet er Schmidt. Jeg er født 3. mai 1992. Adressen min er Storgata 12, 0184 Oslo. Jeg er tysk statsborger. Jeg er gift. Jeg vil ta kurset fordi jeg trenger norsk på jobben.',
       ['Vollständige Angaben.', 'Datumsangaben richtig.'])
L.speak('Hei, jeg vil gjerne åpne en konto. Hvilke dokumenter trenger du?', 'Hallo, ich möchte gern ein Konto eröffnen. Welche Dokumente brauchst du?')
L.save()
