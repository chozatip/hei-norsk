import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Unpersönliches Passiv ----------------
L = Lesson('B2-M08-L01', 'Det sies at …: unpersönliches Passiv',
           ['Unpersönliche Passivkonstruktionen mit «det» verwenden', 'Die Konstruktion «Han sies å være …» verstehen und bilden', 'Distanz und Objektivität in Sachtexten ausdrücken'], 'B2-M07-L03')
L.rule('B2-upersonlig-passiv', 'Unpersönliches Passiv',
       ['«det» + s-Passiv eines Verbs des Sagens/Denkens: Det sies at … (Man sagt, dass …), Det antas at … (Es wird angenommen, dass …), Det forventes at … (Es wird erwartet, dass …), Det hevdes at … (Es wird behauptet, dass …).',
        'Persönliche Variante mit Infinitiv: Han sies å være rik. (Er soll reich sein.) – Prisene forventes å stige. (Es wird erwartet, dass die Preise steigen.) – Hun regnes som en av de beste.',
        'Mit Perfekt-Infinitiv: Bygningen antas å ha blitt bygget på 1600-tallet. (Das Gebäude wurde vermutlich im 17. Jh. gebaut.)',
        'Passiv ohne Subjekt für Tätigkeiten: Det ble danset og sunget hele natta. (Es wurde die ganze Nacht getanzt und gesungen.) – Her røykes det ikke. (Hier wird nicht geraucht.)',
        'Stil: typisch für Nachrichten und Fachtexte – der Schreiber nennt keine Quelle und nimmt Abstand.'],
       table=(['Konstruktion', 'Beispiel', 'Deutsch'], [['Det + s-Passiv + at', 'Det antas at 200 omkom.', 'Es wird angenommen, dass 200 starben.'], ['Subjekt + s-Passiv + å', 'Hun sies å være syk.', 'Sie soll krank sein.'], ['… å ha + Partizip', 'Huset antas å ha brent ned.', 'Das Haus ist vermutlich abgebrannt.'], ['Det ble + Partizip', 'Det ble danset.', 'Es wurde getanzt.'], ['Her + s-Passiv + det', 'Her snakkes det norsk.', 'Hier wird Norwegisch gesprochen.']]),
       ex=[('Det forventes at renten går ned i høst.', 'Es wird erwartet, dass der Zins im Herbst sinkt.'),
           ('Maleriet antas å være over 300 år gammelt.', 'Das Gemälde ist vermutlich über 300 Jahre alt.'),
           ('Det ble spist, drukket og ledd til langt på natt.', 'Es wurde bis spät in die Nacht gegessen, getrunken und gelacht.')],
       mistakes=[('Han sies at han er rik.', 'Han sies å være rik.', 'Entweder «Det sies at …» oder «… sies å …».'), ('Det sier at prisene stiger.', 'Det sies at prisene stiger.', 's-Passiv: sies.')])
L.verb('hevde', 'behaupten', 'hevder', 'hevdet', 'har hevdet', 'Han hevder at han er uskyldig.', 'Er behauptet, unschuldig zu sein.')
L.verb('forvente', 'erwarten', 'forventer', 'forventet', 'har forventet', 'Vi forventer mange gjester.', 'Wir erwarten viele Gäste.')
L.verb('regne som', 'betrachten als', 'regner som', 'regnet som', 'har regnet som', 'Hun regnes som en av de beste.', 'Sie gilt als eine der Besten.')
L.verb('anslå', 'schätzen (Menge)', 'anslår', 'anslo', 'har anslått', 'Skadene anslås til ti millioner.', 'Die Schäden werden auf zehn Millionen geschätzt.')
L.noun('rente', 'm', 'Zins', 'renten', 'renter', 'rentene', 'Renten er høy nå.', 'Der Zins ist jetzt hoch.')
L.noun('maleri', 'n', 'Gemälde', 'maleriet', 'malerier', 'maleriene', 'Maleriet henger i Nasjonalmuseet.', 'Das Gemälde hängt im Nationalmuseum.')
L.noun('kilde', 'm', 'Quelle', 'kilden', 'kilder', 'kildene', 'Hvem er kilden?', 'Wer ist die Quelle?')
L.adj('uskyldig', 'unschuldig', 'uskyldig', 'uskyldige', 'Han ble funnet uskyldig.', 'Er wurde für unschuldig befunden.')
L.phrase('det sies at', 'man sagt, dass', 'Det sies at vinteren blir kald.', 'Man sagt, dass der Winter kalt wird.')
L.phrase('langt på natt', 'bis spät in die Nacht', 'Vi satt oppe til langt på natt.', 'Wir saßen bis spät in die Nacht auf.')
L.examples([('Det hevdes at politikeren visste om saken.', 'Es wird behauptet, dass der Politiker von der Sache wusste.'),
            ('Skadene anslås til flere millioner kroner.', 'Die Schäden werden auf mehrere Millionen Kronen geschätzt.'),
            ('Han regnes som Norges beste skiløper.', 'Er gilt als Norwegens bester Skiläufer.'),
            ('Her snakkes det både norsk og engelsk.', 'Hier wird sowohl Norwegisch als auch Englisch gesprochen.'),
            ('Det ble jobbet hele helgen for å bli ferdig.', 'Es wurde das ganze Wochenende gearbeitet, um fertig zu werden.')])
L.reading('Funn på loftet', [('Et maleri som ble funnet på et loft i Drammen, antas å være laget av Hans Gude.', 'Ein Gemälde, das auf einem Dachboden in Drammen gefunden wurde, stammt vermutlich von Hans Gude.'),
                             ('Bildet sies å ha hengt i en bondestue i over hundre år.', 'Das Bild soll über hundert Jahre in einer Bauernstube gehangen haben.'),
                             ('Det anslås at maleriet kan selges for over to millioner kroner.', 'Es wird geschätzt, dass das Gemälde für über zwei Millionen Kronen verkauft werden kann.'),
                             ('Eksperter ved Nasjonalmuseet forventes å gi svar i løpet av våren.', 'Von Experten des Nationalmuseums wird im Laufe des Frühjahrs eine Antwort erwartet.'),
                             ('Familien som fant bildet, ønsker ikke å stå fram.', 'Die Familie, die das Bild fand, möchte nicht an die Öffentlichkeit treten.')],
          [('Wo wurde das Bild gefunden?', ['Auf einem Dachboden in Drammen', 'In einem Museum', 'In einer Kirche'], 'Auf einem Dachboden in Drammen'),
           ('Wie viel könnte das Bild wert sein?', ['Über zwei Millionen Kronen', 'Zweihunderttausend Kronen', 'Zwanzig Millionen'], 'Über zwei Millionen Kronen'),
           ('Ist sicher, dass es von Gude stammt?', ['Nein, es wird nur angenommen.', 'Ja, ganz sicher.', 'Nein, es ist eine Fälschung.'], 'Nein, es wird nur angenommen.')])
L.cw('Det ___ at prisene stiger.', 'Man sagt, dass die Preise steigen.', ['sies', 'sier', 'sagt'], 'sies', 'B2-upersonlig-passiv')
L.cw('Han sies ___ være rik.', 'Er soll reich sein.', ['å', 'at', 'og'], 'å', 'B2-upersonlig-passiv')
L.cw('Det ___ at renten går ned.', 'Es wird erwartet, dass der Zins sinkt.', ['forventes', 'forventer', 'forventet seg'], 'forventes', 'B2-upersonlig-passiv')
L.cw('Hun ___ som en av de beste.', 'Sie gilt als eine der Besten.', ['regnes', 'regner', 'regnet seg'], 'regnes', 'B2-upersonlig-passiv')
L.cw('Det ble ___ hele natta.', 'Es wurde die ganze Nacht getanzt.', ['danset', 'danse', 'danser'], 'danset', 'B2-upersonlig-passiv')
L.cw('Her ___ det ikke.', 'Hier wird nicht geraucht.', ['røykes', 'røyker', 'røykt'], 'røykes', 'B2-upersonlig-passiv')
L.mq('Folk sier at han er millionær.', ['Det sies at han er millionær.', 'Han sies å være millionær.'], 'Forme ins unpersönliche Passiv um.', 'Passiv', 'B2-upersonlig-passiv')
L.mq('Man antar at huset er fra 1700-tallet.', ['Det antas at huset er fra 1700-tallet.', 'Huset antas å være fra 1700-tallet.'], 'Forme ins unpersönliche Passiv um.', 'Passiv', 'B2-upersonlig-passiv')
L.mq('Eksperter forventer at prisene stiger.', ['Det forventes at prisene stiger.', 'Prisene forventes å stige.'], 'Forme ins unpersönliche Passiv um.', 'Passiv', 'B2-upersonlig-passiv')
L.fix('Han sies at han er syk.', ['Han sies å være syk.', 'Det sies at han er syk.'], 'grammar', 'Konstruktion mischen nicht.', 'B2-upersonlig-passiv')
L.fix('Det antar at 50 personer var der.', 'Det antas at 50 personer var der.', 'form', 's-Passiv: antas.', 'B2-upersonlig-passiv')
L.fix('Huset antas å har brent.', 'Huset antas å ha brent.', 'form', 'å + Infinitiv: ha.', 'B2-upersonlig-passiv')
L.tno('Er gilt als Norwegens bester Skiläufer.', ['Han regnes som Norges beste skiløper.'], 'B2-upersonlig-passiv')
L.tno('Hier wird Norwegisch gesprochen.', ['Her snakkes det norsk.', 'Her snakker vi norsk.'], 'B2-upersonlig-passiv')
L.tno('Es wird behauptet, dass er unschuldig ist.', ['Det hevdes at han er uskyldig.'], 'B2-upersonlig-passiv')
L.tde('Skadene anslås til flere millioner kroner.', ['Die Schäden werden auf mehrere Millionen Kronen geschätzt.'], 'B2-upersonlig-passiv')
L.word_in('behaupten', 'hevde', None, 'B2-upersonlig-passiv')
L.word_in('Quelle', 'kilde', None, 'B2-upersonlig-passiv')
L.word_in('Gemälde', 'maleri', None, 'B2-upersonlig-passiv')
L.listen('Von wem stammt das Bild vermutlich?', 'Maleriet antas å være laget av Hans Gude.', ['Von Hans Gude', 'Von Edvard Munch', 'Von einem Bauern'], 'Von Hans Gude')
L.listen('Wann wird eine Antwort erwartet?', 'Eksperter forventes å gi svar i løpet av våren.', ['Im Frühjahr', 'Im Herbst', 'Morgen'], 'Im Frühjahr')
L.dict('Det forventes at renten går ned i høst.', 'Es wird erwartet, dass der Zins im Herbst sinkt.')
L.dict('Han sies å være en av landets rikeste menn.', 'Er soll einer der reichsten Männer des Landes sein.')
L.message('Schreibe eine kurze Nachrichtenmeldung (50–70 Wörter) über ein Gerücht oder einen unsicheren Fund. Benutze mindestens drei unpersönliche Passivkonstruktionen (det sies/antas/forventes at …, … sies/antas å …).',
          ['det antas at', 'sies å', 'forventes å', 'anslås til'],
          'En gammel skipsvrak er funnet utenfor Bergen. Skipet antas å være et handelsskip fra 1600-tallet. Det sies at det hadde sølv om bord da det sank i en storm. Verdien av lasten anslås til flere millioner kroner. Dykkere forventes å undersøke vraket nærmere i sommer. Det hevdes også at flere vrak kan ligge i samme område.',
          ['Drei unpersönliche Passivformen.', 'Nachrichtenstil.'], minWords=50)
L.speak('Det sies at han er rik, men det antas at han har mye gjeld.', 'Man sagt, er sei reich, aber es wird angenommen, dass er viele Schulden hat.')
L.save()

# ---------------- L02 få + Partizip, la + Infinitiv ----------------
L = Lesson('B2-M08-L02', 'Få bilen reparert: etwas machen lassen',
           ['Kausative Konstruktionen mit «få» + Partizip bilden', '«la» + Infinitiv für «lassen» verwenden', 'Unterschied zwischen «få gjort» und «la gjøre» verstehen'], 'B2-M08-L01')
L.rule('B2-kausativ', 'Etwas machen lassen: få og la',
       ['få + Objekt + Partizip: Jemand anderes erledigt etwas für mich (oder ich schaffe es endlich): Jeg må få reparert bilen. (Ich muss das Auto reparieren lassen.) – Vi fikk malt huset i fjor.',
        'Wortstellung: Objekt kann vor oder nach dem Partizip stehen: få bilen reparert / få reparert bilen. Bei Pronomen: få den reparert.',
        '«få gjort noe» heißt auch: es endlich schaffen: Jeg fikk ikke gjort noe i dag. (Ich habe heute nichts geschafft.) – Fikk du sagt fra? (Hast du Bescheid sagen können?)',
        'la + Infinitiv = lassen (erlauben/veranlassen): La meg hjelpe deg. – Hun lot håret vokse. – Han lot seg overtale. (Er ließ sich überreden.)',
        'Im Deutschen heißt beides «lassen». Norwegisch: Dienstleistung → få + Partizip; Erlaubnis/Geschehenlassen → la + Infinitiv.'],
       table=(['Bedeutung', 'Norwegisch', 'Deutsch'], [['Dienstleistung', 'Jeg fikk klippet håret.', 'Ich habe mir die Haare schneiden lassen.'], ['schaffen', 'Jeg fikk ikke ringt.', 'Ich bin nicht zum Anrufen gekommen.'], ['erlauben', 'La meg prøve!', 'Lass mich versuchen!'], ['geschehen lassen', 'Han lot døra stå åpen.', 'Er ließ die Tür offen stehen.'], ['sich … lassen', 'Hun lot seg ikke lure.', 'Sie ließ sich nicht täuschen.']]),
       ex=[('Vi må få sjekket bremsene før turen.', 'Wir müssen vor der Fahrt die Bremsen prüfen lassen.'),
           ('La barna leke ute litt til.', 'Lass die Kinder noch ein bisschen draußen spielen.'),
           ('Fikk du sendt e-posten?', 'Hast du die E-Mail schicken können?')],
       mistakes=[('Jeg lot reparere bilen.', 'Jeg fikk reparert bilen.', 'Dienstleistung: få + Partizip.'), ('Jeg fikk klippe håret.', 'Jeg fikk klippet håret.', 'få + Partizip, nicht Infinitiv.'), ('La meg å hjelpe.', 'La meg hjelpe.', 'Nach la: ohne å.')])
L.verb('klippe', 'schneiden (Haare, Rasen)', 'klipper', 'klippet', 'har klippet', 'Jeg må klippe plenen.', 'Ich muss den Rasen mähen.')
L.verb('la', 'lassen', 'lar', 'lot', 'har latt', 'La meg tenke på det.', 'Lass mich darüber nachdenken.')
L.verb('overtale', 'überreden', 'overtaler', 'overtalte', 'har overtalt', 'Hun lot seg overtale.', 'Sie ließ sich überreden.')
L.verb('lure', 'täuschen, hereinlegen', 'lurer', 'lurte', 'har lurt', 'Ikke la deg lure!', 'Lass dich nicht täuschen!')
L.verb('sjekke', 'prüfen, checken', 'sjekker', 'sjekket', 'har sjekket', 'Vi må få sjekket bilen.', 'Wir müssen das Auto prüfen lassen.')
L.noun('verksted', 'n', 'Werkstatt', 'verkstedet', 'verksteder', 'verkstedene', 'Bilen står på verkstedet.', 'Das Auto steht in der Werkstatt.')
L.noun('frisør', 'm', 'Friseur(in)', 'frisøren', 'frisører', 'frisørene', 'Jeg har time hos frisøren.', 'Ich habe einen Termin beim Friseur.')
L.noun('brems', 'm', 'Bremse', 'bremsen', 'bremser', 'bremsene', 'Bremsene må byttes.', 'Die Bremsen müssen gewechselt werden.')
L.noun('håndverker', 'm', 'Handwerker(in)', 'håndverkeren', 'håndverkere', 'håndverkerne', 'Det er vanskelig å få tak i håndverkere.', 'Es ist schwer, Handwerker zu bekommen.')
L.phrase('få tak i', 'bekommen, erreichen', 'Jeg fikk ikke tak i ham.', 'Ich habe ihn nicht erreicht.')
L.examples([('Vi fikk byttet vinduene i fjor.', 'Wir haben letztes Jahr die Fenster austauschen lassen.'),
            ('Jeg fikk ikke gjort noe i dag.', 'Ich habe heute nichts geschafft.'),
            ('Han lot bilen stå og gikk hjem.', 'Er ließ das Auto stehen und ging nach Hause.'),
            ('La meg få se!', 'Lass mich mal sehen!'),
            ('Hun lot seg ikke stresse.', 'Sie ließ sich nicht stressen.')])
L.dialog('Huset trenger oppussing', 'Ein Paar plant Arbeiten am Haus.', ('Anne', 'Lars'), [
    ('A', 'Vi må få malt huset i sommer. Det ser forferdelig ut.', 'Wir müssen diesen Sommer das Haus streichen lassen. Es sieht furchtbar aus.'),
    ('B', 'Kan vi ikke male det selv? Håndverkere er så dyre.', 'Können wir es nicht selbst streichen? Handwerker sind so teuer.'),
    ('A', 'Du fikk ikke engang malt gjerdet i fjor!', 'Du hast es letztes Jahr nicht einmal geschafft, den Zaun zu streichen!'),
    ('B', 'Ok, ok. La meg ringe noen firmaer i morgen.', 'Okay, okay. Lass mich morgen ein paar Firmen anrufen.'),
    ('A', 'Og så må vi få sjekket taket. Det lekker i gangen.', 'Und dann müssen wir das Dach prüfen lassen. Im Flur tropft es.'),
    ('B', 'Jeg skal prøve å få tak i en taktekker også.', 'Ich versuche, auch einen Dachdecker zu bekommen.')])
L.cw('Jeg må få ___ bilen.', 'Ich muss das Auto reparieren lassen.', ['reparert', 'reparere', 'repareres'], 'reparert', 'B2-kausativ')
L.cw('___ meg hjelpe deg.', 'Lass mich dir helfen.', ['La', 'Få', 'Lat'], 'La', 'B2-kausativ')
L.cw('Hun ___ seg overtale.', 'Sie ließ sich überreden.', ['lot', 'la', 'fikk'], 'lot', 'B2-kausativ')
L.cw('Jeg fikk ikke ___ noe i dag.', 'Ich habe heute nichts geschafft.', ['gjort', 'gjøre', 'gjør'], 'gjort', 'B2-kausativ')
L.cw('Jeg fikk ikke ___ i ham.', 'Ich habe ihn nicht erreicht.', ['tak', 'tatt', 'take'], 'tak', 'B2-kausativ')
L.cw('Bilen står på ___.', 'Das Auto steht in der Werkstatt.', ['verkstedet', 'verkstaden', 'verksted'], 'verkstedet', 'B2-kausativ')
L.build('Ich habe mir die Haare schneiden lassen.', 'Jeg fikk klippet håret .', ['klippe', 'lot'], 'B2-kausativ')
L.build('Lass dich nicht täuschen!', 'Ikke la deg lure !', ['lurt', 'få'], 'B2-kausativ')
L.build('Wir müssen die Bremsen prüfen lassen.', 'Vi må få sjekket bremsene .', ['sjekke', 'la'], 'B2-kausativ')
L.fix('Jeg lot vaske bilen på bensinstasjonen.', 'Jeg fikk vasket bilen på bensinstasjonen.', 'grammar', 'Dienstleistung: få + Partizip.', 'B2-kausativ')
L.fix('Vi fikk male huset i fjor.', 'Vi fikk malt huset i fjor.', 'form', 'få + Partizip.', 'B2-kausativ')
L.fix('La meg å se!', 'La meg se!', 'extra', 'Nach la: kein å.', 'B2-kausativ')
L.tno('Ich muss das Auto reparieren lassen.', ['Jeg må få reparert bilen.', 'Jeg må få bilen reparert.'], 'B2-kausativ')
L.tno('Lass mich darüber nachdenken.', ['La meg tenke på det.'], 'B2-kausativ')
L.tno('Hast du die E-Mail schicken können?', ['Fikk du sendt e-posten?'], 'B2-kausativ')
L.tde('Han lot bilen stå og gikk hjem.', ['Er ließ das Auto stehen und ging nach Hause.'], 'B2-kausativ')
L.word_in('Werkstatt', 'verksted', None, 'B2-kausativ')
L.word_in('Handwerker', 'håndverker', None, 'B2-kausativ')
L.word_in('überreden', 'overtale', None, 'B2-kausativ')
L.listen('Was wollen sie streichen lassen?', 'Vi må få malt huset i sommer.', ['Das Haus', 'Den Zaun', 'Das Dach'], 'Das Haus')
L.listen('Wo tropft es?', 'Det lekker i gangen.', ['Im Flur', 'In der Küche', 'Im Bad'], 'Im Flur')
L.dict('Vi må få sjekket bremsene før turen.', 'Wir müssen vor der Fahrt die Bremsen prüfen lassen.')
L.dict('La meg tenke på det til i morgen.', 'Lass mich bis morgen darüber nachdenken.')
L.open('Schreibe eine To-do-Liste (6 Punkte) für einen Umzug. Benutze dreimal «få + Partizip» (Dienstleistung) und dreimal «la + Infinitiv» oder «få gjort» (schaffen).',
       ['få + Partizip', 'la + Infinitiv', 'få gjort'],
       '1. Få vasket leiligheten før vi leverer nøklene. 2. Få flyttet pianoet av et firma. 3. Få koblet til internett i den nye leiligheten. 4. La barna pakke sine egne esker. 5. La naboen låne stigen vår til fredag. 6. Prøve å få sagt opp avisabonnementet.',
       ['Kausative Formen korrekt.', 'Sinnvolle Punkte.'])
L.speak('Vi må få reparert taket, men la meg først ringe forsikringen.', 'Wir müssen das Dach reparieren lassen, aber lass mich zuerst die Versicherung anrufen.')
L.save()

# ---------------- L03 Zustandspassiv vs. Vorgangspassiv ----------------
L = Lesson('B2-M08-L03', 'Er stengt eller blir stengt? Zustand und Vorgang',
           ['Zustandspassiv (være + Partizip) und Vorgangspassiv (bli + Partizip) unterscheiden', 'Schilder und Mitteilungen richtig verstehen', 'Die passende Passivform für Zustand oder Handlung wählen'], 'B2-M08-L02')
L.rule('B2-tilstandspassiv', 'Zustandspassiv: være vs. bli',
       ['være + Partizip = Zustand, Ergebnis (deutsch «sein»): Butikken er stengt. (Der Laden ist geschlossen.) – Bordet er dekket.',
        'bli + Partizip = Vorgang, Handlung (deutsch «werden»): Butikken blir stengt klokka åtte. (Der Laden wird um acht geschlossen.)',
        'Perfekt des Vorgangs: har blitt / er blitt: Butikken har blitt stengt. Beide Hilfsverben sind korrekt, «er blitt» ist etwas formeller.',
        'Zustand in der Vergangenheit: var + Partizip: Døra var låst. (Die Tür war abgeschlossen.)',
        'Achtung bei Schildern: «Stengt» = geschlossen (Zustand). «Stenges» = wird geschlossen (Ankündigung): Veien stenges i natt.',
        'Das Partizip wird beim Zustand oft wie ein Adjektiv gebeugt: Butikkene er stengt. (unverändert) – Dørene er låst. – Vinduene er åpne (Adjektiv!).'],
       table=(['Zustand (være)', 'Vorgang (bli / -s)'], [['Døra er låst.', 'Døra blir låst hver kveld.'], ['Veien er stengt.', 'Veien stenges i natt.'], ['Billettene er utsolgt.', 'Billettene ble utsolgt på en time.'], ['Huset var solgt.', 'Huset ble solgt i går.'], ['Bordet er reservert.', 'Bordet blir reservert for deg.']]),
       ex=[('Kontoret er stengt i julen.', 'Das Büro ist über Weihnachten geschlossen.'),
           ('Kontoret blir stengt klokka fire på fredager.', 'Das Büro wird freitags um vier geschlossen.'),
           ('Da vi kom, var alle billettene allerede solgt.', 'Als wir kamen, waren alle Karten schon verkauft.')],
       mistakes=[('Butikken blir stengt nå. (Schild an der Tür, Zustand)', 'Butikken er stengt nå.', 'Zustand: være.'), ('Veien er stengt i natt fra klokka 22. (Ankündigung)', 'Veien stenges i natt fra klokka 22.', 'Zukünftiger Vorgang: s-Passiv/bli.')])
L.verb('låse', 'abschließen', 'låser', 'låste', 'har låst', 'Husk å låse døra!', 'Denk daran, die Tür abzuschließen!')
L.verb('stenge', 'schließen, sperren', 'stenger', 'stengte', 'har stengt', 'Butikken stenger klokka ni.', 'Der Laden schließt um neun.')
L.verb('reservere', 'reservieren', 'reserverer', 'reserverte', 'har reservert', 'Bordet er reservert.', 'Der Tisch ist reserviert.')
L.verb('dekke', 'decken, abdecken', 'dekker', 'dekket', 'har dekket', 'Bordet er dekket.', 'Der Tisch ist gedeckt.')
L.adj('utsolgt', 'ausverkauft', 'utsolgt', 'utsolgte', 'Konserten er utsolgt.', 'Das Konzert ist ausverkauft.')
L.adj('opptatt', 'besetzt, beschäftigt', 'opptatt', 'opptatte', 'Toalettet er opptatt.', 'Die Toilette ist besetzt.')
L.noun('skilt', 'n', 'Schild', 'skiltet', 'skilt', 'skiltene', 'Det står på skiltet.', 'Es steht auf dem Schild.')
L.noun('omkjøring', 'm', 'Umleitung', 'omkjøringen', 'omkjøringer', 'omkjøringene', 'Det er omkjøring via Drammen.', 'Es gibt eine Umleitung über Drammen.')
L.mass('vedlikehold', 'n', 'Wartung, Instandhaltung', 'Heisen er stengt på grunn av vedlikehold.', 'Der Aufzug ist wegen Wartung außer Betrieb.')
L.phrase('ute av drift', 'außer Betrieb', 'Automaten er ute av drift.', 'Der Automat ist außer Betrieb.')
L.examples([('Heisen er ute av drift.', 'Der Aufzug ist außer Betrieb.'),
            ('Tunnelen stenges hver natt i mai på grunn av vedlikehold.', 'Der Tunnel wird im Mai jede Nacht wegen Wartung gesperrt.'),
            ('Alle plassene er opptatt.', 'Alle Plätze sind besetzt.'),
            ('Huset ble solgt etter to visninger.', 'Das Haus wurde nach zwei Besichtigungen verkauft.'),
            ('Døra var ikke låst, så vi gikk inn.', 'Die Tür war nicht abgeschlossen, also gingen wir hinein.')])
L.reading('Oppslag i oppgangen', [('Kjære beboere!', 'Liebe Bewohner!'),
                                  ('Heisen er ute av drift og blir reparert i løpet av uke 14.', 'Der Aufzug ist außer Betrieb und wird im Laufe von Woche 14 repariert.'),
                                  ('Vannet stenges onsdag fra klokka 9 til 13 på grunn av vedlikehold.', 'Das Wasser wird am Mittwoch von 9 bis 13 Uhr wegen Wartung abgestellt.'),
                                  ('Vaskerommet er stengt til arbeidet er ferdig.', 'Die Waschküche ist geschlossen, bis die Arbeiten fertig sind.'),
                                  ('Sykler som står i gangen, blir fjernet etter 1. mai.', 'Fahrräder, die im Flur stehen, werden nach dem 1. Mai entfernt.'),
                                  ('Hilsen styret', 'Gruß, der Vorstand')],
          [('Wann wird das Wasser abgestellt?', ['Mittwoch von 9 bis 13 Uhr', 'Den ganzen Mittwoch', 'Montag früh'], 'Mittwoch von 9 bis 13 Uhr'),
           ('Was passiert mit Fahrrädern im Flur?', ['Sie werden nach dem 1. Mai entfernt.', 'Sie werden repariert.', 'Sie werden verkauft.'], 'Sie werden nach dem 1. Mai entfernt.'),
           ('Was beschreibt «Vaskerommet er stengt»?', ['Einen Zustand', 'Einen zukünftigen Vorgang', 'Eine Bitte'], 'Einen Zustand')])
L.cw('Butikken ___ stengt nå. (Schild an der Tür)', 'Der Laden ist jetzt geschlossen.', ['er', 'blir', 'ble'], 'er', 'B2-tilstandspassiv')
L.cw('Veien ___ i natt fra klokka 22.', 'Die Straße wird heute Nacht ab 22 Uhr gesperrt.', ['stenges', 'er stengt', 'stengt'], 'stenges', 'B2-tilstandspassiv')
L.cw('Da vi kom, ___ billettene allerede solgt.', 'Als wir kamen, waren die Karten schon verkauft.', ['var', 'ble', 'blir'], 'var', 'B2-tilstandspassiv')
L.cw('Huset ___ solgt i går.', 'Das Haus wurde gestern verkauft.', ['ble', 'var', 'er'], 'ble', 'B2-tilstandspassiv')
L.cw('Automaten er ute av ___.', 'Der Automat ist außer Betrieb.', ['drift', 'drive', 'bruk av'], 'drift', 'B2-tilstandspassiv')
L.cw('Konserten er ___.', 'Das Konzert ist ausverkauft.', ['utsolgt', 'utsalg', 'solgt ut seg'], 'utsolgt', 'B2-tilstandspassiv')
L.pick('Was bedeutet das Schild «Veien stenges kl. 22»?', ['Die Straße wird um 22 Uhr gesperrt.', 'Die Straße ist seit 22 Uhr gesperrt.', 'Die Straße war um 22 Uhr gesperrt.'], 'Die Straße wird um 22 Uhr gesperrt.', prompt='Schild', rule='B2-tilstandspassiv')
L.pick('Welcher Satz beschreibt einen Zustand?', ['Bordet er dekket.', 'Bordet blir dekket.', 'Bordet dekkes.'], 'Bordet er dekket.', prompt='Zustand', rule='B2-tilstandspassiv')
L.fix('Toalettet blir opptatt. (jemand ist drin)', 'Toalettet er opptatt.', 'form', 'Zustand: er.', 'B2-tilstandspassiv')
L.fix('Huset var solgt i går av megleren.', 'Huset ble solgt i går av megleren.', 'form', 'Vorgang mit Zeitpunkt und Agens: ble.', 'B2-tilstandspassiv')
L.fix('Vannet er stengt på onsdag fra klokka 9. (Ankündigung)', ['Vannet stenges på onsdag fra klokka 9.', 'Vannet blir stengt på onsdag fra klokka 9.'], 'form', 'Zukünftiger Vorgang.', 'B2-tilstandspassiv')
L.tno('Das Büro ist über Weihnachten geschlossen.', ['Kontoret er stengt i julen.', 'Kontoret er stengt i jula.'], 'B2-tilstandspassiv')
L.tno('Die Tür war nicht abgeschlossen.', ['Døra var ikke låst.', 'Døren var ikke låst.'], 'B2-tilstandspassiv')
L.tno('Der Tisch ist reserviert.', ['Bordet er reservert.'], 'B2-tilstandspassiv')
L.tde('Tunnelen stenges hver natt i mai på grunn av vedlikehold.', ['Der Tunnel wird im Mai jede Nacht wegen Wartung gesperrt.', 'Der Tunnel wird im Mai jede Nacht wegen Wartungsarbeiten gesperrt.'], 'B2-tilstandspassiv')
L.word_in('Umleitung', 'omkjøring', None, 'B2-tilstandspassiv')
L.word_in('außer Betrieb', 'ute av drift', None, 'B2-tilstandspassiv')
L.word_in('Schild', 'skilt', None, 'B2-tilstandspassiv')
L.listen('Was ist mit dem Aufzug?', 'Heisen er ute av drift og blir reparert i løpet av uke 14.', ['Er ist außer Betrieb.', 'Er ist neu.', 'Er wird verkauft.'], 'Er ist außer Betrieb.')
L.listen('Was ist geschlossen?', 'Vaskerommet er stengt til arbeidet er ferdig.', ['Die Waschküche', 'Der Keller', 'Das Treppenhaus'], 'Die Waschküche')
L.dict('Kontoret er stengt i julen.', 'Das Büro ist über Weihnachten geschlossen.')
L.dict('Veien stenges i natt på grunn av vedlikehold.', 'Die Straße wird heute Nacht wegen Wartung gesperrt.')
L.message('Du bist im Vorstand deines Wohnhauses. Schreibe einen Aushang (50–70 Wörter) über Arbeiten im Haus. Benutze sowohl Zustandspassiv (er stengt, er ute av drift) als auch Vorgangspassiv (stenges, blir reparert, blir fjernet).',
          ['er stengt', 'ute av drift', 'stenges', 'blir reparert', 'blir fjernet'],
          'Kjære naboer! Garasjeporten er ødelagt og blir reparert på mandag. Fram til da er garasjen stengt, og bilene må stå på gata. Strømmen stenges tirsdag mellom klokka 10 og 12 fordi lyset i oppgangen skal byttes. Søppelrommet er dessverre fullt; ekstra søppel blir hentet torsdag. Gamle møbler i kjelleren blir fjernet etter 15. mai. Takk for forståelsen! Hilsen styret',
          ['Beide Passivformen korrekt.', 'Klare Mitteilung.'], minWords=50)
L.speak('Butikken er stengt nå, men den blir åpnet igjen klokka ti.', 'Der Laden ist jetzt geschlossen, aber er wird um zehn wieder geöffnet.')
L.save()
