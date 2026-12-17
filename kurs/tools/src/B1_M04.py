import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Reale Bedingungen ----------------
L = Lesson('B1-M04-L01', 'Hvis, dersom, med mindre',
           ['Reale Bedingungen mit verschiedenen Konjunktionen ausdrücken', '«med mindre», «i tilfelle», «forutsatt at» verwenden', 'Wortstellung in Bedingungssätzen sicher anwenden'], 'B1-M03-L03')
L.rule('B1-betingelse', 'Reale Bedingungen',
       ['hvis / om (wenn, falls): Hvis det regner, tar vi bussen. «om» ist hier synonym, etwas schriftsprachlicher.',
        'dersom (falls) – formell: Dersom du ikke betaler innen fristen, kommer det et gebyr.',
        'med mindre (es sei denn, außer wenn): Vi går på tur, med mindre det regner.',
        'i tilfelle (für den Fall, dass): Ta med paraply i tilfelle det regner.',
        'forutsatt at (vorausgesetzt, dass): Du får jobben, forutsatt at du består prøven.',
        'Nebensatz vorn → Hauptsatz beginnt mit dem Verb: Hvis du vil, kan vi gå. Oft mit «så»: Hvis du vil, så kan vi gå.',
        '«ikke» im Nebensatz vor dem Verb: Hvis du ikke kommer, …'],
       table=(['Konjunktion', 'Deutsch', 'Register'], [['hvis / om', 'wenn, falls', 'neutral'], ['dersom', 'falls', 'formell'], ['med mindre', 'es sei denn', 'neutral'], ['i tilfelle', 'für den Fall, dass', 'neutral'], ['forutsatt at', 'vorausgesetzt, dass', 'formell']]),
       ex=[('Dersom du har spørsmål, kan du kontakte oss.', 'Falls du Fragen hast, kannst du uns kontaktieren.'), ('Jeg kommer, med mindre jeg må jobbe.', 'Ich komme, es sei denn, ich muss arbeiten.'), ('Skriv ned nummeret i tilfelle telefonen går tom for strøm.', 'Schreib die Nummer auf, falls das Handy leer wird.')],
       mistakes=[('Hvis det regner, vi tar bussen.', 'Hvis det regner, tar vi bussen.', 'Nach dem Nebensatz: Verb zuerst.'), ('Med mindre det ikke regner, går vi.', 'Med mindre det regner, går vi.', '«med mindre» enthält schon die Verneinung.'), ('Hvis du kommer ikke, …', 'Hvis du ikke kommer, …', '«ikke» vor dem Verb im Nebensatz.')])
L.word('dersom', 'falls', 'conjunction', 'Dersom det blir storm, avlyses turen.', 'Falls es Sturm gibt, wird die Tour abgesagt.')
L.phrase('med mindre', 'es sei denn', 'Vi spiser ute, med mindre du vil lage mat.', 'Wir essen auswärts, es sei denn, du willst kochen.')
L.phrase('i tilfelle', 'für den Fall, dass', 'Ta med ekstra klær i tilfelle det blir kaldt.', 'Nimm extra Kleidung mit, falls es kalt wird.')
L.phrase('forutsatt at', 'vorausgesetzt, dass', 'Vi flytter, forutsatt at vi får lån.', 'Wir ziehen um, vorausgesetzt, wir bekommen einen Kredit.')
L.noun('frist', 'm', 'Frist', 'fristen', 'frister', 'fristene', 'Fristen er 1. mai.', 'Die Frist ist der 1. Mai.')
L.noun('gebyr', 'n', 'Gebühr', 'gebyret', 'gebyrer', 'gebyrene', 'Du må betale et gebyr.', 'Du musst eine Gebühr bezahlen.')
L.noun('lån', 'n', 'Kredit, Darlehen', 'lånet', 'lån', 'lånene', 'Vi har tatt opp lån i banken.', 'Wir haben bei der Bank einen Kredit aufgenommen.')
L.verb('bestå', 'bestehen', 'består', 'besto', 'har bestått', 'Hun besto eksamen.', 'Sie hat die Prüfung bestanden.')
L.verb('kontakte', 'kontaktieren', 'kontakter', 'kontaktet', 'har kontaktet', 'Kontakt oss dersom noe er uklart.', 'Kontaktieren Sie uns, falls etwas unklar ist.')
L.examples([('Hvis toget er i rute, er vi framme klokka fem.', 'Wenn der Zug pünktlich ist, sind wir um fünf da.'), ('Dersom varen er skadet, kan du returnere den.', 'Falls die Ware beschädigt ist, kannst du sie zurückschicken.'),
            ('Vi går på tur i morgen, med mindre det blir storm.', 'Wir wandern morgen, es sei denn, es gibt Sturm.'), ('Jeg tar med matpakke i tilfelle kantina er stengt.', 'Ich nehme ein Pausenbrot mit, falls die Kantine geschlossen ist.'), ('Om du vil, kan jeg kjøre deg hjem.', 'Wenn du willst, kann ich dich nach Hause fahren.')])
L.reading('Vilkår for leie av hytte', [('Hytta kan leies fra fredag klokka 15 til søndag klokka 12.', 'Die Hütte kann von Freitag 15 Uhr bis Sonntag 12 Uhr gemietet werden.'),
                                      ('Dersom dere avbestiller senere enn 14 dager før ankomst, refunderes ikke leien.', 'Falls ihr später als 14 Tage vor Ankunft storniert, wird die Miete nicht erstattet.'),
                                      ('Husdyr er ikke tillatt, med mindre annet er avtalt med utleier.', 'Haustiere sind nicht erlaubt, es sei denn, etwas anderes ist mit dem Vermieter vereinbart.'),
                                      ('Ta med sengetøy og håndklær, eller lei det for 150 kroner per person.', 'Bringt Bettwäsche und Handtücher mit oder mietet sie für 150 Kronen pro Person.'),
                                      ('Depositumet blir betalt tilbake, forutsatt at hytta er rengjort ved avreise.', 'Die Kaution wird zurückgezahlt, vorausgesetzt, die Hütte ist bei der Abreise gereinigt.')],
          [('Wann bekommt man bei Stornierung kein Geld zurück?', ['Weniger als 14 Tage vor Ankunft', 'Mehr als 14 Tage vor Ankunft', 'Nie'], 'Weniger als 14 Tage vor Ankunft'),
           ('Darf man einen Hund mitbringen?', ['Nur nach Absprache mit dem Vermieter', 'Ja, immer', 'Nein, nie'], 'Nur nach Absprache mit dem Vermieter'),
           ('Unter welcher Bedingung bekommt man die Kaution zurück?', ['Wenn die Hütte sauber ist', 'Wenn man vor 12 Uhr abreist', 'Wenn man Bettwäsche mitbringt'], 'Wenn die Hütte sauber ist')])
L.cw('Hvis det regner, ___ vi bussen.', 'Wenn es regnet, nehmen wir den Bus.', ['tar', 'vi tar', 'ta'], 'tar', 'B1-betingelse')
L.cw('Vi går på tur, ___ mindre det regner.', 'Wir wandern, es sei denn, es regnet.', ['med', 'om', 'i'], 'med', 'B1-betingelse')
L.cw('Ta med jakke i ___ det blir kaldt.', 'Nimm eine Jacke mit, falls es kalt wird.', ['tilfelle', 'fall', 'tilfellet'], 'tilfelle', 'B1-betingelse')
L.cw('Du får jobben, forutsatt ___ du snakker norsk.', 'Du bekommst den Job, vorausgesetzt, du sprichst Norwegisch.', ['at', 'om', 'hvis'], 'at', 'B1-betingelse')
L.cw('___ du har spørsmål, kan du kontakte oss.', 'Falls du Fragen hast, kannst du uns kontaktieren.', ['Dersom', 'Med mindre', 'Selv om'], 'Dersom', 'B1-betingelse')
L.cw('Hvis du ___ kommer, ringer jeg deg.', 'Wenn du nicht kommst, rufe ich dich an.', ['ikke', 'ikke ikke', 'ingen'], 'ikke', 'B1-betingelse')
L.fix('Dersom du vil, vi kan møtes i morgen.', 'Dersom du vil, kan vi møtes i morgen.', 'order', 'Nach dem Nebensatz kommt das Verb.', 'B1-betingelse')
L.fix('Vi kommer, med mindre det ikke snør.', 'Vi kommer, med mindre det snør.', 'extra', '«med mindre» ist schon verneinend.', 'B1-betingelse')
L.build('Falls die Ware beschädigt ist, kannst du sie zurückschicken.', 'Dersom varen er skadet , kan du returnere den .', ['du kan'], 'B1-betingelse')
L.pick('Welcher Satz passt am besten in einen offiziellen Brief?', ['Dersom du ikke betaler innen fristen, påløper det gebyr.', 'Hvis du ikke betaler, blir det dyrt, altså.', 'Om du ikke betaler, så er det dumt.'], 'Dersom du ikke betaler innen fristen, påløper det gebyr.', prompt='Register', rule='B1-betingelse')
L.tno('Ich komme, es sei denn, ich muss arbeiten.', ['Jeg kommer, med mindre jeg må jobbe.', 'Jeg kommer, med mindre jeg må arbeide.'], 'B1-betingelse')
L.tno('Nimm einen Regenschirm mit, falls es regnet.', ['Ta med paraply i tilfelle det regner.', 'Ta med en paraply i tilfelle det regner.', 'Ta med deg paraply i tilfelle det regner.'], 'B1-betingelse')
L.tno('Wenn du willst, kann ich dich fahren.', ['Hvis du vil, kan jeg kjøre deg.', 'Om du vil, kan jeg kjøre deg.', 'Hvis du vil, så kan jeg kjøre deg.'], 'B1-betingelse')
L.tde('Depositumet blir betalt tilbake, forutsatt at hytta er rengjort.', ['Die Kaution wird zurückgezahlt, vorausgesetzt, die Hütte ist gereinigt.', 'Die Kaution wird zurückgezahlt, vorausgesetzt, dass die Hütte sauber ist.'], 'B1-betingelse')
L.word_in('Frist', 'frist', None, 'B1-betingelse')
L.word_in('Gebühr', 'gebyr', None, 'B1-betingelse')
L.word_in('bestehen (Prüfung)', 'bestå', None, 'B1-betingelse')
L.listen('Was passiert bei Sturm?', 'Dersom det blir storm, avlyses turen.', ['Die Tour wird abgesagt.', 'Die Tour wird verschoben.', 'Man fährt mit dem Bus.'], 'Die Tour wird abgesagt.')
L.listen('Wann sind sie da?', 'Hvis toget er i rute, er vi framme klokka fem.', ['Um fünf, wenn der Zug pünktlich ist', 'Um fünf, egal was passiert', 'Um sieben'], 'Um fünf, wenn der Zug pünktlich ist')
L.dict('Vi går på tur i morgen, med mindre det blir storm.', 'Wir wandern morgen, es sei denn, es gibt Sturm.')
L.dict('Dersom du har spørsmål, kan du kontakte oss.', 'Falls du Fragen hast, kannst du uns kontaktieren.')
L.open('Schreibe Hausregeln für Gäste in deiner Wohnung oder Hütte (5–6 Regeln) mit «hvis», «dersom», «med mindre», «i tilfelle» und «forutsatt at».',
       ['hvis', 'dersom', 'med mindre', 'i tilfelle', 'forutsatt at'],
       'Velkommen til hytta! Hvis dere fyrer i peisen, må dere lukke spjeldet etterpå. Dersom noe blir ødelagt, gi beskjed til oss. Det er ikke lov å røyke inne, med mindre det er storm ute. Det ligger en førstehjelpsskrin i gangen i tilfelle noen skader seg. Dere kan bruke båten, forutsatt at alle har redningsvest.',
       ['Verschiedene Konjunktionen.', 'Wortstellung korrekt.'])
L.speak('Vi går på tur i morgen, med mindre det regner.', 'Wir wandern morgen, es sei denn, es regnet.')
L.save()

# ---------------- L02 Irreal in der Gegenwart ----------------
L = Lesson('B1-M04-L02', 'Hvis jeg var deg …',
           ['Irreale Bedingungen in der Gegenwart bilden', 'Ratschläge mit «Hvis jeg var deg» geben', '«ville», «skulle» und «kunne» im Hauptsatz benutzen'], 'B1-M04-L01')
L.rule('B1-irreal-naa', 'Irreale Bedingung (Gegenwart/Zukunft)',
       ['Bedingung, die (jetzt) nicht wahr ist: Hvis + Präteritum …, ville/skulle/kunne + Infinitiv.',
        'Hvis jeg hadde bil, ville jeg kjørt / kjøre til jobben. (Wenn ich ein Auto hätte, würde ich zur Arbeit fahren.) Im Hauptsatz ist auch «ville ha + Partizip» bzw. kurz «ville + Partizip» sehr häufig.',
        'Rat: Hvis jeg var deg, ville jeg … (Wenn ich du wäre, würde ich …) – oder kurz: Jeg ville … (Ich würde …).',
        'kunne = könnte: Hvis vi bodde nærmere, kunne vi ses oftere.',
        'Wortstellung: Nebensatz vorn → Hauptsatz mit Verb zuerst: Hvis jeg var rik, ville jeg …'],
       formula='Hvis + Präteritum, ville/kunne + Infinitiv',
       table=(['Real', 'Irreal'], [['Hvis jeg har tid, kommer jeg.', 'Hvis jeg hadde tid, ville jeg komme.'], ['Hvis det er fint, går vi ut.', 'Hvis det var fint, kunne vi gå ut.'], ['Hvis du vil, kan du bli.', 'Hvis du ville, kunne du bli.']]),
       ex=[('Hvis jeg var deg, ville jeg snakke med sjefen.', 'Wenn ich du wäre, würde ich mit dem Chef sprechen.'), ('Hvis vi hadde mer plass, kunne vi ha en hund.', 'Wenn wir mehr Platz hätten, könnten wir einen Hund haben.'), ('Jeg ville ikke kjøpt den bilen.', 'Ich würde dieses Auto nicht kaufen.')],
       mistakes=[('Hvis jeg er deg, ville jeg …', 'Hvis jeg var deg, ville jeg …', 'Irreal: Präteritum im hvis-Satz.'), ('Hvis jeg hadde penger, jeg ville reise.', 'Hvis jeg hadde penger, ville jeg reise.', 'Verb vor Subjekt im Hauptsatz.'), ('Hvis jeg ville ha tid, …', 'Hvis jeg hadde tid, …', 'Im hvis-Satz kein «ville».')])
L.noun('råd', 'n', 'Rat, Ratschlag', 'rådet', 'råd', 'rådene', 'Kan du gi meg et råd?', 'Kannst du mir einen Rat geben?')
L.noun('situasjon', 'm', 'Situation', 'situasjonen', 'situasjoner', 'situasjonene', 'Hva ville du gjort i min situasjon?', 'Was würdest du in meiner Situation tun?')
L.noun('lønn', 'm', 'Lohn, Gehalt', 'lønnen', 'lønner', 'lønnene', 'Hvis lønnen var høyere, ville jeg blitt.', 'Wenn das Gehalt höher wäre, würde ich bleiben.')
L.verb('anbefale', 'empfehlen', 'anbefaler', 'anbefalte', 'har anbefalt', 'Jeg ville anbefale deg å vente.', 'Ich würde dir empfehlen zu warten.')
L.verb('si opp', 'kündigen', 'sier opp', 'sa opp', 'har sagt opp', 'Hvis jeg var deg, ville jeg sagt opp.', 'Wenn ich du wäre, würde ich kündigen.')
L.verb('forhandle', 'verhandeln', 'forhandler', 'forhandlet', 'har forhandlet', 'Du burde forhandle om lønna.', 'Du solltest über das Gehalt verhandeln.')
L.adj('fornuftig', 'vernünftig', 'fornuftig', 'fornuftige', 'Det ville vært fornuftig å spare.', 'Es wäre vernünftig zu sparen.')
L.phrase('i ditt sted', 'an deiner Stelle', 'I ditt sted ville jeg ventet.', 'An deiner Stelle würde ich warten.')
L.examples([('Hva ville du gjort hvis du vant en million?', 'Was würdest du tun, wenn du eine Million gewinnen würdest?'), ('Hvis jeg kunne fly, ville jeg besøkt deg hver dag.', 'Wenn ich fliegen könnte, würde ich dich jeden Tag besuchen.'),
            ('I ditt sted ville jeg søkt på den stillingen.', 'An deiner Stelle würde ich mich auf diese Stelle bewerben.'), ('Det ville vært fint om du kunne komme.', 'Es wäre schön, wenn du kommen könntest.'), ('Hvis bussen gikk oftere, ville flere latt bilen stå.', 'Wenn der Bus öfter führe, würden mehr Leute das Auto stehen lassen.')])
L.dialog('Et råd', 'Selma erzählt ihrem Freund von ihrem Job.', ('Selma', 'Erik'), [
    ('A', 'Jeg trives ikke på jobben. Sjefen er sur, og lønnen er lav. Hva ville du gjort i min situasjon?', 'Ich fühle mich bei der Arbeit nicht wohl. Der Chef ist mürrisch und das Gehalt niedrig. Was würdest du in meiner Situation tun?'),
    ('B', 'Hvis jeg var deg, ville jeg snakket med sjefen først.', 'Wenn ich du wäre, würde ich zuerst mit dem Chef sprechen.'),
    ('A', 'Og hvis det ikke hjelper?', 'Und wenn das nicht hilft?'),
    ('B', 'Da ville jeg begynt å søke på andre jobber. Men jeg ville ikke sagt opp før jeg hadde noe nytt.', 'Dann würde ich anfangen, mich auf andere Stellen zu bewerben. Aber ich würde nicht kündigen, bevor ich etwas Neues hätte.'),
    ('A', 'Det høres fornuftig ut.', 'Das klingt vernünftig.'),
    ('B', 'Og hvis du kunne velge fritt, hva ville du helst jobbet med?', 'Und wenn du frei wählen könntest, was würdest du am liebsten arbeiten?')])
L.cw('Hvis jeg ___ deg, ville jeg ringt legen.', 'Wenn ich du wäre, würde ich den Arzt anrufen.', ['var', 'er', 'ville være'], 'var', 'B1-irreal-naa')
L.cw('Hvis vi hadde hage, ___ vi dyrke grønnsaker.', 'Wenn wir einen Garten hätten, könnten wir Gemüse anbauen.', ['kunne', 'kan', 'vil'], 'kunne', 'B1-irreal-naa')
L.cw('Hvis jeg hadde tid, ___ jeg hjulpet deg.', 'Wenn ich Zeit hätte, würde ich dir helfen.', ['ville', 'vil', 'skal'], 'ville', 'B1-irreal-naa')
L.cw('Hva ville du gjort hvis du ___ en million?', 'Was würdest du tun, wenn du eine Million gewinnen würdest?', ['vant', 'vinner', 'ville vinne'], 'vant', 'B1-irreal-naa')
L.cw('I ditt ___ ville jeg ventet.', 'An deiner Stelle würde ich warten.', ['sted', 'plass', 'stedet'], 'sted', 'B1-irreal-naa')
L.cw('Det ville ___ fint om du kunne komme.', 'Es wäre schön, wenn du kommen könntest.', ['vært', 'være', 'var'], 'vært', 'B1-irreal-naa')
L.fix('Hvis jeg er rik, ville jeg kjøpt en båt.', 'Hvis jeg var rik, ville jeg kjøpt en båt.', 'form', 'Irreal: hvis + Präteritum.', 'B1-irreal-naa')
L.fix('Hvis jeg hadde bil, jeg ville kjørt.', 'Hvis jeg hadde bil, ville jeg kjørt.', 'order', 'Hauptsatz nach Nebensatz: Verb zuerst.', 'B1-irreal-naa')
L.fix('Hvis du ville komme, ville vi vært glade.', 'Hvis du kom, ville vi vært glade.', 'form', 'Kein «ville» im hvis-Satz.', 'B1-irreal-naa')
L.mq('Jeg har ikke tid, så jeg kan ikke hjelpe deg.', ['Hvis jeg hadde tid, kunne jeg hjulpet deg.', 'Hvis jeg hadde tid, kunne jeg hjelpe deg.', 'Hvis jeg hadde tid, ville jeg hjulpet deg.', 'Hvis jeg hadde tid, ville jeg hjelpe deg.'], 'Mache eine irreale Bedingung.', 'Hvis …', 'B1-irreal-naa')
L.mq('Det regner, så vi kan ikke grille.', ['Hvis det ikke regnet, kunne vi grillet.', 'Hvis det ikke regnet, kunne vi grille.', 'Hvis det ikke regnet, ville vi grillet.'], 'Mache eine irreale Bedingung.', 'Hvis …', 'B1-irreal-naa')
L.tno('Wenn ich du wäre, würde ich kündigen.', ['Hvis jeg var deg, ville jeg sagt opp.', 'Hvis jeg var deg, ville jeg si opp.', 'Hvis jeg var deg, ville jeg ha sagt opp.'], 'B1-irreal-naa')
L.tno('Was würdest du in meiner Situation tun?', ['Hva ville du gjort i min situasjon?', 'Hva ville du ha gjort i min situasjon?', 'Hva ville du gjøre i min situasjon?', 'Hva ville du gjort i situasjonen min?'], 'B1-irreal-naa')
L.tno('Es wäre vernünftig zu sparen.', ['Det ville vært fornuftig å spare.', 'Det ville være fornuftig å spare.'], 'B1-irreal-naa')
L.tde('Hvis bussen gikk oftere, ville flere latt bilen stå.', ['Wenn der Bus öfter führe, würden mehr Leute das Auto stehen lassen.', 'Wenn der Bus häufiger fahren würde, würden mehr Menschen das Auto stehen lassen.'], 'B1-irreal-naa')
L.word_in('empfehlen', 'anbefale', None, 'B1-irreal-naa')
L.word_in('kündigen', 'si opp', None, 'B1-irreal-naa')
L.word_in('vernünftig', 'fornuftig', None, 'B1-irreal-naa')
L.listen('Was würde Erik zuerst tun?', 'Hvis jeg var deg, ville jeg snakket med sjefen først.', ['Mit dem Chef sprechen', 'Sofort kündigen', 'Eine neue Stelle suchen'], 'Mit dem Chef sprechen')
L.listen('Was würde Erik nicht tun?', 'Men jeg ville ikke sagt opp før jeg hadde noe nytt.', ['Kündigen, bevor er etwas Neues hat', 'Bewerbungen schreiben', 'Über das Gehalt reden'], 'Kündigen, bevor er etwas Neues hat')
L.dict('Hvis jeg var deg, ville jeg snakket med sjefen.', 'Wenn ich du wäre, würde ich mit dem Chef sprechen.')
L.dict('Hva ville du gjort hvis du vant en million?', 'Was würdest du tun, wenn du eine Million gewinnen würdest?')
L.message('Eine Freundin schreibt dir: «Jeg har fått tilbud om jobb i Tromsø, men kjæresten min vil bli i Oslo. Hva skal jeg gjøre?» Antworte mit Ratschlägen (mindestens drei irreale Sätze).',
          ['hvis jeg var deg', 'jeg ville', 'i ditt sted', 'hvis du', 'det ville vært'],
          'Hei Kari! For en vanskelig situasjon. Hvis jeg var deg, ville jeg først snakket ordentlig med kjæresten din. Kanskje han ville vært åpen for å prøve Tromsø i ett år? I ditt sted ville jeg også spurt om du kan jobbe noe hjemmefra. Hvis det var mulig, kunne dere besøke hverandre annenhver helg. Men det ville vært synd å si nei til drømmejobben! Klem, Anna',
          ['Irreale Formen korrekt.', 'Freundlicher Ton.'], minWords=50)
L.speak('Hvis jeg var deg, ville jeg tatt den jobben.', 'Wenn ich du wäre, würde ich den Job annehmen.')
L.save()

# ---------------- L03 Irreal in der Vergangenheit ----------------
L = Lesson('B1-M04-L03', 'Hvis jeg hadde visst det …',
           ['Irreale Bedingungen in der Vergangenheit bilden', 'Bedauern und Kritik ausdrücken', 'Die Inversion «Hadde jeg visst …» verstehen'], 'B1-M04-L02')
L.rule('B1-irreal-fortid', 'Irreale Bedingung (Vergangenheit)',
       ['Bedingung, die in der Vergangenheit nicht erfüllt war: Hvis + Plusquamperfekt …, ville + ha + Partizip.',
        'Hvis jeg hadde visst det, ville jeg ha kommet. (Wenn ich das gewusst hätte, wäre ich gekommen.) Gesprochen oft ohne «ha»: ville jeg kommet.',
        'Ohne «hvis» mit Inversion: Hadde jeg visst det, ville jeg kommet. (Hätte ich das gewusst, …)',
        'Kritik / Bedauern: Du skulle ha sagt fra! (Du hättest Bescheid sagen sollen!) Jeg burde ha … (Ich hätte … sollen.)',
        'kunne ha = hätte können: Det kunne ha gått galt. (Das hätte schiefgehen können.)'],
       formula='Hvis + hadde + Partizip, ville (ha) + Partizip',
       table=(['Deutsch', 'Norwegisch'], [['Wenn ich es gewusst hätte, …', 'Hvis jeg hadde visst det, …'], ['… wäre ich gekommen.', '… ville jeg (ha) kommet.'], ['Du hättest anrufen sollen.', 'Du skulle (ha) ringt.'], ['Ich hätte früher gehen sollen.', 'Jeg burde ha gått tidligere.'], ['Das hätte schiefgehen können.', 'Det kunne ha gått galt.']]),
       ex=[('Hvis vi hadde dratt tidligere, ville vi rukket toget.', 'Wenn wir früher losgefahren wären, hätten wir den Zug erreicht.'), ('Hadde jeg visst at du var syk, ville jeg kommet på besøk.', 'Hätte ich gewusst, dass du krank warst, wäre ich zu Besuch gekommen.'), ('Du skulle ha sagt fra!', 'Du hättest Bescheid sagen sollen!')],
       mistakes=[('Hvis jeg visste det, ville jeg kommet. (gestern)', 'Hvis jeg hadde visst det, ville jeg kommet.', 'Vergangenheit: hadde + Partizip.'), ('Hvis jeg hadde visst, jeg ville kommet.', 'Hvis jeg hadde visst det, ville jeg kommet.', 'Verb zuerst im Hauptsatz; «det» als Objekt.'), ('Jeg burde ha gikk.', 'Jeg burde ha gått.', 'ha + Partizip.')])
L.verb('rekke', 'erreichen, schaffen (zeitlich)', 'rekker', 'rakk', 'har rukket', 'Vi rakk ikke toget.', 'Wir haben den Zug nicht erreicht.')
L.verb('si fra', 'Bescheid sagen', 'sier fra', 'sa fra', 'har sagt fra', 'Si fra hvis du trenger hjelp.', 'Sag Bescheid, wenn du Hilfe brauchst.')
L.verb('unngå', 'vermeiden', 'unngår', 'unngikk', 'har unngått', 'Ulykken kunne ha vært unngått.', 'Der Unfall hätte vermieden werden können.')
L.verb('gå galt', 'schiefgehen', 'går galt', 'gikk galt', 'har gått galt', 'Alt gikk galt.', 'Alles ging schief.')
L.noun('feil', 'm', 'Fehler', 'feilen', 'feil', 'feilene', 'Det var min feil.', 'Es war mein Fehler.')
L.noun('uhell', 'n', 'Missgeschick', 'uhellet', 'uhell', 'uhellene', 'Det var bare et uhell.', 'Es war nur ein Missgeschick.')
L.phrase('burde', 'sollte (Präteritum von bør)', 'Du burde ha ringt.', 'Du hättest anrufen sollen.')
L.phrase('i etterkant', 'im Nachhinein', 'I etterkant ser jeg at det var dumt.', 'Im Nachhinein sehe ich, dass es dumm war.')
L.examples([('Hvis jeg hadde lest e-posten, ville jeg ikke gått på feil møte.', 'Wenn ich die E-Mail gelesen hätte, wäre ich nicht zur falschen Besprechung gegangen.'), ('Hadde det ikke vært for deg, ville jeg aldri klart det.', 'Wenn du nicht gewesen wärst, hätte ich es nie geschafft.'),
            ('Vi burde ha bestilt bord.', 'Wir hätten einen Tisch reservieren sollen.'), ('I etterkant skulle jeg ønske at jeg hadde sagt nei.', 'Im Nachhinein wünschte ich, ich hätte Nein gesagt.'), ('Ulykken kunne ha vært unngått.', 'Der Unfall hätte vermieden werden können.')])
L.dialog('Det burde vi ha tenkt på', 'Ein Paar steht vor einem ausgebuchten Restaurant.', ('Lene', 'Tom'), [
    ('A', 'Fullt? Seriøst? Vi skulle ha bestilt bord.', 'Ausgebucht? Echt jetzt? Wir hätten einen Tisch reservieren sollen.'),
    ('B', 'Jeg vet. Hvis jeg hadde husket at det er fredag, ville jeg ringt i går.', 'Ich weiß. Wenn ich daran gedacht hätte, dass Freitag ist, hätte ich gestern angerufen.'),
    ('A', 'Hadde vi kommet en time tidligere, kunne vi kanskje fått et bord i baren.', 'Wären wir eine Stunde früher gekommen, hätten wir vielleicht einen Platz an der Bar bekommen.'),
    ('B', 'Ja, ja. Det er ikke verdens undergang. Pizza hjemme?', 'Na ja. Das ist nicht der Weltuntergang. Pizza zu Hause?'),
    ('A', 'Greit. Men neste gang bestiller jeg!', 'Okay. Aber nächstes Mal reserviere ich!')])
L.cw('Hvis jeg ___ visst det, ville jeg kommet.', 'Wenn ich das gewusst hätte, wäre ich gekommen.', ['hadde', 'har', 'ville'], 'hadde', 'B1-irreal-fortid')
L.cw('___ vi dratt tidligere, ville vi rukket toget.', 'Wären wir früher losgefahren, hätten wir den Zug erreicht.', ['Hadde', 'Hvis', 'Har'], 'Hadde', 'B1-irreal-fortid')
L.cw('Du skulle ha ___ fra!', 'Du hättest Bescheid sagen sollen!', ['sagt', 'sa', 'si'], 'sagt', 'B1-irreal-fortid')
L.cw('Vi burde ___ bestilt bord.', 'Wir hätten einen Tisch reservieren sollen.', ['ha', 'har', 'hatt'], 'ha', 'B1-irreal-fortid')
L.cw('Det kunne ha gått ___.', 'Das hätte schiefgehen können.', ['galt', 'gal', 'feil'], 'galt', 'B1-irreal-fortid')
L.cw('Vi ___ ikke toget.', 'Wir haben den Zug nicht erreicht.', ['rakk', 'rekker', 'rukket'], 'rakk', 'B1-irreal-fortid')
L.fix('Hvis jeg visste det i går, ville jeg hjulpet deg.', 'Hvis jeg hadde visst det i går, ville jeg hjulpet deg.', 'form', 'Vergangenheit: hadde + Partizip.', 'B1-irreal-fortid')
L.fix('Du burde ha ringte.', 'Du burde ha ringt.', 'form', 'ha + Partizip.', 'B1-irreal-fortid')
L.fix('Hadde jeg visst det, jeg ville kommet.', 'Hadde jeg visst det, ville jeg kommet.', 'order', 'Hauptsatz: Verb vor Subjekt.', 'B1-irreal-fortid')
L.mq('Jeg leste ikke oppskriften, så kaken mislyktes.', ['Hvis jeg hadde lest oppskriften, ville ikke kaken mislyktes.', 'Hvis jeg hadde lest oppskriften, ville kaken ikke mislyktes.', 'Hvis jeg hadde lest oppskriften, ville ikke kaken ha mislyktes.', 'Hadde jeg lest oppskriften, ville ikke kaken mislyktes.'], 'Mache eine irreale Bedingung in der Vergangenheit.', 'Hvis … hadde …', 'B1-irreal-fortid')
L.mq('Du ringte ikke. (Kritik)', ['Du skulle ha ringt.', 'Du burde ha ringt.', 'Du skulle ringt.'], 'Kritisiere mit «skulle ha» oder «burde ha».', 'Kritik', 'B1-irreal-fortid')
L.tno('Wenn ich die E-Mail gelesen hätte, hätte ich es gewusst.', ['Hvis jeg hadde lest e-posten, ville jeg visst det.', 'Hvis jeg hadde lest e-posten, ville jeg ha visst det.', 'Hadde jeg lest e-posten, ville jeg visst det.'], 'B1-irreal-fortid')
L.tno('Im Nachhinein war es ein Fehler.', ['I etterkant var det en feil.', 'I etterkant var det feil.'], 'B1-irreal-fortid')
L.tno('Der Unfall hätte vermieden werden können.', ['Ulykken kunne ha vært unngått.', 'Ulykken kunne vært unngått.', 'Ulykken kunne ha blitt unngått.'], 'B1-irreal-fortid')
L.tde('Hadde det ikke vært for deg, ville jeg aldri klart det.', ['Wenn du nicht gewesen wärst, hätte ich es nie geschafft.', 'Ohne dich hätte ich es nie geschafft.'], 'B1-irreal-fortid')
L.vconj('rekke – Perfektpartizip', 'unregelmäßig', ['rukket', 'har rukket'], 'B1-irreal-fortid')
L.word_in('vermeiden', 'unngå', None, 'B1-irreal-fortid')
L.word_in('im Nachhinein', 'i etterkant', None, 'B1-irreal-fortid')
L.listen('Woran hätte Tom denken sollen?', 'Hvis jeg hadde husket at det er fredag, ville jeg ringt i går.', ['Dass Freitag ist', 'An den Geburtstag', 'An das Geld'], 'Dass Freitag ist')
L.listen('Was machen sie am Ende?', 'Det er ikke verdens undergang. Pizza hjemme?', ['Pizza zu Hause essen', 'Ein anderes Restaurant suchen', 'An der Bar warten'], 'Pizza zu Hause essen')
L.dict('Hvis vi hadde dratt tidligere, ville vi rukket toget.', 'Wenn wir früher losgefahren wären, hätten wir den Zug erreicht.')
L.dict('Du skulle ha sagt fra!', 'Du hättest Bescheid sagen sollen!')
L.essay('Denke an eine Entscheidung oder einen Fehler in deiner Vergangenheit. Was wäre passiert, wenn du dich anders entschieden hättest? (80–100 Wörter, mindestens vier irreale Sätze in der Vergangenheit)',
        ['hvis jeg hadde', 'ville jeg (ha)', 'hadde jeg', 'jeg burde ha', 'i etterkant'],
        'Da jeg var nitten, fikk jeg tilbud om å studere i Kanada, men jeg sa nei fordi jeg ikke ville forlate kjæresten min. Hvis jeg hadde reist, ville jeg sikkert lært flytende engelsk. Kanskje ville jeg aldri kommet til Norge. Hadde jeg blitt i Kanada, ville jeg heller ikke møtt mannen min. I etterkant tenker jeg at jeg burde ha reist, men jeg angrer ikke. Livet mitt ble bra likevel.',
        ['hadde + Partizip im hvis-Satz.', 'ville (ha) + Partizip im Hauptsatz.', 'Inversion mindestens einmal.'], minWords=80)
L.speak('Hadde jeg visst det, ville jeg kommet tidligere.', 'Hätte ich das gewusst, wäre ich früher gekommen.')
L.save()
