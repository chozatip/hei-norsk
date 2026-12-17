import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 sich entscheiden ----------------
L = Lesson('B1-M17-L01', 'Jeg har bestemt meg: sich entscheiden',
           ['Über Entscheidungen sprechen (bestemme seg, velge, ombestemme seg)', 'Reflexive Verben in allen Zeiten richtig benutzen', 'Unsicherheit und Zögern ausdrücken'], 'B1-M16-L03')
L.rule('B1-bestemme-seg', 'Entscheiden: reflexive Verben',
       ['bestemme seg for å + Infinitiv / for + Substantiv: Jeg har bestemt meg for å flytte. Hun bestemte seg for den røde jakken.',
        'ombestemme seg = es sich anders überlegen: Han har ombestemt seg.',
        'velge (wählen): velger – valgte – har valgt. Valget falt på … (Die Wahl fiel auf …)',
        'Reflexivpronomen: meg, deg, seg, oss, dere, seg. In Nebensatz/Inversion steht seg direkt nach dem Verb oder Subjekt: I går bestemte hun seg … / … at hun ikke har bestemt seg.',
        'Zögern: Jeg er i tvil. (Ich bin unsicher.) – Jeg vet ikke helt. – Jeg vurderer å … (Ich erwäge zu …) – Jeg har ikke bestemt meg ennå.'],
       table=(['Person', 'Präsens', 'Perfekt'], [['jeg', 'bestemmer meg', 'har bestemt meg'], ['du', 'bestemmer deg', 'har bestemt deg'], ['hun/han', 'bestemmer seg', 'har bestemt seg'], ['vi', 'bestemmer oss', 'har bestemt oss'], ['de', 'bestemmer seg', 'har bestemt seg']]),
       ex=[('Vi har bestemt oss for å kjøpe hus.', 'Wir haben uns entschieden, ein Haus zu kaufen.'), ('Hun ombestemte seg i siste liten.', 'Sie hat es sich in letzter Minute anders überlegt.'), ('Jeg er i tvil om jeg skal ta jobben.', 'Ich bin unsicher, ob ich die Stelle annehmen soll.')],
       mistakes=[('Jeg har bestemt for å flytte.', 'Jeg har bestemt meg for å flytte.', 'Reflexivpronomen nicht vergessen.'), ('Vi bestemte seg.', 'Vi bestemte oss.', 'Pronomen passend zum Subjekt.'), ('Jeg har valgte.', 'Jeg har valgt.', 'Perfekt: valgt.')])
L.verb('bestemme seg', 'sich entscheiden', 'bestemmer seg', 'bestemte seg', 'har bestemt seg', 'Har du bestemt deg?', 'Hast du dich entschieden?')
L.verb('ombestemme seg', 'es sich anders überlegen', 'ombestemmer seg', 'ombestemte seg', 'har ombestemt seg', 'Jeg har ombestemt meg.', 'Ich habe es mir anders überlegt.')
L.verb('velge', 'wählen', 'velger', 'valgte', 'har valgt', 'Hvilken farge valgte du?', 'Welche Farbe hast du gewählt?')
L.verb('vurdere', 'erwägen, beurteilen', 'vurderer', 'vurderte', 'har vurdert', 'Jeg vurderer å studere videre.', 'Ich erwäge weiterzustudieren.')
L.noun('valg', 'n', 'Wahl, Entscheidung', 'valget', 'valg', 'valgene', 'Det var et vanskelig valg.', 'Das war eine schwierige Entscheidung.')
L.noun('beslutning', 'm', 'Entscheidung, Beschluss', 'beslutningen', 'beslutninger', 'beslutningene', 'Det var en klok beslutning.', 'Das war eine kluge Entscheidung.')
L.noun('tvil', 'm', 'Zweifel', 'tvilen', 'tviler', 'tvilene', 'Jeg er i tvil.', 'Ich bin unsicher.')
L.noun('alternativ', 'n', 'Alternative', 'alternativet', 'alternativer', 'alternativene', 'Vi har to alternativer.', 'Wir haben zwei Alternativen.')
L.phrase('i siste liten', 'in letzter Minute', 'Han kom i siste liten.', 'Er kam in letzter Minute.')
L.phrase('valget falt på', 'die Wahl fiel auf', 'Valget falt på den billigste bilen.', 'Die Wahl fiel auf das billigste Auto.')
L.examples([('Etter lang tid bestemte de seg for å flytte til Bergen.', 'Nach langer Zeit beschlossen sie, nach Bergen zu ziehen.'), ('Har dere bestemt dere ennå?', 'Habt ihr euch schon entschieden?'),
            ('Det var ikke en lett beslutning.', 'Es war keine leichte Entscheidung.'), ('Vi vurderte flere alternativer, men valget falt på toget.', 'Wir erwogen mehrere Alternativen, aber die Wahl fiel auf den Zug.'), ('Jeg tror ikke at hun har bestemt seg.', 'Ich glaube nicht, dass sie sich entschieden hat.')])
L.dialog('Ny jobb?', 'Zwei Freundinnen sprechen über ein Jobangebot.', ('Ingrid', 'Fatima'), [
    ('A', 'Har du bestemt deg? Tar du jobben i Tromsø?', 'Hast du dich entschieden? Nimmst du die Stelle in Tromsø?'),
    ('B', 'Jeg er fortsatt i tvil. Lønna er bedre, men jeg kjenner ingen der.', 'Ich bin immer noch unsicher. Das Gehalt ist besser, aber ich kenne dort niemanden.'),
    ('A', 'Hvilke andre alternativer har du?', 'Welche anderen Alternativen hast du?'),
    ('B', 'Jeg kan bli her og vurdere å ta en master i stedet.', 'Ich kann hierbleiben und erwägen, stattdessen einen Master zu machen.'),
    ('A', 'Det er et stort valg. Når må du svare?', 'Das ist eine große Entscheidung. Wann musst du antworten?'),
    ('B', 'På fredag. Jeg håper jeg ikke ombestemmer meg i siste liten!', 'Am Freitag. Ich hoffe, ich überlege es mir nicht in letzter Minute anders!')])
L.cw('Vi har bestemt ___ for å flytte.', 'Wir haben uns entschieden umzuziehen.', ['oss', 'seg', 'meg'], 'oss', 'B1-bestemme-seg')
L.cw('Har du bestemt ___?', 'Hast du dich entschieden?', ['deg', 'seg', 'du'], 'deg', 'B1-bestemme-seg')
L.cw('De bestemte ___ for den dyreste.', 'Sie entschieden sich für den teuersten.', ['seg', 'dem', 'oss'], 'seg', 'B1-bestemme-seg')
L.cw('Hun ___ seg i siste liten.', 'Sie hat es sich in letzter Minute anders überlegt.', ['ombestemte', 'bestemte', 'valgte'], 'ombestemte', 'B1-bestemme-seg')
L.cw('Hvilken jakke har du ___?', 'Welche Jacke hast du gewählt?', ['valgt', 'valgte', 'velget'], 'valgt', 'B1-bestemme-seg')
L.cw('Jeg er i ___ om jeg skal reise.', 'Ich bin unsicher, ob ich reisen soll.', ['tvil', 'valg', 'beslutning'], 'tvil', 'B1-bestemme-seg')
L.vconj('velge – Präteritum', 'unregelmäßig', ['valgte'], 'B1-bestemme-seg')
L.vconj('velge – Perfekt', 'unregelmäßig', ['har valgt'], 'B1-bestemme-seg')
L.tense('Jeg bestemmer meg i morgen.', 'Perfekt (har …), ohne «i morgen»', ['Jeg har bestemt meg.'], 'B1-bestemme-seg')
L.fix('Jeg har bestemt for å slutte.', 'Jeg har bestemt meg for å slutte.', 'missing', 'Reflexivpronomen fehlt.', 'B1-bestemme-seg')
L.fix('Vi bestemte seg for toget.', 'Vi bestemte oss for toget.', 'form', 'vi → oss.', 'B1-bestemme-seg')
L.fix('I går hun bestemte seg.', 'I går bestemte hun seg.', 'order', 'V2: Verb an zweiter Stelle.', 'B1-bestemme-seg')
L.build('Gestern entschied sie sich.', 'I går bestemte hun seg .', ['seg hun'], 'B1-bestemme-seg')
L.build('… dass er sich nicht entschieden hat.', 'at han ikke har bestemt seg', ['har ikke'], 'B1-bestemme-seg')
L.tno('Ich habe es mir anders überlegt.', ['Jeg har ombestemt meg.'], 'B1-bestemme-seg')
L.tno('Habt ihr euch entschieden?', ['Har dere bestemt dere?'], 'B1-bestemme-seg')
L.tno('Das war eine schwierige Entscheidung.', ['Det var et vanskelig valg.', 'Det var en vanskelig beslutning.'], 'B1-bestemme-seg')
L.tde('Valget falt på den billigste bilen.', ['Die Wahl fiel auf das billigste Auto.', 'Die Wahl fiel auf den billigsten Wagen.'], 'B1-bestemme-seg')
L.word_in('Alternative', 'alternativ', None, 'B1-bestemme-seg')
L.word_in('erwägen', 'vurdere', None, 'B1-bestemme-seg')
L.listen('Warum ist Fatima unsicher?', 'Lønna er bedre, men jeg kjenner ingen der.', ['Sie kennt dort niemanden.', 'Das Gehalt ist schlecht.', 'Es ist zu kalt.'], 'Sie kennt dort niemanden.')
L.listen('Bis wann muss sie antworten?', 'På fredag.', ['Bis Freitag', 'Bis Montag', 'Morgen'], 'Bis Freitag')
L.dict('Vi har bestemt oss for å kjøpe hus.', 'Wir haben uns entschieden, ein Haus zu kaufen.')
L.dict('Hun ombestemte seg i siste liten.', 'Sie hat es sich in letzter Minute anders überlegt.')
L.open('Erzähle von einer wichtigen Entscheidung in deinem Leben (6–8 Sätze): Welche Alternativen gab es? Warst du unsicher? Wofür hast du dich entschieden? Würdest du heute anders wählen?',
       ['bestemme seg', 'i tvil', 'alternativ', 'valg', 'vurdere'],
       'For tre år siden måtte jeg ta et stort valg. Jeg hadde to alternativer: å bli i München eller å flytte til Norge med kjæresten min. Jeg var lenge i tvil, fordi jeg hadde en god jobb og mange venner. Jeg vurderte også å pendle, men det var for dyrt. Til slutt bestemte jeg meg for å flytte. I begynnelsen var det vanskelig, men nå er jeg glad for at jeg valgte som jeg gjorde. Jeg tror ikke at jeg ville ombestemt meg i dag.',
       ['Reflexivpronomen korrekt.', 'Zeiten passend.'])
L.speak('Jeg var lenge i tvil, men nå har jeg bestemt meg.', 'Ich war lange unsicher, aber jetzt habe ich mich entschieden.')
L.save()

# ---------------- L02 begründen: for, nemlig, ettersom ----------------
L = Lesson('B1-M17-L02', 'Jeg valgte toget, for …: begründen',
           ['Gründe mit for (denn), nemlig und ettersom angeben', 'Die Wortstellung nach for und fordi unterscheiden', 'Eine Entscheidung schriftlich begründen'], 'B1-M17-L01')
L.rule('B1-for-nemlig', 'for, nemlig, ettersom',
       ['for = denn (Hauptsatz-Konjunktion, Wortstellung wie im Hauptsatz): Jeg tok toget, for bilen var på verksted. – Nach for steht ikke NACH dem Verb: … for jeg har ikke tid.',
        'fordi / ettersom / siden = weil / da (Nebensatz): … fordi jeg ikke har tid. ikke steht VOR dem Verb.',
        'nemlig = nämlich (Adverb im Hauptsatz, nach dem Verb): Jeg kan ikke komme. Jeg er nemlig syk.',
        'ettersom = da, weil (eher schriftlich): Ettersom det var stengt, gikk vi hjem.',
        'Begründung nachfragen: Hvorfor det? – Hva er grunnen til at …? – Grunnen er (den) at …'],
       table=(['Wort', 'Satzart', 'Beispiel mit ikke'], [['for', 'Hauptsatz', '…, for jeg har ikke tid.'], ['fordi', 'Nebensatz', '…, fordi jeg ikke har tid.'], ['ettersom', 'Nebensatz', 'Ettersom jeg ikke har tid, …'], ['nemlig', 'Adverb', 'Jeg har nemlig ikke tid.']]),
       ex=[('Vi blir hjemme, for det regner.', 'Wir bleiben zu Hause, denn es regnet.'), ('Hun er sliten. Hun har nemlig jobbet hele natta.', 'Sie ist müde. Sie hat nämlich die ganze Nacht gearbeitet.'), ('Ettersom bussen ikke kom, tok vi taxi.', 'Da der Bus nicht kam, nahmen wir ein Taxi.')],
       mistakes=[('…, for jeg ikke har tid.', '…, for jeg har ikke tid.', 'for = Hauptsatzstellung.'), ('…, fordi jeg har ikke tid.', '…, fordi jeg ikke har tid.', 'fordi = Nebensatz.'), ('Nemlig jeg er syk.', 'Jeg er nemlig syk.', 'nemlig steht nach dem Verb.')])
L.word('for', 'denn', 'konj', 'Jeg går hjem, for jeg er trøtt.', 'Ich gehe nach Hause, denn ich bin müde.')
L.word('nemlig', 'nämlich', 'adv', 'Jeg kan ikke komme. Jeg er nemlig bortreist.', 'Ich kann nicht kommen. Ich bin nämlich verreist.')
L.word('ettersom', 'da, weil', 'konj', 'Ettersom det var sent, tok vi taxi.', 'Da es spät war, nahmen wir ein Taxi.')
L.noun('grunn', 'm', 'Grund', 'grunnen', 'grunner', 'grunnene', 'Hva er grunnen til at du slutter?', 'Was ist der Grund, warum du aufhörst?')
L.noun('verksted', 'n', 'Werkstatt', 'verkstedet', 'verksteder', 'verkstedene', 'Bilen står på verkstedet.', 'Das Auto steht in der Werkstatt.')
L.noun('miljø', 'n', 'Umwelt; Milieu', 'miljøet', 'miljøer', 'miljøene', 'Toget er bedre for miljøet.', 'Der Zug ist besser für die Umwelt.')
L.adj('bortreist', 'verreist', 'bortreist', 'bortreiste', 'Vi er bortreist hele uka.', 'Wir sind die ganze Woche verreist.')
L.adj('klok', 'klug, weise', 'klokt', 'kloke', 'Det var et klokt valg.', 'Das war eine kluge Wahl.')
L.adj('fornuftig', 'vernünftig', 'fornuftig', 'fornuftige', 'Det høres fornuftig ut.', 'Das klingt vernünftig.')
L.examples([('Jeg tar toget, for det er bedre for miljøet.', 'Ich nehme den Zug, denn er ist besser für die Umwelt.'), ('Grunnen er at jeg ikke liker å fly.', 'Der Grund ist, dass ich nicht gern fliege.'),
            ('Vi kjøpte el-bil. Det er nemlig mye billigere i Norge.', 'Wir haben ein E-Auto gekauft. Das ist in Norwegen nämlich viel billiger.'), ('Ettersom han ikke svarte, ringte jeg igjen.', 'Da er nicht antwortete, rief ich noch einmal an.'), ('Det høres fornuftig ut.', 'Das klingt vernünftig.')])
L.reading('Hvorfor kjøper nordmenn el-bil?', [('Norge er landet med flest elbiler per innbygger i verden.', 'Norwegen ist das Land mit den meisten E-Autos pro Einwohner der Welt.'),
                                            ('Mange velger elbil, for det er billigere enn en bensinbil.', 'Viele wählen ein E-Auto, denn es ist billiger als ein Benziner.'),
                                            ('Elbiler har nemlig ikke den samme høye avgiften som andre biler.', 'E-Autos haben nämlich nicht dieselbe hohe Abgabe wie andere Autos.'),
                                            ('Ettersom strømmen i Norge stort sett kommer fra vannkraft, er elbiler også bra for miljøet.', 'Da der Strom in Norwegen größtenteils aus Wasserkraft kommt, sind E-Autos auch gut für die Umwelt.'),
                                            ('En annen grunn er at elbiler lenge kunne parkere gratis og kjøre i kollektivfeltet.', 'Ein anderer Grund ist, dass E-Autos lange kostenlos parken und auf der Busspur fahren durften.')],
          [('Warum ist ein E-Auto billiger?', ['Es gibt keine so hohe Abgabe.', 'Strom ist kostenlos.', 'Benzin ist verboten.'], 'Es gibt keine so hohe Abgabe.'),
           ('Woher kommt der Strom?', ['Aus Wasserkraft', 'Aus Kohle', 'Aus Atomkraft'], 'Aus Wasserkraft'),
           ('Welcher Vorteil wird zusätzlich genannt?', ['Busspur und kostenloses Parken', 'Kostenlose Fähren', 'Steuergeschenke'], 'Busspur und kostenloses Parken')])
L.cw('Jeg tar paraply, ___ det regner.', 'Ich nehme einen Schirm, denn es regnet.', ['for', 'nemlig', 'ettersom'], 'for', 'B1-for-nemlig')
L.cw('Jeg kan ikke komme. Jeg er ___ syk.', 'Ich kann nicht kommen. Ich bin nämlich krank.', ['nemlig', 'for', 'fordi'], 'nemlig', 'B1-for-nemlig')
L.cw('___ det var stengt, gikk vi hjem.', 'Da es geschlossen war, gingen wir nach Hause.', ['Ettersom', 'For', 'Nemlig'], 'Ettersom', 'B1-for-nemlig')
L.cw('Hva er ___ til at du slutter?', 'Was ist der Grund, warum du aufhörst?', ['grunnen', 'valget', 'tvilen'], 'grunnen', 'B1-for-nemlig')
L.build('…, denn ich habe keine Zeit.', 'for jeg har ikke tid', ['ikke har'], 'B1-for-nemlig')
L.build('…, weil ich keine Zeit habe.', 'fordi jeg ikke har tid', ['har ikke'], 'B1-for-nemlig')
L.build('Ich bin nämlich verreist.', 'Jeg er nemlig bortreist .', ['Nemlig'], 'B1-for-nemlig')
L.fix('Vi blir hjemme, for vi ikke har bil.', 'Vi blir hjemme, for vi har ikke bil.', 'order', 'for = Hauptsatzstellung: Verb vor ikke.', 'B1-for-nemlig')
L.fix('Vi blir hjemme, fordi vi har ikke bil.', 'Vi blir hjemme, fordi vi ikke har bil.', 'order', 'fordi = Nebensatz: ikke vor dem Verb.', 'B1-for-nemlig')
L.fix('Nemlig jeg har jobbet hele natta.', 'Jeg har nemlig jobbet hele natta.', 'order', 'nemlig nach dem Verb.', 'B1-for-nemlig')
L.fix('Ettersom det var sent, vi tok taxi.', 'Ettersom det var sent, tok vi taxi.', 'order', 'Nach vorangestelltem Nebensatz: Verb zuerst.', 'B1-for-nemlig')
L.tno('Ich gehe nach Hause, denn ich bin müde.', ['Jeg går hjem, for jeg er trøtt.', 'Jeg går hjem, for jeg er sliten.'], 'B1-for-nemlig')
L.tno('Ich bin nämlich krank.', ['Jeg er nemlig syk.'], 'B1-for-nemlig')
L.tno('Das klingt vernünftig.', ['Det høres fornuftig ut.'], 'B1-for-nemlig')
L.tde('Grunnen er at jeg ikke liker å fly.', ['Der Grund ist, dass ich nicht gern fliege.'], 'B1-for-nemlig')
L.word_in('Werkstatt', 'verksted', None, 'B1-for-nemlig')
L.word_in('vernünftig', 'fornuftig', None, 'B1-for-nemlig')
L.word_in('Grund', 'grunn', None, 'B1-for-nemlig')
L.listen('Warum wählen viele ein E-Auto?', 'Mange velger elbil, for det er billigere enn en bensinbil.', ['Es ist billiger.', 'Es ist schneller.', 'Es ist größer.'], 'Es ist billiger.')
L.listen('Woher kommt der Strom?', 'Strømmen i Norge kommer stort sett fra vannkraft.', ['Aus Wasserkraft', 'Aus Wind', 'Aus Gas'], 'Aus Wasserkraft')
L.dict('Jeg tar toget, for det er bedre for miljøet.', 'Ich nehme den Zug, denn er ist besser für die Umwelt.')
L.dict('Ettersom bussen ikke kom, tok vi taxi.', 'Da der Bus nicht kam, nahmen wir ein Taxi.')
L.message('Du hast eine Einladung zur Hochzeit einer Kollegin abgesagt. Schreibe ihr eine kurze Nachricht (50–70 Wörter): Bedanke dich, sage ab und begründe es mit «for», «nemlig» und «ettersom». Schlage etwas anderes vor.',
          ['for', 'nemlig', 'ettersom', 'grunnen er at'],
          'Hei Line! Tusen takk for invitasjonen til bryllupet ditt. Dessverre kan jeg ikke komme, for vi skal i en annen familiefest samme helg. Min søster fyller nemlig femti år. Ettersom festen er i Tyskland, må vi reise allerede på torsdag. Jeg er veldig lei for det! Kan vi ikke ta en middag sammen etter bryllupet? Jeg vil gjerne se bildene. Klem fra Anna',
          ['Begründung mit for/nemlig/ettersom.', 'Wortstellung korrekt.'], minWords=50)
L.speak('Jeg kan ikke komme, for jeg har ikke tid. Jeg skal nemlig flytte.', 'Ich kann nicht kommen, denn ich habe keine Zeit. Ich ziehe nämlich um.')
L.save()

# ---------------- L03 raten und empfehlen ----------------
L = Lesson('B1-M17-L03', 'Hvis jeg var deg …: raten und empfehlen',
           ['Ratschläge geben (Hvis jeg var deg, ville jeg …; Du burde …)', 'Empfehlungen aussprechen (anbefale, lønne seg)', 'Konsequenzen einer Entscheidung abschätzen'], 'B1-M17-L02')
L.rule('B1-rad-anbefaling', 'Raten und empfehlen',
       ['Rat (irreal): Hvis jeg var deg, ville jeg ta jobben. – Jeg ville ha snakket med sjefen. (Ich hätte … / Ich würde …)',
        'Rat (direkt): Du burde/bør … – Du kan jo prøve å … – Hva med å …? – Har du tenkt på å …?',
        'Empfehlen: Jeg anbefaler deg å … / Jeg anbefaler at du … – Jeg kan anbefale (restauranten).',
        'Es lohnt sich: Det lønner seg å bestille tidlig. – Det er verdt det. (Das ist es wert.) – Det er ikke verdt bryet. (Den Aufwand nicht wert.)',
        'Warnen: Pass på at … – Jeg ville ikke ha gjort det. – Du risikerer å …',
        'Achtung: «anbefale at» + Nebensatz: Jeg anbefaler at du ikke kjører i kveld (ikke vor dem Verb).'],
       table=(['Funktion', 'Ausdruck'], [['Irrealer Rat', 'Hvis jeg var deg, ville jeg …'], ['Direkter Rat', 'Du burde …'], ['Vorschlag', 'Hva med å …?'], ['Empfehlung', 'Jeg anbefaler deg å …'], ['Es lohnt sich', 'Det lønner seg å …'], ['Warnung', 'Du risikerer å …']]),
       ex=[('Hvis jeg var deg, ville jeg takket ja.', 'Wenn ich du wäre, würde ich zusagen.'), ('Det lønner seg å kjøpe billetter på nett.', 'Es lohnt sich, Tickets online zu kaufen.'), ('Jeg anbefaler at du tar med regntøy.', 'Ich empfehle, dass du Regenkleidung mitnimmst.')],
       mistakes=[('Hvis jeg er deg, …', 'Hvis jeg var deg, …', 'Irreal: Präteritum var.'), ('Jeg anbefaler deg at ta …', 'Jeg anbefaler deg å ta …', 'anbefale + å + Infinitiv.'), ('Det lønner å bestille.', 'Det lønner seg å bestille.', 'lønne seg ist reflexiv.')])
L.verb('anbefale', 'empfehlen', 'anbefaler', 'anbefalte', 'har anbefalt', 'Kan du anbefale en god restaurant?', 'Kannst du ein gutes Restaurant empfehlen?')
L.verb('lønne seg', 'sich lohnen', 'lønner seg', 'lønte seg', 'har lønt seg', 'Det lønner seg å være tidlig ute.', 'Es lohnt sich, früh dran zu sein.')
L.verb('risikere', 'riskieren', 'risikerer', 'risikerte', 'har risikert', 'Du risikerer å miste flyet.', 'Du riskierst, den Flug zu verpassen.')
L.verb('takke ja', 'zusagen', 'takker ja', 'takket ja', 'har takket ja', 'Hun takket ja til jobben.', 'Sie hat die Stelle angenommen.')
L.verb('takke nei', 'absagen, ablehnen', 'takker nei', 'takket nei', 'har takket nei', 'Jeg måtte takke nei til invitasjonen.', 'Ich musste die Einladung ablehnen.')
L.noun('råd', 'n', 'Rat(schlag)', 'rådet', 'råd', 'rådene', 'Takk for et godt råd!', 'Danke für einen guten Rat!')
L.noun('konsekvens', 'm', 'Konsequenz, Folge', 'konsekvensen', 'konsekvenser', 'konsekvensene', 'Har du tenkt på konsekvensene?', 'Hast du an die Folgen gedacht?')
L.phrase('det er verdt det', 'das ist es wert', 'Det er dyrt, men det er verdt det.', 'Es ist teuer, aber es ist es wert.')
L.phrase('ikke verdt bryet', 'den Aufwand nicht wert', 'Å klage er ikke verdt bryet.', 'Sich zu beschweren ist den Aufwand nicht wert.')
L.phrase('hvis jeg var deg', 'wenn ich du wäre', 'Hvis jeg var deg, ville jeg ringt legen.', 'Wenn ich du wäre, würde ich den Arzt anrufen.')
L.examples([('Hvis jeg var deg, ville jeg ikke kjøpt den bilen.', 'Wenn ich du wäre, würde ich dieses Auto nicht kaufen.'), ('Hva med å spørre naboen?', 'Wie wäre es, den Nachbarn zu fragen?'),
            ('Det lønner seg ikke å reparere den gamle vaskemaskinen.', 'Es lohnt sich nicht, die alte Waschmaschine zu reparieren.'), ('Jeg kan virkelig anbefale den boka.', 'Ich kann das Buch wirklich empfehlen.'), ('Har du tenkt på konsekvensene?', 'Hast du an die Folgen gedacht?')])
L.dialog('Reparere eller kjøpe nytt?', 'Ein Nachbar fragt um Rat.', ('Kjell', 'Nadia'), [
    ('A', 'Vaskemaskinen min er ødelagt igjen. Hva ville du ha gjort?', 'Meine Waschmaschine ist wieder kaputt. Was hättest du gemacht?'),
    ('B', 'Hvor gammel er den?', 'Wie alt ist sie?'),
    ('A', 'Tolv år. Reparasjonen koster 3000 kroner.', 'Zwölf Jahre. Die Reparatur kostet 3000 Kronen.'),
    ('B', 'Da lønner det seg nok ikke. Hvis jeg var deg, ville jeg kjøpt en ny.', 'Dann lohnt es sich wohl nicht. Wenn ich du wäre, würde ich eine neue kaufen.'),
    ('A', 'Kan du anbefale et merke?', 'Kannst du eine Marke empfehlen?'),
    ('B', 'Ikke et bestemt merke, men jeg anbefaler deg å sjekke strømforbruket. Det er verdt det på lang sikt.', 'Keine bestimmte Marke, aber ich empfehle dir, den Stromverbrauch zu prüfen. Das lohnt sich auf lange Sicht.')])
L.cw('Hvis jeg ___ deg, ville jeg tatt jobben.', 'Wenn ich du wäre, würde ich die Stelle nehmen.', ['var', 'er', 'blir'], 'var', 'B1-rad-anbefaling')
L.cw('Det lønner ___ å bestille tidlig.', 'Es lohnt sich, früh zu buchen.', ['seg', 'det', 'deg'], 'seg', 'B1-rad-anbefaling')
L.cw('Jeg anbefaler deg ___ ta toget.', 'Ich empfehle dir, den Zug zu nehmen.', ['å', 'at', 'og'], 'å', 'B1-rad-anbefaling')
L.cw('Hva med ___ spørre naboen?', 'Wie wäre es, den Nachbarn zu fragen?', ['å', 'at', 'til'], 'å', 'B1-rad-anbefaling')
L.cw('Du ___ å miste toget.', 'Du riskierst, den Zug zu verpassen.', ['risikerer', 'anbefaler', 'lønner'], 'risikerer', 'B1-rad-anbefaling')
L.cw('Det er dyrt, men det er ___ det.', 'Es ist teuer, aber es ist es wert.', ['verdt', 'verd', 'verdi'], 'verdt', 'B1-rad-anbefaling')
L.fix('Hvis jeg er deg, ville jeg ringt.', 'Hvis jeg var deg, ville jeg ringt.', 'form', 'Irreal: var.', 'B1-rad-anbefaling')
L.fix('Det lønner ikke å vente.', 'Det lønner seg ikke å vente.', 'missing', 'lønne seg ist reflexiv.', 'B1-rad-anbefaling')
L.fix('Jeg anbefaler at du kjører ikke i kveld.', 'Jeg anbefaler at du ikke kjører i kveld.', 'order', 'Nebensatz: ikke vor dem Verb.', 'B1-rad-anbefaling')
L.mq('Du burde ringe legen.', ['Hvis jeg var deg, ville jeg ringt legen.', 'Hvis jeg var deg, ville jeg ringe legen.', 'Hvis jeg var deg, ville jeg ha ringt legen.'], 'Formuliere als irrealen Rat: Hvis jeg var deg …', 'Umformung', 'B1-rad-anbefaling')
L.mq('Du burde bestille tidlig.', ['Det lønner seg å bestille tidlig.'], 'Formuliere mit «lønne seg».', 'Umformung', 'B1-rad-anbefaling')
L.tno('Kannst du ein gutes Hotel empfehlen?', ['Kan du anbefale et godt hotell?'], 'B1-rad-anbefaling')
L.tno('Es lohnt sich nicht.', ['Det lønner seg ikke.'], 'B1-rad-anbefaling')
L.tno('Hast du an die Folgen gedacht?', ['Har du tenkt på konsekvensene?'], 'B1-rad-anbefaling')
L.tno('Sie hat die Stelle angenommen.', ['Hun takket ja til jobben.', 'Hun tok jobben.'], 'B1-rad-anbefaling')
L.tde('Å klage er ikke verdt bryet.', ['Sich zu beschweren ist den Aufwand nicht wert.', 'Sich zu beschweren lohnt sich nicht.'], 'B1-rad-anbefaling')
L.word_in('Rat(schlag)', 'råd', None, 'B1-rad-anbefaling')
L.word_in('empfehlen', 'anbefale', None, 'B1-rad-anbefaling')
L.cont('Jeg har fått jobbtilbud i Stavanger, men jeg vet ikke …', 'Ich habe ein Jobangebot in Stavanger bekommen, aber ich weiß nicht …', ['Hvis jeg var deg, ville jeg tatt det.', 'Det lønner seg å bestille.', 'Jeg er nemlig syk.'], 'Hvis jeg var deg, ville jeg tatt det.', rule='B1-rad-anbefaling')
L.listen('Wie alt ist die Waschmaschine?', 'Tolv år. Reparasjonen koster 3000 kroner.', ['Zwölf Jahre', 'Zwei Jahre', 'Zwanzig Jahre'], 'Zwölf Jahre')
L.listen('Was empfiehlt Nadia?', 'Jeg anbefaler deg å sjekke strømforbruket.', ['Den Stromverbrauch zu prüfen', 'Eine teure Marke', 'Die alte zu reparieren'], 'Den Stromverbrauch zu prüfen')
L.dict('Hvis jeg var deg, ville jeg takket ja.', 'Wenn ich du wäre, würde ich zusagen.')
L.dict('Det lønner seg å kjøpe billetter på nett.', 'Es lohnt sich, Tickets online zu kaufen.')
L.letter('Ein Freund schreibt dir: «Ich überlege, nach Norwegen zu ziehen, ohne Job und ohne Norwegischkenntnisse. Was meinst du?» Antworte ihm (90–110 Wörter): Gib mindestens drei Ratschläge, eine Empfehlung und eine Warnung. Begründe sie.',
           ['hvis jeg var deg', 'jeg anbefaler deg å', 'det lønner seg', 'du risikerer', 'for', 'nemlig'],
           'Hei Max!\n\nSå spennende at du vurderer å flytte til Norge! Men hvis jeg var deg, ville jeg begynt med norskkurs hjemme først. Det er nemlig mye lettere å få jobb når man snakker litt norsk. Jeg anbefaler deg også å søke på jobber før du flytter, for leilighetene her er dyre, og du risikerer å bruke opp sparepengene dine fort. Det lønner seg dessuten å ha alle papirene klare, for eksempel vitnemål og attester på norsk eller engelsk. Hva med å komme på besøk en uke først? Da kan du se om du liker deg her.\n\nHilsen Sara',
           ['Ratschläge variiert.', 'Begründungen.', 'Formeller Briefaufbau nicht nötig.'], minWords=90)
L.speak('Hvis jeg var deg, ville jeg takket ja. Det lønner seg på lang sikt.', 'Wenn ich du wäre, würde ich zusagen. Das lohnt sich auf lange Sicht.')
L.save()
