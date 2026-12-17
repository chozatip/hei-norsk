import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Körper und Beschwerden ----------------
L = Lesson('A2-M16-L01', 'Jeg har vondt i hodet: Körper und Beschwerden',
           ['Körperteile benennen', 'Schmerzen und Symptome beschreiben', 'Sagen, wie es einem geht'], 'A2-M15-L03')
L.rule('A2-vondt', 'Schmerzen und Symptome',
       ['Schmerzen: ha vondt i + Körperteil (bestimmt): Jeg har vondt i hodet / i magen / i ryggen. Frage: Hvor har du vondt?',
        'Symptome mit «ha»: ha feber, ha hoste (Husten), ha snue (Schnupfen), ha kvalme (Übelkeit).',
        'Zustände mit «være»: være syk, være forkjølet (erkältet), være svimmel (schwindlig), være sliten.',
        'Gefühl: Jeg føler meg dårlig / bedre. Hvordan føler du deg? – Det går bedre.'],
       table=(['Norwegisch', 'Deutsch'], [['Jeg har vondt i hodet.', 'Ich habe Kopfschmerzen.'], ['Jeg har vondt i halsen.', 'Ich habe Halsschmerzen.'], ['Jeg har feber.', 'Ich habe Fieber.'],
                                         ['Jeg er forkjølet.', 'Ich bin erkältet.'], ['Jeg er svimmel.', 'Mir ist schwindlig.'], ['Jeg har kvalme.', 'Mir ist übel.']]),
       ex=[('Jeg har hatt vondt i ryggen i tre dager.', 'Ich habe seit drei Tagen Rückenschmerzen.'), ('Barnet har feber og hoste.', 'Das Kind hat Fieber und Husten.'), ('Hun er forkjølet og blir hjemme.', 'Sie ist erkältet und bleibt zu Hause.')],
       mistakes=[('Jeg har hodepine i hodet.', 'Jeg har vondt i hodet.', 'vondt i + Körperteil (oder: Jeg har hodepine).'), ('Jeg er feber.', 'Jeg har feber.', 'feber mit «ha».'), ('Jeg har vondt i min rygg.', 'Jeg har vondt i ryggen.', 'Körperteile meist bestimmt, ohne Possessiv.')])
for w, g, tr, d, ip, dp, ex, extr in [
    ('hode', 'n', 'Kopf', 'hodet', 'hoder', 'hodene', 'Jeg har vondt i hodet.', 'Ich habe Kopfschmerzen.'),
    ('hals', 'm', 'Hals', 'halsen', 'halser', 'halsene', 'Halsen er sår.', 'Der Hals tut weh.'),
    ('mage', 'm', 'Bauch, Magen', 'magen', 'mager', 'magene', 'Jeg har vondt i magen.', 'Ich habe Bauchschmerzen.'),
    ('rygg', 'm', 'Rücken', 'ryggen', 'rygger', 'ryggene', 'Ryggen min er stiv.', 'Mein Rücken ist steif.'),
    ('arm', 'm', 'Arm', 'armen', 'armer', 'armene', 'Han brakk armen.', 'Er hat sich den Arm gebrochen.'),
    ('bein', 'n', 'Bein; Knochen', 'beinet', 'bein', 'beina', 'Hun har vondt i beinet.', 'Ihr tut das Bein weh.'),
    ('fot', 'm', 'Fuß', 'foten', 'føtter', 'føttene', 'Jeg har vondt i foten.', 'Mir tut der Fuß weh.'),
    ('hånd', 'f', 'Hand', 'hånda', 'hender', 'hendene', 'Vask hendene!', 'Wasch dir die Hände!'),
    ('øre', 'n', 'Ohr', 'øret', 'ører', 'ørene', 'Barnet har vondt i øret.', 'Das Kind hat Ohrenschmerzen.'),
    ('tann', 'f', 'Zahn', 'tanna', 'tenner', 'tennene', 'Jeg har vondt i en tann.', 'Ich habe Zahnschmerzen.')]:
    L.noun(w, g, tr, d, ip, dp, ex, extr)
L.mass('feber', 'm', 'Fieber', 'Hun har høy feber.', 'Sie hat hohes Fieber.')
L.mass('hoste', 'm', 'Husten', 'Jeg har hatt hoste i en uke.', 'Ich habe seit einer Woche Husten.')
L.mass('kvalme', 'm', 'Übelkeit', 'Jeg har kvalme.', 'Mir ist übel.')
L.adj('forkjølet', 'erkältet', 'forkjølet', 'forkjølete', 'Jeg er forkjølet.', 'Ich bin erkältet.')
L.adj('svimmel', 'schwindlig', 'svimmelt', 'svimle', 'Jeg er litt svimmel.', 'Mir ist etwas schwindlig.')
L.adj('vond', 'schmerzhaft, schlimm', 'vondt', 'vonde', 'Det gjør vondt!', 'Das tut weh!')
L.examples([('Hvor har du vondt? – Her, i magen.', 'Wo tut es weh? – Hier, im Bauch.'), ('Det gjør vondt når jeg svelger.', 'Es tut weh, wenn ich schlucke.'),
            ('Jeg har hatt hoste i over en uke.', 'Ich habe seit über einer Woche Husten.'), ('Han føler seg mye bedre i dag.', 'Er fühlt sich heute viel besser.'), ('Barna er forkjølet igjen.', 'Die Kinder sind schon wieder erkältet.')])
L.dialog('Syk', 'Eine Frau ruft am Morgen ihre Kollegin an.', ('Mette', 'Hanne'), [
    ('A', 'Hei Hanne, det er Mette. Jeg kommer ikke på jobb i dag.', 'Hallo Hanne, hier ist Mette. Ich komme heute nicht zur Arbeit.'),
    ('B', 'Å nei, er du syk?', 'Oh nein, bist du krank?'),
    ('A', 'Ja, jeg har feber og vondt i halsen. Jeg er helt slapp.', 'Ja, ich habe Fieber und Halsschmerzen. Ich bin völlig schlapp.'),
    ('B', 'Stakkars deg. Har du hoste også?', 'Du Arme. Hast du auch Husten?'),
    ('A', 'Litt. Jeg tror det er influensa.', 'Ein bisschen. Ich glaube, es ist Grippe.'),
    ('B', 'Bli i senga og drikk mye vann. God bedring!', 'Bleib im Bett und trink viel Wasser. Gute Besserung!')])
L.cw('Jeg har vondt i ___.', 'Ich habe Kopfschmerzen.', ['hodet', 'hode', 'mitt hode'], 'hodet', 'A2-vondt')
L.cw('Barnet ___ feber.', 'Das Kind hat Fieber.', ['har', 'er', 'blir'], 'har', 'A2-vondt')
L.cw('Jeg ___ forkjølet.', 'Ich bin erkältet.', ['er', 'har', 'føler'], 'er', 'A2-vondt')
L.cw('Det gjør ___ når jeg går.', 'Es tut weh, wenn ich gehe.', ['vondt', 'vond', 'vonde'], 'vondt', 'A2-vondt')
L.nform('fot', 'unbestimmt Plural', 'føtter', 'A2-vondt')
L.nform('hånd', 'unbestimmt Plural', 'hender', 'A2-vondt')
L.nform('tann', 'unbestimmt Plural', 'tenner', 'A2-vondt')
L.word_in('Kopf', 'hode', None, 'A2-vondt')
L.word_in('Rücken', 'rygg', None, 'A2-vondt')
L.word_in('Hals', 'hals', None, 'A2-vondt')
L.fix('Jeg er feber.', 'Jeg har feber.', 'word', 'Fieber mit «ha».', 'A2-vondt')
L.fix('Jeg har vondt i min mage.', 'Jeg har vondt i magen.', 'form', 'Körperteil bestimmt, ohne Possessiv.', 'A2-vondt')
L.tno('Ich habe Halsschmerzen.', 'Jeg har vondt i halsen.', 'A2-vondt')
L.tno('Mir ist schwindlig.', ['Jeg er svimmel.', 'Jeg føler meg svimmel.'], 'A2-vondt')
L.tno('Ich habe seit drei Tagen Rückenschmerzen.', 'Jeg har hatt vondt i ryggen i tre dager.', 'A2-vondt', [('har vondt i ryggen i tre', 'tense', 'Dauer bis jetzt: Perfekt (har hatt).')])
L.tno('Gute Besserung!', 'God bedring!', 'A2-vondt')
L.tde('Det gjør vondt når jeg svelger.', 'Es tut weh, wenn ich schlucke.', 'A2-vondt')
L.listen('Welche Beschwerden hat Mette?', 'Ja, jeg har feber og vondt i halsen.', ['Fieber und Halsschmerzen', 'Bauchschmerzen', 'Rückenschmerzen'], 'Fieber und Halsschmerzen')
L.listen('Was rät Hanne?', 'Bli i senga og drikk mye vann.', ['Im Bett bleiben und viel trinken', 'Zum Arzt gehen', 'Tabletten nehmen'], 'Im Bett bleiben und viel trinken')
L.listen_in('Welcher Körperteil? Schreibe das Wort.', 'ryggen', ['ryggen', 'rygg'])
L.dict('Hvor har du vondt? – Her, i magen.', 'Wo tut es weh? – Hier, im Bauch.')
L.dict('Barna er forkjølet igjen.', 'Die Kinder sind schon wieder erkältet.')
L.message('Du bist krank. Schreibe deiner Chefin eine kurze Nachricht: was dir fehlt, seit wann, und dass du heute nicht kommst.',
          ['jeg er syk', 'jeg har feber', 'vondt i', 'i dag', 'i morgen'],
          'Hei Kari! Jeg er dessverre syk i dag. Jeg har hatt feber siden i går kveld og har vondt i halsen. Jeg blir hjemme i dag og gir beskjed i morgen tidlig. Hilsen Jonas',
          ['vondt i + bestimmter Körperteil.', 'ha feber, være syk.', 'Perfekt für «seit».'], minWords=30)
L.speak('Jeg har feber og vondt i halsen.', 'Ich habe Fieber und Halsschmerzen.')
L.save()

# ---------------- L02 Beim Arzt ----------------
L = Lesson('A2-M16-L02', 'Hos fastlegen: beim Hausarzt',
           ['Einen Arzttermin vereinbaren', 'Beim Arzt Symptome genau beschreiben', 'Das norwegische Gesundheitssystem kennen (fastlege, legevakt, 113)'], 'A2-M16-L01')
L.text('Helse i Norge', ['In Norwegen hat jede Person einen festen Hausarzt, den «fastlege». Man bestellt einen Termin («time») per Telefon oder online über helsenorge.no.',
                         'Abends, nachts und am Wochenende hilft die «legevakt» (ärztlicher Notdienst, Telefon 116 117).',
                         'Bei Lebensgefahr ruft man 113 (Rettungsdienst). Medikamente bekommt man mit einem «resept» in der Apotheke.',
                         'Wer krank ist und nicht arbeiten kann, braucht ab dem vierten Tag meist eine «sykmelding» vom Arzt; die ersten Tage reicht oft eine «egenmelding».'])
L.rule('A2-hos-legen', 'Wichtige Sätze beim Arzt',
       ['Termin: Jeg vil gjerne bestille time. Har du en ledig time i dag?',
        'Beschwerden: Jeg har hatt vondt i … siden … / i … dager. Det begynte i går. Det gjør vondt når jeg …',
        'Arzt fragt: Hva kan jeg hjelpe deg med? Hvor lenge har du hatt det sånn? Bruker du noen medisiner? Er du allergisk mot noe?',
        'Ergebnis: Jeg skriver ut en resept. Du må ta to tabletter tre ganger om dagen. Du får sykmelding i en uke.'],
       ex=[('Hvor lenge har du hatt feber? – Siden søndag.', 'Wie lange hast du schon Fieber? – Seit Sonntag.'), ('Jeg er allergisk mot penicillin.', 'Ich bin allergisch gegen Penicillin.')],
       mistakes=[('Jeg vil gjerne ha en termin.', 'Jeg vil gjerne bestille time.', 'Arzttermin = time.'), ('Jeg er allergisk for nøtter.', 'Jeg er allergisk mot nøtter.', 'allergisk MOT.')])
L.noun('fastlege', 'm', 'Hausarzt, Hausärztin', 'fastlegen', 'fastleger', 'fastlegene', 'Jeg må ringe fastlegen min.', 'Ich muss meinen Hausarzt anrufen.')
L.mass('legevakt', 'm', 'ärztlicher Notdienst', 'Om natta må du ringe legevakten.', 'Nachts musst du den Notdienst anrufen.')
L.noun('resept', 'm', 'Rezept (Medikament)', 'resepten', 'resepter', 'reseptene', 'Legen skrev ut en resept.', 'Die Ärztin hat ein Rezept ausgestellt.')
L.noun('medisin', 'm', 'Medikament', 'medisinen', 'medisiner', 'medisinene', 'Bruker du noen medisiner?', 'Nimmst du Medikamente?')
L.noun('tablett', 'm', 'Tablette', 'tabletten', 'tabletter', 'tablettene', 'Ta to tabletter om dagen.', 'Nimm zwei Tabletten am Tag.')
L.noun('sykmelding', 'm', 'Krankschreibung', 'sykmeldingen', 'sykmeldinger', 'sykmeldingene', 'Du får sykmelding i en uke.', 'Du wirst eine Woche krankgeschrieben.')
L.noun('undersøkelse', 'm', 'Untersuchung', 'undersøkelsen', 'undersøkelser', 'undersøkelsene', 'Undersøkelsen tar ti minutter.', 'Die Untersuchung dauert zehn Minuten.')
L.adj('allergisk', 'allergisch', 'allergisk', 'allergiske', 'Jeg er allergisk mot katter.', 'Ich bin allergisch gegen Katzen.')
L.verb('skrive ut', 'ausstellen, verschreiben', 'skriver ut', 'skrev ut', 'har skrevet ut', 'Legen skriver ut en resept.', 'Die Ärztin verschreibt ein Medikament.')
L.verb('undersøke', 'untersuchen', 'undersøker', 'undersøkte', 'har undersøkt', 'Legen undersøkte halsen min.', 'Der Arzt hat meinen Hals untersucht.')
L.examples([('Jeg vil gjerne bestille time hos fastlegen.', 'Ich möchte gern einen Termin beim Hausarzt.'), ('Hva kan jeg hjelpe deg med?', 'Wie kann ich dir helfen?'),
            ('Jeg har hatt vondt i øret siden fredag.', 'Ich habe seit Freitag Ohrenschmerzen.'), ('Du må ta én tablett morgen og kveld.', 'Du musst morgens und abends eine Tablette nehmen.'), ('Ring 113 hvis det er akutt!', 'Ruf 113 an, wenn es akut ist!')])
L.dialog('På legekontoret', 'Im Sprechzimmer.', ('Lege', 'Pasient'), [
    ('A', 'Hei, sett deg. Hva kan jeg hjelpe deg med?', 'Hallo, setz dich. Wie kann ich dir helfen?'),
    ('B', 'Jeg har hatt vondt i øret i fire dager, og i natt fikk jeg feber.', 'Ich habe seit vier Tagen Ohrenschmerzen, und heute Nacht habe ich Fieber bekommen.'),
    ('A', 'La meg se. … Ja, du har en betennelse. Er du allergisk mot noe?', 'Lass mich sehen. … Ja, du hast eine Entzündung. Bist du gegen etwas allergisch?'),
    ('B', 'Nei, ikke som jeg vet.', 'Nein, nicht dass ich wüsste.'),
    ('A', 'Da skriver jeg ut antibiotika. Ta én tablett tre ganger om dagen i en uke.', 'Dann verschreibe ich ein Antibiotikum. Nimm eine Woche lang dreimal am Tag eine Tablette.'),
    ('B', 'Takk. Trenger jeg sykmelding?', 'Danke. Brauche ich eine Krankschreibung?'),
    ('A', 'Du får sykmelding ut uka.', 'Du bist bis Ende der Woche krankgeschrieben.')])
L.cw('Jeg vil gjerne bestille ___ hos legen.', 'Ich möchte gern einen Termin beim Arzt.', ['time', 'termin', 'avtale'], 'time', 'A2-hos-legen')
L.cw('Jeg er allergisk ___ nøtter.', 'Ich bin allergisch gegen Nüsse.', ['mot', 'for', 'på'], 'mot', 'A2-hos-legen')
L.cw('Om natta kan du ringe ___.', 'Nachts kannst du den Notdienst anrufen.', ['legevakten', 'fastlegen', 'apoteket'], 'legevakten', 'A2-hos-legen')
L.cw('Legen ___ en resept.', 'Die Ärztin stellt ein Rezept aus.', ['skriver ut', 'skriver inn', 'skriver på'], 'skriver ut', 'A2-hos-legen')
L.cont('Hva kan jeg hjelpe deg med?', 'Wie kann ich dir helfen?', ['Jeg har hatt vondt i magen i to dager.', 'Jeg har vondt i to dager magen.', 'Jeg er vondt i magen.'], 'Jeg har hatt vondt i magen i to dager.', rule='A2-hos-legen')
L.cont('Bruker du noen medisiner?', 'Nimmst du Medikamente?', ['Nei, ingen.', 'Nei, jeg er ikke medisin.', 'Ja, jeg er allergisk.'], 'Nei, ingen.')
L.pick('Welche Nummer ruft man bei Lebensgefahr?', ['113', '116 117', '112'], '113', prompt='Wissen', rule='A2-hos-legen')
L.tno('Ich möchte gern einen Termin beim Hausarzt.', ['Jeg vil gjerne bestille time hos fastlegen.', 'Jeg vil gjerne ha time hos fastlegen.'], 'A2-hos-legen')
L.tno('Ich habe seit Freitag Ohrenschmerzen.', 'Jeg har hatt vondt i øret siden fredag.', 'A2-hos-legen')
L.tno('Nimm dreimal am Tag eine Tablette.', ['Ta én tablett tre ganger om dagen.', 'Ta en tablett tre ganger om dagen.', 'Ta en tablett tre ganger daglig.'], 'A2-hos-legen')
L.tno('Ich bin allergisch gegen Katzen.', 'Jeg er allergisk mot katter.', 'A2-hos-legen')
L.tde('Du får sykmelding ut uka.', ['Du bist bis Ende der Woche krankgeschrieben.', 'Du wirst bis Ende der Woche krankgeschrieben.'], 'A2-hos-legen')
L.listen('Wie lange hat der Patient schon Ohrenschmerzen?', 'Jeg har hatt vondt i øret i fire dager, og i natt fikk jeg feber.', ['Vier Tage', 'Seit heute Nacht', 'Eine Woche'], 'Vier Tage')
L.listen('Wie oft soll er die Tablette nehmen?', 'Ta én tablett tre ganger om dagen i en uke.', ['Dreimal am Tag', 'Einmal am Tag', 'Zweimal am Tag'], 'Dreimal am Tag')
L.dict('Jeg vil gjerne bestille time hos fastlegen.', 'Ich möchte gern einen Termin beim Hausarzt.')
L.dict('Ring 113 hvis det er akutt!', 'Ruf 113 an, wenn es akut ist!')
L.dbuild('Schreibe ein Telefongespräch (6 Zeilen): Du rufst beim Hausarzt an, beschreibst deine Beschwerden und bekommst einen Termin.',
         ['bestille time', 'jeg har hatt … i …', 'har du en ledig time', 'klokka'],
         'A: Legekontoret, dette er Anne.\nB: Hei, jeg vil gjerne bestille time. Jeg har hatt vondt i ryggen i en uke.\nA: Har du feber?\nB: Nei, men det gjør vondt når jeg sitter.\nA: Jeg har en ledig time i morgen klokka ti.\nB: Det passer fint. Takk!',
         ['bestille time.', 'Perfekt für Dauer.', 'Höfliche Formulierungen.'])
L.speak('Jeg har hatt vondt i øret i fire dager.', 'Ich habe seit vier Tagen Ohrenschmerzen.')
L.save()

# ---------------- L03 Ratschläge ----------------
L = Lesson('A2-M16-L03', 'Du bør hvile: Ratschläge und gesundes Leben',
           ['Ratschläge mit bør, burde und imperativ geben', 'In der Apotheke einkaufen', 'Über gesunde Gewohnheiten sprechen'], 'A2-M16-L02')
L.rule('A2-rad', 'Ratschläge geben',
       ['bør + Infinitiv (sollte): Du bør hvile. Du bør ikke røyke.',
        'burde + Infinitiv (höflicher, auch Kritik an Vergangenem): Du burde gå til legen. Du burde ha ringt tidligere.',
        'Imperativ (direkt): Hvil deg! Drikk mye vann! Ikke løft tunge ting!',
        'Weich: Kanskje du skulle … / Hva med å …? (Wie wäre es, wenn …?) Det er lurt å … (Es ist klug, …).'],
       ex=[('Du bør ligge i senga i et par dager.', 'Du solltest ein paar Tage im Bett bleiben.'), ('Det er lurt å gå en tur hver dag.', 'Es ist klug, jeden Tag spazieren zu gehen.'), ('Hva med å spise mer grønnsaker?', 'Wie wäre es, mehr Gemüse zu essen?')],
       mistakes=[('Du bør å hvile.', 'Du bør hvile.', 'Nach bør kein «å».'), ('Hva med spise mer frukt?', 'Hva med å spise mer frukt?', '«Hva med å» + Infinitiv.')])
L.noun('apotek', 'n', 'Apotheke', 'apoteket', 'apotek', 'apotekene', 'Apoteket er åpent til ni.', 'Die Apotheke hat bis neun geöffnet.')
L.mass('smertestillende', 'n', 'Schmerzmittel', 'Har du noe smertestillende?', 'Hast du ein Schmerzmittel?')
L.noun('plaster', 'n', 'Pflaster', 'plasteret', 'plastre', 'plastrene', 'Jeg trenger et plaster.', 'Ich brauche ein Pflaster.')
L.noun('halstablett', 'm', 'Halstablette', 'halstabletten', 'halstabletter', 'halstablettene', 'Halstabletter hjelper litt.', 'Halstabletten helfen ein bisschen.')
L.mass('søvn', 'm', 'Schlaf', 'Du trenger mer søvn.', 'Du brauchst mehr Schlaf.')
L.verb('hvile', 'sich ausruhen', 'hviler', 'hvilte', 'har hvilt', 'Du bør hvile deg.', 'Du solltest dich ausruhen.')
L.verb('løfte', 'heben', 'løfter', 'løftet', 'har løftet', 'Ikke løft tunge ting!', 'Heb keine schweren Sachen!')
L.verb('røyke', 'rauchen', 'røyker', 'røykte', 'har røykt', 'Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.')
L.verb('mosjonere', 'sich bewegen, Sport treiben', 'mosjonerer', 'mosjonerte', 'har mosjonert', 'Du bør mosjonere mer.', 'Du solltest dich mehr bewegen.')
L.adj('sunn', 'gesund', 'sunt', 'sunne', 'Fisk er sunt.', 'Fisch ist gesund.')
L.adj('lur', 'klug, schlau', 'lurt', 'lure', 'Det er lurt å sove nok.', 'Es ist klug, genug zu schlafen.')
L.examples([('Du bør ikke jobbe når du har feber.', 'Du solltest nicht arbeiten, wenn du Fieber hast.'), ('Har dere noe mot hoste?', 'Haben Sie etwas gegen Husten?'),
            ('Det er sunt å spise fisk to ganger i uka.', 'Es ist gesund, zweimal pro Woche Fisch zu essen.'), ('Du burde ha gått til legen tidligere.', 'Du hättest früher zum Arzt gehen sollen.'), ('Hva med å gå på ski i helga?', 'Wie wäre es mit Skifahren am Wochenende?')])
L.dialog('På apoteket', 'Ein Kunde in der Apotheke.', ('Kunde', 'Farmasøyt'), [
    ('A', 'Hei, har dere noe mot hoste? Jeg har hostet i en uke.', 'Hallo, haben Sie etwas gegen Husten? Ich huste seit einer Woche.'),
    ('B', 'Ja, denne hostesaften er god. Har du feber også?', 'Ja, dieser Hustensaft ist gut. Hast du auch Fieber?'),
    ('A', 'Nei, men jeg sover dårlig.', 'Nein, aber ich schlafe schlecht.'),
    ('B', 'Da bør du ta saften før du legger deg. Og drikk mye te med honning.', 'Dann solltest du den Saft vor dem Schlafengehen nehmen. Und trink viel Tee mit Honig.'),
    ('A', 'Og hvis det ikke blir bedre?', 'Und wenn es nicht besser wird?'),
    ('B', 'Hvis du fortsatt hoster om en uke, bør du gå til fastlegen.', 'Wenn du in einer Woche immer noch hustest, solltest du zum Hausarzt gehen.')])
L.cw('Du ___ hvile i noen dager.', 'Du solltest dich ein paar Tage ausruhen.', ['bør', 'bør å', 'må å'], 'bør', 'A2-rad')
L.cw('Du ___ ha ringt meg!', 'Du hättest mich anrufen sollen!', ['burde', 'bør', 'skal'], 'burde', 'A2-rad')
L.cw('Hva med ___ gå en tur?', 'Wie wäre es mit einem Spaziergang?', ['å', '–', 'til'], 'å', 'A2-rad')
L.cw('Det er ___ å sove nok.', 'Es ist klug, genug zu schlafen.', ['lurt', 'lur', 'lure'], 'lurt', 'A2-rad')
L.cw('Fisk er ___.', 'Fisch ist gesund.', ['sunt', 'sunn', 'sunne'], 'sunt', 'A2-rad', 'Allgemeine Aussage («Fisch im Allgemeinen») → Neutrumform: Fisk er sunt.')
L.pick('Heb nichts Schweres!', ['Ikke løft tunge ting!', 'Løft ikke tunge ting!', 'Du ikke løfter tunge ting!'], 'Ikke løft tunge ting!', rule='A2-rad')
L.fix('Du bør å drikke mer vann.', 'Du bør drikke mer vann.', 'extra', 'Nach bør kein «å».', 'A2-rad')
L.fix('Hva med spise mer frukt?', 'Hva med å spise mer frukt?', 'missing', '«Hva med å» + Infinitiv.', 'A2-rad')
L.tno('Du solltest nicht arbeiten, wenn du Fieber hast.', 'Du bør ikke jobbe når du har feber.', 'A2-rad')
L.tno('Haben Sie etwas gegen Kopfschmerzen?', ['Har dere noe mot hodepine?', 'Har dere noe mot vondt i hodet?'], 'A2-rad')
L.tno('Du hättest früher zum Arzt gehen sollen.', 'Du burde ha gått til legen tidligere.', 'A2-rad')
L.tno('Trink viel Wasser!', 'Drikk mye vann!', 'A2-rad')
L.tde('Det er sunt å spise fisk to ganger i uka.', ['Es ist gesund, zweimal pro Woche Fisch zu essen.', 'Es ist gesund, zweimal in der Woche Fisch zu essen.'], 'A2-rad')
L.listen('Wann soll der Kunde den Saft nehmen?', 'Da bør du ta saften før du legger deg.', ['Vor dem Schlafengehen', 'Nach dem Essen', 'Morgens'], 'Vor dem Schlafengehen')
L.listen('Wann soll er zum Arzt?', 'Hvis du fortsatt hoster om en uke, bør du gå til fastlegen.', ['Wenn er in einer Woche noch hustet', 'Sofort', 'Morgen'], 'Wenn er in einer Woche noch hustet')
L.dict('Du bør ikke jobbe når du har feber.', 'Du solltest nicht arbeiten, wenn du Fieber hast.')
L.dict('Har dere noe mot hoste?', 'Haben Sie etwas gegen Husten?')
L.reading('Fem råd for en bedre vinter', [('Gå ut i dagslyset hver dag, også når det er kaldt.', 'Geh jeden Tag ins Tageslicht, auch wenn es kalt ist.'),
                                          ('Spis fet fisk, for den gir deg D-vitamin.', 'Iss fetten Fisch, denn er gibt dir Vitamin D.'),
                                          ('Du bør sove sju til ni timer hver natt.', 'Du solltest jede Nacht sieben bis neun Stunden schlafen.'),
                                          ('Det er lurt å mosjonere minst tre ganger i uka.', 'Es ist klug, sich mindestens dreimal pro Woche zu bewegen.'),
                                          ('Og husk: Møt venner, selv om det er mørkt og kaldt!', 'Und denk dran: Triff Freunde, auch wenn es dunkel und kalt ist!')],
          [('Warum soll man fetten Fisch essen?', ['Wegen Vitamin D', 'Weil er billig ist', 'Wegen der Kälte'], 'Wegen Vitamin D'),
           ('Wie viele Stunden soll man schlafen?', ['Sieben bis neun', 'Fünf bis sechs', 'Zehn'], 'Sieben bis neun'),
           ('Wie oft soll man sich bewegen?', ['Mindestens dreimal pro Woche', 'Jeden Tag', 'Einmal pro Woche'], 'Mindestens dreimal pro Woche')])
L.open('Eine Freundin schläft schlecht und ist immer müde. Gib ihr 5 Ratschläge mit bør, imperativ, «Det er lurt å …» und «Hva med å …?».',
       ['du bør', 'ikke …', 'det er lurt å', 'hva med å'],
       'Du bør legge deg før klokka elleve. Ikke drikk kaffe etter klokka fire. Det er lurt å gå en tur om ettermiddagen. Hva med å lese en bok i stedet for å se på mobilen? Og du bør snakke med fastlegen hvis det ikke blir bedre.',
       ['bør ohne å.', 'Imperativ = Infinitiv ohne -e (bei kurzen Verben).', 'Hva med å + Infinitiv.'])
L.speak('Du bør hvile og drikke mye vann.', 'Du solltest dich ausruhen und viel Wasser trinken.')
L.save()
