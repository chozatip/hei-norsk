import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Einleitung ----------------
L = Lesson('B2-M28-L01', 'Innledning og problemstilling: den Essay eröffnen',
           ['Eine Einleitung mit Einstieg, Hintergrund und Fragestellung schreiben', 'Eine klare «problemstilling» formulieren', 'Zentrale Begriffe kurz definieren'], 'B2-M27-L03')
L.rule('B2-innledning', 'Die Einleitung eines argumentierenden Textes',
       ['Eine gute innledning hat drei Teile: 1. Anslag (Einstieg, weckt Interesse) – 2. Bakgrunn (warum ist das Thema aktuell?) – 3. Problemstilling (die Frage, die der Text untersucht).',
        'Anslag-Möglichkeiten: en overraskende fakta («Hver nordmann kaster 40 kilo mat i året.») – et spørsmål – et sitat – en kort situasjon.',
        'Problemstilling: I denne teksten vil jeg drøfte om … (erörtern, ob) – Spørsmålet er om … – Jeg vil se nærmere på hvilke fordeler og ulemper … – Er det riktig at …?',
        'Begriffe klären: Med «hjemmekontor» mener jeg her … – Begrepet … brukes om …',
        'Unterschied: drøfte = erörtern (beide Seiten, offener Schluss) ↔ argumentere for = eine Seite vertreten. Im norwegischen Schulsystem ist «drøftende tekst» sehr verbreitet.',
        'Vermeiden: «I denne teksten skal jeg skrive om …» (zu banal) und gleich in der Einleitung die eigene Meinung ausbreiten.'],
       table=(['Teil', 'Funktion', 'Beispiel'], [['anslag', 'Interesse wecken', 'Hver nordmann kaster 40 kilo mat i året.'], ['bakgrunn', 'Aktualität', 'Debatten om matsvinn har blusset opp.'], ['problemstilling', 'Fragestellung', 'I denne teksten vil jeg drøfte om …'], ['begrep', 'Definition', 'Med matsvinn mener jeg …']]),
       ex=[('Hver nordmann kaster i snitt 40 kilo mat i året.', 'Jeder Norweger wirft im Schnitt 40 Kilo Lebensmittel im Jahr weg.'),
           ('I denne teksten vil jeg drøfte om butikkene bør tvinges til å gi bort mat som ikke blir solgt.', 'In diesem Text möchte ich erörtern, ob die Läden gezwungen werden sollten, nicht verkaufte Lebensmittel abzugeben.'),
           ('Med «matsvinn» mener jeg mat som kunne vært spist, men som blir kastet.', 'Mit «Lebensmittelverschwendung» meine ich Essen, das hätte gegessen werden können, aber weggeworfen wird.')],
       mistakes=[('I denne teksten skal jeg skrive om mobil.', 'I denne teksten vil jeg drøfte om mobiltelefoner bør forbys i skolen.', 'Konkrete Fragestellung.'), ('Jeg vil drøfte at skolen bør …', 'Jeg vil drøfte om skolen bør …', 'drøfte om (ob).')])
L.noun('innledning', 'm', 'Einleitung', 'innledningen', 'innledninger', 'innledningene', 'Innledningen skal vekke interesse.', 'Die Einleitung soll Interesse wecken.', defSgAlt='innledninga')
L.noun('problemstilling', 'm', 'Fragestellung', 'problemstillingen', 'problemstillinger', 'problemstillingene', 'Problemstillingen må være tydelig.', 'Die Fragestellung muss klar sein.', defSgAlt='problemstillinga')
L.noun('anslag', 'n', 'Einstieg (in einen Text)', 'anslaget', 'anslag', 'anslagene', 'Et godt anslag fanger leseren.', 'Ein guter Einstieg fesselt den Leser.')
L.noun('begrep', 'n', 'Begriff', 'begrepet', 'begreper', 'begrepene', 'Forklar begrepet kort.', 'Erkläre den Begriff kurz.')
L.noun('bakgrunn', 'm', 'Hintergrund', 'bakgrunnen', 'bakgrunner', 'bakgrunnene', 'Gi litt bakgrunn for temaet.', 'Gib etwas Hintergrund zum Thema.')
L.verb('drøfte', 'erörtern', 'drøfter', 'drøftet', 'har drøftet', 'I teksten drøfter jeg fordeler og ulemper.', 'Im Text erörtere ich Vor- und Nachteile.')
L.verb('vekke', 'wecken', 'vekker', 'vekket', 'har vekket', 'Spørsmålet vekker nysgjerrighet.', 'Die Frage weckt Neugier.')
L.verb('definere', 'definieren', 'definerer', 'definerte', 'har definert', 'Det er vanskelig å definere lykke.', 'Es ist schwer, Glück zu definieren.')
L.adj('aktuell', 'aktuell', 'aktuelt', 'aktuelle', 'Temaet er svært aktuelt.', 'Das Thema ist sehr aktuell.')
L.phrase('se nærmere på', 'genauer betrachten', 'Jeg vil se nærmere på argumentene.', 'Ich möchte die Argumente genauer betrachten.')
L.examples([('Debatten om skjermbruk har blusset opp igjen etter en ny rapport.', 'Die Debatte über Bildschirmnutzung ist nach einem neuen Bericht wieder aufgeflammt.'),
            ('Spørsmålet er om forbudet faktisk vil gi bedre læring.', 'Die Frage ist, ob das Verbot tatsächlich zu besserem Lernen führt.'),
            ('Begrepet «bærekraft» brukes om mye forskjellig.', 'Der Begriff «Nachhaltigkeit» wird für vieles Verschiedene verwendet.'),
            ('Tenk deg at du våkner en morgen og internett er borte.', 'Stell dir vor, du wachst eines Morgens auf und das Internet ist weg.'),
            ('Jeg vil se nærmere på hvilke fordeler og ulemper et slikt forbud har.', 'Ich möchte genauer betrachten, welche Vor- und Nachteile ein solches Verbot hat.')])
L.reading('En innledning', [('«Legg vekk mobilen!» Dette er kanskje den setningen norske lærere sier oftest.', '«Leg das Handy weg!» Das ist vielleicht der Satz, den norwegische Lehrer am häufigsten sagen.'),
                            ('Fra høsten 2024 anbefaler regjeringen at skolene innfører mobilforbud, og mange kommuner har allerede fulgt rådet.', 'Seit Herbst 2024 empfiehlt die Regierung den Schulen ein Handyverbot, und viele Gemeinden sind dem Rat bereits gefolgt.'),
                            ('Tilhengerne mener at elevene blir mer konsentrerte, mens motstanderne frykter at skolen ikke forbereder elevene på en digital hverdag.', 'Die Befürworter meinen, dass die Schüler konzentrierter werden, während die Gegner befürchten, dass die Schule die Schüler nicht auf einen digitalen Alltag vorbereitet.'),
                            ('Med «mobilforbud» mener jeg her at mobilen skal ligge innelåst hele skoledagen.', 'Mit «Handyverbot» meine ich hier, dass das Handy den ganzen Schultag eingeschlossen sein soll.'),
                            ('I denne teksten vil jeg drøfte om et slikt forbud gjør mer nytte enn skade.', 'In diesem Text möchte ich erörtern, ob ein solches Verbot mehr nützt als schadet.')],
          [('Wie beginnt die Einleitung?', ['Mit einem Zitat', 'Mit einer Statistik', 'Mit einer Definition'], 'Mit einem Zitat'),
           ('Was wird definiert?', ['Handyverbot', 'Digitaler Alltag', 'Konzentration'], 'Handyverbot'),
           ('Was ist die Fragestellung?', ['Ob das Verbot mehr nützt als schadet', 'Wie viele Handys es gibt', 'Wer das Verbot erfunden hat'], 'Ob das Verbot mehr nützt als schadet')])
L.cw('I denne teksten vil jeg ___ om skolen bør forby mobil.', 'In diesem Text möchte ich erörtern, ob die Schule Handys verbieten soll.', ['drøfte', 'drøfter', 'drøftet'], 'drøfte', 'B2-innledning')
L.prep('Jeg vil drøfte ___ forbudet er en god idé.', 'Ich möchte erörtern, ob das Verbot eine gute Idee ist.', ['om', 'at', 'hvis'], 'om', 'B2-innledning')
L.cw('Et godt ___ fanger leseren.', 'Ein guter Einstieg fesselt den Leser.', ['anslag', 'anslaget', 'avslag'], 'anslag', 'B2-innledning')
L.cw('___ må være tydelig.', 'Die Fragestellung muss klar sein.', ['Problemstillingen', 'Problemet', 'Problemstilling'], 'Problemstillingen', 'B2-innledning')
L.cw('Temaet er svært ___.', 'Das Thema ist sehr aktuell.', ['aktuelt', 'aktuell', 'aktuelle'], 'aktuelt', 'B2-innledning')
L.cw('Jeg vil se ___ på argumentene.', 'Ich möchte die Argumente genauer betrachten.', ['nærmere', 'nærme', 'nær'], 'nærmere', 'B2-innledning')
L.pick('Welche Fragestellung ist am besten?', ['I denne teksten vil jeg drøfte om fire dagers arbeidsuke bør innføres i Norge.', 'I denne teksten skal jeg skrive om jobb.', 'Jobb er viktig.'], 'I denne teksten vil jeg drøfte om fire dagers arbeidsuke bør innføres i Norge.', prompt='Problemstilling', rule='B2-innledning')
L.pick('Was bedeutet «drøfte»?', ['erörtern (beide Seiten betrachten)', 'nur die eigene Meinung vertreten', 'zusammenfassen'], 'erörtern (beide Seiten betrachten)', prompt='Begriff', rule='B2-innledning')
L.fix('I denne teksten skal jeg skrive om miljø.', 'I denne teksten vil jeg drøfte om flyskatt er et godt klimatiltak.', 'style', 'Konkrete Fragestellung.', 'B2-innledning')
L.fix('Jeg vil drøfte at mobilforbud er bra.', 'Jeg vil drøfte om mobilforbud er bra.', 'word', 'drøfte om (ob).', 'B2-innledning')
L.fix('Med «hjemmekontor» jeg mener å jobbe hjemme.', 'Med «hjemmekontor» mener jeg å jobbe hjemme.', 'order', 'V2: Verb an zweiter Stelle.', 'B2-innledning')
L.tno('Die Einleitung soll Interesse wecken.', ['Innledningen skal vekke interesse.', 'Innledningen bør vekke interesse.'], 'B2-innledning')
L.tno('Erkläre den Begriff kurz.', ['Forklar begrepet kort.', 'Forklar begrepet kort!'], 'B2-innledning')
L.tno('Die Frage ist, ob das Verbot funktioniert.', ['Spørsmålet er om forbudet fungerer.', 'Spørsmålet er om forbudet virker.'], 'B2-innledning')
L.tde('Begrepet «bærekraft» brukes om mye forskjellig.', ['Der Begriff «Nachhaltigkeit» wird für vieles Verschiedene verwendet.'], 'B2-innledning')
L.word_in('Einleitung', 'innledning', None, 'B2-innledning')
L.word_in('erörtern', 'drøfte', None, 'B2-innledning')
L.word_in('Fragestellung', 'problemstilling', None, 'B2-innledning')
L.listen('Was empfiehlt die Regierung?', 'Regjeringen anbefaler at skolene innfører mobilforbud.', ['Ein Handyverbot an Schulen', 'Mehr Tablets', 'Längere Schultage'], 'Ein Handyverbot an Schulen')
L.listen('Was befürchten die Gegner?', 'Motstanderne frykter at skolen ikke forbereder elevene på en digital hverdag.', ['Keine Vorbereitung auf den digitalen Alltag', 'Mehr Mobbing', 'Höhere Kosten'], 'Keine Vorbereitung auf den digitalen Alltag')
L.dict('I denne teksten vil jeg drøfte om et slikt forbud gjør mer nytte enn skade.', 'In diesem Text möchte ich erörtern, ob ein solches Verbot mehr nützt als schadet.')
L.dict('Med matsvinn mener jeg mat som kunne vært spist.', 'Mit Lebensmittelverschwendung meine ich Essen, das hätte gegessen werden können.')
L.open('Schreibe eine Einleitung (70–90 Wörter) zum Thema «Sollte Fliegen innerhalb Norwegens teurer werden?» mit Einstieg, Hintergrund, Begriffsklärung und Fragestellung.',
       ['anslag', 'debatten', 'med … mener jeg', 'i denne teksten vil jeg drøfte om'],
       'Oslo–Bergen tar 50 minutter med fly og nesten sju timer med tog. Det er ikke rart at nordmenn er blant dem i Europa som flyr mest. Samtidig står flytrafikken for en betydelig del av utslippene i transportsektoren, og debatten om en høyere flyavgift har blusset opp. Med «flyavgift» mener jeg her en ekstra skatt på hver flybillett innenlands. I denne teksten vil jeg drøfte om en slik avgift er et rettferdig og effektivt klimatiltak.',
       ['Drei Teile.', 'Klare Fragestellung.', 'Keine Meinung vorweggenommen.'])
L.speak('I denne teksten vil jeg drøfte om forbudet gjør mer nytte enn skade.', 'In diesem Text möchte ich erörtern, ob das Verbot mehr nützt als schadet.')
L.save()

# ---------------- L02 Erörterung ----------------
L = Lesson('B2-M28-L02', 'Påstand, begrunnelse, belegg: Argumente aufbauen',
           ['Argumente vollständig aufbauen (Behauptung, Begründung, Beleg)', 'Gegenargumente aufgreifen und entkräften', 'Absätze im Hauptteil logisch ordnen'], 'B2-M28-L01')
L.rule('B2-drofting', 'Argumentieren und Gegenargumente entkräften',
       ['Ein vollständiges Argument: påstand (Behauptung) + begrunnelse (Begründung) + belegg (Beleg: Zahl, Studie, Beispiel). Ein Absatz = ein Argument.',
        'Beispiel: Mobilforbud kan gi bedre konsentrasjon (påstand), fordi elevene ikke blir forstyrret av varsler (begrunnelse). En studie fra … viste at … (belegg).',
        'Gegenargument aufgreifen: Motstandere vil kanskje hevde at … – Et vanlig motargument er at … – Noen vil innvende at … (einwenden)',
        'Entkräften: Dette argumentet holder likevel ikke, fordi … (hält nicht) – Det er riktig at …, men det betyr ikke at … – Dette veies opp av … (wird aufgewogen durch)',
        'Ordnung: das stärkste Argument zuletzt oder zuerst; erst die Gegenseite, dann die eigene (dann bleibt die eigene Seite im Gedächtnis).'],
       table=(['Baustein', 'Formulierung'], [['påstand', 'Et viktig argument er at …'], ['begrunnelse', 'Grunnen er at … / fordi …'], ['belegg', 'Dette bekreftes av … / For eksempel …'], ['motargument', 'Noen vil innvende at …'], ['tilbakevisning', 'Dette argumentet holder ikke, fordi …']]),
       ex=[('Et viktig argument for flyavgift er at den kan redusere utslippene.', 'Ein wichtiges Argument für eine Flugabgabe ist, dass sie die Emissionen senken kann.'),
           ('Noen vil innvende at avgiften rammer folk i distriktene hardest.', 'Manche werden einwenden, dass die Abgabe Menschen auf dem Land am härtesten trifft.'),
           ('Dette argumentet holder likevel ikke helt, fordi inntektene kan brukes til billigere tog.', 'Dieses Argument greift trotzdem nicht ganz, weil die Einnahmen für günstigere Züge genutzt werden können.')],
       mistakes=[('Mobil er dårlig. Punktum.', 'Mobilbruk i timene kan svekke konsentrasjonen, fordi varsler forstyrrer. En studie fra 2023 viste …', 'Begründung und Beleg fehlen.'), ('Noen vil innvende om at …', 'Noen vil innvende at …', 'innvende at.')])
L.noun('påstand', 'm', 'Behauptung', 'påstanden', 'påstander', 'påstandene', 'Påstanden må begrunnes.', 'Die Behauptung muss begründet werden.')
L.noun('belegg', 'n', 'Beleg', 'belegget', 'belegg', 'beleggene', 'Har du belegg for det?', 'Hast du einen Beleg dafür?')
L.noun('motargument', 'n', 'Gegenargument', 'motargumentet', 'motargumenter', 'motargumentene', 'Ta med minst ett motargument.', 'Nimm mindestens ein Gegenargument auf.')
L.noun('avsnitt', 'n', 'Absatz', 'avsnittet', 'avsnitt', 'avsnittene', 'Hvert avsnitt har ett hovedpoeng.', 'Jeder Absatz hat einen Hauptpunkt.')
L.noun('motstander', 'm', 'Gegner(in)', 'motstanderen', 'motstandere', 'motstanderne', 'Motstanderne er skeptiske.', 'Die Gegner sind skeptisch.')
L.noun('tilhenger', 'm', 'Befürworter(in), Anhänger(in)', 'tilhengeren', 'tilhengere', 'tilhengerne', 'Tilhengerne peker på miljøet.', 'Die Befürworter verweisen auf die Umwelt.')
L.verb('innvende', 'einwenden', 'innvender', 'innvendte', 'har innvendt', 'Noen vil innvende at det er for dyrt.', 'Manche werden einwenden, dass es zu teuer ist.')
L.verb('holde', 'halten; stichhaltig sein', 'holder', 'holdt', 'har holdt', 'Argumentet holder ikke.', 'Das Argument ist nicht stichhaltig.')
L.verb('underbygge', 'untermauern', 'underbygger', 'underbygde', 'har underbygd', 'Underbygg påstanden med et eksempel.', 'Untermauere die Behauptung mit einem Beispiel.')
L.verb('tilbakevise', 'widerlegen, zurückweisen', 'tilbakeviser', 'tilbakeviste', 'har tilbakevist', 'Hun tilbakeviste motargumentet.', 'Sie widerlegte das Gegenargument.')
L.phrase('veies opp av', 'aufgewogen werden durch', 'Ulempene veies opp av fordelene.', 'Die Nachteile werden durch die Vorteile aufgewogen.')
L.examples([('Grunnen er at elevene blir forstyrret av varsler.', 'Der Grund ist, dass die Schüler durch Benachrichtigungen gestört werden.'),
            ('Dette bekreftes av en studie fra Universitetet i Stavanger.', 'Das wird durch eine Studie der Universität Stavanger bestätigt.'),
            ('Det er riktig at tog er tregt, men det betyr ikke at vi ikke kan gjøre det raskere.', 'Es stimmt, dass der Zug langsam ist, aber das bedeutet nicht, dass wir ihn nicht schneller machen können.'),
            ('Et vanlig motargument er at forbud sjelden virker.', 'Ein häufiges Gegenargument ist, dass Verbote selten wirken.'),
            ('Det sterkeste argumentet er likevel helse.', 'Das stärkste Argument ist dennoch die Gesundheit.')])
L.reading('Et hoveddelsavsnitt', [('Et viktig argument for mobilforbud er at elevene konsentrerer seg bedre.', 'Ein wichtiges Argument für ein Handyverbot ist, dass sich die Schüler besser konzentrieren.'),
                                   ('Grunnen er at hvert varsel avbryter tankene, og det tar tid å komme tilbake til oppgaven.', 'Der Grund ist, dass jede Benachrichtigung die Gedanken unterbricht, und es dauert, zur Aufgabe zurückzufinden.'),
                                   ('Dette bekreftes av en studie fra 2023, der elever uten mobil fikk bedre resultater i matematikk.', 'Das wird durch eine Studie von 2023 bestätigt, in der Schüler ohne Handy bessere Ergebnisse in Mathematik erzielten.'),
                                   ('Noen vil innvende at elevene må lære å bruke teknologi ansvarlig.', 'Manche werden einwenden, dass die Schüler lernen müssen, Technologie verantwortungsvoll zu nutzen.'),
                                   ('Det er riktig, men det kan de lære med skolens PC-er, ikke med en mobil full av sosiale medier.', 'Das stimmt, aber das können sie mit den Schul-PCs lernen, nicht mit einem Handy voller sozialer Medien.')],
          [('Was ist die Behauptung?', ['Schüler konzentrieren sich ohne Handy besser.', 'Handys sind teuer.', 'Schüler brauchen Handys.'], 'Schüler konzentrieren sich ohne Handy besser.'),
           ('Was ist der Beleg?', ['Eine Studie von 2023', 'Eine Meinung des Lehrers', 'Ein Zitat'], 'Eine Studie von 2023'),
           ('Wie wird das Gegenargument entkräftet?', ['Verantwortung kann man mit Schul-PCs lernen.', 'Es wird ignoriert.', 'Es wird akzeptiert.'], 'Verantwortung kann man mit Schul-PCs lernen.')])
L.cw('Noen vil ___ at det er for dyrt.', 'Manche werden einwenden, dass es zu teuer ist.', ['innvende', 'innvender', 'vende inn'], 'innvende', 'B2-drofting')
L.cw('Argumentet ___ ikke.', 'Das Argument ist nicht stichhaltig.', ['holder', 'holdt', 'hold'], 'holder', 'B2-drofting')
L.cw('Har du ___ for det?', 'Hast du einen Beleg dafür?', ['belegg', 'belegget', 'bevis for'], 'belegg', 'B2-drofting')
L.cw('Ulempene veies ___ av fordelene.', 'Die Nachteile werden durch die Vorteile aufgewogen.', ['opp', 'ut', 'ned'], 'opp', 'B2-drofting')
L.cw('___ påstanden med et eksempel.', 'Untermauere die Behauptung mit einem Beispiel.', ['Underbygg', 'Underbygge', 'Bygg under'], 'Underbygg', 'B2-drofting')
L.cw('Hvert ___ har ett hovedpoeng.', 'Jeder Absatz hat einen Hauptpunkt.', ['avsnitt', 'avsnittet', 'avsnitter'], 'avsnitt', 'B2-drofting')
L.build('Manche werden einwenden, dass es zu teuer ist.', 'Noen vil innvende at det er for dyrt .', ['om', 'det vil'], 'B2-drofting')
L.pick('Welcher Satz ist ein Beleg?', ['En undersøkelse fra SSB viser at 70 prosent er enige.', 'Jeg synes det er bra.', 'Alle vet at det stemmer.'], 'En undersøkelse fra SSB viser at 70 prosent er enige.', prompt='Baustein', rule='B2-drofting')
L.pick('Welche Reihenfolge ist im Hauptteil oft am wirkungsvollsten?', ['Erst das Gegenargument, dann das eigene stärkste Argument', 'Nur eigene Argumente', 'Erst die Meinung, dann nichts'], 'Erst das Gegenargument, dann das eigene stärkste Argument', prompt='Aufbau', rule='B2-drofting')
L.fix('Noen vil innvende om at det er urettferdig.', 'Noen vil innvende at det er urettferdig.', 'extra', 'innvende at.', 'B2-drofting')
L.fix('Dette argumentet holder ikke, fordi det holder ikke.', 'Dette argumentet holder ikke, fordi det bygger på gamle tall.', 'meaning', 'Echte Begründung nötig.', 'B2-drofting')
L.fix('Det er riktig at tog er tregt, men det betyr ikke at vi ikke kan ikke bygge raskere tog.', 'Det er riktig at tog er tregt, men det betyr ikke at vi ikke kan bygge raskere tog.', 'extra', 'Doppelte Verneinung.', 'B2-drofting')
L.tno('Die Behauptung muss begründet werden.', ['Påstanden må begrunnes.', 'Påstanden må bli begrunnet.'], 'B2-drofting')
L.tno('Nimm mindestens ein Gegenargument auf.', ['Ta med minst ett motargument.'], 'B2-drofting')
L.tno('Das wird durch eine Studie bestätigt.', ['Dette bekreftes av en studie.', 'Det blir bekreftet av en studie.'], 'B2-drofting')
L.tde('Det er riktig at tog er tregt, men det betyr ikke at vi ikke kan gjøre det raskere.', ['Es stimmt, dass der Zug langsam ist, aber das bedeutet nicht, dass wir ihn nicht schneller machen können.'], 'B2-drofting')
L.word_in('Behauptung', 'påstand', None, 'B2-drofting')
L.word_in('Gegenargument', 'motargument', None, 'B2-drofting')
L.word_in('einwenden', 'innvende', None, 'B2-drofting')
L.listen('Was unterbricht laut Text die Gedanken?', 'Hvert varsel avbryter tankene.', ['Jede Benachrichtigung', 'Jeder Lehrer', 'Jede Pause'], 'Jede Benachrichtigung')
L.listen('In welchem Fach waren die Ergebnisse besser?', 'Elever uten mobil fikk bedre resultater i matematikk.', ['Mathematik', 'Norwegisch', 'Sport'], 'Mathematik')
L.dict('Noen vil innvende at avgiften rammer folk i distriktene.', 'Manche werden einwenden, dass die Abgabe Menschen auf dem Land trifft.')
L.dict('Dette argumentet holder likevel ikke helt.', 'Dieses Argument greift trotzdem nicht ganz.')
L.essay('Schreibe zwei Absätze des Hauptteils (130–160 Wörter) zum Thema «Sollte Fliegen innerhalb Norwegens teurer werden?»: Absatz 1 mit einem vollständigen Argument (Behauptung, Begründung, Beleg), Absatz 2 mit einem Gegenargument und seiner Entkräftung.',
        ['et viktig argument er at', 'grunnen er at', 'dette bekreftes av', 'noen vil innvende at', 'dette argumentet holder ikke'],
        'Et viktig argument for høyere flyavgift er at den kan redusere utslippene. Grunnen er at pris påvirker hvor ofte vi reiser: Når flybilletten blir dyrere, velger flere å ta toget eller å la være å reise. Dette bekreftes av erfaringer fra Sverige, der antall innenlandsreiser med fly gikk ned etter at flyskatten ble innført. – Noen vil innvende at en slik avgift rammer folk i distriktene hardest. I Nord-Norge finnes det ofte ingen jernbane, og flyet er eneste realistiske alternativ. Dette argumentet er viktig, men det holder ikke som grunn til å droppe avgiften. Staten kan nemlig gjøre unntak for ruter uten alternativ, eller bruke inntektene til å gjøre togbilletter billigere der det finnes tog. Slik kan avgiften bli både effektiv og rettferdig.',
        ['Vollständiges Argument.', 'Gegenargument fair dargestellt.', 'Überzeugende Entkräftung.'], minWords=110)
L.speak('Noen vil innvende at det er urettferdig, men dette argumentet holder ikke.', 'Manche werden einwenden, dass es ungerecht ist, aber dieses Argument greift nicht.')
L.save()

# ---------------- L03 Schluss und Feinschliff ----------------
L = Lesson('B2-M28-L03', 'Alt i alt: Schluss und sprachlicher Feinschliff',
           ['Einen überzeugenden Schluss schreiben', 'Wiederholungen durch Synonyme und Satzvariation vermeiden', 'Den eigenen Text systematisch überarbeiten'], 'B2-M28-L02')
L.rule('B2-avslutning', 'Schluss und Überarbeitung',
       ['Schluss (avslutning): die Fragestellung beantworten, die wichtigsten Punkte kurz bündeln, eigene Meinung begründen – KEINE neuen Argumente.',
        'Formeln: Alt i alt … (Alles in allem) – Samlet sett … (Insgesamt) – På bakgrunn av drøftingen mener jeg at … – Etter min vurdering veier argumentene for … tyngst. (wiegen am schwersten)',
        'Abrundung: Rückbezug auf den Einstieg («Legg vekk mobilen!» blir kanskje snart en setning lærerne ikke trenger å si.) oder ein Blick nach vorne.',
        'Wiederholungen vermeiden: Synonyme (viktig → vesentlig, sentral, avgjørende), Pronomen (dette, denne utviklingen), Satzanfänge variieren (Samtidig … / Likevel … / I tillegg …).',
        'Überarbeiten (å revidere / korrekturlese): 1. Beantwortet der Schluss die Fragestellung? 2. Hat jeder Absatz ein Thema? 3. V2-Wortstellung? 4. Kongruenz der Adjektive? 5. Überflüssige Wörter streichen.'],
       table=(['Statt …', 'Variante'], [['viktig', 'vesentlig, sentral, avgjørende'], ['mange', 'et flertall, en stor andel'], ['også', 'i tillegg, dessuten'], ['men', 'likevel, derimot, imidlertid'], ['til slutt', 'alt i alt, samlet sett']]),
       ex=[('Alt i alt mener jeg at fordelene veier tyngre enn ulempene.', 'Alles in allem meine ich, dass die Vorteile schwerer wiegen als die Nachteile.'),
           ('På bakgrunn av drøftingen mener jeg at et moderat forbud er den beste løsningen.', 'Auf Grundlage der Erörterung meine ich, dass ein moderates Verbot die beste Lösung ist.'),
           ('Det er avgjørende at tiltaket oppleves som rettferdig.', 'Es ist entscheidend, dass die Maßnahme als gerecht empfunden wird.')],
       mistakes=[('Til slutt vil jeg nevne et nytt argument: …', 'Alt i alt viser drøftingen at …', 'Keine neuen Argumente im Schluss.'), ('Samlet sett jeg mener …', 'Samlet sett mener jeg …', 'V2.')])
L.noun('avslutning', 'm', 'Schluss', 'avslutningen', 'avslutninger', 'avslutningene', 'Avslutningen skal svare på problemstillingen.', 'Der Schluss soll die Fragestellung beantworten.', defSgAlt='avslutninga')
L.noun('synonym', 'n', 'Synonym', 'synonymet', 'synonymer', 'synonymene', 'Bruk synonymer for å unngå gjentakelser.', 'Benutze Synonyme, um Wiederholungen zu vermeiden.')
L.noun('gjentakelse', 'm', 'Wiederholung', 'gjentakelsen', 'gjentakelser', 'gjentakelsene', 'Teksten har for mange gjentakelser.', 'Der Text hat zu viele Wiederholungen.')
L.noun('vurdering', 'm', 'Einschätzung, Bewertung', 'vurderingen', 'vurderinger', 'vurderingene', 'Etter min vurdering er dette riktig.', 'Nach meiner Einschätzung ist das richtig.', defSgAlt='vurderinga')
L.adj('vesentlig', 'wesentlich', 'vesentlig', 'vesentlige', 'Det er en vesentlig forskjell.', 'Das ist ein wesentlicher Unterschied.')
L.adj('avgjørende', 'entscheidend', 'avgjørende', 'avgjørende', 'Tiden er avgjørende.', 'Die Zeit ist entscheidend.')
L.verb('revidere', 'überarbeiten', 'reviderer', 'reviderte', 'har revidert', 'Revider teksten før du leverer.', 'Überarbeite den Text, bevor du ihn abgibst.')
L.verb('korrekturlese', 'Korrektur lesen', 'korrekturleser', 'korrekturleste', 'har korrekturlest', 'Kan du korrekturlese essayet mitt?', 'Kannst du meinen Essay Korrektur lesen?')
L.verb('veie', 'wiegen', 'veier', 'veide', 'har veid', 'Dette argumentet veier tyngst.', 'Dieses Argument wiegt am schwersten.')
L.phrase('alt i alt', 'alles in allem', 'Alt i alt er jeg fornøyd.', 'Alles in allem bin ich zufrieden.')
L.phrase('samlet sett', 'insgesamt', 'Samlet sett er resultatet positivt.', 'Insgesamt ist das Ergebnis positiv.')
L.examples([('Etter min vurdering veier helseargumentet tyngst.', 'Nach meiner Einschätzung wiegt das Gesundheitsargument am schwersten.'),
            ('Samtidig må vi ikke glemme hvem som betaler.', 'Gleichzeitig dürfen wir nicht vergessen, wer bezahlt.'),
            ('Denne utviklingen vil trolig fortsette.', 'Diese Entwicklung wird sich wahrscheinlich fortsetzen.'),
            ('Les teksten høyt; da hører du gjentakelsene.', 'Lies den Text laut vor; dann hörst du die Wiederholungen.'),
            ('Kanskje er «Legg vekk mobilen!» snart en setning lærerne ikke trenger å si.', 'Vielleicht ist «Leg das Handy weg!» bald ein Satz, den Lehrer nicht mehr sagen müssen.')])
L.reading('En avslutning', [('Alt i alt viser drøftingen at et mobilforbud har både fordeler og ulemper.', 'Alles in allem zeigt die Erörterung, dass ein Handyverbot sowohl Vor- als auch Nachteile hat.'),
                            ('Forbudet kan gi mer ro og bedre konsentrasjon, men det løser ikke alene utfordringene med skjermbruk.', 'Das Verbot kann mehr Ruhe und bessere Konzentration bringen, aber es löst allein nicht die Herausforderungen der Bildschirmnutzung.'),
                            ('Etter min vurdering veier argumentet om læring likevel tyngst.', 'Nach meiner Einschätzung wiegt das Argument des Lernens dennoch am schwersten.'),
                            ('På bakgrunn av dette mener jeg at skolene bør innføre forbud, men samtidig lære elevene å bruke digitale verktøy kritisk.', 'Auf dieser Grundlage meine ich, dass die Schulen ein Verbot einführen, gleichzeitig aber den Schülern beibringen sollten, digitale Werkzeuge kritisch zu nutzen.'),
                            ('Kanskje er «Legg vekk mobilen!» snart en setning lærerne ikke trenger å si.', 'Vielleicht ist «Leg das Handy weg!» bald ein Satz, den Lehrer nicht mehr sagen müssen.')],
          [('Bringt der Schluss neue Argumente?', ['Nein, er bündelt und bewertet.', 'Ja, zwei neue.', 'Ja, eine Statistik.'], 'Nein, er bündelt und bewertet.'),
           ('Welches Argument wiegt für den Autor am schwersten?', ['Das Lernen', 'Die Kosten', 'Die Freiheit'], 'Das Lernen'),
           ('Womit endet der Text?', ['Mit einem Rückbezug auf den Einstieg', 'Mit einer Frage an den Leser', 'Mit einer Statistik'], 'Mit einem Rückbezug auf den Einstieg')])
L.cw('Alt i ___ mener jeg at fordelene er størst.', 'Alles in allem meine ich, dass die Vorteile am größten sind.', ['alt', 'alle', 'alls'], 'alt', 'B2-avslutning')
L.cw('Samlet sett ___ jeg at forbudet er riktig.', 'Insgesamt meine ich, dass das Verbot richtig ist.', ['mener', 'jeg mener', 'mente'], 'mener', 'B2-avslutning')
L.cw('Etter min ___ veier helse tyngst.', 'Nach meiner Einschätzung wiegt Gesundheit am schwersten.', ['vurdering', 'vurdere', 'verdi'], 'vurdering', 'B2-avslutning')
L.cw('Dette argumentet ___ tyngst.', 'Dieses Argument wiegt am schwersten.', ['veier', 'vier', 'veide'], 'veier', 'B2-avslutning')
L.cw('Det er en ___ forskjell.', 'Das ist ein wesentlicher Unterschied.', ['vesentlig', 'vesentlige', 'vesen'], 'vesentlig', 'B2-avslutning')
L.cw('___ teksten før du leverer.', 'Überarbeite den Text, bevor du ihn abgibst.', ['Revider', 'Revidere', 'Revisjon'], 'Revider', 'B2-avslutning')
L.pick('Was gehört NICHT in den Schluss?', ['Ein neues Argument', 'Eine Antwort auf die Fragestellung', 'Die eigene begründete Meinung'], 'Ein neues Argument', prompt='Aufbau', rule='B2-avslutning')
L.pick('Welches Wort ersetzt «viktig» am besten in «Det er viktig at alle får samme mulighet»?', ['avgjørende', 'tung', 'stor'], 'avgjørende', prompt='Synonym', rule='B2-avslutning')
L.fix('Samlet sett jeg mener at forbudet er bra.', 'Samlet sett mener jeg at forbudet er bra.', 'order', 'V2.', 'B2-avslutning')
L.fix('Til slutt vil jeg ta opp et helt nytt argument om økonomi.', 'Alt i alt viser drøftingen at fordelene veier tyngst.', 'style', 'Keine neuen Argumente im Schluss.', 'B2-avslutning')
L.fix('Det er viktig å ha viktige regler fordi det er viktig for elevene.', 'Det er avgjørende med tydelige regler, fordi de gir elevene trygghet.', 'style', 'Wiederholung vermeiden.', 'B2-avslutning')
L.tno('Der Schluss soll die Fragestellung beantworten.', ['Avslutningen skal svare på problemstillingen.', 'Avslutningen bør svare på problemstillingen.'], 'B2-avslutning')
L.tno('Insgesamt ist das Ergebnis positiv.', ['Samlet sett er resultatet positivt.'], 'B2-avslutning')
L.tno('Kannst du meinen Essay Korrektur lesen?', ['Kan du korrekturlese essayet mitt?', 'Kan du korrekturlese teksten min?'], 'B2-avslutning')
L.tde('På bakgrunn av drøftingen mener jeg at et moderat forbud er den beste løsningen.', ['Auf Grundlage der Erörterung meine ich, dass ein moderates Verbot die beste Lösung ist.'], 'B2-avslutning')
L.word_in('Wiederholung', 'gjentakelse', None, 'B2-avslutning')
L.word_in('entscheidend', 'avgjørende', None, 'B2-avslutning')
L.word_in('überarbeiten', 'revidere', None, 'B2-avslutning')
L.listen('Was soll die Schule laut Schluss gleichzeitig tun?', 'Skolene bør samtidig lære elevene å bruke digitale verktøy kritisk.', ['Kritischen Umgang mit digitalen Werkzeugen lehren', 'Alle Computer abschaffen', 'Längere Pausen einführen'], 'Kritischen Umgang mit digitalen Werkzeugen lehren')
L.listen('Was hilft, Wiederholungen zu hören?', 'Les teksten høyt; da hører du gjentakelsene.', ['Den Text laut lesen', 'Den Text kürzen', 'Den Text übersetzen'], 'Den Text laut lesen')
L.dict('Alt i alt mener jeg at fordelene veier tyngre enn ulempene.', 'Alles in allem meine ich, dass die Vorteile schwerer wiegen als die Nachteile.')
L.dict('Etter min vurdering veier helseargumentet tyngst.', 'Nach meiner Einschätzung wiegt das Gesundheitsargument am schwersten.')
L.essay('Schreibe den Schluss (70–90 Wörter) zu deinem Text «Sollte Fliegen innerhalb Norwegens teurer werden?». Beantworte die Fragestellung, bündele die Argumente, begründe deine Meinung und runde mit einem Rückbezug ab – ohne neue Argumente.',
        ['alt i alt', 'samlet sett', 'på bakgrunn av drøftingen', 'veier tyngst', 'samtidig'],
        'Alt i alt viser drøftingen at en høyere flyavgift kan redusere utslippene, men at den også kan ramme folk som ikke har andre alternativer. Etter min vurdering veier klimaargumentet likevel tyngst. På bakgrunn av drøftingen mener jeg derfor at avgiften bør innføres, samtidig som ruter uten tog eller buss får unntak. Da blir tiltaket både effektivt og rettferdig. Kanskje blir sju timer med tog fra Oslo til Bergen en dag ikke et offer, men en ferie i seg selv.',
        ['Beantwortet die Fragestellung.', 'Keine neuen Argumente.', 'Abrundung.'], minWords=60)
L.speak('Alt i alt veier fordelene tyngre enn ulempene.', 'Alles in allem wiegen die Vorteile schwerer als die Nachteile.')
L.save()
