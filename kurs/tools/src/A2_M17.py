import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Berufe ----------------
L = Lesson('A2-M17-L01', 'Hva jobber du som? Beruf und Arbeitsplatz',
           ['Über Beruf, Arbeitszeit und Arbeitsplatz sprechen', 'jobbe som / være + Beruf ohne Artikel benutzen', 'Vor- und Nachteile einer Arbeit beschreiben'], 'A2-M16-L03')
L.rule('A2-yrke', 'Über den Beruf sprechen',
       ['Beruf ohne Artikel (wie im Deutschen): Jeg er sykepleier. Hun jobber som lærer. Frage: Hva jobber du med? / Hva jobber du som? / Hva er yrket ditt?',
        'Ort: jobbe på et sykehus / på et kontor / i en bank / i en butikk / hjemme.',
        'Arbeitszeit: jobbe heltid (Vollzeit) / deltid (Teilzeit) / skift (Schicht) / natt. Jeg jobber 80 prosent.',
        'Mit Adjektiv steht der Artikel: Han er en flink lærer.'],
       table=(['Frage', 'Antwort'], [['Hva jobber du med?', 'Jeg jobber med IT.'], ['Hva jobber du som?', 'Jeg jobber som elektriker.'], ['Hvor jobber du?', 'Jeg jobber på et hotell.'], ['Jobber du heltid?', 'Nei, jeg jobber deltid, 60 prosent.']]),
       ex=[('Jeg er kokk og jobber på en restaurant.', 'Ich bin Koch und arbeite in einem Restaurant.'), ('Hun jobber skift på sykehuset.', 'Sie arbeitet Schicht im Krankenhaus.'), ('Han er en dyktig snekker.', 'Er ist ein tüchtiger Tischler.')],
       mistakes=[('Jeg er en lærer.', 'Jeg er lærer.', 'Beruf ohne Artikel.'), ('Jeg jobber som en sykepleier.', 'Jeg jobber som sykepleier.', 'Ohne Artikel.')])
for w, tr, d, ip, dp, ex, extr in [
    ('sykepleier', 'Krankenpfleger(in)', 'sykepleieren', 'sykepleiere', 'sykepleierne', 'Hun er sykepleier.', 'Sie ist Krankenpflegerin.'),
    ('lærer', 'Lehrer(in)', 'læreren', 'lærere', 'lærerne', 'Han jobber som lærer.', 'Er arbeitet als Lehrer.'),
    ('kokk', 'Koch, Köchin', 'kokken', 'kokker', 'kokkene', 'Kokken lager god mat.', 'Der Koch macht gutes Essen.'),
    ('snekker', 'Tischler(in), Zimmermann', 'snekkeren', 'snekkere', 'snekkerne', 'Snekkeren bygger en terrasse.', 'Der Tischler baut eine Terrasse.'),
    ('elektriker', 'Elektriker(in)', 'elektrikeren', 'elektrikere', 'elektrikerne', 'Vi trenger en elektriker.', 'Wir brauchen einen Elektriker.'),
    ('ingeniør', 'Ingenieur(in)', 'ingeniøren', 'ingeniører', 'ingeniørene', 'Hun er ingeniør i et oljeselskap.', 'Sie ist Ingenieurin in einer Ölfirma.'),
    ('renholder', 'Reinigungskraft', 'renholderen', 'renholdere', 'renholderne', 'Han jobber som renholder.', 'Er arbeitet als Reinigungskraft.'),
    ('yrke', 'Beruf', 'yrket', 'yrker', 'yrkene', 'Hva er yrket ditt?', 'Was ist dein Beruf?'),
    ('kontor', 'Büro', 'kontoret', 'kontorer', 'kontorene', 'Jeg jobber på et kontor.', 'Ich arbeite in einem Büro.')]:
    L.noun(w, 'n' if w in ('yrke', 'kontor') else 'm', tr, d, ip, dp, ex, extr)
L.mass('heltid', 'm', 'Vollzeit', 'Jeg jobber heltid.', 'Ich arbeite Vollzeit.')
L.mass('deltid', 'm', 'Teilzeit', 'Hun jobber deltid.', 'Sie arbeitet Teilzeit.')
L.noun('skift', 'n', 'Schicht', 'skiftet', 'skift', 'skiftene', 'Han jobber skift.', 'Er arbeitet Schicht.')
L.adj('dyktig', 'tüchtig, fähig', 'dyktig', 'dyktige', 'en dyktig snekker', 'ein tüchtiger Tischler')
L.adj('stressende', 'stressig', 'stressende', 'stressende', 'Jobben er stressende.', 'Die Arbeit ist stressig.')
L.examples([('Hva jobber du med? – Jeg jobber med regnskap.', 'Was machst du beruflich? – Ich arbeite in der Buchhaltung.'), ('Hun jobber som renholder på en skole.', 'Sie arbeitet als Reinigungskraft an einer Schule.'),
            ('Jeg jobber deltid, fire dager i uka.', 'Ich arbeite Teilzeit, vier Tage pro Woche.'), ('Det beste med jobben er kollegaene.', 'Das Beste an der Arbeit sind die Kollegen.'), ('Det verste er at jeg må jobbe natt.', 'Das Schlimmste ist, dass ich nachts arbeiten muss.')])
L.dialog('Hva jobber du med?', 'Zwei Nachbarn im Gespräch.', ('Geir', 'Amina'), [
    ('A', 'Hva jobber du med, Amina?', 'Was machst du beruflich, Amina?'),
    ('B', 'Jeg er sykepleier. Jeg jobber på Haukeland sykehus.', 'Ich bin Krankenpflegerin. Ich arbeite im Haukeland-Krankenhaus.'),
    ('A', 'Jobber du skift?', 'Arbeitest du Schicht?'),
    ('B', 'Ja, dag, kveld og natt. Det er slitsomt, men jeg liker pasientene.', 'Ja, Tag, Abend und Nacht. Es ist anstrengend, aber ich mag die Patienten.'),
    ('A', 'Jeg er snekker, så jeg begynner tidlig, men er ferdig klokka tre.', 'Ich bin Tischler, deshalb fange ich früh an, bin aber um drei fertig.'),
    ('B', 'Det høres deilig ut!', 'Das klingt herrlich!')])
L.cw('Jeg er ___.', 'Ich bin Lehrerin.', ['lærer', 'en lærer', 'læreren'], 'lærer', 'A2-yrke')
L.cw('Han jobber ___ elektriker.', 'Er arbeitet als Elektriker.', ['som', 'like', 'for'], 'som', 'A2-yrke')
L.cw('Hun jobber ___ et sykehus.', 'Sie arbeitet in einem Krankenhaus.', ['på', 'i', 'hos'], 'på', 'A2-yrke')
L.cw('Han er ___ dyktig snekker.', 'Er ist ein tüchtiger Tischler.', ['en', '–', 'et'], 'en', 'A2-yrke', 'Mit Adjektiv steht der Artikel.')
L.mq('Jeg jobber som kokk.', ['Hva jobber du som?', 'Hva jobber du med?'], rule='A2-yrke')
L.mq('Jeg jobber på et hotell.', 'Hvor jobber du?', rule='A2-yrke')
L.fix('Jeg er en ingeniør.', 'Jeg er ingeniør.', 'extra', 'Beruf ohne Artikel.', 'A2-yrke')
L.fix('Hun jobber som en renholder.', 'Hun jobber som renholder.', 'extra', 'Beruf ohne Artikel.', 'A2-yrke')
L.word_in('Krankenpflegerin', 'sykepleier', 'Beruf', 'A2-yrke')
L.word_in('Tischler', 'snekker', 'Beruf', 'A2-yrke')
L.word_in('Teilzeit', 'deltid', None, 'A2-yrke')
L.tno('Ich bin Koch und arbeite in einem Restaurant.', ['Jeg er kokk og jobber på en restaurant.', 'Jeg er kokk og jobber i en restaurant.'], 'A2-yrke')
L.tno('Was machst du beruflich?', ['Hva jobber du med?', 'Hva jobber du som?'], 'A2-yrke')
L.tno('Sie arbeitet Teilzeit, vier Tage pro Woche.', ['Hun jobber deltid, fire dager i uka.', 'Hun jobber deltid, fire dager i uken.'], 'A2-yrke')
L.tde('Det verste er at jeg må jobbe natt.', ['Das Schlimmste ist, dass ich nachts arbeiten muss.', 'Das Schlimmste ist, dass ich Nachtschicht arbeiten muss.'], 'A2-yrke')
L.listen('Wo arbeitet Amina?', 'Jeg er sykepleier. Jeg jobber på Haukeland sykehus.', ['Im Krankenhaus', 'In einer Schule', 'In einem Büro'], 'Im Krankenhaus')
L.listen('Wann ist Geir fertig?', 'Jeg er snekker, så jeg begynner tidlig, men er ferdig klokka tre.', ['Um drei', 'Um fünf', 'Um eins'], 'Um drei')
L.dict('Jeg jobber deltid, fire dager i uka.', 'Ich arbeite Teilzeit, vier Tage pro Woche.')
L.dict('Det beste med jobben er kollegaene.', 'Das Beste an der Arbeit sind die Kollegen.')
L.open('Beschreibe deine Arbeit (oder deinen Traumjob) in 5–6 Sätzen: Beruf, Arbeitsort, Arbeitszeit, was gut und was schwierig ist.',
       ['jeg er …', 'jeg jobber som', 'på et …', 'heltid/deltid', 'det beste er', 'det verste er'],
       'Jeg er ingeniør og jobber på et kontor i Stavanger. Jeg jobber heltid, fra åtte til fire. Det beste med jobben er at oppgavene er spennende. Kollegaene mine er hyggelige. Det verste er at jeg sitter foran PC-en hele dagen.',
       ['Beruf ohne Artikel.', 'Präposition beim Arbeitsort.', 'Nebensätze mit «at».'])
L.speak('Jeg er sykepleier og jobber skift på sykehuset.', 'Ich bin Krankenpflegerin und arbeite Schicht im Krankenhaus.')
L.save()

# ---------------- L02 Bewerbung ----------------
L = Lesson('A2-M17-L02', 'Søke jobb: Stellenanzeige und Bewerbung',
           ['Eine einfache Stellenanzeige verstehen', 'Erfahrung und Ausbildung beschreiben', 'Auf typische Fragen im Vorstellungsgespräch antworten'], 'A2-M17-L01')
L.rule('A2-soknad', 'Bewerben auf Norwegisch',
       ['søke på en stilling / en jobb (sich bewerben um): Jeg vil søke på stillingen som …',
        'Erfahrung: Jeg har jobbet som … i … år. Jeg har erfaring med … (Erfahrung mit). Jeg har utdanning som … (Ausbildung als).',
        'Stärken: Jeg er pålitelig (zuverlässig), fleksibel, flink til å samarbeide (gut im Team).',
        'In der Anzeige: Vi søker … (Wir suchen …), Søknadsfrist (Bewerbungsfrist), Tiltredelse (Arbeitsbeginn), Krav (Anforderungen), Vi tilbyr (Wir bieten).'],
       ex=[('Jeg vil søke på stillingen som butikkmedarbeider.', 'Ich möchte mich auf die Stelle als Verkäufer bewerben.'), ('Jeg har tre års erfaring fra hotellbransjen.', 'Ich habe drei Jahre Erfahrung in der Hotelbranche.')],
       mistakes=[('Jeg søker for jobben.', 'Jeg søker på jobben.', 'søke PÅ.'), ('Jeg har erfaring i salg.', 'Jeg har erfaring med salg.', 'erfaring MED.')])
L.noun('stilling', 'm', 'Stelle, Position', 'stillingen', 'stillinger', 'stillingene', 'Stillingen er ledig fra mars.', 'Die Stelle ist ab März frei.')
L.noun('søknadsfrist', 'm', 'Bewerbungsfrist', 'søknadsfristen', 'søknadsfrister', 'søknadsfristene', 'Søknadsfrist: 15. mai.', 'Bewerbungsfrist: 15. Mai.')
L.noun('erfaring', 'm', 'Erfahrung', 'erfaringen', 'erfaringer', 'erfaringene', 'Har du erfaring med barn?', 'Hast du Erfahrung mit Kindern?')
L.noun('utdanning', 'm', 'Ausbildung', 'utdanningen', 'utdanninger', 'utdanningene', 'Hvilken utdanning har du?', 'Welche Ausbildung hast du?')
L.noun('CV', 'm', 'Lebenslauf', 'CV-en', 'CV-er', 'CV-ene', 'Send CV og søknad.', 'Schick Lebenslauf und Bewerbung.')
L.noun('jobbintervju', 'n', 'Vorstellungsgespräch', 'jobbintervjuet', 'jobbintervjuer', 'jobbintervjuene', 'Jeg har jobbintervju i morgen.', 'Ich habe morgen ein Vorstellungsgespräch.')
L.noun('arbeidsgiver', 'm', 'Arbeitgeber', 'arbeidsgiveren', 'arbeidsgivere', 'arbeidsgiverne', 'Arbeidsgiveren ringte meg.', 'Der Arbeitgeber hat mich angerufen.')
L.adj('pålitelig', 'zuverlässig', 'pålitelig', 'pålitelige', 'Jeg er pålitelig og punktlig.', 'Ich bin zuverlässig und pünktlich.')
L.adj('fleksibel', 'flexibel', 'fleksibelt', 'fleksible', 'Arbeidstiden er fleksibel.', 'Die Arbeitszeit ist flexibel.')
L.verb('søke på', 'sich bewerben um', 'søker på', 'søkte på', 'har søkt på', 'Jeg har søkt på ti jobber.', 'Ich habe mich auf zehn Stellen beworben.')
L.verb('samarbeide', 'zusammenarbeiten', 'samarbeider', 'samarbeidet', 'har samarbeidet', 'Jeg er flink til å samarbeide.', 'Ich kann gut im Team arbeiten.')
L.examples([('Vi søker en blid og pålitelig medarbeider.', 'Wir suchen einen freundlichen und zuverlässigen Mitarbeiter.'), ('Jeg har utdanning som kokk fra Tyskland.', 'Ich habe eine Ausbildung als Koch aus Deutschland.'),
            ('Hvorfor søker du på denne stillingen?', 'Warum bewirbst du dich auf diese Stelle?'), ('Jeg kan begynne med en gang.', 'Ich kann sofort anfangen.'), ('Vi tilbyr gode arbeidsvilkår og et hyggelig arbeidsmiljø.', 'Wir bieten gute Arbeitsbedingungen und ein angenehmes Arbeitsumfeld.')])
L.reading('Stillingsannonse', [('Kafé Solsiden i Trondheim søker servitør, 80 prosent stilling.', 'Café Solsiden in Trondheim sucht eine Servicekraft, 80-Prozent-Stelle.'),
                               ('Vi ønsker at du har erfaring fra servering og snakker godt norsk.', 'Wir wünschen, dass du Erfahrung im Service hast und gut Norwegisch sprichst.'),
                               ('Du må kunne jobbe kveld og helg.', 'Du musst abends und am Wochenende arbeiten können.'),
                               ('Vi tilbyr et hyggelig arbeidsmiljø og gode kolleger.', 'Wir bieten ein angenehmes Arbeitsumfeld und gute Kollegen.'),
                               ('Søknadsfrist: 1. april. Send søknad og CV til jobb@solsiden.no.', 'Bewerbungsfrist: 1. April. Schick Bewerbung und Lebenslauf an jobb@solsiden.no.')],
          [('Welche Stelle wird angeboten?', ['Servicekraft', 'Koch', 'Reinigungskraft'], 'Servicekraft'),
           ('Wann muss man arbeiten können?', ['Abends und am Wochenende', 'Nur vormittags', 'Nur nachts'], 'Abends und am Wochenende'),
           ('Bis wann muss man sich bewerben?', ['Bis 1. April', 'Bis 1. Mai', 'Sofort'], 'Bis 1. April')])
L.dialog('Jobbintervju', 'Vorstellungsgespräch im Café.', ('Leder', 'Søker'), [
    ('A', 'Velkommen! Fortell litt om deg selv.', 'Willkommen! Erzähl ein bisschen von dir.'),
    ('B', 'Jeg heter Luca og kommer fra Italia. Jeg har jobbet som servitør i fem år.', 'Ich heiße Luca und komme aus Italien. Ich habe fünf Jahre als Kellner gearbeitet.'),
    ('A', 'Hvorfor søker du på denne stillingen?', 'Warum bewirbst du dich auf diese Stelle?'),
    ('B', 'Jeg liker å jobbe med mennesker, og jeg er flink til å samarbeide.', 'Ich arbeite gern mit Menschen, und ich bin gut im Team.'),
    ('A', 'Kan du jobbe i helgene?', 'Kannst du an den Wochenenden arbeiten?'),
    ('B', 'Ja, det passer fint. Jeg kan begynne med en gang.', 'Ja, das passt gut. Ich kann sofort anfangen.')])
L.prep('Jeg vil søke ___ stillingen som servitør.', 'Ich möchte mich auf die Stelle als Kellner bewerben.', ['på', 'for', 'om'], 'på', 'A2-soknad')
L.prep('Har du erfaring ___ barn?', 'Hast du Erfahrung mit Kindern?', ['med', 'i', 'av'], 'med', 'A2-soknad')
L.cw('Jeg er flink til å ___.', 'Ich kann gut im Team arbeiten.', ['samarbeide', 'samarbeider', 'samarbeidet'], 'samarbeide', 'A2-soknad')
L.cw('Jeg har ___ som kokk.', 'Ich habe eine Ausbildung als Koch.', ['utdanning', 'erfaring', 'stilling'], 'utdanning', 'A2-soknad')
L.cont('Fortell litt om deg selv.', 'Erzähl ein bisschen von dir.', ['Jeg har jobbet som kokk i seks år.', 'Jeg er jobbet kokk seks år.', 'Jeg jobber som kokk siden seks år.'], 'Jeg har jobbet som kokk i seks år.', rule='A2-soknad')
L.cont('Når kan du begynne?', 'Wann kannst du anfangen?', ['Jeg kan begynne med en gang.', 'Jeg begynner i en gang.', 'Jeg har begynt i går.'], 'Jeg kan begynne med en gang.')
L.fix('Jeg søker for jobben som lærer.', 'Jeg søker på jobben som lærer.', 'preposition', 'søke PÅ.', 'A2-soknad')
L.fix('Jeg har erfaring i salg.', 'Jeg har erfaring med salg.', 'preposition', 'erfaring MED.', 'A2-soknad')
L.tno('Ich habe drei Jahre als Kellner gearbeitet.', 'Jeg har jobbet som servitør i tre år.', 'A2-soknad')
L.tno('Warum bewirbst du dich auf diese Stelle?', 'Hvorfor søker du på denne stillingen?', 'A2-soknad')
L.tno('Ich bin zuverlässig und flexibel.', 'Jeg er pålitelig og fleksibel.', 'A2-soknad')
L.tde('Vi tilbyr et hyggelig arbeidsmiljø.', ['Wir bieten ein angenehmes Arbeitsumfeld.', 'Wir bieten ein nettes Arbeitsklima.'], 'A2-soknad')
L.listen('Wie lange hat Luca als Kellner gearbeitet?', 'Jeg har jobbet som servitør i fem år.', ['Fünf Jahre', 'Drei Jahre', 'Ein Jahr'], 'Fünf Jahre')
L.dict('Jeg har utdanning som kokk fra Tyskland.', 'Ich habe eine Ausbildung als Koch aus Deutschland.')
L.dict('Jeg kan begynne med en gang.', 'Ich kann sofort anfangen.')
L.letter('Schreibe eine kurze Bewerbung (60–80 Wörter) auf die Stelle im Café Solsiden: wer du bist, deine Erfahrung, warum du passt, wann du anfangen kannst.',
         ['Jeg vil søke på stillingen som', 'jeg har jobbet som', 'erfaring med', 'jeg er', 'jeg kan begynne'],
         'Hei!\nJeg vil søke på stillingen som servitør hos Kafé Solsiden. Jeg heter Anna Weber og er 28 år. Jeg har jobbet som servitør i Berlin i fire år og har god erfaring med kunder. Jeg er blid, pålitelig og flink til å samarbeide. Jeg kan jobbe kveld og helg, og jeg kan begynne med en gang.\nMed vennlig hilsen\nAnna Weber',
         ['Anrede und Gruß.', 'søke på, erfaring med.', 'Perfekt für Erfahrung.'], minWords=60)
L.speak('Jeg vil søke på stillingen som servitør.', 'Ich möchte mich auf die Stelle als Kellner bewerben.')
L.save()

# ---------------- L03 Ausbildung ----------------
L = Lesson('A2-M17-L03', 'Skole og utdanning: Ausbildung in Norwegen',
           ['Das norwegische Schul- und Ausbildungssystem in Grundzügen kennen', 'Über die eigene Schul- und Ausbildungszeit sprechen', 'Wörter rund um Studium und Kurse benutzen'], 'A2-M17-L02')
L.text('Utdanning i Norge', ['Kinder gehen ab einem Jahr oft in den «barnehage». Mit sechs Jahren beginnt die «barneskole» (1.–7. Klasse), danach kommt die «ungdomsskole» (8.–10. Klasse).',
                             'Dann wählen die meisten die «videregående skole» (3 Jahre): entweder studieförberedende (zum Studium) oder yrkesfag (Berufsausbildung, meist mit «fagbrev»).',
                             'Danach kann man an einer «høyskole» oder einem «universitet» studieren: bachelor (3 Jahre), master (2 Jahre). Öffentliche Hochschulen kosten keine Studiengebühren.',
                             'Für Erwachsene gibt es Norwegischkurse und Weiterbildung; Hilfe bei Arbeit und Ausbildung bietet NAV.'])
L.rule('A2-utdanning', 'Über Ausbildung sprechen',
       ['gå på skolen / på universitetet (zur Schule / zur Uni gehen), studere ved / på (an), ta en utdanning (eine Ausbildung machen), ta fagbrev, bli ferdig med (fertig werden mit).',
        'Ich habe … studiert: Jeg har studert økonomi ved universitetet i Wien. Jeg tok en bachelor i 2015.',
        'Ich habe einen Abschluss: Jeg har en master i … / Jeg er utdannet lærer (ausgebildete Lehrerin).'],
       ex=[('Jeg gikk på videregående i Graz.', 'Ich war in Graz auf der weiterführenden Schule.'), ('Hun studerer medisin ved Universitetet i Oslo.', 'Sie studiert Medizin an der Universität Oslo.'), ('Han er utdannet elektriker.', 'Er ist ausgebildeter Elektriker.')],
       mistakes=[('Jeg har studert i økonomi.', 'Jeg har studert økonomi.', 'studere + Fach ohne Präposition.'), ('Jeg går i universitetet.', 'Jeg går på universitetet.', 'gå PÅ skolen/universitetet.')])
L.noun('barneskole', 'm', 'Grundschule', 'barneskolen', 'barneskoler', 'barneskolene', 'Datteren min går på barneskolen.', 'Meine Tochter geht in die Grundschule.')
L.noun('ungdomsskole', 'm', 'Mittelstufe (8.–10. Klasse)', 'ungdomsskolen', 'ungdomsskoler', 'ungdomsskolene', 'Han begynner på ungdomsskolen i høst.', 'Er kommt im Herbst in die Mittelstufe.')
L.phrase('videregående', 'weiterführende Schule (Oberstufe)', 'Hun går på videregående.', 'Sie geht auf die Oberstufe.')
L.noun('universitet', 'n', 'Universität', 'universitetet', 'universiteter', 'universitetene', 'Han studerer ved universitetet.', 'Er studiert an der Universität.')
L.noun('fagbrev', 'n', 'Gesellenbrief', 'fagbrevet', 'fagbrev', 'fagbrevene', 'Hun tok fagbrev som frisør.', 'Sie hat den Gesellenbrief als Friseurin gemacht.')
L.noun('fag', 'n', 'Fach', 'faget', 'fag', 'fagene', 'Hvilket fag liker du best?', 'Welches Fach magst du am liebsten?')
L.noun('elev', 'm', 'Schüler(in)', 'eleven', 'elever', 'elevene', 'Klassen har tjue elever.', 'Die Klasse hat zwanzig Schüler.')
L.noun('student', 'm', 'Student(in)', 'studenten', 'studenter', 'studentene', 'Hun er student i Bergen.', 'Sie ist Studentin in Bergen.')
L.adj('utdannet', 'ausgebildet', 'utdannet', 'utdannede', 'Han er utdannet lærer.', 'Er ist ausgebildeter Lehrer.')
L.verb('bli ferdig med', 'fertig werden mit', 'blir ferdig med', 'ble ferdig med', 'har blitt ferdig med', 'Jeg ble ferdig med studiet i 2018.', 'Ich habe das Studium 2018 abgeschlossen.')
L.examples([('Jeg gikk på skolen i tretten år.', 'Ich bin dreizehn Jahre zur Schule gegangen.'), ('Etter videregående studerte jeg kjemi.', 'Nach der Oberstufe habe ich Chemie studiert.'),
            ('Hun tok fagbrev som rørlegger.', 'Sie hat den Gesellenbrief als Installateurin gemacht.'), ('Det beste faget mitt var historie.', 'Mein bestes Fach war Geschichte.'), ('Jeg vil ta en master i Norge.', 'Ich möchte in Norwegen einen Master machen.')])
L.dialog('Utdanning', 'Beim Termin bei NAV.', ('Veileder', 'Deltaker'), [
    ('A', 'Hvilken utdanning har du?', 'Welche Ausbildung hast du?'),
    ('B', 'Jeg har en bachelor i økonomi fra Polen.', 'Ich habe einen Bachelor in Wirtschaft aus Polen.'),
    ('A', 'Har du fått utdanningen godkjent i Norge?', 'Hast du deine Ausbildung in Norwegen anerkennen lassen?'),
    ('B', 'Nei, ikke ennå. Hvordan gjør jeg det?', 'Nein, noch nicht. Wie mache ich das?'),
    ('A', 'Du søker hos HK-dir på nettet. Det tar noen måneder.', 'Du stellst online einen Antrag bei HK-dir. Das dauert ein paar Monate.'),
    ('B', 'Takk. Og i mellomtiden vil jeg forbedre norsken min.', 'Danke. Und in der Zwischenzeit möchte ich mein Norwegisch verbessern.')])
L.prep('Hun studerer ___ Universitetet i Oslo.', 'Sie studiert an der Universität Oslo.', ['ved', 'i', 'til'], 'ved', 'A2-utdanning')
L.prep('Sønnen min går ___ barneskolen.', 'Mein Sohn geht in die Grundschule.', ['på', 'i', 'til'], 'på', 'A2-utdanning')
L.cw('Jeg har studert ___.', 'Ich habe Wirtschaft studiert.', ['økonomi', 'i økonomi', 'på økonomi'], 'økonomi', 'A2-utdanning')
L.cw('Han er ___ elektriker.', 'Er ist ausgebildeter Elektriker.', ['utdannet', 'utdanning', 'utdannede'], 'utdannet', 'A2-utdanning')
L.pick('Mit wie vielen Jahren kommen Kinder in Norwegen in die Schule?', ['Mit sechs', 'Mit sieben', 'Mit fünf'], 'Mit sechs', prompt='Wissen', rule='A2-utdanning')
L.pick('Wie heißt die Oberstufe (nach der 10. Klasse)?', ['videregående skole', 'ungdomsskole', 'høyskole'], 'videregående skole', prompt='Wissen', rule='A2-utdanning')
L.fix('Jeg går i universitetet.', 'Jeg går på universitetet.', 'preposition', 'gå PÅ universitetet.', 'A2-utdanning')
L.fix('Jeg har studert i historie.', 'Jeg har studert historie.', 'extra', 'studere + Fach ohne Präposition.', 'A2-utdanning')
L.tno('Ich habe einen Bachelor in Wirtschaft.', 'Jeg har en bachelor i økonomi.', 'A2-utdanning')
L.tno('Nach der Oberstufe habe ich Chemie studiert.', 'Etter videregående studerte jeg kjemi.', 'A2-utdanning')
L.tno('Ich habe das Studium 2018 abgeschlossen.', ['Jeg ble ferdig med studiet i 2018.', 'Jeg ble ferdig med studiene i 2018.'], 'A2-utdanning')
L.tde('Hun tok fagbrev som frisør.', 'Sie hat den Gesellenbrief als Friseurin gemacht.', 'A2-utdanning')
L.listen('Welchen Abschluss hat die Person?', 'Jeg har en bachelor i økonomi fra Polen.', ['Bachelor in Wirtschaft', 'Master in Wirtschaft', 'Gesellenbrief'], 'Bachelor in Wirtschaft')
L.listen('Wie lange dauert die Anerkennung?', 'Du søker hos HK-dir på nettet. Det tar noen måneder.', ['Ein paar Monate', 'Ein paar Tage', 'Ein Jahr'], 'Ein paar Monate')
L.dict('Etter videregående studerte jeg kjemi.', 'Nach der Oberstufe habe ich Chemie studiert.')
L.dict('Det beste faget mitt var historie.', 'Mein bestes Fach war Geschichte.')
L.open('Erzähle von deiner Schul- und Ausbildungszeit in 5–6 Sätzen: Schulen, Lieblingsfach, Ausbildung oder Studium, Pläne.',
       ['jeg gikk på', 'det beste faget mitt', 'jeg studerte', 'jeg ble ferdig med', 'jeg vil'],
       'Jeg gikk på skolen i München. Det beste faget mitt var biologi. Etter skolen tok jeg en utdanning som laborant. Jeg ble ferdig med utdanningen i 2016. Nå vil jeg få utdanningen godkjent i Norge.',
       ['Präteritum für die Vergangenheit.', 'gå på, studere + Fach.'])
L.speak('Jeg har en bachelor i økonomi, og jeg vil få den godkjent i Norge.', 'Ich habe einen Bachelor in Wirtschaft und möchte ihn in Norwegen anerkennen lassen.')
L.save()
