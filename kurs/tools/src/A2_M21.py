import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Wetter ----------------
L = Lesson('A2-M21-L01', 'Hvordan er været?',
           ['Über das Wetter sprechen', 'Einen Wetterbericht verstehen', 'Temperaturen angeben'], 'A2-M20-L03')
L.rule('A2-vaer', 'Wetter: «det» als formales Subjekt',
       ['Wetterverben brauchen «det»: Det regner. Det snør. Det blåser. (Es regnet / schneit / ist windig.) Det tordner og lyner. (Es donnert und blitzt.)',
        'Det er + Adjektiv: Det er kaldt / varmt / fint / overskyet (bewölkt) / tåkete (neblig) / glatt (glatt).',
        'Temperatur: Det er fem grader. Det er minus ti (grader). Det er tjue varmegrader / to kuldegrader.',
        'Wetterbericht: sol, regn, snø, vind, skyer; byger (Schauer), opphold (trockene Phasen), oppklarnende (aufklarend). Det blir sol i morgen. (Morgen wird es sonnig.)',
        'Auch bei Inversion bleibt «det»: I dag regner det. I morgen blir det kaldt.'],
       formula='(Zeit) + Verb + det …   |   Det + Verb …',
       table=(['Norwegisch', 'Deutsch'], [['Det regner.', 'Es regnet.'], ['Det snør.', 'Es schneit.'], ['Det blåser.', 'Es ist windig.'], ['Sola skinner.', 'Die Sonne scheint.'], ['Det er overskyet.', 'Es ist bewölkt.'], ['Det er minus fem.', 'Es ist minus fünf Grad.']]),
       ex=[('I dag regner det hele dagen.', 'Heute regnet es den ganzen Tag.'), ('I morgen blir det sol og fem grader.', 'Morgen gibt es Sonne und fünf Grad.'), ('Det er glatt på veiene.', 'Die Straßen sind glatt.')],
       mistakes=[('I dag det regner.', 'I dag regner det.', 'V2: Verb an zweiter Stelle, «det» danach.'), ('Er kaldt i dag.', 'Det er kaldt i dag.', '«det» darf nicht fehlen.'), ('Det er veldig vind.', 'Det blåser mye.', 'Wind: det blåser.')])
L.mass('vær', 'n', 'Wetter', 'Været er fint i dag.', 'Das Wetter ist heute schön.')
L.mass('regn', 'n', 'Regen', 'Det kommer mye regn i Bergen.', 'In Bergen kommt viel Regen.')
L.mass('snø', 'm', 'Schnee', 'Det ligger mye snø på fjellet.', 'Auf dem Berg liegt viel Schnee.')
L.mass('vind', 'm', 'Wind', 'Det er sterk vind ved kysten.', 'An der Küste ist starker Wind.')
L.noun('sky', 'm', 'Wolke', 'skyen', 'skyer', 'skyene', 'Det er mange skyer i dag.', 'Heute sind viele Wolken da.')
L.noun('grad', 'm', 'Grad', 'graden', 'grader', 'gradene', 'Det er tjue grader.', 'Es sind zwanzig Grad.')
L.noun('værmelding', 'm', 'Wetterbericht', 'værmeldingen', 'værmeldinger', 'værmeldingene', 'Har du sett værmeldingen?', 'Hast du den Wetterbericht gesehen?')
L.verb('regne', 'regnen', 'regner', 'regnet', 'har regnet', 'Det har regnet hele uka.', 'Es hat die ganze Woche geregnet.')
L.verb('snø', 'schneien', 'snør', 'snødde', 'har snødd', 'Det snødde i natt.', 'Es hat heute Nacht geschneit.')
L.verb('blåse', 'wehen, windig sein', 'blåser', 'blåste', 'har blåst', 'Det blåser kaldt fra nord.', 'Es weht kalt aus Norden.')
L.verb('skinne', 'scheinen', 'skinner', 'skinte', 'har skint', 'Sola skinner.', 'Die Sonne scheint.')
L.adj('overskyet', 'bewölkt', 'overskyet', 'overskyede', 'Det er overskyet hele dagen.', 'Es ist den ganzen Tag bewölkt.')
L.adj('glatt', 'glatt', 'glatt', 'glatte', 'Pass på, det er glatt!', 'Pass auf, es ist glatt!')
L.adj('tåkete', 'neblig', 'tåkete', 'tåkete', 'Det var tåkete i morges.', 'Heute Morgen war es neblig.')
L.examples([('Hvordan blir været i helgen?', 'Wie wird das Wetter am Wochenende?'), ('Det blir regnbyger på Vestlandet.', 'In Westnorwegen gibt es Regenschauer.'),
            ('I Tromsø var det minus femten grader i går.', 'In Tromsø waren es gestern minus fünfzehn Grad.'), ('Det finnes ikke dårlig vær, bare dårlige klær.', 'Es gibt kein schlechtes Wetter, nur schlechte Kleidung.'), ('Sola skinner, men det er kaldt.', 'Die Sonne scheint, aber es ist kalt.')])
L.reading('Værmeldingen for i morgen', [('Østlandet: Sol og opphold det meste av dagen. Mellom åtte og tolv grader.', 'Ostnorwegen: Sonne und trocken fast den ganzen Tag. Zwischen acht und zwölf Grad.'),
                                        ('Vestlandet: Regn, til tider kraftig. Frisk bris fra sørvest.', 'Westnorwegen: Regen, zeitweise stark. Frische Brise aus Südwest.'),
                                        ('Trøndelag: Skyet, noen byger. Rundt seks grader.', 'Trøndelag: Bewölkt, einige Schauer. Um sechs Grad.'),
                                        ('Nord-Norge: Snø i høyden og glatte veier. Ned mot minus tre.', 'Nordnorwegen: Schnee in höheren Lagen und glatte Straßen. Bis minus drei Grad.')],
          [('Wo wird es am schönsten?', ['Ostnorwegen', 'Westnorwegen', 'Nordnorwegen'], 'Ostnorwegen'),
           ('Wo sollte man vorsichtig Auto fahren?', ['Nordnorwegen', 'Ostnorwegen', 'Trøndelag'], 'Nordnorwegen'),
           ('Wie wird es in Westnorwegen?', ['Regnerisch und windig', 'Sonnig und warm', 'Schnee und Frost'], 'Regnerisch und windig')])
L.dialog('Tur i morgen?', 'Zwei Freunde planen einen Ausflug.', ('Lars', 'Mina'), [
    ('A', 'Skal vi gå på tur i morgen?', 'Sollen wir morgen wandern gehen?'),
    ('B', 'Gjerne, men hvordan blir været?', 'Gern, aber wie wird das Wetter?'),
    ('A', 'Værmeldingen sier sol om formiddagen og regn fra klokka tre.', 'Der Wetterbericht sagt Sonne am Vormittag und Regen ab drei Uhr.'),
    ('B', 'Da må vi starte tidlig. Hvor kaldt blir det?', 'Dann müssen wir früh starten. Wie kalt wird es?'),
    ('A', 'Rundt fem grader, og det blåser litt på toppen.', 'Um fünf Grad, und oben ist es etwas windig.'),
    ('B', 'Ok, jeg tar med ull og regnjakke.', 'Okay, ich nehme Wolle und eine Regenjacke mit.')])
L.cw('I dag ___ det.', 'Heute regnet es.', ['regner', 'regn', 'regne'], 'regner', 'A2-vaer')
L.cw('I morgen blir ___ kaldt.', 'Morgen wird es kalt.', ['det', 'den', 'han'], 'det', 'A2-vaer')
L.cw('Det ___ hele natta.', 'Es hat die ganze Nacht geschneit.', ['snødde', 'snødd', 'snør'], 'snødde', 'A2-vaer')
L.cw('Det er minus ti ___.', 'Es ist minus zehn Grad.', ['grader', 'grad', 'graden'], 'grader', 'A2-vaer')
L.cw('Sola ___, men det er kaldt.', 'Die Sonne scheint, aber es ist kalt.', ['skinner', 'skinte', 'skinn'], 'skinner', 'A2-vaer')
L.cw('Pass på, det er ___ på fortauet!', 'Pass auf, der Gehweg ist glatt!', ['glatt', 'glatte', 'tåke'], 'glatt', 'A2-vaer')
L.fix('I dag det regner mye.', 'I dag regner det mye.', 'order', 'V2: Nach «I dag» kommt das Verb, dann «det».', 'A2-vaer')
L.fix('Er veldig kaldt i dag.', 'Det er veldig kaldt i dag.', 'missing', 'Das formale Subjekt «det» fehlt.', 'A2-vaer')
L.build('Morgen wird es sonnig.', 'I morgen blir det sol .', ['det er'], 'A2-vaer')
L.tno('Es ist windig und bewölkt.', ['Det blåser og er overskyet.', 'Det blåser, og det er overskyet.'], 'A2-vaer')
L.tno('Wie wird das Wetter am Wochenende?', ['Hvordan blir været i helgen?', 'Hvordan blir været i helga?'], 'A2-vaer')
L.tno('Gestern hat es den ganzen Tag geregnet.', ['I går regnet det hele dagen.', 'Det regnet hele dagen i går.'], 'A2-vaer')
L.tde('Det finnes ikke dårlig vær, bare dårlige klær.', ['Es gibt kein schlechtes Wetter, nur schlechte Kleidung.'], 'A2-vaer')
L.tense('Det snør i fjellet.', 'Perfektum', ['Det har snødd i fjellet.'], 'A2-vaer')
L.word_in('Wetterbericht', 'værmelding', None, 'A2-vaer')
L.word_in('bewölkt', 'overskyet', None, 'A2-vaer')
L.listen('Wann soll es regnen?', 'Værmeldingen sier sol om formiddagen og regn fra klokka tre.', ['Ab 15 Uhr', 'Am Vormittag', 'Die ganze Nacht'], 'Ab 15 Uhr')
L.listen('Was nimmt Mina mit?', 'Ok, jeg tar med ull og regnjakke.', ['Wolle und eine Regenjacke', 'Einen Regenschirm', 'Sonnencreme'], 'Wolle und eine Regenjacke')
L.dict('Det blåser kaldt fra nord.', 'Es weht kalt aus Norden.')
L.dict('I morgen blir det sol og fem grader.', 'Morgen gibt es Sonne und fünf Grad.')
L.describe('Beschreibe das Wetter heute dort, wo du bist, und wie es morgen werden soll (4–5 Sätze).',
           ['i dag', 'det er … grader', 'det regner / snør / blåser', 'i morgen blir det'],
           'I dag er det overskyet og ganske kaldt, bare tre grader. Det blåser litt fra nord. I morges var det tåkete og glatt på veiene. I morgen blir det sol, men fortsatt kaldt. Jeg skal ta på meg varme klær.',
           ['«det» als Subjekt.', 'V2 nach Zeitangaben.'])
L.speak('I dag regner det, men i morgen blir det sol.', 'Heute regnet es, aber morgen wird es sonnig.')
L.save()

# ---------------- L02 Jahreszeiten ----------------
L = Lesson('A2-M21-L02', 'Årstidene i Norge',
           ['Über die Jahreszeiten sprechen', '«om vinteren» und «i vinter» unterscheiden', 'Typische norwegische Jahreszeit-Aktivitäten beschreiben'], 'A2-M21-L01')
L.rule('A2-aarstid', 'Jahreszeiten: om vinteren / i vinter / i fjor vinter',
       ['Jahreszeiten: vår (Frühling), sommer, høst (Herbst), vinter – alle maskulin: våren, sommeren, høsten, vinteren.',
        'Regelmäßig/immer: om + bestimmte Form: om vinteren (im Winter, jeden Winter), om sommeren.',
        'Diese Jahreszeit (jetzt / kommend): i + unbestimmte Form: i vinter (diesen Winter), i sommer.',
        'Vergangen: i fjor sommer (letzten Sommer), forrige vinter. Kommend: neste vår, til sommeren (kommenden Sommer).',
        'Genauso bei Tageszeiten: om morgenen (morgens, immer) – i morgen (morgen), i morges (heute früh).'],
       table=(['Bedeutung', 'Form', 'Beispiel'], [['jedes Jahr', 'om + bestimmt', 'Om vinteren går vi på ski.'], ['dieses Jahr', 'i + unbestimmt', 'I vinter skal vi til Lillehammer.'], ['letztes Jahr', 'i fjor + unbestimmt', 'I fjor sommer var vi i Lofoten.']]),
       ex=[('Om sommeren er det lyst hele natta i Nord-Norge.', 'Im Sommer ist es in Nordnorwegen die ganze Nacht hell.'), ('I sommer skal vi til Lofoten.', 'Diesen Sommer fahren wir auf die Lofoten.'), ('I fjor høst regnet det nesten hver dag.', 'Letzten Herbst hat es fast jeden Tag geregnet.')],
       mistakes=[('Om vinter går vi på ski.', 'Om vinteren går vi på ski.', 'om + bestimmte Form.'), ('I vinteren skal vi til Tromsø.', 'I vinter skal vi til Tromsø.', 'i + unbestimmte Form für «diesen Winter».')])
L.noun('vår', 'm', 'Frühling', 'våren', 'vårer', 'vårene', 'Om våren blir dagene lengre.', 'Im Frühling werden die Tage länger.')
L.noun('høst', 'm', 'Herbst', 'høsten', 'høster', 'høstene', 'Høsten er fin i Norge.', 'Der Herbst ist schön in Norwegen.')
L.noun('årstid', 'm', 'Jahreszeit', 'årstiden', 'årstider', 'årstidene', 'Hvilken årstid liker du best?', 'Welche Jahreszeit magst du am liebsten?')
L.mass('mørketid', 'm', 'Polarnacht, dunkle Zeit', 'I mørketida er sola borte i flere uker.', 'In der Polarnacht ist die Sonne mehrere Wochen weg.')
L.mass('midnattssol', 'm', 'Mitternachtssonne', 'Vi så midnattssola i Bodø.', 'Wir haben in Bodø die Mitternachtssonne gesehen.')
L.noun('nordlys', 'n', 'Nordlicht', 'nordlyset', 'nordlys', 'nordlysene', 'I går kveld så vi nordlyset.', 'Gestern Abend haben wir das Nordlicht gesehen.')
L.noun('blad', 'n', 'Blatt', 'bladet', 'blader', 'bladene', 'Om høsten blir bladene gule og røde.', 'Im Herbst werden die Blätter gelb und rot.')
L.adj('lys', 'hell', 'lyst', 'lyse', 'Det er lyst til klokka elleve om kvelden.', 'Es ist bis elf Uhr abends hell.')
L.adj('mørk', 'dunkel', 'mørkt', 'mørke', 'Om vinteren er det mørkt klokka fire.', 'Im Winter ist es um vier Uhr dunkel.')
L.verb('smelte', 'schmelzen', 'smelter', 'smeltet', 'har smeltet', 'Snøen smelter i april.', 'Der Schnee schmilzt im April.')
L.examples([('Hvilken årstid liker du best, og hvorfor?', 'Welche Jahreszeit magst du am liebsten, und warum?'), ('Om høsten plukker vi bær og sopp.', 'Im Herbst sammeln wir Beeren und Pilze.'),
            ('I vinter har det vært uvanlig lite snø.', 'Diesen Winter gab es ungewöhnlich wenig Schnee.'), ('Om våren smelter snøen, og elvene blir store.', 'Im Frühling schmilzt der Schnee, und die Flüsse werden groß.'), ('Til sommeren skal vi leie en hytte.', 'Kommenden Sommer mieten wir eine Hütte.')])
L.reading('Et år i Tromsø', [('Om vinteren er det mørketid i Tromsø. Fra slutten av november til midten av januar kommer ikke sola over horisonten.', 'Im Winter ist in Tromsø Polarnacht. Von Ende November bis Mitte Januar kommt die Sonne nicht über den Horizont.'),
                             ('Men det er ikke helt mørkt: snøen lyser, og ofte ser man nordlys.', 'Aber es ist nicht ganz dunkel: Der Schnee leuchtet, und oft sieht man Nordlicht.'),
                             ('Om sommeren er det motsatt. Fra mai til juli går sola aldri ned.', 'Im Sommer ist es umgekehrt. Von Mai bis Juli geht die Sonne nie unter.'),
                             ('Mange har problemer med å sove, så de har mørke gardiner på soverommet.', 'Viele haben Probleme beim Schlafen, deshalb haben sie dunkle Vorhänge im Schlafzimmer.')],
          [('Wann gibt es in Tromsø keine Sonne?', ['Ende November bis Mitte Januar', 'Mai bis Juli', 'Den ganzen Winter von Oktober bis April'], 'Ende November bis Mitte Januar'),
           ('Warum ist es in der Polarnacht nicht ganz dunkel?', ['Der Schnee leuchtet und es gibt Nordlicht.', 'Die Straßenlampen sind sehr hell.', 'Die Sonne scheint mittags kurz.'], 'Der Schnee leuchtet und es gibt Nordlicht.'),
           ('Wozu haben viele dunkle Vorhänge?', ['Um im Sommer schlafen zu können', 'Gegen die Kälte', 'Für das Nordlicht'], 'Um im Sommer schlafen zu können')])
L.cw('___ vinteren går vi på ski hver helg.', 'Im Winter fahren wir jedes Wochenende Ski.', ['Om', 'I', 'På'], 'Om', 'A2-aarstid')
L.cw('I ___ skal vi til Lofoten.', 'Diesen Sommer fahren wir auf die Lofoten.', ['sommer', 'sommeren', 'somrene'], 'sommer', 'A2-aarstid')
L.cw('Om ___ blir bladene røde.', 'Im Herbst werden die Blätter rot.', ['høsten', 'høst', 'høster'], 'høsten', 'A2-aarstid')
L.cw('I ___ sommer var vi i Bergen.', 'Letzten Sommer waren wir in Bergen.', ['fjor', 'forrige', 'går'], 'fjor', 'A2-aarstid')
L.cw('Om vinteren er det ___ klokka fire.', 'Im Winter ist es um vier dunkel.', ['mørkt', 'mørk', 'mørke'], 'mørkt', 'A2-aarstid')
L.pick('«i vinter» bedeutet …', ['diesen Winter', 'jeden Winter', 'letzten Winter'], 'diesen Winter', prompt='Bedeutung', rule='A2-aarstid')
L.pick('«om sommeren» bedeutet …', ['im Sommer (immer, regelmäßig)', 'diesen Sommer', 'nächsten Sommer'], 'im Sommer (immer, regelmäßig)', prompt='Bedeutung', rule='A2-aarstid')
L.fix('Om vinter er det kaldt i Norge.', 'Om vinteren er det kaldt i Norge.', 'form', 'om + bestimmte Form.', 'A2-aarstid')
L.fix('I sommeren skal vi til Spania.', 'I sommer skal vi til Spania.', 'form', 'i + unbestimmte Form = diesen Sommer.', 'A2-aarstid')
L.tno('Im Frühling schmilzt der Schnee.', 'Om våren smelter snøen.', 'A2-aarstid')
L.tno('Letzten Herbst hat es viel geregnet.', ['I fjor høst regnet det mye.', 'I fjor høst regnet det veldig mye.'], 'A2-aarstid')
L.tno('Welche Jahreszeit magst du am liebsten?', 'Hvilken årstid liker du best?', 'A2-aarstid')
L.tde('Om sommeren er det lyst hele natta i Nord-Norge.', ['Im Sommer ist es in Nordnorwegen die ganze Nacht hell.'], 'A2-aarstid')
L.nform('blad', 'unbestimmt Plural', ['blader'], 'A2-aarstid')
L.word_in('Nordlicht', 'nordlys', None, 'A2-aarstid')
L.word_in('Jahreszeit', 'årstid', None, 'A2-aarstid')
L.listen('Wann geht die Sonne in Tromsø nie unter?', 'Fra mai til juli går sola aldri ned.', ['Von Mai bis Juli', 'Von November bis Januar', 'Nur im Juni'], 'Von Mai bis Juli')
L.listen('Was machen die Leute im Herbst?', 'Om høsten plukker vi bær og sopp.', ['Beeren und Pilze sammeln', 'Ski fahren', 'Baden gehen'], 'Beeren und Pilze sammeln')
L.dict('Om vinteren er det mørkt klokka fire.', 'Im Winter ist es um vier Uhr dunkel.')
L.dict('I fjor sommer var vi i Lofoten.', 'Letzten Sommer waren wir auf den Lofoten.')
L.open('Welche Jahreszeit magst du am liebsten? Schreibe 5–6 Sätze: was man in dieser Jahreszeit macht (om …) und was du diesen Winter/Sommer planst (i …).',
       ['jeg liker best', 'om sommeren / om vinteren', 'i sommer / i vinter skal jeg', 'fordi'],
       'Jeg liker vinteren best. Om vinteren går jeg på ski i skogen hver søndag. Jeg liker snøen og den friske lufta. Det er mørkt mye av dagen, men det er koselig med lys og stearinlys. I vinter skal jeg til Tromsø for å se nordlyset. I fjor vinter var det for lite snø.',
       ['om + bestimmt / i + unbestimmt richtig.', 'Begründung mit fordi.'])
L.speak('Om vinteren går vi på ski, og i sommer skal vi til Lofoten.', 'Im Winter fahren wir Ski, und diesen Sommer fahren wir auf die Lofoten.')
L.save()

# ---------------- L03 Natur und Friluftsliv ----------------
L = Lesson('A2-M21-L03', 'Ut i naturen: friluftsliv',
           ['Landschaft und Natur beschreiben', 'Das Jedermannsrecht (allemannsretten) verstehen', 'Ratschläge mit «bør» und «burde» geben'], 'A2-M21-L02')
L.rule('A2-bor', 'Ratschläge: bør, burde, lønner seg',
       ['bør (sollte) = Ratschlag, Empfehlung: Du bør ta med ekstra klær. Präteritum: burde.',
        'burde auch als höflicher/vager Rat: Du burde sove mer. (Du solltest mehr schlafen.)',
        'Det lønner seg å … (Es lohnt sich, …): Det lønner seg å starte tidlig.',
        'Wie alle Modalverben: bør + Infinitiv ohne å. Verneinung: Du bør ikke gå alene.'],
       formula='Subjekt + bør (ikke) + Infinitiv',
       ex=[('Du bør sjekke værmeldingen før turen.', 'Du solltest vor der Tour den Wetterbericht prüfen.'), ('Man bør ikke gå alene på fjellet.', 'Man sollte nicht allein in die Berge gehen.'), ('Det lønner seg å ha god sko.', 'Es lohnt sich, gute Schuhe zu haben.')],
       mistakes=[('Du bør å ta med vann.', 'Du bør ta med vann.', 'Nach Modalverben kein «å».'), ('Du bør ta ikke med hunden.', 'Du bør ikke ta med hunden.', '«ikke» direkt nach dem Modalverb.')])
L.text('Allemannsretten (Jedermannsrecht)', ['In Norwegen darf jeder frei in der Natur wandern, auch auf privatem Land außerhalb von Gärten und Feldern (utmark).',
                                              'Man darf bis zu zwei Nächte an einem Ort zelten, mindestens 150 Meter vom nächsten Haus entfernt.',
                                              'Man darf Beeren, Pilze und Blumen pflücken. Vom 15. April bis 15. September ist offenes Feuer in der Nähe von Wäldern verboten.',
                                              'Wichtig: «Ta med deg søppelet ditt» – den eigenen Müll wieder mitnehmen.'])
L.noun('fjell', 'n', 'Berg, Gebirge', 'fjellet', 'fjell', 'fjellene', 'Vi gikk på fjellet i helgen.', 'Wir waren am Wochenende in den Bergen.')
L.noun('skog', 'm', 'Wald', 'skogen', 'skoger', 'skogene', 'Vi bor like ved skogen.', 'Wir wohnen direkt am Wald.')
L.noun('innsjø', 'm', 'See', 'innsjøen', 'innsjøer', 'innsjøene', 'Vi badet i innsjøen.', 'Wir haben im See gebadet.')
L.noun('elv', 'm', 'Fluss', 'elva', 'elver', 'elvene', 'Elva er stor om våren.', 'Der Fluss ist im Frühling groß.', defSgAlt='elven')
L.noun('fjord', 'm', 'Fjord', 'fjorden', 'fjorder', 'fjordene', 'Hytta ligger ved fjorden.', 'Die Hütte liegt am Fjord.')
L.noun('telt', 'n', 'Zelt', 'teltet', 'telt', 'teltene', 'Vi sov i telt.', 'Wir haben im Zelt geschlafen.')
L.noun('sti', 'm', 'Pfad, Wanderweg', 'stien', 'stier', 'stiene', 'Følg den merkede stien.', 'Folge dem markierten Weg.')
L.noun('topp', 'm', 'Gipfel', 'toppen', 'topper', 'toppene', 'Utsikten fra toppen er fantastisk.', 'Die Aussicht vom Gipfel ist fantastisch.')
L.mass('friluftsliv', 'n', 'Leben im Freien, Outdoor', 'Friluftsliv er viktig for mange nordmenn.', 'Das Leben im Freien ist für viele Norweger wichtig.')
L.verb('telte', 'zelten', 'telter', 'teltet', 'har teltet', 'Vi teltet ved innsjøen.', 'Wir haben am See gezeltet.')
L.verb('plukke', 'pflücken, sammeln', 'plukker', 'plukket', 'har plukket', 'Vi plukket blåbær.', 'Wir haben Blaubeeren gepflückt.')
L.phrase('bør', 'sollte (Rat)', 'Du bør hvile litt.', 'Du solltest dich etwas ausruhen.')
L.phrase('det lønner seg å', 'es lohnt sich zu', 'Det lønner seg å bestille tidlig.', 'Es lohnt sich, früh zu buchen.')
L.examples([('Fra toppen kunne vi se fjorden og alle fjellene.', 'Vom Gipfel konnten wir den Fjord und alle Berge sehen.'), ('Du bør alltid ta med kart og kompass.', 'Du solltest immer Karte und Kompass mitnehmen.'),
            ('Det er ikke lov å tenne bål i skogen om sommeren.', 'Im Sommer darf man im Wald kein Feuer machen.'), ('Ut på tur, aldri sur!', 'Raus auf Tour, nie schlecht gelaunt! (Sprichwort)'), ('Vi gikk fire timer og kom fram til hytta før det ble mørkt.', 'Wir sind vier Stunden gegangen und kamen an der Hütte an, bevor es dunkel wurde.')])
L.dialog('Råd før fjellturen', 'Ein Neuling fragt eine erfahrene Wanderin.', ('Ben', 'Siri'), [
    ('A', 'Jeg skal gå til Preikestolen på lørdag. Har du noen råd?', 'Ich gehe am Samstag zum Preikestolen. Hast du Tipps?'),
    ('B', 'Du bør starte tidlig, for det kommer mange turister.', 'Du solltest früh starten, denn es kommen viele Touristen.'),
    ('A', 'Hva bør jeg ta med?', 'Was sollte ich mitnehmen?'),
    ('B', 'Gode sko, vann, mat og en varm genser. Det kan bli kaldt på toppen.', 'Gute Schuhe, Wasser, Essen und einen warmen Pullover. Oben kann es kalt werden.'),
    ('A', 'Kan jeg telte der oppe?', 'Kann ich dort oben zelten?'),
    ('B', 'Ja, det er lov, men du må ta med deg søppelet ditt.', 'Ja, das ist erlaubt, aber du musst deinen Müll mitnehmen.')])
L.cw('Du ___ ta med ekstra klær.', 'Du solltest zusätzliche Kleidung mitnehmen.', ['bør', 'bør å', 'børe'], 'bør', 'A2-bor')
L.cw('Man bør ___ gå alene på fjellet.', 'Man sollte nicht allein in die Berge gehen.', ['ikke', 'ingen', 'ikke å'], 'ikke', 'A2-bor')
L.cw('Det lønner seg ___ starte tidlig.', 'Es lohnt sich, früh zu starten.', ['å', '–', 'og'], 'å', 'A2-bor')
L.cw('Vi badet i ___.', 'Wir haben im See gebadet.', ['innsjøen', 'innsjø', 'innsjøer'], 'innsjøen', 'A2-bor')
L.cw('Følg den merkede ___.', 'Folge dem markierten Weg.', ['stien', 'sti', 'stier'], 'stien', 'A2-bor')
L.fix('Du bør å sjekke værmeldingen.', 'Du bør sjekke værmeldingen.', 'extra', 'Nach «bør» steht der Infinitiv ohne «å».', 'A2-bor')
L.fix('Du bør gå ikke alene.', 'Du bør ikke gå alene.', 'order', '«ikke» steht direkt nach dem Modalverb.', 'A2-bor')
L.mq('Du sover for lite.', ['Du bør sove mer.', 'Du burde sove mer.'], 'Gib einen Rat mit «bør».', 'Rat geben', 'A2-bor')
L.pick('Wie lange darf man nach dem Jedermannsrecht an einem Ort zelten?', ['Zwei Nächte', 'Eine Woche', 'Gar nicht'], 'Zwei Nächte', prompt='Landeskunde', rule='A2-bor')
L.pick('Was ist im Sommer im Wald verboten?', ['Offenes Feuer', 'Beeren pflücken', 'Wandern'], 'Offenes Feuer', prompt='Landeskunde', rule='A2-bor')
L.tno('Du solltest immer eine Karte mitnehmen.', ['Du bør alltid ta med kart.', 'Du bør alltid ta med et kart.', 'Du bør alltid ta med deg kart.'], 'A2-bor')
L.tno('Die Aussicht vom Gipfel ist fantastisch.', 'Utsikten fra toppen er fantastisk.', 'A2-bor')
L.tno('Wir haben am See gezeltet.', ['Vi teltet ved innsjøen.', 'Vi teltet ved sjøen.'], 'A2-bor')
L.tde('Det er ikke lov å tenne bål i skogen om sommeren.', ['Im Sommer darf man im Wald kein Feuer machen.', 'Im Sommer ist es verboten, im Wald ein Feuer anzuzünden.'], 'A2-bor')
L.word_in('Wald', 'skog', None, 'A2-bor')
L.word_in('Gipfel', 'topp', None, 'A2-bor')
L.word_in('Zelt', 'telt', None, 'A2-bor')
L.listen('Warum soll Ben früh starten?', 'Du bør starte tidlig, for det kommer mange turister.', ['Es kommen viele Touristen.', 'Es wird früh dunkel.', 'Am Nachmittag regnet es.'], 'Es kommen viele Touristen.')
L.listen('Was ist beim Zelten wichtig?', 'Ja, det er lov, men du må ta med deg søppelet ditt.', ['Den Müll mitnehmen', 'Eine Genehmigung haben', 'Weit weg vom Wasser zelten'], 'Den Müll mitnehmen')
L.dict('Du bør alltid ta med kart og kompass.', 'Du solltest immer Karte und Kompass mitnehmen.')
L.dict('Hytta ligger ved fjorden.', 'Die Hütte liegt am Fjord.')
L.message('Ein Freund aus Deutschland will im Juli in Norwegen wandern. Schreibe ihm eine Nachricht mit mindestens vier Ratschlägen (bør, det lønner seg å, ikke glem …).',
          ['du bør', 'du bør ikke', 'det lønner seg å', 'allemannsretten'],
          'Hei Tom! Så gøy at du kommer! Du bør ta med gode fjellsko og regntøy, for været skifter fort. Det lønner seg å starte turene tidlig. Du bør ikke gå alene på store fjell. Etter allemannsretten kan du telte nesten overalt, men du bør ta med deg søppelet ditt. Ikke glem myggmiddel! Hilsen Erik',
          ['Mindestens vier Ratschläge.', 'bør ohne å.'], minWords=40)
L.speak('Du bør starte tidlig og ta med en varm genser.', 'Du solltest früh starten und einen warmen Pullover mitnehmen.')
L.save()
