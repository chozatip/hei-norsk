import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 ikke im Nebensatz ----------------
L = Lesson('A2-M09-L01', 'Ikke im Nebensatz: fordi jeg ikke har tid',
           ['Die Stellung von ikke und anderen Satzadverbien im Nebensatz beherrschen', 'Haupt- und Nebensatzstellung vergleichen', 'Häufige Fehler vermeiden'], 'A2-M08-L03')
L.rule('A2-ikke-leddsetning', 'Im Nebensatz: Subjekt – ikke – Verb',
       ['Im Hauptsatz steht ikke NACH dem Verb: Jeg har ikke tid.',
        'Im Nebensatz steht ikke (und alltid, aldri, ofte, også, bare, kanskje …) VOR dem konjugierten Verb: … fordi jeg ikke har tid.',
        'Das gilt für alle Nebensätze: at, fordi, hvis, når, da, om, selv om, som, indirekte Fragen …',
        'Merksatz: Im Nebensatz rutscht ikke direkt hinter das Subjekt.'],
       formula='Subjunktion + Subjekt + ikke/alltid/aldri + Verb + Rest',
       table=(['Hauptsatz', 'Nebensatz'], [['Jeg har ikke tid.', '… fordi jeg ikke har tid.'], ['Han kommer aldri for sent.', '… at han aldri kommer for sent.'],
                                          ['Hun spiser ofte fisk.', '… hvis hun ofte spiser fisk.'], ['Vi kan ikke komme.', '… selv om vi ikke kan komme.']]),
       ex=[('Jeg blir hjemme fordi jeg ikke føler meg bra.', 'Ich bleibe zu Hause, weil ich mich nicht gut fühle.'), ('Hun sier at hun aldri drikker kaffe.', 'Sie sagt, dass sie nie Kaffee trinkt.'), ('Hvis du ikke kommer, blir jeg lei meg.', 'Wenn du nicht kommst, bin ich traurig.')],
       mistakes=[('… fordi jeg har ikke tid.', '… fordi jeg ikke har tid.', 'Nebensatz: ikke vor das Verb.'), ('Hvis du kommer ikke, …', 'Hvis du ikke kommer, …', 'Nebensatz: ikke vor das Verb.'), ('… fordi ikke jeg har tid.', '… fordi jeg ikke har tid.', 'Subjekt zuerst, dann ikke.')])
L.verb('føle seg', 'sich fühlen', 'føler seg', 'følte seg', 'har følt seg', 'Jeg føler meg ikke bra.', 'Ich fühle mich nicht gut.')
L.verb('være lei seg', 'traurig sein', 'er lei seg', 'var lei seg', 'har vært lei seg', 'Hun er lei seg fordi katten er syk.', 'Sie ist traurig, weil die Katze krank ist.')
L.verb('svare', 'antworten', 'svarer', 'svarte', 'har svart', 'Hvorfor svarer du ikke?', 'Warum antwortest du nicht?')
L.verb('rekke', 'schaffen (zeitlich)', 'rekker', 'rakk', 'har rukket', 'Jeg er redd for at jeg ikke rekker toget.', 'Ich fürchte, dass ich den Zug nicht schaffe.')
L.verb('forklare', 'erklären', 'forklarer', 'forklarte', 'har forklart', 'Kan du forklare det en gang til?', 'Kannst du das noch einmal erklären?')
L.adj('skuffet', 'enttäuscht', 'skuffet', 'skuffede', 'Han var skuffet fordi han ikke fikk jobben.', 'Er war enttäuscht, weil er die Stelle nicht bekommen hat.')
L.word('lenger', 'mehr (zeitlich: nicht mehr)', 'adverb', 'Jeg vet at han ikke bor her lenger.', 'Ich weiß, dass er nicht mehr hier wohnt.')
L.examples([('Jeg kommer ikke fordi jeg ikke har tid.', 'Ich komme nicht, weil ich keine Zeit habe.'), ('Hun sier at hun aldri har vært i Bergen.', 'Sie sagt, dass sie nie in Bergen gewesen ist.'),
            ('Hvis du ikke forstår, må du spørre.', 'Wenn du nicht verstehst, musst du fragen.'), ('Jeg lurer på om han ikke vil komme.', 'Ich frage mich, ob er nicht kommen will.'), ('Han var skuffet fordi han ikke fikk jobben.', 'Er war enttäuscht, weil er die Stelle nicht bekommen hat.')])
L.dialog('Avlyst middag', 'Zwei Freundinnen am Telefon.', ('Siri', 'Hege'), [
    ('A', 'Hei, jeg ringer fordi jeg dessverre ikke kan komme i kveld.', 'Hallo, ich rufe an, weil ich heute Abend leider nicht kommen kann.'),
    ('B', 'Å nei! Er noe galt?', 'Oh nein! Ist etwas nicht in Ordnung?'),
    ('A', 'Jeg føler meg ikke bra. Jeg tror at jeg har feber.', 'Ich fühle mich nicht gut. Ich glaube, dass ich Fieber habe.'),
    ('B', 'Stakkars. Det er bra at du ikke kommer hvis du er syk.', 'Du Arme. Es ist gut, dass du nicht kommst, wenn du krank bist.'),
    ('A', 'Jeg er lei meg fordi jeg aldri har tid til deg.', 'Es tut mir leid, dass ich nie Zeit für dich habe.'),
    ('B', 'Ikke tenk på det. Vi tar det neste uke!', 'Denk nicht daran. Wir holen es nächste Woche nach!')])
L.pick('…, weil ich keine Zeit habe.', ['…, fordi jeg ikke har tid.', '…, fordi jeg har ikke tid.', '…, fordi ikke jeg har tid.'], '…, fordi jeg ikke har tid.', rule='A2-ikke-leddsetning')
L.pick('Wenn du nicht kommst, …', ['Hvis du ikke kommer, …', 'Hvis du kommer ikke, …', 'Hvis ikke du kommer, …'], 'Hvis du ikke kommer, …', rule='A2-ikke-leddsetning')
L.pick('Sie sagt, dass sie nie Fleisch isst.', ['Hun sier at hun aldri spiser kjøtt.', 'Hun sier at hun spiser aldri kjøtt.', 'Hun sier aldri at hun spiser kjøtt.'], 'Hun sier at hun aldri spiser kjøtt.', rule='A2-ikke-leddsetning')
L.build('Ich bleibe zu Hause, weil ich mich nicht gut fühle.', 'Jeg blir hjemme fordi jeg ikke føler meg bra.', ['for'], 'A2-ikke-leddsetning')
L.build('Ich weiß, dass er nicht mehr hier wohnt.', 'Jeg vet at han ikke bor her lenger.', ['mer'], 'A2-ikke-leddsetning')
L.build('Wenn du nicht verstehst, musst du fragen.', 'Hvis du ikke forstår, må du spørre.', ['du'], 'A2-ikke-leddsetning')
L.fix('Jeg er sliten fordi jeg sov ikke i natt.', 'Jeg er sliten fordi jeg ikke sov i natt.', 'order', 'Nebensatz: ikke vor das Verb.', 'A2-ikke-leddsetning')
L.fix('Hun sier at hun har aldri vært syk.', 'Hun sier at hun aldri har vært syk.', 'order', 'Nebensatz: aldri vor das Verb.', 'A2-ikke-leddsetning')
L.fix('Hvis du kan ikke komme, ring meg.', 'Hvis du ikke kan komme, ring meg.', 'order', 'Nebensatz: ikke vor das Verb.', 'A2-ikke-leddsetning')
L.gap('Han var skuffet fordi han ___ fikk jobben.', 'Er war enttäuscht, weil er die Stelle nicht bekommen hat.', 'ikke', 'A2-ikke-leddsetning')
L.tno('Ich komme nicht, weil ich keine Zeit habe.', 'Jeg kommer ikke fordi jeg ikke har tid.', 'A2-ikke-leddsetning', [('fordi jeg har ikke', 'order', 'Im Nebensatz: jeg ikke har.')])
L.tno('Wenn du nicht verstehst, musst du fragen.', 'Hvis du ikke forstår, må du spørre.', 'A2-ikke-leddsetning', [('du forstår ikke', 'order', 'Im Nebensatz: du ikke forstår.')])
L.tno('Sie sagt, dass sie nie in Bergen gewesen ist.', 'Hun sier at hun aldri har vært i Bergen.', 'A2-ikke-leddsetning')
L.tno('Ich fürchte, dass ich den Zug nicht schaffe.', 'Jeg er redd for at jeg ikke rekker toget.', 'A2-ikke-leddsetning')
L.tde('Jeg lurer på om han ikke vil komme.', ['Ich frage mich, ob er nicht kommen will.'], 'A2-ikke-leddsetning')
L.listen('Warum kann Siri nicht kommen?', 'Jeg føler meg ikke bra. Jeg tror at jeg har feber.', ['Sie fühlt sich nicht gut.', 'Sie hat keine Zeit.', 'Sie muss arbeiten.'], 'Sie fühlt sich nicht gut.')
L.dict('Jeg kommer ikke fordi jeg ikke har tid.', 'Ich komme nicht, weil ich keine Zeit habe.')
L.dict('Hun sier at hun aldri har vært i Bergen.', 'Sie sagt, dass sie nie in Bergen gewesen ist.')
L.message('Sage eine Verabredung ab. Schreibe eine Nachricht mit mindestens drei Nebensätzen mit ikke oder aldri (fordi …, at …, hvis …).',
          ['fordi jeg ikke', 'at jeg ikke', 'hvis du ikke', 'dessverre'],
          'Hei Jonas! Jeg skriver fordi jeg dessverre ikke kan komme på kino i kveld. Sjefen sier at jeg ikke kan gå før klokka åtte. Hvis du ikke har andre planer på fredag, kan vi gå da? Beklager! Hilsen Mia',
          ['ikke im Nebensatz vor dem Verb.', 'ikke im Hauptsatz nach dem Verb.', 'Höflicher Ton.'], minWords=30)
L.speak('Jeg ringer fordi jeg dessverre ikke kan komme i kveld.', 'Ich rufe an, weil ich heute Abend leider nicht kommen kann.')
L.save()

# ---------------- L02 Relativsätze ----------------
L = Lesson('A2-M09-L02', 'Relativsätze mit som',
           ['Relativsätze mit som bilden', 'Wissen, wann man som weglassen kann', 'Die Wortstellung im Relativsatz beherrschen'], 'A2-M09-L01')
L.rule('A2-som', 'som = der, die, das (Relativpronomen)',
       ['«som» leitet Relativsätze ein und ersetzt der/die/das/welcher – für Personen und Sachen, Singular und Plural: mannen som bor her, boka som ligger der, barna som leker.',
        '«som» ändert sich nie (kein Genus, kein Kasus): der Mann, DEN ich kenne = mannen som jeg kjenner.',
        'Ist som Objekt im Relativsatz, kann man es weglassen: Filmen (som) vi så, var bra. Ist som Subjekt, muss es stehen: Filmen som gikk i går, var bra.',
        'Der Relativsatz ist ein Nebensatz: ikke vor dem Verb: en jobb som ikke er så godt betalt.',
        'Präposition am Ende: huset (som) jeg bor i (das Haus, in dem ich wohne).'],
       table=(['Deutsch', 'Norwegisch'], [['der Mann, der hier wohnt', 'mannen som bor her'], ['das Buch, das ich lese', 'boka (som) jeg leser'], ['die Stadt, in der ich wohne', 'byen (som) jeg bor i'],
                                         ['ein Job, der nicht gut bezahlt ist', 'en jobb som ikke er godt betalt']]),
       ex=[('Kjenner du kvinnen som står der?', 'Kennst du die Frau, die dort steht?'), ('Boka jeg leser, er spennende.', 'Das Buch, das ich lese, ist spannend.'), ('Det er huset vi bodde i.', 'Das ist das Haus, in dem wir gewohnt haben.')],
       mistakes=[('Mannen bor her er hyggelig.', 'Mannen som bor her, er hyggelig.', 'som als Subjekt darf nicht fehlen.'), ('byen i som jeg bor', 'byen som jeg bor i', 'Präposition ans Ende.'), ('en film som var ikke bra', 'en film som ikke var bra', 'Relativsatz: ikke vor dem Verb.')])
L.word('som', 'der, die, das (Relativpronomen); wie', 'pronoun', 'Det er naboen som hjalp meg.', 'Das ist der Nachbar, der mir geholfen hat.')
L.noun('kvinne', 'f', 'Frau', 'kvinna', 'kvinner', 'kvinnene', 'Kvinnen som står der, er sjefen min.', 'Die Frau, die dort steht, ist meine Chefin.', defSgAlt='kvinnen')
L.noun('kollega', 'm', 'Kollege, Kollegin', 'kollegaen', 'kolleger', 'kollegene', 'Kollegaen som jeg jobber med, er fra Polen.', 'Der Kollege, mit dem ich arbeite, ist aus Polen.')
L.noun('lønn', 'm', 'Lohn, Gehalt', 'lønnen', 'lønner', 'lønnene', 'En jobb som har god lønn.', 'Eine Arbeit mit gutem Gehalt.', defSgAlt='lønna')
L.adj('spennende', 'spannend', 'spennende', 'spennende', 'Det var en spennende film.', 'Das war ein spannender Film.')
L.adj('godt betalt', 'gut bezahlt', 'godt betalt', 'godt betalte', 'Jobben er godt betalt.', 'Die Arbeit ist gut bezahlt.')
L.verb('leke', 'spielen (Kinder)', 'leker', 'lekte', 'har lekt', 'Barna som leker ute, er glade.', 'Die Kinder, die draußen spielen, sind fröhlich.')
L.verb('anbefale', 'empfehlen', 'anbefaler', 'anbefalte', 'har anbefalt', 'Boka du anbefalte, var fantastisk.', 'Das Buch, das du empfohlen hast, war fantastisch.')
L.verb('snakke om', 'sprechen über', 'snakker om', 'snakket om', 'har snakket om', 'Er det filmen du snakket om?', 'Ist das der Film, über den du gesprochen hast?')
L.examples([('Kjenner du mannen som bor i første etasje?', 'Kennst du den Mann, der im ersten Stock wohnt?'), ('Boka du anbefalte, var fantastisk.', 'Das Buch, das du empfohlen hast, war fantastisch.'),
            ('Jeg vil ha en jobb som er spennende.', 'Ich will eine Arbeit, die spannend ist.'), ('Det er kafeen vi snakket om.', 'Das ist das Café, über das wir gesprochen haben.'), ('Folk som ikke liker snø, bør ikke bo i Tromsø.', 'Leute, die keinen Schnee mögen, sollten nicht in Tromsø wohnen.')])
L.dialog('På festen', 'Auf einer Party zeigt eine Gastgeberin ihrem Gast die anderen Gäste.', ('Vertinne', 'Gjest'), [
    ('A', 'Ser du mannen som står ved vinduet?', 'Siehst du den Mann, der am Fenster steht?'),
    ('B', 'Han med den røde genseren?', 'Der mit dem roten Pullover?'),
    ('A', 'Ja, det er Lars, kollegaen jeg fortalte om. Han som skriver bøker.', 'Ja, das ist Lars, der Kollege, von dem ich erzählt habe. Der, der Bücher schreibt.'),
    ('B', 'Å, er det han som skrev krimromanen du ga meg?', 'Oh, ist das der, der den Krimi geschrieben hat, den du mir geschenkt hast?'),
    ('A', 'Akkurat. Og kvinnen som snakker med ham, er kona hans.', 'Genau. Und die Frau, die mit ihm redet, ist seine Frau.'),
    ('B', 'Jeg må si at boka var den beste jeg har lest i år!', 'Ich muss sagen, das Buch war das beste, das ich dieses Jahr gelesen habe!')])
L.cw('Kjenner du kvinnen ___ står der?', 'Kennst du die Frau, die dort steht?', ['som', 'at', 'hvem'], 'som', 'A2-som')
L.cw('Det er huset vi bor ___.', 'Das ist das Haus, in dem wir wohnen.', ['i', 'som', 'på'], 'i', 'A2-som')
L.cw('Jeg vil ha en jobb som ___ er så stressende.', 'Ich will eine Arbeit, die nicht so stressig ist.', ['ikke', 'aldri ikke', 'er ikke'], 'ikke', 'A2-som')
L.pick('In welchem Satz darf man «som» weglassen?', ['Filmen som vi så, var bra.', 'Filmen som gikk i går, var bra.', 'Mannen som bor her, er snill.'], 'Filmen som vi så, var bra.', rule='A2-som', expl='«som» ist hier Objekt (vi så filmen).')
L.pick('die Stadt, in der ich wohne', ['byen jeg bor i', 'byen i som jeg bor', 'byen som i jeg bor'], 'byen jeg bor i', rule='A2-som')
L.build('Das Buch, das du empfohlen hast, war fantastisch.', 'Boka du anbefalte, var fantastisk.', ['hvilken'], 'A2-som')
L.build('Kennst du den Mann, der hier wohnt?', 'Kjenner du mannen som bor her?', ['hvem'], 'A2-som')
L.fix('Barna leker ute er glade.', 'Barna som leker ute, er glade.', 'missing', 'som als Subjekt darf nicht fehlen.', 'A2-som')
L.fix('Det var en film som var ikke spennende.', 'Det var en film som ikke var spennende.', 'order', 'Relativsatz: ikke vor dem Verb.', 'A2-som')
L.tno('Kennst du die Frau, die dort steht?', 'Kjenner du kvinnen som står der?', 'A2-som')
L.tno('Das ist das Café, über das wir gesprochen haben.', ['Det er kafeen vi snakket om.', 'Det er kafeen som vi snakket om.', 'Det er kaféen vi snakket om.'], 'A2-som')
L.tno('Ich will eine Arbeit, die spannend ist.', 'Jeg vil ha en jobb som er spennende.', 'A2-som')
L.tno('Leute, die keinen Schnee mögen, sollten nicht in Tromsø wohnen.', 'Folk som ikke liker snø, bør ikke bo i Tromsø.', 'A2-som')
L.tde('Kollegaen som jeg jobber med, er fra Polen.', ['Der Kollege, mit dem ich arbeite, ist aus Polen.', 'Die Kollegin, mit der ich arbeite, ist aus Polen.'], 'A2-som')
L.listen('Wo steht Lars?', 'Ser du mannen som står ved vinduet?', ['Am Fenster', 'An der Tür', 'In der Küche'], 'Am Fenster')
L.listen('Was macht Lars beruflich nebenbei?', 'Han som skriver bøker.', ['Er schreibt Bücher.', 'Er malt.', 'Er kocht.'], 'Er schreibt Bücher.')
L.dict('Kjenner du mannen som bor i første etasje?', 'Kennst du den Mann, der im ersten Stock wohnt?')
L.dict('Det er kafeen vi snakket om.', 'Das ist das Café, über das wir gesprochen haben.')
L.open('Beschreibe deinen Traumjob, deine Traumwohnung und deinen Traumpartner mit Relativsätzen (je 1–2 Sätze).',
       ['som', 'en jobb som', 'en leilighet som', 'en person som', 'ikke'],
       'Jeg vil ha en jobb som er spennende og godt betalt. Jeg drømmer om en leilighet som har balkong og ligger nær sjøen. Jeg vil bo sammen med en person som liker å reise og som ikke er sur om morgenen.',
       ['som als Subjekt nicht weglassen.', 'ikke im Relativsatz vor dem Verb.', 'Präposition am Ende.'])
L.speak('Ser du mannen som står ved vinduet? Det er kollegaen jeg fortalte om.', 'Siehst du den Mann am Fenster? Das ist der Kollege, von dem ich erzählt habe.')
L.save()

# ---------------- L03 Hilfsverben im Nebensatz und Zusammenfassung ----------------
L = Lesson('A2-M09-L03', 'Lange Sätze bauen: Haupt- und Nebensatz kombiniert',
           ['Nebensätze mit Hilfsverb und Satzadverb bilden', 'Jeg tror ikke at … und Jeg tror at … ikke … unterscheiden', 'Lange Sätze mit mehreren Nebensätzen sicher bauen'], 'A2-M09-L02')
L.rule('A2-lange-setninger', 'Hilfsverben und Adverbien im Nebensatz',
       ['Mit Hilfsverb: Subjunktion + Subjekt + Adverb + Hilfsverb + Hauptverb: … fordi jeg ikke har spist. … hvis du ikke kan komme. … at hun aldri har vært der.',
        'Negation im Haupt- oder Nebensatz: Jeg tror ikke at han kommer (Ich glaube nicht, dass er kommt) – Jeg tror at han ikke kommer (Ich glaube, dass er nicht kommt). Beides ist möglich, die erste Form ist im Gespräch häufiger.',
        'Mehrere Nebensätze: Hun sa at hun ikke kom fordi hun var syk. Jeder Nebensatz hat Subjekt + (Adverb) + Verb.',
        'Ein vorangestellter Nebensatz – egal wie lang – ist Position 1: Hvis du ikke har tid i morgen fordi du jobber, kan vi møtes på fredag.'],
       ex=[('Jeg er sulten fordi jeg ikke har spist frokost.', 'Ich habe Hunger, weil ich nicht gefrühstückt habe.'), ('Hun sa at hun aldri hadde sett snø før.', 'Sie sagte, dass sie vorher nie Schnee gesehen hatte.'),
           ('Selv om vi ikke hadde tid, hjalp vi ham.', 'Obwohl wir keine Zeit hatten, haben wir ihm geholfen.')],
       mistakes=[('… fordi jeg har ikke spist.', '… fordi jeg ikke har spist.', 'Adverb vor dem Hilfsverb.'), ('… at hun har aldri vært der.', '… at hun aldri har vært der.', 'Adverb vor dem Hilfsverb.')])
L.verb('rekke', 'schaffen (zeitlich)', 'rekker', 'rakk', 'har rukket', 'Jeg rakk ikke å spise.', 'Ich habe es nicht geschafft zu essen.')
L.verb('bestemme seg', 'sich entscheiden', 'bestemmer seg', 'bestemte seg', 'har bestemt seg', 'Jeg har ikke bestemt meg ennå.', 'Ich habe mich noch nicht entschieden.')
L.verb('melde seg på', 'sich anmelden', 'melder seg på', 'meldte seg på', 'har meldt seg på', 'Jeg har meldt meg på kurset.', 'Ich habe mich für den Kurs angemeldet.')
L.verb('bekymre seg', 'sich Sorgen machen', 'bekymrer seg', 'bekymret seg', 'har bekymret seg', 'Ikke bekymre deg!', 'Mach dir keine Sorgen!')
L.noun('frist', 'm', 'Frist', 'fristen', 'frister', 'fristene', 'Fristen er på fredag.', 'Die Frist ist am Freitag.')
L.noun('søknad', 'm', 'Bewerbung, Antrag', 'søknaden', 'søknader', 'søknadene', 'Har du sendt søknaden?', 'Hast du die Bewerbung abgeschickt?')
L.word('ennå', 'noch', 'adverb', 'Jeg har ikke svart ennå.', 'Ich habe noch nicht geantwortet.')
L.word('sannsynligvis', 'wahrscheinlich', 'adverb', 'Hun kommer sannsynligvis i morgen.', 'Sie kommt wahrscheinlich morgen.')
L.examples([('Jeg tror ikke at det blir regn.', 'Ich glaube nicht, dass es regnet.'), ('Hun sa at hun ikke hadde fått e-posten.', 'Sie sagte, dass sie die E-Mail nicht bekommen hatte.'),
            ('Selv om fristen var i går, har jeg ikke sendt søknaden ennå.', 'Obwohl die Frist gestern war, habe ich die Bewerbung noch nicht abgeschickt.'), ('Hvis du ikke har meldt deg på, må du gjøre det i dag.', 'Wenn du dich nicht angemeldet hast, musst du es heute tun.'),
            ('Jeg er glad fordi jeg endelig har bestemt meg.', 'Ich bin froh, weil ich mich endlich entschieden habe.')])
L.dialog('Søknadsfristen', 'Zwei Studierende reden über eine Bewerbung.', ('Amir', 'Julie'), [
    ('A', 'Har du sendt søknaden til masterstudiet?', 'Hast du die Bewerbung für den Master abgeschickt?'),
    ('B', 'Nei, fordi jeg ikke har bestemt meg ennå.', 'Nein, weil ich mich noch nicht entschieden habe.'),
    ('A', 'Men visste du ikke at fristen er i morgen?', 'Aber wusstest du nicht, dass die Frist morgen ist?'),
    ('B', 'Jo, men jeg er redd for at jeg ikke kommer inn.', 'Doch, aber ich habe Angst, dass ich nicht angenommen werde.'),
    ('A', 'Hvis du ikke søker, kommer du i hvert fall ikke inn!', 'Wenn du dich nicht bewirbst, kommst du jedenfalls nicht rein!'),
    ('B', 'Du har rett. Jeg sender den i kveld.', 'Du hast recht. Ich schicke sie heute Abend ab.')])
L.pick('…, weil ich nicht gefrühstückt habe.', ['…, fordi jeg ikke har spist frokost.', '…, fordi jeg har ikke spist frokost.', '…, fordi jeg har spist ikke frokost.'], '…, fordi jeg ikke har spist frokost.', rule='A2-lange-setninger')
L.pick('Sie sagte, dass sie nie dort gewesen war.', ['Hun sa at hun aldri hadde vært der.', 'Hun sa at hun hadde aldri vært der.', 'Hun sa at aldri hun hadde vært der.'], 'Hun sa at hun aldri hadde vært der.', rule='A2-lange-setninger')
L.build('Ich glaube nicht, dass es regnet.', 'Jeg tror ikke at det blir regn.', ['regner'], 'A2-lange-setninger')
L.build('Wenn du dich nicht angemeldet hast, musst du es heute tun.', 'Hvis du ikke har meldt deg på, må du gjøre det i dag.', ['du'], 'A2-lange-setninger')
L.fix('Jeg er glad fordi jeg har endelig bestemt meg.', 'Jeg er glad fordi jeg endelig har bestemt meg.', 'order', 'Adverb vor dem Hilfsverb im Nebensatz.', 'A2-lange-setninger')
L.fix('Selv om vi hadde ikke tid, hjalp vi ham.', 'Selv om vi ikke hadde tid, hjalp vi ham.', 'order', 'ikke vor dem Verb im Nebensatz.', 'A2-lange-setninger')
L.fix('Hvis du ikke har tid, vi kan møtes i morgen.', 'Hvis du ikke har tid, kan vi møtes i morgen.', 'order', 'Inversion nach dem Nebensatz.', 'A2-lange-setninger')
L.gap('Hun sa at hun ___ ___ fått e-posten.', 'Sie sagte, dass sie die E-Mail nicht bekommen hatte.', 'ikke hadde', 'A2-lange-setninger', expl='Im Nebensatz: ikke vor dem Hilfsverb.')
L.tno('Ich habe Hunger, weil ich nicht gefrühstückt habe.', 'Jeg er sulten fordi jeg ikke har spist frokost.', 'A2-lange-setninger')
L.tno('Obwohl wir keine Zeit hatten, haben wir ihm geholfen.', 'Selv om vi ikke hadde tid, hjalp vi ham.', 'A2-lange-setninger', [('vi hjalp', 'order', 'Inversion: hjalp vi.')])
L.tno('Mach dir keine Sorgen!', 'Ikke bekymre deg!', 'A2-lange-setninger')
L.tno('Ich habe Angst, dass ich nicht angenommen werde.', ['Jeg er redd for at jeg ikke kommer inn.', 'Jeg er redd at jeg ikke kommer inn.'], 'A2-lange-setninger')
L.tde('Hvis du ikke søker, kommer du i hvert fall ikke inn!', ['Wenn du dich nicht bewirbst, kommst du jedenfalls nicht rein!', 'Wenn du dich nicht bewirbst, wirst du auf jeden Fall nicht angenommen!'], 'A2-lange-setninger')
L.listen('Warum hat Julie die Bewerbung nicht abgeschickt?', 'Nei, fordi jeg ikke har bestemt meg ennå.', ['Sie hat sich noch nicht entschieden.', 'Die Frist ist vorbei.', 'Sie hat keine Zeit.'], 'Sie hat sich noch nicht entschieden.')
L.listen('Wann ist die Frist?', 'Men visste du ikke at fristen er i morgen?', ['Morgen', 'Heute', 'Nächste Woche'], 'Morgen')
L.dict('Hun sa at hun ikke hadde fått e-posten.', 'Sie sagte, dass sie die E-Mail nicht bekommen hatte.')
L.dict('Selv om vi ikke hadde tid, hjalp vi ham.', 'Obwohl wir keine Zeit hatten, haben wir ihm geholfen.')
L.reading('Ny i jobben', [('Marta har jobbet på et sykehjem i Bergen siden august.', 'Marta arbeitet seit August in einem Pflegeheim in Bergen.'),
                          ('Den første uka var vanskelig fordi hun ikke forsto dialekten.', 'Die erste Woche war schwierig, weil sie den Dialekt nicht verstand.'),
                          ('Kollegaene som hun jobber med, var tålmodige og forklarte alt to ganger.', 'Die Kollegen, mit denen sie arbeitet, waren geduldig und erklärten alles zweimal.'),
                          ('Hun sier at hun aldri har lært så mye på så kort tid.', 'Sie sagt, dass sie noch nie so viel in so kurzer Zeit gelernt hat.'),
                          ('Selv om hun ikke snakker bergensk ennå, forstår hun nesten alt nå.', 'Obwohl sie noch kein Bergensisch spricht, versteht sie jetzt fast alles.')],
          [('Warum war die erste Woche schwierig?', ['Sie verstand den Dialekt nicht.', 'Die Kollegen waren unfreundlich.', 'Sie war krank.'], 'Sie verstand den Dialekt nicht.'),
           ('Wie waren die Kollegen?', ['Geduldig', 'Streng', 'Neu'], 'Geduldig'),
           ('Spricht Marta jetzt Bergensisch?', ['Nein, noch nicht', 'Ja, fließend', 'Ein bisschen'], 'Nein, noch nicht')])
L.essay('Schreibe über deinen ersten Monat in einer neuen Stadt, Schule oder Arbeit (60–80 Wörter). Benutze mindestens vier verschiedene Nebensätze, zwei davon mit ikke oder aldri.',
        ['fordi … ikke', 'som', 'at … aldri', 'selv om', 'da'],
        'Da jeg begynte i ny jobb, kjente jeg ingen. Den første uka var vanskelig fordi jeg ikke forsto alle ordene. Kollegaen som satt ved siden av meg, hjalp meg mye. Selv om jeg ikke snakket perfekt norsk, var alle tålmodige. Nå sier sjefen at jeg aldri har gjort en stor feil. Jeg er glad for at jeg ikke ga opp.',
        ['Adverb vor dem Verb im Nebensatz.', 'Inversion nach vorangestelltem Nebensatz.', 'som-Sätze korrekt.'], minWords=60)
L.speak('Jeg har ikke sendt søknaden fordi jeg ikke har bestemt meg ennå.', 'Ich habe die Bewerbung nicht abgeschickt, weil ich mich noch nicht entschieden habe.')
L.save()
