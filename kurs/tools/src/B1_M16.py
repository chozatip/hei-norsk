import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Zustimmen ----------------
L = Lesson('B1-M16-L01', 'Det er jeg enig i: zustimmen',
           ['Zustimmung in verschiedenen Stärken ausdrücken', '«enig i / enig med» richtig benutzen', 'Präpositionen am Satzende verwenden (Det er jeg enig i)'], 'B1-M15-L03')
L.rule('B1-enighet', 'Zustimmen und Präposition am Satzende',
       ['enig MED en person, enig I en Sache: Jeg er enig med deg. – Jeg er enig i det du sier.',
        'Stärken: Helt enig! – Absolutt! – Det har du helt rett i. – Ja, ikke sant? – Nettopp! (Genau!) – Det er jeg hundre prosent enig i.',
        'Teilweise: Jeg er delvis enig. – Langt på vei (weitgehend). – Til en viss grad (bis zu einem gewissen Grad).',
        'Typisch norwegisch: Das Objekt kommt nach vorne, die Präposition bleibt am Ende: Det er jeg enig i. Det har du rett i. Det har jeg ikke tenkt på.',
        'So auch in Fragen und Relativsätzen: Hva snakker du om? – Det er noe jeg har lurt på. (Kein «*Om hva snakker du?»)'],
       table=(['Deutsch', 'Norwegisch'], [['Da stimme ich zu.', 'Det er jeg enig i.'], ['Da hast du recht.', 'Det har du rett i.'], ['Daran habe ich nicht gedacht.', 'Det har jeg ikke tenkt på.'], ['Worüber sprichst du?', 'Hva snakker du om?'], ['Wovon träumst du?', 'Hva drømmer du om?']]),
       ex=[('Det har du helt rett i.', 'Da hast du völlig recht.'), ('Jeg er enig med Kari i at vi trenger flere sykkelveier.', 'Ich stimme Kari zu, dass wir mehr Radwege brauchen.'), ('Det har jeg aldri tenkt på.', 'Daran habe ich nie gedacht.')],
       mistakes=[('Jeg er enig til deg.', 'Jeg er enig med deg.', 'enig med (Person).'), ('Om hva snakker du?', 'Hva snakker du om?', 'Präposition ans Ende.'), ('Jeg har rett.', 'Du har rett. / Det har du rett i.', 'Wer recht hat, steht vorn – rett i noe.')])
L.adj('enig', 'einig, einverstanden', 'enig', 'enige', 'Vi er enige om prisen.', 'Wir sind uns über den Preis einig.')
L.phrase('det har du rett i', 'da hast du recht', 'Det har du rett i, det er for sent nå.', 'Da hast du recht, es ist jetzt zu spät.')
L.phrase('nettopp', 'genau, eben', 'Nettopp! Det var det jeg mente.', 'Genau! Das meinte ich.')
L.phrase('ikke sant', 'nicht wahr; genau', 'Det var en fin dag, ikke sant?', 'Es war ein schöner Tag, nicht wahr?')
L.phrase('delvis', 'teilweise', 'Jeg er delvis enig.', 'Ich bin teilweise einverstanden.')
L.phrase('til en viss grad', 'bis zu einem gewissen Grad', 'Til en viss grad forstår jeg ham.', 'Bis zu einem gewissen Grad verstehe ich ihn.')
L.phrase('langt på vei', 'weitgehend', 'Det har du langt på vei rett i.', 'Da hast du weitgehend recht.')
L.verb('støtte', 'unterstützen', 'støtter', 'støttet', 'har støttet', 'Jeg støtter forslaget ditt.', 'Ich unterstütze deinen Vorschlag.')
L.noun('forslag', 'n', 'Vorschlag', 'forslaget', 'forslag', 'forslagene', 'Har noen et bedre forslag?', 'Hat jemand einen besseren Vorschlag?')
L.verb('lure på', 'sich fragen', 'lurer på', 'lurte på', 'har lurt på', 'Det er noe jeg har lurt på lenge.', 'Das ist etwas, das ich mich schon lange frage.')
L.examples([('Jeg er enig i at vi må gjøre noe.', 'Ich stimme zu, dass wir etwas tun müssen.'), ('Nettopp, det var akkurat det jeg tenkte.', 'Genau, das war genau das, was ich dachte.'),
            ('Det er en idé jeg kan støtte.', 'Das ist eine Idee, die ich unterstützen kann.'), ('Hva venter vi på?', 'Worauf warten wir?'), ('Det er noe vi må snakke om.', 'Das ist etwas, worüber wir sprechen müssen.')])
L.dialog('Planlegging av sommerfesten', 'Drei Kollegen planen das Sommerfest.', ('Lise', 'Jon'), [
    ('A', 'Jeg foreslår at vi har festen ute i parken i år.', 'Ich schlage vor, dass wir das Fest dieses Jahr draußen im Park machen.'),
    ('B', 'Det er jeg helt enig i! Sist år var det altfor varmt i kantina.', 'Da stimme ich völlig zu! Letztes Jahr war es in der Kantine viel zu warm.'),
    ('A', 'Ikke sant? Og vi kan grille.', 'Nicht wahr? Und wir können grillen.'),
    ('B', 'Nettopp. Men hva gjør vi hvis det regner? Det har jeg lurt litt på.', 'Genau. Aber was machen wir, wenn es regnet? Das habe ich mich ein bisschen gefragt.'),
    ('A', 'Det har du rett i. Vi kan leie et telt.', 'Da hast du recht. Wir können ein Zelt mieten.'),
    ('B', 'God idé. Det forslaget støtter jeg.', 'Gute Idee. Diesen Vorschlag unterstütze ich.')])
L.cw('Jeg er enig ___ deg.', 'Ich bin mit dir einverstanden.', ['med', 'i', 'til'], 'med', 'B1-enighet')
L.cw('Jeg er enig ___ det du sier.', 'Ich stimme dem zu, was du sagst.', ['i', 'med', 'på'], 'i', 'B1-enighet')
L.cw('Det har du rett ___.', 'Da hast du recht.', ['i', 'med', 'på'], 'i', 'B1-enighet')
L.cw('Det har jeg ikke tenkt ___.', 'Daran habe ich nicht gedacht.', ['på', 'om', 'i'], 'på', 'B1-enighet')
L.cw('Hva venter du ___?', 'Worauf wartest du?', ['på', 'om', 'for'], 'på', 'B1-enighet')
L.cw('Vi er ___ om prisen.', 'Wir sind uns über den Preis einig.', ['enige', 'enig', 'enigt'], 'enige', 'B1-enighet')
L.build('Da stimme ich zu.', 'Det er jeg enig i .', ['i det'], 'B1-enighet')
L.build('Worüber sprecht ihr?', 'Hva snakker dere om ?', ['Om hva'], 'B1-enighet')
L.build('Das ist etwas, das ich mich gefragt habe.', 'Det er noe jeg har lurt på .', ['på noe'], 'B1-enighet')
L.fix('Om hva tenker du?', 'Hva tenker du på?', 'order', 'Präposition ans Satzende; tenke på.', 'B1-enighet')
L.fix('Jeg er enig til deg.', 'Jeg er enig med deg.', 'preposition', 'enig med (Person).', 'B1-enighet')
L.fix('Jeg er enig med forslaget.', 'Jeg er enig i forslaget.', 'preposition', 'enig i (Sache).', 'B1-enighet')
L.tno('Da hast du völlig recht.', ['Det har du helt rett i.'], 'B1-enighet')
L.tno('Ich bin teilweise einverstanden.', ['Jeg er delvis enig.'], 'B1-enighet')
L.tno('Woran denkst du?', ['Hva tenker du på?'], 'B1-enighet')
L.tno('Ich unterstütze den Vorschlag.', ['Jeg støtter forslaget.'], 'B1-enighet')
L.tde('Det er noe vi må snakke om.', ['Das ist etwas, worüber wir sprechen müssen.', 'Darüber müssen wir sprechen.'], 'B1-enighet')
L.word_in('Vorschlag', 'forslag', None, 'B1-enighet')
L.word_in('unterstützen', 'støtte', None, 'B1-enighet')
L.cont('Jeg synes vi skal ha festen ute.', 'Ich finde, wir sollten das Fest draußen machen.', ['Det er jeg helt enig i!', 'Hva venter du på?', 'Jeg er enig til deg.'], 'Det er jeg helt enig i!', rule='B1-enighet')
L.cont('Vi burde spørre sjefen først, ikke sant?', 'Wir sollten zuerst den Chef fragen, oder?', ['Nettopp, det har du rett i.', 'Om hva snakker du?', 'Langt på vei ikke.'], 'Nettopp, det har du rett i.', rule='B1-enighet')
L.listen('Wo soll das Fest stattfinden?', 'Jeg foreslår at vi har festen ute i parken i år.', ['Im Park', 'In der Kantine', 'Im Restaurant'], 'Im Park')
L.listen('Was ist die Lösung bei Regen?', 'Det har du rett i. Vi kan leie et telt.', ['Ein Zelt mieten', 'Das Fest verschieben', 'Drinnen feiern'], 'Ein Zelt mieten')
L.dict('Det har du helt rett i.', 'Da hast du völlig recht.')
L.dict('Det er noe jeg har lurt på lenge.', 'Das ist etwas, das ich mich schon lange frage.')
L.open('Reagiere zustimmend auf diese Aussagen – jedes Mal anders (stark, teilweise, mit Präposition am Ende): 1. Det er for få sykkelveier i byen. 2. Vi burde lære barna mer om økonomi. 3. Norsk er lett å lære. 4. Alle burde ha fire dagers arbeidsuke.',
       ['Det er jeg enig i', 'Det har du rett i', 'delvis enig', 'nettopp'],
       '1. Det er jeg helt enig i! Jeg sykler hver dag, og det er farlig mange steder. 2. Nettopp, det har jeg også tenkt på. Mange unge vet ikke hva et lån koster. 3. Jeg er delvis enig: Grammatikken er lett, men uttalen er vanskelig. 4. Det har du langt på vei rett i, men det passer ikke for alle yrker.',
       ['Variierte Zustimmung.', 'Präpositionen richtig.'])
L.speak('Det er jeg helt enig i, det har jeg ikke tenkt på.', 'Da stimme ich völlig zu, daran habe ich nicht gedacht.')
L.save()

# ---------------- L02 Widersprechen ----------------
L = Lesson('B1-M16-L02', 'Ja, men …: höflich widersprechen',
           ['Höflich und deutlich widersprechen', 'Mit «jo» widersprechen und Gegenargumente einleiten', 'Kompromisse vorschlagen'], 'B1-M16-L01')
L.rule('B1-uenighet', 'Widersprechen',
       ['Höflich (typisch norwegisch, eher indirekt): Jeg er ikke helt enig. – Jeg ser det litt annerledes. – Ja, men … – Det kommer an på. – Jeg skjønner hva du mener, men …',
        'Deutlich: Det er jeg ikke enig i. – Det stemmer ikke. – Tvert imot! (Im Gegenteil!) – Det er ikke riktig.',
        '«jo» als Widerspruch auf verneinte Aussagen/Fragen: – Du liker ikke fisk. – Jo, det gjør jeg! (Doch!)',
        '«jo» im Satz = «doch, ja bekanntlich»: Det er jo ikke så farlig. (Das ist doch nicht so schlimm.)',
        'Kompromiss: Kan vi ikke møtes på halvveien? – Hva med en mellomting? – Vi kan jo prøve begge deler.'],
       table=(['Stärke', 'Ausdruck'], [['sehr höflich', 'Jeg ser det litt annerledes.'], ['höflich', 'Jeg er ikke helt enig.'], ['neutral', 'Ja, men …'], ['deutlich', 'Det er jeg ikke enig i.'], ['stark', 'Tvert imot!']]),
       ex=[('Jeg skjønner hva du mener, men jeg ser det litt annerledes.', 'Ich verstehe, was du meinst, aber ich sehe das etwas anders.'), ('– Du har ikke ringt henne? – Jo, i går!', '– Du hast sie nicht angerufen? – Doch, gestern!'), ('Tvert imot, jeg synes det er billig.', 'Im Gegenteil, ich finde es billig.')],
       mistakes=[('– Kommer du ikke? – Ja!', '– Kommer du ikke? – Jo!', 'Auf verneinte Fragen: jo.'), ('Jeg er ikke enig med det.', 'Det er jeg ikke enig i.', 'enig i (Sache).'), ('Tvert om!', 'Tvert imot!', 'Feste Form.')])
L.phrase('tvert imot', 'im Gegenteil', 'Tvert imot, jeg elsker regn.', 'Im Gegenteil, ich liebe Regen.')
L.phrase('det kommer an på', 'es kommt darauf an', 'Det kommer an på været.', 'Es kommt auf das Wetter an.')
L.phrase('jeg ser det annerledes', 'ich sehe das anders', 'Jeg ser det litt annerledes.', 'Ich sehe das etwas anders.')
L.phrase('det stemmer ikke', 'das stimmt nicht', 'Det stemmer ikke, vi betalte i går.', 'Das stimmt nicht, wir haben gestern bezahlt.')
L.phrase('møtes på halvveien', 'sich auf halbem Weg treffen (Kompromiss)', 'Kan vi ikke møtes på halvveien?', 'Können wir uns nicht auf halbem Weg treffen?')
L.noun('kompromiss', 'n', 'Kompromiss', 'kompromisset', 'kompromisser', 'kompromissene', 'Vi fant et kompromiss.', 'Wir fanden einen Kompromiss.')
L.noun('mellomting', 'm', 'Mittelding', 'mellomtingen', 'mellomting', 'mellomtingene', 'Det er en mellomting mellom kafé og restaurant.', 'Das ist ein Mittelding zwischen Café und Restaurant.')
L.verb('protestere', 'protestieren', 'protesterer', 'protesterte', 'har protestert', 'Naboene protesterte mot planen.', 'Die Nachbarn protestierten gegen den Plan.')
L.verb('innrømme', 'zugeben', 'innrømmer', 'innrømmet', 'har innrømmet', 'Jeg må innrømme at du har et poeng.', 'Ich muss zugeben, dass du einen Punkt hast.')
L.noun('poeng', 'n', 'Punkt; Pointe', 'poenget', 'poeng', 'poengene', 'Det er et godt poeng.', 'Das ist ein guter Punkt.')
L.examples([('Jeg må innrømme at du har et poeng, men …', 'Ich muss zugeben, dass du einen Punkt hast, aber …'), ('Det kommer an på hvor mye det koster.', 'Es kommt darauf an, wie viel es kostet.'),
            ('– Det er ikke kaldt ute. – Jo, det er minus ti!', '– Es ist nicht kalt draußen. – Doch, es sind minus zehn!'), ('Det er jo ingen som vet det.', 'Das weiß doch niemand.'), ('Vi kan jo prøve begge deler.', 'Wir können ja beides ausprobieren.')])
L.dialog('Hytte eller syden?', 'Ein Paar plant die Sommerferien.', ('Mona', 'Erik'), [
    ('A', 'Jeg synes vi skal reise til Spania i sommer.', 'Ich finde, wir sollten diesen Sommer nach Spanien reisen.'),
    ('B', 'Jeg skjønner hva du mener, men jeg ser det litt annerledes. Vi har jo hytta.', 'Ich verstehe, was du meinst, aber ich sehe das etwas anders. Wir haben doch die Hütte.'),
    ('A', 'Men det regner jo alltid på hytta!', 'Aber auf der Hütte regnet es doch immer!'),
    ('B', 'Det stemmer ikke. I fjor var det sol i to uker.', 'Das stimmt nicht. Letztes Jahr war zwei Wochen lang Sonne.'),
    ('A', 'Ok, jeg må innrømme at du har et poeng. Kan vi møtes på halvveien?', 'Okay, ich muss zugeben, dass du einen Punkt hast. Können wir einen Kompromiss finden?'),
    ('B', 'En uke på hytta og en uke i Spania? Det er et kompromiss jeg kan leve med.', 'Eine Woche auf der Hütte und eine Woche in Spanien? Das ist ein Kompromiss, mit dem ich leben kann.')])
L.cw('– Du har ikke spist? – ___, jeg spiste klokka tolv.', '– Du hast nicht gegessen? – Doch, ich habe um zwölf gegessen.', ['Jo', 'Ja', 'Nei'], 'Jo', 'B1-uenighet')
L.cw('___, jeg synes det er billig.', 'Im Gegenteil, ich finde es billig.', ['Tvert imot', 'Ikke sant', 'Nettopp'], 'Tvert imot', 'B1-uenighet')
L.cw('Det kommer an ___ været.', 'Es kommt auf das Wetter an.', ['på', 'i', 'om'], 'på', 'B1-uenighet')
L.cw('Jeg må ___ at du har rett.', 'Ich muss zugeben, dass du recht hast.', ['innrømme', 'protestere', 'støtte'], 'innrømme', 'B1-uenighet')
L.cw('Det er et godt ___.', 'Das ist ein guter Punkt.', ['poeng', 'punkt', 'prikk'], 'poeng', 'B1-uenighet')
L.pick('Welche Reaktion ist am höflichsten?', ['Jeg ser det litt annerledes.', 'Det stemmer ikke.', 'Tvert imot!'], 'Jeg ser det litt annerledes.', prompt='Höflichkeit', rule='B1-uenighet')
L.pick('– Du kan ikke svømme? – … (Doch, kann ich.)', ['Jo, det kan jeg.', 'Ja, det kan jeg.', 'Nei, det kan jeg.'], 'Jo, det kan jeg.', prompt='Antwort', rule='B1-uenighet')
L.fix('– Er du ikke trøtt? – Ja, veldig.', ['– Er du ikke trøtt? – Jo, veldig.'], 'word', 'Auf verneinte Fragen mit «jo» bejahen.', 'B1-uenighet')
L.fix('Tvert om, det er billig.', 'Tvert imot, det er billig.', 'spelling', 'Feste Form: tvert imot.', 'B1-uenighet')
L.fix('Det kommer an i prisen.', 'Det kommer an på prisen.', 'preposition', 'komme an på.', 'B1-uenighet')
L.tno('Ich verstehe, was du meinst, aber …', ['Jeg skjønner hva du mener, men …', 'Jeg forstår hva du mener, men …'], 'B1-uenighet')
L.tno('Das stimmt nicht.', ['Det stemmer ikke.', 'Det er ikke riktig.'], 'B1-uenighet')
L.tno('Wir fanden einen Kompromiss.', ['Vi fant et kompromiss.'], 'B1-uenighet')
L.tno('Es kommt darauf an.', ['Det kommer an på.'], 'B1-uenighet')
L.tde('Det er jo ingen som vet det.', ['Das weiß doch niemand.', 'Das weiß ja niemand.'], 'B1-uenighet')
L.word_in('zugeben', 'innrømme', None, 'B1-uenighet')
L.word_in('Kompromiss', 'kompromiss', None, 'B1-uenighet')
L.cont('Norsk er det vanskeligste språket i verden.', 'Norwegisch ist die schwierigste Sprache der Welt.', ['Jeg ser det litt annerledes – grammatikken er ganske enkel.', 'Nettopp, ikke sant?', 'Jo, det er det.'], 'Jeg ser det litt annerledes – grammatikken er ganske enkel.', rule='B1-uenighet')
L.cont('Du har ikke betalt regningen.', 'Du hast die Rechnung nicht bezahlt.', ['Jo, jeg betalte den i går.', 'Ja, jeg betalte den i går.', 'Tvert imot, ikke sant.'], 'Jo, jeg betalte den i går.', rule='B1-uenighet')
L.listen('Was hat das Paar?', 'Vi har jo hytta.', ['Eine Hütte', 'Ein Boot', 'Ein Wohnmobil'], 'Eine Hütte')
L.listen('Wie war das Wetter letztes Jahr?', 'I fjor var det sol i to uker.', ['Zwei Wochen Sonne', 'Immer Regen', 'Sehr kalt'], 'Zwei Wochen Sonne')
L.dict('Jeg skjønner hva du mener, men jeg ser det litt annerledes.', 'Ich verstehe, was du meinst, aber ich sehe das etwas anders.')
L.dict('Kan vi ikke møtes på halvveien?', 'Können wir uns nicht auf halbem Weg treffen?')
L.dbuild('Schreibe einen Dialog (8 Zeilen): Zwei Mitbewohner streiten höflich über eine Katze in der Wohnung. Benutze mindestens einmal «jo» als Widerspruch, eine höfliche und eine deutliche Widerspruchsformel und schlage am Ende einen Kompromiss vor.',
          ['jo', 'jeg ser det litt annerledes', 'det stemmer ikke', 'kompromiss', 'møtes på halvveien'],
          'A: Jeg har lyst til å ta en katt.\nB: Jeg skjønner det, men jeg ser det litt annerledes. Leiligheten er jo så liten.\nA: Katter trenger ikke mye plass.\nB: Det stemmer ikke helt. De trenger å klatre og leke.\nA: Du liker ikke dyr, gjør du?\nB: Jo, det gjør jeg! Men jeg er allergisk.\nA: Å, det visste jeg ikke. Kan vi møtes på halvveien – kanskje et akvarium?\nB: Det er et kompromiss jeg kan leve med!',
          ['Höflicher und deutlicher Widerspruch.', '«jo» korrekt.', 'Kompromiss.'])
L.speak('Jeg skjønner hva du mener, men det stemmer ikke helt.', 'Ich verstehe, was du meinst, aber das stimmt nicht ganz.')
L.save()

# ---------------- L03 Diskussion ----------------
L = Lesson('B1-M16-L03', 'På møtet: eine Diskussion führen',
           ['Das Wort ergreifen, unterbrechen und zurückgeben', 'Nachfragen und klären, was jemand meint', 'Eine Diskussion zusammenfassen'], 'B1-M16-L02')
L.rule('B1-diskusjon', 'Redemittel für Diskussionen',
       ['Wort ergreifen: Kan jeg si noe? – Hvis jeg får komme med en kommentar … – Jeg vil gjerne legge til at …',
        'Unterbrechen (höflich): Unnskyld at jeg avbryter, men … – Bare et lite øyeblikk …',
        'Wort zurückgeben: Beklager, fortsett! – Hva mener du, Per? – Du var midt i noe.',
        'Klären: Hva mener du med det? – Forstår jeg deg riktig at …? – Kan du utdype det? (näher ausführen)',
        'Zusammenfassen: Hvis jeg skal oppsummere … – Vi er altså enige om at … – Da gjenstår bare … (Es bleibt nur …)',
        'Grammatik: «Hvis jeg får …», «Forstår jeg deg riktig at …» – Inversion in der Frage, Nebensatz mit at.'],
       table=(['Funktion', 'Ausdruck'], [['Wort ergreifen', 'Kan jeg få si noe?'], ['Unterbrechen', 'Unnskyld at jeg avbryter, men …'], ['Klären', 'Hva mener du med det?'], ['Nachfragen', 'Kan du utdype det?'], ['Zusammenfassen', 'Vi er altså enige om at …']]),
       ex=[('Unnskyld at jeg avbryter, men vi har bare ti minutter igjen.', 'Entschuldige, dass ich unterbreche, aber wir haben nur noch zehn Minuten.'), ('Forstår jeg deg riktig at du vil utsette prosjektet?', 'Verstehe ich dich richtig, dass du das Projekt verschieben willst?'), ('Vi er altså enige om å starte i mars.', 'Wir sind uns also einig, im März anzufangen.')],
       mistakes=[('Unnskyld for å avbryte.', 'Unnskyld at jeg avbryter.', 'Feste Wendung mit at.'), ('Hva betyr du?', 'Hva mener du?', 'mene = meinen; bety = bedeuten (Wort).'), ('Vi er enige om at starte.', 'Vi er enige om å starte.', 'om + Infinitiv mit å.')])
L.verb('avbryte', 'unterbrechen', 'avbryter', 'avbrøt', 'har avbrutt', 'Ikke avbryt meg!', 'Unterbrich mich nicht!')
L.verb('utdype', 'näher ausführen, vertiefen', 'utdyper', 'utdypet', 'har utdypet', 'Kan du utdype det litt?', 'Kannst du das etwas näher ausführen?')
L.verb('oppsummere', 'zusammenfassen', 'oppsummerer', 'oppsummerte', 'har oppsummert', 'La meg oppsummere.', 'Lass mich zusammenfassen.')
L.verb('legge til', 'hinzufügen', 'legger til', 'la til', 'har lagt til', 'Jeg vil gjerne legge til én ting.', 'Ich möchte gern eine Sache hinzufügen.')
L.verb('utsette', 'verschieben', 'utsetter', 'utsatte', 'har utsatt', 'Møtet er utsatt til fredag.', 'Die Besprechung ist auf Freitag verschoben.')
L.noun('møte', 'n', 'Besprechung, Sitzung', 'møtet', 'møter', 'møtene', 'Vi har møte klokka ni.', 'Wir haben um neun Uhr eine Besprechung.')
L.noun('dagsorden', 'm', 'Tagesordnung', 'dagsordenen', 'dagsordener', 'dagsordenene', 'Neste punkt på dagsordenen er budsjettet.', 'Der nächste Punkt auf der Tagesordnung ist das Budget.')
L.noun('kommentar', 'm', 'Kommentar', 'kommentaren', 'kommentarer', 'kommentarene', 'Takk for kommentaren.', 'Danke für den Kommentar.')
L.word('altså', 'also', 'adv', 'Vi møtes altså på fredag.', 'Wir treffen uns also am Freitag.')
L.verb('gjenstå', 'übrig bleiben', 'gjenstår', 'gjenstod', 'har gjenstått', 'Da gjenstår bare prisen.', 'Dann bleibt nur noch der Preis.')
L.examples([('Kan jeg få komme med en kommentar?', 'Darf ich einen Kommentar abgeben?'), ('Beklager, fortsett!', 'Entschuldigung, mach weiter!'),
            ('Hva mener du med «snart»?', 'Was meinst du mit «bald»?'), ('Hvis jeg skal oppsummere: Vi trenger mer tid og mer penger.', 'Wenn ich zusammenfassen soll: Wir brauchen mehr Zeit und mehr Geld.'), ('Da gjenstår bare å finne en dato.', 'Dann bleibt nur noch, ein Datum zu finden.')])
L.reading('Referat fra beboermøtet', [('Beboermøtet startet klokka sju med tolv beboere til stede.', 'Die Mieterversammlung begann um sieben Uhr mit zwölf anwesenden Bewohnern.'),
                                    ('Første punkt på dagsordenen var oppussing av trappeoppgangen.', 'Der erste Punkt auf der Tagesordnung war die Renovierung des Treppenhauses.'),
                                    ('Noen ville male med en gang, mens andre ville utsette det til neste år.', 'Einige wollten sofort streichen, während andere es auf nächstes Jahr verschieben wollten.'),
                                    ('Etter en lang diskusjon ble man enige om å hente inn tre tilbud.', 'Nach einer langen Diskussion einigte man sich darauf, drei Angebote einzuholen.'),
                                    ('Styreleder oppsummerte: Arbeidet starter i mai hvis prisen er under 50 000 kroner.', 'Der Vorstandsvorsitzende fasste zusammen: Die Arbeit beginnt im Mai, wenn der Preis unter 50 000 Kronen liegt.'),
                                    ('Det gjenstår å bestemme fargen.', 'Es bleibt noch, die Farbe zu bestimmen.')],
          [('Was war der erste Tagesordnungspunkt?', ['Renovierung des Treppenhauses', 'Die Miete', 'Der Garten'], 'Renovierung des Treppenhauses'),
           ('Worauf hat man sich geeinigt?', ['Drei Angebote einzuholen', 'Sofort zu streichen', 'Nichts zu tun'], 'Drei Angebote einzuholen'),
           ('Was ist noch offen?', ['Die Farbe', 'Der Preis', 'Das Datum'], 'Die Farbe')])
L.cw('Unnskyld at jeg ___, men vi må gå videre.', 'Entschuldige, dass ich unterbreche, aber wir müssen weitermachen.', ['avbryter', 'avbrøt', 'avbrutt'], 'avbryter', 'B1-diskusjon')
L.cw('Kan du ___ det litt?', 'Kannst du das etwas näher ausführen?', ['utdype', 'utsette', 'oppsummere'], 'utdype', 'B1-diskusjon')
L.cw('Hva ___ du med det?', 'Was meinst du damit?', ['mener', 'betyr', 'synes'], 'mener', 'B1-diskusjon')
L.cw('Møtet er ___ til neste uke.', 'Die Besprechung ist auf nächste Woche verschoben.', ['utsatt', 'avbrutt', 'utdypet'], 'utsatt', 'B1-diskusjon')
L.cw('Vi er ___ enige om datoen.', 'Wir sind uns also über das Datum einig.', ['altså', 'ikke sant', 'tvert imot'], 'altså', 'B1-diskusjon')
L.cw('Jeg vil gjerne legge ___ én ting.', 'Ich möchte gern eine Sache hinzufügen.', ['til', 'på', 'ved'], 'til', 'B1-diskusjon')
L.fix('Unnskyld for å avbryte, men …', 'Unnskyld at jeg avbryter, men …', 'grammar', 'Feste Wendung: Unnskyld at jeg …', 'B1-diskusjon')
L.fix('Hva betyr du med det?', 'Hva mener du med det?', 'word', 'mene = meinen (Person).', 'B1-diskusjon')
L.fix('Vi ble enige om at male trappen.', 'Vi ble enige om å male trappen.', 'grammar', 'om + å + Infinitiv.', 'B1-diskusjon')
L.vconj('avbryte – Präteritum', 'unregelmäßig', ['avbrøt'], 'B1-diskusjon')
L.vconj('legge til – Präteritum', 'unregelmäßig', ['la til'], 'B1-diskusjon')
L.tno('Darf ich etwas sagen?', ['Kan jeg få si noe?', 'Kan jeg si noe?', 'Får jeg si noe?'], 'B1-diskusjon')
L.tno('Verstehe ich dich richtig, dass du nicht kommst?', ['Forstår jeg deg riktig at du ikke kommer?'], 'B1-diskusjon')
L.tno('Lass mich zusammenfassen.', ['La meg oppsummere.'], 'B1-diskusjon')
L.tno('Entschuldigung, mach weiter!', ['Beklager, fortsett!', 'Unnskyld, fortsett!'], 'B1-diskusjon')
L.tde('Da gjenstår bare å finne en dato.', ['Dann bleibt nur noch, ein Datum zu finden.', 'Dann müssen wir nur noch ein Datum finden.'], 'B1-diskusjon')
L.word_in('Tagesordnung', 'dagsorden', None, 'B1-diskusjon')
L.word_in('zusammenfassen', 'oppsummere', None, 'B1-diskusjon')
L.word_in('verschieben', 'utsette', None, 'B1-diskusjon')
L.listen('Wie viele Bewohner waren da?', 'Beboermøtet startet klokka sju med tolv beboere til stede.', ['Zwölf', 'Sieben', 'Zwanzig'], 'Zwölf')
L.listen('Wann beginnt die Arbeit?', 'Arbeidet starter i mai hvis prisen er under 50 000 kroner.', ['Im Mai', 'Im März', 'Nächstes Jahr'], 'Im Mai')
L.dict('Unnskyld at jeg avbryter, men vi har bare ti minutter igjen.', 'Entschuldige, dass ich unterbreche, aber wir haben nur noch zehn Minuten.')
L.dict('Vi er altså enige om å starte i mars.', 'Wir sind uns also einig, im März anzufangen.')
L.retell('Fasse das Protokoll der Mieterversammlung mündlich oder schriftlich in 5–6 Sätzen zusammen. Benutze «oppsummere», «enige om», «utsette» und «gjenstå».',
          ['oppsummere', 'enige om', 'utsette', 'gjenstår'],
          'På beboermøtet var tolv beboere til stede. De diskuterte oppussing av trappeoppgangen. Noen ville male med en gang, andre ville utsette det. Til slutt ble de enige om å hente inn tre tilbud. Styrelederen oppsummerte at arbeidet starter i mai hvis det ikke blir for dyrt. Det gjenstår bare å bestemme fargen.',
          ['Wichtige Punkte vollständig.', 'Redemittel benutzt.'])
L.speak('Unnskyld at jeg avbryter, men kan du utdype det litt?', 'Entschuldige, dass ich unterbreche, aber kannst du das etwas näher ausführen?')
L.save()
