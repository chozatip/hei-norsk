import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Formen ----------------
L = Lesson('B1-M02-L01', 'Pluskvamperfektum: hadde gjort',
           ['Das Plusquamperfekt sicher bilden, auch bei unregelmäßigen Verben', 'Die Vorvergangenheit klar von der Vergangenheit abgrenzen'], 'B1-M01-L03')
L.rule('B1-pluskv-form', 'Bildung: hadde + Perfektpartizip',
       ['Form: hadde + Perfektpartizip – für alle Personen gleich: jeg/du/hun/vi/de hadde spist.',
        'Regelmäßige Partizipien: -et (snakket), -t (kjøpt), -d (prøvd), -dd (bodd).',
        'Wichtige unregelmäßige: vært, hatt, gått, kommet, sett, gjort, sagt, gitt, tatt, skrevet, funnet, drukket, sovet, sittet, ligget, stått, truffet, forstått, glemt, visst.',
        'Bewegung und Veränderung: Neben «hadde» ist «var» möglich: Han var reist / hadde reist. Bei B1 genügt «hadde».',
        'Verneinung: hadde ikke + Partizip: Jeg hadde ikke sett ham før.'],
       formula='hadde (ikke) + Perfektpartizip',
       table=(['Infinitiv', 'Präteritum', 'Plusquamperfekt'], [['være', 'var', 'hadde vært'], ['gå', 'gikk', 'hadde gått'], ['se', 'så', 'hadde sett'], ['gjøre', 'gjorde', 'hadde gjort'], ['ta', 'tok', 'hadde tatt'], ['finne', 'fant', 'hadde funnet'], ['vite', 'visste', 'hadde visst'], ['treffe', 'traff', 'hadde truffet']]),
       ex=[('Da vi kom, hadde filmen allerede begynt.', 'Als wir kamen, hatte der Film schon begonnen.'), ('Jeg hadde aldri sett snø før jeg flyttet hit.', 'Ich hatte nie Schnee gesehen, bevor ich hierher zog.'), ('Hun hadde glemt nøklene på jobben.', 'Sie hatte die Schlüssel bei der Arbeit vergessen.')],
       mistakes=[('Jeg hadde gikk.', 'Jeg hadde gått.', 'Nach «hadde» kommt das Partizip, nicht das Präteritum.'), ('Hun hadde skrevd et brev.', 'Hun hadde skrevet et brev.', 'skrive – skrevet (unregelmäßig).'), ('Vi hadde ikke vist det.', 'Vi hadde ikke visst det.', 'vite – visst (mit zwei s).')])
L.verb('begynne', 'beginnen', 'begynner', 'begynte', 'har begynt', 'Kurset hadde allerede begynt.', 'Der Kurs hatte schon begonnen.')
L.verb('vite', 'wissen', 'vet', 'visste', 'har visst', 'Jeg hadde ikke visst det.', 'Ich hatte es nicht gewusst.')
L.verb('treffe', 'treffen', 'treffer', 'traff', 'har truffet', 'Vi hadde truffet hverandre før.', 'Wir hatten uns schon vorher getroffen.')
L.verb('forsvinne', 'verschwinden', 'forsvinner', 'forsvant', 'har forsvunnet', 'Sykkelen hadde forsvunnet.', 'Das Fahrrad war verschwunden.')
L.verb('stjele', 'stehlen', 'stjeler', 'stjal', 'har stjålet', 'Noen hadde stjålet lommeboka mi.', 'Jemand hatte mein Portemonnaie gestohlen.')
L.verb('bryte', 'brechen', 'bryter', 'brøt', 'har brutt', 'Han hadde brutt beinet.', 'Er hatte sich das Bein gebrochen.')
L.verb('velge', 'wählen', 'velger', 'valgte', 'har valgt', 'Hun hadde valgt feil.', 'Sie hatte falsch gewählt.')
L.verb('fryse', 'frieren', 'fryser', 'frøs', 'har frosset', 'Vannet hadde frosset til is.', 'Das Wasser war zu Eis gefroren.')
L.phrase('på forhånd', 'im Voraus, vorher', 'Vi hadde bestilt bord på forhånd.', 'Wir hatten vorher einen Tisch reserviert.')
L.examples([('Da politiet kom, hadde tyven allerede forsvunnet.', 'Als die Polizei kam, war der Dieb schon verschwunden.'), ('Jeg skjønte at jeg hadde tatt feil buss.', 'Ich merkte, dass ich den falschen Bus genommen hatte.'),
            ('Vi hadde ikke spist på hele dagen.', 'Wir hatten den ganzen Tag nichts gegessen.'), ('Hadde du vært i Norge før du flyttet hit?', 'Warst du schon in Norwegen gewesen, bevor du hierher gezogen bist?'), ('Hun var trøtt fordi hun hadde sovet dårlig.', 'Sie war müde, weil sie schlecht geschlafen hatte.')])
L.dialog('Etter ferien', 'Zwei Kolleginnen am ersten Arbeitstag nach dem Urlaub.', ('Hege', 'Sanna'), [
    ('A', 'Velkommen tilbake! Hvordan var turen?', 'Willkommen zurück! Wie war die Reise?'),
    ('B', 'Litt kaotisk. Da vi kom til flyplassen, hadde flyet allerede gått.', 'Etwas chaotisch. Als wir am Flughafen ankamen, war das Flugzeug schon weg.'),
    ('A', 'Nei! Hva hadde skjedd?', 'Nein! Was war passiert?'),
    ('B', 'Vi hadde sett feil på billetten. Avgangen var klokka seks, ikke klokka ni.', 'Wir hatten uns auf dem Ticket verlesen. Abflug war um sechs, nicht um neun.'),
    ('A', 'Så dumt. Fikk dere nye billetter?', 'Wie dumm. Habt ihr neue Tickets bekommen?'),
    ('B', 'Ja, men de var dyre. Heldigvis hadde vi tegnet reiseforsikring.', 'Ja, aber die waren teuer. Zum Glück hatten wir eine Reiseversicherung abgeschlossen.')])
L.cw('Da vi kom, ___ filmen begynt.', 'Als wir kamen, hatte der Film begonnen.', ['hadde', 'har', 'var'], 'hadde', 'B1-pluskv-form')
L.cw('Jeg hadde aldri ___ snø før.', 'Ich hatte noch nie Schnee gesehen.', ['sett', 'så', 'se'], 'sett', 'B1-pluskv-form')
L.cw('Hun hadde ___ et langt brev.', 'Sie hatte einen langen Brief geschrieben.', ['skrevet', 'skrev', 'skrevd'], 'skrevet', 'B1-pluskv-form')
L.cw('Noen hadde ___ sykkelen min.', 'Jemand hatte mein Fahrrad gestohlen.', ['stjålet', 'stjal', 'stjelt'], 'stjålet', 'B1-pluskv-form')
L.cw('Vi hadde ikke ___ det.', 'Wir hatten es nicht gewusst.', ['visst', 'vist', 'visste'], 'visst', 'B1-pluskv-form')
L.cw('Vannet hadde ___ til is.', 'Das Wasser war zu Eis gefroren.', ['frosset', 'frøs', 'fryst'], 'frosset', 'B1-pluskv-form')
L.vconj('gå – Plusquamperfekt (jeg)', 'unregelmäßig', ['jeg hadde gått', 'hadde gått'], 'B1-pluskv-form')
L.vconj('treffe – Plusquamperfekt (vi)', 'unregelmäßig', ['vi hadde truffet', 'hadde truffet'], 'B1-pluskv-form')
L.vconj('bryte – Plusquamperfekt (han)', 'unregelmäßig', ['han hadde brutt', 'hadde brutt'], 'B1-pluskv-form')
L.vconj('forsvinne – Plusquamperfekt (den)', 'unregelmäßig', ['den hadde forsvunnet', 'hadde forsvunnet', 'den var forsvunnet'], 'B1-pluskv-form')
L.fix('Jeg hadde gikk hjem.', 'Jeg hadde gått hjem.', 'form', 'hadde + Partizip.', 'B1-pluskv-form')
L.fix('Hun hadde tok bussen.', 'Hun hadde tatt bussen.', 'form', 'ta – tatt.', 'B1-pluskv-form')
L.tense('Vi spiser.', 'Plusquamperfekt', ['Vi hadde spist.'], 'B1-pluskv-form')
L.tense('Han gjør leksene.', 'Plusquamperfekt', ['Han hadde gjort leksene.'], 'B1-pluskv-form')
L.tno('Als die Polizei kam, war der Dieb schon verschwunden.', ['Da politiet kom, hadde tyven allerede forsvunnet.', 'Da politiet kom, var tyven allerede forsvunnet.'], 'B1-pluskv-form')
L.tno('Sie war müde, weil sie schlecht geschlafen hatte.', ['Hun var trøtt fordi hun hadde sovet dårlig.', 'Hun var sliten fordi hun hadde sovet dårlig.'], 'B1-pluskv-form')
L.tno('Wir hatten den ganzen Tag nichts gegessen.', ['Vi hadde ikke spist på hele dagen.', 'Vi hadde ikke spist noe på hele dagen.'], 'B1-pluskv-form')
L.tde('Jeg skjønte at jeg hadde tatt feil buss.', ['Ich merkte, dass ich den falschen Bus genommen hatte.', 'Ich verstand, dass ich den falschen Bus genommen hatte.'], 'B1-pluskv-form')
L.word_in('verschwinden', 'forsvinne', None, 'B1-pluskv-form')
L.word_in('stehlen', 'stjele', None, 'B1-pluskv-form')
L.listen('Warum haben sie den Flug verpasst?', 'Vi hadde sett feil på billetten. Avgangen var klokka seks, ikke klokka ni.', ['Sie hatten sich bei der Uhrzeit verlesen.', 'Der Flug war gestrichen.', 'Sie hatten verschlafen.'], 'Sie hatten sich bei der Uhrzeit verlesen.')
L.listen('Was war zum Glück?', 'Heldigvis hadde vi tegnet reiseforsikring.', ['Sie hatten eine Reiseversicherung.', 'Die Tickets waren billig.', 'Ein Freund half ihnen.'], 'Sie hatten eine Reiseversicherung.')
L.dict('Da vi kom, hadde filmen allerede begynt.', 'Als wir kamen, hatte der Film schon begonnen.')
L.dict('Hun hadde glemt nøklene på jobben.', 'Sie hatte die Schlüssel bei der Arbeit vergessen.')
L.open('Erzähle von einem Moment, in dem etwas schiefging, weil vorher etwas passiert war (z. B. vergessen, verloren, verschlafen). 5–7 Sätze mit mindestens vier Plusquamperfekt-Formen.',
       ['da jeg kom', 'hadde allerede', 'jeg hadde glemt', 'fordi jeg hadde', 'jeg skjønte at'],
       'I fjor vinter skulle jeg på et viktig møte. Da jeg kom til bussholdeplassen, hadde bussen allerede gått. Jeg hadde stilt klokka feil kvelden før. Jeg tok en taxi, men jeg skjønte snart at jeg hadde glemt lommeboka hjemme. Heldigvis hadde sjåføren Vipps. Da jeg endelig kom fram, hadde møtet begynt for ti minutter siden.',
       ['Plusquamperfekt richtig gebildet.', 'Zeitenfolge logisch.'])
L.speak('Da vi kom til flyplassen, hadde flyet allerede gått.', 'Als wir am Flughafen ankamen, war das Flugzeug schon weg.')
L.save()

# ---------------- L02 Gebrauch in Nebensätzen ----------------
L = Lesson('B1-M02-L02', 'Etter at han hadde …: Zeitenfolge',
           ['Plusquamperfekt in Nebensätzen mit «etter at», «da», «fordi», «før» benutzen', 'Indirekt über Vergangenes berichten', 'Zeitenfolge in längeren Sätzen beherrschen'], 'B1-M02-L01')
L.rule('B1-pluskv-bruk', 'Zeitenfolge: Präteritum + Plusquamperfekt',
       ['Zwei Ereignisse in der Vergangenheit: das frühere im Plusquamperfekt, das spätere im Präteritum.',
        'etter at + Plusquamperfekt: Etter at vi hadde spist, gikk vi en tur.',
        'da / når (als) + Präteritum, Hauptsatz + Plusquamperfekt: Da jeg våknet, hadde det snødd.',
        'før (bevor) + Präteritum: Hun hadde lært litt norsk før hun flyttet hit.',
        'Berichten: sa at / fortalte at / trodde at + Plusquamperfekt: Han sa at han hadde vært syk. (Er sagte, er sei krank gewesen.)',
        'Im Nebensatz steht «ikke» vor «hadde»: … fordi hun ikke hadde fått beskjed.'],
       ex=[('Etter at hun hadde fullført studiet, reiste hun til Asia.', 'Nachdem sie das Studium abgeschlossen hatte, reiste sie nach Asien.'), ('Han fortalte at han hadde mistet jobben.', 'Er erzählte, dass er seinen Job verloren hatte.'), ('Jeg kom for sent fordi jeg ikke hadde hørt vekkerklokka.', 'Ich kam zu spät, weil ich den Wecker nicht gehört hatte.')],
       mistakes=[('Etter at vi spiste, …', 'Etter at vi hadde spist, …', 'Nach «etter at» meist Plusquamperfekt.'), ('… fordi hun hadde ikke fått beskjed.', '… fordi hun ikke hadde fått beskjed.', 'Nebensatz: ikke vor dem Verb.'), ('Han sa at han har vært syk.', 'Han sa at han hadde vært syk.', 'Nach Präteritum im Hauptsatz: Rückverschiebung.')])
L.phrase('etter at', 'nachdem', 'Etter at vi hadde ryddet, la vi oss.', 'Nachdem wir aufgeräumt hatten, gingen wir ins Bett.')
L.verb('fortelle', 'erzählen', 'forteller', 'fortalte', 'har fortalt', 'Hun fortalte at hun hadde flyttet.', 'Sie erzählte, dass sie umgezogen war.')
L.verb('innse', 'einsehen', 'innser', 'innså', 'har innsett', 'Han innså at han hadde tatt feil.', 'Er sah ein, dass er sich geirrt hatte.')
L.verb('våkne', 'aufwachen', 'våkner', 'våknet', 'har våknet', 'Da jeg våknet, hadde alle gått.', 'Als ich aufwachte, waren alle gegangen.')
L.verb('rydde', 'aufräumen', 'rydder', 'ryddet', 'har ryddet', 'Har du ryddet rommet ditt?', 'Hast du dein Zimmer aufgeräumt?')
L.noun('vekkerklokke', 'm', 'Wecker', 'vekkerklokka', 'vekkerklokker', 'vekkerklokkene', 'Vekkerklokka ringte ikke.', 'Der Wecker klingelte nicht.', defSgAlt='vekkerklokken')
L.noun('beskjed', 'm', 'Nachricht, Bescheid', 'beskjeden', 'beskjeder', 'beskjedene', 'Vi hadde ikke fått beskjed.', 'Wir hatten keinen Bescheid bekommen.')
L.phrase('ta feil', 'sich irren', 'Beklager, jeg tok feil.', 'Entschuldigung, ich habe mich geirrt.')
L.examples([('Etter at gjestene hadde gått, ryddet vi kjøkkenet.', 'Nachdem die Gäste gegangen waren, räumten wir die Küche auf.'), ('Da jeg våknet, hadde det snødd en halv meter.', 'Als ich aufwachte, hatte es einen halben Meter geschneit.'),
            ('Hun visste ikke at møtet hadde blitt avlyst.', 'Sie wusste nicht, dass die Besprechung abgesagt worden war.'), ('Jeg trodde at du hadde reist allerede.', 'Ich dachte, du wärst schon abgereist.'), ('Før han begynte på universitetet, hadde han jobbet et år i butikk.', 'Bevor er mit dem Studium anfing, hatte er ein Jahr in einem Geschäft gearbeitet.')])
L.reading('Et brev fra mormor', [('Kjære Emma! Du spurte meg hvordan jeg møtte morfar.', 'Liebe Emma! Du hast mich gefragt, wie ich Opa kennengelernt habe.'),
                                 ('Det var i 1968. Jeg hadde nettopp flyttet til Bergen og hadde ikke noen venner der.', 'Es war 1968. Ich war gerade nach Bergen gezogen und hatte dort keine Freunde.'),
                                 ('En søndag gikk jeg på kino alene. Da filmen var slutt, oppdaget jeg at noen hadde tatt paraplyen min.', 'Eines Sonntags ging ich allein ins Kino. Als der Film zu Ende war, merkte ich, dass jemand meinen Regenschirm genommen hatte.'),
                                 ('Utenfor regnet det, selvfølgelig. En ung mann sa at han hadde sett hvem som tok den, og han tilbød meg sin.', 'Draußen regnete es natürlich. Ein junger Mann sagte, er habe gesehen, wer ihn genommen hatte, und bot mir seinen an.'),
                                 ('Etter at han hadde fulgt meg hjem, spurte han om vi kunne ses igjen. Resten vet du!', 'Nachdem er mich nach Hause begleitet hatte, fragte er, ob wir uns wiedersehen könnten. Den Rest kennst du!')],
          [('Warum hatte die Großmutter keine Freunde in Bergen?', ['Sie war gerade erst dorthin gezogen.', 'Sie war sehr schüchtern.', 'Sie arbeitete zu viel.'], 'Sie war gerade erst dorthin gezogen.'),
           ('Was war nach dem Film passiert?', ['Jemand hatte ihren Regenschirm genommen.', 'Sie hatte ihre Tasche vergessen.', 'Der Bus war weg.'], 'Jemand hatte ihren Regenschirm genommen.'),
           ('Was tat der junge Mann?', ['Er lieh ihr seinen Schirm und begleitete sie nach Hause.', 'Er rief die Polizei.', 'Er fand den Dieb.'], 'Er lieh ihr seinen Schirm und begleitete sie nach Hause.')])
L.cw('Etter at vi ___ spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['hadde', 'har', 'hadde ha'], 'hadde', 'B1-pluskv-bruk')
L.cw('Da jeg våknet, ___ det snødd.', 'Als ich aufwachte, hatte es geschneit.', ['hadde', 'har', 'var'], 'hadde', 'B1-pluskv-bruk')
L.cw('Han sa at han ___ vært syk.', 'Er sagte, er sei krank gewesen.', ['hadde', 'har', 'var'], 'hadde', 'B1-pluskv-bruk')
L.cw('Jeg kom for sent fordi jeg ___ hørt vekkerklokka.', 'Ich kam zu spät, weil ich den Wecker nicht gehört hatte.', ['ikke hadde', 'hadde ikke', 'ikke har'], 'ikke hadde', 'B1-pluskv-bruk')
L.cw('Hun hadde lært norsk ___ hun flyttet hit.', 'Sie hatte Norwegisch gelernt, bevor sie hierher zog.', ['før', 'etter at', 'da'], 'før', 'B1-pluskv-bruk')
L.cw('Jeg trodde at du ___ reist.', 'Ich dachte, du wärst abgereist.', ['hadde', 'har', 'skulle'], 'hadde', 'B1-pluskv-bruk')
L.fix('Han fortalte at han har mistet jobben.', 'Han fortalte at han hadde mistet jobben.', 'form', 'Rückverschiebung nach «fortalte».', 'B1-pluskv-bruk')
L.fix('Vi var sultne fordi vi hadde ikke spist.', 'Vi var sultne fordi vi ikke hadde spist.', 'order', 'Im Nebensatz steht «ikke» vor «hadde».', 'B1-pluskv-bruk')
L.fix('Etter at hun hadde ringt, hun gikk ut.', 'Etter at hun hadde ringt, gikk hun ut.', 'order', 'Nach dem Nebensatz kommt das Verb.', 'B1-pluskv-bruk')
L.build('Nachdem die Gäste gegangen waren, räumten wir auf.', 'Etter at gjestene hadde gått , ryddet vi .', ['har', 'vi ryddet'], 'B1-pluskv-bruk')
L.mq('Hun sa: «Jeg har vært i Paris.»', ['Hun sa at hun hadde vært i Paris.'], 'Gib es indirekt wieder.', 'Indirekte Rede', 'B1-pluskv-bruk')
L.mq('Han sa: «Jeg har ikke fått e-posten.»', ['Han sa at han ikke hadde fått e-posten.'], 'Gib es indirekt wieder.', 'Indirekte Rede', 'B1-pluskv-bruk')
L.tno('Er sah ein, dass er sich geirrt hatte.', ['Han innså at han hadde tatt feil.'], 'B1-pluskv-bruk')
L.tno('Sie wusste nicht, dass der Kurs abgesagt worden war.', ['Hun visste ikke at kurset hadde blitt avlyst.', 'Hun visste ikke at kurset var avlyst.'], 'B1-pluskv-bruk')
L.tno('Als wir ankamen, waren alle schon gegangen.', ['Da vi kom fram, hadde alle allerede gått.', 'Da vi kom, hadde alle allerede gått.', 'Da vi kom fram, hadde alle gått allerede.'], 'B1-pluskv-bruk')
L.tde('Før han begynte på universitetet, hadde han jobbet et år i butikk.', ['Bevor er mit dem Studium anfing, hatte er ein Jahr in einem Geschäft gearbeitet.', 'Bevor er an die Universität ging, hatte er ein Jahr im Laden gearbeitet.'], 'B1-pluskv-bruk')
L.word_in('aufwachen', 'våkne', None, 'B1-pluskv-bruk')
L.word_in('sich irren', 'ta feil', None, 'B1-pluskv-bruk')
L.listen('Wann ist die Großmutter nach Bergen gezogen?', 'Det var i 1968. Jeg hadde nettopp flyttet til Bergen.', ['Kurz vor 1968', '1986', 'Lange vor 1968'], 'Kurz vor 1968')
L.listen('Was fragte der junge Mann am Ende?', 'Etter at han hadde fulgt meg hjem, spurte han om vi kunne ses igjen.', ['Ob sie sich wiedersehen könnten', 'Ob er den Schirm zurückbekommt', 'Wo sie wohnt'], 'Ob sie sich wiedersehen könnten')
L.dict('Etter at gjestene hadde gått, ryddet vi kjøkkenet.', 'Nachdem die Gäste gegangen waren, räumten wir die Küche auf.')
L.dict('Han fortalte at han hadde mistet jobben.', 'Er erzählte, dass er seinen Job verloren hatte.')
L.retell('Erzähle die Geschichte der Großmutter aus der Sicht des Großvaters (80–100 Wörter). Benutze «etter at», «da» und «sa at» mit Plusquamperfekt.',
         ['det var i 1968', 'jeg hadde', 'da filmen var slutt', 'jeg hadde sett', 'etter at jeg hadde'],
         'Det var i 1968. Jeg hadde gått på kino med en venn, men han hadde gått tidlig hjem. Da filmen var slutt, så jeg en ung kvinne som lette etter noe. Jeg hadde sett at en mann tok paraplyen hennes. Jeg fortalte henne det og ga henne min. Etter at jeg hadde fulgt henne hjem, spurte jeg om vi kunne treffes igjen. Hun sa ja – og vi har vært sammen siden.',
         ['Plusquamperfekt für Vorvergangenheit.', 'Wortstellung nach Nebensatz.'])
L.speak('Etter at vi hadde spist, gikk vi en lang tur.', 'Nachdem wir gegessen hatten, machten wir einen langen Spaziergang.')
L.save()

# ---------------- L03 Berichte ----------------
L = Lesson('B1-M02-L03', 'Hva hadde skjedd? Rapporter og nyheter',
           ['Kurze Nachrichten- und Polizeiberichte verstehen', 'Einen Vorfall sachlich berichten', 'Passende Wörter für Unfälle und Vorfälle kennen'], 'B1-M02-L02')
L.rule('B1-rapport', 'Sachlich berichten',
       ['Nachrichten und Berichte: Präteritum für das Ereignis, Plusquamperfekt für die Vorgeschichte: Mannen hadde drukket før han kjørte.',
        'Typische Wendungen: ifølge politiet (laut Polizei), det er uklart om … (es ist unklar, ob …), ingen personer ble skadet, en mann i 40-årene (ein Mann in den Vierzigern).',
        'Ort und Zeit zuerst: Natt til søndag (in der Nacht zu Sonntag) kjørte en bil av veien i Asker.',
        'Ein eigener Bericht (z. B. für die Versicherung) beantwortet: Hva skjedde? Når? Hvor? Hvem var involvert? Hva hadde skjedd før?'],
       ex=[('Ifølge politiet hadde sjåføren sovnet bak rattet.', 'Laut Polizei war der Fahrer am Steuer eingeschlafen.'), ('Natt til lørdag brøt det ut brann i et bolighus.', 'In der Nacht zu Samstag brach in einem Wohnhaus ein Feuer aus.'), ('Det er fortsatt uklart hva som hadde skjedd.', 'Es ist weiterhin unklar, was passiert war.')],
       mistakes=[('Ifølge til politiet …', 'Ifølge politiet …', 'ifølge ohne zusätzliche Präposition.'), ('En mann i 40-årene alder', 'En mann i 40-årene', 'Ohne «alder».')])
L.word('ifølge', 'laut, gemäß', 'preposition', 'Ifølge NRK var det over tusen mennesker der.', 'Laut NRK waren über tausend Menschen dort.')
L.noun('ulykke', 'm', 'Unfall, Unglück', 'ulykken', 'ulykker', 'ulykkene', 'Det skjedde en ulykke på E6.', 'Auf der E6 gab es einen Unfall.')
L.noun('brann', 'm', 'Brand', 'brannen', 'branner', 'brannene', 'Brannen startet på kjøkkenet.', 'Der Brand begann in der Küche.')
L.noun('sjåfør', 'm', 'Fahrer(in)', 'sjåføren', 'sjåfører', 'sjåførene', 'Sjåføren ble ikke skadet.', 'Der Fahrer wurde nicht verletzt.')
L.noun('vitne', 'n', 'Zeuge', 'vitnet', 'vitner', 'vitnene', 'Politiet leter etter vitner.', 'Die Polizei sucht Zeugen.')
L.noun('innbrudd', 'n', 'Einbruch', 'innbruddet', 'innbrudd', 'innbruddene', 'Det var innbrudd i kjelleren i natt.', 'Heute Nacht wurde in den Keller eingebrochen.')
L.verb('bryte ut', 'ausbrechen', 'bryter ut', 'brøt ut', 'har brutt ut', 'Brannen brøt ut klokka to.', 'Der Brand brach um zwei Uhr aus.')
L.verb('kollidere', 'zusammenstoßen', 'kolliderer', 'kolliderte', 'har kollidert', 'To biler kolliderte i krysset.', 'Zwei Autos stießen auf der Kreuzung zusammen.')
L.verb('melde', 'melden, anzeigen', 'melder', 'meldte', 'har meldt', 'Vi meldte tyveriet til politiet.', 'Wir haben den Diebstahl bei der Polizei angezeigt.')
L.adj('uklar', 'unklar', 'uklart', 'uklare', 'Årsaken er fortsatt uklar.', 'Die Ursache ist noch unklar.')
L.phrase('natt til søndag', 'in der Nacht zu Sonntag', 'Natt til søndag var det uvær.', 'In der Nacht zu Sonntag gab es ein Unwetter.')
L.examples([('Ingen personer ble skadet i ulykken.', 'Bei dem Unfall wurde niemand verletzt.'), ('Politiet ber vitner om å ta kontakt.', 'Die Polizei bittet Zeugen, sich zu melden.'),
            ('En kvinne i 30-årene ble kjørt til sykehus.', 'Eine Frau in den Dreißigern wurde ins Krankenhaus gebracht.'), ('Det viste seg at noen hadde glemt å skru av komfyren.', 'Es stellte sich heraus, dass jemand vergessen hatte, den Herd auszuschalten.'), ('Vi meldte innbruddet til forsikringsselskapet.', 'Wir meldeten den Einbruch der Versicherung.')])
L.reading('Nyhetsmelding: Brann i Trondheim', [('Natt til søndag brøt det ut brann i en leilighet på Møllenberg i Trondheim.', 'In der Nacht zu Sonntag brach in einer Wohnung in Møllenberg in Trondheim ein Feuer aus.'),
                                             ('Ifølge brannvesenet hadde beboeren sovnet med et stearinlys tent.', 'Laut Feuerwehr war der Bewohner mit einer brennenden Kerze eingeschlafen.'),
                                             ('En nabo hadde hørt røykvarsleren og ringte 110 klokka 02.15.', 'Ein Nachbar hatte den Rauchmelder gehört und rief um 2.15 Uhr die 110 an.'),
                                             ('Alle beboerne kom seg ut, men en mann i 50-årene ble sendt til sykehus med lettere skader.', 'Alle Bewohner kamen hinaus, aber ein Mann in den Fünfzigern wurde mit leichten Verletzungen ins Krankenhaus gebracht.'),
                                             ('Brannvesenet minner om at man aldri bør forlate levende lys.', 'Die Feuerwehr erinnert daran, dass man brennende Kerzen nie unbeaufsichtigt lassen sollte.')],
          [('Was war die Ursache des Brandes?', ['Eine brennende Kerze', 'Ein defekter Herd', 'Ein Kurzschluss'], 'Eine brennende Kerze'),
           ('Wer alarmierte die Feuerwehr?', ['Ein Nachbar', 'Der Bewohner selbst', 'Die Polizei'], 'Ein Nachbar'),
           ('Wurde jemand verletzt?', ['Ja, ein Mann leicht', 'Nein, niemand', 'Ja, mehrere schwer'], 'Ja, ein Mann leicht')])
L.cw('___ politiet var sjåføren full.', 'Laut Polizei war der Fahrer betrunken.', ['Ifølge', 'Etter', 'Fra'], 'Ifølge', 'B1-rapport')
L.cw('To biler ___ i krysset.', 'Zwei Autos stießen auf der Kreuzung zusammen.', ['kolliderte', 'kolliderer', 'kollidert'], 'kolliderte', 'B1-rapport')
L.cw('Brannen ___ ut klokka to.', 'Der Brand brach um zwei Uhr aus.', ['brøt', 'brutt', 'bryter'], 'brøt', 'B1-rapport')
L.cw('Politiet leter etter ___.', 'Die Polizei sucht Zeugen.', ['vitner', 'vitnene', 'vitne'], 'vitner', 'B1-rapport')
L.cw('Årsaken er fortsatt ___.', 'Die Ursache ist noch unklar.', ['uklar', 'uklart', 'uklare'], 'uklar', 'B1-rapport')
L.cw('Det viste seg at sjåføren ___ sovnet.', 'Es stellte sich heraus, dass der Fahrer eingeschlafen war.', ['hadde', 'har', 'ble'], 'hadde', 'B1-rapport')
L.fix('Ifølge til NRK kom det mange.', 'Ifølge NRK kom det mange.', 'extra', '«ifølge» braucht keine weitere Präposition.', 'B1-rapport')
L.pick('Was bedeutet «natt til søndag»?', ['In der Nacht von Samstag auf Sonntag', 'In der Nacht von Sonntag auf Montag', 'Jeden Sonntag in der Nacht'], 'In der Nacht von Samstag auf Sonntag', prompt='Bedeutung', rule='B1-rapport')
L.tno('Bei dem Unfall wurde niemand verletzt.', ['Ingen ble skadet i ulykken.', 'Ingen personer ble skadet i ulykken.'], 'B1-rapport')
L.tno('Wir haben den Einbruch der Polizei gemeldet.', ['Vi meldte innbruddet til politiet.', 'Vi har meldt innbruddet til politiet.'], 'B1-rapport')
L.tno('Die Polizei bittet Zeugen, sich zu melden.', ['Politiet ber vitner om å ta kontakt.', 'Politiet ber vitner ta kontakt.', 'Politiet ber vitner om å melde seg.'], 'B1-rapport')
L.tde('Det viste seg at noen hadde glemt å skru av komfyren.', ['Es stellte sich heraus, dass jemand vergessen hatte, den Herd auszuschalten.'], 'B1-rapport')
L.word_in('Unfall', 'ulykke', None, 'B1-rapport')
L.word_in('Einbruch', 'innbrudd', None, 'B1-rapport')
L.word_in('Zeuge', 'vitne', None, 'B1-rapport')
L.listen('Wann rief der Nachbar an?', 'En nabo hadde hørt røykvarsleren og ringte 110 klokka 02.15.', ['Um 2.15 Uhr', 'Um 12.15 Uhr', 'Um 1.10 Uhr'], 'Um 2.15 Uhr')
L.listen('Woran erinnert die Feuerwehr?', 'Brannvesenet minner om at man aldri bør forlate levende lys.', ['Kerzen nie unbeaufsichtigt lassen', 'Rauchmelder testen', 'Immer 112 anrufen'], 'Kerzen nie unbeaufsichtigt lassen')
L.dict('Natt til lørdag brøt det ut brann i et bolighus.', 'In der Nacht zu Samstag brach in einem Wohnhaus ein Feuer aus.')
L.dict('Ifølge politiet hadde sjåføren sovnet bak rattet.', 'Laut Polizei war der Fahrer am Steuer eingeschlafen.')
L.letter('Dein Fahrrad wurde aus dem Keller gestohlen. Schreibe eine Schadensmeldung an deine Versicherung (80–100 Wörter): wann, wo, was war vorher (abgeschlossen? Keller offen?), wann hast du es bemerkt, Wert, Polizeianzeige.',
         ['jeg viser til', 'natt til', 'jeg hadde låst', 'da jeg kom', 'jeg meldte', 'med vennlig hilsen'],
         'Emne: Skademelding – stjålet sykkel, polise 55 0123\n\nHei,\n\njeg vil melde et tyveri. Natt til fredag 14. mars ble sykkelen min stjålet fra sykkelboden i Fjellveien 4. Jeg hadde låst sykkelen med en solid lås, og boden var også låst. Da jeg kom ned klokka sju om morgenen, var døra brutt opp. Sykkelen er en blå Trek, kjøpt i fjor for 12 000 kroner. Jeg meldte tyveriet til politiet samme dag. Anmeldelsen og kvitteringen ligger ved.\n\nMed vennlig hilsen\nLukas Becker',
         ['Alle W-Fragen beantwortet.', 'Plusquamperfekt für die Vorgeschichte.', 'Sachlicher, formeller Ton.'], minWords=80)
L.speak('Ifølge politiet hadde sjåføren sovnet bak rattet.', 'Laut Polizei war der Fahrer am Steuer eingeschlafen.')
L.save()
