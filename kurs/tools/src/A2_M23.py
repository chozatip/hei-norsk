import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Lebensgeschichte ----------------
L = Lesson('A2-M23-L01', 'Livet mitt så langt',
           ['Den eigenen Lebenslauf erzählen', 'Zeitliche Abfolgen mit «etter at», «før», «mens», «siden» ausdrücken', 'Präteritum und Perfekt sicher unterscheiden'], 'A2-M22-L03')
L.rule('A2-tidskonj', 'Zeitkonjunktionen: før, etter at, mens, siden, til',
       ['før (bevor): Jeg spiste frokost før jeg gikk. – etter at (nachdem): Etter at jeg flyttet, begynte jeg på kurs.',
        'mens (während): Jeg hørte på radio mens jeg lagde mat. – til (bis): Vi ventet til bussen kom.',
        'siden (seit; auch: da/weil): Jeg har bodd her siden jeg var tjue. Siden det regner, blir vi hjemme.',
        'Es sind Nebensätze: Steht der Nebensatz vorn, kommt danach das Verb des Hauptsatzes (V2): Etter at vi giftet oss, flyttet vi til Bergen.',
        'Zeitpunkt abgeschlossen → Präteritum (I 2015 flyttet jeg). Bis heute → Perfekt (Jeg har bodd her i fem år).'],
       table=(['Konjunktion', 'Deutsch', 'Beispiel'], [['før', 'bevor', 'før jeg kom til Norge'], ['etter at', 'nachdem', 'etter at jeg var ferdig'], ['mens', 'während', 'mens jeg studerte'], ['siden', 'seit', 'siden jeg var barn'], ['til', 'bis', 'til jeg fikk jobb']]),
       ex=[('Før jeg kom til Norge, jobbet jeg som sykepleier i Polen.', 'Bevor ich nach Norwegen kam, arbeitete ich als Krankenschwester in Polen.'), ('Mens jeg studerte, jobbet jeg på en kafé.', 'Während ich studierte, arbeitete ich in einem Café.'), ('Jeg har bodd i Norge siden 2019.', 'Ich wohne seit 2019 in Norwegen.')],
       mistakes=[('Etter jeg flyttet, …', 'Etter at jeg flyttet, …', 'Konjunktion «nachdem» = etter at.'), ('Før jeg kom til Norge, jeg jobbet i Polen.', 'Før jeg kom til Norge, jobbet jeg i Polen.', 'Nach dem Nebensatz: Verb vor Subjekt.'), ('Jeg bor her siden tre år.', 'Jeg har bodd her i tre år.', 'Dauer bis heute: Perfekt + i.')])
L.word('før', 'bevor; früher', 'conjunction', 'Vask hendene før du spiser.', 'Wasch die Hände, bevor du isst.')
L.phrase('etter at', 'nachdem', 'Etter at filmen var slutt, gikk vi hjem.', 'Nachdem der Film zu Ende war, gingen wir nach Hause.')
L.word('mens', 'während', 'conjunction', 'Hun leste mens jeg kjørte.', 'Sie las, während ich fuhr.')
L.word('siden', 'seit; da', 'conjunction', 'Vi har kjent hverandre siden skolen.', 'Wir kennen uns seit der Schule.')
L.verb('vokse opp', 'aufwachsen', 'vokser opp', 'vokste opp', 'har vokst opp', 'Jeg vokste opp i en liten by.', 'Ich bin in einer kleinen Stadt aufgewachsen.')
L.verb('gifte seg', 'heiraten', 'gifter seg', 'giftet seg', 'har giftet seg', 'De giftet seg i 2018.', 'Sie haben 2018 geheiratet.')
L.verb('fullføre', 'abschließen, beenden', 'fullfører', 'fullførte', 'har fullført', 'Hun fullførte studiet i fjor.', 'Sie hat das Studium letztes Jahr abgeschlossen.')
L.verb('flytte', 'umziehen', 'flytter', 'flyttet', 'har flyttet', 'Vi flyttet til Norge for fem år siden.', 'Wir sind vor fünf Jahren nach Norwegen gezogen.')
L.noun('barndom', 'm', 'Kindheit', 'barndommen', 'barndommer', 'barndommene', 'Jeg hadde en fin barndom.', 'Ich hatte eine schöne Kindheit.')
L.noun('ungdom', 'm', 'Jugend', 'ungdommen', 'ungdommer', 'ungdommene', 'I ungdommen spilte jeg i et band.', 'In meiner Jugend habe ich in einer Band gespielt.')
L.examples([('Jeg er født i 1990 og vokste opp i Hamburg.', 'Ich bin 1990 geboren und in Hamburg aufgewachsen.'), ('Etter at jeg var ferdig med skolen, studerte jeg økonomi.', 'Nachdem ich mit der Schule fertig war, studierte ich Wirtschaft.'),
            ('For fem år siden flyttet vi til Trondheim.', 'Vor fünf Jahren zogen wir nach Trondheim.'), ('Siden da har jeg jobbet på sykehuset.', 'Seitdem arbeite ich im Krankenhaus.'), ('Vi ventet til regnet stoppet.', 'Wir warteten, bis der Regen aufhörte.')])
L.reading('Fra Syria til Steinkjer', [('Omar er født i Aleppo i 1988. Han vokste opp med tre søsken.', 'Omar wurde 1988 in Aleppo geboren. Er wuchs mit drei Geschwistern auf.'),
                                     ('Etter at han fullførte videregående, studerte han til å bli ingeniør.', 'Nachdem er das Gymnasium abgeschlossen hatte, studierte er, um Ingenieur zu werden.'),
                                     ('I 2015 kom han til Norge. Før han fikk jobb, gikk han på norskkurs i to år.', '2015 kam er nach Norwegen. Bevor er Arbeit bekam, ging er zwei Jahre in einen Norwegischkurs.'),
                                     ('Mens han gikk på kurset, jobbet han frivillig i en sportsklubb.', 'Während er den Kurs besuchte, arbeitete er ehrenamtlich in einem Sportverein.'),
                                     ('Siden 2018 har han jobbet hos et byggefirma i Steinkjer, og i fjor giftet han seg.', 'Seit 2018 arbeitet er bei einer Baufirma in Steinkjer, und letztes Jahr hat er geheiratet.')],
          [('Was hat Omar studiert?', ['Ingenieurwesen', 'Medizin', 'Sport'], 'Ingenieurwesen'),
           ('Was machte er, während er den Kurs besuchte?', ['Ehrenamtliche Arbeit im Sportverein', 'Er arbeitete auf dem Bau', 'Er studierte noch einmal'], 'Ehrenamtliche Arbeit im Sportverein'),
           ('Seit wann arbeitet er in Steinkjer?', ['Seit 2018', 'Seit 2015', 'Seit letztem Jahr'], 'Seit 2018')])
L.cw('___ jeg kom til Norge, bodde jeg i Berlin.', 'Bevor ich nach Norwegen kam, wohnte ich in Berlin.', ['Før', 'Etter at', 'Mens'], 'Før', 'A2-tidskonj')
L.cw('___ at vi giftet oss, flyttet vi til Bergen.', 'Nachdem wir geheiratet hatten, zogen wir nach Bergen.', ['Etter', 'Før', 'Siden'], 'Etter', 'A2-tidskonj')
L.cw('Jeg hørte på musikk ___ jeg vasket opp.', 'Ich hörte Musik, während ich abwusch.', ['mens', 'før', 'til'], 'mens', 'A2-tidskonj')
L.cw('Jeg har bodd her ___ 2019.', 'Ich wohne seit 2019 hier.', ['siden', 'i', 'for'], 'siden', 'A2-tidskonj')
L.cw('Vi ventet ___ bussen kom.', 'Wir warteten, bis der Bus kam.', ['til', 'mens', 'før'], 'til', 'A2-tidskonj')
L.cw('Før jeg kom hit, ___ jeg som lærer.', 'Bevor ich herkam, arbeitete ich als Lehrer.', ['jobbet', 'jeg jobbet', 'har jobbet'], 'jobbet', 'A2-tidskonj')
L.fix('Etter jeg spiste, gikk jeg en tur.', 'Etter at jeg spiste, gikk jeg en tur.', 'missing', 'nachdem = etter at.', 'A2-tidskonj')
L.fix('Mens jeg studerte, jeg jobbet på en kafé.', 'Mens jeg studerte, jobbet jeg på en kafé.', 'order', 'Nach vorangestelltem Nebensatz kommt das Verb.', 'A2-tidskonj')
L.fix('Jeg bor i Norge siden fem år.', 'Jeg har bodd i Norge i fem år.', 'form', 'Dauer bis jetzt: Perfekt + i + Zeitraum.', 'A2-tidskonj')
L.build('Nachdem ich die Schule beendet hatte, zog ich nach Oslo.', 'Etter at jeg fullførte skolen , flyttet jeg til Oslo .', ['jeg flyttet'], 'A2-tidskonj')
L.tno('Ich bin in einer kleinen Stadt aufgewachsen.', ['Jeg vokste opp i en liten by.', 'Jeg har vokst opp i en liten by.'], 'A2-tidskonj')
L.tno('Während ich studierte, wohnte ich bei meiner Tante.', ['Mens jeg studerte, bodde jeg hos tanta mi.', 'Mens jeg studerte, bodde jeg hos tanten min.'], 'A2-tidskonj')
L.tno('Sie haben 2018 geheiratet.', ['De giftet seg i 2018.'], 'A2-tidskonj')
L.tde('Siden da har jeg jobbet på sykehuset.', ['Seitdem arbeite ich im Krankenhaus.', 'Seitdem habe ich im Krankenhaus gearbeitet.'], 'A2-tidskonj')
L.tense('Vi flytter til Trondheim.', 'Präteritum', ['Vi flyttet til Trondheim.'], 'A2-tidskonj')
L.word_in('aufwachsen', 'vokse opp', None, 'A2-tidskonj')
L.word_in('Kindheit', 'barndom', None, 'A2-tidskonj')
L.listen('Wann kam Omar nach Norwegen?', 'I 2015 kom han til Norge.', ['2015', '2018', '1988'], '2015')
L.listen('Was passierte letztes Jahr?', 'I fjor giftet han seg.', ['Er hat geheiratet.', 'Er ist umgezogen.', 'Er hat eine Arbeit gefunden.'], 'Er hat geheiratet.')
L.dict('Etter at jeg var ferdig med skolen, studerte jeg økonomi.', 'Nachdem ich mit der Schule fertig war, studierte ich Wirtschaft.')
L.dict('Jeg vokste opp i en liten by ved sjøen.', 'Ich bin in einer kleinen Stadt am Meer aufgewachsen.')
L.essay('Erzähle deine Lebensgeschichte bis heute (Geburt, Kindheit, Schule/Ausbildung, Arbeit, wichtige Ereignisse). Benutze mindestens drei Zeitkonjunktionen.',
        ['jeg er født', 'jeg vokste opp', 'etter at', 'før', 'mens', 'siden'],
        'Jeg er født i 1985 i Leipzig, og jeg vokste opp med en eldre bror. Etter at jeg var ferdig med skolen, utdannet jeg meg til kokk. Mens jeg jobbet på en restaurant i Berlin, møtte jeg kona mi. Hun er norsk. Før vi flyttet til Norge, lærte vi begge å snakke norsk. Vi kom til Stavanger i 2020. Siden da har jeg jobbet på et hotell, og nå har vi to barn.',
        ['Präteritum für abgeschlossene Ereignisse.', 'Perfekt mit «siden».', 'Wortstellung nach Nebensätzen.'], minWords=60)
L.speak('Før jeg kom til Norge, jobbet jeg som kokk.', 'Bevor ich nach Norwegen kam, arbeitete ich als Koch.')
L.save()

# ---------------- L02 Erinnerungen ----------------
L = Lesson('A2-M23-L02', 'Da jeg var liten',
           ['Über Gewohnheiten in der Vergangenheit sprechen («pleide å»)', 'Erinnerungen erzählen', '«da» und «når» in der Vergangenheit richtig verwenden'], 'A2-M23-L01')
L.rule('A2-pleide', 'Gewohnheiten früher: pleide å, brukte å',
       ['pleie å + Infinitiv = gewöhnlich etwas tun. Präsens: Jeg pleier å sykle. (Normalerweise fahre ich Rad.)',
        'Präteritum: Jeg pleide å … (Früher habe ich immer …): Da jeg var liten, pleide vi å feriere hos besteforeldrene.',
        'Alternative (eher gesprochen): brukte å: Vi brukte å bade i elva.',
        'Einmaliges Ereignis in der Vergangenheit: da (als). Wiederholtes: når (immer wenn) oder hver gang: Når det snødde, gikk vi på ski.',
        'Erinnern: huske (sich erinnern): Jeg husker at … / Husker du da …?'],
       formula='pleide å + Infinitiv',
       ex=[('Vi pleide å reise til Sverige hver sommer.', 'Wir sind früher jeden Sommer nach Schweden gefahren.'), ('Da jeg var ti år, fikk jeg en hund.', 'Als ich zehn war, bekam ich einen Hund.'), ('Når det regnet, spilte vi kort.', 'Immer wenn es regnete, spielten wir Karten.')],
       mistakes=[('Vi pleide reise til Sverige.', 'Vi pleide å reise til Sverige.', 'pleie + å + Infinitiv.'), ('Når jeg var liten, bodde vi i Bonn.', 'Da jeg var liten, bodde vi i Bonn.', 'Einmaliger Zeitraum in der Vergangenheit: da.'), ('Jeg husker meg det.', 'Jeg husker det.', 'huske ist nicht reflexiv.')])
L.verb('pleie', 'pflegen, gewöhnlich tun', 'pleier', 'pleide', 'har pleid', 'Hva pleier du å gjøre i helgene?', 'Was machst du normalerweise am Wochenende?')
L.verb('huske', 'sich erinnern', 'husker', 'husket', 'har husket', 'Husker du den første skoledagen din?', 'Erinnerst du dich an deinen ersten Schultag?')
L.verb('glemme', 'vergessen', 'glemmer', 'glemte', 'har glemt', 'Jeg glemmer aldri den sommeren.', 'Ich vergesse diesen Sommer nie.')
L.noun('minne', 'n', 'Erinnerung', 'minnet', 'minner', 'minnene', 'Jeg har mange gode minner fra barndommen.', 'Ich habe viele gute Erinnerungen an die Kindheit.')
L.phrase('besteforeldre', 'Großeltern (Pl., bestemt: besteforeldrene)', 'Vi var ofte hos besteforeldrene våre.', 'Wir waren oft bei unseren Großeltern.')
L.phrase('søsken', 'Geschwister (Pl., bestemt: søsknene)', 'Har du søsken?', 'Hast du Geschwister?')
L.adj('morsom', 'lustig', 'morsomt', 'morsomme', 'Det var en morsom tid.', 'Das war eine lustige Zeit.')
L.adj('streng', 'streng', 'strengt', 'strenge', 'Læreren vår var veldig streng.', 'Unser Lehrer war sehr streng.')
L.phrase('hver gang', 'jedes Mal (wenn)', 'Hver gang vi kom, bakte bestemor kake.', 'Jedes Mal, wenn wir kamen, backte Oma Kuchen.')
L.examples([('Da jeg var liten, pleide jeg å klatre i trærne.', 'Als ich klein war, bin ich immer auf Bäume geklettert.'), ('Husker du da vi mistet nøklene på stranda?', 'Erinnerst du dich, als wir die Schlüssel am Strand verloren?'),
            ('Hver jul pleide hele familien å samles hos mormor.', 'Jedes Weihnachten kam die ganze Familie bei Oma zusammen.'), ('Jeg pleier å drikke kaffe om morgenen.', 'Morgens trinke ich normalerweise Kaffee.'), ('Det var bedre før – eller var det?', 'Früher war alles besser – oder doch nicht?')])
L.dialog('Gamle bilder', 'Geschwister schauen alte Fotos an.', ('Ida', 'Jon'), [
    ('A', 'Se! Her er hytta til bestefar. Husker du den?', 'Schau! Hier ist Opas Hütte. Erinnerst du dich daran?'),
    ('B', 'Selvfølgelig! Vi pleide å være der hver påske.', 'Natürlich! Wir waren jedes Ostern dort.'),
    ('A', 'Og når det var fint vær, gikk vi på ski hele dagen.', 'Und wenn schönes Wetter war, fuhren wir den ganzen Tag Ski.'),
    ('B', 'Jeg husker da du brakk armen i bakken.', 'Ich erinnere mich, als du dir am Hang den Arm gebrochen hast.'),
    ('A', 'Ja, det glemmer jeg aldri. Jeg var åtte år.', 'Ja, das vergesse ich nie. Ich war acht.'),
    ('B', 'Det var en fin tid. Skal vi dra dit igjen i påsken?', 'Das war eine schöne Zeit. Sollen wir an Ostern wieder hinfahren?')])
L.cw('Vi pleide ___ bade i elva.', 'Wir haben früher immer im Fluss gebadet.', ['å', '–', 'og'], 'å', 'A2-pleide')
L.cw('___ jeg var liten, bodde vi på landet.', 'Als ich klein war, wohnten wir auf dem Land.', ['Da', 'Når', 'Hvis'], 'Da', 'A2-pleide')
L.cw('___ det snødde, gikk vi på ski.', 'Immer wenn es schneite, fuhren wir Ski.', ['Når', 'Da', 'Hvis'], 'Når', 'A2-pleide')
L.cw('Jeg ___ å drikke te om kvelden.', 'Abends trinke ich normalerweise Tee.', ['pleier', 'pleide', 'pleie'], 'pleier', 'A2-pleide')
L.cw('___ du den første skoledagen?', 'Erinnerst du dich an den ersten Schultag?', ['Husker', 'Glemmer', 'Minner'], 'Husker', 'A2-pleide')
L.fix('Vi pleide gå i kirken på julaften.', 'Vi pleide å gå i kirken på julaften.', 'missing', 'pleie + å + Infinitiv.', 'A2-pleide')
L.fix('Når jeg var tolv, fikk jeg en sykkel.', 'Da jeg var tolv, fikk jeg en sykkel.', 'word', 'Einmalig in der Vergangenheit: da.', 'A2-pleide')
L.mq('Før spilte jeg fotball hver lørdag.', ['Jeg pleide å spille fotball hver lørdag.', 'Før pleide jeg å spille fotball hver lørdag.'], 'Sage es mit «pleide å».', 'pleide å', 'A2-pleide')
L.tno('Als ich klein war, hatte ich Angst vor Hunden.', ['Da jeg var liten, var jeg redd for hunder.'], 'A2-pleide')
L.tno('Wir sind früher jeden Sommer nach Schweden gefahren.', ['Vi pleide å reise til Sverige hver sommer.', 'Vi pleide å dra til Sverige hver sommer.', 'Hver sommer pleide vi å reise til Sverige.'], 'A2-pleide')
L.tno('Ich habe viele gute Erinnerungen.', ['Jeg har mange gode minner.'], 'A2-pleide')
L.tde('Hver gang vi kom, bakte bestemor kake.', ['Jedes Mal, wenn wir kamen, backte Oma Kuchen.', 'Jedes Mal, wenn wir kamen, backte Großmutter Kuchen.'], 'A2-pleide')
L.vconj('pleie – Präteritum', 'Gruppe 3', ['pleide'], 'A2-pleide')
L.word_in('Erinnerung', 'minne', None, 'A2-pleide')
L.word_in('vergessen', 'glemme', None, 'A2-pleide')
L.listen('Wann waren sie in der Hütte?', 'Vi pleide å være der hver påske.', ['Jedes Ostern', 'Jeden Sommer', 'Jedes Weihnachten'], 'Jedes Ostern')
L.listen('Was ist Ida passiert?', 'Jeg husker da du brakk armen i bakken.', ['Sie hat sich den Arm gebrochen.', 'Sie hat sich verlaufen.', 'Sie hat die Schlüssel verloren.'], 'Sie hat sich den Arm gebrochen.')
L.dict('Da jeg var liten, pleide jeg å klatre i trærne.', 'Als ich klein war, bin ich immer auf Bäume geklettert.')
L.dict('Husker du da vi bodde i Bergen?', 'Erinnerst du dich, als wir in Bergen wohnten?')
L.retell('Erzähle von einer Erinnerung aus deiner Kindheit: Wo hast du gewohnt, was habt ihr gewöhnlich gemacht (pleide å), und ein besonderes Ereignis (da …).',
         ['da jeg var liten', 'vi pleide å', 'når', 'jeg husker at', 'det glemmer jeg aldri'],
         'Da jeg var liten, bodde vi i en landsby nær Salzburg. Om sommeren pleide vi å bade i en innsjø, og når det regnet, spilte vi kort hos naboen. Jeg husker at bestefar lærte meg å fiske. En dag fikk jeg en stor fisk, og hele familien spiste den til middag. Det glemmer jeg aldri.',
         ['pleide å für Gewohnheiten.', 'da / når richtig.'])
L.speak('Da jeg var liten, pleide vi å bade i elva.', 'Als ich klein war, haben wir immer im Fluss gebadet.')
L.save()

# ---------------- L03 Zukunftspläne ----------------
L = Lesson('A2-M23-L03', 'Planer for framtida',
           ['Pläne und Absichten genau ausdrücken', 'Zeitangaben für die Zukunft (om, innen, etter hvert)', 'Über Hoffnungen und Unsicherheit sprechen (kanskje, sannsynligvis)'], 'A2-M23-L02')
L.rule('A2-planer', 'Zukunft planen: Zeitangaben und Sicherheit',
       ['Pläne: skal (fester Plan), har tenkt å (Absicht), planlegger å, kommer til å (Vorhersage).',
        'Zeit: om to år (in zwei Jahren), innen 2030 (bis spätestens 2030), etter hvert (nach und nach), på sikt (langfristig), neste år.',
        'Achtung: «om» + Zeitraum = in (Zukunft): om en uke. «for … siden» = vor (Vergangenheit): for en uke siden.',
        'Sicherheit: sikkert (sicher), sannsynligvis (wahrscheinlich), kanskje (vielleicht), neppe (kaum).',
        'Bedingung: Hvis alt går bra, skal jeg … / Det kommer an på … (Es hängt davon ab …)'],
       table=(['Ausdruck', 'Deutsch'], [['om to år', 'in zwei Jahren'], ['for to år siden', 'vor zwei Jahren'], ['innen 2030', 'bis (spätestens) 2030'], ['etter hvert', 'nach und nach'], ['det kommer an på', 'es kommt darauf an']]),
       ex=[('Om to år skal jeg ta B2-prøven.', 'In zwei Jahren mache ich die B2-Prüfung.'), ('Jeg kommer sannsynligvis til å bli i Norge.', 'Ich werde wahrscheinlich in Norwegen bleiben.'), ('Det kommer an på økonomien.', 'Das hängt von den Finanzen ab.')],
       mistakes=[('I to år skal jeg flytte.', 'Om to år skal jeg flytte.', 'Zukunft: om + Zeitraum.'), ('Det kommer an av været.', 'Det kommer an på været.', 'komme an på.'), ('Jeg har tenkt flytte.', 'Jeg har tenkt å flytte.', 'har tenkt å + Infinitiv.')])
L.noun('framtid', 'm', 'Zukunft', 'framtida', 'framtider', 'framtidene', 'Hva tenker du om framtida?', 'Was denkst du über die Zukunft?', defSgAlt='framtiden')
L.noun('plan', 'm', 'Plan', 'planen', 'planer', 'planene', 'Har du noen planer for sommeren?', 'Hast du Pläne für den Sommer?')
L.noun('mål', 'n', 'Ziel', 'målet', 'mål', 'målene', 'Målet mitt er å snakke flytende.', 'Mein Ziel ist es, fließend zu sprechen.')
L.verb('planlegge', 'planen', 'planlegger', 'planla', 'har planlagt', 'Vi planlegger å kjøpe hus.', 'Wir planen, ein Haus zu kaufen.')
L.verb('bestemme seg', 'sich entscheiden', 'bestemmer seg', 'bestemte seg', 'har bestemt seg', 'Jeg har ikke bestemt meg ennå.', 'Ich habe mich noch nicht entschieden.')
L.word('sannsynligvis', 'wahrscheinlich', 'adverb', 'Det blir sannsynligvis regn.', 'Es gibt wahrscheinlich Regen.')
L.word('neppe', 'kaum', 'adverb', 'Han kommer neppe i dag.', 'Er kommt heute kaum.')
L.phrase('etter hvert', 'nach und nach, mit der Zeit', 'Etter hvert ble det lettere.', 'Mit der Zeit wurde es leichter.')
L.phrase('det kommer an på', 'es kommt darauf an', 'Det kommer an på været.', 'Es kommt auf das Wetter an.')
L.word('innen', 'bis (spätestens), innerhalb', 'preposition', 'Søknaden må sendes innen fredag.', 'Die Bewerbung muss bis Freitag geschickt werden.')
L.examples([('Hva har du tenkt å gjøre etter kurset?', 'Was hast du nach dem Kurs vor?'), ('Om fem år håper jeg å ha fast jobb.', 'In fünf Jahren hoffe ich, eine feste Stelle zu haben.'),
            ('Vi har ikke bestemt oss ennå – det kommer an på prisen.', 'Wir haben uns noch nicht entschieden – es kommt auf den Preis an.'), ('Etter hvert vil jeg starte mitt eget firma.', 'Mit der Zeit möchte ich meine eigene Firma gründen.'), ('Innen 2030 vil jeg ha norsk statsborgerskap.', 'Bis 2030 möchte ich die norwegische Staatsbürgerschaft haben.')])
L.dialog('Etter kurset', 'Eine Lehrerin fragt eine Kursteilnehmerin.', ('Lærer', 'Daria'), [
    ('A', 'Kurset er snart ferdig. Hva har du tenkt å gjøre etterpå?', 'Der Kurs ist bald zu Ende. Was hast du danach vor?'),
    ('B', 'Jeg skal begynne på et B1-kurs i januar.', 'Ich fange im Januar mit einem B1-Kurs an.'),
    ('A', 'Flott! Og jobbmessig?', 'Toll! Und beruflich?'),
    ('B', 'Jeg håper å få jobb som regnskapsfører. Det kommer an på om utdanningen min blir godkjent.', 'Ich hoffe, eine Stelle als Buchhalterin zu bekommen. Es kommt darauf an, ob meine Ausbildung anerkannt wird.'),
    ('A', 'Når får du svar?', 'Wann bekommst du eine Antwort?'),
    ('B', 'Sannsynligvis om en måned. Jeg sendte søknaden for tre uker siden.', 'Wahrscheinlich in einem Monat. Ich habe den Antrag vor drei Wochen geschickt.')])
L.cw('___ to år skal jeg ta førerkort.', 'In zwei Jahren mache ich den Führerschein.', ['Om', 'I', 'For'], 'Om', 'A2-planer')
L.cw('Jeg flyttet hit for tre år ___.', 'Ich bin vor drei Jahren hierher gezogen.', ['siden', 'om', 'før'], 'siden', 'A2-planer')
L.cw('Det kommer an ___ været.', 'Es kommt auf das Wetter an.', ['på', 'av', 'om'], 'på', 'A2-planer')
L.cw('Jeg har tenkt ___ studere videre.', 'Ich habe vor weiterzustudieren.', ['å', '–', 'til'], 'å', 'A2-planer')
L.cw('Søknaden må sendes ___ 1. mars.', 'Die Bewerbung muss bis zum 1. März geschickt werden.', ['innen', 'om', 'siden'], 'innen', 'A2-planer')
L.cw('Han kommer ___ i dag – han er syk.', 'Er kommt heute kaum – er ist krank.', ['neppe', 'sikkert', 'sannsynligvis'], 'neppe', 'A2-planer')
L.fix('I en uke reiser vi til Spania.', 'Om en uke reiser vi til Spania.', 'preposition', 'Zukunft: om + Zeitraum.', 'A2-planer')
L.fix('Det kommer an av hvor mye det koster.', 'Det kommer an på hvor mye det koster.', 'preposition', 'komme an på.', 'A2-planer')
L.pick('«for en uke siden» bedeutet …', ['vor einer Woche', 'in einer Woche', 'seit einer Woche'], 'vor einer Woche', prompt='Bedeutung', rule='A2-planer')
L.pick('Welches Wort drückt die größte Unsicherheit aus?', ['neppe', 'sannsynligvis', 'sikkert'], 'neppe', prompt='Sicherheit', rule='A2-planer')
L.tno('Ich habe mich noch nicht entschieden.', ['Jeg har ikke bestemt meg ennå.', 'Jeg har ikke bestemt meg enda.'], 'A2-planer')
L.tno('In fünf Jahren möchte ich ein Haus kaufen.', ['Om fem år vil jeg kjøpe et hus.', 'Om fem år vil jeg kjøpe hus.', 'Om fem år har jeg lyst til å kjøpe et hus.'], 'A2-planer')
L.tno('Was hast du nach dem Kurs vor?', ['Hva har du tenkt å gjøre etter kurset?'], 'A2-planer')
L.tde('Etter hvert vil jeg starte mitt eget firma.', ['Mit der Zeit möchte ich meine eigene Firma gründen.', 'Nach und nach will ich meine eigene Firma gründen.'], 'A2-planer')
L.word_in('Ziel', 'mål', None, 'A2-planer')
L.word_in('wahrscheinlich', 'sannsynligvis', None, 'A2-planer')
L.word_in('Zukunft', 'framtid', None, 'A2-planer')
L.listen('Wann beginnt Daria den B1-Kurs?', 'Jeg skal begynne på et B1-kurs i januar.', ['Im Januar', 'In einem Monat', 'Nächsten Sommer'], 'Im Januar')
L.listen('Wann hat sie den Antrag geschickt?', 'Jeg sendte søknaden for tre uker siden.', ['Vor drei Wochen', 'In drei Wochen', 'Vor einem Monat'], 'Vor drei Wochen')
L.dict('Om to år skal jeg ta B2-prøven.', 'In zwei Jahren mache ich die B2-Prüfung.')
L.dict('Det kommer an på om jeg får jobb.', 'Es kommt darauf an, ob ich Arbeit bekomme.')
L.essay('Schreibe über deine Pläne für die nächsten fünf Jahre: Sprache, Arbeit, Wohnen, Freizeit. Zeige, was sicher ist und was unsicher (skal, har tenkt å, kanskje, sannsynligvis, det kommer an på).',
        ['om … år', 'jeg skal', 'jeg har tenkt å', 'sannsynligvis', 'det kommer an på'],
        'Neste år skal jeg ta norskprøven på B1-nivå. Etter det har jeg tenkt å søke jobb som sykepleier. Jeg må få autorisasjon først, og det tar sannsynligvis et halvt år. Om tre år håper jeg at vi kan kjøpe en leilighet, men det kommer an på økonomien. Kanskje flytter vi til en mindre by, for der er det billigere. Etter hvert vil jeg også lære å seile.',
        ['Zukunftsformen variiert.', 'om / for … siden richtig.', 'Sicherheitsgrade.'], minWords=60)
L.speak('Om to år skal jeg ta B2-prøven, men det kommer an på tiden.', 'In zwei Jahren mache ich die B2-Prüfung, aber es kommt auf die Zeit an.')
L.save()
