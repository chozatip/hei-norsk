import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 skulle ----------------
L = Lesson('B1-M03-L01', 'Vi skulle reise …: Pläne in der Vergangenheit',
           ['Vergangene Pläne mit «skulle» ausdrücken', 'Über Pläne sprechen, die nicht geklappt haben', '«skulle» als Präteritum von «skal» richtig deuten'], 'B1-M02-L03')
L.rule('B1-skulle', 'skulle: geplante Zukunft aus Sicht der Vergangenheit',
       ['skal (Plan jetzt) → skulle (Plan damals): I går sa hun: «Jeg skal reise.» → Hun skulle reise dagen etter.',
        'Oft: Plan, der nicht klappte: Vi skulle gå på tur, men det regnet. (Wir wollten wandern gehen, aber es regnete.)',
        'Deutsch oft «wollte / sollte / hatte vor»: Jeg skulle akkurat ringe deg! (Ich wollte dich gerade anrufen!)',
        'Frage nach Plänen in der Vergangenheit: Hva skulle du gjøre i helgen? (Was hattest du am Wochenende vor?)',
        'skulle ha + Partizip = hätte sollen / war geplant (nicht passiert): Toget skulle ha gått klokka åtte.'],
       formula='skulle + Infinitiv  (Plan aus Sicht der Vergangenheit)',
       ex=[('Vi skulle grille, men så begynte det å regne.', 'Wir wollten grillen, aber dann fing es an zu regnen.'), ('Jeg skulle akkurat til å ringe deg!', 'Ich wollte dich gerade anrufen!'), ('Møtet skulle ha startet for en halvtime siden.', 'Die Besprechung hätte vor einer halben Stunde anfangen sollen.')],
       mistakes=[('Vi ville reise i går, men flyet ble innstilt. (geplant)', 'Vi skulle reise i går, men flyet ble innstilt.', 'Fester Plan: skulle; «ville» betont den Wunsch.'), ('Hun skulle å komme.', 'Hun skulle komme.', 'Modalverb ohne «å».')])
L.verb('skulle', 'sollen, wollen (Plan; Präteritum von «skal»)', 'skal', 'skulle', 'har skullet', 'Vi skulle møtes klokka åtte.', 'Wir wollten uns um acht treffen.')
L.verb('utsette', 'verschieben', 'utsetter', 'utsatte', 'har utsatt', 'Turen ble utsatt til neste uke.', 'Die Tour wurde auf nächste Woche verschoben.')
L.verb('endre', 'ändern', 'endrer', 'endret', 'har endret', 'Vi måtte endre planene.', 'Wir mussten die Pläne ändern.')
L.noun('avreise', 'm', 'Abreise', 'avreisen', 'avreiser', 'avreisene', 'Avreisen skulle være klokka seks.', 'Die Abreise sollte um sechs sein.')
L.noun('bryllup', 'n', 'Hochzeit', 'bryllupet', 'bryllup', 'bryllupene', 'Bryllupet skulle være i juni.', 'Die Hochzeit sollte im Juni sein.')
L.word('egentlig', 'eigentlich', 'adverb', 'Egentlig skulle jeg jobbe i dag.', 'Eigentlich sollte ich heute arbeiten.')
L.word('likevel', 'trotzdem; doch', 'adverb', 'Det regnet, men vi gikk likevel.', 'Es regnete, aber wir gingen trotzdem.')
L.phrase('i stedet', 'stattdessen', 'Vi så film i stedet.', 'Wir haben stattdessen einen Film geschaut.')
L.examples([('Egentlig skulle vi på hytta i helgen, men bilen var på verksted.', 'Eigentlich wollten wir am Wochenende zur Hütte, aber das Auto war in der Werkstatt.'), ('Hva skulle du si?', 'Was wolltest du sagen?'),
            ('Bryllupet skulle være i juni, men det ble utsatt.', 'Die Hochzeit sollte im Juni sein, wurde aber verschoben.'), ('Vi skulle bare ta en kaffe, men vi ble sittende i tre timer.', 'Wir wollten nur einen Kaffee trinken, blieben aber drei Stunden sitzen.'), ('Toget skulle ha kommet klokka ti.', 'Der Zug hätte um zehn ankommen sollen.')])
L.dialog('Helgeplaner som sprakk', 'Zwei Kollegen am Montagmorgen.', ('Rune', 'Fatima'), [
    ('A', 'Hvordan var helgen? Du skulle jo til Bergen?', 'Wie war das Wochenende? Du wolltest doch nach Bergen?'),
    ('B', 'Ja, det var planen. Men toget ble innstilt på grunn av ras.', 'Ja, das war der Plan. Aber der Zug fiel wegen eines Erdrutschs aus.'),
    ('A', 'Å nei. Hva gjorde du i stedet?', 'Oh nein. Was hast du stattdessen gemacht?'),
    ('B', 'Vi skulle leie bil, men alle bilene var utleid. Så vi ble hjemme.', 'Wir wollten ein Auto mieten, aber alle Autos waren vermietet. Also sind wir zu Hause geblieben.'),
    ('A', 'Kjedelig. Skal dere prøve igjen?', 'Langweilig. Wollt ihr es nochmal versuchen?'),
    ('B', 'Ja, vi har utsatt turen til neste helg.', 'Ja, wir haben die Reise auf nächstes Wochenende verschoben.')])
L.cw('Vi ___ grille, men det begynte å regne.', 'Wir wollten grillen, aber es fing an zu regnen.', ['skulle', 'skal', 'skulle å'], 'skulle', 'B1-skulle')
L.cw('Hva ___ du si?', 'Was wolltest du sagen?', ['skulle', 'skal', 'ville ha'], 'skulle', 'B1-skulle')
L.cw('Toget skulle ___ kommet klokka ti.', 'Der Zug hätte um zehn ankommen sollen.', ['ha', 'har', 'hatt'], 'ha', 'B1-skulle')
L.cw('Turen ble ___ til neste uke.', 'Die Tour wurde auf nächste Woche verschoben.', ['utsatt', 'utsette', 'utsetter'], 'utsatt', 'B1-skulle')
L.cw('Vi så film i ___.', 'Wir haben stattdessen einen Film geschaut.', ['stedet', 'sted', 'steden'], 'stedet', 'B1-skulle')
L.cw('Det regnet, men vi gikk ___.', 'Es regnete, aber wir gingen trotzdem.', ['likevel', 'egentlig', 'i stedet'], 'likevel', 'B1-skulle')
L.fix('Vi skulle å reise i går.', 'Vi skulle reise i går.', 'extra', 'Nach «skulle» kein «å».', 'B1-skulle')
L.mq('I fredags sa Per: «Jeg skal male huset i helgen.»', ['Per skulle male huset i helgen.'], 'Was war Pers Plan? Antworte mit «skulle».', 'Plan in der Vergangenheit', 'B1-skulle')
L.mq('Planen var å spise ute, men restauranten var stengt.', ['Vi skulle spise ute, men restauranten var stengt.'], 'Formuliere mit «Vi skulle …».', 'Plan in der Vergangenheit', 'B1-skulle')
L.tno('Eigentlich sollte ich heute arbeiten.', ['Egentlig skulle jeg jobbe i dag.', 'Egentlig skulle jeg arbeide i dag.'], 'B1-skulle')
L.tno('Wir mussten die Pläne ändern.', ['Vi måtte endre planene.', 'Vi måtte endre planene våre.'], 'B1-skulle')
L.tno('Die Hochzeit sollte im Juni sein.', ['Bryllupet skulle være i juni.'], 'B1-skulle')
L.tde('Vi skulle bare ta en kaffe, men vi ble sittende i tre timer.', ['Wir wollten nur einen Kaffee trinken, blieben aber drei Stunden sitzen.', 'Wir wollten nur einen Kaffee trinken, aber wir saßen drei Stunden da.'], 'B1-skulle')
L.word_in('verschieben', 'utsette', None, 'B1-skulle')
L.word_in('stattdessen', 'i stedet', None, 'B1-skulle')
L.listen('Warum fiel der Zug aus?', 'Men toget ble innstilt på grunn av ras.', ['Wegen eines Erdrutschs', 'Wegen eines Streiks', 'Wegen Schnee'], 'Wegen eines Erdrutschs')
L.listen('Was haben sie mit der Reise gemacht?', 'Vi har utsatt turen til neste helg.', ['Auf nächstes Wochenende verschoben', 'Ganz abgesagt', 'Mit dem Auto gemacht'], 'Auf nächstes Wochenende verschoben')
L.dict('Egentlig skulle vi på hytta i helgen.', 'Eigentlich wollten wir am Wochenende zur Hütte.')
L.dict('Møtet skulle ha startet for en halvtime siden.', 'Die Besprechung hätte vor einer halben Stunde anfangen sollen.')
L.open('Erzähle von einem Plan, der nicht geklappt hat (Urlaub, Fest, Ausflug). Was wolltet ihr machen, was ist passiert, was habt ihr stattdessen gemacht? (5–7 Sätze)',
       ['vi skulle', 'egentlig', 'men så', 'i stedet', 'likevel'],
       'I fjor sommer skulle vi feire bursdagen til mamma på en restaurant i sentrum. Vi hadde bestilt bord for tolv personer. Men samme morgen ringte restauranten og sa at kjøkkenet var stengt på grunn av en vannlekkasje. Egentlig var vi skuffet, men vi lagde mat hjemme i stedet. Det ble likevel en veldig hyggelig kveld.',
       ['skulle für den ursprünglichen Plan.', 'Logische Abfolge.'])
L.speak('Egentlig skulle vi reise til Bergen, men toget ble innstilt.', 'Eigentlich wollten wir nach Bergen fahren, aber der Zug fiel aus.')
L.save()

# ---------------- L02 kom til å / skulle til å ----------------
L = Lesson('B1-M03-L02', 'Hun kom til å angre: kom til å, skulle til å',
           ['Aus der Vergangenheit in die Zukunft blicken: «kom til å»', '«skulle til å» (im Begriff sein) verwenden', 'Schicksal und Folgen erzählen'], 'B1-M03-L01')
L.rule('B1-kom-til-aa', 'kom til å / skulle til å',
       ['kommer til å (wird – Vorhersage) → kom til å (würde später …): Hun visste ikke at hun kom til å bli boende i Norge i tjue år.',
        'In Erzählungen = was später passierte: Det var første gang jeg møtte Ola. Han kom til å bli min beste venn.',
        'skal til å → skulle til å = im Begriff sein: Jeg skulle akkurat til å gå da du ringte. (Ich wollte gerade gehen, als du anriefst.)',
        'Unterschied: skulle (Plan) – kom til å (tatsächliche spätere Entwicklung, nicht geplant).'],
       table=(['Gegenwart', 'Vergangenheit', 'Bedeutung'], [['skal', 'skulle', 'Plan'], ['kommer til å', 'kom til å', 'Vorhersage / spätere Entwicklung'], ['skal til å', 'skulle til å', 'gerade im Begriff']]),
       ex=[('Den dagen visste jeg ikke at jeg kom til å bo her resten av livet.', 'An dem Tag wusste ich nicht, dass ich den Rest meines Lebens hier wohnen würde.'), ('Jeg skulle akkurat til å legge meg da det ringte på.', 'Ich wollte gerade ins Bett gehen, als es klingelte.'), ('Den avgjørelsen kom til å endre alt.', 'Diese Entscheidung sollte alles verändern.')],
       mistakes=[('Jeg visste ikke at jeg skal bli her.', 'Jeg visste ikke at jeg kom til å bli her.', 'Aus Sicht der Vergangenheit: kom til å.'), ('Jeg skulle til gå.', 'Jeg skulle til å gå.', 'skulle til å + Infinitiv.')])
L.verb('angre', 'bereuen', 'angrer', 'angret', 'har angret', 'Hun kom til å angre på det.', 'Sie sollte es bereuen.')
L.verb('endre', 'verändern', 'endrer', 'endret', 'har endret', 'Reisen endret livet hans.', 'Die Reise veränderte sein Leben.')
L.verb('bli boende', 'wohnen bleiben', 'blir boende', 'ble boende', 'har blitt boende', 'De ble boende i Tromsø.', 'Sie blieben in Tromsø wohnen.')
L.noun('avgjørelse', 'm', 'Entscheidung', 'avgjørelsen', 'avgjørelser', 'avgjørelsene', 'Det var en vanskelig avgjørelse.', 'Es war eine schwierige Entscheidung.')
L.noun('skjebne', 'm', 'Schicksal', 'skjebnen', 'skjebner', 'skjebnene', 'Var det skjebnen?', 'War es Schicksal?')
L.noun('tilfeldighet', 'm', 'Zufall', 'tilfeldigheten', 'tilfeldigheter', 'tilfeldighetene', 'Det var en ren tilfeldighet.', 'Es war reiner Zufall.')
L.adj('tilfeldig', 'zufällig', 'tilfeldig', 'tilfeldige', 'Vi møttes helt tilfeldig.', 'Wir haben uns ganz zufällig getroffen.')
L.phrase('skulle til å', 'gerade im Begriff sein', 'Vi skulle til å spise.', 'Wir wollten gerade essen.')
L.phrase('resten av livet', 'den Rest des Lebens', 'Det husker jeg resten av livet.', 'Daran erinnere ich mich mein Leben lang.')
L.examples([('Da hun tok jobben i Oslo, ante hun ikke at hun kom til å bli sjef.', 'Als sie den Job in Oslo annahm, ahnte sie nicht, dass sie Chefin werden würde.'), ('Vi møttes helt tilfeldig på et tog.', 'Wir trafen uns ganz zufällig in einem Zug.'),
            ('Jeg skulle akkurat til å si det samme!', 'Genau das wollte ich auch gerade sagen!'), ('Den sommeren kom til å bli den beste i livet mitt.', 'Dieser Sommer sollte der beste meines Lebens werden.'), ('Han trodde ikke at han kom til å savne snøen.', 'Er glaubte nicht, dass er den Schnee vermissen würde.')])
L.reading('Et tilfeldig møte', [('I 1995 satt Ingrid på et tog fra Oslo til Trondheim. Hun skulle besøke søsteren sin.', '1995 saß Ingrid in einem Zug von Oslo nach Trondheim. Sie wollte ihre Schwester besuchen.'),
                               ('Ved siden av henne satt en tysk student som skulle gå på ski i Oppdal.', 'Neben ihr saß ein deutscher Student, der in Oppdal Ski fahren wollte.'),
                               ('Hun skulle akkurat til å sovne da han spurte om veien. De begynte å snakke, og de snakket i fem timer.', 'Sie wollte gerade einschlafen, als er nach dem Weg fragte. Sie begannen zu reden und redeten fünf Stunden.'),
                               ('Ingen av dem visste da at de kom til å gifte seg to år senere.', 'Keiner von beiden wusste damals, dass sie zwei Jahre später heiraten würden.'),
                               ('Og studenten, Markus, kom til å bli boende i Norge resten av livet.', 'Und der Student, Markus, sollte für den Rest seines Lebens in Norwegen bleiben.')],
          [('Warum fuhr Ingrid nach Trondheim?', ['Sie wollte ihre Schwester besuchen.', 'Sie wollte Ski fahren.', 'Sie hatte dort eine Arbeit.'], 'Sie wollte ihre Schwester besuchen.'),
           ('Was wollte Ingrid gerade tun, als Markus fragte?', ['Einschlafen', 'Aussteigen', 'Lesen'], 'Einschlafen'),
           ('Was passierte zwei Jahre später?', ['Sie heirateten.', 'Markus zog zurück nach Deutschland.', 'Sie trafen sich wieder im Zug.'], 'Sie heirateten.')])
L.cw('Hun visste ikke at hun ___ til å bli her i tjue år.', 'Sie wusste nicht, dass sie zwanzig Jahre hier bleiben würde.', ['kom', 'kommer', 'skulle'], 'kom', 'B1-kom-til-aa')
L.cw('Jeg skulle akkurat ___ å gå da du ringte.', 'Ich wollte gerade gehen, als du anriefst.', ['til', 'for', 'på'], 'til', 'B1-kom-til-aa')
L.cw('Den avgjørelsen kom til å ___ alt.', 'Diese Entscheidung sollte alles verändern.', ['endre', 'endret', 'endrer'], 'endre', 'B1-kom-til-aa')
L.cw('Hun kom til å angre ___ det.', 'Sie sollte es bereuen.', ['på', 'av', 'for'], 'på', 'B1-kom-til-aa')
L.cw('Vi møttes helt ___.', 'Wir trafen uns ganz zufällig.', ['tilfeldig', 'tilfeldighet', 'skjebne'], 'tilfeldig', 'B1-kom-til-aa')
L.fix('Han trodde ikke at han kommer til å savne snøen.', 'Han trodde ikke at han kom til å savne snøen.', 'form', 'Nach «trodde» Rückverschiebung: kom til å.', 'B1-kom-til-aa')
L.fix('Jeg skulle til legge meg.', 'Jeg skulle til å legge meg.', 'missing', 'skulle til å + Infinitiv.', 'B1-kom-til-aa')
L.pick('Welcher Satz beschreibt eine spätere, ungeplante Entwicklung?', ['Han kom til å bli min beste venn.', 'Han skulle bli min beste venn.', 'Han skulle til å bli min beste venn.'], 'Han kom til å bli min beste venn.', prompt='Bedeutung', rule='B1-kom-til-aa')
L.mq('Hun sa: «Jeg kommer til å savne dere.»', ['Hun sa at hun kom til å savne oss.'], 'Gib es indirekt wieder (aus unserer Sicht).', 'Indirekte Rede', 'B1-kom-til-aa')
L.tno('Ich wollte dich gerade anrufen!', ['Jeg skulle akkurat til å ringe deg!', 'Jeg skulle akkurat ringe deg!'], 'B1-kom-til-aa')
L.tno('Es war reiner Zufall.', ['Det var en ren tilfeldighet.', 'Det var ren tilfeldighet.'], 'B1-kom-til-aa')
L.tno('Niemand wusste, dass sie heiraten würden.', ['Ingen visste at de kom til å gifte seg.'], 'B1-kom-til-aa')
L.tde('Den sommeren kom til å bli den beste i livet mitt.', ['Dieser Sommer sollte der beste meines Lebens werden.', 'Dieser Sommer wurde der beste meines Lebens.'], 'B1-kom-til-aa')
L.word_in('Entscheidung', 'avgjørelse', None, 'B1-kom-til-aa')
L.word_in('bereuen', 'angre', None, 'B1-kom-til-aa')
L.word_in('Schicksal', 'skjebne', None, 'B1-kom-til-aa')
L.listen('Was wollte der Student in Oppdal machen?', 'Ved siden av henne satt en tysk student som skulle gå på ski i Oppdal.', ['Ski fahren', 'Studieren', 'Seine Familie besuchen'], 'Ski fahren')
L.listen('Wie lange redeten sie?', 'De begynte å snakke, og de snakket i fem timer.', ['Fünf Stunden', 'Fünfzehn Minuten', 'Zwei Stunden'], 'Fünf Stunden')
L.dict('Jeg skulle akkurat til å legge meg da det ringte på.', 'Ich wollte gerade ins Bett gehen, als es klingelte.')
L.dict('Den avgjørelsen kom til å endre alt.', 'Diese Entscheidung sollte alles verändern.')
L.essay('Schreibe über einen Wendepunkt in deinem Leben (eine Begegnung, ein Umzug, eine Entscheidung). Was war damals geplant, und was ist daraus geworden? Benutze «skulle», «kom til å» und «visste ikke at».',
        ['jeg skulle', 'jeg visste ikke at', 'kom til å', 'skulle akkurat til å', 'tilfeldig'],
        'For seks år siden skulle jeg bare være i Norge i tre måneder som utvekslingsstudent. Jeg visste ikke at den reisen kom til å endre hele livet mitt. Den andre uka møtte jeg Silje helt tilfeldig i en bokhandel. Jeg skulle akkurat til å betale da hun spurte om jeg likte boka. Vi gikk på kafé, og hun kom til å bli kona mi. I dag har vi to barn og bor i Ålesund. Jeg har aldri angret.',
        ['skulle / kom til å korrekt unterschieden.', 'Erzählzeit Präteritum.'], minWords=70)
L.speak('Jeg visste ikke da at jeg kom til å bli boende i Norge.', 'Ich wusste damals nicht, dass ich in Norwegen bleiben würde.')
L.save()

# ---------------- L03 Prognosen, Versprechen, indirekt ----------------
L = Lesson('B1-M03-L03', 'Han lovet at han skulle komme',
           ['Versprechen und Ankündigungen indirekt wiedergeben', 'Zwischen «skulle» und «ville» in der indirekten Rede unterscheiden', 'Über erfüllte und gebrochene Versprechen sprechen'], 'B1-M03-L02')
L.rule('B1-fremtid-indirekte', 'Zukunft in der indirekten Rede',
       ['Direkte Rede mit «skal» → indirekt «skulle»: Han sa: «Jeg skal ringe.» → Han sa at han skulle ringe.',
        'Direkte Rede mit «vil» (Wille/Prognose) → «ville»: Hun sa: «Det vil bli vanskelig.» → Hun sa at det ville bli vanskelig.',
        '«kommer til å» → «kom til å»: De sa: «Vi kommer til å vinne.» → De sa at de kom til å vinne.',
        'lover / lovte at …: Han lovte at han skulle hjelpe oss. (Er versprach, dass er uns helfen würde.)',
        'Achtung bei Pronomen und Zeitangaben: «i morgen» → «dagen etter», «neste uke» → «uka etter».'],
       table=(['Direkt', 'Indirekt (nach sa/lovte)'], [['«Jeg skal komme.»', 'at han skulle komme'], ['«Det vil regne.»', 'at det ville regne'], ['«Vi kommer til å tape.»', 'at de kom til å tape'], ['i morgen', 'dagen etter']]),
       ex=[('Hun lovte at hun skulle betale tilbake pengene.', 'Sie versprach, das Geld zurückzuzahlen.'), ('Meteorologen sa at det ville bli storm.', 'Der Meteorologe sagte, es würde Sturm geben.'), ('Han sa at han skulle komme dagen etter.', 'Er sagte, er würde am nächsten Tag kommen.')],
       mistakes=[('Han lovte at han skal komme.', 'Han lovte at han skulle komme.', 'Nach Präteritum im Hauptsatz: skulle.'), ('Hun sa at hun skulle komme i morgen. (vor einer Woche gesagt)', 'Hun sa at hun skulle komme dagen etter.', 'Zeitangabe anpassen.')])
L.verb('love', 'versprechen', 'lover', 'lovte', 'har lovt', 'Du lovte å hjelpe meg!', 'Du hast versprochen, mir zu helfen!')
L.verb('holde', 'halten', 'holder', 'holdt', 'har holdt', 'Han holdt løftet sitt.', 'Er hielt sein Versprechen.')
L.verb('bryte', 'brechen', 'bryter', 'brøt', 'har brutt', 'Hun brøt løftet.', 'Sie brach das Versprechen.')
L.verb('kunngjøre', 'bekanntgeben', 'kunngjør', 'kunngjorde', 'har kunngjort', 'Regjeringen kunngjorde nye tiltak.', 'Die Regierung gab neue Maßnahmen bekannt.')
L.noun('løfte', 'n', 'Versprechen', 'løftet', 'løfter', 'løftene', 'Det er et løfte.', 'Das ist ein Versprechen.')
L.noun('prognose', 'm', 'Prognose', 'prognosen', 'prognoser', 'prognosene', 'Prognosen var feil.', 'Die Prognose war falsch.')
L.noun('valg', 'n', 'Wahl', 'valget', 'valg', 'valgene', 'Partiet lovte lavere skatt før valget.', 'Die Partei versprach vor der Wahl niedrigere Steuern.')
L.phrase('dagen etter', 'am nächsten Tag', 'Hun ringte dagen etter.', 'Sie rief am nächsten Tag an.')
L.phrase('uka etter', 'in der Woche darauf', 'Pakken kom uka etter.', 'Das Paket kam in der Woche darauf.')
L.examples([('Partiet lovte før valget at de skulle bygge flere sykehjem.', 'Die Partei versprach vor der Wahl, mehr Pflegeheime zu bauen.'), ('Ingen trodde at prisene ville stige så mye.', 'Niemand glaubte, dass die Preise so stark steigen würden.'),
            ('Du lovte at du skulle rydde rommet!', 'Du hast versprochen, dein Zimmer aufzuräumen!'), ('Han holdt ikke løftet sitt.', 'Er hielt sein Versprechen nicht.'), ('Legen sa at det ville ta noen uker.', 'Der Arzt sagte, es würde ein paar Wochen dauern.')])
L.dialog('Løfter', 'Eine Mutter und ihr Sohn im Teenageralter.', ('Mor', 'Jonas'), [
    ('A', 'Jonas, du lovte at du skulle rydde rommet ditt i går.', 'Jonas, du hast versprochen, gestern dein Zimmer aufzuräumen.'),
    ('B', 'Jeg vet. Men jeg sa også at jeg skulle gjøre leksene først.', 'Ich weiß. Aber ich habe auch gesagt, dass ich zuerst die Hausaufgaben machen würde.'),
    ('A', 'Og gjorde du det?', 'Und hast du das gemacht?'),
    ('B', 'Nesten. Læreren sa at prøven ville bli vanskelig, så jeg måtte øve.', 'Fast. Die Lehrerin sagte, die Prüfung würde schwierig werden, also musste ich üben.'),
    ('A', 'Greit. Men i dag holder du løftet ditt, ok?', 'Na gut. Aber heute hältst du dein Versprechen, okay?'),
    ('B', 'Jeg lover! Det skal være ryddig før middag.', 'Versprochen! Vor dem Abendessen ist es aufgeräumt.')])
L.cw('Han lovte at han ___ komme.', 'Er versprach zu kommen.', ['skulle', 'skal', 'kommer'], 'skulle', 'B1-fremtid-indirekte')
L.cw('Meteorologen sa at det ___ bli storm.', 'Der Meteorologe sagte, es würde Sturm geben.', ['ville', 'vil', 'blir'], 'ville', 'B1-fremtid-indirekte')
L.cw('De sa at de ___ til å vinne.', 'Sie sagten, sie würden gewinnen.', ['kom', 'kommer', 'skulle'], 'kom', 'B1-fremtid-indirekte')
L.cw('Hun ringte dagen ___.', 'Sie rief am nächsten Tag an.', ['etter', 'etterpå', 'neste'], 'etter', 'B1-fremtid-indirekte')
L.cw('Han holdt ikke ___ sitt.', 'Er hielt sein Versprechen nicht.', ['løftet', 'løfte', 'løfter'], 'løftet', 'B1-fremtid-indirekte')
L.fix('Hun sa at hun skal ringe meg.', 'Hun sa at hun skulle ringe meg.', 'form', 'Rückverschiebung: skal → skulle.', 'B1-fremtid-indirekte')
L.fix('Legen sa at det vil ta to uker.', 'Legen sa at det ville ta to uker.', 'form', 'Rückverschiebung: vil → ville.', 'B1-fremtid-indirekte')
L.mq('Per sa: «Jeg skal hjelpe deg i morgen.»', ['Per sa at han skulle hjelpe meg dagen etter.', 'Per sa at han skulle hjelpe meg neste dag.'], 'Gib es indirekt wieder (eine Woche später erzählt).', 'Indirekte Rede', 'B1-fremtid-indirekte')
L.mq('Statsministeren sa: «Prisene vil gå ned.»', ['Statsministeren sa at prisene ville gå ned.'], 'Gib es indirekt wieder.', 'Indirekte Rede', 'B1-fremtid-indirekte')
L.mq('Lærerne sa: «Vi kommer til å streike.»', ['Lærerne sa at de kom til å streike.'], 'Gib es indirekt wieder.', 'Indirekte Rede', 'B1-fremtid-indirekte')
L.tno('Du hast versprochen, mir zu helfen!', ['Du lovte å hjelpe meg!', 'Du lovte at du skulle hjelpe meg!'], 'B1-fremtid-indirekte')
L.tno('Niemand glaubte, dass es so teuer werden würde.', ['Ingen trodde at det ville bli så dyrt.'], 'B1-fremtid-indirekte')
L.tde('Partiet lovte før valget at de skulle bygge flere sykehjem.', ['Die Partei versprach vor der Wahl, mehr Pflegeheime zu bauen.', 'Die Partei versprach vor der Wahl, dass sie mehr Pflegeheime bauen würde.'], 'B1-fremtid-indirekte')
L.word_in('Versprechen', 'løfte', None, 'B1-fremtid-indirekte')
L.word_in('versprechen', 'love', None, 'B1-fremtid-indirekte')
L.word_in('Wahl', 'valg', None, 'B1-fremtid-indirekte')
L.listen('Was hatte die Lehrerin gesagt?', 'Læreren sa at prøven ville bli vanskelig.', ['Die Prüfung würde schwierig werden.', 'Es gäbe keine Prüfung.', 'Die Prüfung würde verschoben.'], 'Die Prüfung würde schwierig werden.')
L.listen('Was verspricht Jonas am Ende?', 'Jeg lover! Det skal være ryddig før middag.', ['Vor dem Abendessen aufzuräumen', 'Morgen aufzuräumen', 'Die Hausaufgaben zu machen'], 'Vor dem Abendessen aufzuräumen')
L.dict('Hun lovte at hun skulle betale tilbake pengene.', 'Sie versprach, das Geld zurückzuzahlen.')
L.dict('Ingen trodde at prisene ville stige så mye.', 'Niemand glaubte, dass die Preise so stark steigen würden.')
L.open('Denke an ein Versprechen oder eine Ankündigung (von einem Freund, einer Firma, einer Partei). Was wurde gesagt (indirekt!), und wurde es gehalten? 5–6 Sätze.',
       ['lovte at', 'skulle', 'sa at … ville', 'holdt løftet', 'brøt løftet'],
       'Da jeg kjøpte en ny vaskemaskin, lovte butikken at den skulle bli levert dagen etter. Selgeren sa også at det ville være gratis installasjon. Men maskinen kom ikke før uka etter, og montøren sa at installasjonen ville koste 800 kroner. Butikken holdt altså ikke løftet sitt. Jeg klagde, og til slutt fikk jeg pengene tilbake.',
       ['Rückverschiebung korrekt.', 'Zeitangaben angepasst.'])
L.speak('Han lovte at han skulle komme dagen etter, men han kom aldri.', 'Er versprach, am nächsten Tag zu kommen, aber er kam nie.')
L.save()
