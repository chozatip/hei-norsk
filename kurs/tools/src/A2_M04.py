import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Grundregel ----------------
L = Lesson('A2-M04-L01', 'Preteritum oder Perfekt? Die Grundregel',
           ['Den Unterschied zwischen Präteritum und Perfekt verstehen', 'Signalwörter für beide Zeiten erkennen', 'Anders als im Deutschen die Zeit bewusst wählen'], 'A2-M03-L03')
L.rule('A2-pret-perf', 'Bestimmte Zeit → Präteritum, offene Zeit → Perfekt',
       ['Im Deutschen benutzt man beim Sprechen fast immer das Perfekt. Im Norwegischen ist die Wahl streng geregelt.',
        'Präteritum: Die Handlung ist abgeschlossen und es gibt einen bestimmten Zeitpunkt in der Vergangenheit (genannt oder klar aus dem Kontext): I går spiste jeg fisk. I 2019 flyttet vi. Da jeg var barn, bodde vi på landet.',
        'Perfekt: Es gibt keinen bestimmten Zeitpunkt, das Ergebnis ist jetzt wichtig, oder die Handlung dauert bis jetzt: Jeg har spist (= ich bin satt). Har du vært i Roma? Jeg har bodd her i tre år.',
        'Mit Zeitangaben wie i går, i fjor, forrige uke, for to år siden, da … steht NIE das Perfekt. «Jeg har spist fisk i går» ist falsch.'],
       table=(['Präteritum (Zeitpunkt)', 'Perfekt (offen / bis jetzt)'], [['i går, i forgårs', 'noen gang, aldri'], ['i fjor, forrige uke', 'allerede, ennå ikke'],
                                                                        ['for to år siden', 'nettopp'], ['i 2018, på mandag', 'i tre år (bis jetzt), siden …'], ['da jeg var liten', 'mange ganger']]),
       ex=[('Jeg har vært i Roma. Jeg var der i 2019.', 'Ich war schon in Rom. Ich war 2019 dort.'), ('Har du sett filmen? – Ja, jeg så den i går.', 'Hast du den Film gesehen? – Ja, ich habe ihn gestern gesehen.')],
       mistakes=[('Jeg har kjøpt bilen i fjor.', 'Jeg kjøpte bilen i fjor.', '«i fjor» = bestimmter Zeitpunkt → Präteritum.'), ('Jeg bodde her i tre år (und wohne noch hier).', 'Jeg har bodd her i tre år.', 'Dauer bis jetzt → Perfekt.')])
L.word('i forgårs', 'vorgestern', 'adverb', 'Jeg kom hjem i forgårs.', 'Ich bin vorgestern nach Hause gekommen.')
L.word('forrige uke', 'letzte Woche', 'adverb', 'Forrige uke var jeg syk.', 'Letzte Woche war ich krank.')
L.word('for … siden', 'vor … (zeitlich)', 'phrase', 'Jeg kom til Norge for fem år siden.', 'Ich bin vor fünf Jahren nach Norwegen gekommen.')
L.word('i fjor sommer', 'letzten Sommer', 'adverb', 'I fjor sommer var vi i Hellas.', 'Letzten Sommer waren wir in Griechenland.')
L.verb('møte', 'treffen, begegnen', 'møter', 'møtte', 'har møtt', 'Jeg møtte henne i 2015.', 'Ich habe sie 2015 kennengelernt.')
L.verb('bygge', 'bauen', 'bygger', 'bygde', 'har bygd', 'Huset ble bygd i 1950.', 'Das Haus wurde 1950 gebaut.')
L.verb('vokse opp', 'aufwachsen', 'vokser opp', 'vokste opp', 'har vokst opp', 'Jeg vokste opp i Wien.', 'Ich bin in Wien aufgewachsen.')
L.word('født', 'geboren', 'adjective', 'Jeg ble født i 1990.', 'Ich bin 1990 geboren.', note='Geburt: «Jeg er født i …» oder «Jeg ble født i …».')
L.noun('ferie', 'm', 'Urlaub, Ferien', 'ferien', 'ferier', 'feriene', 'Hvor var du i ferien?', 'Wo warst du im Urlaub?')
L.examples([('Jeg vokste opp i Wien, men nå har jeg bodd i Norge i ti år.', 'Ich bin in Wien aufgewachsen, aber jetzt wohne ich seit zehn Jahren in Norwegen.'),
            ('Har du spist? – Ja, jeg spiste for en time siden.', 'Hast du gegessen? – Ja, ich habe vor einer Stunde gegessen.'), ('Vi møttes på et kurs i 2018.', 'Wir haben uns 2018 auf einem Kurs kennengelernt.'),
            ('Jeg har aldri vært i Island.', 'Ich war noch nie auf Island.'), ('Forrige uke regnet det hver dag.', 'Letzte Woche hat es jeden Tag geregnet.')])
L.dialog('Har du vært i Roma?', 'Zwei Freunde planen eine Reise.', ('Lars', 'Eva'), [
    ('A', 'Har du noen gang vært i Roma?', 'Warst du jemals in Rom?'),
    ('B', 'Ja, jeg har vært der to ganger. Sist var jeg der i fjor høst.', 'Ja, ich war zweimal dort. Das letzte Mal war ich letzten Herbst dort.'),
    ('A', 'Hvordan var det?', 'Wie war es?'),
    ('B', 'Fantastisk! Vi spiste god mat og så Colosseum.', 'Fantastisch! Wir haben gut gegessen und das Kolosseum gesehen.'),
    ('A', 'Jeg har aldri vært i Italia. Jeg har lyst til å reise dit i sommer.', 'Ich war nie in Italien. Ich habe Lust, im Sommer hinzufahren.'),
    ('B', 'Gjør det! Jeg kan gi deg noen tips.', 'Mach das! Ich kann dir ein paar Tipps geben.')])
L.cw('I går ___ jeg på kino.', 'Gestern war ich im Kino.', ['var', 'har vært'], 'var', 'A2-pret-perf')
L.cw('___ du noen gang smakt lutefisk?', 'Hast du jemals Lutefisk probiert?', ['Har', 'Smakte'], 'Har', 'A2-pret-perf')
L.cw('Vi ___ til Norge for fem år siden.', 'Wir sind vor fünf Jahren nach Norwegen gezogen.', ['flyttet', 'har flyttet'], 'flyttet', 'A2-pret-perf')
L.cw('Jeg ___ her i tre år nå.', 'Ich wohne jetzt seit drei Jahren hier.', ['har bodd', 'bodde'], 'har bodd', 'A2-pret-perf')
L.cw('Hun ___ i 1995.', 'Sie ist 1995 geboren.', ['ble født', 'har blitt født'], 'ble født', 'A2-pret-perf')
L.cw('Jeg ___ nettopp ___ en e-post fra sjefen.', 'Ich habe gerade eine E-Mail vom Chef bekommen.', ['har … fått', 'fikk … –'], 'har … fått', 'A2-pret-perf')
L.pick('Ich habe das Auto letztes Jahr gekauft.', ['Jeg kjøpte bilen i fjor.', 'Jeg har kjøpt bilen i fjor.', 'Jeg kjøper bilen i fjor.'], 'Jeg kjøpte bilen i fjor.', rule='A2-pret-perf')
L.pick('Ich habe meine Schlüssel verloren (und finde sie nicht).', ['Jeg har mistet nøklene mine.', 'Jeg mistet nøklene mine i går.', 'Jeg mister nøklene mine.'], 'Jeg har mistet nøklene mine.', rule='A2-pret-perf')
L.fix('Jeg har sett ham i går.', 'Jeg så ham i går.', 'tense', '«i går» → Präteritum.', 'A2-pret-perf')
L.fix('Vi har møttes i 2018.', 'Vi møttes i 2018.', 'tense', 'Jahreszahl = Zeitpunkt → Präteritum.', 'A2-pret-perf')
L.fix('Jeg bor i Norge siden 2019.', 'Jeg har bodd i Norge siden 2019.', 'tense', 'Dauer bis jetzt → Perfekt.', 'A2-pret-perf')
L.tno('Ich bin in Wien aufgewachsen.', 'Jeg vokste opp i Wien.', 'A2-pret-perf')
L.tno('Hast du gegessen? – Ja, ich habe vor einer Stunde gegessen.', 'Har du spist? – Ja, jeg spiste for en time siden.', 'A2-pret-perf')
L.tno('Letzte Woche war ich krank.', ['Forrige uke var jeg syk.', 'Jeg var syk forrige uke.'], 'A2-pret-perf', [('har vært', 'tense', '«forrige uke» → Präteritum: var.')])
L.tno('Ich war noch nie auf Island.', 'Jeg har aldri vært på Island.', 'A2-pret-perf')
L.tde('Vi møttes på et kurs i 2018.', ['Wir haben uns 2018 auf einem Kurs kennengelernt.', 'Wir haben uns 2018 in einem Kurs kennengelernt.'], 'A2-pret-perf')
L.listen('Wann war Eva zuletzt in Rom?', 'Sist var jeg der i fjor høst.', ['Letzten Herbst', 'Letzten Sommer', 'Noch nie'], 'Letzten Herbst')
L.cont('Har du sett den nye filmen?', 'Hast du den neuen Film gesehen?', ['Ja, jeg så den på lørdag.', 'Ja, jeg har sett den på lørdag.', 'Ja, jeg ser den på lørdag i går.'], 'Ja, jeg så den på lørdag.', rule='A2-pret-perf')
L.dict('Jeg vokste opp i Wien, men nå har jeg bodd i Norge i ti år.', 'Ich bin in Wien aufgewachsen, aber jetzt wohne ich seit zehn Jahren in Norwegen.')
L.open('Schreibe 3 Paare: zuerst eine Erfahrung im Perfekt, dann ein Detail mit Zeitpunkt im Präteritum. (Jeg har vært i … – Jeg var der i …)',
       ['har vært', 'var', 'har sett', 'så', 'har prøvd', 'prøvde'],
       'Jeg har vært i Paris. Jeg var der i 2017. Jeg har sett nordlyset. Jeg så det i Tromsø i fjor. Jeg har prøvd å gå på ski. Jeg prøvde det for to år siden.',
       ['Perfekt ohne Zeitpunkt.', 'Präteritum mit Zeitpunkt.', 'Partizip/Präteritum richtig gebildet.'])
L.speak('Jeg har vært i Roma. Jeg var der i fjor høst.', 'Ich war schon in Rom. Ich war letzten Herbst dort.')
L.save()

# ---------------- L02 Erzählen ----------------
L = Lesson('A2-M04-L02', 'Erst Perfekt, dann Präteritum: so erzählt man',
           ['Ein Gespräch über Vergangenes typisch norwegisch beginnen und fortsetzen', 'Fragen mit Hva gjorde du …? und Hva har du gjort …? unterscheiden', 'Die Zeit wechseln, sobald ein Zeitpunkt klar ist'], 'A2-M04-L01')
L.rule('A2-fortelling', 'Vom Perfekt ins Präteritum wechseln',
       ['Ein Gespräch beginnt oft im Perfekt (Erfahrung oder Neuigkeit, ohne Zeitpunkt): Har du hørt? Ola har fått ny jobb!',
        'Sobald man Details erzählt, ist der Zeitpunkt klar, und man wechselt ins Präteritum: Han fikk tilbudet på fredag. Han ble så glad.',
        'Fragen: Hva har du gjort i dag? (der Tag ist noch nicht vorbei) – Hva gjorde du i går? (abgeschlossen).',
        'Auch «i dag», «i år», «denne uka» können mit Perfekt stehen, solange der Zeitraum noch läuft: Jeg har jobbet mye denne uka.'],
       ex=[('Har du hørt at Siri har flyttet? – Ja, hun flyttet i forrige måned.', 'Hast du gehört, dass Siri umgezogen ist? – Ja, sie ist letzten Monat umgezogen.'),
           ('Hva har du gjort i dag? – Jeg har jobbet og handlet.', 'Was hast du heute gemacht? – Ich habe gearbeitet und eingekauft.')],
       mistakes=[('Hva har du gjort i går?', 'Hva gjorde du i går?', '«i går» → Präteritum.')])
L.verb('høre', 'hören', 'hører', 'hørte', 'har hørt', 'Har du hørt nyheten?', 'Hast du die Neuigkeit gehört?')
L.verb('skje', 'geschehen, passieren', 'skjer', 'skjedde', 'har skjedd', 'Hva har skjedd?', 'Was ist passiert?')
L.verb('få', 'bekommen', 'får', 'fikk', 'har fått', 'Hun har fått ny jobb.', 'Sie hat eine neue Stelle bekommen.')
L.verb('ringe', 'anrufen', 'ringer', 'ringte', 'har ringt', 'Hvem ringte i går?', 'Wer hat gestern angerufen?')
L.verb('feire', 'feiern', 'feirer', 'feiret', 'har feiret', 'Vi feiret bursdagen hennes.', 'Wir haben ihren Geburtstag gefeiert.')
L.verb('skade', 'verletzen', 'skader', 'skadet', 'har skadet', 'Han skadet foten.', 'Er hat sich den Fuß verletzt.')
L.noun('nyhet', 'm', 'Neuigkeit, Nachricht', 'nyheten', 'nyheter', 'nyhetene', 'Jeg har en god nyhet!', 'Ich habe eine gute Neuigkeit!')
L.noun('ulykke', 'f', 'Unfall', 'ulykka', 'ulykker', 'ulykkene', 'Det skjedde en ulykke.', 'Es ist ein Unfall passiert.')
L.word('denne uka', 'diese Woche', 'adverb', 'Jeg har jobbet mye denne uka.', 'Ich habe diese Woche viel gearbeitet.')
L.word('heldigvis', 'zum Glück', 'adverb', 'Heldigvis gikk det bra.', 'Zum Glück ist es gut gegangen.')
L.examples([('Hva har skjedd? – Ole har skadet foten.', 'Was ist passiert? – Ole hat sich den Fuß verletzt.'), ('Han falt på isen i går kveld.', 'Er ist gestern Abend auf dem Eis gestürzt.'),
            ('Heldigvis var det ikke brukket.', 'Zum Glück war er nicht gebrochen.'), ('Har du hørt nyheten? Lise har fått barn!', 'Hast du die Neuigkeit gehört? Lise hat ein Kind bekommen!'), ('Hun fikk en jente på tirsdag.', 'Sie hat am Dienstag ein Mädchen bekommen.')])
L.dialog('Har du hørt?', 'Zwei Nachbarn treffen sich im Treppenhaus.', ('Bjørn', 'Gunn'), [
    ('A', 'Har du hørt at Ole har skadet seg?', 'Hast du gehört, dass Ole sich verletzt hat?'),
    ('B', 'Nei! Hva har skjedd?', 'Nein! Was ist passiert?'),
    ('A', 'Han falt på isen i går kveld og skadet foten.', 'Er ist gestern Abend auf dem Eis gestürzt und hat sich den Fuß verletzt.'),
    ('B', 'Stakkars! Måtte han på legevakten?', 'Der Arme! Musste er in die Notaufnahme?'),
    ('A', 'Ja, kona kjørte ham dit. Heldigvis var det ikke brukket.', 'Ja, seine Frau hat ihn hingefahren. Zum Glück war nichts gebrochen.'),
    ('B', 'Så bra. Jeg har bakt boller i dag, jeg tar med noen til ham.', 'Wie gut. Ich habe heute Hefebrötchen gebacken, ich bringe ihm welche.')])
L.cw('Hva ___ du i går?', 'Was hast du gestern gemacht?', ['gjorde', 'har gjort'], 'gjorde', 'A2-fortelling')
L.cw('Hva ___ du ___ i dag?', 'Was hast du heute gemacht?', ['har … gjort', 'gjorde … –'], 'har … gjort', 'A2-fortelling')
L.cw('Har du hørt? Mona ___ ny jobb!', 'Hast du gehört? Mona hat eine neue Stelle bekommen!', ['har fått', 'fikk'], 'har fått', 'A2-fortelling')
L.cw('Hun ___ tilbudet på fredag.', 'Sie hat das Angebot am Freitag bekommen.', ['fikk', 'har fått'], 'fikk', 'A2-fortelling')
L.cw('Jeg ___ mye denne uka.', 'Ich habe diese Woche viel gearbeitet.', ['har jobbet', 'jobber'], 'har jobbet', 'A2-fortelling')
L.gap('Hva har ___? – Det har vært en ulykke.', 'Was ist passiert? – Es hat einen Unfall gegeben.', 'skjedd', 'A2-fortelling')
L.fix('Hva har du gjort i helga?', 'Hva gjorde du i helga?', 'tense', 'Das Wochenende ist vorbei → Präteritum.', 'A2-fortelling')
L.fix('Han har falt på isen i går.', 'Han falt på isen i går.', 'tense', '«i går» → Präteritum.', 'A2-fortelling')
L.tno('Was ist passiert?', 'Hva har skjedd?', 'A2-fortelling')
L.tno('Er ist gestern Abend gestürzt.', ['Han falt i går kveld.', 'I går kveld falt han.'], 'A2-fortelling')
L.tno('Hast du die Neuigkeit gehört?', 'Har du hørt nyheten?', 'A2-fortelling')
L.tde('Heldigvis var det ikke brukket.', ['Zum Glück war es nicht gebrochen.', 'Zum Glück war nichts gebrochen.'], 'A2-fortelling')
L.listen('Wann ist Ole gestürzt?', 'Han falt på isen i går kveld og skadet foten.', ['Gestern Abend', 'Heute Morgen', 'Letzte Woche'], 'Gestern Abend')
L.listen('Was hat Gunn heute gemacht?', 'Jeg har bakt boller i dag.', ['Hefebrötchen gebacken', 'Ole besucht', 'Eingekauft'], 'Hefebrötchen gebacken')
L.dict('Hva har skjedd? – Ole har skadet foten.', 'Was ist passiert? – Ole hat sich den Fuß verletzt.')
L.dict('Hun fikk en jente på tirsdag.', 'Sie hat am Dienstag ein Mädchen bekommen.')
L.dbuild('Schreibe einen kurzen Dialog (6 Zeilen): Person A erzählt eine Neuigkeit im Perfekt, Person B fragt nach, Person A erzählt die Details im Präteritum.',
         ['Har du hørt …?', 'Hva har skjedd?', 'Når skjedde det?', 'i går', 'på fredag'],
         'A: Har du hørt at Tom og Lena har kjøpt hus?\nB: Nei! Når skjedde det?\nA: De skrev under kontrakten på fredag.\nB: Hvor ligger huset?\nA: På Nesodden. De så det for to uker siden.\nB: Så spennende!',
         ['Neuigkeit im Perfekt.', 'Details mit Zeitpunkt im Präteritum.', 'Fragen richtig gebildet.'])
L.speak('Har du hørt at Ole har skadet seg? Han falt på isen i går.', 'Hast du gehört, dass Ole sich verletzt hat? Er ist gestern auf dem Eis gestürzt.')
L.save()

# ---------------- L03 Drei Zeiten im Text ----------------
L = Lesson('A2-M04-L03', 'Präsens, Präteritum, Perfekt im Text',
           ['Alle drei Zeiten in einem Text richtig mischen', 'Eine E-Mail über den Urlaub schreiben', 'Zeitformen beim Lesen erkennen'], 'A2-M04-L02')
L.rule('A2-tre-tider', 'Drei Zeiten im Überblick',
       ['Präsens: jetzt, immer, gewohnheitsmäßig, oft auch Zukunft: Jeg jobber på et sykehus. Vi reiser i morgen.',
        'Präteritum: abgeschlossen, mit Zeitpunkt: I fjor jobbet jeg i en butikk.',
        'Perfekt: Erfahrung, Ergebnis, Dauer bis jetzt: Jeg har jobbet her i to år. Jeg har aldri jobbet natt.',
        'In einem Text wechseln die Zeiten oft: Hei! Nå er vi hjemme igjen (Präsens). Ferien var fantastisk (Präteritum). Jeg har aldri sett så mye snø (Perfekt).'],
       table=(['Zeit', 'Form von «reise»', 'Gebrauch'], [['Präsens', 'reiser', 'jetzt, Gewohnheit, Zukunft'], ['Präteritum', 'reiste', 'abgeschlossen + Zeitpunkt'], ['Perfekt', 'har reist', 'Erfahrung, Ergebnis, Dauer bis jetzt'],
                                                       ['Plusquamperfekt', 'hadde reist', 'vor einem anderen Ereignis']]),
       ex=[('Nå er vi hjemme igjen etter ferien.', 'Jetzt sind wir nach dem Urlaub wieder zu Hause.'), ('Vi var i Lofoten i to uker.', 'Wir waren zwei Wochen auf den Lofoten.'), ('Jeg har aldri sett så vakker natur.', 'Ich habe nie so schöne Natur gesehen.')],
       mistakes=[('Vi har vært i Lofoten i juli.', 'Vi var i Lofoten i juli.', '«i juli» (letzter) → Präteritum.')])
L.noun('hytte', 'f', 'Hütte, Ferienhaus', 'hytta', 'hytter', 'hyttene', 'Vi leide en hytte ved sjøen.', 'Wir haben eine Hütte am Meer gemietet.')
L.noun('fjelltur', 'm', 'Bergwanderung', 'fjellturen', 'fjellturer', 'fjellturene', 'Vi gikk mange fjellturer.', 'Wir haben viele Bergwanderungen gemacht.')
L.noun('utsikt', 'm', 'Aussicht', 'utsikten', 'utsikter', 'utsiktene', 'Utsikten var fantastisk.', 'Die Aussicht war fantastisch.')
L.mass('vær', 'n', 'Wetter', 'Været var fint hele uka.', 'Das Wetter war die ganze Woche schön.')
L.verb('fiske', 'angeln', 'fisker', 'fisket', 'har fisket', 'Vi fisket torsk.', 'Wir haben Kabeljau geangelt.')
L.verb('slappe av', 'sich entspannen', 'slapper av', 'slappet av', 'har slappet av', 'Vi slappet av på hytta.', 'Wir haben uns in der Hütte entspannt.')
L.verb('savne', 'vermissen', 'savner', 'savnet', 'har savnet', 'Jeg savner allerede fjellet.', 'Ich vermisse die Berge schon.')
L.adj('vakker', 'schön', 'vakkert', 'vakre', 'Naturen er vakker.', 'Die Natur ist schön.')
L.word('hjemme igjen', 'wieder zu Hause', 'adverb', 'Nå er vi hjemme igjen.', 'Jetzt sind wir wieder zu Hause.')
L.examples([('Vi leide en hytte ved sjøen i to uker.', 'Wir haben für zwei Wochen eine Hütte am Meer gemietet.'), ('Været var fint nesten hele tiden.', 'Das Wetter war fast die ganze Zeit schön.'),
            ('Jeg har aldri fisket så mye før.', 'Ich habe vorher nie so viel geangelt.'), ('Nå savner jeg allerede utsikten.', 'Jetzt vermisse ich schon die Aussicht.'), ('Neste år skal vi tilbake.', 'Nächstes Jahr fahren wir wieder hin.')])
L.reading('E-post fra Lofoten', [('Hei Anne!', 'Hallo Anne!'),
                                ('Nå er vi hjemme igjen etter tre uker i Lofoten.', 'Jetzt sind wir nach drei Wochen auf den Lofoten wieder zu Hause.'),
                                ('Vi leide en gammel rorbu i Reine, og utsikten var helt fantastisk.', 'Wir haben eine alte Fischerhütte in Reine gemietet, und die Aussicht war einfach fantastisch.'),
                                ('Den første uka regnet det mye, men etterpå var været fint.', 'In der ersten Woche hat es viel geregnet, aber danach war das Wetter schön.'),
                                ('Vi gikk på Reinebringen og fisket torsk hver kveld.', 'Wir sind auf den Reinebringen gestiegen und haben jeden Abend Kabeljau geangelt.'),
                                ('Jeg har aldri spist så mye fisk i hele mitt liv!', 'Ich habe in meinem ganzen Leben noch nie so viel Fisch gegessen!'),
                                ('Har du noen gang vært der? Du må reise dit!', 'Warst du jemals dort? Du musst hinfahren!'),
                                ('Hilsen Tone', 'Gruß, Tone')],
          [('Wie lange war Tone auf den Lofoten?', ['Drei Wochen', 'Eine Woche', 'Zwei Wochen'], 'Drei Wochen'),
           ('Wie war das Wetter in der ersten Woche?', ['Es hat viel geregnet', 'Schön', 'Sehr kalt'], 'Es hat viel geregnet'),
           ('Warum steht «har aldri spist» im Perfekt?', ['Lebenserfahrung bis jetzt', 'Bestimmter Zeitpunkt', 'Zukunft'], 'Lebenserfahrung bis jetzt')])
L.cw('Nå ___ vi hjemme igjen.', 'Jetzt sind wir wieder zu Hause.', ['er', 'var', 'har vært'], 'er', 'A2-tre-tider')
L.cw('Vi ___ en hytte i to uker i juli.', 'Wir haben im Juli zwei Wochen eine Hütte gemietet.', ['leide', 'har leid', 'leier'], 'leide', 'A2-tre-tider')
L.cw('Jeg ___ aldri ___ så mye fisk.', 'Ich habe nie so viel Fisch gegessen.', ['har … spist', 'spiste … –'], 'har … spist', 'A2-tre-tider')
L.cw('Neste sommer ___ vi til Island.', 'Nächsten Sommer fahren wir nach Island.', ['reiser', 'reiste', 'har reist'], 'reiser', 'A2-tre-tider')
L.cw('Da vi kom til hytta, ___ det allerede ___ mørkt.', 'Als wir zur Hütte kamen, war es schon dunkel geworden.', ['hadde … blitt', 'har … blitt'], 'hadde … blitt', 'A2-tre-tider')
L.tense('Vi slapper av på hytta.', 'Präteritum (i fjor)', ['Vi slappet av på hytta.', 'I fjor slappet vi av på hytta.'], 'A2-tre-tider')
L.tense('Jeg savner fjellet.', 'Perfekt', 'Jeg har savnet fjellet.', 'A2-tre-tider')
L.fix('I sommer har vi fisket hver dag (der Sommer ist vorbei).', 'I sommer fisket vi hver dag.', 'tense', 'Abgeschlossener Zeitraum → Präteritum.', 'A2-tre-tider')
L.tno('Wir waren zwei Wochen auf den Lofoten.', ['Vi var i Lofoten i to uker.', 'Vi var to uker i Lofoten.'], 'A2-tre-tider')
L.tno('Ich habe nie so schöne Natur gesehen.', 'Jeg har aldri sett så vakker natur.', 'A2-tre-tider')
L.tno('Jetzt vermisse ich schon die Aussicht.', ['Nå savner jeg allerede utsikten.', 'Jeg savner allerede utsikten nå.'], 'A2-tre-tider')
L.tde('Den første uka regnet det mye.', ['In der ersten Woche hat es viel geregnet.', 'Die erste Woche hat es viel geregnet.'], 'A2-tre-tider')
L.listen('Was haben sie jeden Abend gemacht?', 'Vi gikk på Reinebringen og fisket torsk hver kveld.', ['Kabeljau geangelt', 'Gewandert', 'Gegrillt'], 'Kabeljau geangelt')
L.dict('Været var fint nesten hele tiden.', 'Das Wetter war fast die ganze Zeit schön.')
L.dict('Neste år skal vi tilbake.', 'Nächstes Jahr fahren wir wieder hin.')
L.letter('Schreibe eine E-Mail an einen Freund über deinen letzten Urlaub (60–80 Wörter). Benutze alle drei Zeiten: wo du jetzt bist (Präsens), was du gemacht hast (Präteritum), eine Erfahrung (Perfekt).',
         ['nå er jeg', 'vi reiste', 'været var', 'jeg har aldri', 'neste år'],
         'Hei Jonas!\nNå er jeg hjemme igjen etter ferien. Vi reiste til Bergen og var der i ti dager. Været var overraskende fint, det regnet bare to dager. Vi gikk på Fløyen og spiste fiskesuppe på Bryggen. Jeg har aldri sett så mange turister på et sted! Neste år vil jeg reise til Nord-Norge. Hvordan har du hatt det?\nHilsen Mia',
         ['Alle drei Zeiten richtig.', 'Präteritum mit Zeitpunkt, Perfekt ohne.', 'Anrede und Gruß.'], minWords=60)
L.speak('Nå er vi hjemme igjen. Vi var i Lofoten i tre uker, og jeg har aldri sett så vakker natur.', 'Jetzt sind wir wieder zu Hause. Wir waren drei Wochen auf den Lofoten, und ich habe nie so schöne Natur gesehen.')
L.save()
