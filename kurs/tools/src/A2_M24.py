import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Grammatik-Wiederholung ----------------
L = Lesson('A2-M24-L01', 'Wiederholung: Grammatik A2',
           ['Die wichtigsten A2-Regeln wiederholen', 'Typische Fehler auf A2-Niveau erkennen und korrigieren'], 'A2-M23-L03', kind='review')
L.text('Die A2-Grammatik auf einen Blick', [
    'Zeiten: Präteritum für abgeschlossene Zeitpunkte (I går reiste jeg), Perfekt für Erfahrungen und Dauer bis jetzt (Jeg har bodd her i tre år), Plusquamperfekt für die Vorvergangenheit (Jeg hadde spist).',
    'Zukunft: skal (Plan), kommer til å (Vorhersage), har tenkt å (Absicht), Präsens + Zeitangabe.',
    'Nebensätze: at, fordi, hvis, når, da, som, om, før, etter at, mens. Im Nebensatz steht «ikke» VOR dem Verb: … fordi jeg ikke har tid.',
    'Nach einem vorangestellten Nebensatz folgt das Verb: Hvis det regner, blir vi hjemme.',
    'Adjektive: bestimmte Form mit Doppelbestimmung: den store bilen, det nye huset, de gamle husene. Komparativ/Superlativ: stor – større – størst, god – bedre – best.',
    'sin/si/sitt/sine bezieht sich auf das Subjekt: Han besøker moren sin. Genitiv: Pers bil, bilen til Per.',
    'Reflexive Verben: Jeg gleder meg, du setter deg, han føler seg.'],
       ex=[('Jeg har aldri vært i Tromsø.', 'Ich war noch nie in Tromsø.'), ('Hvis du ikke har tid, kan vi møtes i morgen.', 'Wenn du keine Zeit hast, können wir uns morgen treffen.'), ('Den gamle bilen min er større enn din.', 'Mein altes Auto ist größer als deins.'),
           ('Hun ringte til broren sin.', 'Sie rief ihren Bruder an.'), ('Etter at vi hadde spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.')])
L.verb('repetere', 'wiederholen', 'repeterer', 'repeterte', 'har repetert', 'Vi repeterer A2-grammatikken.', 'Wir wiederholen die A2-Grammatik.')
L.cw('I fjor ___ vi til Italia.', 'Letztes Jahr sind wir nach Italien gereist.', ['reiste', 'har reist', 'reiser'], 'reiste', 'A2-pret-perf')
L.cw('Jeg ___ aldri smakt brunost.', 'Ich habe noch nie Braunkäse probiert.', ['har', 'hadde', 'er'], 'har', 'A2-perf-erfaring')
L.cw('Han sa at han ___ kunne komme.', 'Er sagte, dass er nicht kommen könne.', ['ikke', 'kunne ikke', 'ikke kunne'], 'ikke', 'A2-ikke-leddsetning')
L.cw('Hvis det regner i morgen, ___ vi hjemme.', 'Wenn es morgen regnet, bleiben wir zu Hause.', ['blir', 'vi blir', 'ble'], 'blir', 'A2-hvis-naar')
L.cw('___ jeg var liten, bodde vi i Tyskland.', 'Als ich klein war, wohnten wir in Deutschland.', ['Da', 'Når', 'Hvis'], 'Da', 'A2-da-naar')
L.cw('Det er den ___ filmen jeg har sett.', 'Das ist der beste Film, den ich gesehen habe.', ['beste', 'bedre', 'best'], 'beste', 'A2-superlativ')
L.cw('Jeg liker ___ store huset.', 'Ich mag das große Haus.', ['det', 'den', 'et'], 'det', 'A2-dobbel')
L.cw('Per besøker søsteren ___ hver søndag.', 'Per besucht jeden Sonntag seine Schwester.', ['sin', 'hans', 'sitt'], 'sin', 'A2-sin')
L.cw('Mannen ___ bor ved siden av, er lege.', 'Der Mann, der nebenan wohnt, ist Arzt.', ['som', 'hvem', 'der'], 'som', 'A2-som')
L.cw('Jeg gleder ___ til ferien.', 'Ich freue mich auf die Ferien.', ['meg', 'seg', 'deg'], 'meg', 'A2-refleksiv')
L.cw('Bergen er ___ enn Stavanger.', 'Bergen ist größer als Stavanger.', ['større', 'stor', 'størst'], 'større', 'A2-komparativ')
L.cw('Jeg skal gå ___ i kveld.', 'Ich gehe heute Abend aus.', ['ut', 'ute', 'uten'], 'ut', 'A2-sted-retning')
L.fix('Jeg har vært i Bergen i fjor.', 'Jeg var i Bergen i fjor.', 'form', 'Abgeschlossener Zeitpunkt (i fjor): Präteritum.', 'A2-pret-perf')
L.fix('Han kommer ikke fordi han er ikke frisk.', 'Han kommer ikke fordi han ikke er frisk.', 'order', 'Im Nebensatz: «ikke» vor dem Verb.', 'A2-ikke-leddsetning')
L.fix('Hvis du vil, vi kan gå på kino.', 'Hvis du vil, kan vi gå på kino.', 'order', 'Nach dem Nebensatz kommt das Verb.', 'A2-v2-utvidet')
L.fix('Den bilen er gammel. Jeg liker den gamle bil.', 'Den bilen er gammel. Jeg liker den gamle bilen.', 'form', 'Doppelte Bestimmung: den gamle bilen.', 'A2-dobbel')
L.fix('Anna og hennes mann bor i Oslo. Anna elsker hennes mann.', 'Anna og mannen hennes bor i Oslo. Anna elsker mannen sin.', 'word', 'Bezug auf das Subjekt: sin.', 'A2-sin')
L.fix('Jeg er glad i gaven din!', 'Jeg er glad for gaven din!', 'preposition', 'Sich freuen über = glad for.', 'A2-folelser')
L.fix('I to uker skal vi reise til Spania.', 'Om to uker skal vi reise til Spania.', 'preposition', 'Zukunft: om + Zeitraum.', 'A2-planer')
L.adjf('Det er den ___ (god) kaffen i byen.', 'Superlativ, bestimmt', ['beste'], 'A2-superlativ')
L.vconj('ligge – Perfekt', 'unregelmäßig', ['har ligget'], 'A2-perf-form')
L.tno('Ich wohne seit drei Jahren in Norwegen.', ['Jeg har bodd i Norge i tre år.'], 'A2-perf-varighet')
L.tno('Ich weiß nicht, ob er kommt.', ['Jeg vet ikke om han kommer.'], 'A2-indirekte')
L.tno('Wenn ich mehr Zeit hätte, würde ich mehr lesen.', ['Hvis jeg hadde mer tid, ville jeg lest mer.', 'Hvis jeg hadde mer tid, ville jeg lese mer.'], 'A2-onske')
L.tno('Wir werden wahrscheinlich zu spät kommen.', ['Vi kommer sannsynligvis til å komme for sent.', 'Vi kommer nok til å komme for sent.'], 'A2-futur')
L.dict('Etter at vi hadde spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.')
L.speak('Hvis du ikke har tid i dag, kan vi møtes i morgen.', 'Wenn du heute keine Zeit hast, können wir uns morgen treffen.')
L.save()

# ---------------- L02 Situationen ----------------
L = Lesson('A2-M24-L02', 'Wiederholung: Alltag und Kommunikation A2',
           ['In typischen A2-Situationen sicher reagieren', 'Arzt, Arbeit, Wohnen, Reisen, Telefon und E-Mail'], 'A2-M24-L01', kind='review')
L.text('Wichtige Redemittel A2', [
    'Gesundheit: Jeg har vondt i … Jeg har hatt feber siden i går. Kan jeg få time hos legen?',
    'Arbeit: Jeg har erfaring med … Jeg viser til stillingsannonsen … Jeg jobber deltid / heltid.',
    'Wohnen: Er strøm inkludert? Når er leiligheten ledig? Unnskyld at jeg forstyrrer, men …',
    'Reisen: Jeg vil gjerne bestille et dobbeltrom. Toget er forsinket. Jeg har mistet bagasjen min.',
    'Telefon & E-Mail: Kan jeg få snakke med …? Vil du legge igjen en beskjed? Jeg ser fram til å høre fra deg. Med vennlig hilsen',
    'Meinung & Gefühle: Jeg synes at … Jeg foretrekker … Jeg er glad for … Jeg skulle ønske …'],
       ex=[('Jeg har hatt vondt i halsen i tre dager.', 'Ich habe seit drei Tagen Halsschmerzen.'), ('Kan vi flytte møtet til torsdag?', 'Können wir die Besprechung auf Donnerstag verschieben?'), ('Er det lov å ha husdyr?', 'Sind Haustiere erlaubt?')])
L.word('forresten', 'übrigens', 'adverb', 'Forresten, har du hørt fra Kari?', 'Übrigens, hast du von Kari gehört?')
L.dialog('Første arbeidsdag', 'Lea fängt in einer neuen Firma an und spricht mit einem Kollegen.', ('Kollega', 'Lea'), [
    ('A', 'Hei, du må være Lea! Velkommen. Hvordan har du det?', 'Hallo, du musst Lea sein! Willkommen. Wie geht es dir?'),
    ('B', 'Takk! Litt nervøs, men jeg gleder meg.', 'Danke! Ein bisschen nervös, aber ich freue mich.'),
    ('A', 'Hvor lenge har du bodd i Norge?', 'Wie lange wohnst du schon in Norwegen?'),
    ('B', 'I to år. Før jeg kom hit, jobbet jeg i et IT-firma i München.', 'Seit zwei Jahren. Bevor ich herkam, habe ich bei einer IT-Firma in München gearbeitet.'),
    ('A', 'Så spennende. Forresten, vi spiser lunsj sammen klokka halv tolv. Vil du bli med?', 'Wie spannend. Übrigens, wir essen um halb zwölf zusammen zu Mittag. Möchtest du mitkommen?'),
    ('B', 'Ja, gjerne! Hvis jeg er ferdig med kurset, kommer jeg.', 'Ja, gern! Wenn ich mit der Schulung fertig bin, komme ich.')])
L.cont('Hva feiler det deg?', 'Was fehlt Ihnen?', ['Jeg har hatt vondt i ryggen siden mandag.', 'Jeg har vondt i ryggen siden mandag i går.', 'Jeg feiler ryggen.'], 'Jeg har hatt vondt i ryggen siden mandag.', rule='A2-hos-legen')
L.cont('Han er i et møte. Vil du legge igjen en beskjed?', 'Er ist in einer Besprechung. Möchtest du eine Nachricht hinterlassen?', ['Ja takk, kan han ringe meg tilbake?', 'Ja, jeg legger meg.', 'Nei, jeg er i møtet.'], 'Ja takk, kan han ringe meg tilbake?', rule='A2-telefon')
L.cont('Er strøm inkludert i husleia?', 'Ist Strom in der Miete enthalten?', ['Nei, den kommer i tillegg.', 'Ja, den er ledig fra mai.', 'Nei, det er ikke lov.'], 'Nei, den kommer i tillegg.', rule='A2-leie')
L.cont('Toget er dessverre innstilt.', 'Der Zug fällt leider aus.', ['Går det en buss i stedet?', 'Så fint, takk!', 'Jeg har innstilt toget.'], 'Går det en buss i stedet?', rule='A2-reiseproblem')
L.cont('Passer det på mandag?', 'Passt es am Montag?', ['Mandag passer dårlig. Hva med tirsdag?', 'Mandag er passet.', 'Ja, jeg passer på mandag.'], 'Mandag passer dårlig. Hva med tirsdag?', rule='A2-avtale')
L.cont('Hvorfor søker du denne stillingen?', 'Warum bewirbst du dich auf diese Stelle?', ['Fordi jeg har erfaring med kundeservice og liker å jobbe med mennesker.', 'Fordi jeg har ikke jobb.', 'Jeg søker i fjor.'], 'Fordi jeg har erfaring med kundeservice og liker å jobbe med mennesker.', rule='A2-soknad')
L.pick('Welche Grußformel passt in einer E-Mail an eine Behörde?', ['Med vennlig hilsen', 'Klem', 'Ha det bra!'], 'Med vennlig hilsen', prompt='Formell', rule='A2-epost')
L.tno('Ich möchte gern ein Doppelzimmer für zwei Nächte buchen.', ['Jeg vil gjerne bestille et dobbeltrom for to netter.', 'Jeg vil gjerne bestille et dobbeltrom i to netter.'], 'A2-hotell')
L.tno('Entschuldige die Störung, aber die Musik ist sehr laut.', ['Unnskyld at jeg forstyrrer, men musikken er veldig høy.'], 'A2-nabo')
L.tno('Ich freue mich auf deine Antwort.', ['Jeg ser fram til å høre fra deg.', 'Jeg gleder meg til å høre fra deg.'], 'A2-epost')
L.tno('Du solltest einen warmen Pullover mitnehmen.', ['Du bør ta med en varm genser.', 'Du bør ta med deg en varm genser.'], 'A2-bor')
L.listen('Wie lange wohnt Lea schon in Norwegen?', 'I to år. Før jeg kom hit, jobbet jeg i et IT-firma i München.', ['Seit zwei Jahren', 'Seit zehn Jahren', 'Seit zwei Monaten'], 'Seit zwei Jahren')
L.listen('Wann ist das Mittagessen?', 'Vi spiser lunsj sammen klokka halv tolv.', ['Um 11:30', 'Um 12:30', 'Um 12:00'], 'Um 11:30')
L.dict('Kan vi flytte møtet til torsdag?', 'Können wir die Besprechung auf Donnerstag verschieben?')
L.dbuild('Schreibe ein Telefonat (8–10 Zeilen): Du rufst beim Arzt an, beschreibst deine Beschwerden und bekommst einen Termin. Am Ende musst du ihn verschieben, weil du an dem Tag arbeitest.',
         ['jeg har hatt … siden', 'kan jeg få time', 'passer det', 'kan vi flytte', 'takk for hjelpen'],
         ['A: Legekontoret, god morgen.', 'B: God morgen. Jeg har hatt feber og vondt i halsen siden lørdag. Kan jeg få time?', 'A: Ja. Passer det på torsdag klokka ti?', 'B: Unnskyld, torsdag passer dårlig. Jeg jobber da. Kan vi flytte det til fredag?', 'A: Fredag klokka åtte er ledig.', 'B: Perfekt, den tar jeg.', 'A: Hva er fødselsnummeret ditt?', 'B: Det er 120590 12345.', 'A: Takk, da ses vi på fredag.', 'B: Takk for hjelpen. Ha en fin dag!'],
         ['Beschwerden mit Perfekt + siden.', 'Termin vereinbart und verschoben.', 'Höfliche Formeln.'])
L.speak('Jeg har hatt vondt i halsen siden lørdag. Kan jeg få time i dag?', 'Ich habe seit Samstag Halsschmerzen. Kann ich heute einen Termin bekommen?')
L.save()

# ---------------- L03 Probeprüfung ----------------
L = Lesson('A2-M24-L03', 'Probeprüfung A2',
           ['Alle vier Fertigkeiten auf A2-Niveau prüfen: Lesen, Hören, Schreiben, Sprechen', 'Den eigenen Stand vor B1 einschätzen'], 'A2-M24-L02', kind='review')
L.text('So funktioniert die Probeprüfung', [
    'Die Lektion ist wie eine Prüfung aufgebaut: Lesen, Hören, Grammatik und Wortschatz, Schreiben und Sprechen – ähnlich wie der Norwegischtest «Norskprøven» auf A2-Niveau.',
    'Ziel: mindestens 80 % in der Lernkontrolle. Schreiben und Sprechen bewertest du selbst mit Musterantwort und Kriterien.',
    'Danach kannst du im Bereich «Kurs» den großen Niveautest A2 machen. Das ist eine Übung – kein offizielles GER-Zertifikat.'])
L.reading('Lesen 1: En e-post fra utleieren', [
    ('Hei, alle beboere i Fjellveien 4!', 'Hallo an alle Bewohner der Fjellveien 4!'),
    ('Neste lørdag, 12. april, har vi dugnad fra klokka ti til to.', 'Nächsten Samstag, den 12. April, haben wir von zehn bis zwei Gemeinschaftsarbeit.'),
    ('Vi skal rydde i gården, male benkene og vaske kjelleren.', 'Wir räumen den Hof auf, streichen die Bänke und putzen den Keller.'),
    ('Etter at vi er ferdige, griller vi pølser sammen. Styret betaler.', 'Nachdem wir fertig sind, grillen wir zusammen Würstchen. Der Vorstand bezahlt.'),
    ('Hvis du ikke kan komme, må du gi beskjed innen onsdag.', 'Wenn du nicht kommen kannst, musst du bis Mittwoch Bescheid geben.'),
    ('Husk også: Fra 1. mai skal matavfall i grønne poser. Med vennlig hilsen, Styret', 'Denk auch daran: Ab 1. Mai kommt Bioabfall in grüne Tüten. Mit freundlichen Grüßen, der Vorstand')],
    [('Was passiert am 12. April?', ['Gemeinschaftsarbeit im Haus', 'Eine Hausversammlung', 'Die Müllabfuhr kommt'], 'Gemeinschaftsarbeit im Haus'),
     ('Was gibt es nach der Arbeit?', ['Gegrillte Würstchen', 'Kaffee und Kuchen', 'Nichts'], 'Gegrillte Würstchen'),
     ('Was muss man tun, wenn man nicht kommen kann?', ['Bis Mittwoch Bescheid geben', 'Geld bezahlen', 'Am Sonntag arbeiten'], 'Bis Mittwoch Bescheid geben'),
     ('Was ändert sich ab Mai?', ['Bioabfall kommt in grüne Tüten', 'Der Keller wird geschlossen', 'Grillen ist verboten'], 'Bioabfall kommt in grüne Tüten')])
L.reading('Lesen 2: Stillingsannonse', [
    ('Kafé Solsiden søker blid og serviceinnstilt medarbeider i 60 % stilling.', 'Café Solsiden sucht freundliche und serviceorientierte Mitarbeiterin/Mitarbeiter in 60-%-Stelle.'),
    ('Arbeidstiden er hovedsakelig i helgene og noen kvelder.', 'Die Arbeitszeit ist hauptsächlich am Wochenende und an einigen Abenden.'),
    ('Du bør ha erfaring fra restaurant eller butikk og snakke norsk på A2-nivå eller bedre.', 'Du solltest Erfahrung aus Restaurant oder Geschäft haben und Norwegisch auf A2-Niveau oder besser sprechen.'),
    ('Søknad med CV sendes til jobb@solsiden.no innen 30. mars.', 'Bewerbung mit Lebenslauf bis 30. März an jobb@solsiden.no senden.')],
    [('Wie viel Prozent ist die Stelle?', ['60 %', '100 %', '30 %'], '60 %'),
     ('Wann arbeitet man hauptsächlich?', ['Am Wochenende und an einigen Abenden', 'Montag bis Freitag tagsüber', 'Nur nachts'], 'Am Wochenende und an einigen Abenden'),
     ('Welches Norwegischniveau wird erwartet?', ['Mindestens A2', 'Mindestens B2', 'Muttersprache'], 'Mindestens A2')])
L.listen('Hören 1: Warum ruft die Person an?', 'Hei, det er Sara. Jeg må dessverre flytte timen min på fredag, for jeg har fått forfall.', ['Sie muss ihren Termin verschieben.', 'Sie möchte einen neuen Termin.', 'Sie ist krank und braucht einen Arzt.'], 'Sie muss ihren Termin verschieben.')
L.listen('Hören 2: Wie wird das Wetter morgen in Bergen?', 'I morgen blir det regn og sterk vind på Vestlandet, men sol på Østlandet.', ['Regen und starker Wind', 'Sonnig', 'Schnee'], 'Regen und starker Wind')
L.listen('Hören 3: Was ist das Problem?', 'Unnskyld, jeg har mistet bagasjen min. Kofferten kom ikke med flyet fra Frankfurt.', ['Der Koffer ist nicht angekommen.', 'Der Flug ist ausgefallen.', 'Der Pass ist weg.'], 'Der Koffer ist nicht angekommen.')
L.listen('Hören 4: Seit wann hat die Person Schmerzen?', 'Jeg har hatt vondt i ryggen siden forrige onsdag.', ['Seit letztem Mittwoch', 'Seit gestern', 'Seit einem Monat'], 'Seit letztem Mittwoch')
L.listen('Hören 5: Was hat die Person früher gemacht?', 'Da jeg bodde i Spania, pleide jeg å bade i havet hver morgen.', ['Jeden Morgen im Meer gebadet', 'Jeden Abend gejoggt', 'Spanisch unterrichtet'], 'Jeden Morgen im Meer gebadet')
L.listen_in('Hören 6: Schreibe das Datum der Besichtigung (z. B. 5. mai).', 'Visningen er søndag fjortende juni klokka ett.', ['14. juni', '14 juni', 'fjortende juni', '14.06', '14.6'])
L.cw('Jeg ___ bodd i Norge i fire år.', 'Ich wohne seit vier Jahren in Norwegen.', ['har', 'er', 'hadde'], 'har', 'A2-perf-varighet')
L.cw('Han sa at han ___ hadde tid.', 'Er sagte, dass er keine Zeit hatte.', ['ikke', 'ikke hadde', 'hadde ikke'], 'ikke', 'A2-ikke-leddsetning')
L.cw('Det var den ___ dagen i mitt liv.', 'Das war der schönste Tag meines Lebens.', ['fineste', 'finere', 'fin'], 'fineste', 'A2-superlativ')
L.cw('Kari ringer til moren ___.', 'Kari ruft ihre (eigene) Mutter an.', ['sin', 'hennes', 'si'], 'sin', 'A2-sin')
L.cw('___ vinteren går vi på ski.', 'Im Winter fahren wir Ski.', ['Om', 'I', 'På'], 'Om', 'A2-aarstid')
L.cw('Jeg er redd ___ edderkopper.', 'Ich habe Angst vor Spinnen.', ['for', 'av', 'på'], 'for', 'A2-folelser')
L.cw('Vi pleide ___ spille kort om kvelden.', 'Wir haben abends immer Karten gespielt.', ['å', '–', 'til'], 'å', 'A2-pleide')
L.cw('Etter at vi ___ spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['hadde', 'har', 'var'], 'hadde', 'A2-pluskv')
L.tno('Bevor ich nach Norwegen kam, wohnte ich in Wien.', ['Før jeg kom til Norge, bodde jeg i Wien.'], 'A2-tidskonj')
L.tno('Ich wünschte, ich könnte besser Norwegisch.', ['Jeg skulle ønske jeg kunne bedre norsk.', 'Jeg skulle ønske jeg kunne snakke bedre norsk.', 'Jeg skulle ønske at jeg kunne bedre norsk.'], 'A2-onske')
L.dict('Hvis du ikke kan komme, må du gi beskjed innen onsdag.', 'Wenn du nicht kommen kannst, musst du bis Mittwoch Bescheid geben.')
L.letter('Schreiben: Bewirb dich auf die Stelle im Café Solsiden (80–100 Wörter): Wer bist du, welche Erfahrung hast du, warum passt du, wann kannst du arbeiten?',
         ['jeg viser til', 'jeg har erfaring med', 'jeg er', 'jeg kan jobbe', 'jeg ser fram til å', 'med vennlig hilsen'],
         'Hei,\n\njeg viser til stillingsannonsen deres på nettet og søker på stillingen som medarbeider. Jeg heter Anna Kowalski, er 29 år og kommer fra Polen. Jeg har bodd i Norge i tre år. Før jeg kom hit, jobbet jeg to år på en kafé i Kraków, og nå jobber jeg deltid i en bakeributikk. Jeg er blid, liker å jobbe med mennesker og snakker norsk på A2-nivå. Jeg kan jobbe i helgene og om kveldene.\n\nJeg ser fram til å høre fra dere.\n\nMed vennlig hilsen\nAnna Kowalski',
         ['Formeller Aufbau mit Anrede und Gruß.', 'Alle vier Punkte beantwortet.', 'Präteritum/Perfekt richtig, Nebensätze korrekt.'], minWords=80)
L.describe('Sprechen (nimm dich auf, ca. 2 Minuten): Erzähle von dir – wie lange du in Norwegen bist (oder warum du Norwegisch lernst), was du früher gemacht hast, was dir gefällt und nicht gefällt, und deine Pläne für die Zukunft.',
           ['jeg har bodd / lært … i', 'før jeg', 'jeg pleide å', 'jeg liker … bedre enn', 'om … år skal jeg', 'det kommer an på'],
           ['Jeg har lært norsk i omtrent ett år.', 'Før jeg begynte på kurset, kunne jeg bare si «hei» og «takk».', 'Da jeg bodde i Tyskland, pleide jeg å reise til Norge på ferie.', 'Jeg liker naturen her bedre enn i Tyskland, men jeg savner brødet.', 'Om ett år skal jeg ta B1-prøven.', 'Kanskje flytter vi til Bergen – det kommer an på jobben.'],
           ['Mindestens drei Zeitformen.', 'Begründungen und Vergleiche.', 'Flüssig, in ganzen Sätzen.'])
L.speak('Om ett år skal jeg ta B1-prøven, og etter hvert vil jeg jobbe på norsk.', 'In einem Jahr mache ich die B1-Prüfung, und mit der Zeit möchte ich auf Norwegisch arbeiten.')
L.save()
