import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Moderation ----------------
L = Lesson('B2-M15-L01', 'Ordet er ditt: eine Debatte leiten',
           ['Wendungen der Debattenleitung verstehen und verwenden', 'Wortmeldungen, Repliken und Redezeit steuern', 'Eine Diskussion eröffnen, zusammenfassen und abschließen'], 'B2-M14-L03')
L.rule('B2-debattledelse', 'Eine Debatte leiten',
       ['Eröffnen: Velkommen til debatt om … – Kveldens tema er … – Vi starter med deg, Kari.',
        'Das Wort geben: Ordet er ditt. – Værsågod, Per. – Du har to minutter. – Så går ordet til Lise.',
        'Replik (kurze Antwort auf einen Vorredner): Ønsker du en replikk? – Kort replikk, takk. – Vi tar én replikk før vi går videre.',
        'Steuern: Kan du være kort? – Tiden er ute. – Vi må gå videre. – La oss holde oss til temaet. – Jeg må avbryte deg der.',
        'Zusammenfassen und abschließen: Hvis jeg skal oppsummere … – Vi har hørt to syn … – Takk til alle debattantene. – Debatten er avsluttet.',
        'In norwegischen Debatten (z. B. im Fernsehen bei NRK) gibt es oft feste Redezeiten und Repliken. In Vereinen und Elternversammlungen nennt man das «å be om ordet» (sich zu Wort melden).'],
       table=(['Funktion', 'Wendung'], [['eröffnen', 'Velkommen til debatt om …'], ['Wort geben', 'Ordet er ditt. / Værsågod.'], ['Replik', 'Ønsker du en replikk?'], ['Zeit', 'Tiden er ute.'], ['unterbrechen', 'Jeg må avbryte deg der.'], ['abschließen', 'Hvis jeg skal oppsummere …']]),
       ex=[('Velkommen til kveldens debatt om skolemat.', 'Willkommen zur heutigen Debatte über Schulessen.'),
           ('Takk, Hansen. Ordet går til Berg.', 'Danke, Hansen. Das Wort geht an Berg.'),
           ('Jeg må dessverre avbryte deg der – tiden er ute.', 'Ich muss dich leider unterbrechen – die Zeit ist um.')],
       mistakes=[('Du har ordet nå tale!', 'Ordet er ditt.', 'Feste Wendung.'), ('Jeg ber om å få ordet å si.', 'Jeg ber om ordet.', 'Feste Wendung: be om ordet.')])
L.noun('ordstyrer', 'm', 'Moderator(in), Versammlungsleiter(in)', 'ordstyreren', 'ordstyrere', 'ordstyrerne', 'Ordstyreren ga ordet videre.', 'Die Moderatorin gab das Wort weiter.')
L.noun('replikk', 'm', 'Replik, kurze Erwiderung', 'replikken', 'replikker', 'replikkene', 'Han ba om en replikk.', 'Er bat um eine Replik.')
L.noun('taletid', 'm', 'Redezeit', 'taletiden', 'taletider', 'taletidene', 'Taletiden er tre minutter.', 'Die Redezeit beträgt drei Minuten.')
L.noun('debattant', 'm', 'Diskussionsteilnehmer(in)', 'debattanten', 'debattanter', 'debattantene', 'Kveldens debattanter er klare.', 'Die Teilnehmer des Abends sind bereit.')
L.noun('tema', 'n', 'Thema', 'temaet', 'temaer', 'temaene', 'Kveldens tema er bolig.', 'Das Thema des Abends ist Wohnen.')
L.verb('oppsummere', 'zusammenfassen', 'oppsummerer', 'oppsummerte', 'har oppsummert', 'Kan du oppsummere kort?', 'Kannst du kurz zusammenfassen?')
L.verb('innlede', 'einleiten', 'innleder', 'innledet', 'har innledet', 'Hun innledet debatten.', 'Sie leitete die Debatte ein.')
L.phrase('be om ordet', 'sich zu Wort melden', 'Kan jeg få be om ordet?', 'Darf ich mich zu Wort melden?')
L.phrase('ordet er ditt', 'du hast das Wort', 'Takk, Kari. Ordet er ditt, Per.', 'Danke, Kari. Du hast das Wort, Per.')
L.phrase('tiden er ute', 'die Zeit ist um', 'Beklager, tiden er ute.', 'Tut mir leid, die Zeit ist um.')
L.examples([('Ordstyreren ga ordet til en mann bakerst i salen.', 'Die Moderatorin gab einem Mann ganz hinten im Saal das Wort.'),
            ('Vi tar én replikk før vi går videre.', 'Wir nehmen eine Replik, bevor wir weitermachen.'),
            ('Du har to minutter taletid.', 'Du hast zwei Minuten Redezeit.'),
            ('Hvis jeg skal oppsummere, er dere enige om målet, men ikke om veien.', 'Wenn ich zusammenfassen darf: Ihr seid euch über das Ziel einig, aber nicht über den Weg.'),
            ('Takk til alle debattantene, og takk for i kveld.', 'Danke an alle Teilnehmer, und danke für heute Abend.')])
L.dialog('Folkemøte om ny skole', 'Eine Moderatorin leitet eine Bürgerversammlung.', ('Ordstyrer', 'Innbygger'), [
    ('A', 'Velkommen til folkemøte om den nye skolen. Hvem vil begynne?', 'Willkommen zur Bürgerversammlung über die neue Schule. Wer möchte anfangen?'),
    ('B', 'Jeg ber om ordet.', 'Ich melde mich zu Wort.'),
    ('A', 'Værsågod. Du har to minutter.', 'Bitte sehr. Du hast zwei Minuten.'),
    ('B', 'Skolen blir for stor. Barna trenger trygge, små miljøer, og dessuten …', 'Die Schule wird zu groß. Die Kinder brauchen sichere, kleine Umgebungen, und außerdem …'),
    ('A', 'Jeg må avbryte deg der – tiden er ute. Ønsker noen en replikk?', 'Ich muss dich da unterbrechen – die Zeit ist um. Möchte jemand eine Replik?'),
    ('B', 'Kan jeg bare avslutte setningen?', 'Darf ich nur noch den Satz beenden?'),
    ('A', 'Kort, takk.', 'Kurz, bitte.')])
L.cw('Takk, Kari. Ordet er ___, Per.', 'Danke, Kari. Du hast das Wort, Per.', ['ditt', 'din', 'deg'], 'ditt', 'B2-debattledelse')
L.cw('Beklager, tiden er ___.', 'Tut mir leid, die Zeit ist um.', ['ute', 'over', 'borte'], 'ute', 'B2-debattledelse')
L.cw('Jeg ber om ___.', 'Ich melde mich zu Wort.', ['ordet', 'ord', 'ordene'], 'ordet', 'B2-debattledelse')
L.cw('Han ba om en ___.', 'Er bat um eine Replik.', ['replikk', 'replik', 'replikken'], 'replikk', 'B2-debattledelse')
L.cw('Kan du ___ kort?', 'Kannst du kurz zusammenfassen?', ['oppsummere', 'oppsummert', 'summe opp'], 'oppsummere', 'B2-debattledelse')
L.cw('Jeg må ___ deg der.', 'Ich muss dich da unterbrechen.', ['avbryte', 'avbryter', 'avbrutt'], 'avbryte', 'B2-debattledelse')
L.pick('Was sagt die Moderatorin, um einer Person das Wort zu geben?', ['Værsågod, du har ordet.', 'Tiden er ute.', 'Debatten er avsluttet.'], 'Værsågod, du har ordet.', prompt='Funktion', rule='B2-debattledelse')
L.pick('Was ist eine «replikk»?', ['Eine kurze Antwort auf den Vorredner', 'Die Eröffnungsrede', 'Das Schlusswort'], 'Eine kurze Antwort auf den Vorredner', prompt='Begriff', rule='B2-debattledelse')
L.cont('Kan jeg få ordet?', 'Darf ich das Wort haben?', ['Værsågod, du har to minutter.', 'Debatten er avsluttet.', 'Kveldens tema er bolig.'], 'Værsågod, du har to minutter.', rule='B2-debattledelse')
L.fix('Jeg ber om å få ordet å si noe.', 'Jeg ber om ordet.', 'extra', 'Feste Wendung.', 'B2-debattledelse')
L.fix('Tiden er over, Hansen.', 'Tiden er ute, Hansen.', 'word', 'Feste Wendung: tiden er ute.', 'B2-debattledelse')
L.fix('Takk til alle debatterne.', 'Takk til alle debattantene.', 'word', 'debattant.', 'B2-debattledelse')
L.tno('Willkommen zur heutigen Debatte über Schulessen.', ['Velkommen til kveldens debatt om skolemat.'], 'B2-debattledelse')
L.tno('Du hast zwei Minuten Redezeit.', ['Du har to minutter taletid.', 'Du har to minutters taletid.'], 'B2-debattledelse')
L.tno('Darf ich mich zu Wort melden?', ['Kan jeg få be om ordet?', 'Kan jeg be om ordet?', 'Kan jeg få ordet?'], 'B2-debattledelse')
L.tde('Hvis jeg skal oppsummere, er dere enige om målet, men ikke om veien.', ['Wenn ich zusammenfassen darf: Ihr seid euch über das Ziel einig, aber nicht über den Weg.', 'Zusammengefasst: Ihr seid euch über das Ziel einig, aber nicht über den Weg.'], 'B2-debattledelse')
L.word_in('Moderator', ['ordstyrer', 'debattleder'], None, 'B2-debattledelse')
L.word_in('Redezeit', 'taletid', None, 'B2-debattledelse')
L.word_in('zusammenfassen', 'oppsummere', None, 'B2-debattledelse')
L.listen('Worum geht die Versammlung?', 'Velkommen til folkemøte om den nye skolen.', ['Um eine neue Schule', 'Um eine neue Straße', 'Um ein Krankenhaus'], 'Um eine neue Schule')
L.listen('Warum unterbricht die Moderatorin?', 'Jeg må avbryte deg der – tiden er ute.', ['Die Zeit ist um.', 'Er ist unhöflich.', 'Er spricht zu leise.'], 'Die Zeit ist um.')
L.dict('Takk, Hansen. Ordet går til Berg.', 'Danke, Hansen. Das Wort geht an Berg.')
L.dict('Vi tar én replikk før vi går videre.', 'Wir nehmen eine Replik, bevor wir weitermachen.')
L.dbuild('Du moderierst eine Elternversammlung zum Thema «Handyverbot in der Schule». Schreibe den Ablauf (8–10 Zeilen): Eröffnung, zwei Wortmeldungen, eine Unterbrechung wegen der Zeit, eine Replik und eine Zusammenfassung.',
         ['Velkommen til', 'Ordet er ditt', 'Tiden er ute', 'replikk', 'Hvis jeg skal oppsummere'],
         'Ordstyrer: Velkommen til foreldremøte om mobilforbud på skolen. Hvem vil begynne? Mor: Jeg ber om ordet. Ordstyrer: Værsågod, du har to minutter. Mor: Jeg støtter forbudet. Barna leker mer i friminuttene uten mobil. Ordstyrer: Takk. Ordet går til Jonas. Far: Jeg er uenig. Barna trenger mobilen for å kontakte oss, og dessuten … Ordstyrer: Jeg må avbryte deg der – tiden er ute. Ønsker noen en replikk? Mor: Kort replikk: Barna kan låne telefonen på kontoret. Ordstyrer: Hvis jeg skal oppsummere: Vi er enige om at barna skal være trygge, men uenige om mobilen. Takk for i kveld!',
         ['Alle Teile der Moderation.', 'Feste Wendungen korrekt.'])
L.speak('Takk, Kari. Ordet er ditt, Per – du har to minutter.', 'Danke, Kari. Du hast das Wort, Per – du hast zwei Minuten.')
L.save()

# ---------------- L02 Nuancierte Zustimmung und Ablehnung ----------------
L = Lesson('B2-M15-L02', 'Delvis enig: Standpunkte nuancieren',
           ['Grade der Zustimmung und Ablehnung präzise ausdrücken', 'Eine Position nuancieren statt nur Ja oder Nein zu sagen', 'Höflich und klar widersprechen'], 'B2-M15-L01')
L.rule('B2-nyansert-standpunkt', 'Nuancierte Standpunkte',
       ['Volle Zustimmung: Jeg er helt enig. – Der er vi enige. – Det kunne ikke vært sagt bedre.',
        'Teilweise Zustimmung: Jeg er delvis enig. – Jeg er langt på vei enig, men … – Jeg ser poenget ditt, men … – Til en viss grad har du rett.',
        'Nuancieren: Jeg vil gjerne nyansere det litt. – Det er ikke så enkelt. – Det kommer an på … – Det er både og.',
        'Höfliche Ablehnung: Jeg er ikke helt enig. – Jeg ser det litt annerledes. – Der må jeg si meg uenig.',
        'Klare Ablehnung: Jeg er helt uenig. – Der er vi grunnleggende uenige. – Det stemmer rett og slett ikke.',
        'Norweger formulieren Widerspruch oft weich (Jeg ser det litt annerledes). Ein direktes «Det er feil!» kann aggressiv wirken.'],
       table=(['Grad', 'Wendung'], [['100 %', 'Jeg er helt enig.'], ['ca. 70 %', 'Jeg er langt på vei enig, men …'], ['ca. 50 %', 'Jeg er delvis enig. / Det er både og.'], ['weich nein', 'Jeg ser det litt annerledes.'], ['klar nein', 'Der er vi grunnleggende uenige.']]),
       ex=[('Jeg er langt på vei enig, men jeg tror du undervurderer kostnadene.', 'Ich stimme weitgehend zu, aber ich glaube, du unterschätzt die Kosten.'),
           ('Det er ikke så svart-hvitt. Det kommer an på situasjonen.', 'Das ist nicht so schwarz-weiß. Es kommt auf die Situation an.'),
           ('Jeg ser det litt annerledes enn deg.', 'Ich sehe das etwas anders als du.')],
       mistakes=[('Jeg er delvis enig med deg i noe.', 'Jeg er delvis enig med deg.', 'Doppelt gemoppelt.'), ('Jeg har enig.', 'Jeg er enig.', 'være enig.')])
L.phrase('langt på vei', 'weitgehend', 'Jeg er langt på vei enig.', 'Ich stimme weitgehend zu.')
L.phrase('til en viss grad', 'bis zu einem gewissen Grad', 'Til en viss grad har du rett.', 'Bis zu einem gewissen Grad hast du recht.')
L.phrase('det kommer an på', 'es kommt darauf an', 'Det kommer an på prisen.', 'Es kommt auf den Preis an.')
L.phrase('både og', 'sowohl als auch', '– Er det bra eller dårlig? – Det er både og.', '– Ist es gut oder schlecht? – Sowohl als auch.')
L.phrase('rett og slett', 'schlicht und einfach', 'Det stemmer rett og slett ikke.', 'Das stimmt schlicht und einfach nicht.')
L.verb('nyansere', 'nuancieren, differenzieren', 'nyanserer', 'nyanserte', 'har nyansert', 'Jeg vil gjerne nyansere bildet.', 'Ich möchte das Bild gern differenzieren.')
L.verb('undervurdere', 'unterschätzen', 'undervurderer', 'undervurderte', 'har undervurdert', 'Ikke undervurder problemet.', 'Unterschätze das Problem nicht.')
L.verb('overdrive', 'übertreiben', 'overdriver', 'overdrev', 'har overdrevet', 'Nå overdriver du!', 'Jetzt übertreibst du!')
L.adj('grunnleggende', 'grundlegend', 'grunnleggende', 'grunnleggende', 'Vi er grunnleggende uenige.', 'Wir sind grundlegend anderer Meinung.')
L.adj('nyansert', 'differenziert', 'nyansert', 'nyanserte', 'Hun har et nyansert syn.', 'Sie hat eine differenzierte Sicht.')
L.examples([('Til en viss grad har du rett, men det gjelder ikke alle.', 'Bis zu einem gewissen Grad hast du recht, aber das gilt nicht für alle.'),
            ('Det er både og – noen ganger fungerer det, andre ganger ikke.', 'Sowohl als auch – manchmal funktioniert es, manchmal nicht.'),
            ('Der er vi grunnleggende uenige.', 'Da sind wir grundlegend anderer Meinung.'),
            ('Nå tror jeg du overdriver litt.', 'Jetzt, glaube ich, übertreibst du ein bisschen.'),
            ('Jeg vil gjerne nyansere det du sa.', 'Ich möchte das, was du gesagt hast, gern etwas differenzieren.')])
L.reading('Debatt: Hjemmekontor', [('Leder A: Hjemmekontor gjør folk mer produktive. Det viser flere studier.', 'Chef A: Homeoffice macht Menschen produktiver. Das zeigen mehrere Studien.'),
                                   ('Leder B: Jeg er langt på vei enig, men jeg vil nyansere det litt.', 'Chef B: Ich stimme weitgehend zu, aber ich möchte das etwas differenzieren.'),
                                   ('Det kommer an på typen arbeid. Konsentrert arbeid går bedre hjemme, men samarbeid går bedre på kontoret.', 'Es kommt auf die Art der Arbeit an. Konzentrierte Arbeit klappt besser zu Hause, aber Zusammenarbeit besser im Büro.'),
                                   ('Leder A: Til en viss grad har du rett. Men digitale møter fungerer også fint.', 'Chef A: Bis zu einem gewissen Grad hast du recht. Aber digitale Besprechungen funktionieren auch gut.'),
                                   ('Leder B: Der ser jeg det litt annerledes. Nye medarbeidere lærer mye av å sitte sammen med erfarne kolleger.', 'Chef B: Da sehe ich das etwas anders. Neue Mitarbeiter lernen viel davon, mit erfahrenen Kollegen zusammenzusitzen.')],
          [('Wie reagiert B auf die erste Aussage?', ['Weitgehend zustimmend, aber differenzierend', 'Vollständig ablehnend', 'Vollständig zustimmend'], 'Weitgehend zustimmend, aber differenzierend'),
           ('Was klappt laut B besser im Büro?', ['Zusammenarbeit', 'Konzentrierte Arbeit', 'Pausen'], 'Zusammenarbeit'),
           ('Wer profitiert laut B vom Büro?', ['Neue Mitarbeiter', 'Chefs', 'Kunden'], 'Neue Mitarbeiter')])
L.cw('Jeg er ___ på vei enig.', 'Ich stimme weitgehend zu.', ['langt', 'lang', 'lenge'], 'langt', 'B2-nyansert-standpunkt')
L.cw('Til en viss ___ har du rett.', 'Bis zu einem gewissen Grad hast du recht.', ['grad', 'grade', 'gang'], 'grad', 'B2-nyansert-standpunkt')
L.cw('Det kommer ___ på prisen.', 'Es kommt auf den Preis an.', ['an', 'opp', 'inn'], 'an', 'B2-nyansert-standpunkt')
L.cw('Der er vi ___ uenige.', 'Da sind wir grundlegend anderer Meinung.', ['grunnleggende', 'grunnlegg', 'grunnlagt'], 'grunnleggende', 'B2-nyansert-standpunkt')
L.cw('Nå ___ du!', 'Jetzt übertreibst du!', ['overdriver', 'overdrev', 'overdrive'], 'overdriver', 'B2-nyansert-standpunkt')
L.cw('Det stemmer rett og ___ ikke.', 'Das stimmt schlicht und einfach nicht.', ['slett', 'slet', 'slik'], 'slett', 'B2-nyansert-standpunkt')
L.pick('Welche Antwort ist die weichste Ablehnung?', ['Jeg ser det litt annerledes.', 'Det er feil.', 'Der er vi grunnleggende uenige.'], 'Jeg ser det litt annerledes.', prompt='Grad', rule='B2-nyansert-standpunkt')
L.pick('Was bedeutet «Det er både og»?', ['Es stimmt teilweise.', 'Es ist völlig falsch.', 'Es ist ganz sicher.'], 'Es stimmt teilweise.', prompt='Bedeutung', rule='B2-nyansert-standpunkt')
L.cont('Alle unge er avhengige av mobilen.', 'Alle Jungen sind vom Handy abhängig.', ['Nå tror jeg du overdriver litt.', 'Der kunne ikke vært sagt bedre.', 'Ordet er ditt.'], 'Nå tror jeg du overdriver litt.', rule='B2-nyansert-standpunkt')
L.cont('Er sosiale medier bra eller dårlige for barn?', 'Sind soziale Medien gut oder schlecht für Kinder?', ['Det er både og. Det kommer an på bruken.', 'Jeg har enig.', 'Tiden er ute.'], 'Det er både og. Det kommer an på bruken.', rule='B2-nyansert-standpunkt')
L.fix('Jeg har delvis enig.', 'Jeg er delvis enig.', 'form', 'være enig.', 'B2-nyansert-standpunkt')
L.fix('Det kommer på an prisen.', 'Det kommer an på prisen.', 'order', 'komme an på.', 'B2-nyansert-standpunkt')
L.fix('Jeg er lang på vei enig.', 'Jeg er langt på vei enig.', 'form', 'langt på vei.', 'B2-nyansert-standpunkt')
L.tno('Ich sehe das etwas anders.', ['Jeg ser det litt annerledes.'], 'B2-nyansert-standpunkt')
L.tno('Unterschätze das Problem nicht.', ['Ikke undervurder problemet.'], 'B2-nyansert-standpunkt')
L.tno('Es kommt auf die Situation an.', ['Det kommer an på situasjonen.'], 'B2-nyansert-standpunkt')
L.tde('Jeg er langt på vei enig, men jeg tror du undervurderer kostnadene.', ['Ich stimme weitgehend zu, aber ich glaube, du unterschätzt die Kosten.', 'Ich bin weitgehend einverstanden, aber ich glaube, du unterschätzt die Kosten.'], 'B2-nyansert-standpunkt')
L.word_in('weitgehend', 'langt på vei', None, 'B2-nyansert-standpunkt')
L.word_in('übertreiben', 'overdrive', None, 'B2-nyansert-standpunkt')
L.word_in('differenziert', 'nyansert', None, 'B2-nyansert-standpunkt')
L.listen('Wie antwortet Chef B zuerst?', 'Jeg er langt på vei enig, men jeg vil nyansere det litt.', ['Weitgehend einverstanden, aber differenzierend', 'Völlig dagegen', 'Ohne Meinung'], 'Weitgehend einverstanden, aber differenzierend')
L.listen('Worauf kommt es laut B an?', 'Det kommer an på typen arbeid.', ['Auf die Art der Arbeit', 'Auf das Gehalt', 'Auf das Wetter'], 'Auf die Art der Arbeit')
L.dict('Til en viss grad har du rett, men det gjelder ikke alle.', 'Bis zu einem gewissen Grad hast du recht, aber das gilt nicht für alle.')
L.dict('Jeg ser det litt annerledes enn deg.', 'Ich sehe das etwas anders als du.')
L.open('Reagiere auf diese fünf Aussagen jeweils mit einem anderen Grad der Zustimmung (helt enig, langt på vei enig, delvis/både og, litt annerledes, grunnleggende uenig) und einer Begründung: 1. Alle burde sykle til jobben. 2. Norsk er et lett språk. 3. Barn bør ikke ha mobil før de er tolv. 4. Det er for dyrt å bo i Oslo. 5. Vinteren er den beste årstiden.',
       ['helt enig', 'langt på vei', 'både og', 'litt annerledes', 'grunnleggende uenig'],
       '1. Jeg er langt på vei enig, men det kommer an på hvor langt man har til jobben. 2. Det er både og: Grammatikken er lett, men uttalen er vanskelig. 3. Jeg er helt enig – de trenger tid til å leke. 4. Der er jeg helt enig; husprisene er altfor høye. 5. Jeg ser det litt annerledes. Jeg synes våren er best, fordi lyset kommer tilbake.',
       ['Fünf verschiedene Grade.', 'Begründungen.'])
L.speak('Jeg er langt på vei enig, men det kommer an på situasjonen.', 'Ich stimme weitgehend zu, aber es kommt auf die Situation an.')
L.save()

# ---------------- L03 Nachfragen und konfrontieren ----------------
L = Lesson('B2-M15-L03', 'Hva mener du konkret? Nachfragen in Debatten',
           ['Präzisierende Nachfragen stellen', 'Ausweichende Antworten erkennen und ansprechen', 'Konsequenzen einer Aussage aufzeigen («Betyr det at …?»)'], 'B2-M15-L02')
L.rule('B2-oppfolging', 'Nachfragen und Konfrontieren',
       ['Präzisieren lassen: Hva mener du konkret med …? – Kan du utdype det? – Kan du gi et eksempel? – Hva legger du i ordet …?',
        'Konsequenz aufzeigen: Betyr det at …? – Så hvis jeg forstår deg riktig, mener du at …? – Hva blir konsekvensen av det?',
        'Ausweichen ansprechen: Du svarte ikke på spørsmålet. – Jeg spurte om …, ikke om … – La meg gjenta spørsmålet.',
        'Belege einfordern: Hvor har du de tallene fra? – Hva bygger du det på?',
        'Höflich bleiben: Nachfragen sind in norwegischen Debatten normal und kein Angriff. Ein ruhiger Ton wirkt stärker als ein lauter.'],
       table=(['Ziel', 'Frage'], [['präzisieren', 'Hva mener du konkret med …?'], ['vertiefen', 'Kan du utdype det?'], ['Konsequenz', 'Betyr det at …?'], ['zusammenfassen', 'Hvis jeg forstår deg riktig …'], ['Ausweichen', 'Du svarte ikke på spørsmålet.'], ['Beleg', 'Hva bygger du det på?']]),
       ex=[('Du snakker om «store kutt». Hva mener du konkret?', 'Du sprichst von «großen Kürzungen». Was meinst du konkret?'),
           ('Betyr det at skolen må stenge?', 'Heißt das, dass die Schule schließen muss?'),
           ('Med respekt: Du svarte ikke på spørsmålet.', 'Bei allem Respekt: Du hast die Frage nicht beantwortet.')],
       mistakes=[('Hva mener du konkret om?', 'Hva mener du konkret med det?', 'mene med (meinen mit).'), ('Kan du utdype om det?', 'Kan du utdype det?', 'utdype + Objekt.')])
L.verb('utdype', 'vertiefen, näher erläutern', 'utdyper', 'utdypet', 'har utdypet', 'Kan du utdype det?', 'Kannst du das näher erläutern?')
L.verb('presisere', 'präzisieren', 'presiserer', 'presiserte', 'har presisert', 'La meg presisere hva jeg mener.', 'Lass mich präzisieren, was ich meine.')
L.verb('unnvike', 'ausweichen', 'unnviker', 'unnvek', 'har unnveket', 'Politikeren unnvek spørsmålet.', 'Der Politiker wich der Frage aus.')
L.verb('bygge på', 'sich stützen auf', 'bygger på', 'bygde på', 'har bygd på', 'Hva bygger du det på?', 'Worauf stützt du das?')
L.verb('gjenta', 'wiederholen', 'gjentar', 'gjentok', 'har gjentatt', 'La meg gjenta spørsmålet.', 'Lass mich die Frage wiederholen.')
L.noun('konsekvens', 'm', 'Konsequenz, Folge', 'konsekvensen', 'konsekvenser', 'konsekvensene', 'Hva blir konsekvensen?', 'Was ist die Folge?')
L.noun('kutt', 'n', 'Kürzung', 'kuttet', 'kutt', 'kuttene', 'Det blir kutt i budsjettet.', 'Es gibt Kürzungen im Haushalt.')
L.adj('konkret', 'konkret', 'konkret', 'konkrete', 'Gi et konkret eksempel.', 'Gib ein konkretes Beispiel.')
L.adj('vag', 'vage, unklar', 'vagt', 'vage', 'Svaret var veldig vagt.', 'Die Antwort war sehr vage.')
L.phrase('med respekt', 'bei allem Respekt', 'Med respekt, det stemmer ikke.', 'Bei allem Respekt, das stimmt nicht.')
L.examples([('Hva legger du i ordet «rettferdig»?', 'Was verstehst du unter dem Wort «gerecht»?'),
            ('Så hvis jeg forstår deg riktig, vil du øke skatten?', 'Wenn ich dich richtig verstehe, willst du also die Steuern erhöhen?'),
            ('Hvor har du de tallene fra?', 'Woher hast du diese Zahlen?'),
            ('Jeg spurte om prisen, ikke om kvaliteten.', 'Ich habe nach dem Preis gefragt, nicht nach der Qualität.'),
            ('Svaret hans var så vagt at ingen ble klokere.', 'Seine Antwort war so vage, dass niemand schlauer wurde.')])
L.reading('Intervju i Dagsnytt 18', [('Journalist: Statsråden sier at regjeringen vil «styrke helsevesenet». Hva betyr det konkret?', 'Journalistin: Die Ministerin sagt, die Regierung wolle «das Gesundheitswesen stärken». Was bedeutet das konkret?'),
                                      ('Statsråd: Vi skal jobbe for et godt og trygt helsevesen for alle.', 'Ministerin: Wir werden für ein gutes und sicheres Gesundheitswesen für alle arbeiten.'),
                                      ('Journalist: Med respekt, du svarte ikke på spørsmålet. Blir det flere sykepleiere?', 'Journalistin: Bei allem Respekt, Sie haben die Frage nicht beantwortet. Gibt es mehr Pflegekräfte?'),
                                      ('Statsråd: Vi har satt av 500 millioner til nye stillinger.', 'Ministerin: Wir haben 500 Millionen für neue Stellen vorgesehen.'),
                                      ('Journalist: Betyr det at alle sykehus får flere ansatte?', 'Journalistin: Heißt das, dass alle Krankenhäuser mehr Personal bekommen?'),
                                      ('Statsråd: Det betyr at sykehusene med størst behov prioriteres.', 'Ministerin: Das bedeutet, dass die Krankenhäuser mit dem größten Bedarf Vorrang haben.')],
          [('Warum hakt die Journalistin nach?', ['Die erste Antwort war vage.', 'Die Ministerin war unhöflich.', 'Die Zeit war um.'], 'Die erste Antwort war vage.'),
           ('Wie viel Geld ist vorgesehen?', ['500 Millionen', '50 Millionen', '5 Milliarden'], '500 Millionen'),
           ('Bekommen alle Krankenhäuser mehr Personal?', ['Nein, die mit dem größten Bedarf zuerst', 'Ja, alle', 'Nein, keines'], 'Nein, die mit dem größten Bedarf zuerst')])
L.cw('Hva mener du konkret ___ det?', 'Was meinst du konkret damit?', ['med', 'om', 'på'], 'med', 'B2-oppfolging')
L.cw('Kan du ___ det?', 'Kannst du das näher erläutern?', ['utdype', 'utdypet', 'dype ut'], 'utdype', 'B2-oppfolging')
L.cw('Du svarte ikke på ___.', 'Du hast die Frage nicht beantwortet.', ['spørsmålet', 'spørsmål', 'spørre'], 'spørsmålet', 'B2-oppfolging')
L.cw('Hva bygger du det ___?', 'Worauf stützt du das?', ['på', 'om', 'med'], 'på', 'B2-oppfolging')
L.cw('___ det at skolen må stenge?', 'Heißt das, dass die Schule schließen muss?', ['Betyr', 'Mener', 'Sier'], 'Betyr', 'B2-oppfolging')
L.cw('Svaret var veldig ___.', 'Die Antwort war sehr vage.', ['vagt', 'vag', 'vage'], 'vagt', 'B2-oppfolging')
L.cont('Vi skal jobbe for en bedre fremtid for alle.', 'Wir werden für eine bessere Zukunft für alle arbeiten.', ['Hva betyr det konkret?', 'Takk, det var et klart svar.', 'Ordet er ditt.'], 'Hva betyr det konkret?', rule='B2-oppfolging')
L.cont('Ifølge tallene har kriminaliteten økt med 50 prosent.', 'Laut den Zahlen ist die Kriminalität um 50 Prozent gestiegen.', ['Hvor har du de tallene fra?', 'Der er vi helt enige.', 'Tiden er ute.'], 'Hvor har du de tallene fra?', rule='B2-oppfolging')
L.pick('Welche Frage zeigt eine Konsequenz auf?', ['Betyr det at prisene går opp?', 'Hva heter du?', 'Kan du snakke høyere?'], 'Betyr det at prisene går opp?', prompt='Funktion', rule='B2-oppfolging')
L.fix('Hva mener du konkret om det?', 'Hva mener du konkret med det?', 'preposition', 'mene med.', 'B2-oppfolging')
L.fix('Kan du utdype om det?', 'Kan du utdype det?', 'extra', 'utdype + Objekt.', 'B2-oppfolging')
L.fix('Hvor har du de tall fra?', 'Hvor har du de tallene fra?', 'form', 'de + bestimmte Form.', 'B2-oppfolging')
L.tno('Was verstehst du unter dem Wort «gerecht»?', ['Hva legger du i ordet «rettferdig»?', 'Hva legger du i ordet rettferdig?'], 'B2-oppfolging')
L.tno('Wenn ich dich richtig verstehe, willst du also die Steuern erhöhen?', ['Så hvis jeg forstår deg riktig, vil du øke skatten?', 'Hvis jeg forstår deg riktig, vil du øke skatten?'], 'B2-oppfolging')
L.tno('Der Politiker wich der Frage aus.', ['Politikeren unnvek spørsmålet.', 'Politikeren svarte ikke på spørsmålet.'], 'B2-oppfolging')
L.tde('Med respekt, du svarte ikke på spørsmålet.', ['Bei allem Respekt, du hast die Frage nicht beantwortet.', 'Bei allem Respekt, Sie haben die Frage nicht beantwortet.'], 'B2-oppfolging')
L.word_in('präzisieren', 'presisere', None, 'B2-oppfolging')
L.word_in('ausweichen', 'unnvike', None, 'B2-oppfolging')
L.word_in('Kürzung', 'kutt', None, 'B2-oppfolging')
L.listen('Was will die Journalistin wissen?', 'Blir det flere sykepleiere?', ['Ob es mehr Pflegekräfte gibt', 'Wann die Wahl ist', 'Wie viel ein Arzt verdient'], 'Ob es mehr Pflegekräfte gibt')
L.listen('Wer hat Vorrang?', 'Sykehusene med størst behov prioriteres.', ['Krankenhäuser mit dem größten Bedarf', 'Große Krankenhäuser', 'Private Kliniken'], 'Krankenhäuser mit dem größten Bedarf')
L.dict('Du snakker om store kutt. Hva mener du konkret?', 'Du sprichst von großen Kürzungen. Was meinst du konkret?')
L.dict('Betyr det at alle sykehus får flere ansatte?', 'Heißt das, dass alle Krankenhäuser mehr Personal bekommen?')
L.dbuild('Schreibe ein kurzes Radiointerview (8–10 Zeilen) mit einem Bürgermeister, der vage antwortet. Der Journalist fragt mindestens viermal nach (konkret, utdype, Betyr det at …, Du svarte ikke på spørsmålet, Hva bygger du det på?).',
         ['Hva mener du konkret', 'Kan du utdype', 'Betyr det at', 'Du svarte ikke på spørsmålet', 'Hva bygger du det på'],
         'J: Ordfører, dere vil «utvikle sentrum». Hva mener du konkret? O: Vi vil skape et levende sentrum for alle. J: Med respekt, du svarte ikke på spørsmålet. Hva skal bygges? O: Vi planlegger et nytt kulturhus. J: Kan du utdype det? Hvor stort blir det, og hva koster det? O: Det blir på 5000 kvadratmeter og koster rundt 400 millioner. J: Betyr det at skatten går opp? O: Nei, vi får statlige midler. J: Hva bygger du det på? O: Vi har fått et foreløpig tilsagn fra departementet.',
         ['Vier Nachfragen.', 'Realistischer Interviewstil.'])
L.speak('Med respekt, du svarte ikke på spørsmålet. Hva mener du konkret?', 'Bei allem Respekt, du hast die Frage nicht beantwortet. Was meinst du konkret?')
L.save()
