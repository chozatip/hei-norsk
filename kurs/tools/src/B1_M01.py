import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Präteritum oder Perfekt? ----------------
L = Lesson('B1-M01-L01', 'Preteritum eller perfektum?',
           ['Präteritum und Perfekt auch in schwierigen Fällen richtig wählen', 'Zeitangaben richtig mit der Zeitform kombinieren', 'Den Unterschied zum Deutschen verstehen'], 'A2-M24-L03')
L.rule('B1-pret-perf', 'Präteritum oder Perfekt – die Feinheiten',
       ['Im Deutschen erzählt man mündlich meist im Perfekt. Im Norwegischen NICHT: Ist der Zeitpunkt in der Vergangenheit genannt oder klar, steht immer Präteritum: I går kjøpte jeg en sykkel (nicht: har kjøpt).',
        'Perfekt = Verbindung zur Gegenwart: (1) Erfahrung ohne Zeitpunkt: Jeg har vært i Japan. (2) Dauer bis jetzt: Hun har jobbet her i ti år. (3) Ergebnis jetzt wichtig: Jeg har mistet nøkkelen (= ich habe ihn jetzt nicht).',
        'Signalwörter Präteritum: i går, i fjor, for … siden, da, i 2010, forrige uke, den gangen.',
        'Signalwörter Perfekt: noen gang, aldri, ennå / enda ikke, allerede, nettopp (gerade eben), i det siste (in letzter Zeit), siden (seit), hittil (bisher).',
        'Achtung bei «i»: Jeg har bodd her i to år (und wohne noch hier) – Jeg bodde der i to år (abgeschlossen).'],
       table=(['Satz', 'Bedeutung'], [['Jeg bodde i Bergen i to år.', 'Abgeschlossen, ich wohne nicht mehr dort.'], ['Jeg har bodd i Bergen i to år.', 'Ich wohne seit zwei Jahren (noch) dort.'], ['Har du sett filmen?', 'Kennst du den Film (irgendwann)?'], ['Så du filmen i går?', 'Bestimmter Zeitpunkt.']]),
       ex=[('Jeg har nettopp spist.', 'Ich habe gerade gegessen.'), ('Han flyttet til Norge for åtte år siden og har bodd her siden.', 'Er zog vor acht Jahren nach Norwegen und wohnt seitdem hier.'), ('Har du noen gang smakt lutefisk?', 'Hast du jemals Lutefisk probiert?')],
       mistakes=[('I går har jeg vært på kino.', 'I går var jeg på kino.', 'Zeitpunkt genannt → Präteritum.'), ('Jeg bor her i fem år.', 'Jeg har bodd her i fem år.', 'Dauer bis jetzt → Perfekt.'), ('Da jeg har kommet hjem, …', 'Da jeg kom hjem, …', 'Nach «da» (als) Präteritum.')])
L.word('nettopp', 'gerade eben', 'adverb', 'Toget har nettopp gått.', 'Der Zug ist gerade abgefahren.')
L.word('hittil', 'bisher', 'adverb', 'Hittil har alt gått bra.', 'Bisher ist alles gut gegangen.')
L.phrase('i det siste', 'in letzter Zeit', 'Jeg har sovet dårlig i det siste.', 'Ich habe in letzter Zeit schlecht geschlafen.')
L.phrase('noen gang', 'jemals', 'Har du noen gang vært på Svalbard?', 'Warst du jemals auf Spitzbergen?')
L.phrase('den gangen', 'damals', 'Den gangen hadde vi ikke mobiltelefon.', 'Damals hatten wir kein Handy.')
L.word('allerede', 'schon, bereits', 'adverb', 'Jeg har allerede betalt.', 'Ich habe schon bezahlt.')
L.verb('oppleve', 'erleben', 'opplever', 'opplevde', 'har opplevd', 'Vi har opplevd mye sammen.', 'Wir haben viel zusammen erlebt.')
L.verb('miste', 'verlieren', 'mister', 'mistet', 'har mistet', 'Jeg har mistet lommeboka.', 'Ich habe mein Portemonnaie verloren.')
L.noun('opplevelse', 'm', 'Erlebnis', 'opplevelsen', 'opplevelser', 'opplevelsene', 'Det var en fantastisk opplevelse.', 'Es war ein fantastisches Erlebnis.')
L.examples([('Har du lest boka? – Ja, jeg leste den i sommer.', 'Hast du das Buch gelesen? – Ja, ich habe es im Sommer gelesen.'), ('Vi har hatt mye regn i det siste.', 'Wir hatten in letzter Zeit viel Regen.'),
            ('Hun studerte medisin i Trondheim og jobbet deretter i Tromsø.', 'Sie studierte Medizin in Trondheim und arbeitete danach in Tromsø.'), ('Hittil har over tusen personer meldt seg på.', 'Bisher haben sich über tausend Personen angemeldet.'), ('Jeg har allerede sett den filmen to ganger.', 'Ich habe diesen Film schon zweimal gesehen.')])
L.reading('Et intervju med en innvandrer', [('– Hvor lenge har du bodd i Norge?', '– Wie lange wohnst du schon in Norwegen?'),
                                            ('– I elleve år. Jeg kom hit i 2014, rett etter at jeg hadde tatt eksamen i Warszawa.', '– Seit elf Jahren. Ich kam 2014 hierher, direkt nachdem ich in Warschau meinen Abschluss gemacht hatte.'),
                                            ('– Hva var det vanskeligste i begynnelsen?', '– Was war am Anfang das Schwierigste?'),
                                            ('– Mørket. Den første vinteren var jeg nesten deprimert. Men jeg har lært å like vinteren.', '– Die Dunkelheit. Im ersten Winter war ich fast depressiv. Aber ich habe gelernt, den Winter zu mögen.'),
                                            ('– Har du noen gang tenkt på å flytte tilbake?', '– Hast du jemals daran gedacht zurückzuziehen?'),
                                            ('– Ja, i 2020, under pandemien. Men nå har jeg funnet min plass her.', '– Ja, 2020, während der Pandemie. Aber jetzt habe ich hier meinen Platz gefunden.')],
          [('Wann kam die Person nach Norwegen?', ['2014', '2020', 'Vor elf Monaten'], '2014'),
           ('Was war am Anfang schwierig?', ['Die Dunkelheit', 'Die Sprache', 'Die Arbeit'], 'Die Dunkelheit'),
           ('Warum steht «har lært» im Perfekt?', ['Das Ergebnis gilt bis heute.', 'Es ist ein bestimmter Zeitpunkt.', 'Nach «men» steht immer Perfekt.'], 'Das Ergebnis gilt bis heute.')])
L.cw('I går ___ jeg en gammel venn.', 'Gestern habe ich einen alten Freund getroffen.', ['traff', 'har truffet', 'treffer'], 'traff', 'B1-pret-perf')
L.cw('Jeg ___ aldri vært i Nord-Norge.', 'Ich war noch nie in Nordnorwegen.', ['har', 'var', 'hadde'], 'har', 'B1-pret-perf')
L.cw('Hun ___ i banken siden 2015.', 'Sie arbeitet seit 2015 in der Bank.', ['har jobbet', 'jobbet', 'jobber'], 'har jobbet', 'B1-pret-perf')
L.cw('Toget har ___ gått.', 'Der Zug ist gerade abgefahren.', ['nettopp', 'i går', 'for lenge siden'], 'nettopp', 'B1-pret-perf')
L.cw('Da jeg ___ hjem, var middagen klar.', 'Als ich nach Hause kam, war das Abendessen fertig.', ['kom', 'har kommet', 'kommer'], 'kom', 'B1-pret-perf')
L.cw('Vi ___ i Spania i tre år, men nå bor vi i Norge.', 'Wir wohnten drei Jahre in Spanien, aber jetzt wohnen wir in Norwegen.', ['bodde', 'har bodd', 'bor'], 'bodde', 'B1-pret-perf')
L.cw('Har du ___ gang spist reinsdyr?', 'Hast du jemals Rentier gegessen?', ['noen', 'en', 'ingen'], 'noen', 'B1-pret-perf')
L.fix('Forrige uke har vi vært på hytta.', 'Forrige uke var vi på hytta.', 'form', 'Zeitpunkt genannt → Präteritum.', 'B1-pret-perf')
L.fix('Jeg kjenner henne i ti år.', 'Jeg har kjent henne i ti år.', 'form', 'Dauer bis jetzt → Perfekt.', 'B1-pret-perf')
L.fix('Har du sett nyhetene i går kveld?', 'Så du nyhetene i går kveld?', 'form', '«i går kveld» → Präteritum.', 'B1-pret-perf')
L.pick('Welcher Satz bedeutet, dass die Person immer noch in Oslo wohnt?', ['Hun har bodd i Oslo i seks år.', 'Hun bodde i Oslo i seks år.', 'Hun bodde i Oslo for seks år siden.'], 'Hun har bodd i Oslo i seks år.', prompt='Bedeutung', rule='B1-pret-perf')
L.tense('Jeg spiser frokost.', 'Präteritum (i morges)', ['I morges spiste jeg frokost.', 'Jeg spiste frokost i morges.'], 'B1-pret-perf')
L.tense('Vi ser filmen.', 'Perfekt (allerede)', ['Vi har allerede sett filmen.', 'Vi har sett filmen allerede.'], 'B1-pret-perf')
L.tno('Ich habe in letzter Zeit viel gearbeitet.', ['Jeg har jobbet mye i det siste.', 'Jeg har arbeidet mye i det siste.'], 'B1-pret-perf')
L.tno('Gestern habe ich mein Handy verloren.', ['I går mistet jeg mobilen min.', 'Jeg mistet mobilen min i går.', 'I går mistet jeg telefonen min.'], 'B1-pret-perf')
L.tno('Ich habe schon bezahlt.', ['Jeg har allerede betalt.', 'Jeg har betalt allerede.'], 'B1-pret-perf')
L.tde('Han flyttet til Norge for åtte år siden og har bodd her siden.', ['Er zog vor acht Jahren nach Norwegen und wohnt seitdem hier.', 'Er ist vor acht Jahren nach Norwegen gezogen und wohnt seitdem hier.'], 'B1-pret-perf')
L.word_in('Erlebnis', 'opplevelse', None, 'B1-pret-perf')
L.word_in('bisher', 'hittil', None, 'B1-pret-perf')
L.listen('Wann hat die Person die Prüfung gemacht?', 'Jeg kom hit i 2014, rett etter at jeg hadde tatt eksamen i Warszawa.', ['Kurz bevor sie 2014 nach Norwegen kam', '2020', 'Nach elf Jahren in Norwegen'], 'Kurz bevor sie 2014 nach Norwegen kam')
L.listen('Was sagt die Person über den Winter heute?', 'Men jeg har lært å like vinteren.', ['Sie hat gelernt, ihn zu mögen.', 'Sie hasst ihn immer noch.', 'Sie fährt im Winter weg.'], 'Sie hat gelernt, ihn zu mögen.')
L.dict('Har du noen gang tenkt på å flytte tilbake?', 'Hast du jemals daran gedacht zurückzuziehen?')
L.dict('Jeg har sovet dårlig i det siste.', 'Ich habe in letzter Zeit schlecht geschlafen.')
L.essay('Schreibe einen kurzen Text: «Mitt liv med norsk». Wann und warum hast du angefangen, was hast du bisher erlebt und gelernt, was hast du noch nie gemacht? Mische bewusst Präteritum und Perfekt.',
        ['jeg begynte', 'for … siden', 'hittil har jeg', 'jeg har aldri', 'i det siste'],
        'Jeg begynte å lære norsk for to år siden, da jeg fikk jobb i et norsk firma. Det første kurset tok jeg på nettet. Hittil har jeg lest tre romaner på norsk, og i det siste har jeg begynt å se norske serier uten tekst. Jeg har aldri vært i Nord-Norge, men jeg har planlagt en tur til Lofoten. I fjor besøkte jeg Bergen, og der snakket jeg bare norsk i en hel uke.',
        ['Präteritum mit Zeitpunkt.', 'Perfekt für Erfahrungen und Dauer.'], minWords=70)
L.speak('Jeg har bodd her i fem år, men jeg flyttet til Oslo i fjor.', 'Ich wohne seit fünf Jahren hier, aber ich bin letztes Jahr nach Oslo gezogen.')
L.save()

# ---------------- L02 Verlaufsform ----------------
L = Lesson('B1-M01-L02', 'Holder på å … – gerade dabei sein',
           ['Laufende Handlungen ausdrücken (holde på å, sitte/stå/ligge og …)', 'Beginn und Ende einer Handlung beschreiben', 'Die Konstruktion in allen Zeitformen benutzen'], 'B1-M01-L01')
L.rule('B1-progressiv', 'Verlaufsform: holder på å, sitter og …',
       ['Norwegisch hat keine eigene Verlaufsform wie Englisch (-ing). Man benutzt Umschreibungen.',
        'holde på å + Infinitiv / holde på med + Substantiv: Jeg holder på å lage mat. Hun holder på med en rapport.',
        'Körperhaltung + og + gleiche Zeitform: Han sitter og leser. Vi sto og ventet. Hun ligger og sover. Auch: gå og + Verb (über längere Zeit): Jeg går og tenker på det.',
        'være i ferd med å (im Begriff sein): Toget er i ferd med å gå. – drive og + Verb (umgangssprachlich): Vi driver og pusser opp.',
        'Achtung: Bei «sitte og» etc. stehen BEIDE Verben in derselben Zeitform: Han satt og leste (nicht: satt og lese).'],
       formula='holde på å + Inf.  |  sitte/stå/ligge/gå + og + Verb (gleiche Zeit)',
       table=(['Präsens', 'Präteritum'], [['Jeg holder på å skrive.', 'Jeg holdt på å skrive.'], ['Hun sitter og leser.', 'Hun satt og leste.'], ['De står og venter.', 'De sto og ventet.'], ['Han ligger og sover.', 'Han lå og sov.']]),
       ex=[('Ikke forstyrr meg, jeg holder på å jobbe.', 'Stör mich nicht, ich arbeite gerade.'), ('Da telefonen ringte, satt vi og spiste.', 'Als das Telefon klingelte, saßen wir beim Essen.'), ('Hun holdt på å falle.', 'Sie wäre fast gefallen.')],
       mistakes=[('Han satt og lese.', 'Han satt og leste.', 'Beide Verben in derselben Zeitform.'), ('Jeg holder på lage mat.', 'Jeg holder på å lage mat.', 'holde på å + Infinitiv.'), ('Jeg er lesende.', 'Jeg sitter og leser. / Jeg holder på å lese.', 'Keine Partizip-Verlaufsform.')])
L.verb('holde på', 'gerade dabei sein; beinahe', 'holder på', 'holdt på', 'har holdt på', 'Hva holder du på med?', 'Was machst du gerade?')
L.verb('sitte', 'sitzen', 'sitter', 'satt', 'har sittet', 'Vi satt og pratet hele kvelden.', 'Wir saßen den ganzen Abend und plauderten.')
L.verb('stå', 'stehen', 'står', 'sto', 'har stått', 'Hun sto og ventet på bussen.', 'Sie stand da und wartete auf den Bus.')
L.verb('ligge', 'liegen', 'ligger', 'lå', 'har ligget', 'Han lå og så på TV.', 'Er lag da und sah fern.')
L.verb('pusse opp', 'renovieren', 'pusser opp', 'pusset opp', 'har pusset opp', 'Vi driver og pusser opp badet.', 'Wir renovieren gerade das Bad.')
L.phrase('være i ferd med å', 'im Begriff sein zu', 'Butikken er i ferd med å stenge.', 'Das Geschäft schließt gleich.')
L.verb('slutte', 'aufhören', 'slutter', 'sluttet', 'har sluttet', 'Han har sluttet å røyke.', 'Er hat aufgehört zu rauchen.')
L.verb('fortsette', 'fortsetzen, weitermachen', 'fortsetter', 'fortsatte', 'har fortsatt', 'Vi fortsetter i morgen.', 'Wir machen morgen weiter.')
L.word('fremdeles', 'immer noch', 'adverb', 'Hun sover fremdeles.', 'Sie schläft immer noch.')
L.examples([('Hva holder du på med? – Jeg holder på å skrive en søknad.', 'Was machst du gerade? – Ich schreibe gerade eine Bewerbung.'), ('Barna lå og leste da vi kom hjem.', 'Die Kinder lagen und lasen, als wir nach Hause kamen.'),
            ('Jeg har gått og tenkt på det du sa.', 'Ich habe die ganze Zeit über das nachgedacht, was du gesagt hast.'), ('Isen er i ferd med å smelte.', 'Das Eis ist dabei zu schmelzen.'), ('Han holdt på å miste toget.', 'Er hätte beinahe den Zug verpasst.')])
L.dialog('På telefonen', 'Mari ruft ihren Mitbewohner an.', ('Mari', 'Even'), [
    ('A', 'Hei, hva holder du på med?', 'Hallo, was machst du gerade?'),
    ('B', 'Jeg sitter og ser på fotball. Hvorfor det?', 'Ich sitze hier und schaue Fußball. Warum?'),
    ('A', 'Jeg står og venter på bussen, og den er i ferd med å bli forsinket. Kan du ta ut kyllingen av fryseren?', 'Ich stehe hier und warte auf den Bus, und der wird sich gleich verspäten. Kannst du das Hähnchen aus dem Gefrierschrank nehmen?'),
    ('B', 'Klart. Forresten, jeg holdt på å glemme: Moren din ringte.', 'Klar. Übrigens, fast hätte ich es vergessen: Deine Mutter hat angerufen.'),
    ('A', 'Hva ville hun?', 'Was wollte sie?'),
    ('B', 'Hun holder på å planlegge bursdagen til faren din.', 'Sie plant gerade den Geburtstag deines Vaters.')])
L.cw('Jeg holder på ___ skrive en rapport.', 'Ich schreibe gerade an einem Bericht.', ['å', 'og', 'med'], 'å', 'B1-progressiv')
L.cw('Hun holder på ___ oppgaven.', 'Sie arbeitet gerade an der Aufgabe.', ['med', 'å', 'og'], 'med', 'B1-progressiv')
L.cw('Han satt og ___ avisen.', 'Er saß da und las die Zeitung.', ['leste', 'leser', 'lese'], 'leste', 'B1-progressiv')
L.cw('Vi ___ og ventet i en time.', 'Wir standen eine Stunde da und warteten.', ['sto', 'står', 'stod og'], 'sto', 'B1-progressiv')
L.cw('Butikken er i ferd ___ å stenge.', 'Das Geschäft schließt gleich.', ['med', 'på', 'til'], 'med', 'B1-progressiv')
L.cw('Han har sluttet ___ røyke.', 'Er hat aufgehört zu rauchen.', ['å', 'og', 'med'], 'å', 'B1-progressiv')
L.cw('Barna ___ og sov da vi kom.', 'Die Kinder lagen und schliefen, als wir kamen.', ['lå', 'ligger', 'la'], 'lå', 'B1-progressiv')
L.fix('Hun satt og skrive en e-post.', 'Hun satt og skrev en e-post.', 'form', 'Gleiche Zeitform: satt og skrev.', 'B1-progressiv')
L.fix('Jeg holder på lese en bok.', 'Jeg holder på å lese en bok.', 'missing', 'holde på + å + Infinitiv.', 'B1-progressiv')
L.mq('Jeg leser nå. (sitte)', ['Jeg sitter og leser.'], 'Benutze «sitte og».', 'Verlaufsform', 'B1-progressiv')
L.mq('Hun skrev en rapport (gerade, in dem Moment).', ['Hun holdt på å skrive en rapport.', 'Hun holdt på med en rapport.'], 'Benutze «holde på».', 'Verlaufsform', 'B1-progressiv')
L.pick('Was bedeutet «Han holdt på å falle»?', ['Er wäre fast gefallen.', 'Er fiel immer wieder.', 'Er hörte auf zu fallen.'], 'Er wäre fast gefallen.', prompt='Bedeutung', rule='B1-progressiv')
L.tno('Wir renovieren gerade die Küche.', ['Vi holder på å pusse opp kjøkkenet.', 'Vi driver og pusser opp kjøkkenet.', 'Vi pusser opp kjøkkenet.'], 'B1-progressiv')
L.tno('Sie stand da und wartete auf den Bus.', ['Hun sto og ventet på bussen.', 'Hun stod og ventet på bussen.'], 'B1-progressiv')
L.tno('Fast hätte ich es vergessen.', ['Jeg holdt på å glemme det.'], 'B1-progressiv')
L.tde('Jeg har gått og tenkt på det du sa.', ['Ich habe die ganze Zeit über das nachgedacht, was du gesagt hast.', 'Ich habe die ganze Zeit darüber nachgedacht, was du gesagt hast.'], 'B1-progressiv')
L.vconj('ligge – Präteritum', 'unregelmäßig', ['lå'], 'B1-progressiv')
L.vconj('sitte – Präteritum', 'unregelmäßig', ['satt'], 'B1-progressiv')
L.listen('Was macht Even gerade?', 'Jeg sitter og ser på fotball.', ['Er schaut Fußball.', 'Er kocht.', 'Er wartet auf den Bus.'], 'Er schaut Fußball.')
L.listen('Was hätte Even fast vergessen?', 'Forresten, jeg holdt på å glemme: Moren din ringte.', ['Dass Maris Mutter angerufen hat', 'Das Hähnchen', 'Den Geburtstag'], 'Dass Maris Mutter angerufen hat')
L.dict('Da telefonen ringte, satt vi og spiste.', 'Als das Telefon klingelte, saßen wir beim Essen.')
L.dict('Isen er i ferd med å smelte.', 'Das Eis ist dabei zu schmelzen.')
L.describe('Stell dir vor, du schaust abends aus dem Fenster auf einen Platz. Beschreibe, was die Leute gerade tun (mindestens sechs Sätze mit Verlaufsformen).',
           ['sitter og', 'står og', 'holder på å', 'går og', 'er i ferd med å'],
           'På benken sitter en gammel mann og mater duene. To jenter står og prater ved fontenen. En mor holder på å trøste et barn som gråter. En syklist er i ferd med å låse sykkelen sin. Ved kafeen sitter et par og drikker vin. En hundeeier går og leter etter hunden sin.',
           ['Verlaufsformen korrekt.', 'Gleiche Zeitform bei «og»-Verben.'])
L.speak('Jeg kan ikke snakke nå, jeg holder på å lage middag.', 'Ich kann jetzt nicht sprechen, ich koche gerade Abendessen.')
L.save()

# ---------------- L03 Erzählen in der Vergangenheit ----------------
L = Lesson('B1-M01-L03', 'Å fortelle en historie',
           ['Eine zusammenhängende Geschichte in der Vergangenheit erzählen', 'Hintergrund und Handlung unterscheiden', 'Erzählwörter (plutselig, etterpå, til slutt) benutzen'], 'B1-M01-L02')
L.rule('B1-fortelling', 'Erzählen: Handlung, Hintergrund, Reihenfolge',
       ['Haupterzählzeit ist das Präteritum: Vi dro, vi kom fram, vi spiste.',
        'Hintergrund (was gerade lief): Verlaufsform: Vi satt og spiste da det plutselig banket på døra.',
        'Vorher geschehen: Plusquamperfekt: Vi hadde nettopp lagt oss da telefonen ringte.',
        'Reihenfolge: først, så, deretter (danach), etterpå (hinterher), plutselig (plötzlich), med en gang (sofort), etter en stund (nach einer Weile), til slutt (schließlich), heldigvis (zum Glück), dessverre.',
        'Lebendiges Erzählen: Manchmal Präsens für Spannung (historisches Präsens): Og så – hva skjer? Døra går opp!'],
       ex=[('Vi hadde nettopp sovnet da brannalarmen gikk.', 'Wir waren gerade eingeschlafen, als der Feueralarm losging.'), ('Plutselig hørte vi et smell.', 'Plötzlich hörten wir einen Knall.'), ('Til slutt fant vi veien hjem.', 'Schließlich fanden wir den Weg nach Hause.')],
       mistakes=[('Plutselig vi hørte et smell.', 'Plutselig hørte vi et smell.', 'V2 nach Adverb.'), ('Etter en stund vi fant veien.', 'Etter en stund fant vi veien.', 'V2.'), ('Vi har nettopp sovnet da alarmen gikk.', 'Vi hadde nettopp sovnet da alarmen gikk.', 'Vorvergangenheit → hadde.')])
L.word('plutselig', 'plötzlich', 'adverb', 'Plutselig ble det mørkt.', 'Plötzlich wurde es dunkel.')
L.word('deretter', 'danach, darauf', 'adverb', 'Deretter dro vi hjem.', 'Danach fuhren wir nach Hause.')
L.word('heldigvis', 'zum Glück', 'adverb', 'Heldigvis ble ingen skadet.', 'Zum Glück wurde niemand verletzt.')
L.phrase('etter en stund', 'nach einer Weile', 'Etter en stund kom politiet.', 'Nach einer Weile kam die Polizei.')
L.phrase('med en gang', 'sofort', 'Jeg ringte med en gang.', 'Ich rief sofort an.')
L.noun('smell', 'n', 'Knall', 'smellet', 'smell', 'smellene', 'Vi hørte et høyt smell.', 'Wir hörten einen lauten Knall.')
L.verb('sovne', 'einschlafen', 'sovner', 'sovnet', 'har sovnet', 'Jeg sovnet foran TV-en.', 'Ich bin vor dem Fernseher eingeschlafen.')
L.verb('skje', 'geschehen', 'skjer', 'skjedde', 'har skjedd', 'Hva skjedde egentlig?', 'Was ist eigentlich passiert?')
L.verb('oppdage', 'entdecken, bemerken', 'oppdager', 'oppdaget', 'har oppdaget', 'Da oppdaget jeg at lommeboka var borte.', 'Da bemerkte ich, dass das Portemonnaie weg war.')
L.verb('redde', 'retten', 'redder', 'reddet', 'har reddet', 'Naboen reddet katten.', 'Der Nachbar rettete die Katze.')
L.adj('skadet', 'verletzt', 'skadet', 'skadde', 'Ingen ble skadet.', 'Niemand wurde verletzt.')
L.examples([('Vi var på vei hjem fra hytta da det begynte å snø.', 'Wir waren auf dem Heimweg von der Hütte, als es zu schneien begann.'), ('Først trodde vi at det var en spøk.', 'Zuerst dachten wir, es wäre ein Scherz.'),
            ('Etter en stund oppdaget vi at vi hadde kjørt feil.', 'Nach einer Weile merkten wir, dass wir falsch gefahren waren.'), ('Heldigvis hadde vi tatt med ekstra mat.', 'Zum Glück hatten wir extra Essen mitgenommen.'), ('Til slutt kom vi fram klokka tre om natta.', 'Schließlich kamen wir um drei Uhr nachts an.')])
L.reading('En natt på fjellet', [('I fjor høst gikk Jonas og Lise på tur i Jotunheimen.', 'Letzten Herbst wanderten Jonas und Lise in Jotunheimen.'),
                                ('De hadde planlagt å gå til en hytte, men de startet for sent.', 'Sie hatten geplant, zu einer Hütte zu gehen, aber sie starteten zu spät.'),
                                ('Mens de gikk over en stor slette, kom tåka plutselig.', 'Während sie über eine große Ebene gingen, kam plötzlich der Nebel.'),
                                ('Etter en stund oppdaget de at de hadde mistet stien.', 'Nach einer Weile merkten sie, dass sie den Weg verloren hatten.'),
                                ('Heldigvis hadde Lise tatt med telt og sovepose, så de slo opp teltet og ventet.', 'Zum Glück hatte Lise Zelt und Schlafsack mitgenommen, also bauten sie das Zelt auf und warteten.'),
                                ('Neste morgen var tåka borte, og etter to timer kom de fram til hytta. Der satt de andre og spiste frokost.', 'Am nächsten Morgen war der Nebel weg, und nach zwei Stunden erreichten sie die Hütte. Dort saßen die anderen beim Frühstück.')],
          [('Was war das Problem am Anfang?', ['Sie starteten zu spät.', 'Sie hatten kein Essen.', 'Lise war krank.'], 'Sie starteten zu spät.'),
           ('Was passierte im Nebel?', ['Sie verloren den Weg.', 'Sie fanden die Hütte.', 'Sie trafen andere Wanderer.'], 'Sie verloren den Weg.'),
           ('Warum war die Nacht kein Problem?', ['Lise hatte Zelt und Schlafsack dabei.', 'Sie fanden eine andere Hütte.', 'Ein Hubschrauber holte sie.'], 'Lise hatte Zelt und Schlafsack dabei.')])
L.cw('Vi hadde nettopp ___ da telefonen ringte.', 'Wir waren gerade eingeschlafen, als das Telefon klingelte.', ['sovnet', 'sovner', 'sovne'], 'sovnet', 'B1-fortelling')
L.cw('Plutselig ___ vi et høyt smell.', 'Plötzlich hörten wir einen lauten Knall.', ['hørte', 'vi hørte', 'har hørt'], 'hørte', 'B1-fortelling')
L.cw('___ ble ingen skadet.', 'Zum Glück wurde niemand verletzt.', ['Heldigvis', 'Dessverre', 'Plutselig'], 'Heldigvis', 'B1-fortelling')
L.cw('Til ___ fant vi veien.', 'Schließlich fanden wir den Weg.', ['slutt', 'sist', 'slutten'], 'slutt', 'B1-fortelling')
L.cw('Hva ___ egentlig i går?', 'Was ist gestern eigentlich passiert?', ['skjedde', 'har skjedd', 'skjer'], 'skjedde', 'B1-fortelling')
L.cw('Mens de ___ over sletta, kom tåka.', 'Während sie über die Ebene gingen, kam der Nebel.', ['gikk', 'går', 'hadde gått'], 'gikk', 'B1-fortelling')
L.fix('Etter en stund vi kom fram.', 'Etter en stund kom vi fram.', 'order', 'V2: Verb nach der Zeitangabe.', 'B1-fortelling')
L.fix('Vi har spist da gjestene kom.', 'Vi hadde spist da gjestene kom.', 'form', 'Vorvergangenheit: hadde + Partizip.', 'B1-fortelling')
L.build('Zum Glück hatten wir eine Karte mitgenommen.', 'Heldigvis hadde vi tatt med et kart .', ['har', 'vi hadde'], 'B1-fortelling')
L.tno('Plötzlich wurde es dunkel.', ['Plutselig ble det mørkt.'], 'B1-fortelling')
L.tno('Nach einer Weile kam die Polizei.', ['Etter en stund kom politiet.'], 'B1-fortelling')
L.tno('Da bemerkte ich, dass mein Portemonnaie weg war.', ['Da oppdaget jeg at lommeboka mi var borte.', 'Da oppdaget jeg at lommeboka var borte.', 'Da oppdaget jeg at lommeboken min var borte.'], 'B1-fortelling')
L.tde('Først trodde vi at det var en spøk.', ['Zuerst dachten wir, es wäre ein Scherz.', 'Zuerst dachten wir, dass es ein Scherz war.'], 'B1-fortelling')
L.word_in('plötzlich', 'plutselig', None, 'B1-fortelling')
L.word_in('zum Glück', 'heldigvis', None, 'B1-fortelling')
L.word_in('entdecken, bemerken', 'oppdage', None, 'B1-fortelling')
L.listen('Was war am nächsten Morgen?', 'Neste morgen var tåka borte.', ['Der Nebel war weg.', 'Es schneite.', 'Sie hatten kein Essen mehr.'], 'Der Nebel war weg.')
L.listen('Was machten die anderen in der Hütte?', 'Der satt de andre og spiste frokost.', ['Sie frühstückten.', 'Sie schliefen.', 'Sie suchten Jonas und Lise.'], 'Sie frühstückten.')
L.dict('Vi var på vei hjem da det begynte å snø.', 'Wir waren auf dem Heimweg, als es zu schneien begann.')
L.dict('Heldigvis hadde vi tatt med ekstra mat.', 'Zum Glück hatten wir extra Essen mitgenommen.')
L.retell('Erzähle die Geschichte «En natt på fjellet» mit eigenen Worten nach (80–120 Wörter). Verwende Erzählwörter und Plusquamperfekt.',
         ['i fjor høst', 'de hadde planlagt', 'plutselig', 'etter en stund', 'heldigvis', 'til slutt'],
         'I fjor høst dro Jonas og Lise på tur i Jotunheimen. De hadde planlagt å gå til en hytte, men de startet altfor sent. Mens de gikk over en stor slette, kom det plutselig tett tåke. Etter en stund skjønte de at de hadde gått seg bort. Heldigvis hadde Lise pakket telt og sovepose, så de overnattet ute. Neste morgen var tåka borte. Til slutt kom de fram til hytta, der vennene deres satt og spiste frokost.',
         ['Präteritum als Erzählzeit.', 'Plusquamperfekt für Vorvergangenheit.', 'Erzählwörter mit V2.'])
L.speak('Vi hadde nettopp sovnet da det plutselig banket på døra.', 'Wir waren gerade eingeschlafen, als es plötzlich an der Tür klopfte.')
L.save()
