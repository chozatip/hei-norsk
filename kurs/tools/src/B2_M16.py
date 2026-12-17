import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Quellenkritik ----------------
L = Lesson('B2-M16-L01', 'Kildekritikk: Hvem sier hva – og hvorfor?',
           ['Quellen nach Absender, Absicht und Zuverlässigkeit bewerten', 'Den Wortschatz der Quellenkritik verwenden', 'Behauptungen im Netz kritisch prüfen'], 'B2-M15-L03')
L.rule('B2-kildekritikk', 'Quellenkritik',
       ['Kildekritikk heißt, eine Quelle mit festen Fragen zu prüfen: Hvem er avsenderen? – Hva er hensikten? (informieren, überzeugen, verkaufen) – Når ble det publisert? – Er det en primærkilde eller en sekundærkilde? – Kan informasjonen bekreftes av andre kilder?',
        'Primærkilde = Originalquelle (Studie, Statistik von SSB, Interview). Sekundærkilde = berichtet über eine andere Quelle (Zeitungsartikel über eine Studie).',
        'Zuverlässigkeit ausdrücken: Kilden er pålitelig / troverdig / tvilsom. – Påstanden er ikke dokumentert. – Saken er ikke bekreftet.',
        'In Norwegen prüft die Seite Faktisk.no Behauptungen aus Politik und sozialen Medien. Medien folgen dem «Vær Varsom-plakaten» (Ethikkodex der Presse).',
        'Sätze zum Bewerten: Kilden virker pålitelig fordi … – Det er grunn til å være kritisk fordi … – Avsenderen har økonomiske interesser i saken.'],
       table=(['Frage', 'Norwegisch'], [['Wer?', 'Hvem er avsenderen?'], ['Warum?', 'Hva er hensikten?'], ['Wann?', 'Når ble det publisert?'], ['Original?', 'Er det en primærkilde?'], ['Bestätigt?', 'Bekrefter andre kilder det?'], ['Interessen?', 'Har avsenderen egne interesser?']]),
       ex=[('Kilden virker pålitelig fordi den bygger på tall fra SSB.', 'Die Quelle wirkt zuverlässig, weil sie auf Zahlen von Statistik Norwegen beruht.'),
           ('Avsenderen er et firma som selger kosttilskudd, så vi bør være kritiske.', 'Der Absender ist eine Firma, die Nahrungsergänzungsmittel verkauft, also sollten wir kritisch sein.'),
           ('Påstanden er ikke bekreftet av andre kilder.', 'Die Behauptung ist von anderen Quellen nicht bestätigt.')],
       mistakes=[('Kilden er troende.', 'Kilden er troverdig.', 'glaubwürdig = troverdig.'), ('Jeg så det på Facebook, så det er sant.', 'Jeg så det på Facebook, men jeg må sjekke andre kilder.', 'Quellenkritik!')])
L.noun('kilde', 'm', 'Quelle', 'kilden', 'kilder', 'kildene', 'Oppgi alltid kilden.', 'Gib immer die Quelle an.')
L.noun('avsender', 'm', 'Absender(in)', 'avsenderen', 'avsendere', 'avsenderne', 'Hvem er avsenderen av teksten?', 'Wer ist der Absender des Textes?')
L.noun('primærkilde', 'm', 'Primärquelle', 'primærkilden', 'primærkilder', 'primærkildene', 'Studien er primærkilden.', 'Die Studie ist die Primärquelle.')
L.phrase('falske nyheter', 'Falschmeldungen, Fake News', 'Falske nyheter spres raskt.', 'Falschmeldungen verbreiten sich schnell.')
L.noun('faktasjekk', 'm', 'Faktencheck', 'faktasjekken', 'faktasjekker', 'faktasjekkene', 'Faktasjekken viste at påstanden var feil.', 'Der Faktencheck zeigte, dass die Behauptung falsch war.')
L.adj('pålitelig', 'zuverlässig', 'pålitelig', 'pålitelige', 'Er nettsiden pålitelig?', 'Ist die Webseite zuverlässig?')
L.adj('troverdig', 'glaubwürdig', 'troverdig', 'troverdige', 'Vitnet var troverdig.', 'Der Zeuge war glaubwürdig.')
L.adj('tvilsom', 'zweifelhaft', 'tvilsomt', 'tvilsomme', 'Det er en tvilsom kilde.', 'Das ist eine zweifelhafte Quelle.')
L.verb('dokumentere', 'belegen, dokumentieren', 'dokumenterer', 'dokumenterte', 'har dokumentert', 'Påstanden er ikke dokumentert.', 'Die Behauptung ist nicht belegt.')
L.verb('spre', 'verbreiten', 'sprer', 'spredte', 'har spredt', 'Ikke spre rykter!', 'Verbreite keine Gerüchte!')
L.examples([('Sjekk alltid hvem avsenderen er.', 'Prüfe immer, wer der Absender ist.'),
            ('Artikkelen er en sekundærkilde; den viser til en studie fra Oslo.', 'Der Artikel ist eine Sekundärquelle; er verweist auf eine Studie aus Oslo.'),
            ('Det er grunn til å være kritisk, fordi teksten er gammel.', 'Es gibt Grund, kritisch zu sein, weil der Text alt ist.'),
            ('Faktisk.no har sjekket påstanden.', 'Faktisk.no hat die Behauptung geprüft.'),
            ('Bildet ble spredt på sosiale medier, men det var redigert.', 'Das Bild wurde in sozialen Medien verbreitet, aber es war bearbeitet.')])
L.reading('Et virusinnlegg', [('På sosiale medier sprer det seg et innlegg som påstår at kaffe kurerer forkjølelse.', 'In sozialen Medien verbreitet sich ein Beitrag, der behauptet, dass Kaffee Erkältungen heilt.'),
                              ('Innlegget viser til «en ny studie», men oppgir ingen kilde.', 'Der Beitrag verweist auf «eine neue Studie», nennt aber keine Quelle.'),
                              ('Avsenderen er en side som selger kaffebønner.', 'Der Absender ist eine Seite, die Kaffeebohnen verkauft.'),
                              ('Faktisk.no har undersøkt saken og fant ingen slik studie.', 'Faktisk.no hat die Sache untersucht und keine solche Studie gefunden.'),
                              ('Konklusjonen er at påstanden er udokumentert, og at avsenderen har økonomiske interesser.', 'Das Fazit ist, dass die Behauptung unbelegt ist und der Absender wirtschaftliche Interessen hat.')],
          [('Was behauptet der Beitrag?', ['Kaffee heilt Erkältungen.', 'Kaffee ist ungesund.', 'Kaffee macht müde.'], 'Kaffee heilt Erkältungen.'),
           ('Was fehlt im Beitrag?', ['Eine Quellenangabe', 'Ein Bild', 'Ein Datum'], 'Eine Quellenangabe'),
           ('Warum ist der Absender problematisch?', ['Er verkauft Kaffeebohnen.', 'Er ist Arzt.', 'Er ist anonym und arm.'], 'Er verkauft Kaffeebohnen.')])
L.cw('Hvem er ___ av teksten?', 'Wer ist der Absender des Textes?', ['avsenderen', 'mottakeren', 'kilden'], 'avsenderen', 'B2-kildekritikk')
L.cw('Er nettsiden ___?', 'Ist die Webseite zuverlässig?', ['pålitelig', 'pålitelige', 'påliteligt'], 'pålitelig', 'B2-kildekritikk')
L.cw('Påstanden er ikke ___.', 'Die Behauptung ist nicht belegt.', ['dokumentert', 'dokumentere', 'dokumenterer'], 'dokumentert', 'B2-kildekritikk')
L.cw('Det er en ___ kilde.', 'Das ist eine zweifelhafte Quelle.', ['tvilsom', 'tvilsomt', 'tvilende'], 'tvilsom', 'B2-kildekritikk')
L.cw('Ikke ___ rykter!', 'Verbreite keine Gerüchte!', ['spre', 'spred', 'sprer'], 'spre', 'B2-kildekritikk')
L.cw('Vitnet var ___.', 'Der Zeuge war glaubwürdig.', ['troverdig', 'troende', 'trofast'], 'troverdig', 'B2-kildekritikk')
L.pick('Was ist eine Primärquelle?', ['Eine Statistik von SSB', 'Ein Zeitungsartikel über eine Statistik', 'Ein Kommentar auf Facebook'], 'Eine Statistik von SSB', prompt='Begriff', rule='B2-kildekritikk')
L.pick('Welche Quelle sollte man am kritischsten prüfen?', ['Eine Firma, die über ihr eigenes Produkt schreibt', 'Das Statistische Zentralamt', 'Ein Lexikon'], 'Eine Firma, die über ihr eigenes Produkt schreibt', prompt='Bewertung', rule='B2-kildekritikk')
L.fix('Kilden er troende fordi den er fra en forsker.', 'Kilden er troverdig fordi den er fra en forsker.', 'word', 'glaubwürdig = troverdig.', 'B2-kildekritikk')
L.fix('Avsenderen har økonomisk interesser.', 'Avsenderen har økonomiske interesser.', 'form', 'Plural: økonomiske.', 'B2-kildekritikk')
L.fix('Det er grunn for å være kritisk.', 'Det er grunn til å være kritisk.', 'preposition', 'grunn til.', 'B2-kildekritikk')
L.tno('Gib immer die Quelle an.', ['Oppgi alltid kilden.', 'Oppgi alltid kilde.'], 'B2-kildekritikk')
L.tno('Falschmeldungen verbreiten sich schnell.', ['Falske nyheter sprer seg raskt.', 'Falske nyheter spres raskt.'], 'B2-kildekritikk')
L.tno('Die Behauptung ist von anderen Quellen nicht bestätigt.', ['Påstanden er ikke bekreftet av andre kilder.'], 'B2-kildekritikk')
L.tde('Avsenderen er et firma som selger kosttilskudd, så vi bør være kritiske.', ['Der Absender ist eine Firma, die Nahrungsergänzungsmittel verkauft, also sollten wir kritisch sein.'], 'B2-kildekritikk')
L.word_in('Quelle', 'kilde', None, 'B2-kildekritikk')
L.word_in('zuverlässig', 'pålitelig', None, 'B2-kildekritikk')
L.word_in('Faktencheck', 'faktasjekk', None, 'B2-kildekritikk')
L.listen('Was hat Faktisk.no gefunden?', 'Faktisk.no har undersøkt saken og fant ingen slik studie.', ['Keine solche Studie', 'Eine große Studie', 'Zwei Studien'], 'Keine solche Studie')
L.listen('Wer ist der Absender?', 'Avsenderen er en side som selger kaffebønner.', ['Eine Seite, die Kaffeebohnen verkauft', 'Ein Krankenhaus', 'Eine Universität'], 'Eine Seite, die Kaffeebohnen verkauft')
L.dict('Kilden virker pålitelig fordi den bygger på tall fra SSB.', 'Die Quelle wirkt zuverlässig, weil sie auf Zahlen von Statistik Norwegen beruht.')
L.dict('Påstanden er ikke bekreftet av andre kilder.', 'Die Behauptung ist von anderen Quellen nicht bestätigt.')
L.retell('Bewerte den Beitrag über Kaffee mit den Fragen der Quellenkritik (6–8 Sätze): Absender, Absicht, Quelle, Bestätigung, Fazit.',
         ['avsender', 'hensikt', 'kilde', 'bekreftet', 'pålitelig', 'konklusjon'],
         'Innlegget påstår at kaffe kurerer forkjølelse. Avsenderen er en nettbutikk som selger kaffebønner. Hensikten er derfor trolig å selge mer kaffe, ikke å informere. Innlegget viser til en studie, men oppgir ingen kilde. Faktisk.no har ikke funnet noen slik studie, så påstanden er ikke bekreftet av andre kilder. Konklusjonen er at innlegget ikke er pålitelig, og at man ikke bør dele det.',
         ['Alle Fragen der Quellenkritik.', 'Begründetes Fazit.'],
         text=['På sosiale medier sprer det seg et innlegg som påstår at kaffe kurerer forkjølelse.', 'Innlegget viser til «en ny studie», men oppgir ingen kilde.', 'Avsenderen er en side som selger kaffebønner.', 'Faktisk.no har undersøkt saken og fant ingen slik studie.', 'Konklusjonen er at påstanden er udokumentert, og at avsenderen har økonomiske interesser.'])
L.speak('Hvem er avsenderen, og hva er hensikten med teksten?', 'Wer ist der Absender, und was ist die Absicht des Textes?')
L.save()

# ---------------- L02 Fakten oder Meinung ----------------
L = Lesson('B2-M16-L02', 'Fakta eller mening? Textsorten der Presse',
           ['Fakten und Meinungen in Texten unterscheiden', 'Pressetextsorten (nyhetsartikkel, leder, kommentar, kronikk, debattinnlegg) erkennen', 'Sprachliche Signale für Meinung und Wertung erkennen'], 'B2-M16-L01')
L.rule('B2-fakta-mening', 'Fakten, Meinungen und Pressetextsorten',
       ['Fakten kann man prüfen: Tall, datoer, hendelser, sitater. – Meinungen sind Bewertungen: Jeg mener …, dette er en skandale, heldigvis, dessverre.',
        'Signale für Meinung: wertende Adjektive (skandaløs, fantastisk, uansvarlig), Modalwörter (bør, må, burde), Ich-Form, rhetorische Fragen, Ausrufe.',
        'Pressetextsorten: nyhetsartikkel (Nachricht, sachlich) – reportasje (Reportage, erzählend) – leder (Leitartikel, Meinung der Zeitung) – kommentar (Meinung eines Journalisten) – kronikk (längerer Meinungstext eines Experten) – debattinnlegg / leserinnlegg (Leserbrief).',
        'In norwegischen Zeitungen stehen Meinungstexte meist unter «Meninger» oder «Debatt», getrennt von «Nyheter».',
        'Auch Nachrichten können durch Wortwahl werten: «Regjeringen innrømmet …» klingt anders als «Regjeringen opplyste …».'],
       table=(['Textsorte', 'Funktion', 'Signal'], [['nyhetsartikkel', 'informieren', 'Fakten, Zitate'], ['reportasje', 'erzählen, zeigen', 'Szenen, Details'], ['leder', 'Meinung der Redaktion', 'vi mener, bør'], ['kommentar', 'Meinung eines Journalisten', 'Name, Bewertungen'], ['kronikk', 'Expertenmeinung', 'Argumentation, Titel'], ['leserinnlegg', 'Meinung von Lesern', 'Ich-Form']]),
       ex=[('Fakta: Arbeidsledigheten var 3,9 prosent i mars.', 'Fakt: Die Arbeitslosigkeit lag im März bei 3,9 Prozent.'),
           ('Mening: Det er uansvarlig av regjeringen å kutte i skolen.', 'Meinung: Es ist unverantwortlich von der Regierung, bei der Schule zu kürzen.'),
           ('I lederen skriver avisen at kommunen bør bygge flere boliger.', 'Im Leitartikel schreibt die Zeitung, dass die Gemeinde mehr Wohnungen bauen sollte.')],
       mistakes=[('Det er et faktum at pizza er den beste maten.', 'Jeg mener at pizza er den beste maten.', 'Das ist eine Meinung.'), ('lederen (Chef) = Leitartikel?', 'lederen = der Chef ODER der Leitartikel', 'Kontext beachten.')])
L.noun('faktum', 'n', 'Tatsache, Fakt', 'faktumet', 'fakta', 'faktaene', 'Det er et faktum at jorda er rund.', 'Es ist eine Tatsache, dass die Erde rund ist.')
L.noun('leder', 'm', 'Leitartikel; Leiter(in)', 'lederen', 'ledere', 'lederne', 'Les lederen i dagens avis.', 'Lies den Leitartikel der heutigen Zeitung.')
L.noun('kronikk', 'm', 'Gastbeitrag, Meinungsartikel', 'kronikken', 'kronikker', 'kronikkene', 'Hun skrev en kronikk i Aftenposten.', 'Sie schrieb einen Gastbeitrag in der Aftenposten.')
L.noun('kommentar', 'm', 'Kommentar', 'kommentaren', 'kommentarer', 'kommentarene', 'Kommentaren var svært kritisk.', 'Der Kommentar war sehr kritisch.')
L.noun('reportasje', 'm', 'Reportage', 'reportasjen', 'reportasjer', 'reportasjene', 'Avisen har en reportasje fra Finnmark.', 'Die Zeitung hat eine Reportage aus der Finnmark.')
L.noun('sitat', 'n', 'Zitat', 'sitatet', 'sitater', 'sitatene', 'Artikkelen har mange sitater.', 'Der Artikel hat viele Zitate.')
L.adj('objektiv', 'objektiv', 'objektivt', 'objektive', 'En nyhetsartikkel skal være objektiv.', 'Ein Nachrichtenartikel soll objektiv sein.')
L.adj('subjektiv', 'subjektiv', 'subjektivt', 'subjektive', 'Det er en subjektiv vurdering.', 'Das ist eine subjektive Einschätzung.')
L.adj('uansvarlig', 'unverantwortlich', 'uansvarlig', 'uansvarlige', 'Det er uansvarlig!', 'Das ist unverantwortlich!')
L.verb('opplyse', 'mitteilen, informieren', 'opplyser', 'opplyste', 'har opplyst', 'Politiet opplyser at ingen ble skadet.', 'Die Polizei teilt mit, dass niemand verletzt wurde.')
L.examples([('Nyhetsartikler skal skille mellom fakta og meninger.', 'Nachrichtenartikel sollen zwischen Fakten und Meinungen unterscheiden.'),
            ('Kronikken er skrevet av en professor i økonomi.', 'Der Gastbeitrag wurde von einer Wirtschaftsprofessorin geschrieben.'),
            ('Ordet «skandale» viser at teksten er subjektiv.', 'Das Wort «Skandal» zeigt, dass der Text subjektiv ist.'),
            ('Politiet opplyser at to personer er pågrepet.', 'Die Polizei teilt mit, dass zwei Personen festgenommen wurden.'),
            ('Er det et faktum eller en påstand?', 'Ist das eine Tatsache oder eine Behauptung?')])
L.reading('To tekster om samme sak', [('Tekst A: Kommunestyret vedtok i går å legge ned Bakken skole. 48 elever skal flytte til Sentrum skole fra høsten.', 'Text A: Der Gemeinderat beschloss gestern, die Schule Bakken zu schließen. 48 Schüler sollen ab Herbst in die Schule Sentrum wechseln.'),
                                      ('Ordføreren opplyser at kommunen sparer fire millioner kroner i året.', 'Der Bürgermeister teilt mit, dass die Gemeinde vier Millionen Kronen im Jahr spart.'),
                                      ('Tekst B: Nedleggelsen av Bakken skole er en skandale.', 'Text B: Die Schließung der Schule Bakken ist ein Skandal.'),
                                      ('Politikerne sparer noen kroner, men ofrer bygdas framtid. Hvem vil flytte til et sted uten skole?', 'Die Politiker sparen ein paar Kronen, opfern aber die Zukunft des Dorfes. Wer will an einen Ort ohne Schule ziehen?'),
                                      ('Kommunestyret bør ta en ny vurdering før det er for sent.', 'Der Gemeinderat sollte eine neue Bewertung vornehmen, bevor es zu spät ist.')],
          [('Welcher Text ist eine Nachricht?', ['Text A', 'Text B', 'Beide'], 'Text A'),
           ('Woran erkennt man, dass Text B eine Meinung ist?', ['«skandale», rhetorische Frage, «bør»', 'Zahlen und Zitate', 'Datum'], '«skandale», rhetorische Frage, «bør»'),
           ('Wie viel spart die Gemeinde laut Text A?', ['Vier Millionen Kronen im Jahr', 'Vierzig Millionen', 'Gar nichts'], 'Vier Millionen Kronen im Jahr')])
L.cw('En nyhetsartikkel skal være ___.', 'Ein Nachrichtenartikel soll objektiv sein.', ['objektiv', 'subjektiv', 'uansvarlig'], 'objektiv', 'B2-fakta-mening')
L.cw('Hun skrev en ___ i Aftenposten.', 'Sie schrieb einen Gastbeitrag in der Aftenposten.', ['kronikk', 'kronikker', 'krønike'], 'kronikk', 'B2-fakta-mening')
L.cw('Politiet ___ at ingen ble skadet.', 'Die Polizei teilt mit, dass niemand verletzt wurde.', ['opplyser', 'opplyse', 'opplyst'], 'opplyser', 'B2-fakta-mening')
L.cw('Det er et ___ at jorda er rund.', 'Es ist eine Tatsache, dass die Erde rund ist.', ['faktum', 'fakta', 'fakt'], 'faktum', 'B2-fakta-mening')
L.cw('Artikkelen har mange ___.', 'Der Artikel hat viele Zitate.', ['sitater', 'sitat', 'siteringer'], 'sitater', 'B2-fakta-mening')
L.cw('Det er en ___ vurdering.', 'Das ist eine subjektive Einschätzung.', ['subjektiv', 'objektiv', 'faktisk'], 'subjektiv', 'B2-fakta-mening')
L.pick('Fakt oder Meinung: «Bensinprisen steg med 2 kroner i juni.»', ['Fakt', 'Meinung'], 'Fakt', prompt='Einordnung', rule='B2-fakta-mening')
L.pick('Fakt oder Meinung: «Det er helt uakseptabelt at bensinen er så dyr.»', ['Meinung', 'Fakt'], 'Meinung', prompt='Einordnung', rule='B2-fakta-mening')
L.pick('Welche Textsorte gibt die Meinung der Zeitungsredaktion wieder?', ['leder', 'reportasje', 'nyhetsartikkel'], 'leder', prompt='Textsorte', rule='B2-fakta-mening')
L.fix('Det er et faktum at Bergen er den vakreste byen i verden.', 'Jeg mener at Bergen er den vakreste byen i verden.', 'meaning', 'Meinung, kein Fakt.', 'B2-fakta-mening')
L.fix('Nyhetsartikkel: Den fantastiske nye brua åpnet i går.', 'Nyhetsartikkel: Den nye brua åpnet i går.', 'style', 'Nachricht: keine Wertung.', 'B2-fakta-mening')
L.fix('Det er mange fakta i artikkelen som er faktum.', 'Det er mange fakta i artikkelen.', 'extra', 'Doppelt.', 'B2-fakta-mening')
L.tno('Nachrichtenartikel sollen zwischen Fakten und Meinungen unterscheiden.', ['Nyhetsartikler skal skille mellom fakta og meninger.'], 'B2-fakta-mening')
L.tno('Das ist unverantwortlich!', ['Det er uansvarlig!'], 'B2-fakta-mening')
L.tno('Ist das eine Tatsache oder eine Behauptung?', ['Er det et faktum eller en påstand?'], 'B2-fakta-mening')
L.tde('Ordet «skandale» viser at teksten er subjektiv.', ['Das Wort «Skandal» zeigt, dass der Text subjektiv ist.'], 'B2-fakta-mening')
L.word_in('Leitartikel', 'leder', None, 'B2-fakta-mening')
L.word_in('Zitat', 'sitat', None, 'B2-fakta-mening')
L.word_in('unverantwortlich', 'uansvarlig', None, 'B2-fakta-mening')
L.listen('Was beschloss der Gemeinderat?', 'Kommunestyret vedtok i går å legge ned Bakken skole.', ['Eine Schule zu schließen', 'Eine Schule zu bauen', 'Eine Straße zu sperren'], 'Eine Schule zu schließen')
L.listen('Wie bewertet Text B die Schließung?', 'Nedleggelsen av Bakken skole er en skandale.', ['Als Skandal', 'Als gute Idee', 'Neutral'], 'Als Skandal')
L.dict('Nyhetsartikler skal skille mellom fakta og meninger.', 'Nachrichtenartikel sollen zwischen Fakten und Meinungen unterscheiden.')
L.dict('Kronikken er skrevet av en professor i økonomi.', 'Der Gastbeitrag wurde von einer Wirtschaftsprofessorin geschrieben.')
L.letter('Schreibe zum selben Ereignis zwei kurze Texte (je 40–50 Wörter): 1. eine sachliche Nachricht, 2. einen Leserbrief mit Meinung. Ereignis: Die Gemeinde erhöht die Parkgebühren im Zentrum um 50 Prozent.',
         ['Nachricht: Fakten, Zitat', 'Leserbrief: jeg mener, bør, wertende Adjektive'],
         'Nyhet: Fra 1. mars øker parkeringsavgiften i sentrum med 50 prosent. Én time koster da 45 kroner. Ifølge kommunen skal pengene brukes til bedre kollektivtransport. – Vi vil ha færre biler i sentrum, opplyser byrådet. – Leserinnlegg: Jeg mener at den nye parkeringsavgiften er urettferdig. Mange eldre kan ikke ta bussen. Hvorfor skal de straffes? Kommunen bør heller gjøre bussen billigere enn å gjøre parkeringen dyrere.',
         ['Nachricht ohne Wertung.', 'Leserbrief mit klarer Meinung.'], minWords=80)
L.speak('Er det et faktum eller bare en mening?', 'Ist das eine Tatsache oder nur eine Meinung?')
L.save()

# ---------------- L03 Daten interpretieren ----------------
L = Lesson('B2-M16-L03', 'Halvert og doblet: Zahlen deuten',
           ['Entwicklungen präzise beschreiben (doble, halvere, toppe seg, flate ut)', 'Prozent und Prozentpunkte unterscheiden', 'Vorsichtige Schlüsse aus Daten ziehen (tyde på, sammenheng, årsak)'], 'B2-M16-L02')
L.rule('B2-graf', 'Daten präzise beschreiben und deuten',
       ['Präzise Verben: doble (verdoppeln), tredoble, halvere (halbieren), toppe seg (den Höhepunkt erreichen), flate ut (sich abflachen), svinge (schwanken), stupe (abstürzen), skyte i været (in die Höhe schießen).',
        'Prozent vs. Prozentpunkt: Arbeitslosigkeit von 4 % auf 5 % = økte med ett prosentpoeng (= 25 prosent).',
        'Durchschnitt: i snitt / i gjennomsnitt (Mittelwert), medianen (Median). – Hver femte nordmann … – Nesten halvparten …',
        'Vorsichtig deuten: Tallene tyder på at … (deuten darauf hin) – Det kan skyldes … (kann daran liegen) – Det er en sammenheng mellom … og … (Zusammenhang).',
        'Wichtig: Sammenheng er ikke det samme som årsak. (Korrelation ist nicht Kausalität.)'],
       table=(['Verb', 'Deutsch', 'Beispiel'], [['doble', 'verdoppeln', 'Salget ble doblet.'], ['halvere', 'halbieren', 'Utslippene er halvert.'], ['toppe seg', 'Höhepunkt erreichen', 'Prisene toppet seg i 2022.'], ['flate ut', 'abflachen', 'Veksten har flatet ut.'], ['svinge', 'schwanken', 'Prisen svinger mye.'], ['tyde på', 'darauf hindeuten', 'Tallene tyder på en endring.']]),
       ex=[('Antall elbiler ble tredoblet på fem år.', 'Die Zahl der E-Autos hat sich in fünf Jahren verdreifacht.'),
           ('Renten økte fra 2 til 4 prosent, altså med to prosentpoeng.', 'Der Zins stieg von 2 auf 4 Prozent, also um zwei Prozentpunkte.'),
           ('Tallene tyder på at flere jobber hjemmefra.', 'Die Zahlen deuten darauf hin, dass mehr Leute von zu Hause arbeiten.')],
       mistakes=[('Renten økte med 2 prosent (von 2 auf 4).', 'Renten økte med to prosentpoeng.', 'Prozentpunkte!'), ('Is-salg og drukning henger sammen, så is fører til drukning.', 'Is-salg og drukning henger sammen, men begge skyldes varmt vær.', 'Zusammenhang ≠ Ursache.')])
L.verb('doble', 'verdoppeln', 'dobler', 'doblet', 'har doblet', 'Prisen er doblet.', 'Der Preis hat sich verdoppelt.')
L.verb('halvere', 'halbieren', 'halverer', 'halverte', 'har halvert', 'Vi har halvert strømforbruket.', 'Wir haben den Stromverbrauch halbiert.')
L.verb('flate ut', 'sich abflachen', 'flater ut', 'flatet ut', 'har flatet ut', 'Kurven flater ut.', 'Die Kurve flacht ab.')
L.verb('svinge', 'schwanken', 'svinger', 'svingte', 'har svingt', 'Aksjekursen svinger mye.', 'Der Aktienkurs schwankt stark.')
L.verb('tyde på', 'darauf hindeuten', 'tyder på', 'tydet på', 'har tydet på', 'Alt tyder på at han har rett.', 'Alles deutet darauf hin, dass er recht hat.')
L.verb('skyldes', 'zurückzuführen sein auf', 'skyldes', 'skyldtes', 'har skyldtes', 'Økningen skyldes høyere priser.', 'Der Anstieg ist auf höhere Preise zurückzuführen.')
L.noun('prosentpoeng', 'n', 'Prozentpunkt', 'prosentpoenget', 'prosentpoeng', 'prosentpoengene', 'Ledigheten falt med ett prosentpoeng.', 'Die Arbeitslosigkeit sank um einen Prozentpunkt.')
L.noun('gjennomsnitt', 'n', 'Durchschnitt', 'gjennomsnittet', 'gjennomsnitt', 'gjennomsnittene', 'Gjennomsnittet er 42 år.', 'Der Durchschnitt liegt bei 42 Jahren.')
L.noun('sammenheng', 'm', 'Zusammenhang', 'sammenhengen', 'sammenhenger', 'sammenhengene', 'Det er en klar sammenheng.', 'Es gibt einen klaren Zusammenhang.')
L.noun('årsak', 'm', 'Ursache', 'årsaken', 'årsaker', 'årsakene', 'Hva er årsaken til problemet?', 'Was ist die Ursache des Problems?')
L.examples([('Boligprisene toppet seg i 2022 og har siden flatet ut.', 'Die Wohnungspreise erreichten 2022 ihren Höhepunkt und haben sich seitdem abgeflacht.'),
            ('I snitt bruker nordmenn tre timer på skjerm hver dag.', 'Im Schnitt verbringen Norweger drei Stunden pro Tag vor dem Bildschirm.'),
            ('Økningen kan skyldes det kalde været.', 'Der Anstieg kann auf das kalte Wetter zurückzuführen sein.'),
            ('Strømprisen skjøt i været i fjor vinter.', 'Der Strompreis schoss letzten Winter in die Höhe.'),
            ('Sammenheng er ikke det samme som årsak.', 'Zusammenhang ist nicht dasselbe wie Ursache.')])
L.reading('Sykkelbyen', [('Fra 2015 til 2024 ble antall syklister i Oslo sentrum mer enn doblet.', 'Von 2015 bis 2024 hat sich die Zahl der Radfahrer in der Osloer Innenstadt mehr als verdoppelt.'),
                         ('Økningen var størst de første årene og har flatet ut etter 2021.', 'Der Anstieg war in den ersten Jahren am größten und hat sich nach 2021 abgeflacht.'),
                         ('Andelen som sykler til jobben, økte fra 6 til 10 prosent – altså med fire prosentpoeng.', 'Der Anteil derer, die mit dem Rad zur Arbeit fahren, stieg von 6 auf 10 Prozent – also um vier Prozentpunkte.'),
                         ('Samtidig er antall bilulykker i sentrum halvert.', 'Gleichzeitig hat sich die Zahl der Autounfälle in der Innenstadt halbiert.'),
                         ('Tallene tyder på en sammenheng, men nedgangen kan også skyldes lavere fartsgrenser.', 'Die Zahlen deuten auf einen Zusammenhang hin, aber der Rückgang kann auch auf niedrigere Tempolimits zurückzuführen sein.')],
          [('Wie entwickelte sich die Zahl der Radfahrer?', ['Mehr als verdoppelt', 'Halbiert', 'Gleich geblieben'], 'Mehr als verdoppelt'),
           ('Um wie viel stieg der Anteil der Radpendler?', ['Um vier Prozentpunkte', 'Um vier Prozent', 'Um 40 Prozentpunkte'], 'Um vier Prozentpunkte'),
           ('Was ist eine andere mögliche Ursache für weniger Unfälle?', ['Niedrigere Tempolimits', 'Mehr Autos', 'Besseres Wetter'], 'Niedrigere Tempolimits')])
L.cw('Prisen er ___ på ti år.', 'Der Preis hat sich in zehn Jahren verdoppelt.', ['doblet', 'dobbel', 'doble'], 'doblet', 'B2-graf')
L.cw('Vi har ___ strømforbruket.', 'Wir haben den Stromverbrauch halbiert.', ['halvert', 'halv', 'halvt'], 'halvert', 'B2-graf')
L.cw('Renten økte med to ___.', 'Der Zins stieg um zwei Prozentpunkte.', ['prosentpoeng', 'prosent poeng', 'poengprosent'], 'prosentpoeng', 'B2-graf')
L.cw('Alt ___ på at han har rett.', 'Alles deutet darauf hin, dass er recht hat.', ['tyder', 'tyr', 'tyde'], 'tyder', 'B2-graf')
L.cw('Økningen ___ høyere priser.', 'Der Anstieg ist auf höhere Preise zurückzuführen.', ['skyldes', 'skylder', 'skyldet'], 'skyldes', 'B2-graf')
L.cw('Veksten har flatet ___.', 'Das Wachstum hat sich abgeflacht.', ['ut', 'av', 'ned'], 'ut', 'B2-graf')
L.pick('Die Arbeitslosigkeit steigt von 3 % auf 4 %. Was ist korrekt?', ['Den økte med ett prosentpoeng.', 'Den økte med én prosent.', 'Den ble doblet.'], 'Den økte med ett prosentpoeng.', prompt='Rechnung', rule='B2-graf')
L.pick('Welcher Satz ist am vorsichtigsten formuliert?', ['Tallene tyder på at flere sykler.', 'Tallene beviser at alle sykler.', 'Alle vet at flere sykler.'], 'Tallene tyder på at flere sykler.', prompt='Deutung', rule='B2-graf')
L.fix('Ledigheten økte med 1 prosent, fra 3 til 4 prosent.', 'Ledigheten økte med ett prosentpoeng, fra 3 til 4 prosent.', 'word', 'Prozentpunkte.', 'B2-graf')
L.fix('Tallene beviser at sykling fører til færre ulykker.', 'Tallene tyder på en sammenheng mellom sykling og færre ulykker.', 'meaning', 'Zusammenhang ≠ Beweis.', 'B2-graf')
L.fix('Prisene toppet i 2022.', 'Prisene toppet seg i 2022.', 'missing', 'toppe seg.', 'B2-graf')
L.tno('Die Zahlen deuten darauf hin, dass mehr Leute von zu Hause arbeiten.', ['Tallene tyder på at flere jobber hjemmefra.', 'Tallene tyder på at flere jobber hjemme.'], 'B2-graf')
L.tno('Im Schnitt sind die Teilnehmer 35 Jahre alt.', ['I snitt er deltakerne 35 år.', 'I gjennomsnitt er deltakerne 35 år gamle.', 'I gjennomsnitt er deltakerne 35 år.'], 'B2-graf')
L.tno('Was ist die Ursache des Problems?', ['Hva er årsaken til problemet?'], 'B2-graf')
L.tde('Boligprisene toppet seg i 2022 og har siden flatet ut.', ['Die Wohnungspreise erreichten 2022 ihren Höhepunkt und haben sich seitdem abgeflacht.'], 'B2-graf')
L.word_in('halbieren', 'halvere', None, 'B2-graf')
L.word_in('Zusammenhang', 'sammenheng', None, 'B2-graf')
L.word_in('Durchschnitt', 'gjennomsnitt', None, 'B2-graf')
L.listen('Wann flachte der Anstieg ab?', 'Økningen har flatet ut etter 2021.', ['Nach 2021', 'Vor 2015', 'Im Jahr 2024'], 'Nach 2021')
L.listen('Was passierte mit den Autounfällen?', 'Antall bilulykker i sentrum er halvert.', ['Sie haben sich halbiert.', 'Sie haben sich verdoppelt.', 'Sie blieben gleich.'], 'Sie haben sich halbiert.')
L.listen_in('Schreibe die Zahl der Prozentpunkte als Ziffer.', 'Andelen økte fra seks til ti prosent, altså med fire prosentpoeng.', ['4', 'fire'])
L.dict('Tallene tyder på en sammenheng, men ikke nødvendigvis en årsak.', 'Die Zahlen deuten auf einen Zusammenhang hin, aber nicht unbedingt auf eine Ursache.')
L.dict('Antall elbiler ble tredoblet på fem år.', 'Die Zahl der E-Autos hat sich in fünf Jahren verdreifacht.')
L.describe('Beschreibe diese erfundenen Daten in 80–100 Wörtern und deute sie vorsichtig: Anteil der Norweger, die täglich Zeitung auf Papier lesen: 2000: 70 %, 2010: 50 %, 2020: 20 %, 2024: 18 %. Anteil, die Nachrichten auf dem Handy lesen: 2010: 10 %, 2024: 80 %.',
           ['halvere', 'flate ut', 'prosentpoeng', 'tyde på', 'skyldes', 'sammenheng'],
           'Andelen som leser papiravis daglig, har falt kraftig. I 2000 var den 70 prosent, i 2010 50 prosent og i 2020 bare 20 prosent. Fra 2000 til 2020 sank den altså med 50 prosentpoeng. Etter 2020 har nedgangen flatet ut, og i 2024 lå andelen på 18 prosent. Samtidig har andelen som leser nyheter på mobilen, skutt i været, fra 10 til 80 prosent. Tallene tyder på en klar sammenheng: Lesingen har flyttet fra papir til skjerm. Nedgangen kan også skyldes at mange aviser har blitt dyrere.',
           ['Präzise Verben.', 'Prozentpunkte korrekt.', 'Vorsichtige Deutung.'])
L.speak('Tallene tyder på en sammenheng, men sammenheng er ikke det samme som årsak.', 'Die Zahlen deuten auf einen Zusammenhang hin, aber Zusammenhang ist nicht dasselbe wie Ursache.')
L.save()
