import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Die vier Gruppen systematisch ----------------
L = Lesson('A2-M02-L01', 'Die vier Gruppen der regelmäßigen Verben',
           ['Die Gruppe eines regelmäßigen Verbs aus seiner Form erraten', 'Sonderfälle wie studere, drømme und bestille richtig bilden', 'Präteritum und Partizip zusammen lernen'], 'A2-M01-L03')
L.rule('A2-pret-grupper', 'Welche Endung? Faustregeln',
       ['Gruppe 1 (-et, har -et): Der Stamm endet auf zwei oder mehr Konsonanten: snakke → snakket, hoppe → hoppet, vaske → vasket, huske → husket. Auch viele Verben auf -le, -ne, -re nach kurzem Vokal: åpne → åpnet.',
        'Gruppe 2 (-te, har -t): Der Stamm endet auf einen Konsonanten: spise → spiste, kjøre → kjørte, lese → leste. Dazu alle Verben auf -ere: studere → studerte, reparere → reparerte. Doppelte Konsonanten fallen weg: drømme → drømte, kjenne → kjente, bestille → bestilte.',
        'Gruppe 3 (-de, har -d): Der Stamm endet auf -v, -g oder einen Diphthong (ei, øy, au): prøve → prøvde, leve → levde, eie → eide, pleie → pleide.',
        'Gruppe 4 (-dde, har -dd): einsilbige Verben auf betonten Vokal: bo → bodde, tro → trodde, nå → nådde, bety → betydde.',
        'Es sind Faustregeln: Lerne bei jedem neuen Verb die drei Formen zusammen (spise – spiste – har spist).'],
       table=(['Gruppe', 'Infinitiv', 'Präteritum', 'Perfekt'], [['1', 'huske', 'husket', 'har husket'], ['2', 'kjøre', 'kjørte', 'har kjørt'], ['2 (-ere)', 'studere', 'studerte', 'har studert'],
                                                            ['2 (mm/nn/ll)', 'drømme', 'drømte', 'har drømt'], ['3', 'prøve', 'prøvde', 'har prøvd'], ['4', 'bety', 'betydde', 'har betydd']]),
       ex=[('Hun studerte medisin i Bergen.', 'Sie hat in Bergen Medizin studiert.'), ('Jeg drømte om sommeren.', 'Ich habe vom Sommer geträumt.'), ('Vi bestilte bord til fire.', 'Wir haben einen Tisch für vier bestellt.')],
       mistakes=[('Han studeret.', 'Han studerte.', 'Verben auf -ere → -te.'), ('Jeg drømmte.', 'Jeg drømte.', 'Doppelkonsonant fällt vor -te weg.'), ('Jeg huskte.', 'Jeg husket.', 'Zwei Konsonanten (sk) → -et.')])
L.verb('huske', 'sich erinnern', 'husker', 'husket', 'har husket', 'Husket du å kjøpe melk?', 'Hast du daran gedacht, Milch zu kaufen?')
L.verb('studere', 'studieren', 'studerer', 'studerte', 'har studert', 'Hun studerte i Trondheim.', 'Sie hat in Trondheim studiert.')
L.verb('reparere', 'reparieren', 'reparerer', 'reparerte', 'har reparert', 'Han reparerte sykkelen.', 'Er hat das Fahrrad repariert.')
L.verb('drømme', 'träumen', 'drømmer', 'drømte', 'har drømt', 'Jeg drømte noe rart.', 'Ich habe etwas Seltsames geträumt.')
L.verb('kjenne', 'kennen', 'kjenner', 'kjente', 'har kjent', 'Jeg kjente ingen der.', 'Ich kannte dort niemanden.')
L.verb('bestille', 'bestellen, buchen', 'bestiller', 'bestilte', 'har bestilt', 'Vi bestilte pizza.', 'Wir haben Pizza bestellt.')
L.verb('kjøre', 'fahren (Auto)', 'kjører', 'kjørte', 'har kjørt', 'Hun kjørte til jobben.', 'Sie ist zur Arbeit gefahren.')
L.verb('åpne', 'öffnen', 'åpner', 'åpnet', 'har åpnet', 'Han åpnet vinduet.', 'Er hat das Fenster geöffnet.')
L.verb('pleie', 'pflegen; gewöhnlich tun', 'pleier', 'pleide', 'har pleid', 'Jeg pleide å gå tur hver dag.', 'Früher bin ich jeden Tag spazieren gegangen.', note='pleie å + Infinitiv = etwas gewöhnlich tun.')
L.verb('bety', 'bedeuten', 'betyr', 'betydde', 'har betydd', 'Hva betyr dette ordet?', 'Was bedeutet dieses Wort?')
L.verb('flytte', 'umziehen', 'flytter', 'flyttet', 'har flyttet', 'Vi flyttet til Norge i fjor.', 'Wir sind letztes Jahr nach Norwegen gezogen.')
L.verb('betale', 'bezahlen', 'betaler', 'betalte', 'har betalt', 'Jeg betalte med kort.', 'Ich habe mit Karte bezahlt.')
L.examples([('Før pleide jeg å sykle til jobben.', 'Früher bin ich immer mit dem Rad zur Arbeit gefahren.'), ('Vi flyttet til Stavanger for to år siden.', 'Wir sind vor zwei Jahren nach Stavanger gezogen.'),
            ('Han reparerte bilen selv.', 'Er hat das Auto selbst repariert.'), ('Husket du nøklene?', 'Hast du an die Schlüssel gedacht?'), ('Jeg betalte regningen i går.', 'Ich habe gestern die Rechnung bezahlt.')])
L.dialog('Da du var student', 'Zwei Kolleginnen reden in der Pause über früher.', ('Mona', 'Petra'), [
    ('A', 'Hvor studerte du?', 'Wo hast du studiert?'),
    ('B', 'Jeg studerte økonomi i Leipzig. Etterpå flyttet jeg til Norge.', 'Ich habe in Leipzig Wirtschaft studiert. Danach bin ich nach Norwegen gezogen.'),
    ('A', 'Kjente du noen her?', 'Kanntest du hier jemanden?'),
    ('B', 'Nei, ingen. Men jeg pleide å gå på kafé og snakke med folk.', 'Nein, niemanden. Aber ich bin gewöhnlich ins Café gegangen und habe mit Leuten geredet.'),
    ('A', 'Lurt! Lærte du norsk på den måten?', 'Clever! Hast du so Norwegisch gelernt?'),
    ('B', 'Ja, og jeg drømte til og med på norsk etter et år.', 'Ja, und nach einem Jahr habe ich sogar auf Norwegisch geträumt.')])
for inf, acc in [('studere', 'studerte'), ('huske', 'husket'), ('drømme', 'drømte'), ('bestille', 'bestilte'), ('pleie', 'pleide'), ('bety', 'betydde'), ('kjøre', 'kjørte'), ('åpne', 'åpnet')]:
    L.vconj(f'å {inf} → Präteritum', 'Präteritum', acc, 'A2-pret-grupper')
L.vconj('å reparere → Perfekt', 'har + Partizip', ['har reparert', 'reparert'], 'A2-pret-grupper')
L.vconj('å drømme → Perfekt', 'har + Partizip', ['har drømt', 'drømt'], 'A2-pret-grupper')
L.cw('Vi ___ til Norge i 2019.', 'Wir sind 2019 nach Norwegen gezogen.', ['flyttet', 'flyttte', 'flyttde'], 'flyttet', 'A2-pret-grupper')
L.cw('Han ___ informatikk.', 'Er hat Informatik studiert.', ['studerte', 'studeret', 'studerde'], 'studerte', 'A2-pret-grupper')
L.cw('Jeg ___ å løpe hver morgen.', 'Früher bin ich jeden Morgen gelaufen.', ['pleide', 'pleiet', 'pleite'], 'pleide', 'A2-pret-grupper')
L.fix('Jeg kjennte ingen på festen.', 'Jeg kjente ingen på festen.', 'form', '«kjenne» → kjente (nn → n).', 'A2-pret-grupper')
L.fix('Vi bestillte et rom.', 'Vi bestilte et rom.', 'form', '«bestille» → bestilte (ll → l).', 'A2-pret-grupper')
L.tense('Jeg betaler med kort.', 'Präteritum', 'Jeg betalte med kort.', 'A2-pret-grupper')
L.tense('Hva betyr det?', 'Präteritum', 'Hva betydde det?', 'A2-pret-grupper')
L.tno('Sie hat in Bergen Medizin studiert.', ['Hun studerte medisin i Bergen.', 'Hun har studert medisin i Bergen.'], 'A2-pret-grupper')
L.tno('Wir sind letztes Jahr umgezogen.', ['Vi flyttet i fjor.', 'I fjor flyttet vi.'], 'A2-pret-grupper')
L.tde('Før pleide jeg å sykle til jobben.', ['Früher bin ich immer mit dem Rad zur Arbeit gefahren.', 'Früher fuhr ich gewöhnlich mit dem Rad zur Arbeit.', 'Früher bin ich mit dem Fahrrad zur Arbeit gefahren.'], 'A2-pret-grupper')
L.listen('Was hat Petra studiert?', 'Jeg studerte økonomi i Leipzig.', ['Wirtschaft', 'Medizin', 'Informatik'], 'Wirtschaft')
L.dict('Vi flyttet til Stavanger for to år siden.', 'Wir sind vor zwei Jahren nach Stavanger gezogen.')
L.dict('Han reparerte bilen selv.', 'Er hat das Auto selbst repariert.')
L.open('Erzähle in 5 Sätzen, wie dein Leben vor fünf Jahren war. Benutze pleide å und mindestens vier Verben aus verschiedenen Gruppen.',
       ['pleide å', 'bodde', 'studerte', 'jobbet', 'kjente', 'flyttet'],
       'For fem år siden bodde jeg i Hamburg. Jeg studerte og jobbet i en butikk. Jeg pleide å sykle overalt. Jeg kjente ikke noen nordmenn. I 2021 flyttet jeg til Oslo.',
       ['Präteritum der richtigen Gruppe.', 'pleide å + Infinitiv.', 'V2 nach Zeitangaben.'])
L.speak('Jeg studerte i Leipzig, og etterpå flyttet jeg til Norge.', 'Ich habe in Leipzig studiert, und danach bin ich nach Norwegen gezogen.')
L.save()

# ---------------- L02 Weitere unregelmäßige Verben ----------------
L = Lesson('A2-M02-L02', 'Weitere unregelmäßige Verben',
           ['20 weitere unregelmäßige Verben im Präteritum kennen', 'Vokalmuster wie i → a und i → e nutzen', 'Verben mit Vokalwechsel und -te erkennen (selge – solgte)'], 'A2-M02-L01')
L.rule('A2-pret-sterk2', 'Muster bei den unregelmäßigen Verben',
       ['i → a: drikke → drakk, finne → fant, vinne → vant, synge → sang, hjelpe → hjalp, treffe → traff.',
        'i/ei → e: skrive → skrev, bli → ble, bite → bet, rive → rev.',
        'kurzer Stamm → o: ta → tok, dra → dro, stå → sto, le → lo, slå → slo, forstå → forsto.',
        'Vokalwechsel + -te («gemischte» Verben): selge → solgte, fortelle → fortalte, velge → valgte, spørre → spurte, legge → la, sette → satte.',
        'Weitere: sitte → satt, ligge → lå, falle → falt, holde → holdt, løpe → løp, fly → fløy, bære → bar.'],
       table=(['Infinitiv', 'Präteritum', 'Perfekt', 'Deutsch'], [['finne', 'fant', 'har funnet', 'finden'], ['treffe', 'traff', 'har truffet', 'treffen'], ['forstå', 'forsto', 'har forstått', 'verstehen'],
                                                               ['selge', 'solgte', 'har solgt', 'verkaufen'], ['fortelle', 'fortalte', 'har fortalt', 'erzählen'], ['spørre', 'spurte', 'har spurt', 'fragen'],
                                                               ['legge', 'la', 'har lagt', 'legen'], ['sette', 'satte', 'har satt', 'setzen'], ['løpe', 'løp', 'har løpt', 'laufen'], ['fly', 'fløy', 'har fløyet', 'fliegen']]),
       ex=[('Vi traff noen venner i byen.', 'Wir haben in der Stadt ein paar Freunde getroffen.'), ('Hun fortalte en morsom historie.', 'Sie hat eine lustige Geschichte erzählt.'), ('Jeg forsto ikke spørsmålet.', 'Ich habe die Frage nicht verstanden.')],
       mistakes=[('Han selgte bilen.', 'Han solgte bilen.', '«selge» → solgte.'), ('Jeg spørte.', 'Jeg spurte.', '«spørre» → spurte.'), ('Hun legget boka på bordet.', 'Hun la boka på bordet.', '«legge» → la.')])
L.verb('finne', 'finden', 'finner', 'fant', 'har funnet', 'Jeg fant nøklene.', 'Ich habe die Schlüssel gefunden.')
L.verb('treffe', 'treffen', 'treffer', 'traff', 'har truffet', 'Hvor traff dere hverandre?', 'Wo habt ihr euch kennengelernt?')
L.verb('forstå', 'verstehen', 'forstår', 'forsto', 'har forstått', 'Forsto du alt?', 'Hast du alles verstanden?')
L.verb('selge', 'verkaufen', 'selger', 'solgte', 'har solgt', 'De solgte huset.', 'Sie haben das Haus verkauft.')
L.verb('fortelle', 'erzählen', 'forteller', 'fortalte', 'har fortalt', 'Han fortalte om ferien.', 'Er hat vom Urlaub erzählt.')
L.verb('spørre', 'fragen', 'spør', 'spurte', 'har spurt', 'Hun spurte om veien.', 'Sie hat nach dem Weg gefragt.')
L.verb('velge', 'wählen', 'velger', 'valgte', 'har valgt', 'Vi valgte den billigste.', 'Wir haben den billigsten gewählt.')
L.verb('legge', 'legen', 'legger', 'la', 'har lagt', 'Jeg la telefonen på bordet.', 'Ich habe das Handy auf den Tisch gelegt.')
L.verb('sette', 'setzen, stellen', 'setter', 'satte', 'har satt', 'Hun satte koppen i skapet.', 'Sie hat die Tasse in den Schrank gestellt.')
L.verb('vinne', 'gewinnen', 'vinner', 'vant', 'har vunnet', 'Norge vant kampen.', 'Norwegen hat das Spiel gewonnen.')
L.verb('synge', 'singen', 'synger', 'sang', 'har sunget', 'Barna sang en sang.', 'Die Kinder haben ein Lied gesungen.')
L.verb('løpe', 'laufen, rennen', 'løper', 'løp', 'har løpt', 'Han løp til bussen.', 'Er ist zum Bus gerannt.')
L.verb('fly', 'fliegen', 'flyr', 'fløy', 'har fløyet', 'Vi fløy til Tromsø.', 'Wir sind nach Tromsø geflogen.')
L.verb('le', 'lachen', 'ler', 'lo', 'har ledd', 'Alle lo av vitsen.', 'Alle haben über den Witz gelacht.')
L.verb('falle', 'fallen', 'faller', 'falt', 'har falt', 'Hun falt på isen.', 'Sie ist auf dem Eis gestürzt.')
L.verb('holde', 'halten', 'holder', 'holdt', 'har holdt', 'Han holdt meg i hånda.', 'Er hat mich an der Hand gehalten.')
L.examples([('I helga traff jeg en gammel venn.', 'Am Wochenende habe ich einen alten Freund getroffen.'), ('Han fortalte at han solgte bilen.', 'Er hat erzählt, dass er das Auto verkauft hat.'),
            ('Barnet falt og begynte å gråte.', 'Das Kind ist hingefallen und hat angefangen zu weinen.'), ('Vi fløy fra Oslo til Bodø.', 'Wir sind von Oslo nach Bodø geflogen.'), ('Hun spurte meg om hjelp.', 'Sie hat mich um Hilfe gebeten.')])
L.dialog('Hvordan møttes dere?', 'Auf einer Feier fragt eine Bekannte ein Paar.', ('Kari', 'Nils'), [
    ('A', 'Hvor traff dere hverandre?', 'Wo habt ihr euch kennengelernt?'),
    ('B', 'På et fly til Tromsø! Hun satt ved siden av meg.', 'In einem Flugzeug nach Tromsø! Sie saß neben mir.'),
    ('A', 'Så romantisk! Hvem snakket først?', 'Wie romantisch! Wer hat zuerst geredet?'),
    ('B', 'Hun spurte om jeg forsto kartet hennes. Jeg forsto ingenting!', 'Sie hat gefragt, ob ich ihre Karte verstehe. Ich habe nichts verstanden!'),
    ('A', 'Og så?', 'Und dann?'),
    ('B', 'Vi lo hele turen, og etterpå fant vi en kafé sammen.', 'Wir haben den ganzen Flug gelacht, und danach haben wir zusammen ein Café gefunden.')])
for inf, acc in [('finne', 'fant'), ('treffe', 'traff'), ('selge', 'solgte'), ('fortelle', 'fortalte'), ('spørre', 'spurte'), ('legge', 'la'), ('sette', 'satte'), ('forstå', 'forsto'), ('fly', 'fløy'), ('le', 'lo')]:
    L.vconj(f'å {inf} → Präteritum', 'Präteritum', acc, 'A2-pret-sterk2')
L.cw('Jeg ___ nøklene under sofaen.', 'Ich habe die Schlüssel unter dem Sofa gefunden.', ['fant', 'finnet', 'fann'], 'fant', 'A2-pret-sterk2')
L.cw('De ___ huset for tre millioner.', 'Sie haben das Haus für drei Millionen verkauft.', ['solgte', 'selgte', 'salg'], 'solgte', 'A2-pret-sterk2')
L.cw('Hun ___ boka på bordet.', 'Sie hat das Buch auf den Tisch gelegt.', ['la', 'legget', 'lå'], 'la', 'A2-pret-sterk2', '«la» = legte (legge), «lå» = lag (ligge).')
L.fix('Vi treffet Ola i byen.', 'Vi traff Ola i byen.', 'form', '«treffe» → traff.', 'A2-pret-sterk2')
L.fix('Hun fortellte om ferien.', 'Hun fortalte om ferien.', 'form', '«fortelle» → fortalte.', 'A2-pret-sterk2')
L.tense('Han spør om veien.', 'Präteritum', 'Han spurte om veien.', 'A2-pret-sterk2')
L.tense('Vi flyr til Bergen.', 'Präteritum', 'Vi fløy til Bergen.', 'A2-pret-sterk2')
L.tno('Ich habe die Frage nicht verstanden.', ['Jeg forsto ikke spørsmålet.', 'Jeg har ikke forstått spørsmålet.'], 'A2-pret-sterk2')
L.tno('Norwegen hat das Spiel gewonnen.', ['Norge vant kampen.', 'Norge har vunnet kampen.'], 'A2-pret-sterk2')
L.tno('Sie hat nach dem Weg gefragt.', ['Hun spurte om veien.', 'Hun har spurt om veien.'], 'A2-pret-sterk2')
L.ct('Alle lo av vitsen.', ['Alle haben über den Witz gelacht.', 'Alle lachen über den Witz.', 'Alle haben den Witz erzählt.'], 'Alle haben über den Witz gelacht.', 'A2-pret-sterk2')
L.listen('Wo haben sich die beiden kennengelernt?', 'På et fly til Tromsø! Hun satt ved siden av meg.', ['In einem Flugzeug', 'In einem Café', 'In Tromsø'], 'In einem Flugzeug')
L.listen_in('Schreibe die Verbform, die du hörst.', 'spurte', 'spurte')
L.dict('I helga traff jeg en gammel venn.', 'Am Wochenende habe ich einen alten Freund getroffen.')
L.dict('Barnet falt og begynte å gråte.', 'Das Kind ist hingefallen und hat angefangen zu weinen.')
L.retell('Erzähle den Dialog «Hvordan møttes dere?» in 4–5 Sätzen nach (Nils og kona …).',
         ['traff', 'satt', 'spurte', 'forsto', 'lo', 'fant'],
         'Nils og kona traff hverandre på et fly til Tromsø. Hun satt ved siden av ham. Hun spurte om han forsto kartet. Han forsto ingenting. De lo hele turen og fant en kafé etterpå.',
         ['Präteritum durchgehend.', 'Unregelmäßige Formen richtig.', '3. Person: han, hun, de.'])
L.speak('Hvor traff dere hverandre?', 'Wo habt ihr euch kennengelernt?')
L.save()

# ---------------- L03 Modalverben und bli im Präteritum ----------------
L = Lesson('A2-M02-L03', 'Kunne, måtte, skulle: Modalverben in der Vergangenheit',
           ['Modalverben im Präteritum benutzen', 'Über Pläne und Pflichten in der Vergangenheit sprechen', '«ble» als Präteritum von «bli» sicher verwenden'], 'A2-M02-L02')
L.rule('A2-pret-modal', 'Modalverben im Präteritum',
       ['Die Präteritumformen der Modalverben sehen aus wie der Infinitiv: kan → kunne, vil → ville, skal → skulle, må → måtte, bør → burde.',
        'Danach steht wie im Präsens der Infinitiv ohne «å»: Jeg måtte jobbe. Vi kunne ikke komme.',
        '«skulle» drückt einen Plan in der Vergangenheit aus: Vi skulle reise i går, men flyet ble kansellert (Wir wollten gestern fahren …).',
        '«ville» bedeutet «wollte»: Hun ville ikke spise.'],
       table=(['Präsens', 'Präteritum', 'Beispiel'], [['kan', 'kunne', 'Jeg kunne ikke sove.'], ['vil', 'ville', 'Hun ville bli lege.'], ['skal', 'skulle', 'Vi skulle møtes klokka tre.'],
                                                    ['må', 'måtte', 'Han måtte gå tidlig.'], ['bør', 'burde', 'Du burde ha ringt.']]),
       ex=[('Jeg kunne ikke komme, for jeg var syk.', 'Ich konnte nicht kommen, denn ich war krank.'), ('Vi måtte vente i en time.', 'Wir mussten eine Stunde warten.'), ('Hva skulle du si?', 'Was wolltest du sagen?')],
       mistakes=[('Jeg måtte å jobbe.', 'Jeg måtte jobbe.', 'Nach Modalverb kein «å».'), ('Jeg kan ikke komme i går.', 'Jeg kunne ikke komme i går.', '«i går» → Präteritum kunne.')])
L.rule('A2-ble', 'bli – ble – har blitt',
       ['bli bedeutet «werden» oder «bleiben». Das Präteritum ist «ble»: Hun ble lege. Vi ble hjemme.',
        'Häufig bei Gefühlen und Zuständen: Jeg ble glad. Han ble syk. Det ble kaldt.',
        'Achtung: «ble» ist nicht «blieb» im Sinne von «übrig bleiben» (det er igjen).'],
       ex=[('Jeg ble så glad!', 'Ich habe mich so gefreut!'), ('Det ble sent i går.', 'Es wurde gestern spät.')],
       mistakes=[('Han blitt syk.', 'Han ble syk.', 'Präteritum: ble.')])
L.verb('kunne', 'können (Präteritum: konnte)', 'kan', 'kunne', 'har kunnet', 'Jeg kunne ikke sove.', 'Ich konnte nicht schlafen.')
L.verb('ville', 'wollen (Präteritum: wollte)', 'vil', 'ville', 'har villet', 'Barna ville ikke legge seg.', 'Die Kinder wollten nicht ins Bett gehen.')
L.verb('skulle', 'sollen, vorhaben (Präteritum: sollte, wollte)', 'skal', 'skulle', 'har skullet', 'Vi skulle reise i går.', 'Wir wollten gestern fahren.')
L.verb('måtte', 'müssen (Präteritum: musste)', 'må', 'måtte', 'har måttet', 'Jeg måtte jobbe overtid.', 'Ich musste Überstunden machen.')
L.verb('burde', 'sollen (Ratschlag; Präteritum: sollte)', 'bør', 'burde', 'har burdet', 'Du burde sove mer.', 'Du solltest mehr schlafen.')
L.verb('vente', 'warten', 'venter', 'ventet', 'har ventet', 'Vi ventet på bussen.', 'Wir haben auf den Bus gewartet.')
L.verb('avlyse', 'absagen', 'avlyser', 'avlyste', 'har avlyst', 'Konserten ble avlyst.', 'Das Konzert wurde abgesagt.')
L.word('forsinket', 'verspätet', 'adjective', 'Toget var forsinket.', 'Der Zug hatte Verspätung.')
L.mass('overtid', 'm', 'Überstunden', 'Han jobbet overtid hele uka.', 'Er hat die ganze Woche Überstunden gemacht.')
L.noun('plan', 'm', 'Plan', 'planen', 'planer', 'planene', 'Vi hadde andre planer.', 'Wir hatten andere Pläne.')
L.examples([('Vi skulle gå på tur, men det regnet.', 'Wir wollten wandern gehen, aber es hat geregnet.'), ('Jeg måtte ta taxi, for bussen var forsinket.', 'Ich musste ein Taxi nehmen, denn der Bus hatte Verspätung.'),
            ('Hun ville bli lege da hun var liten.', 'Sie wollte Ärztin werden, als sie klein war.'), ('Han ble syk og kunne ikke komme.', 'Er wurde krank und konnte nicht kommen.'), ('Det ble en fin kveld.', 'Es wurde ein schöner Abend.')])
L.dialog('Hvorfor kom du ikke?', 'Ein Freund fragt am Montag nach der verpassten Feier.', ('Erik', 'Anna'), [
    ('A', 'Vi ventet på deg på lørdag! Hvorfor kom du ikke?', 'Wir haben am Samstag auf dich gewartet! Warum bist du nicht gekommen?'),
    ('B', 'Unnskyld! Jeg skulle komme, men jeg måtte jobbe overtid.', 'Entschuldige! Ich wollte kommen, aber ich musste Überstunden machen.'),
    ('A', 'Kunne du ikke komme etterpå?', 'Konntest du nicht danach kommen?'),
    ('B', 'Jeg ville, men det ble veldig sent, og jeg var helt sliten.', 'Ich wollte, aber es wurde sehr spät, und ich war völlig erschöpft.'),
    ('A', 'Du burde ha sendt en melding.', 'Du hättest eine Nachricht schicken sollen.'),
    ('B', 'Du har rett. Det skal jeg gjøre neste gang.', 'Du hast recht. Das mache ich nächstes Mal.')])
for q, acc in [('kan → Präteritum', 'kunne'), ('vil → Präteritum', 'ville'), ('skal → Präteritum', 'skulle'), ('må → Präteritum', 'måtte'), ('bør → Präteritum', 'burde'), ('blir → Präteritum', 'ble')]:
    L.vconj(q, 'Präteritum', acc, 'A2-pret-modal' if q[0] != 'b' or q.startswith('bør') else 'A2-ble')
L.cw('I går ___ jeg jobbe til ni.', 'Gestern musste ich bis neun arbeiten.', ['måtte', 'må', 'måttet'], 'måtte', 'A2-pret-modal')
L.cw('Vi ___ reise i går, men flyet ble kansellert.', 'Wir wollten gestern fahren, aber der Flug wurde gestrichen.', ['skulle', 'skal', 'skullet'], 'skulle', 'A2-pret-modal')
L.cw('Hun ___ veldig glad for gaven.', 'Sie hat sich sehr über das Geschenk gefreut.', ['ble', 'blir', 'blitt'], 'ble', 'A2-ble')
L.gap('Jeg ___ ikke sove i natt.', 'Ich konnte heute Nacht nicht schlafen.', 'kunne', 'A2-pret-modal')
L.gap('Barna ___ ikke spise fisk.', 'Die Kinder wollten keinen Fisch essen.', 'ville', 'A2-pret-modal')
L.tense('Jeg må vente lenge.', 'Präteritum', 'Jeg måtte vente lenge.', 'A2-pret-modal')
L.tense('Vi kan ikke komme.', 'Präteritum', 'Vi kunne ikke komme.', 'A2-pret-modal')
L.tense('Han blir syk.', 'Präteritum', 'Han ble syk.', 'A2-ble')
L.fix('Vi måtte å vente på bussen.', 'Vi måtte vente på bussen.', 'form', 'Nach Modalverb kein «å».', 'A2-pret-modal')
L.fix('I går jeg kunne ikke komme.', 'I går kunne jeg ikke komme.', 'order', 'V2: I går kunne jeg …', 'A2-pret-modal')
L.tno('Ich musste ein Taxi nehmen.', 'Jeg måtte ta taxi.', 'A2-pret-modal')
L.tno('Wir wollten wandern gehen, aber es hat geregnet.', ['Vi skulle gå på tur, men det regnet.', 'Vi ville gå på tur, men det regnet.'], 'A2-pret-modal')
L.tno('Es wurde spät.', 'Det ble sent.', 'A2-ble')
L.tde('Hun ville bli lege da hun var liten.', ['Sie wollte Ärztin werden, als sie klein war.', 'Sie wollte Ärztin werden, als sie ein Kind war.'], 'A2-pret-modal')
L.listen('Warum ist Anna nicht gekommen?', 'Jeg skulle komme, men jeg måtte jobbe overtid.', ['Sie musste Überstunden machen.', 'Sie war krank.', 'Sie hatte keine Lust.'], 'Sie musste Überstunden machen.')
L.cont('Hvorfor kom du ikke i går?', 'Warum bist du gestern nicht gekommen?', ['Jeg måtte passe barna.', 'Jeg må passe barna i går.', 'Jeg kunne å passe barna.'], 'Jeg måtte passe barna.', rule='A2-pret-modal')
L.dict('Jeg måtte ta taxi, for bussen var forsinket.', 'Ich musste ein Taxi nehmen, denn der Bus hatte Verspätung.')
L.dict('Det ble en fin kveld.', 'Es wurde ein schöner Abend.')
L.message('Du konntest gestern nicht zum Geburtstag einer Freundin kommen. Schreibe ihr eine Nachricht: Entschuldige dich und erkläre, was passiert ist (skulle, måtte, kunne ikke, ble).',
          ['skulle', 'måtte', 'kunne ikke', 'ble', 'unnskyld'],
          'Hei Line! Unnskyld at jeg ikke kom i går. Jeg skulle komme, men jeg måtte jobbe til ti. Etterpå ble jeg syk og kunne ikke gå ut. Jeg håper dere hadde en fin kveld! Klem, Sofie',
          ['Modalverben im Präteritum ohne «å».', 'Grund mit for oder så.', 'Gruß und Abschluss.'], minWords=30)
L.speak('Jeg skulle komme, men jeg måtte jobbe overtid.', 'Ich wollte kommen, aber ich musste Überstunden machen.')
L.save()
