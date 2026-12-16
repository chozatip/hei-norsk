import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 mens, før, etter at ----------------
L = Lesson('A2-M07-L01', 'Nebensätze der Zeit: mens, før, etter at',
           ['Nebensätze mit mens, før, etter at und til bilden', 'Den großen Unterschied zum Deutschen kennen: Das Verb steht nicht am Ende', 'Nach einem vorangestellten Nebensatz invertieren'], 'A2-M06-L03')
L.rule('A2-leddsetning', 'Der Nebensatz: Verb NICHT am Ende',
       ['Ein Nebensatz beginnt mit einer unterordnenden Konjunktion (Subjunktion): mens (während), før (bevor), etter at (nachdem), til (bis), når, hvis, fordi, at …',
        'Großer Unterschied zum Deutschen: Im norwegischen Nebensatz steht das Verb direkt nach dem Subjekt, nicht am Ende! … mens jeg lager mat (… während ich Essen koche).',
        'Steht der Nebensatz zuerst, zählt er als Position 1. Dann folgt im Hauptsatz sofort das Verb: Mens jeg lager mat, hører jeg på radio.',
        'Nach einem vorangestellten Nebensatz steht meist ein Komma.'],
       formula='Subjunktion + Subjekt + Verb + Rest  |  Nebensatz, + Verb + Subjekt …',
       table=(['Deutsch', 'Norwegisch'], [['…, während ich koche.', '…, mens jeg lager mat.'], ['…, bevor wir essen.', '…, før vi spiser.'], ['…, nachdem sie gegangen war.', '…, etter at hun hadde gått.'],
                                         ['Während ich koche, höre ich Radio.', 'Mens jeg lager mat, hører jeg på radio.']]),
       ex=[('Jeg hører på podkast mens jeg løper.', 'Ich höre Podcasts, während ich laufe.'), ('Før vi spiser, vasker vi hendene.', 'Bevor wir essen, waschen wir die Hände.'), ('Etter at filmen var ferdig, gikk vi hjem.', 'Nachdem der Film zu Ende war, gingen wir nach Hause.')],
       mistakes=[('…, mens jeg mat lager.', '…, mens jeg lager mat.', 'Kein Verb am Ende – Subjekt + Verb.'), ('Før vi spiser, vi vasker hendene.', 'Før vi spiser, vasker vi hendene.', 'Nach dem Nebensatz: Verb zuerst.'),
                 ('Etter filmen var ferdig …', 'Etter at filmen var ferdig …', '«etter» + Satz → etter at.')])
L.word('mens', 'während', 'conjunction', 'Hun leser mens barna sover.', 'Sie liest, während die Kinder schlafen.')
L.word('før', 'bevor', 'conjunction', 'Ring meg før du kommer.', 'Ruf mich an, bevor du kommst.')
L.word('etter at', 'nachdem', 'conjunction', 'Etter at vi hadde spist, gikk vi ut.', 'Nachdem wir gegessen hatten, gingen wir hinaus.')
L.word('til', 'bis', 'conjunction', 'Vent til jeg kommer!', 'Warte, bis ich komme!')
L.word('helt til', 'bis (ganz)', 'conjunction', 'Vi danset helt til det ble lyst.', 'Wir tanzten, bis es hell wurde.')
L.verb('lage mat', 'kochen', 'lager mat', 'laget mat', 'har laget mat', 'Jeg lager mat hver dag.', 'Ich koche jeden Tag.')
L.verb('høre på', 'zuhören, hören', 'hører på', 'hørte på', 'har hørt på', 'Jeg hører på radio.', 'Ich höre Radio.')
L.verb('danse', 'tanzen', 'danser', 'danset', 'har danset', 'Vi danset hele natta.', 'Wir haben die ganze Nacht getanzt.')
L.verb('pusse tennene', 'Zähne putzen', 'pusser tennene', 'pusset tennene', 'har pusset tennene', 'Barna pusser tennene før de legger seg.', 'Die Kinder putzen die Zähne, bevor sie ins Bett gehen.')
L.noun('podkast', 'm', 'Podcast', 'podkasten', 'podkaster', 'podkastene', 'Jeg hører på en norsk podkast.', 'Ich höre einen norwegischen Podcast.')
L.examples([('Mens jeg venter på bussen, leser jeg nyheter.', 'Während ich auf den Bus warte, lese ich Nachrichten.'), ('Barna pusser tennene før de legger seg.', 'Die Kinder putzen die Zähne, bevor sie ins Bett gehen.'),
            ('Etter at hun flyttet til Norge, begynte hun å lære norsk.', 'Nachdem sie nach Norwegen gezogen war, begann sie Norwegisch zu lernen.'), ('Vent her til jeg kommer tilbake.', 'Warte hier, bis ich zurückkomme.'), ('Hun sov mens vi så film.', 'Sie schlief, während wir einen Film sahen.')])
L.dialog('Kveldsrutiner', 'Eine Mutter und ihr Sohn am Abend.', ('Mor', 'Emil'), [
    ('A', 'Emil, før du legger deg, må du pusse tennene.', 'Emil, bevor du ins Bett gehst, musst du die Zähne putzen.'),
    ('B', 'Kan jeg se ferdig serien først?', 'Darf ich zuerst die Serie zu Ende sehen?'),
    ('A', 'Nei. Du kan høre på en podkast mens du pusser tennene.', 'Nein. Du kannst einen Podcast hören, während du die Zähne putzt.'),
    ('B', 'Og etter at jeg har pusset tennene?', 'Und nachdem ich die Zähne geputzt habe?'),
    ('A', 'Da kan du lese litt til klokka er ni.', 'Dann kannst du ein bisschen lesen, bis es neun ist.'),
    ('B', 'Greit, mamma.', 'Okay, Mama.')])
L.cw('Jeg hører på radio ___ jeg lager mat.', 'Ich höre Radio, während ich koche.', ['mens', 'før', 'etter at'], 'mens', 'A2-leddsetning')
L.cw('Vask hendene ___ du spiser!', 'Wasch die Hände, bevor du isst!', ['før', 'mens', 'etter at'], 'før', 'A2-leddsetning')
L.cw('___ vi hadde spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, machten wir einen Spaziergang.', ['Etter at', 'Etter', 'Mens'], 'Etter at', 'A2-leddsetning')
L.cw('Vent her ___ jeg kommer.', 'Warte hier, bis ich komme.', ['til', 'før', 'mens'], 'til', 'A2-leddsetning')
L.pick('Während ich warte, lese ich.', ['Mens jeg venter, leser jeg.', 'Mens jeg venter, jeg leser.', 'Mens venter jeg, leser jeg.'], 'Mens jeg venter, leser jeg.', rule='A2-leddsetning')
L.pick('…, während ich Essen koche.', ['…, mens jeg lager mat.', '…, mens jeg mat lager.', '…, mens lager jeg mat.'], '…, mens jeg lager mat.', rule='A2-leddsetning')
L.build('Bevor wir essen, waschen wir die Hände.', 'Før vi spiser, vasker vi hendene.', ['vi', 'spise'], 'A2-leddsetning')
L.build('Sie schlief, während wir einen Film sahen.', 'Hun sov mens vi så film.', ['så', 'vi'], 'A2-leddsetning')
L.fix('Før jeg går på jobb, jeg drikker kaffe.', 'Før jeg går på jobb, drikker jeg kaffe.', 'order', 'Nach dem Nebensatz: Verb zuerst.', 'A2-leddsetning')
L.fix('Jeg hører på radio mens jeg mat lager.', 'Jeg hører på radio mens jeg lager mat.', 'order', 'Im Nebensatz steht das Verb nicht am Ende: Subjekt + Verb.', 'A2-leddsetning')
L.fix('Etter vi hadde spist, gikk vi hjem.', 'Etter at vi hadde spist, gikk vi hjem.', 'form', 'Vor einem Satz: etter at.', 'A2-leddsetning')
L.tno('Ruf mich an, bevor du kommst.', 'Ring meg før du kommer.', 'A2-leddsetning', [('du kommer før', 'order', 'før du kommer.')])
L.tno('Während ich auf den Bus warte, lese ich Nachrichten.', 'Mens jeg venter på bussen, leser jeg nyheter.', 'A2-leddsetning', [('jeg leser', 'order', 'Nach dem Nebensatz: leser jeg.')])
L.tno('Nachdem der Film zu Ende war, gingen wir nach Hause.', 'Etter at filmen var ferdig, gikk vi hjem.', 'A2-leddsetning')
L.tde('Vi danset helt til det ble lyst.', ['Wir tanzten, bis es hell wurde.', 'Wir haben getanzt, bis es hell wurde.'], 'A2-leddsetning')
L.listen('Was darf Emil nach dem Zähneputzen machen?', 'Da kan du lese litt til klokka er ni.', ['Bis neun lesen', 'Eine Serie sehen', 'Einen Podcast hören'], 'Bis neun lesen')
L.dict('Før vi spiser, vasker vi hendene.', 'Bevor wir essen, waschen wir die Hände.')
L.dict('Mens jeg venter på bussen, leser jeg nyheter.', 'Während ich auf den Bus warte, lese ich Nachrichten.')
L.open('Beschreibe deine Morgen- oder Abendroutine in 5 Sätzen mit mens, før, etter at und til. Stelle mindestens zwei Nebensätze an den Anfang.',
       ['mens', 'før', 'etter at', 'til'],
       'Før jeg står opp, sjekker jeg telefonen. Mens kaffen koker, dusjer jeg. Jeg spiser frokost mens jeg hører på nyhetene. Etter at jeg har spist, sykler jeg til jobben. Jeg jobber til klokka er fire.',
       ['Im Nebensatz: Subjekt + Verb.', 'Nach vorangestelltem Nebensatz: Verb + Subjekt.', 'Komma nach dem Nebensatz am Anfang.'])
L.speak('Mens jeg lager mat, hører jeg på radio.', 'Während ich koche, höre ich Radio.')
L.save()

# ---------------- L02 selv om, siden, slik at ----------------
L = Lesson('A2-M07-L02', 'Selv om, siden, så … at',
           ['Gegensätze mit selv om ausdrücken', 'Gründe mit siden (da) angeben', 'Folgen mit så … at und slik at beschreiben'], 'A2-M07-L01')
L.rule('A2-konsessiv', 'selv om, siden, så … at',
       ['selv om = obwohl, auch wenn: Vi gikk på tur selv om det regnet.',
        'siden = da (Grund, der bekannt ist): Siden du er her, kan du hjelpe meg. (Achtung: siden bedeutet auch «seit».)',
        'så … at = so …, dass: Det var så kaldt at vannet frøs.',
        'slik at / så = sodass (Zweck/Folge): Snakk høyere, slik at alle hører deg.',
        'Wie alle Nebensätze: Subjekt + Verb direkt hintereinander. Steht der Nebensatz vorn, folgt Inversion: Selv om det regnet, gikk vi på tur.'],
       table=(['Subjunktion', 'Bedeutung', 'Beispiel'], [['selv om', 'obwohl', 'Selv om jeg er trøtt, jobber jeg.'], ['siden', 'da (Grund)', 'Siden det er søndag, er butikken stengt.'],
                                                        ['så … at', 'so …, dass', 'Han var så sliten at han sovnet.'], ['slik at', 'sodass, damit', 'Jeg gikk tidlig, slik at jeg rakk toget.']]),
       ex=[('Selv om han er åtti, går han på ski hver vinter.', 'Obwohl er achtzig ist, fährt er jeden Winter Ski.'), ('Siden du kan kjøre, kan du hente meg?', 'Da du fahren kannst, kannst du mich abholen?'), ('Maten var så god at vi spiste alt.', 'Das Essen war so gut, dass wir alles aufgegessen haben.')],
       mistakes=[('Selv om det regnet, vi gikk ut.', 'Selv om det regnet, gikk vi ut.', 'Inversion nach dem Nebensatz.'), ('Det var så kaldt, vannet frøs.', 'Det var så kaldt at vannet frøs.', '«så … at».')])
L.word('selv om', 'obwohl, auch wenn', 'conjunction', 'Jeg kommer selv om jeg er syk.', 'Ich komme, obwohl ich krank bin.')
L.word('siden', 'da (Grund); seit', 'conjunction', 'Siden det er sent, tar vi taxi.', 'Da es spät ist, nehmen wir ein Taxi.')
L.word('slik at', 'sodass, damit', 'conjunction', 'Snakk tydelig, slik at alle forstår.', 'Sprich deutlich, damit alle verstehen.')
L.adj('stengt', 'geschlossen', 'stengt', 'stengte', 'Butikken er stengt på søndag.', 'Der Laden ist am Sonntag geschlossen.')
L.adj('tydelig', 'deutlich', 'tydelig', 'tydelige', 'Hun snakker veldig tydelig.', 'Sie spricht sehr deutlich.')
L.verb('sovne', 'einschlafen', 'sovner', 'sovnet', 'har sovnet', 'Jeg sovnet foran TV-en.', 'Ich bin vor dem Fernseher eingeschlafen.')
L.verb('fryse', 'frieren, gefrieren', 'fryser', 'frøs', 'har frosset', 'Vannet frøs i natt.', 'Das Wasser ist heute Nacht gefroren.')
L.verb('klare', 'schaffen', 'klarer', 'klarte', 'har klart', 'Jeg klarte det!', 'Ich habe es geschafft!')
L.verb('hente', 'abholen, holen', 'henter', 'hentet', 'har hentet', 'Kan du hente meg på stasjonen?', 'Kannst du mich am Bahnhof abholen?')
L.examples([('Selv om det var dårlig vær, gikk vi til toppen.', 'Obwohl das Wetter schlecht war, sind wir zum Gipfel gegangen.'), ('Siden butikken er stengt, må vi handle i morgen.', 'Da der Laden geschlossen ist, müssen wir morgen einkaufen.'),
            ('Jeg var så trøtt at jeg sovnet på bussen.', 'Ich war so müde, dass ich im Bus eingeschlafen bin.'), ('Vi dro tidlig, slik at vi fikk parkeringsplass.', 'Wir sind früh losgefahren, sodass wir einen Parkplatz bekommen haben.'), ('Han jobber selv om han er pensjonist.', 'Er arbeitet, obwohl er Rentner ist.')])
L.dialog('Turen til Gaustatoppen', 'Zwei Freunde nach einer Bergwanderung.', ('Ola', 'Ida'), [
    ('A', 'Selv om det regnet hele dagen, kom vi til toppen!', 'Obwohl es den ganzen Tag geregnet hat, sind wir auf den Gipfel gekommen!'),
    ('B', 'Ja, men jeg var så sliten at jeg nesten ga opp.', 'Ja, aber ich war so erschöpft, dass ich fast aufgegeben hätte.'),
    ('A', 'Du klarte det likevel. Siden du er så sporty, kan du bli med til Galdhøpiggen neste år.', 'Du hast es trotzdem geschafft. Da du so sportlich bist, kannst du nächstes Jahr mit auf den Galdhøpiggen.'),
    ('B', 'Bare hvis vi går tidlig, slik at vi slipper regnet.', 'Nur wenn wir früh gehen, damit wir dem Regen entgehen.'),
    ('A', 'Avtale!', 'Abgemacht!')])
L.cw('Vi gikk på tur ___ det regnet.', 'Wir sind wandern gegangen, obwohl es geregnet hat.', ['selv om', 'siden', 'slik at'], 'selv om', 'A2-konsessiv')
L.cw('___ det er søndag, er butikken stengt.', 'Da Sonntag ist, ist der Laden geschlossen.', ['Siden', 'Selv om', 'Slik at'], 'Siden', 'A2-konsessiv')
L.cw('Det var så kaldt ___ vannet frøs.', 'Es war so kalt, dass das Wasser gefror.', ['at', 'som', 'slik'], 'at', 'A2-konsessiv')
L.cw('Snakk høyere, ___ alle hører deg.', 'Sprich lauter, damit dich alle hören.', ['slik at', 'selv om', 'siden'], 'slik at', 'A2-konsessiv')
L.pick('Obwohl ich müde bin, arbeite ich.', ['Selv om jeg er trøtt, jobber jeg.', 'Selv om jeg er trøtt, jeg jobber.', 'Selv om er jeg trøtt, jobber jeg.'], 'Selv om jeg er trøtt, jobber jeg.', rule='A2-konsessiv')
L.build('Ich war so müde, dass ich im Bus eingeschlafen bin.', 'Jeg var så trøtt at jeg sovnet på bussen.', ['som'], 'A2-konsessiv')
L.build('Da es spät ist, nehmen wir ein Taxi.', 'Siden det er sent, tar vi taxi.', ['vi'], 'A2-konsessiv')
L.fix('Selv om han er gammel, han går på ski.', 'Selv om han er gammel, går han på ski.', 'order', 'Inversion nach dem Nebensatz.', 'A2-konsessiv')
L.fix('Maten var så god, at vi spiste alt.', 'Maten var så god at vi spiste alt.', 'spelling', 'Vor «at» steht im Norwegischen normalerweise kein Komma.', 'A2-konsessiv')
L.tno('Obwohl er achtzig ist, fährt er Ski.', ['Selv om han er åtti, går han på ski.', 'Selv om han er 80, går han på ski.'], 'A2-konsessiv')
L.tno('Kannst du mich am Bahnhof abholen?', 'Kan du hente meg på stasjonen?', 'A2-konsessiv')
L.tno('Das Essen war so gut, dass wir alles gegessen haben.', ['Maten var så god at vi spiste alt.', 'Maten var så god at vi spiste opp alt.'], 'A2-konsessiv')
L.tde('Vi dro tidlig, slik at vi fikk parkeringsplass.', ['Wir sind früh losgefahren, sodass wir einen Parkplatz bekommen haben.', 'Wir fuhren früh los, damit wir einen Parkplatz bekamen.'], 'A2-konsessiv')
L.listen('Warum hätte Ida fast aufgegeben?', 'Ja, men jeg var så sliten at jeg nesten ga opp.', ['Sie war so erschöpft.', 'Es hat geregnet.', 'Sie hatte Angst.'], 'Sie war so erschöpft.')
L.dict('Selv om det var dårlig vær, gikk vi til toppen.', 'Obwohl das Wetter schlecht war, sind wir zum Gipfel gegangen.')
L.dict('Siden butikken er stengt, må vi handle i morgen.', 'Da der Laden geschlossen ist, müssen wir morgen einkaufen.')
L.open('Schreibe 4 Sätze über dich: einen mit selv om, einen mit siden, einen mit så … at, einen mit slik at.',
       ['selv om', 'siden', 'så … at', 'slik at'],
       'Selv om jeg har bodd her i to år, synes jeg vinteren er lang. Siden jeg jobber hjemme, kan jeg gå tur i lunsjen. I går var jeg så sulten at jeg spiste tre brødskiver. Jeg står opp tidlig, slik at jeg rekker bussen.',
       ['Subjekt + Verb im Nebensatz.', 'Inversion nach vorangestelltem Nebensatz.', 'Kein Komma vor «at».'])
L.speak('Selv om det regnet hele dagen, kom vi til toppen!', 'Obwohl es den ganzen Tag geregnet hat, sind wir auf den Gipfel gekommen!')
L.save()

# ---------------- L03 Indirekte Fragen ----------------
L = Lesson('A2-M07-L03', 'Indirekte Fragen: Vet du hvor …?',
           ['Indirekte Fragen mit Fragewort bilden', 'Ja/Nein-Fragen indirekt mit om stellen', 'Höfliche Fragen formulieren (Vet du …? Kan du si meg …?)'], 'A2-M07-L02')
L.rule('A2-indirekte', 'Indirekte Fragen',
       ['Eine indirekte Frage ist ein Nebensatz. Deshalb: KEINE Inversion – Subjekt vor Verb: Hvor bor du? → Vet du hvor han bor?',
        'Ja/Nein-Fragen werden mit «om» (ob) eingeleitet: Kommer hun? → Jeg vet ikke om hun kommer.',
        'Fragt das Fragewort nach dem Subjekt (hvem, hva), braucht man «som»: Hvem kommer? → Vet du hvem som kommer? Hva skjedde? → Jeg vet ikke hva som skjedde.',
        'Höfliche Formeln: Vet du …? Kan du si meg …? Jeg lurer på … (Ich frage mich …)'],
       table=(['Direkte Frage', 'Indirekte Frage'], [['Hvor bor han?', 'Vet du hvor han bor?'], ['Når går toget?', 'Kan du si meg når toget går?'], ['Kommer hun?', 'Jeg vet ikke om hun kommer.'],
                                                   ['Hvem ringte?', 'Vet du hvem som ringte?']]),
       ex=[('Vet du hva klokka er?', 'Weißt du, wie spät es ist?'), ('Jeg lurer på om butikken er åpen.', 'Ich frage mich, ob der Laden offen ist.'), ('Kan du si meg hvor toalettet er?', 'Können Sie mir sagen, wo die Toilette ist?')],
       mistakes=[('Vet du hvor bor han?', 'Vet du hvor han bor?', 'Indirekte Frage: Subjekt vor Verb.'), ('Jeg vet ikke hvis hun kommer.', 'Jeg vet ikke om hun kommer.', '«ob» = om, nicht hvis.'),
                 ('Vet du hvem ringte?', 'Vet du hvem som ringte?', 'Fragewort = Subjekt → som.')])
L.word('om', 'ob', 'conjunction', 'Jeg vet ikke om han kommer.', 'Ich weiß nicht, ob er kommt.')
L.verb('lure på', 'sich fragen, überlegen', 'lurer på', 'lurte på', 'har lurt på', 'Jeg lurer på om det blir regn.', 'Ich frage mich, ob es regnen wird.')
L.verb('vite', 'wissen', 'vet', 'visste', 'har visst', 'Vet du hvor hun bor?', 'Weißt du, wo sie wohnt?')
L.verb('si', 'sagen', 'sier', 'sa', 'har sagt', 'Kan du si meg når toget går?', 'Kannst du mir sagen, wann der Zug fährt?')
L.verb('finne ut', 'herausfinden', 'finner ut', 'fant ut', 'har funnet ut', 'Jeg skal finne ut hva det koster.', 'Ich werde herausfinden, was es kostet.')
L.verb('åpne', 'öffnen', 'åpner', 'åpnet', 'har åpnet', 'Vet du når apoteket åpner?', 'Weißt du, wann die Apotheke öffnet?')
L.noun('apotek', 'n', 'Apotheke', 'apoteket', 'apotek', 'apotekene', 'Apoteket ligger i sentrum.', 'Die Apotheke liegt im Zentrum.')
L.noun('toalett', 'n', 'Toilette', 'toalettet', 'toaletter', 'toalettene', 'Hvor er toalettet?', 'Wo ist die Toilette?')
L.noun('åpningstid', 'm', 'Öffnungszeit', 'åpningstiden', 'åpningstider', 'åpningstidene', 'Hva er åpningstidene?', 'Wie sind die Öffnungszeiten?')
L.examples([('Vet du når apoteket åpner?', 'Weißt du, wann die Apotheke öffnet?'), ('Jeg vet ikke om jeg har tid i morgen.', 'Ich weiß nicht, ob ich morgen Zeit habe.'),
            ('Kan du si meg hva dette koster?', 'Können Sie mir sagen, was das kostet?'), ('Vet du hvem som har tatt pennen min?', 'Weißt du, wer meinen Stift genommen hat?'), ('Jeg lurer på hvorfor hun ikke svarer.', 'Ich frage mich, warum sie nicht antwortet.')])
L.dialog('I resepsjonen', 'Ein Hotelgast fragt an der Rezeption.', ('Gjest', 'Resepsjonist'), [
    ('A', 'Unnskyld, vet du når frokosten begynner?', 'Entschuldigung, wissen Sie, wann das Frühstück beginnt?'),
    ('B', 'Den begynner klokka sju.', 'Es beginnt um sieben.'),
    ('A', 'Og kan du si meg hvor nærmeste apotek er?', 'Und können Sie mir sagen, wo die nächste Apotheke ist?'),
    ('B', 'Det ligger rett over gata. Men jeg vet ikke om det er åpent nå.', 'Sie liegt direkt gegenüber. Aber ich weiß nicht, ob sie jetzt offen hat.'),
    ('A', 'Jeg lurer også på om dere har parkering.', 'Ich frage mich auch, ob Sie einen Parkplatz haben.'),
    ('B', 'Ja, i garasjen. Jeg skal finne ut hva det koster.', 'Ja, in der Garage. Ich finde heraus, was es kostet.')])
L.pick('Weißt du, wo er wohnt?', ['Vet du hvor han bor?', 'Vet du hvor bor han?', 'Vet du om han bor?'], 'Vet du hvor han bor?', rule='A2-indirekte')
L.pick('Ich weiß nicht, ob sie kommt.', ['Jeg vet ikke om hun kommer.', 'Jeg vet ikke hvis hun kommer.', 'Jeg vet ikke om kommer hun.'], 'Jeg vet ikke om hun kommer.', rule='A2-indirekte')
L.pick('Weißt du, wer angerufen hat?', ['Vet du hvem som ringte?', 'Vet du hvem ringte?', 'Vet du hvem ringte han?'], 'Vet du hvem som ringte?', rule='A2-indirekte')
L.mq('Når går bussen?', 'Vet du når bussen går?', 'Beginne mit «Vet du …»', 'Mach eine indirekte Frage daraus', 'A2-indirekte')
L.mq('Hvor er toalettet?', 'Kan du si meg hvor toalettet er?', 'Beginne mit «Kan du si meg …»', 'Mach eine indirekte Frage daraus', 'A2-indirekte')
L.mq('Er butikken åpen?', 'Jeg lurer på om butikken er åpen.', 'Beginne mit «Jeg lurer på …»', 'Mach eine indirekte Frage daraus', 'A2-indirekte')
L.mq('Hva koster billetten?', 'Vet du hva billetten koster?', 'Beginne mit «Vet du …»', 'Mach eine indirekte Frage daraus', 'A2-indirekte')
L.mq('Hvem har tatt pennen min?', 'Vet du hvem som har tatt pennen min?', 'Beginne mit «Vet du …»', 'Mach eine indirekte Frage daraus', 'A2-indirekte')
L.fix('Kan du si meg hva koster det?', 'Kan du si meg hva det koster?', 'order', 'Indirekte Frage: Subjekt vor Verb.', 'A2-indirekte')
L.fix('Jeg vet ikke hvis han har tid.', 'Jeg vet ikke om han har tid.', 'form', '«ob» = om.', 'A2-indirekte')
L.tno('Weißt du, wie spät es ist?', 'Vet du hva klokka er?', 'A2-indirekte')
L.tno('Ich frage mich, ob der Laden offen ist.', ['Jeg lurer på om butikken er åpen.', 'Jeg lurer på om butikken har åpent.'], 'A2-indirekte')
L.tno('Können Sie mir sagen, wann der Zug fährt?', 'Kan du si meg når toget går?', 'A2-indirekte', [('når går toget', 'order', 'Indirekte Frage: når toget går.')])
L.tde('Jeg lurer på hvorfor hun ikke svarer.', ['Ich frage mich, warum sie nicht antwortet.'], 'A2-indirekte')
L.listen('Wann beginnt das Frühstück?', 'Den begynner klokka sju.', ['Um sieben', 'Um sechs', 'Um acht'], 'Um sieben')
L.listen('Wo ist die Apotheke?', 'Det ligger rett over gata.', ['Direkt gegenüber', 'Im Hotel', 'Am Bahnhof'], 'Direkt gegenüber')
L.dict('Vet du når apoteket åpner?', 'Weißt du, wann die Apotheke öffnet?')
L.dict('Jeg vet ikke om jeg har tid i morgen.', 'Ich weiß nicht, ob ich morgen Zeit habe.')
L.dbuild('Du bist neu in der Stadt. Schreibe einen Dialog (6 Zeilen) mit einer Passantin. Stelle drei höfliche indirekte Fragen.',
         ['Unnskyld, vet du …?', 'Kan du si meg …?', 'Jeg lurer på om …', 'hvor', 'når', 'om'],
         'A: Unnskyld, vet du hvor biblioteket ligger?\nB: Ja, det ligger ved torget.\nA: Kan du si meg når det åpner?\nB: Klokka ti, tror jeg.\nA: Jeg lurer også på om det er en kafé der.\nB: Ja, i andre etasje.',
         ['Subjekt vor Verb in der indirekten Frage.', 'om für Ja/Nein-Fragen.', 'Höfliche Einleitung.'])
L.speak('Unnskyld, kan du si meg hvor nærmeste apotek er?', 'Entschuldigung, können Sie mir sagen, wo die nächste Apotheke ist?')
L.save()
