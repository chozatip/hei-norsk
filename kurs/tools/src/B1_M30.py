import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

INFO = ['Dieses Modul ist wie eine Abschlussprüfung B1 aufgebaut – ähnlich wie «Norskprøven» auf B1-Niveau: Lesen, Hören, Schreiben und Sprechen.',
        'Ziel: mindestens 80 % in der Lernkontrolle. Schreiben und Sprechen bewertest du selbst mit Musterantwort und Kriterien.',
        'Nichts ist gesperrt – du kannst jeden Teil wiederholen. Danach findest du im Bereich «Kurs» die große Niveauprüfung B1.',
        'Wichtig: Das ist eine Übung und kein offizielles GER-Zertifikat.']

# ---------------- L01 Lesen und Hören ----------------
L = Lesson('B1-M30-L01', 'Abschlussprüfung B1: Lesen og lytting',
           ['Lese- und Hörverstehen auf B1-Niveau prüfen', 'Längere Sachtexte und Alltagsgespräche verstehen'], 'B1-M29-L03', kind='review')
L.text('So funktioniert die Abschlussprüfung B1', INFO)
L.reading('Lesen 1: Informasjon fra kommunen', [
    ('Fra 1. januar innfører kommunen nye regler for avfallssortering.', 'Ab 1. Januar führt die Gemeinde neue Regeln für die Mülltrennung ein.'),
    ('Alle husstander får en egen brun dunk for matavfall, som tømmes hver uke.', 'Alle Haushalte bekommen eine eigene braune Tonne für Bioabfall, die jede Woche geleert wird.'),
    ('Plastemballasje skal skylles og legges i den grønne dunken, mens glass og metall leveres på returpunkter.', 'Plastikverpackungen sollen ausgespült und in die grüne Tonne gelegt werden, während Glas und Metall an Sammelstellen abgegeben werden.'),
    ('Husstander som ikke sorterer riktig, kan få et gebyr på 500 kroner.', 'Haushalte, die nicht richtig trennen, können eine Gebühr von 500 Kronen bekommen.'),
    ('Ifølge kommunen er målet å øke andelen materialgjenvinning fra 40 til 65 prosent innen 2030.', 'Laut Gemeinde ist das Ziel, den Anteil des Recyclings bis 2030 von 40 auf 65 Prozent zu erhöhen.'),
    ('Har du spørsmål, kan du ringe servicetorget eller lese mer på kommunens nettside.', 'Bei Fragen kannst du das Bürgerbüro anrufen oder auf der Webseite der Gemeinde mehr lesen.')],
    [('Wie oft wird die braune Tonne geleert?', ['Jede Woche', 'Alle zwei Wochen', 'Jeden Monat'], 'Jede Woche'),
     ('Wohin kommt Glas?', ['Zu Sammelstellen', 'In die grüne Tonne', 'In die braune Tonne'], 'Zu Sammelstellen'),
     ('Was passiert bei falscher Trennung?', ['Eine Gebühr von 500 Kronen ist möglich.', 'Die Tonne wird abgeholt.', 'Nichts.'], 'Eine Gebühr von 500 Kronen ist möglich.'),
     ('Was ist das Ziel für 2030?', ['65 % Recycling', '40 % Recycling', 'Kein Plastik mehr'], '65 % Recycling')])
L.reading('Lesen 2: Leserinnlegg', [
    ('Hvorfor må alt være digitalt?', 'Warum muss alles digital sein?'),
    ('Jeg er 78 år og har bodd i denne byen hele livet.', 'Ich bin 78 Jahre alt und habe mein ganzes Leben in dieser Stadt gewohnt.'),
    ('De siste årene har banken stengt, posten har flyttet inn i en matbutikk, og nå skal jeg også betale parkering med en app.', 'In den letzten Jahren hat die Bank geschlossen, die Post ist in einen Supermarkt gezogen, und jetzt soll ich auch das Parken mit einer App bezahlen.'),
    ('Jeg forstår at digitale løsninger er praktiske for mange, men ikke alle har smarttelefon.', 'Ich verstehe, dass digitale Lösungen für viele praktisch sind, aber nicht alle haben ein Smartphone.'),
    ('Noen vil kanskje si at vi eldre bare må lære oss det. Det er lett å si når man er tretti.', 'Manche werden vielleicht sagen, dass wir Älteren es eben lernen müssen. Das ist leicht gesagt, wenn man dreißig ist.'),
    ('Derfor ber jeg kommunen om å beholde muligheten til å betale med kort eller kontanter. – Ingrid Moen', 'Deshalb bitte ich die Gemeinde, die Möglichkeit beizubehalten, mit Karte oder bar zu bezahlen. – Ingrid Moen')],
    [('Worüber beschwert sich Ingrid?', ['Dass alles digital wird', 'Über hohe Steuern', 'Über den Verkehr'], 'Dass alles digital wird'),
     ('Wo ist die Post heute?', ['In einem Supermarkt', 'In der Bank', 'Geschlossen'], 'In einem Supermarkt'),
     ('Welches Gegenargument nennt sie?', ['Ältere müssen es eben lernen.', 'Apps sind zu teuer.', 'Bargeld ist unsicher.'], 'Ältere müssen es eben lernen.'),
     ('Was fordert sie?', ['Weiter mit Karte oder bar bezahlen zu können', 'Kostenloses Parken', 'Eine neue Bank'], 'Weiter mit Karte oder bar bezahlen zu können')])
L.listen('Hören 1: Warum ruft die Person an?', 'Hei, jeg ringer angående leiligheten i Storgata. Jeg så annonsen på finn.no og lurer på om den fortsatt er ledig.', ['Sie fragt, ob die Wohnung noch frei ist.', 'Sie will die Wohnung verkaufen.', 'Sie beschwert sich über die Miete.'], 'Sie fragt, ob die Wohnung noch frei ist.')
L.listen('Hören 2: Was sagt der Wetterbericht?', 'I morgen blir det kraftig vind og mye nedbør på Vestlandet. Folk bes om å unngå fjelloverganger.', ['Starker Wind und viel Niederschlag', 'Sonne und Wärme', 'Leichter Schneefall'], 'Starker Wind und viel Niederschlag')
L.listen('Hören 3: Was ist passiert?', 'Ifølge politiet skal en mann ha kjørt inn i et butikkvindu i natt. Ingen ble skadet.', ['Ein Auto fuhr in ein Schaufenster.', 'Ein Einbruch in eine Bank.', 'Ein Brand in einem Geschäft.'], 'Ein Auto fuhr in ein Schaufenster.')
L.listen('Hören 4: Was schlägt die Kollegin vor?', 'Jeg skjønner hva du mener, men hva med å møtes på halvveien? Vi kan jobbe hjemme to dager i uka.', ['Zwei Tage Homeoffice pro Woche', 'Nur noch im Büro arbeiten', 'Die Stelle kündigen'], 'Zwei Tage Homeoffice pro Woche')
L.listen('Hören 5: Was sagt der Arzt?', 'Hvis jeg var deg, ville jeg tatt det med ro i en uke og drukket mye vann.', ['Eine Woche ruhig angehen lassen', 'Sofort ins Krankenhaus', 'Mehr Sport treiben'], 'Eine Woche ruhig angehen lassen')
L.listen('Hören 6: Wie hat sich die Zahl entwickelt?', 'Antall turister økte med tjue prosent fra i fjor.', ['Um 20 % gestiegen', 'Um 20 % gesunken', 'Gleich geblieben'], 'Um 20 % gestiegen')
L.listen_in('Hören 7: Schreibe die Uhrzeit des Termins (z. B. 14.30).', 'Timen din er flyttet til torsdag klokka kvart over ni.', ['9.15', '09.15', '9:15', '09:15', 'kvart over ni'])
L.listen_in('Hören 8: Wie viel kostet die Gebühr? (nur Zahl)', 'Husstander som ikke sorterer riktig, kan få et gebyr på fem hundre kroner.', ['500', '500 kr', '500 kroner'])
L.dict('Ifølge kommunen er målet å øke andelen materialgjenvinning.', 'Laut Gemeinde ist das Ziel, den Anteil des Recyclings zu erhöhen.')
L.dict('Jeg forstår at digitale løsninger er praktiske for mange.', 'Ich verstehe, dass digitale Lösungen für viele praktisch sind.')
L.speak('Jeg har forstått at timen er flyttet til torsdag.', 'Ich habe verstanden, dass der Termin auf Donnerstag verlegt ist.')
L.save()

# ---------------- L02 Grammatik und Wortschatz ----------------
L = Lesson('B1-M30-L02', 'Abschlussprüfung B1: Grammatikk og ordforråd',
           ['Grammatik und Wortschatz auf B1-Niveau prüfen', 'Fehler in Texten finden und korrigieren'], 'B1-M30-L01', kind='review')
L.text('Teil 2: Grammatik und Wortschatz', ['Hier prüfst du die wichtigsten Strukturen aus B1: Zeiten, Passiv, Irrealis, Wortstellung, Konnektoren, indirekte Rede und Wortbildung.', 'Arbeite ohne Hilfsmittel und schau erst danach in die Regeln der Module.'])
L.cw('Da jeg kom til Norge, ___ jeg ikke et ord norsk.', 'Als ich nach Norwegen kam, konnte ich kein Wort Norwegisch.', ['kunne', 'har kunnet', 'kan'], 'kunne', 'B1-da-naar')
L.cw('Jeg ___ bodd her siden 2020.', 'Ich wohne seit 2020 hier.', ['har', 'hadde', 'er'], 'har', 'B1-tidsrom')
L.cw('Etter at vi ___ spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['hadde', 'har', 'ble'], 'hadde', 'B1-pluskv-bruk')
L.cw('Hvis jeg ___ hatt tid, ville jeg ha kommet.', 'Wenn ich Zeit gehabt hätte, wäre ich gekommen.', ['hadde', 'har', 'ville'], 'hadde', 'B1-irreal-fortid')
L.cw('Brua ___ åpnet i 2024.', 'Die Brücke wurde 2024 eröffnet.', ['ble', 'var', 'har'], 'ble', 'B1-bli-passiv')
L.cw('Her ___ det ikke røykes.', 'Hier darf nicht geraucht werden.', ['må', 'trenger', 'slipper'], 'må', 'B1-passiv-modal')
L.cw('Hun spurte om jeg ___ kaffe.', 'Sie fragte, ob ich Kaffee wollte.', ['ville ha', 'vil jeg ha', 'hadde villet'], 'ville ha', 'B1-indirekte-sporsmal')
L.cw('Jeg vet ikke hvem ___ har gjort det.', 'Ich weiß nicht, wer es getan hat.', ['som', 'at', 'der'], 'som', 'B1-det-som')
L.cw('Vi tok bussen, ___ bilen var på verksted.', 'Wir nahmen den Bus, denn das Auto war in der Werkstatt.', ['for', 'fordi at', 'nemlig'], 'for', 'B1-for-nemlig')
L.cw('___ det var kaldt, badet vi.', 'Obwohl es kalt war, badeten wir.', ['Selv om', 'Likevel', 'Fordi'], 'Selv om', 'B1-motsetning')
L.cw('Ta ___ jakka! Det er kaldt.', 'Zieh die Jacke an! Es ist kalt.', ['på', 'av', 'ut'], 'på', 'B1-partikkelverb')
L.cw('Det er ___ for meg å bli hørt.', 'Es ist mir wichtig, gehört zu werden.', ['viktig', 'viktige', 'viktighet'], 'viktig', 'B1-generell')
L.cw('Han virker ___.', 'Er wirkt müde.', ['trøtt', 'trøtte', 'trøttet'], 'trøtt', 'B1-sanseverb')
L.cw('Du ser sliten ___.', 'Du siehst müde aus.', ['ut', 'av', 'på'], 'ut', 'B1-sanseverb')
L.cw('Vi har bestemt ___ for å flytte.', 'Wir haben uns entschieden umzuziehen.', ['oss', 'seg', 'dere'], 'oss', 'B1-bestemme-seg')
L.cw('Jeg er vant ___ å jobbe skift.', 'Ich bin es gewohnt, Schicht zu arbeiten.', ['til', 'med', 'for'], 'til', 'B1-soknad')
L.cw('Prisen økte ___ 15 prosent.', 'Der Preis stieg um 15 Prozent.', ['med', 'på', 'til'], 'med', 'B1-statistikk')
L.cw('Det er ___ biler i sentrum enn før.', 'Es sind weniger Autos im Zentrum als früher.', ['færre', 'mindre', 'færrest'], 'færre', 'B1-statistikk')
L.cw('På ___ går barna i tog.', 'Am 17. Mai gehen die Kinder im Umzug.', ['17. mai', 'i 17. mai', 'om 17. mai'], '17. mai', 'B1-tid-prep')
L.cw('Musikken ___ Grieg er kjent over hele verden.', 'Griegs Musik ist auf der ganzen Welt bekannt.', ['til', 'av', 'fra'], 'til', 'B1-genitiv')
L.fix('I går jeg møtte en gammel venn.', 'I går møtte jeg en gammel venn.', 'order', 'V2.', 'B1-variasjon')
L.fix('Han sa at han kunne ikke komme.', 'Han sa at han ikke kunne komme.', 'order', 'Nebensatz: ikke vor dem Verb.', 'B1-indirekte-utsagn')
L.fix('Hun spurte meg hvor bodde jeg.', 'Hun spurte meg hvor jeg bodde.', 'order', 'Indirekte Frage: keine Inversion.', 'B1-indirekte-sporsmal')
L.fix('Jeg er enig med forslaget.', 'Jeg er enig i forslaget.', 'preposition', 'enig i (Sache).', 'B1-enighet')
L.fix('Det var veldig ikke høflig av ham.', 'Det var veldig uhøflig av ham.', 'word', 'Gegenteil mit u-.', 'B1-prefiks')
L.fix('Jo mer man trener, jo man blir sterkere.', 'Jo mer man trener, jo sterkere blir man.', 'order', 'jo + Komparativ + Verb + Subjekt.', 'B1-jo-desto')
L.fix('Uansett hva skjer, ringer jeg.', 'Uansett hva som skjer, ringer jeg.', 'missing', 'hva som.', 'B1-uansett')
L.fix('Vi har et ny kjøleskap.', 'Vi har et nytt kjøleskap.', 'form', 'Neutrum: nytt.', 'B1-sammensetning')
L.mq('Folk sier at statsministeren har visst om saken.', ['Statsministeren skal ha visst om saken.'], 'Formuliere mit «skal ha».', 'Pressesprache', 'B1-skal-ha')
L.mq('Kommunen bygger en ny skole.', ['En ny skole bygges av kommunen.', 'En ny skole blir bygget av kommunen.', 'En ny skole bygges.', 'En ny skole blir bygget.', 'En ny skole blir bygd.'], 'Formuliere im Passiv.', 'Passiv', 'B1-bli-passiv')
L.mq('«Kan du hjelpe meg?» spurte han.', ['Han spurte om jeg kunne hjelpe ham.', 'Han spurte om jeg kunne hjelpe han.'], 'Indirekte Rede.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.word_in('Vorteil', 'fordel', None, 'B1-argumentasjon')
L.word_in('Bewerbung', 'søknad', None, 'B1-tidsrom')
L.word_in('Maßnahme', 'tiltak', None, 'B1-avsnitt')
L.word_in('Zeuge', 'vitne', None, 'B1-da-naar')
L.word_in('Entscheidung', ['beslutning', 'valg'], None, 'B1-bestemme-seg')
L.word_in('Wohnungsgenossenschaft', 'borettslag', None, 'B1-vane')
L.tno('Wenn ich mehr Geld hätte, würde ich reisen.', ['Hvis jeg hadde mer penger, ville jeg reist.', 'Hvis jeg hadde mer penger, ville jeg reise.'], 'B1-irreal-naa')
L.tno('Er hat die Angewohnheit, zu spät zu kommen.', ['Han har for vane å komme for sent.'], 'B1-vane')
L.tno('Es lohnt sich nicht, das Auto zu reparieren.', ['Det lønner seg ikke å reparere bilen.'], 'B1-rad-anbefaling')
L.tde('Det er nok for sent å endre planen.', ['Es ist wohl zu spät, den Plan zu ändern.'], 'B1-meningsadverb')
L.speak('Selv om det var kaldt, badet vi, for vi hadde gledet oss lenge.', 'Obwohl es kalt war, badeten wir, denn wir hatten uns lange gefreut.')
L.save()

# ---------------- L03 Schreiben und Sprechen ----------------
L = Lesson('B1-M30-L03', 'Abschlussprüfung B1: Skriving og muntlig',
           ['Schreiben und Sprechen auf B1-Niveau üben und selbst bewerten', 'Den eigenen Stand vor B2 einschätzen'], 'B1-M30-L02', kind='review')
L.text('Teil 3: Schreiben und Sprechen', [
    'Schreibe die Texte ohne Hilfsmittel. Vergleiche danach mit der Musterlösung und prüfe die Kriterien ehrlich.',
    'Für das Sprechen: Nimm dich mit dem Handy auf (ca. 2–3 Minuten pro Aufgabe) und höre dir die Aufnahme an. Achte auf Wortstellung (V2, ikke im Nebensatz), Zeiten und Aussprache.',
    'Wenn du in allen Teilen mindestens 80 % erreichst, bist du gut auf B2 vorbereitet. Das ist eine Selbsteinschätzung, kein offizielles Zertifikat.'])
L.letter('Schreiben 1 (formell): Du hast in einem Online-Shop eine Jacke bestellt. Sie ist nach zwei Wochen noch nicht angekommen, und der Kundenservice antwortet nicht. Schreibe eine Beschwerde (100–130 Wörter).',
         ['jeg viser til', 'dessverre', 'jeg ber om', 'innen', 'med vennlig hilsen'],
         'Emne: Ordre nr. 78120 – varen har ikke kommet\n\nHei,\n\njeg viser til ordre nr. 78120 fra 4. mars, der jeg bestilte en vinterjakke til 1 899 kroner. Ifølge bekreftelsen skulle jakken leveres innen fem dager. Nå har det gått to uker, og jeg har dessverre ikke mottatt noe. Jeg har sendt to e-poster til kundeservice uten å få svar. Dette er svært frustrerende, siden jeg trenger jakken til en tur neste uke.\n\nJeg ber derfor om at dere sender jakken med ekspresspost umiddelbart, eller at dere betaler tilbake hele beløpet. Jeg ber om svar innen tre dager.\n\nMed vennlig hilsen\nPetra Hoffmann',
         ['Formeller Aufbau.', 'Problem und Forderung klar.', 'Grammatik und Wortstellung korrekt.'], minWords=100)
L.essay('Schreiben 2 (Meinung): «Sollten Supermärkte am Sonntag geöffnet haben?» Schreibe einen argumentierenden Text (150–180 Wörter) mit Einleitung, Argumenten für und gegen und einem Schluss mit deiner Meinung.',
        ['i dag er … et aktuelt tema', 'på den ene siden', 'på den andre siden', 'dessuten', 'noen vil kanskje si', 'alt i alt'],
        'I Norge er de fleste butikker stengt på søndager. Mange mener at dette bør endres. Er det en god idé?\n\nPå den ene siden er søndagsåpne butikker praktiske. Mange jobber lange dager i uka og har lite tid til å handle. Dessuten kan butikkene tjene mer penger, og det kan skape flere arbeidsplasser, særlig for studenter.\n\nPå den andre siden er søndagen en viktig hviledag. Hvis butikkene er åpne, må mange ansatte jobbe, og de får mindre tid med familien. For det andre er det fare for at små butikker ikke klarer konkurransen med store kjeder. Noen vil kanskje si at de ansatte kan få bedre betalt på søndager. Det er riktig, men penger erstatter ikke fritid.\n\nAlt i alt mener jeg at dagens ordning er god. Det er fint at samfunnet tar en pause én dag i uka, og de fleste klarer fint å handle på lørdag.',
        ['Klare Gliederung.', 'Pro und Contra.', 'Konnektoren und V2.', 'Eigene Meinung begründet.'], minWords=150)
L.describe('Sprechen 1: Erzähle (2–3 Minuten) von einer Erfahrung, die dein Leben verändert hat (Umzug, neue Arbeit, Reise, Familie). Was ist passiert? Wie hast du dich gefühlt? Was hast du gelernt?',
           ['da jeg …', 'etter at jeg hadde …', 'jeg var overrasket/skuffet', 'hvis jeg ikke hadde …, ville jeg …', 'i dag …'],
           ['For fire år siden bestemte jeg meg for å flytte til Norge.', 'Da jeg kom hit, kjente jeg nesten ingen, og jeg kunne bare litt norsk.', 'I begynnelsen var jeg ofte ensom, og jeg var overrasket over hvor stille folk var på bussen.', 'Etter at jeg hadde begynt på norskkurs og i et kor, fikk jeg mange nye venner.', 'Hvis jeg ikke hadde tatt sjansen, ville jeg aldri ha opplevd nordlyset eller lært et nytt språk.', 'I dag føler jeg meg hjemme her, og jeg har lært at det lønner seg å være modig.'],
           ['Zusammenhängend erzählt.', 'Verschiedene Zeiten und Irrealis.', 'Gefühle beschrieben.'])
L.describe('Sprechen 2: Diskutiere (2–3 Minuten): «Sollte öffentlicher Verkehr kostenlos sein?» Nenne Argumente für und gegen, reagiere auf ein Gegenargument und komme zu einem Schluss.',
           ['jeg mener at', 'for det første', 'jeg ser det litt annerledes', 'det kommer an på', 'alt i alt'],
           ['Jeg mener at gratis kollektivtrafikk er en god idé, i hvert fall i byene.', 'For det første ville flere la bilen stå, noe som er bra for miljøet.', 'For det andre er det rettferdig, fordi alle får lik tilgang til transport.', 'Noen vil kanskje si at det blir for dyrt for kommunen. Det har de et poeng i.', 'Men jeg ser det litt annerledes: Færre biler betyr mindre kø og mindre utgifter til veier.', 'Alt i alt tror jeg at fordelene er større enn ulempene, men det kommer an på hvordan det finansieres.'],
           ['Klare Meinung.', 'Argument und Gegenargument.', 'Redemittel für Diskussion.'])
L.speak('Alt i alt mener jeg at fordelene er større enn ulempene.', 'Alles in allem bin ich der Meinung, dass die Vorteile größer sind als die Nachteile.')
L.save()
