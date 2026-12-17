import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Argumente aufbauen ----------------
L = Lesson('B2-M14-L01', 'Påstand, begrunnelse, eksempel',
           ['Ein Argument aus Behauptung, Begründung und Beispiel aufbauen', 'Argumente mit Strukturwörtern ordnen und gewichten', 'Einen argumentativen Absatz klar gliedern'], 'B2-M13-L03')
L.rule('B2-argumentstruktur', 'Aufbau eines Arguments',
       ['Ein gutes Argument hat drei Teile: Påstand (Behauptung) – Begrunnelse (Begründung) – Eksempel / belegg (Beispiel, Beleg).',
        'Påstand: Jeg mener at … / Det er klart at … – Begrunnelse: fordi …, ettersom …, grunnen er at … – Eksempel: For eksempel …, Et eksempel på dette er …, Ifølge SSB …',
        'Reihenfolge: For det første … For det andre … For det tredje … – Dessuten … / I tillegg … – Ikke minst … (nicht zuletzt) – Det viktigste argumentet er …',
        'Gewichten: Et sterkt argument er … – Et annet poeng er … – Det tyngste argumentet er … (das gewichtigste)',
        'Abschluss: Alt i alt … / Avslutningsvis vil jeg si at … / Derfor mener jeg at …'],
       table=(['Teil', 'Formulierungen'], [['Behauptung', 'Jeg mener at … / Det er tydelig at …'], ['Begründung', 'fordi … / Grunnen er at …'], ['Beispiel', 'For eksempel … / Et eksempel på dette er …'], ['Reihung', 'For det første … / For det andre … / Dessuten …'], ['Gewichtung', 'Ikke minst … / Det tyngste argumentet er …'], ['Schluss', 'Alt i alt … / Avslutningsvis …']]),
       ex=[('Jeg mener at byen bør bli bilfri, fordi luften blir renere. Et eksempel på dette er Oslo sentrum.', 'Ich finde, dass die Stadt autofrei werden sollte, weil die Luft sauberer wird. Ein Beispiel dafür ist die Osloer Innenstadt.'),
           ('For det første er det billigere. For det andre er det bedre for miljøet.', 'Erstens ist es billiger. Zweitens ist es besser für die Umwelt.'),
           ('Ikke minst sparer vi mye tid.', 'Nicht zuletzt sparen wir viel Zeit.')],
       mistakes=[('For det første, det er billig.', 'For det første er det billig.', 'Nach Einleitung: Inversion.'), ('Jeg mener at det er bra. Punktum.', 'Jeg mener at det er bra, fordi …', 'Behauptung braucht Begründung.')])
L.noun('påstand', 'm', 'Behauptung', 'påstanden', 'påstander', 'påstandene', 'Det er en påstand uten bevis.', 'Das ist eine Behauptung ohne Beweis.')
L.noun('begrunnelse', 'm', 'Begründung', 'begrunnelsen', 'begrunnelser', 'begrunnelsene', 'Hva er begrunnelsen din?', 'Was ist deine Begründung?')
L.noun('belegg', 'n', 'Beleg', 'belegget', 'belegg', 'beleggene', 'Har du belegg for det?', 'Hast du einen Beleg dafür?')
L.noun('poeng', 'n', 'Punkt, Pointe', 'poenget', 'poeng', 'poengene', 'Det er et godt poeng.', 'Das ist ein guter Punkt.')
L.noun('bevis', 'n', 'Beweis', 'beviset', 'bevis', 'bevisene', 'Politiet mangler bevis.', 'Der Polizei fehlen Beweise.')
L.verb('begrunne', 'begründen', 'begrunner', 'begrunnet', 'har begrunnet', 'Du må begrunne svaret ditt.', 'Du musst deine Antwort begründen.')
L.verb('underbygge', 'untermauern', 'underbygger', 'underbygde', 'har underbygd', 'Hun underbygde påstanden med tall.', 'Sie untermauerte die Behauptung mit Zahlen.')
L.adj('tung', 'schwer, gewichtig', 'tungt', 'tunge', 'Det tyngste argumentet er prisen.', 'Das gewichtigste Argument ist der Preis.', comp='tyngre', sup='tyngst')
L.phrase('ikke minst', 'nicht zuletzt', 'Ikke minst er det billigere.', 'Nicht zuletzt ist es billiger.')
L.phrase('for det første', 'erstens', 'For det første er det for dyrt.', 'Erstens ist es zu teuer.')
L.examples([('Hva er belegget for denne påstanden?', 'Was ist der Beleg für diese Behauptung?'),
            ('Et annet poeng er at mange mangler tid.', 'Ein weiterer Punkt ist, dass vielen die Zeit fehlt.'),
            ('Ifølge SSB har antall elbiler økt kraftig.', 'Laut Statistik Norwegen ist die Zahl der E-Autos stark gestiegen.'),
            ('Det tyngste argumentet mot forslaget er kostnaden.', 'Das gewichtigste Argument gegen den Vorschlag sind die Kosten.'),
            ('Avslutningsvis vil jeg si at fordelene er større enn ulempene.', 'Abschließend möchte ich sagen, dass die Vorteile größer sind als die Nachteile.')])
L.reading('Fire dagers arbeidsuke?', [('Jeg mener at Norge bør innføre fire dagers arbeidsuke.', 'Ich finde, dass Norwegen die Vier-Tage-Woche einführen sollte.'),
                                       ('For det første blir folk mer produktive når de er uthvilte. Et forsøk på Island viste at produktiviteten holdt seg eller økte.', 'Erstens werden Menschen produktiver, wenn sie ausgeruht sind. Ein Versuch in Island zeigte, dass die Produktivität gleich blieb oder stieg.'),
                                       ('For det andre får foreldre mer tid med barna sine.', 'Zweitens haben Eltern mehr Zeit mit ihren Kindern.'),
                                       ('Ikke minst kan færre arbeidsdager redusere sykefraværet, som koster samfunnet milliarder hvert år.', 'Nicht zuletzt können weniger Arbeitstage den Krankenstand senken, der die Gesellschaft jedes Jahr Milliarden kostet.'),
                                       ('Alt i alt tror jeg at både arbeidstakere og arbeidsgivere vil tjene på en kortere uke.', 'Alles in allem glaube ich, dass sowohl Arbeitnehmer als auch Arbeitgeber von einer kürzeren Woche profitieren.')],
          [('Welcher Beleg wird genannt?', ['Ein Versuch in Island', 'Eine Studie aus Schweden', 'Eine Umfrage in Oslo'], 'Ein Versuch in Island'),
           ('Was ist das zweite Argument?', ['Mehr Zeit für Kinder', 'Weniger Verkehr', 'Höhere Löhne'], 'Mehr Zeit für Kinder'),
           ('Was kostet die Gesellschaft Milliarden?', ['Der Krankenstand', 'Die Kinderbetreuung', 'Die Überstunden'], 'Der Krankenstand')])
L.cw('For det første ___ det billigere.', 'Erstens ist es billiger.', ['er', 'det er', 'være'], 'er', 'B2-argumentstruktur')
L.cw('Har du ___ for det?', 'Hast du einen Beleg dafür?', ['belegg', 'begrunn', 'påstå'], 'belegg', 'B2-argumentstruktur')
L.cw('Du må ___ svaret ditt.', 'Du musst deine Antwort begründen.', ['begrunne', 'begrunnelse', 'grunne'], 'begrunne', 'B2-argumentstruktur')
L.cw('___ minst sparer vi tid.', 'Nicht zuletzt sparen wir Zeit.', ['Ikke', 'Ingen', 'Aldri'], 'Ikke', 'B2-argumentstruktur')
L.cw('Det ___ argumentet er prisen.', 'Das gewichtigste Argument ist der Preis.', ['tyngste', 'tungeste', 'tyngre'], 'tyngste', 'B2-argumentstruktur')
L.cw('Det er et godt ___.', 'Das ist ein guter Punkt.', ['poeng', 'punktum', 'point'], 'poeng', 'B2-argumentstruktur')
L.pick('Welcher Teil fehlt in: «Jeg mener at skolemat er viktig. For eksempel spiser mange barn ikke frokost.»?', ['Die Begründung', 'Die Behauptung', 'Das Beispiel'], 'Die Begründung', prompt='Struktur', rule='B2-argumentstruktur')
L.pick('Was ist ein Beleg?', ['Ifølge SSB røyker 8 prosent daglig.', 'Jeg synes røyking er ekkelt.', 'Alle vet at røyking er farlig.'], 'Ifølge SSB røyker 8 prosent daglig.', prompt='Beleg', rule='B2-argumentstruktur')
L.build('Erstens ist es zu teuer.', 'For det første er det for dyrt .', ['det er'], 'B2-argumentstruktur')
L.build('Ein Beispiel dafür ist Bergen.', 'Et eksempel på dette er Bergen .', ['for', 'av'], 'B2-argumentstruktur')
L.fix('For det andre, det er bedre for miljøet.', 'For det andre er det bedre for miljøet.', 'order', 'Inversion nach Einleitung.', 'B2-argumentstruktur')
L.fix('Ikke minst, vi sparer penger.', 'Ikke minst sparer vi penger.', 'order', 'Inversion nach Einleitung.', 'B2-argumentstruktur')
L.fix('Et eksempel av dette er Island.', 'Et eksempel på dette er Island.', 'preposition', 'eksempel på.', 'B2-argumentstruktur')
L.tno('Was ist deine Begründung?', ['Hva er begrunnelsen din?', 'Hva er din begrunnelse?'], 'B2-argumentstruktur')
L.tno('Nicht zuletzt ist es besser für die Umwelt.', ['Ikke minst er det bedre for miljøet.'], 'B2-argumentstruktur')
L.tno('Sie untermauerte die Behauptung mit Zahlen.', ['Hun underbygde påstanden med tall.', 'Hun underbygget påstanden med tall.'], 'B2-argumentstruktur')
L.tde('Avslutningsvis vil jeg si at fordelene er større enn ulempene.', ['Abschließend möchte ich sagen, dass die Vorteile größer sind als die Nachteile.'], 'B2-argumentstruktur')
L.word_in('Behauptung', 'påstand', None, 'B2-argumentstruktur')
L.word_in('Beweis', 'bevis', None, 'B2-argumentstruktur')
L.word_in('untermauern', 'underbygge', None, 'B2-argumentstruktur')
L.listen('Wofür argumentiert der Text?', 'Jeg mener at Norge bør innføre fire dagers arbeidsuke.', ['Für die Vier-Tage-Woche', 'Für mehr Urlaub', 'Für längere Arbeitstage'], 'Für die Vier-Tage-Woche')
L.listen('Was zeigte der Versuch?', 'Et forsøk på Island viste at produktiviteten holdt seg eller økte.', ['Die Produktivität blieb gleich oder stieg.', 'Die Produktivität sank.', 'Es gab keinen Effekt.'], 'Die Produktivität blieb gleich oder stieg.')
L.dict('For det første blir folk mer produktive.', 'Erstens werden die Leute produktiver.')
L.dict('Det tyngste argumentet mot forslaget er kostnaden.', 'Das gewichtigste Argument gegen den Vorschlag sind die Kosten.')
L.essay('Sollte Schulessen in Norwegen kostenlos sein? Schreibe einen argumentativen Text (100–130 Wörter) mit Einleitung, drei Argumenten (je Behauptung, Begründung, Beispiel/Beleg) und Schluss.',
        ['Jeg mener at', 'For det første', 'fordi', 'Et eksempel på dette er', 'Ikke minst', 'Alt i alt'],
        'I Norge har elevene matpakke, men mange land har gratis skolemat. Jeg mener at Norge også bør innføre det. For det første lærer barn bedre når de er mette, fordi hjernen trenger energi. Et eksempel på dette er Finland, der elevene får varm lunsj hver dag og gjør det godt i internasjonale tester. For det andre gjør gratis skolemat skolen mer rettferdig, ettersom ikke alle familier har råd til sunn mat. Ikke minst kan felles måltider styrke fellesskapet i klassen. Det koster riktignok mye, men det er en investering i fremtiden. Alt i alt er fordelene større enn kostnadene.',
        ['Klare Struktur.', 'Drei vollständige Argumente.', 'Strukturwörter mit Inversion.'], minWords=100)
L.speak('For det første er det billigere, og ikke minst er det bedre for miljøet.', 'Erstens ist es billiger, und nicht zuletzt ist es besser für die Umwelt.')
L.save()

# ---------------- L02 Einräumen und widerlegen ----------------
L = Lesson('B2-M14-L02', 'Riktignok … men: Gegenargumente aufgreifen',
           ['Gegenargumente einräumen und widerlegen', 'Konzessive Ausdrücke (riktignok, selv om, til tross for) sicher verwenden', 'Ausgewogen und überzeugend argumentieren'], 'B2-M14-L01')
L.rule('B2-innrømmelse', 'Einräumen und Widerlegen',
       ['Wer ein Gegenargument zuerst einräumt und dann widerlegt, wirkt fair und überzeugend.',
        'Einräumen: riktignok … men (zwar … aber): Det er riktignok dyrt, men det lønner seg. – Det er sant at … men … – Man kan hevde at … – Noen vil kanskje si at …',
        'Widerlegen: men – likevel – på den annen side – derimot – det betyr ikke at … – Dette argumentet holder ikke, fordi …',
        'Konzessive Konjunktionen: selv om (obwohl) + Nebensatz: Selv om det er dyrt, bør vi gjøre det. – til tross for (trotz) + Substantiv: Til tross for prisen kjøpte vi det.',
        'Achtung Wortstellung: «riktignok» steht im Mittelfeld wie ikke: Det er riktignok dyrt. Am Satzanfang: Riktignok er det dyrt, men …'],
       table=(['Funktion', 'Ausdruck', 'Beispiel'], [['einräumen', 'riktignok … men', 'Det er riktignok dyrt, men …'], ['einräumen', 'Det er sant at …', 'Det er sant at det tar tid.'], ['Gegenposition', 'Noen vil si at …', 'Noen vil si at det er urealistisk.'], ['widerlegen', 'Det betyr ikke at …', 'Det betyr ikke at det er umulig.'], ['obwohl', 'selv om', 'Selv om det regner, går vi.'], ['trotz', 'til tross for', 'Til tross for regnet gikk vi.']]),
       ex=[('Elbiler er riktignok dyre, men de er billige i drift.', 'E-Autos sind zwar teuer, aber im Betrieb günstig.'),
           ('Noen vil si at bompenger rammer de fattige. Det betyr likevel ikke at vi bør fjerne dem.', 'Manche werden sagen, dass Mautgebühren die Armen treffen. Das heißt aber nicht, dass wir sie abschaffen sollten.'),
           ('Til tross for kritikken gikk prosjektet videre.', 'Trotz der Kritik wurde das Projekt fortgesetzt.')],
       mistakes=[('Til tross for at det regner. (ohne Hauptsatz)', 'Til tross for at det regner, går vi ut.', 'Hauptsatz fehlt.'), ('Selv om det er dyrt, vi kjøper det.', 'Selv om det er dyrt, kjøper vi det.', 'Hauptsatz nach Nebensatz: Inversion.'), ('Til tross for det regner …', 'Til tross for at det regner …', 'til tross for + at + Satz.')])
L.word('riktignok', 'zwar', 'adv', 'Det er riktignok langt, men vakkert.', 'Es ist zwar weit, aber schön.')
L.word('derimot', 'dagegen, hingegen', 'adv', 'Han liker kaffe. Hun derimot drikker te.', 'Er mag Kaffee. Sie hingegen trinkt Tee.')
L.phrase('til tross for', 'trotz', 'Til tross for været dro vi på tur.', 'Trotz des Wetters machten wir eine Tour.')
L.phrase('på den annen side', 'andererseits', 'På den annen side er det dyrt.', 'Andererseits ist es teuer.')
L.phrase('det betyr ikke at', 'das heißt nicht, dass', 'Det betyr ikke at det er umulig.', 'Das heißt nicht, dass es unmöglich ist.')
L.verb('innrømme', 'zugeben, einräumen', 'innrømmer', 'innrømmet', 'har innrømmet', 'Jeg må innrømme at du har et poeng.', 'Ich muss zugeben, dass du einen Punkt hast.')
L.verb('motbevise', 'widerlegen', 'motbeviser', 'motbeviste', 'har motbevist', 'Studien motbeviste teorien.', 'Die Studie widerlegte die Theorie.')
L.verb('ramme', 'treffen (negativ)', 'rammer', 'rammet', 'har rammet', 'Krisen rammer de svakeste.', 'Die Krise trifft die Schwächsten.')
L.noun('motargument', 'n', 'Gegenargument', 'motargumentet', 'motargumenter', 'motargumentene', 'Hva er ditt motargument?', 'Was ist dein Gegenargument?')
L.phrase('bompenger', 'Mautgebühren', 'Bompengene har økt.', 'Die Mautgebühren sind gestiegen.')
L.examples([('Jeg må innrømme at motargumentet ditt er godt.', 'Ich muss zugeben, dass dein Gegenargument gut ist.'),
            ('Selv om forslaget er dyrt, vil det spare penger på sikt.', 'Obwohl der Vorschlag teuer ist, wird er langfristig Geld sparen.'),
            ('Byen har riktignok mange problemer, men den har også mange muligheter.', 'Die Stadt hat zwar viele Probleme, aber sie hat auch viele Möglichkeiten.'),
            ('I Oslo øker prisene. I distriktene derimot står de stille.', 'In Oslo steigen die Preise. In den ländlichen Gebieten dagegen stagnieren sie.'),
            ('Det er sant at det tar tid, men det er verdt det.', 'Es stimmt, dass es Zeit braucht, aber es lohnt sich.')])
L.dialog('Debatt om bompenger', 'Zwei Politiker diskutieren im Radio.', ('Hansen', 'Berg'), [
    ('A', 'Bompenger rammer de som har dårligst råd. Det er urettferdig.', 'Mautgebühren treffen die, die am wenigsten Geld haben. Das ist ungerecht.'),
    ('B', 'Det er riktignok et poeng. Men uten bompenger får vi ikke bygd nye veier.', 'Das ist zwar ein Punkt. Aber ohne Mautgebühren können wir keine neuen Straßen bauen.'),
    ('A', 'Selv om veiene trengs, kan staten betale dem over skatten.', 'Auch wenn die Straßen nötig sind, kann der Staat sie über die Steuer bezahlen.'),
    ('B', 'Det er sant at det er mulig. Det betyr likevel ikke at det er klokt. Bompenger reduserer også trafikken.', 'Es stimmt, dass das möglich ist. Das heißt aber nicht, dass es klug ist. Mautgebühren reduzieren auch den Verkehr.'),
    ('A', 'Til tross for bompengene har trafikken økt i mange byer.', 'Trotz der Mautgebühren ist der Verkehr in vielen Städten gestiegen.'),
    ('B', 'Den har økt mindre enn den ellers ville gjort.', 'Er ist weniger gestiegen, als er es sonst getan hätte.')])
L.cw('Det er ___ dyrt, men det lønner seg.', 'Es ist zwar teuer, aber es lohnt sich.', ['riktignok', 'derimot', 'til tross'], 'riktignok', 'B2-innrømmelse')
L.cw('___ for regnet gikk vi ut.', 'Trotz des Regens gingen wir hinaus.', ['Til tross', 'Selv om', 'Riktignok'], 'Til tross', 'B2-innrømmelse')
L.cw('Selv om det er dyrt, ___ vi det.', 'Obwohl es teuer ist, kaufen wir es.', ['kjøper', 'vi kjøper', 'kjøpe'], 'kjøper', 'B2-innrømmelse')
L.cw('Han liker kaffe. Hun ___ drikker te.', 'Er mag Kaffee. Sie hingegen trinkt Tee.', ['derimot', 'riktignok', 'selv om'], 'derimot', 'B2-innrømmelse')
L.cw('Det betyr ___ at det er umulig.', 'Das heißt nicht, dass es unmöglich ist.', ['ikke', 'aldri', 'ingen'], 'ikke', 'B2-innrømmelse')
L.cw('Jeg må ___ at du har rett.', 'Ich muss zugeben, dass du recht hast.', ['innrømme', 'innrømmet', 'innrømmelse'], 'innrømme', 'B2-innrømmelse')
L.build('Obwohl es regnet, gehen wir spazieren.', 'Selv om det regner , går vi tur .', ['vi går', 'til tross'], 'B2-innrømmelse')
L.build('Es ist zwar weit, aber schön.', 'Det er riktignok langt , men vakkert .', ['derimot', 'selv'], 'B2-innrømmelse')
L.fix('Selv om det er kaldt, vi bader.', 'Selv om det er kaldt, bader vi.', 'order', 'Inversion im Hauptsatz.', 'B2-innrømmelse')
L.fix('Til tross for det regnet, gikk vi.', ['Til tross for at det regnet, gikk vi.', 'Til tross for regnet gikk vi.'], 'missing', 'til tross for at + Satz.', 'B2-innrømmelse')
L.fix('Riktignok det er dyrt, men bra.', 'Riktignok er det dyrt, men bra.', 'order', 'Inversion nach riktignok.', 'B2-innrømmelse')
L.tno('Trotz der Kritik wurde das Projekt fortgesetzt.', ['Til tross for kritikken gikk prosjektet videre.', 'Til tross for kritikken ble prosjektet videreført.'], 'B2-innrømmelse')
L.tno('Ich muss zugeben, dass du einen Punkt hast.', ['Jeg må innrømme at du har et poeng.'], 'B2-innrømmelse')
L.tno('Was ist dein Gegenargument?', ['Hva er motargumentet ditt?', 'Hva er ditt motargument?'], 'B2-innrømmelse')
L.tde('Det er sant at det tar tid, men det er verdt det.', ['Es stimmt, dass es Zeit braucht, aber es lohnt sich.', 'Es stimmt, dass es Zeit kostet, aber es ist es wert.'], 'B2-innrømmelse')
L.word_in('zwar', 'riktignok', None, 'B2-innrømmelse')
L.word_in('widerlegen', 'motbevise', None, 'B2-innrømmelse')
L.word_in('Gegenargument', 'motargument', None, 'B2-innrømmelse')
L.listen('Was räumt Berg ein?', 'Det er riktignok et poeng.', ['Dass Hansen einen Punkt hat', 'Dass Maut abgeschafft wird', 'Dass er sich geirrt hat'], 'Dass Hansen einen Punkt hat')
L.listen('Welchen Vorteil der Maut nennt Berg zusätzlich?', 'Bompenger reduserer også trafikken.', ['Weniger Verkehr', 'Mehr Steuern', 'Schnellere Autos'], 'Weniger Verkehr')
L.dict('Elbiler er riktignok dyre, men de er billige i drift.', 'E-Autos sind zwar teuer, aber im Betrieb günstig.')
L.dict('Til tross for kritikken gikk prosjektet videre.', 'Trotz der Kritik wurde das Projekt fortgesetzt.')
L.essay('Sollte man in Städten Autos ganz verbieten? Schreibe 100–130 Wörter. Nimm Stellung, räume mindestens zwei Gegenargumente ein (riktignok, det er sant at, noen vil si at) und widerlege sie (men, likevel, det betyr ikke at).',
        ['riktignok', 'noen vil si at', 'det betyr ikke at', 'selv om', 'til tross for'],
        'Jeg mener at bilen bør forbys i sentrum av store byer. Noen vil si at det rammer folk som trenger bilen for å jobbe. Det er riktignok et viktig poeng, men håndverkere og funksjonshemmede kan få unntak. Andre hevder at butikkene vil miste kunder. Det betyr likevel ikke at handelen dør: I Oslo sentrum har mange butikker fått flere kunder etter at gatene ble bilfrie. Selv om endringen tar tid, blir byen roligere, renere og tryggere. Til tross for motstanden i starten er de fleste fornøyde i dag. Alt i alt er fordelene større enn ulempene.',
        ['Zwei Gegenargumente eingeräumt.', 'Überzeugend widerlegt.', 'Korrekte Wortstellung.'], minWords=100)
L.speak('Det er riktignok dyrt, men det betyr ikke at det er feil.', 'Es ist zwar teuer, aber das heißt nicht, dass es falsch ist.')
L.save()

# ---------------- L03 Herrschaftstechniken und schwache Argumente ----------------
L = Lesson('B2-M14-L03', 'Hersketeknikker og stråmenn',
           ['Unfaire Argumentationsstrategien erkennen', 'Die fünf «Herrschaftstechniken» nach Berit Ås kennen', 'Sachlich auf unfaire Argumente reagieren'], 'B2-M14-L02')
L.rule('B2-argumentfeil', 'Schwache Argumente und Herrschaftstechniken',
       ['Stråmann (Strohmann): Man verzerrt das Argument des Gegners und greift die Verzerrung an. – A: Vi bør ha færre biler i sentrum. B: Så du vil forby alle biler?',
        'Generalisering: Ein Einzelfall wird verallgemeinert: Naboen min fikk aldri jobb, så utdanning er bortkastet.',
        'Angrep på personen (ad hominem): Hva vet du om det? Du er jo bare student.',
        '«Alle vet at …»: eine Behauptung ohne Beleg, die als selbstverständlich hingestellt wird.',
        'Die norwegische Sozialpsychologin Berit Ås beschrieb fünf Hersketeknikker (Herrschaftstechniken): usynliggjøring (unsichtbar machen), latterliggjøring (lächerlich machen), tilbakeholdelse av informasjon (Informationen zurückhalten), fordobbelt avstraffelse (doppelte Bestrafung: man macht es nie richtig), påføring av skyld og skam (Schuld und Scham zuweisen).',
        'Reagieren: Det var ikke det jeg sa. – La meg få snakke ferdig. – Kan vi holde oss til saken? – Hva er belegget for det?'],
       table=(['Technik', 'Beispiel', 'Reaktion'], [['Stråmann', 'Så du vil forby alt?', 'Det var ikke det jeg sa.'], ['Generalisering', 'Alle innvandrere …', 'Det gjelder ikke alle.'], ['Personangriff', 'Du er jo bare student.', 'Kan vi holde oss til saken?'], ['Latterliggjøring', 'Hehe, søtt forslag.', 'Jeg mener det seriøst.'], ['Usynliggjøring', 'überhören, ignorieren', 'Jeg sa det samme for fem minutter siden.']]),
       ex=[('– Du vil altså at alle skal sykle til jobb? – Nei, det var ikke det jeg sa.', '– Du willst also, dass alle mit dem Rad zur Arbeit fahren? – Nein, das habe ich nicht gesagt.'),
           ('Kan vi holde oss til saken i stedet for å angripe hverandre?', 'Können wir bei der Sache bleiben, statt uns gegenseitig anzugreifen?'),
           ('Hva er belegget for at «alle vet» det?', 'Was ist der Beleg dafür, dass «alle es wissen»?')],
       mistakes=[('Du er dum, derfor tar du feil.', 'Jeg er uenig, fordi tallene viser noe annet.', 'Sachlich statt persönlich.'), ('Alle vet at …', 'Ifølge en studie fra …', 'Beleg statt Behauptung.')])
L.noun('hersketeknikk', 'm', 'Herrschaftstechnik', 'hersketeknikken', 'hersketeknikker', 'hersketeknikkene', 'Latterliggjøring er en hersketeknikk.', 'Lächerlichmachen ist eine Herrschaftstechnik.')
L.noun('stråmann', 'm', 'Strohmann(-argument)', 'stråmannen', 'stråmenn', 'stråmennene', 'Det er et klassisk stråmannsargument.', 'Das ist ein klassisches Strohmann-Argument.')
L.noun('generalisering', 'm', 'Verallgemeinerung', 'generaliseringen', 'generaliseringer', 'generaliseringene', 'Det er en grov generalisering.', 'Das ist eine grobe Verallgemeinerung.')
L.noun('sak', 'm', 'Sache, Angelegenheit', 'saken', 'saker', 'sakene', 'La oss holde oss til saken.', 'Lass uns bei der Sache bleiben.')
L.verb('latterliggjøre', 'lächerlich machen', 'latterliggjør', 'latterliggjorde', 'har latterliggjort', 'Han latterliggjorde forslaget.', 'Er machte den Vorschlag lächerlich.')
L.verb('avbryte', 'unterbrechen', 'avbryter', 'avbrøt', 'har avbrutt', 'Ikke avbryt meg!', 'Unterbrich mich nicht!')
L.verb('angripe', 'angreifen', 'angriper', 'angrep', 'har angrepet', 'Hun angrep motstanderen personlig.', 'Sie griff den Gegner persönlich an.')
L.verb('overse', 'übersehen, ignorieren', 'overser', 'overså', 'har oversett', 'Forslaget hennes ble oversett.', 'Ihr Vorschlag wurde ignoriert.')
L.adj('saklig', 'sachlich', 'saklig', 'saklige', 'Vær saklig!', 'Bleib sachlich!')
L.phrase('holde seg til saken', 'bei der Sache bleiben', 'Kan vi holde oss til saken?', 'Können wir bei der Sache bleiben?')
L.examples([('La meg få snakke ferdig, er du snill.', 'Lass mich bitte ausreden.'),
            ('Det er en grov generalisering å si at alle unge er late.', 'Es ist eine grobe Verallgemeinerung zu sagen, dass alle Jungen faul sind.'),
            ('Han latterliggjorde forslaget i stedet for å diskutere det.', 'Er machte den Vorschlag lächerlich, statt ihn zu diskutieren.'),
            ('Debatten ble usaklig da de begynte å angripe hverandre.', 'Die Debatte wurde unsachlich, als sie anfingen, sich anzugreifen.'),
            ('Jeg sa det samme for fem minutter siden, men det ble oversett.', 'Ich habe vor fünf Minuten dasselbe gesagt, aber es wurde übersehen.')])
L.reading('Møtet som gikk galt', [('På avdelingsmøtet foreslo Amina at teamet skulle prøve hjemmekontor én dag i uka.', 'In der Abteilungsbesprechung schlug Amina vor, dass das Team einen Tag pro Woche Homeoffice ausprobieren sollte.'),
                                  ('Sjefen smilte: – Hehe, så du vil ligge på sofaen hele uka?', 'Der Chef lächelte: – Hehe, du willst also die ganze Woche auf dem Sofa liegen?'),
                                  ('Amina svarte rolig: – Det var ikke det jeg sa. Jeg foreslo én dag i uka.', 'Amina antwortete ruhig: – Das habe ich nicht gesagt. Ich habe einen Tag pro Woche vorgeschlagen.'),
                                  ('Ti minutter senere foreslo kollegaen Petter det samme, og sjefen syntes det var en god idé.', 'Zehn Minuten später schlug der Kollege Petter dasselbe vor, und der Chef fand es eine gute Idee.'),
                                  ('Etter møtet sa Amina til en kollega: – Det var både stråmann, latterliggjøring og usynliggjøring på én gang!', 'Nach der Besprechung sagte Amina zu einer Kollegin: – Das waren Strohmann, Lächerlichmachen und Unsichtbarmachen auf einmal!')],
          [('Was schlug Amina vor?', ['Einen Tag Homeoffice pro Woche', 'Eine längere Mittagspause', 'Mehr Gehalt'], 'Einen Tag Homeoffice pro Woche'),
           ('Welche Technik benutzte der Chef zuerst?', ['Strohmann und Lächerlichmachen', 'Informationen zurückhalten', 'Doppelte Bestrafung'], 'Strohmann und Lächerlichmachen'),
           ('Was passierte zehn Minuten später?', ['Petter schlug dasselbe vor und bekam Zustimmung.', 'Amina verließ die Besprechung.', 'Der Chef entschuldigte sich.'], 'Petter schlug dasselbe vor und bekam Zustimmung.')])
L.cw('Det var ikke det jeg ___.', 'Das habe ich nicht gesagt.', ['sa', 'si', 'sier'], 'sa', 'B2-argumentfeil')
L.cw('Kan vi holde oss til ___?', 'Können wir bei der Sache bleiben?', ['saken', 'sakene', 'sak'], 'saken', 'B2-argumentfeil')
L.cw('La meg få snakke ___.', 'Lass mich ausreden.', ['ferdig', 'ferdige', 'slutt'], 'ferdig', 'B2-argumentfeil')
L.cw('Ikke ___ meg!', 'Unterbrich mich nicht!', ['avbryt', 'avbryte', 'avbrøt'], 'avbryt', 'B2-argumentfeil')
L.cw('Vær ___!', 'Bleib sachlich!', ['saklig', 'sakelig', 'saken'], 'saklig', 'B2-argumentfeil')
L.cw('Forslaget hennes ble ___.', 'Ihr Vorschlag wurde ignoriert.', ['oversett', 'oversatt', 'oversa'], 'oversett', 'B2-argumentfeil')
L.pick('A: «Vi bør spise mindre kjøtt.» B: «Så du vil at alle skal bli veganere?» Welche Technik ist das?', ['Strohmann', 'Generalisierung', 'Beleg'], 'Strohmann', prompt='Technik', rule='B2-argumentfeil')
L.pick('«Hva vet du om økonomi? Du er jo sykepleier.» Welche Technik ist das?', ['Angriff auf die Person', 'Strohmann', 'Konzession'], 'Angriff auf die Person', prompt='Technik', rule='B2-argumentfeil')
L.pick('Welche Reaktion ist am sachlichsten?', ['Hva er belegget for det?', 'Du er bare dum.', 'Alle vet at du tar feil.'], 'Hva er belegget for det?', prompt='Reaktion', rule='B2-argumentfeil')
L.cont('Så du mener at vi skal stenge alle skolene?', 'Du meinst also, wir sollen alle Schulen schließen?', ['Nei, det var ikke det jeg sa.', 'Ja, alle vet det.', 'Du er jo bare lærer.'], 'Nei, det var ikke det jeg sa.', rule='B2-argumentfeil')
L.fix('Du er jo bare student, så du tar feil.', 'Jeg er uenig, fordi tallene viser noe annet.', 'style', 'Sachlich statt persönlich.', 'B2-argumentfeil')
L.fix('Alle vet at elbiler er dårlige.', 'Ifølge en ny studie har elbiler noen ulemper.', 'style', 'Beleg statt «alle vet».', 'B2-argumentfeil')
L.tno('Können wir bei der Sache bleiben?', ['Kan vi holde oss til saken?'], 'B2-argumentfeil')
L.tno('Lass mich bitte ausreden.', ['La meg få snakke ferdig, er du snill.', 'La meg snakke ferdig, er du snill.', 'La meg få snakke ferdig.'], 'B2-argumentfeil')
L.tno('Das ist eine grobe Verallgemeinerung.', ['Det er en grov generalisering.'], 'B2-argumentfeil')
L.tde('Han latterliggjorde forslaget i stedet for å diskutere det.', ['Er machte den Vorschlag lächerlich, statt ihn zu diskutieren.', 'Er machte den Vorschlag lächerlich, anstatt ihn zu diskutieren.'], 'B2-argumentfeil')
L.word_in('Herrschaftstechnik', 'hersketeknikk', None, 'B2-argumentfeil')
L.word_in('sachlich', 'saklig', None, 'B2-argumentfeil')
L.word_in('lächerlich machen', 'latterliggjøre', None, 'B2-argumentfeil')
L.listen('Wie reagierte der Chef zuerst?', 'Hehe, så du vil ligge på sofaen hele uka?', ['Er machte sich lustig.', 'Er stimmte zu.', 'Er fragte nach Zahlen.'], 'Er machte sich lustig.')
L.listen('Wie antwortete Amina?', 'Det var ikke det jeg sa. Jeg foreslo én dag i uka.', ['Ruhig und sachlich', 'Wütend', 'Gar nicht'], 'Ruhig und sachlich')
L.dict('Kan vi holde oss til saken?', 'Können wir bei der Sache bleiben?')
L.dict('Det er en grov generalisering å si at alle unge er late.', 'Es ist eine grobe Verallgemeinerung zu sagen, dass alle Jungen faul sind.')
L.dbuild('Schreibe einen Dialog (8–10 Zeilen) aus einer Diskussion (Arbeit, Familie, Verein), in der eine Person unfaire Techniken benutzt (Strohmann, Personangriff, Lächerlichmachen) und die andere jedes Mal sachlich reagiert.',
         ['Det var ikke det jeg sa', 'Kan vi holde oss til saken?', 'La meg få snakke ferdig', 'Hva er belegget for det?'],
         'A: Jeg synes vi bør ha flere grønnsaker i kantina. B: Så du vil at vi bare skal spise gress? A: Det var ikke det jeg sa. Jeg foreslår ett vegetarisk alternativ hver dag. B: Hehe, typisk deg. Du er jo så opptatt av helse. A: Kan vi holde oss til saken? B: Alle vet at folk vil ha kjøtt. A: Hva er belegget for det? I fjor svarte 60 prosent i undersøkelsen at de ønsker mer grønt. B: Men … A: La meg få snakke ferdig. Ett alternativ koster ikke mer og gir folk et valg.',
         ['Drei unfaire Techniken.', 'Sachliche Reaktionen.', 'Realistischer Dialog.'])
L.speak('Det var ikke det jeg sa. Kan vi holde oss til saken?', 'Das habe ich nicht gesagt. Können wir bei der Sache bleiben?')
L.save()
