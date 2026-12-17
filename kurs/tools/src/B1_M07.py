import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 s-Passiv: Formen ----------------
L = Lesson('B1-M07-L01', 'Huset selges: s-passiv',
           ['Das s-Passiv bilden (Infinitiv und Präsens)', 'Wissen, wann s-Passiv und wann bli-Passiv benutzt wird', 'Das s-Passiv mit Modalverben verwenden'], 'B1-M06-L03')
L.rule('B1-s-passiv', 's-Passiv: Form und Gebrauch',
       ['Infinitiv + s: å selge → selges, å lage → lages, å bygge → bygges.',
        'Präsens: Endung -r fällt weg, -s kommt dazu: selger → selges, vasker → vaskes. Verben auf Vokal: bo → bos (selten), sy → sys.',
        'Mit Modalverben sehr häufig: Dette må gjøres. Billetter kan kjøpes på nett. Søknaden skal sendes innen fredag.',
        'Präteritum (lagdes, byggedes) ist sehr formell und selten – im Präteritum nimmt man fast immer bli: Huset ble bygd.',
        'Bedeutung: s-Passiv klingt oft allgemein, regelhaft, wiederholt: Melk selges i alle butikker. bli-Passiv betont eher den einzelnen Vorgang: Huset blir solgt i morgen.'],
       formula='Infinitiv + s  |  Modalverb + Infinitiv-s',
       table=(['Aktiv', 's-Passiv'], [['Man selger huset.', 'Huset selges.'], ['Vi vasker bilen.', 'Bilen vaskes.'], ['Du må fylle ut skjemaet.', 'Skjemaet må fylles ut.'], ['Man kan kjøpe billetter på nett.', 'Billetter kan kjøpes på nett.']]),
       ex=[('Huset selges for 4,5 millioner.', 'Das Haus wird für 4,5 Millionen verkauft.'), ('Billetter kan kjøpes i appen.', 'Tickets können in der App gekauft werden.'), ('Skjemaet må fylles ut og sendes inn.', 'Das Formular muss ausgefüllt und eingereicht werden.')],
       mistakes=[('Huset selgers.', 'Huset selges.', '-r fällt weg vor -s.'), ('Skjemaet må fylle ut s.', 'Skjemaet må fylles ut.', 'Partikel nach dem s-Verb.'), ('Huset byggedes i 1900. (Alltag)', 'Huset ble bygd i 1900.', 'Präteritum: lieber bli-Passiv.')])
L.verb('selge', 'verkaufen', 'selger', 'solgte', 'har solgt', 'Huset selges nå.', 'Das Haus wird jetzt verkauft.')
L.verb('fylle ut', 'ausfüllen', 'fyller ut', 'fylte ut', 'har fylt ut', 'Skjemaet må fylles ut.', 'Das Formular muss ausgefüllt werden.')
L.verb('sende inn', 'einreichen', 'sender inn', 'sendte inn', 'har sendt inn', 'Søknaden må sendes inn innen 1. mars.', 'Der Antrag muss bis 1. März eingereicht werden.')
L.verb('bestille', 'bestellen', 'bestiller', 'bestilte', 'har bestilt', 'Bord kan bestilles på telefon.', 'Tische können telefonisch reserviert werden.')
L.verb('oppbevare', 'aufbewahren', 'oppbevarer', 'oppbevarte', 'har oppbevart', 'Oppbevares kjølig.', 'Kühl aufbewahren.')
L.verb('bruke', 'benutzen', 'bruker', 'brukte', 'har brukt', 'Ordet brukes mye i Nord-Norge.', 'Das Wort wird in Nordnorwegen viel benutzt.')
L.verb('uttale', 'aussprechen', 'uttaler', 'uttalte', 'har uttalt', 'Hvordan uttales dette ordet?', 'Wie wird dieses Wort ausgesprochen?')
L.verb('skrive', 'schreiben', 'skriver', 'skrev', 'har skrevet', 'Hvordan skrives navnet ditt?', 'Wie schreibt man deinen Namen?')
L.noun('bolig', 'm', 'Wohnung, Wohnobjekt', 'boligen', 'boliger', 'boligene', 'Boligen selges med full møblering.', 'Die Wohnung wird voll möbliert verkauft.')
L.examples([('Hvordan uttales «kjøkken»?', 'Wie wird «kjøkken» ausgesprochen?'), ('Ordet brukes mest i muntlig språk.', 'Das Wort wird vor allem in der gesprochenen Sprache benutzt.'),
            ('Oppbevares kjølig og tørt.', 'Kühl und trocken aufbewahren.'), ('Bord kan bestilles på telefon eller nett.', 'Tische können telefonisch oder online reserviert werden.'), ('Alle søknader må sendes inn elektronisk.', 'Alle Anträge müssen elektronisch eingereicht werden.')])
L.reading('Boligannonse', [('Selges: Sjarmerende enebolig fra 1925 på Nordstrand.', 'Zu verkaufen: Charmantes Einfamilienhaus von 1925 in Nordstrand.'),
                           ('Huset ble totalrenovert i 2019 og selges med nytt kjøkken og bad.', 'Das Haus wurde 2019 komplett renoviert und wird mit neuer Küche und neuem Bad verkauft.'),
                           ('Visning søndag kl. 13–14. Visning kan også avtales på telefon.', 'Besichtigung Sonntag 13–14 Uhr. Besichtigungen können auch telefonisch vereinbart werden.'),
                           ('Bud må gis skriftlig via megler og kan ikke trekkes tilbake.', 'Gebote müssen schriftlich über den Makler abgegeben werden und können nicht zurückgezogen werden.'),
                           ('Prisantydning: 8 900 000 kr.', 'Preisvorstellung: 8 900 000 Kronen.')],
          [('Wann wurde das Haus renoviert?', ['2019', '1925', '2009'], '2019'),
           ('Wie muss man ein Gebot abgeben?', ['Schriftlich über den Makler', 'Mündlich bei der Besichtigung', 'Per Post an den Besitzer'], 'Schriftlich über den Makler'),
           ('Kann man ein Gebot zurückziehen?', ['Nein', 'Ja, innerhalb eines Tages', 'Ja, jederzeit'], 'Nein')])
L.cw('Huset ___ for fire millioner.', 'Das Haus wird für vier Millionen verkauft.', ['selges', 'selgers', 'selgs'], 'selges', 'B1-s-passiv')
L.cw('Billetter kan ___ på nett.', 'Tickets können online gekauft werden.', ['kjøpes', 'kjøper', 'kjøpe'], 'kjøpes', 'B1-s-passiv')
L.cw('Skjemaet må ___ ut.', 'Das Formular muss ausgefüllt werden.', ['fylles', 'fylle', 'fyller'], 'fylles', 'B1-s-passiv')
L.cw('Hvordan ___ dette ordet?', 'Wie wird dieses Wort ausgesprochen?', ['uttales', 'uttaler', 'uttale'], 'uttales', 'B1-s-passiv')
L.cw('___ kjølig.', 'Kühl aufbewahren.', ['Oppbevares', 'Oppbevarer', 'Oppbevare'], 'Oppbevares', 'B1-s-passiv')
L.cw('Huset ___ bygd i 1925.', 'Das Haus wurde 1925 gebaut.', ['ble', 'byggedes', 'bygges'], 'ble', 'B1-s-passiv')
L.fix('Bilen vaskers hver uke.', 'Bilen vaskes hver uke.', 'form', 's-Passiv: vaskes.', 'B1-s-passiv')
L.fix('Søknaden må sende inns.', 'Søknaden må sendes inn.', 'form', 'Das -s gehört ans Verb, nicht an die Partikel.', 'B1-s-passiv')
L.mq('Man selger frukt på torget.', ['Frukt selges på torget.'], 'Forme ins s-Passiv um.', 's-Passiv', 'B1-s-passiv')
L.mq('Du må betale regningen innen fredag.', ['Regningen må betales innen fredag.'], 'Forme ins s-Passiv um.', 's-Passiv', 'B1-s-passiv')
L.mq('Man kan bestille bord på nett.', ['Bord kan bestilles på nett.'], 'Forme ins s-Passiv um.', 's-Passiv', 'B1-s-passiv')
L.tno('Wie wird dein Name geschrieben?', ['Hvordan skrives navnet ditt?'], 'B1-s-passiv')
L.tno('Das Wort wird viel benutzt.', ['Ordet brukes mye.'], 'B1-s-passiv')
L.tno('Der Antrag muss elektronisch eingereicht werden.', ['Søknaden må sendes inn elektronisk.', 'Søknaden må sendes elektronisk.'], 'B1-s-passiv')
L.tde('Bud må gis skriftlig og kan ikke trekkes tilbake.', ['Gebote müssen schriftlich abgegeben werden und können nicht zurückgezogen werden.'], 'B1-s-passiv')
L.word_in('aussprechen', 'uttale', None, 'B1-s-passiv')
L.word_in('aufbewahren', 'oppbevare', None, 'B1-s-passiv')
L.listen('Wann ist die Besichtigung?', 'Visning søndag kl. 13–14.', ['Sonntag 13–14 Uhr', 'Samstag 13–14 Uhr', 'Sonntag 15–16 Uhr'], 'Sonntag 13–14 Uhr')
L.listen('Wie hoch ist die Preisvorstellung?', 'Prisantydning: 8 900 000 kr.', ['8,9 Millionen Kronen', '9,8 Millionen Kronen', '890 000 Kronen'], '8,9 Millionen Kronen')
L.dict('Billetter kan kjøpes i appen.', 'Tickets können in der App gekauft werden.')
L.dict('Skjemaet må fylles ut og sendes inn.', 'Das Formular muss ausgefüllt und eingereicht werden.')
L.message('Schreibe eine kurze Anzeige auf Finn.no: Du verkaufst ein gebrauchtes Fahrrad oder Sofa. Benutze das s-Passiv (selges, kan hentes, må betales …).',
          ['selges', 'kan hentes', 'må betales', 'kan sendes'],
          'Selges: Blå sofa fra IKEA, tre år gammel. Sofaen er i god stand og selges fordi vi flytter. Pris: 1 500 kroner. Den må hentes i Bergen sentrum innen 1. juni. Betaling skjer med Vipps. Flere bilder kan sendes på forespørsel.',
          ['s-Passiv korrekt.', 'Typische Anzeigensprache.'], minWords=35)
L.speak('Huset selges, og visning kan avtales på telefon.', 'Das Haus wird verkauft, und Besichtigungen können telefonisch vereinbart werden.')
L.save()

# ---------------- L02 s-Verben ----------------
L = Lesson('B1-M07-L02', 'Vi ses! Verben mit -s ohne Passiv',
           ['Verben kennen, die immer auf -s enden (synes, trives, finnes …)', 'Gegenseitige Handlungen mit -s ausdrücken (møtes, ses, krangles)', 'Bedeutungsunterschiede zwischen Formen mit und ohne -s erkennen'], 'B1-M07-L01')
L.rule('B1-s-verb', 's-Verben: deponent und reziprok',
       ['Manche Verben haben nur die s-Form, aber aktive Bedeutung (Deponentien): synes (meinen, finden), trives (sich wohlfühlen), lykkes (gelingen), minnes (gedenken, sich erinnern), finnes (existieren, es gibt), mislykkes (misslingen), skyldes (zurückzuführen sein auf).',
        'Formen: synes – syntes – har syntes; trives – trivdes – har trivdes; finnes – fantes – har funnes; lykkes – lyktes – har lyktes.',
        'Gegenseitigkeit (einander): møtes (sich treffen), ses (sich sehen), treffes, krangles (sich streiten), slåss (sich prügeln), følges (zusammen gehen). Vi ses i morgen = Vi ser hverandre i morgen.',
        'Bedeutungsunterschied: finne (finden) – finnes (existieren); møte (jdn. treffen) – møtes (sich treffen); minne (erinnern an) – minnes (gedenken).'],
       table=(['Infinitiv', 'Präsens', 'Präteritum', 'Perfekt'], [['synes', 'synes', 'syntes', 'har syntes'], ['trives', 'trives', 'trivdes', 'har trivdes'], ['finnes', 'finnes', 'fantes', 'har funnes'], ['lykkes', 'lykkes', 'lyktes', 'har lyktes'], ['møtes', 'møtes', 'møttes', 'har møttes']]),
       ex=[('Jeg trives godt i Norge.', 'Ich fühle mich in Norwegen wohl.'), ('Det finnes mange elger i skogen.', 'Es gibt viele Elche im Wald.'), ('Vi møttes på et kurs i 2018.', 'Wir haben uns 2018 bei einem Kurs kennengelernt.')],
       mistakes=[('Jeg trives meg godt.', 'Jeg trives godt.', 'trives ist nicht reflexiv.'), ('Det fantes ikke noe problem. → Det finnet ikke …', 'Det fantes ikke noe problem.', 'finnes – fantes.'), ('Vi møter oss i morgen.', 'Vi møtes i morgen. / Vi treffes i morgen.', 'Gegenseitig: -s statt «oss».')])
L.verb('trives', 'sich wohlfühlen', 'trives', 'trivdes', 'har trivdes', 'Trives du på den nye jobben?', 'Fühlst du dich in der neuen Arbeit wohl?')
L.verb('lykkes', 'gelingen, Erfolg haben', 'lykkes', 'lyktes', 'har lyktes', 'Hun lyktes med prosjektet.', 'Ihr ist das Projekt gelungen.')
L.verb('finnes', 'existieren, es gibt', 'finnes', 'fantes', 'har funnes', 'Det finnes ingen enkel løsning.', 'Es gibt keine einfache Lösung.')
L.verb('møtes', 'sich treffen', 'møtes', 'møttes', 'har møttes', 'Skal vi møtes klokka fem?', 'Sollen wir uns um fünf treffen?')
L.verb('krangle', 'streiten', 'krangler', 'kranglet', 'har kranglet', 'Barna krangles om leker.', 'Die Kinder streiten sich um Spielzeug.')
L.verb('minnes', 'gedenken, sich erinnern', 'minnes', 'mintes', 'har minnes', 'Vi minnes ofrene.', 'Wir gedenken der Opfer.')
L.verb('skyldes', 'zurückzuführen sein auf', 'skyldes', 'skyldtes', 'har skyldtes', 'Forsinkelsen skyldes snø.', 'Die Verspätung ist auf Schnee zurückzuführen.')
L.verb('slåss', 'sich prügeln, kämpfen', 'slåss', 'sloss', 'har slåss', 'To menn sloss utenfor baren.', 'Zwei Männer prügelten sich vor der Bar.')
L.phrase('vi ses', 'bis bald, wir sehen uns', 'Ha det, vi ses!', 'Tschüss, bis bald!')
L.examples([('Det fantes ikke internett da jeg var barn.', 'Es gab kein Internet, als ich ein Kind war.'), ('Vi har trivdes veldig godt her.', 'Wir haben uns hier sehr wohlgefühlt.'),
            ('Forsinkelsen skyldes en signalfeil.', 'Die Verspätung ist auf einen Signalfehler zurückzuführen.'), ('Endelig lyktes det oss å finne en leilighet.', 'Endlich ist es uns gelungen, eine Wohnung zu finden.'), ('De ses bare i ferien.', 'Sie sehen sich nur in den Ferien.')])
L.dialog('Trives du?', 'Zwei Bekannte treffen sich nach einem Jahr wieder.', ('Arne', 'Laila'), [
    ('A', 'Hei Laila! Det er lenge siden vi så hverandre. Trives du i Tromsø?', 'Hallo Laila! Es ist lange her, dass wir uns gesehen haben. Fühlst du dich in Tromsø wohl?'),
    ('B', 'Ja, veldig! Den første vinteren var tøff, men nå trives jeg godt.', 'Ja, sehr! Der erste Winter war hart, aber jetzt fühle ich mich wohl.'),
    ('A', 'Lyktes du med å finne leilighet?', 'Ist es dir gelungen, eine Wohnung zu finden?'),
    ('B', 'Ja, til slutt. Det fantes nesten ingen ledige leiligheter i sentrum.', 'Ja, schließlich. Es gab fast keine freien Wohnungen im Zentrum.'),
    ('A', 'Skal vi møtes for en kaffe mens du er her?', 'Sollen wir uns auf einen Kaffee treffen, während du hier bist?'),
    ('B', 'Gjerne! Vi ses på torsdag?', 'Gern! Sehen wir uns am Donnerstag?')])
L.cw('Jeg ___ godt på jobben.', 'Ich fühle mich bei der Arbeit wohl.', ['trives', 'trives meg', 'triver'], 'trives', 'B1-s-verb')
L.cw('Det ___ ikke internett for femti år siden.', 'Vor fünfzig Jahren gab es kein Internet.', ['fantes', 'finnes', 'fant'], 'fantes', 'B1-s-verb')
L.cw('Skal vi ___ klokka fem?', 'Sollen wir uns um fünf treffen?', ['møtes', 'møte oss', 'møter'], 'møtes', 'B1-s-verb')
L.cw('Forsinkelsen ___ snø på sporet.', 'Die Verspätung ist auf Schnee auf den Gleisen zurückzuführen.', ['skyldes', 'skylder', 'skyld'], 'skyldes', 'B1-s-verb')
L.cw('Hun ___ med prosjektet.', 'Ihr ist das Projekt gelungen.', ['lyktes', 'lykket', 'lykkes seg'], 'lyktes', 'B1-s-verb')
L.cw('Jeg har ___ godt i Bergen.', 'Ich habe mich in Bergen wohlgefühlt.', ['trivdes', 'trives', 'trivet'], 'trivdes', 'B1-s-verb')
L.cw('Hva ___ du om filmen?', 'Was hältst du von dem Film?', ['synes', 'syns deg', 'syner'], 'synes', 'B1-s-verb')
L.fix('Vi treffer oss i morgen.', 'Vi treffes i morgen.', 'form', 'Gegenseitig: s-Form.', 'B1-s-verb')
L.fix('Jeg trives meg her.', 'Jeg trives her.', 'extra', '«trives» ist nicht reflexiv.', 'B1-s-verb')
L.pick('Was bedeutet «Det finnes mange elger i Norge»?', ['Es gibt viele Elche in Norwegen.', 'Man findet viele Elche in Norwegen.', 'Viele Elche wurden in Norwegen gefunden.'], 'Es gibt viele Elche in Norwegen.', prompt='Bedeutung', rule='B1-s-verb')
L.vconj('trives – Präteritum', 'deponent', ['trivdes'], 'B1-s-verb')
L.vconj('finnes – Präteritum', 'deponent', ['fantes'], 'B1-s-verb')
L.vconj('lykkes – Perfekt', 'deponent', ['har lyktes'], 'B1-s-verb')
L.tno('Fühlst du dich in Norwegen wohl?', ['Trives du i Norge?'], 'B1-s-verb')
L.tno('Es gibt keine einfache Lösung.', ['Det finnes ingen enkel løsning.', 'Det finnes ikke noen enkel løsning.'], 'B1-s-verb')
L.tno('Wir haben uns bei einem Kurs kennengelernt.', ['Vi møttes på et kurs.', 'Vi traff hverandre på et kurs.', 'Vi møtte hverandre på et kurs.'], 'B1-s-verb')
L.tde('Endelig lyktes det oss å finne en leilighet.', ['Endlich ist es uns gelungen, eine Wohnung zu finden.', 'Endlich gelang es uns, eine Wohnung zu finden.'], 'B1-s-verb')
L.word_in('sich wohlfühlen', 'trives', None, 'B1-s-verb')
L.word_in('gelingen', 'lykkes', None, 'B1-s-verb')
L.listen('Wie war der erste Winter?', 'Den første vinteren var tøff, men nå trives jeg godt.', ['Hart', 'Schön', 'Kurz'], 'Hart')
L.listen('Wann treffen sie sich?', 'Gjerne! Vi ses på torsdag?', ['Am Donnerstag', 'Am Dienstag', 'Heute'], 'Am Donnerstag')
L.dict('Det finnes mange elger i skogen.', 'Es gibt viele Elche im Wald.')
L.dict('Vi har trivdes veldig godt her.', 'Wir haben uns hier sehr wohlgefühlt.')
L.open('Schreibe 5–6 Sätze über deinen Wohnort: Fühlst du dich wohl? Was gibt es dort (nicht)? Wo trefft ihr euch mit Freunden? Was gab es früher, was es heute nicht mehr gibt?',
       ['jeg trives', 'det finnes', 'det fantes', 'vi møtes', 'jeg synes'],
       'Jeg trives godt i Drammen. Det finnes en fin elvepromenade og mange kafeer. Vennene mine og jeg møtes ofte på en liten bar ved torget. Før fantes det en kino i sentrum, men den ble stengt. Jeg synes det er synd. Til gjengjeld finnes det nå et bibliotek med en flott kafé.',
       ['s-Verben richtig.', 'Präteritum fantes.'])
L.speak('Jeg trives godt her, og vi ses på torsdag!', 'Ich fühle mich hier wohl, und wir sehen uns am Donnerstag!')
L.save()

# ---------------- L03 Schilder, Regeln, Anleitungen ----------------
L = Lesson('B1-M07-L03', 'Røyking forbudt: Regeln und Anleitungen',
           ['Schilder, Regeln und Gebrauchsanweisungen verstehen', 'Anweisungen im s-Passiv und im Imperativ formulieren', 'Partizipien als Adjektive auf Schildern erkennen'], 'B1-M07-L02')
L.rule('B1-instruks', 'Unpersönliche Sprache in Regeln und Anleitungen',
       ['s-Passiv für allgemeine Regeln: Hunder må holdes i bånd. Det må ikke røykes her. Varer kan ikke byttes.',
        'Partizip als Adjektiv auf Schildern: Røyking forbudt. Parkering forbudt. Stengt. Utsolgt. Reservert.',
        'Imperativ in Anleitungen: Trykk på knappen. Vent til lyset blinker. Ikke åpne døra!',
        'Unpersönliches «det»: Det er ikke tillatt å … / Det er forbudt å … / Det anbefales å … (Es wird empfohlen, …)',
        'Infinitiv auf Verpackungen: Ristes før bruk. (Vor Gebrauch schütteln.) Oppbevares utilgjengelig for barn.'],
       table=(['Typ', 'Beispiel'], [['s-Passiv', 'Billetten må vises fram.'], ['Partizip', 'Inngang forbudt'], ['Imperativ', 'Hold avstand!'], ['det + s-Passiv', 'Det anbefales å bestille bord.']]),
       ex=[('Hunder må holdes i bånd i hele parken.', 'Hunde müssen im ganzen Park an der Leine geführt werden.'), ('Ristes godt før bruk.', 'Vor Gebrauch gut schütteln.'), ('Det anbefales å bestille billett på forhånd.', 'Es wird empfohlen, die Karte im Voraus zu kaufen.')],
       mistakes=[('Røyking forby.', 'Røyking forbudt.', 'Partizip als Adjektiv.'), ('Det anbefaler å bestille.', 'Det anbefales å bestille.', 'Unpersönlich: s-Passiv.')])
L.adj('forbudt', 'verboten', 'forbudt', 'forbudte', 'Parkering forbudt.', 'Parken verboten.')
L.adj('tillatt', 'erlaubt', 'tillatt', 'tillatte', 'Det er ikke tillatt å bade her.', 'Baden ist hier nicht erlaubt.')
L.adj('reservert', 'reserviert', 'reservert', 'reserverte', 'Bordet er reservert.', 'Der Tisch ist reserviert.')
L.adj('utilgjengelig', 'unzugänglich', 'utilgjengelig', 'utilgjengelige', 'Oppbevares utilgjengelig for barn.', 'Für Kinder unzugänglich aufbewahren.')
L.verb('riste', 'schütteln', 'rister', 'ristet', 'har ristet', 'Ristes før bruk.', 'Vor Gebrauch schütteln.')
L.verb('anbefale', 'empfehlen', 'anbefaler', 'anbefalte', 'har anbefalt', 'Det anbefales å bruke hjelm.', 'Es wird empfohlen, einen Helm zu tragen.')
L.verb('bytte', 'tauschen, umtauschen', 'bytter', 'byttet', 'har byttet', 'Varer på salg kan ikke byttes.', 'Reduzierte Waren können nicht umgetauscht werden.')
L.verb('trykke', 'drücken', 'trykker', 'trykket', 'har trykket', 'Trykk på den grønne knappen.', 'Drück auf den grünen Knopf.')
L.noun('bånd', 'n', 'Band, Leine', 'båndet', 'bånd', 'båndene', 'Hunder må holdes i bånd.', 'Hunde müssen an der Leine geführt werden.')
L.noun('bruksanvisning', 'm', 'Gebrauchsanweisung', 'bruksanvisningen', 'bruksanvisninger', 'bruksanvisningene', 'Les bruksanvisningen først.', 'Lies zuerst die Gebrauchsanweisung.')
L.noun('knapp', 'm', 'Knopf', 'knappen', 'knapper', 'knappene', 'Hold knappen inne i tre sekunder.', 'Halte den Knopf drei Sekunden gedrückt.')
L.examples([('Billetten må vises fram ved inngangen.', 'Die Karte muss am Eingang vorgezeigt werden.'), ('Det er forbudt å mate dyrene.', 'Es ist verboten, die Tiere zu füttern.'),
            ('Hold knappen inne til lyset blinker.', 'Halte den Knopf gedrückt, bis das Licht blinkt.'), ('Medisinen skal tas med mat.', 'Das Medikament soll mit dem Essen eingenommen werden.'), ('Oppbevares utilgjengelig for barn.', 'Für Kinder unzugänglich aufbewahren.')])
L.reading('Regler for badeplassen', [('Velkommen til Sognsvann! For at alle skal trives, gjelder disse reglene:', 'Willkommen am Sognsvann! Damit sich alle wohlfühlen, gelten diese Regeln:'),
                                     ('Hunder må holdes i bånd fra 1. april til 20. august.', 'Hunde müssen vom 1. April bis 20. August an der Leine geführt werden.'),
                                     ('Det er forbudt å tenne bål. Engangsgrill kan brukes på anviste plasser.', 'Feuer machen ist verboten. Einweggrills dürfen an ausgewiesenen Plätzen benutzt werden.'),
                                     ('Søppel må tas med hjem eller kastes i søppeldunkene.', 'Müll muss mit nach Hause genommen oder in die Mülltonnen geworfen werden.'),
                                     ('Det anbefales ikke å bade alene etter mørkets frembrudd.', 'Es wird nicht empfohlen, nach Einbruch der Dunkelheit allein zu baden.')],
          [('Wann müssen Hunde an die Leine?', ['Vom 1. April bis 20. August', 'Immer', 'Nur im Winter'], 'Vom 1. April bis 20. August'),
           ('Was ist erlaubt?', ['Einweggrills an bestimmten Plätzen', 'Lagerfeuer', 'Grillen überall'], 'Einweggrills an bestimmten Plätzen'),
           ('Was wird nicht empfohlen?', ['Im Dunkeln allein zu baden', 'Mit Hund zu baden', 'Müll mitzunehmen'], 'Im Dunkeln allein zu baden')])
L.cw('Røyking ___.', 'Rauchen verboten.', ['forbudt', 'forby', 'forbys'], 'forbudt', 'B1-instruks')
L.cw('Hunder må ___ i bånd.', 'Hunde müssen an der Leine geführt werden.', ['holdes', 'holde', 'holder'], 'holdes', 'B1-instruks')
L.cw('___ godt før bruk.', 'Vor Gebrauch gut schütteln.', ['Ristes', 'Rister', 'Ristet'], 'Ristes', 'B1-instruks')
L.cw('Det ___ å bestille bord.', 'Es wird empfohlen, einen Tisch zu reservieren.', ['anbefales', 'anbefaler', 'anbefalt'], 'anbefales', 'B1-instruks')
L.cw('Det er ikke ___ å bade her.', 'Baden ist hier nicht erlaubt.', ['tillatt', 'tillate', 'tillates'], 'tillatt', 'B1-instruks')
L.cw('___ på den grønne knappen.', 'Drück auf den grünen Knopf.', ['Trykk', 'Trykke', 'Trykkes'], 'Trykk', 'B1-instruks')
L.fix('Det anbefaler å bruke hjelm.', 'Det anbefales å bruke hjelm.', 'form', 'Unpersönlich: s-Passiv.', 'B1-instruks')
L.fix('Varer på salg kan ikke bytte.', 'Varer på salg kan ikke byttes.', 'form', 's-Passiv nach Modalverb.', 'B1-instruks')
L.pick('Was bedeutet «Oppbevares utilgjengelig for barn»?', ['Für Kinder unzugänglich aufbewahren', 'Nicht für Kinder geeignet', 'Kinder dürfen es benutzen'], 'Für Kinder unzugänglich aufbewahren', prompt='Verpackung', rule='B1-instruks')
L.mq('Man må vise billetten.', ['Billetten må vises.', 'Billetten må vises fram.'], 'Forme ins s-Passiv um.', 'Regel', 'B1-instruks')
L.tno('Es ist verboten, die Tiere zu füttern.', ['Det er forbudt å mate dyrene.', 'Det er ikke tillatt å mate dyrene.'], 'B1-instruks')
L.tno('Lies zuerst die Gebrauchsanweisung.', ['Les bruksanvisningen først.', 'Les først bruksanvisningen.'], 'B1-instruks')
L.tno('Das Medikament soll mit dem Essen eingenommen werden.', ['Medisinen skal tas med mat.', 'Medisinen skal tas sammen med mat.'], 'B1-instruks')
L.tde('Hold knappen inne til lyset blinker.', ['Halte den Knopf gedrückt, bis das Licht blinkt.', 'Halte die Taste gedrückt, bis das Licht blinkt.'], 'B1-instruks')
L.word_in('Gebrauchsanweisung', 'bruksanvisning', None, 'B1-instruks')
L.word_in('verboten', 'forbudt', None, 'B1-instruks')
L.word_in('erlaubt', 'tillatt', None, 'B1-instruks')
L.listen('Was gilt für Müll?', 'Søppel må tas med hjem eller kastes i søppeldunkene.', ['Mitnehmen oder in die Tonnen werfen', 'Im Wald vergraben', 'Am Strand lassen'], 'Mitnehmen oder in die Tonnen werfen')
L.listen('Was ist verboten?', 'Det er forbudt å tenne bål.', ['Feuer machen', 'Grillen mit Einweggrill', 'Baden'], 'Feuer machen')
L.dict('Hunder må holdes i bånd i hele parken.', 'Hunde müssen im ganzen Park an der Leine geführt werden.')
L.dict('Det anbefales å bestille billett på forhånd.', 'Es wird empfohlen, die Karte im Voraus zu kaufen.')
L.open('Schreibe eine Gebrauchsanweisung (6–8 Schritte) für ein Gerät, das du gut kennst (Kaffeemaschine, Waschmaschine …). Benutze Imperativ und s-Passiv, mindestens eine Warnung.',
       ['først', 'trykk på', 'må', 'det anbefales', 'ikke'],
       'Slik bruker du kaffetrakteren: Først fylles tanken med kaldt vann. Legg et filter i holderen og ha i seks skjeer kaffe. Sett kanna på plass. Trykk på startknappen. Vent til lampen slukker – det tar omtrent fem minutter. Ikke ta ut kanna mens kaffen renner! Maskinen bør avkalkes en gang i måneden. Det anbefales å bruke eddik.',
       ['Imperativ und s-Passiv gemischt.', 'Klare Reihenfolge.'])
L.speak('Hunder må holdes i bånd, og det er forbudt å tenne bål.', 'Hunde müssen an der Leine geführt werden, und Feuer machen ist verboten.')
L.save()
