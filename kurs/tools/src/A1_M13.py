import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

COMMON_RULE = ('A1-modal', 'Modalverb + Infinitiv ohne «å»',
               ['Nach Modalverben (kan, vil, skal, må, bør) steht der Infinitiv OHNE «å»: Jeg kan svømme.',
                'Modalverben haben im Präsens für alle Personen dieselbe Form: jeg kan, du kan, hun kan, vi kan.',
                '«ikke» steht nach dem Modalverb: Jeg kan ikke komme.'])

# ---------------- L01 kan ----------------
L = Lesson('A1-M13-L01', 'Können: kan',
           ['Fähigkeiten und Möglichkeiten mit «kan» ausdrücken', 'Höflich fragen: Kan du …?', 'Die Satzstellung mit Modalverb beherrschen'], 'A1-M12-L04')
L.rule(*COMMON_RULE, formula='Subjekt + kan + (ikke) + Infinitiv',
       ex=[('Jeg kan svømme.', 'Ich kann schwimmen.'), ('Hun kan ikke komme i dag.', 'Sie kann heute nicht kommen.'), ('Kan du hjelpe meg?', 'Kannst du mir helfen?')],
       mistakes=[('Jeg kan å svømme.', 'Jeg kan svømme.', 'Nach Modalverb kein «å».'), ('Jeg kan svømmer.', 'Jeg kan svømme.', 'Nach Modalverb: Infinitiv.')])
L.rule('A1-kan', 'Die Bedeutungen von «kan»',
       ['Fähigkeit: Jeg kan spille gitar. – Möglichkeit/Erlaubnis: Du kan parkere her. – Bitte: Kan du lukke døra?',
        'Sprachen kann man auch ohne Verb «können»: Jeg kan norsk. (Ich kann Norwegisch.)',
        'Vergangenheit: kunne. Jeg kunne ikke komme. (Ich konnte nicht kommen.)'],
       ex=[('Jeg kan litt norsk.', 'Ich kann ein bisschen Norwegisch.'), ('Kan jeg sitte her?', 'Kann ich hier sitzen?')])
L.verb('kunne', 'können', 'kan', 'kunne', 'har kunnet', 'Kan du svømme?', 'Kannst du schwimmen?')
L.verb('svømme', 'schwimmen', 'svømmer', 'svømte', 'har svømt', 'Barna svømmer i sjøen.', 'Die Kinder schwimmen im Meer.')
L.verb('spille', 'spielen (Instrument, Spiel)', 'spiller', 'spilte', 'har spilt', 'Han spiller gitar.', 'Er spielt Gitarre.')
L.verb('parkere', 'parken', 'parkerer', 'parkerte', 'har parkert', 'Kan jeg parkere her?', 'Kann ich hier parken?')
L.verb('lukke', 'schließen, zumachen', 'lukker', 'lukket', 'har lukket', 'Kan du lukke vinduet?', 'Kannst du das Fenster schließen?')
L.verb('stå på ski', 'Ski fahren', 'står på ski', 'sto på ski', 'har stått på ski', 'Kan du stå på ski?', 'Kannst du Ski fahren?')
L.verb('lage mat', 'kochen', 'lager mat', 'laget mat', 'har laget mat', 'Han kan lage god mat.', 'Er kann gut kochen.')
L.noun('gitar', 'en', 'Gitarre', 'gitaren', 'gitarer', 'gitarene', 'Gitaren er ny.', 'Die Gitarre ist neu.')
L.examples([('Kan du svømme? – Ja, litt.', 'Kannst du schwimmen? – Ja, ein bisschen.'), ('Jeg kan ikke stå på ski.', 'Ich kann nicht Ski fahren.'),
            ('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?'), ('Du kan parkere bak huset.', 'Du kannst hinter dem Haus parken.'),
            ('Jeg kan tysk, engelsk og litt norsk.', 'Ich kann Deutsch, Englisch und ein bisschen Norwegisch.')])
L.dialog('Hva kan du?', 'Ein Gespräch beim Sportverein.', ('Trener', 'Mats'), [
    ('A', 'Kan du svømme, Mats?', 'Kannst du schwimmen, Mats?'),
    ('B', 'Ja, men ikke så fort.', 'Ja, aber nicht so schnell.'),
    ('A', 'Kan du stå på ski?', 'Kannst du Ski fahren?'),
    ('B', 'Nei, det kan jeg ikke. Jeg kommer fra Tyskland, fra Hamburg.', 'Nein, das kann ich nicht. Ich komme aus Deutschland, aus Hamburg.'),
    ('A', 'Ingen problem. Du kan lære det her!', 'Kein Problem. Du kannst es hier lernen!')])
L.cw('Jeg kan ___ gitar.', 'Ich kann Gitarre spielen.', ['spille', 'spiller', 'å spille'], 'spille', 'A1-modal')
L.cw('Hun kan ___ komme i dag.', 'Sie kann heute nicht kommen.', ['ikke', 'ingen', 'nei'], 'ikke', 'A1-modal')
L.pick('Kannst du mir helfen?', ['Kan du hjelpe meg?', 'Kan du å hjelpe meg?', 'Du kan hjelpe meg?'], 'Kan du hjelpe meg?', rule='A1-modal')
L.tno('Ich kann schwimmen.', 'Jeg kan svømme.', 'A1-modal', [('kan å svømme', 'grammar', 'Nach Modalverb ohne «å».'), ('kan svømmer', 'form', 'Infinitiv: svømme.')])
L.tno('Kann ich hier sitzen?', 'Kan jeg sitte her?', 'A1-kan')
L.tno('Er kann nicht Ski fahren.', 'Han kan ikke stå på ski.', 'A1-modal', [('han ikke kan', 'order', '«ikke» nach dem Modalverb.')])
L.tno('Kannst du das Fenster schließen?', 'Kan du lukke vinduet?', 'A1-kan')
L.fix('Jeg kan å lage mat.', 'Jeg kan lage mat.', 'grammar', 'Nach Modalverb kein «å».', 'A1-modal')
L.fix('Kan du snakker langsommere?', ['Kan du snakke langsommere?', 'Kan du snakke saktere?'], 'form', 'Nach Modalverb: Infinitiv.', 'A1-modal')
L.build('Ich kann ein bisschen Norwegisch.', 'Jeg kan litt norsk.', ['å', 'snakker'], 'A1-kan')
L.listen('Was kann Mats nicht?', 'Nei, det kan jeg ikke.', ['Ski fahren', 'Schwimmen', 'Laufen'], 'Ski fahren')
L.dict('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.dict('Jeg kan ikke stå på ski.', 'Ich kann nicht Ski fahren.')
L.open('Was kannst du gut, was kannst du nicht? (5 Sätze mit «kan»)',
       ['Jeg kan …', 'Jeg kan ikke …', 'svømme', 'lage mat', 'spille', 'stå på ski', 'snakke'],
       ['Jeg kan svømme godt.', 'Jeg kan lage god pizza.', 'Jeg kan ikke spille piano.', 'Jeg kan tysk og engelsk.', 'Jeg kan ikke stå på ski ennå.'],
       ['Kein «å» nach kan.', '«ikke» nach kan.', 'Infinitiv nach kan.'])
L.speak('Kan du snakke litt saktere?', 'Kannst du etwas langsamer sprechen?')
L.save()

# ---------------- L02 vil ----------------
L = Lesson('A1-M13-L02', 'Wollen: vil, vil gjerne',
           ['Wünsche mit «vil» und «vil gjerne» ausdrücken', '«vil ha» (haben wollen) benutzen', 'Vorschläge mit «Vil du …?» machen'], 'A1-M13-L01')
L.rule('A1-vil', 'vil – vil gjerne – vil ha',
       ['«vil» = wollen: Jeg vil lære norsk.',
        '«vil gjerne» = möchte (höflich): Jeg vil gjerne bestille et bord.',
        'Etwas haben wollen: «vil ha» + Substantiv: Jeg vil ha en kaffe. (Im Deutschen ohne Verb: Ich will einen Kaffee.)',
        'Einladung: Vil du bli med? (Willst du mitkommen?) Vil du ha mer? (Möchtest du mehr?)',
        'Achtung: «vil» ist NICHT Futur wie im Englischen «will». Zukunft drückt man mit «skal» oder «kommer til å» aus.'],
       ex=[('Jeg vil bli lege.', 'Ich will Arzt werden.'), ('Vil du ha en kopp te?', 'Möchtest du eine Tasse Tee?'), ('Vi vil gjerne bo i Norge.', 'Wir möchten gern in Norwegen wohnen.')],
       mistakes=[('Jeg vil en kaffe.', 'Jeg vil ha en kaffe.', 'Mit Substantiv: vil ha.'), ('Jeg vil å reise.', 'Jeg vil reise.', 'Kein «å» nach vil.')])
L.verb('ville', 'wollen', 'vil', 'ville', 'har villet', 'Hva vil du gjøre?', 'Was willst du machen?')
L.verb('bli med', 'mitkommen, mitmachen', 'blir med', 'ble med', 'har blitt med', 'Vil du bli med på kino?', 'Willst du mit ins Kino kommen?')
L.verb('bli', 'werden; bleiben', 'blir', 'ble', 'har blitt', 'Jeg vil bli lærer.', 'Ich will Lehrer werden.')
L.verb('besøke', 'besuchen', 'besøker', 'besøkte', 'har besøkt', 'Jeg vil besøke Nord-Norge.', 'Ich will Nordnorwegen besuchen.')
L.verb('se', 'sehen', 'ser', 'så', 'har sett', 'Jeg vil gjerne se nordlyset.', 'Ich möchte gern das Nordlicht sehen.')
L.mass('nordlys', 'et', 'Nordlicht', 'Nordlyset er fantastisk.', 'Das Nordlicht ist fantastisch.')
L.noun('tur', 'en', 'Ausflug, Tour, Spaziergang', 'turen', 'turer', 'turene', 'Vil du gå en tur?', 'Willst du einen Spaziergang machen?')
L.examples([('Jeg vil lære norsk.', 'Ich will Norwegisch lernen.'), ('Jeg vil gjerne se nordlyset.', 'Ich möchte gern das Nordlicht sehen.'),
            ('Vil du bli med på tur?', 'Willst du mit auf den Ausflug kommen?'), ('Barna vil ha is.', 'Die Kinder wollen Eis.'),
            ('Hun vil ikke stå opp.', 'Sie will nicht aufstehen.')])
L.dialog('Planer for helga', 'Zwei Freunde planen das Wochenende.', ('Even', 'Paula'), [
    ('A', 'Hva vil du gjøre i helga?', 'Was willst du am Wochenende machen?'),
    ('B', 'Jeg vil gjerne gå en tur i skogen.', 'Ich möchte gern im Wald spazieren gehen.'),
    ('A', 'Fint! Vil du at jeg blir med?', 'Schön! Willst du, dass ich mitkomme?'),
    ('B', 'Ja, gjerne! Og etterpå vil jeg ha vafler.', 'Ja, gern! Und danach will ich Waffeln.'),
    ('A', 'Haha, det vil jeg også!', 'Haha, die will ich auch!')])
L.cw('Jeg vil ___ en kaffe.', 'Ich will einen Kaffee.', ['ha', 'gjerne', 'få'], 'ha', 'A1-vil')
L.cw('Jeg vil ___ bestille et bord.', 'Ich möchte einen Tisch reservieren.', ['gjerne', 'ha', 'å'], 'gjerne', 'A1-vil')
L.cw('Vil du ___ med på kino?', 'Willst du mit ins Kino kommen?', ['bli', 'blir', 'å bli'], 'bli', 'A1-vil')
L.tno('Ich will Norwegisch lernen.', 'Jeg vil lære norsk.', 'A1-vil', [('vil å lære', 'grammar', 'Kein «å» nach vil.')])
L.tno('Möchtest du eine Tasse Tee?', ['Vil du ha en kopp te?', 'Vil du ha en te?'], 'A1-vil', [('vil du en', 'grammar', 'Mit Substantiv: vil ha.')])
L.tno('Ich möchte gern das Nordlicht sehen.', 'Jeg vil gjerne se nordlyset.', 'A1-vil')
L.tno('Die Kinder wollen nicht schlafen.', 'Barna vil ikke sove.', 'A1-vil')
L.fix('Jeg vil en is.', 'Jeg vil ha en is.', 'grammar', 'Mit Substantiv: vil ha.', 'A1-vil')
L.fix('Hun vil å bli lege.', 'Hun vil bli lege.', 'grammar', 'Kein «å» nach vil.', 'A1-vil')
L.cont('Vil du bli med på kino i kveld?', 'Willst du heute Abend mit ins Kino?', ['Ja, gjerne!', 'Ja, jeg vil kino.', 'Nei, jeg vil ha.'], 'Ja, gjerne!', rule='A1-vil')
L.listen('Was möchte Paula am Wochenende machen?', 'Jeg vil gjerne gå en tur i skogen.', ['Im Wald spazieren gehen', 'Ins Kino gehen', 'Waffeln backen'], 'Im Wald spazieren gehen')
L.dict('Jeg vil gjerne se nordlyset.', 'Ich möchte gern das Nordlicht sehen.')
L.open('Was willst du in Norwegen machen oder sehen? (4–5 Sätze mit vil / vil gjerne / vil ha)',
       ['Jeg vil …', 'Jeg vil gjerne …', 'Jeg vil ha …', 'besøke', 'se', 'lære', 'bo'],
       ['Jeg vil gjerne besøke Lofoten.', 'Jeg vil se nordlyset.', 'Jeg vil lære å stå på ski.', 'Jeg vil smake brunost.', 'Kanskje vil jeg bo i Norge en dag.'],
       ['Kein «å» nach vil.', 'vil ha + Substantiv.', 'V2 nach «Kanskje».'])
L.speak('Vil du bli med på tur?', 'Willst du mit auf den Ausflug kommen?')
L.save()

# ---------------- L03 skal ----------------
L = Lesson('A1-M13-L03', 'Pläne: skal',
           ['Pläne und Absichten mit «skal» ausdrücken', 'Vorschläge mit «Skal vi …?» machen', 'Nach Plänen fragen'], 'A1-M13-L02')
L.rule('A1-skal', 'skal = Plan, Vorhaben',
       ['«skal» drückt aus, was geplant oder verabredet ist: Jeg skal reise til Bergen i morgen. (Ich fahre morgen nach Bergen.)',
        'Vorschlag: Skal vi gå på kino? (Wollen wir ins Kino gehen?)',
        'Ohne Verb bei Bewegung: Jeg skal til Oslo. Hvor skal du? (Wohin gehst du?)',
        'Frage nach Plänen: Hva skal du gjøre i helga?'],
       ex=[('Vi skal flytte i mai.', 'Wir ziehen im Mai um.'), ('Skal vi spise sammen?', 'Wollen wir zusammen essen?'), ('Jeg skal til tannlegen.', 'Ich gehe zum Zahnarzt.')],
       mistakes=[('Jeg skal å reise.', 'Jeg skal reise.', 'Kein «å».'), ('Jeg vil reise i morgen (als fester Plan).', 'Jeg skal reise i morgen.', 'Feste Pläne: skal.')])
L.verb('skulle', 'sollen; vorhaben', 'skal', 'skulle', 'har skullet', 'Hva skal du gjøre?', 'Was hast du vor?')
L.verb('flytte', 'umziehen', 'flytter', 'flyttet', 'har flyttet', 'Vi skal flytte i juni.', 'Wir ziehen im Juni um.')
L.verb('feire', 'feiern', 'feirer', 'feiret', 'har feiret', 'Vi skal feire bursdagen.', 'Wir feiern den Geburtstag.')
L.verb('invitere', 'einladen', 'inviterer', 'inviterte', 'har invitert', 'Jeg skal invitere venner.', 'Ich lade Freunde ein.')
L.noun('tannlege', 'en', 'Zahnarzt', 'tannlegen', 'tannleger', 'tannlegene', 'Jeg skal til tannlegen i dag.', 'Ich gehe heute zum Zahnarzt.')
L.noun('plan', 'en', 'Plan', 'planen', 'planer', 'planene', 'Har du planer for helga?', 'Hast du Pläne fürs Wochenende?')
L.noun('fest', 'en', 'Feier, Party', 'festen', 'fester', 'festene', 'Festen er på lørdag.', 'Die Party ist am Samstag.')
L.examples([('Hva skal du gjøre i helga?', 'Was machst du am Wochenende?'), ('Jeg skal besøke foreldrene mine.', 'Ich besuche meine Eltern.'),
            ('Skal vi møtes klokka sju?', 'Wollen wir uns um sieben treffen?'), ('Hvor skal du? – Jeg skal på jobb.', 'Wohin gehst du? – Ich gehe zur Arbeit.'),
            ('Vi skal ikke reise i sommer.', 'Wir verreisen diesen Sommer nicht.')])
L.dialog('Bursdagsfest', 'Zwei Kolleginnen sprechen über eine Feier.', ('Tone', 'Rita'), [
    ('A', 'Har du planer for lørdag?', 'Hast du Pläne für Samstag?'),
    ('B', 'Ja, jeg skal feire bursdagen min. Vil du komme?', 'Ja, ich feiere meinen Geburtstag. Willst du kommen?'),
    ('A', 'Gjerne! Hvor skal dere være?', 'Gern! Wo seid ihr?'),
    ('B', 'Hjemme hos meg. Vi skal grille hvis det er fint vær.', 'Bei mir zu Hause. Wir grillen, wenn das Wetter schön ist.'),
    ('A', 'Skal jeg ta med noe?', 'Soll ich etwas mitbringen?'),
    ('B', 'En salat hadde vært fint!', 'Ein Salat wäre schön!')])
L.cw('Hva ___ du gjøre i helga?', 'Was machst du am Wochenende?', ['skal', 'kan', 'må'], 'skal', 'A1-skal')
L.cw('___ vi gå på kino?', 'Wollen wir ins Kino gehen?', ['Skal', 'Vil', 'Må'], 'Skal', 'A1-skal')
L.cw('Jeg skal ___ tannlegen.', 'Ich gehe zum Zahnarzt.', ['til', 'på', 'i'], 'til', 'A1-skal')
L.tno('Wir ziehen im Mai um.', 'Vi skal flytte i mai.', 'A1-skal')
L.tno('Wollen wir zusammen essen?', 'Skal vi spise sammen?', 'A1-skal')
L.tno('Was hast du am Wochenende vor?', 'Hva skal du gjøre i helga?', 'A1-skal')
L.tno('Wohin gehst du?', ['Hvor skal du?', 'Hvor skal du hen?'], 'A1-skal')
L.fix('Jeg skal å besøke mormor.', 'Jeg skal besøke mormor.', 'grammar', 'Kein «å».', 'A1-skal')
L.fix('I morgen jeg skal reise.', 'I morgen skal jeg reise.', 'order', 'V2: I morgen skal jeg …', 'A1-skal')
L.listen('Was macht Rita am Samstag?', 'Ja, jeg skal feire bursdagen min.', ['Sie feiert ihren Geburtstag.', 'Sie zieht um.', 'Sie arbeitet.'], 'Sie feiert ihren Geburtstag.')
L.listen('Was soll Tone mitbringen?', 'En salat hadde vært fint!', ['Einen Salat', 'Getränke', 'Kuchen'], 'Einen Salat')
L.dict('Hva skal du gjøre i helga?', 'Was machst du am Wochenende?')
L.message('Schreibe einem Freund, was du nächste Woche vorhast (5 Sätze mit «skal») und schlage ein Treffen vor.',
          ['Jeg skal …', 'Skal vi …?', 'på mandag', 'i helga', 'besøke', 'jobbe', 'reise'],
          'Hei Jonas! Neste uke blir travel. På mandag skal jeg til tannlegen. På onsdag skal jeg jobbe sent. På fredag skal jeg reise til Bergen. Men på søndag er jeg hjemme. Skal vi ta en kaffe da?',
          ['Kein «å» nach skal.', 'V2 nach Zeitangabe.', 'Vorschlag mit «Skal vi …?».'], minWords=25)
L.speak('Skal vi møtes klokka sju?', 'Wollen wir uns um sieben treffen?')
L.save()

# ---------------- L04 må und bør ----------------
L = Lesson('A1-M13-L04', 'Müssen und sollten: må, bør',
           ['Notwendigkeit mit «må» ausdrücken', 'Ratschläge mit «bør» geben', '«må ikke» und «trenger ikke» unterscheiden'], 'A1-M13-L03')
L.rule('A1-maa', 'må, må ikke, trenger ikke',
       ['«må» = müssen: Jeg må gå nå. (Ich muss jetzt gehen.)',
        'ACHTUNG: «må ikke» = darf nicht! Du må ikke røyke her. (Du darfst hier nicht rauchen.)',
        '«nicht müssen» = trenger ikke (å): Du trenger ikke å komme. (Du musst nicht kommen.)',
        'Vergangenheit: måtte. Jeg måtte jobbe i går.'],
       table=(['Norwegisch', 'Deutsch'], [['Jeg må jobbe.', 'Ich muss arbeiten.'], ['Du må ikke parkere her.', 'Du darfst hier nicht parken.'], ['Du trenger ikke å betale.', 'Du musst nicht bezahlen.']]),
       ex=[('Jeg må handle etter jobb.', 'Ich muss nach der Arbeit einkaufen.'), ('Du må ikke glemme nøkkelen!', 'Du darfst den Schlüssel nicht vergessen!')],
       mistakes=[('Du må ikke komme. (= musst nicht)', 'Du trenger ikke å komme.', '«må ikke» heißt «darf nicht».')])
L.rule('A1-boer', 'bør = sollte',
       ['«bør» gibt Ratschläge: Du bør gå til legen. (Du solltest zum Arzt gehen.)',
        'Verneint: Du bør ikke spise så mye sukker. (Du solltest nicht so viel Zucker essen.)',
        'Ebenfalls ohne «å»: Vi bør dra nå.'],
       ex=[('Du bør sove mer.', 'Du solltest mehr schlafen.'), ('Man bør ikke kjøre for fort.', 'Man sollte nicht zu schnell fahren.')])
L.verb('måtte', 'müssen', 'må', 'måtte', 'har måttet', 'Jeg må gå nå.', 'Ich muss jetzt gehen.')
L.verb('burde', 'sollen (Rat)', 'bør', 'burde', 'har burdet', 'Du bør hvile.', 'Du solltest dich ausruhen.')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Ikke glem billetten!', 'Vergiss die Fahrkarte nicht!')
L.verb('hvile', 'sich ausruhen', 'hviler', 'hvilte', 'har hvilt', 'Du må hvile nå.', 'Du musst dich jetzt ausruhen.')
L.verb('røyke', 'rauchen', 'røyker', 'røykte', 'har røykt', 'Du må ikke røyke her.', 'Du darfst hier nicht rauchen.')
L.noun('lege', 'en', 'Arzt, Ärztin', 'legen', 'leger', 'legene', 'Du bør gå til legen.', 'Du solltest zum Arzt gehen.')
L.mass('sukker', 'et', 'Zucker', 'Jeg tar kaffen uten sukker.', 'Ich trinke den Kaffee ohne Zucker.')
L.adj('syk', 'krank', 'sykt', 'syke', 'Jeg er syk i dag.', 'Ich bin heute krank.')
L.examples([('Jeg må gå nå, bussen går snart.', 'Ich muss jetzt gehen, der Bus fährt gleich.'), ('Du må ikke parkere her.', 'Du darfst hier nicht parken.'),
            ('Du trenger ikke å ta med noe.', 'Du musst nichts mitbringen.'), ('Du er syk. Du bør bli hjemme.', 'Du bist krank. Du solltest zu Hause bleiben.'),
            ('Vi bør ikke kjøre for fort.', 'Wir sollten nicht zu schnell fahren.')])
L.dialog('Hos legen', 'Beim Hausarzt.', ('Lege', 'Pasient'), [
    ('A', 'Hva er problemet?', 'Was ist das Problem?'),
    ('B', 'Jeg har vondt i halsen og er veldig sliten.', 'Ich habe Halsschmerzen und bin sehr müde.'),
    ('A', 'Du har feber. Du må være hjemme i tre dager.', 'Du hast Fieber. Du musst drei Tage zu Hause bleiben.'),
    ('B', 'Må jeg ta medisin?', 'Muss ich Medikamente nehmen?'),
    ('A', 'Nei, du trenger ikke det. Men du bør drikke mye vann og sove mye.', 'Nein, das musst du nicht. Aber du solltest viel Wasser trinken und viel schlafen.'),
    ('B', 'Takk, doktor.', 'Danke, Herr Doktor.')])
L.cw('Du ___ ikke røyke her.', 'Du darfst hier nicht rauchen.', ['må', 'trenger', 'bør'], 'må', 'A1-maa')
L.cw('Du ___ ikke å komme i morgen.', 'Du musst morgen nicht kommen.', ['trenger', 'må', 'kan'], 'trenger', 'A1-maa')
L.cw('Du er syk. Du ___ gå til legen.', 'Du bist krank. Du solltest zum Arzt gehen.', ['bør', 'vil', 'kan'], 'bør', 'A1-boer')
L.cw('Jeg ___ gå nå, bussen kommer.', 'Ich muss jetzt gehen, der Bus kommt.', ['må', 'bør', 'skal'], 'må', 'A1-maa')
L.pick('Du musst nicht bezahlen.', ['Du trenger ikke å betale.', 'Du må ikke betale.', 'Du bør ikke betale.'], 'Du trenger ikke å betale.', rule='A1-maa', expl='«må ikke» bedeutet «darf nicht».')
L.tno('Ich muss arbeiten.', 'Jeg må jobbe.', 'A1-maa')
L.tno('Du darfst den Schlüssel nicht vergessen!', 'Du må ikke glemme nøkkelen!', 'A1-maa')
L.tno('Du solltest mehr schlafen.', 'Du bør sove mer.', 'A1-boer')
L.tno('Du musst nichts mitbringen.', ['Du trenger ikke å ta med noe.', 'Du trenger ikke ta med noe.'], 'A1-maa', [('må ikke ta med', 'meaning', '«må ikke» = darf nicht. Hier: trenger ikke.')])
L.fix('Du må ikke komme, det er frivillig.', ['Du trenger ikke å komme, det er frivillig.', 'Du trenger ikke komme, det er frivillig.'], 'meaning', '«nicht müssen» = trenger ikke.', 'A1-maa')
L.listen('Wie lange muss der Patient zu Hause bleiben?', 'Du har feber. Du må være hjemme i tre dager.', ['Drei Tage', 'Eine Woche', 'Zwei Tage'], 'Drei Tage')
L.listen('Muss der Patient Medikamente nehmen?', 'Nei, du trenger ikke det.', ['Nein', 'Ja', 'Nur abends'], 'Nein')
L.dict('Du må ikke parkere her.', 'Du darfst hier nicht parken.')
L.dict('Du bør drikke mye vann.', 'Du solltest viel Wasser trinken.')
L.open('Eine Freundin zieht nach Norwegen. Gib ihr 5 Tipps mit «må», «må ikke», «bør» und «trenger ikke».',
       ['Du må …', 'Du må ikke …', 'Du bør …', 'Du trenger ikke …'],
       ['Du må kjøpe gode vinterklær.', 'Du bør lære litt norsk.', 'Du må ikke glemme refleks om vinteren.', 'Du trenger ikke kontanter, alle betaler med kort.', 'Du bør prøve brunost!'],
       ['må ikke = darf nicht, trenger ikke = muss nicht.', 'Kein «å» nach må/bør.', 'Nach «trenger ikke» mit oder ohne «å».'])
L.speak('Du bør drikke mye vann og sove mye.', 'Du solltest viel Wasser trinken und viel schlafen.')
L.save()

# ---------------- L05 Infinitiv mit und ohne å ----------------
L = Lesson('A1-M13-L05', 'Infinitiv mit und ohne «å»',
           ['Wissen, wann «å» vor dem Infinitiv steht', 'Häufige Verben mit «å» + Infinitiv benutzen', 'Modalverben wiederholen'], 'A1-M13-L04')
L.rule('A1-aa-infinitiv', 'Wann steht «å»?',
       ['OHNE «å»: nach Modalverben (kan, vil, skal, må, bør) und nach «la» (lassen): Jeg kan komme. La meg hjelpe!',
        'MIT «å»: nach den meisten anderen Verben: Jeg liker å lese. Hun begynner å jobbe. Vi prøver å forstå. Jeg har lyst til å reise.',
        'MIT «å»: nach Adjektiven und Ausdrücken: Det er gøy å lære norsk. Det er lett å finne.',
        'MIT «å»: nach Präpositionen: Jeg gleder meg til å se deg. Takk for å komme.',
        'Das «å» klingt wie das Wort «og» [å] – aber nicht verwechseln!'],
       table=(['ohne å', 'mit å'], [['Jeg kan svømme.', 'Jeg liker å svømme.'], ['Vi vil reise.', 'Vi har lyst til å reise.'], ['Du må lese.', 'Det er viktig å lese.'], ['La meg prøve!', 'Jeg prøver å forstå.']]),
       ex=[('Jeg liker å lage mat.', 'Ich koche gern.'), ('Det er gøy å lære norsk.', 'Es macht Spaß, Norwegisch zu lernen.'), ('Hun har lyst til å danse.', 'Sie hat Lust zu tanzen.')],
       mistakes=[('Jeg liker lese.', 'Jeg liker å lese.', 'Nach «like»: å.'), ('Jeg kan å lese.', 'Jeg kan lese.', 'Nach Modalverb: ohne å.'), ('Jeg liker og lese.', 'Jeg liker å lese.', '«å», nicht «og».')])
L.verb('prøve', 'versuchen, probieren', 'prøver', 'prøvde', 'har prøvd', 'Jeg prøver å forstå.', 'Ich versuche zu verstehen.')
L.verb('slutte', 'aufhören', 'slutter', 'sluttet', 'har sluttet', 'Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.')
L.verb('lære', 'lernen; beibringen', 'lærer', 'lærte', 'har lært', 'Jeg lærer å kjøre bil.', 'Ich lerne Auto fahren.')
L.verb('la', 'lassen', 'lar', 'lot', 'har latt', 'La meg hjelpe deg!', 'Lass mich dir helfen!')
L.verb('danse', 'tanzen', 'danser', 'danset', 'har danset', 'Vi liker å danse.', 'Wir tanzen gern.')
L.verb('lese', 'lesen', 'leser', 'leste', 'har lest', 'Jeg liker å lese.', 'Ich lese gern.')
L.phrase('ha lyst til å', 'Lust haben zu', 'Har du lyst til å gå på kino?', 'Hast du Lust, ins Kino zu gehen?')
L.adj('viktig', 'wichtig', 'viktig', 'viktige', 'Det er viktig å sove nok.', 'Es ist wichtig, genug zu schlafen.')
L.examples([('Jeg liker å lese om kvelden.', 'Ich lese abends gern.'), ('Har du lyst til å gå en tur?', 'Hast du Lust, spazieren zu gehen?'),
            ('Det er viktig å øve hver dag.', 'Es ist wichtig, jeden Tag zu üben.'), ('Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.'),
            ('Jeg kan ikke komme, men jeg prøver å komme i morgen.', 'Ich kann nicht kommen, aber ich versuche, morgen zu kommen.')])
L.dialog('Hobbyer', 'Zwei neue Kursteilnehmer lernen sich kennen.', ('Sara', 'Felix'), [
    ('A', 'Hva liker du å gjøre på fritiden?', 'Was machst du gern in deiner Freizeit?'),
    ('B', 'Jeg liker å lage mat og å gå på tur. Og du?', 'Ich koche gern und gehe gern wandern. Und du?'),
    ('A', 'Jeg elsker å danse. Jeg vil lære å danse salsa.', 'Ich liebe es zu tanzen. Ich will Salsa tanzen lernen.'),
    ('B', 'Kult! Er det vanskelig å lære?', 'Cool! Ist es schwer zu lernen?'),
    ('A', 'Litt, men det er veldig gøy å prøve!', 'Ein bisschen, aber es macht viel Spaß, es zu versuchen!')])
L.cw('Jeg liker ___ lese.', 'Ich lese gern.', ['å', '–', 'og'], 'å', 'A1-aa-infinitiv')
L.cw('Jeg kan ___ svømme.', 'Ich kann schwimmen.', ['–', 'å', 'og'], '–', 'A1-aa-infinitiv', 'Nach Modalverb ohne å.')
L.cw('Det er gøy ___ lære norsk.', 'Es macht Spaß, Norwegisch zu lernen.', ['å', 'og', '–'], 'å', 'A1-aa-infinitiv')
L.cw('Har du lyst til ___ gå på kino?', 'Hast du Lust, ins Kino zu gehen?', ['å', '–', 'og'], 'å', 'A1-aa-infinitiv')
L.cw('Vi må ___ gå nå.', 'Wir müssen jetzt gehen.', ['–', 'å', 'og'], '–', 'A1-aa-infinitiv')
L.cw('Han har sluttet ___ røyke.', 'Er hat aufgehört zu rauchen.', ['å', '–', 'og'], 'å', 'A1-aa-infinitiv')
L.tno('Ich koche gern.', 'Jeg liker å lage mat.', 'A1-aa-infinitiv', [('liker lage', 'grammar', 'Nach «like»: å.'), ('liker og lage', 'spelling', '«å», nicht «og».')])
L.tno('Hast du Lust, spazieren zu gehen?', ['Har du lyst til å gå en tur?', 'Har du lyst til å gå tur?'], 'A1-aa-infinitiv')
L.tno('Es ist wichtig, genug zu schlafen.', 'Det er viktig å sove nok.', 'A1-aa-infinitiv')
L.tno('Lass mich dir helfen!', 'La meg hjelpe deg!', 'A1-aa-infinitiv', [('la meg å', 'grammar', 'Nach «la» ohne å.')])
L.fix('Jeg prøver forstå.', 'Jeg prøver å forstå.', 'grammar', 'Nach «prøve»: å.', 'A1-aa-infinitiv')
L.fix('Vi skal å reise i morgen.', 'Vi skal reise i morgen.', 'grammar', 'Nach Modalverb ohne å.', 'A1-aa-infinitiv')
L.fix('Det er lett og finne.', 'Det er lett å finne.', 'spelling', '«å» (Infinitiv), nicht «og» (und).', 'A1-aa-infinitiv')
L.listen('Was will Sara lernen?', 'Jeg elsker å danse. Jeg vil lære å danse salsa.', ['Salsa tanzen', 'Kochen', 'Wandern'], 'Salsa tanzen')
L.dict('Jeg liker å lese om kvelden.', 'Ich lese abends gern.')
L.dict('Det er viktig å øve hver dag.', 'Es ist wichtig, jeden Tag zu üben.')
L.open('Was machst du gern, was willst du lernen, was ist für dich wichtig? (5 Sätze, mit und ohne «å»)',
       ['Jeg liker å …', 'Jeg vil lære å …', 'Det er viktig å …', 'Jeg har lyst til å …', 'Jeg kan …'],
       ['Jeg liker å gå på tur i skogen.', 'Jeg vil lære å stå på ski.', 'Det er viktig for meg å ha tid med familien.', 'I helga har jeg lyst til å sove lenge.', 'Jeg kan ikke synge, men jeg liker å prøve.'],
       ['å nach like/prøve/lyst til/Adjektiv.', 'Kein å nach Modalverben.', '«å» nicht mit «og» verwechselt.'])
L.speak('Det er gøy å lære norsk!', 'Es macht Spaß, Norwegisch zu lernen!')
L.save()
print('A1-M13 ok')
