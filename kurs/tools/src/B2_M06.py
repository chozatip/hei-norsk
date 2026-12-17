import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Erweiterte Partizipialattribute ----------------
L = Lesson('B2-M06-L01', 'Den nylig oppussede leiligheten',
           ['Erweiterte Partizipialattribute vor dem Substantiv verstehen', 'Die Formen des Perfektpartizips als Adjektiv sicher bilden', 'Lange Attribute in Relativsätze umformen und umgekehrt'], 'B2-M05-L03')
L.rule('B2-utvidet-partisipp', 'Erweiterte Partizipialattribute',
       ['Wie im Deutschen kann vor dem Substantiv ein Partizip mit Ergänzungen stehen: den nylig oppussede leiligheten (die kürzlich renovierte Wohnung).',
        'Das Partizip wird wie ein Adjektiv gebeugt: en oppusset leilighet – et oppusset hus – den oppussede leiligheten – oppussede leiligheter.',
        'Schwache Verben: -et → -ede (oppusset → oppussede, åpnet → åpnede), -t → -te (publisert → publiserte, solgt → solgte).',
        'Starke Verben: skrevet → den skrevne teksten, stjålet → den stjålne bilen, brukket → det brukne beinet, forsvunnet → den forsvunne katten.',
        'Stil: Lange Partizipialattribute sind typisch für Zeitungen und Sachtexte. Im Gespräch benutzt man lieber einen Relativsatz: leiligheten som nylig ble pusset opp.'],
       table=(['Infinitiv', 'unbestimmt', 'bestimmt / Plural'], [['pusse opp', 'oppusset', 'oppussede'], ['publisere', 'publisert', 'publiserte'], ['selge', 'solgt', 'solgte'], ['skrive', 'skrevet', 'skrevne'], ['stjele', 'stjålet', 'stjålne'], ['forsvinne', 'forsvunnet', 'forsvunne']]),
       ex=[('Den nylig publiserte rapporten viser store forskjeller.', 'Der kürzlich veröffentlichte Bericht zeigt große Unterschiede.'),
           ('Politiet fant den stjålne bilen i går.', 'Die Polizei fand gestern das gestohlene Auto.'),
           ('De i fjor ansatte lærerne får lønnsøkning.', 'Die im letzten Jahr eingestellten Lehrer bekommen eine Gehaltserhöhung.')],
       mistakes=[('den stjålet bilen', 'den stjålne bilen', 'Bestimmt: -ne bei starken Verben.'), ('et oppussede hus', 'et oppusset hus', 'Unbestimmt Singular: Grundform.')])
L.verb('pusse opp', 'renovieren', 'pusser opp', 'pusset opp', 'har pusset opp', 'Vi pusset opp kjøkkenet i fjor.', 'Wir haben letztes Jahr die Küche renoviert.')
L.verb('publisere', 'veröffentlichen', 'publiserer', 'publiserte', 'har publisert', 'Studien ble publisert i mai.', 'Die Studie wurde im Mai veröffentlicht.')
L.verb('stjele', 'stehlen', 'stjeler', 'stjal', 'har stjålet', 'Noen stjal sykkelen min.', 'Jemand hat mein Fahrrad gestohlen.')
L.verb('forsvinne', 'verschwinden', 'forsvinner', 'forsvant', 'har forsvunnet', 'Katten forsvant for en uke siden.', 'Die Katze ist vor einer Woche verschwunden.')
L.verb('ansette', 'einstellen (Personal)', 'ansetter', 'ansatte', 'har ansatt', 'Firmaet ansatte ti nye.', 'Die Firma stellte zehn Neue ein.')
L.noun('rapport', 'm', 'Bericht', 'rapporten', 'rapporter', 'rapportene', 'Rapporten kommer i juni.', 'Der Bericht kommt im Juni.')
L.noun('lønnsøkning', 'm', 'Gehaltserhöhung', 'lønnsøkningen', 'lønnsøkninger', 'lønnsøkningene', 'Alle fikk lønnsøkning.', 'Alle bekamen eine Gehaltserhöhung.')
L.noun('funn', 'n', 'Fund, Befund', 'funnet', 'funn', 'funnene', 'Funnene er overraskende.', 'Die Befunde sind überraschend.')
L.word('nylig', 'kürzlich, neulich', 'adv', 'Hun har nylig flyttet.', 'Sie ist kürzlich umgezogen.')
L.adj('omtalt', 'erwähnt, besprochen', 'omtalt', 'omtalte', 'Den omtalte boka er utsolgt.', 'Das besprochene Buch ist ausverkauft.')
L.examples([('Det nylig åpnede museet har allerede hatt 10 000 besøkende.', 'Das kürzlich eröffnete Museum hatte bereits 10 000 Besucher.'),
            ('Den forsvunne katten kom hjem etter tre uker.', 'Die verschwundene Katze kam nach drei Wochen nach Hause.'),
            ('De innsamlede pengene går til Røde Kors.', 'Das gesammelte Geld geht an das Rote Kreuz.'),
            ('Det skrevne ordet har stor makt.', 'Das geschriebene Wort hat große Macht.'),
            ('Hun gikk med et brukket bein i to måneder.', 'Sie lief zwei Monate mit einem gebrochenen Bein herum.')])
L.reading('Kort nytt', [('Den forrige uke stjålne Munch-grafikken er funnet.', 'Die letzte Woche gestohlene Munch-Grafik ist gefunden worden.'),
                        ('Det var en nylig ansatt vekter som oppdaget bildet i en container bak museet.', 'Ein kürzlich eingestellter Wachmann entdeckte das Bild in einem Container hinter dem Museum.'),
                        ('Det skadde bildet er nå sendt til konservering.', 'Das beschädigte Bild ist jetzt zur Restaurierung geschickt worden.'),
                        ('Ifølge den i går publiserte pressemeldingen har politiet ingen mistenkte.', 'Laut der gestern veröffentlichten Pressemitteilung hat die Polizei keine Verdächtigen.'),
                        ('Det oppussede museet åpner igjen på lørdag.', 'Das renovierte Museum öffnet am Samstag wieder.')],
          [('Wer fand das Bild?', ['Ein neu eingestellter Wachmann', 'Die Polizei', 'Ein Tourist'], 'Ein neu eingestellter Wachmann'),
           ('Wo lag das Bild?', ['In einem Container hinter dem Museum', 'Im Keller', 'Im Auto des Diebs'], 'In einem Container hinter dem Museum'),
           ('Wann öffnet das Museum wieder?', ['Am Samstag', 'Morgen', 'Im nächsten Monat'], 'Am Samstag')])
L.cw('Politiet fant den ___ bilen.', 'Die Polizei fand das gestohlene Auto.', ['stjålne', 'stjålet', 'stjal'], 'stjålne', 'B2-utvidet-partisipp')
L.cw('Vi kjøpte et nylig ___ hus.', 'Wir kauften ein kürzlich renoviertes Haus.', ['oppusset', 'oppussede', 'oppusse'], 'oppusset', 'B2-utvidet-partisipp')
L.cw('Den nylig ___ rapporten er kritisk.', 'Der kürzlich veröffentlichte Bericht ist kritisch.', ['publiserte', 'publisert', 'publiserer'], 'publiserte', 'B2-utvidet-partisipp')
L.cw('Den ___ katten kom hjem.', 'Die verschwundene Katze kam nach Hause.', ['forsvunne', 'forsvunnet', 'forsvant'], 'forsvunne', 'B2-utvidet-partisipp')
L.cw('Det ___ ordet har makt.', 'Das geschriebene Wort hat Macht.', ['skrevne', 'skrevet', 'skrev'], 'skrevne', 'B2-utvidet-partisipp')
L.cw('Hun har ___ flyttet.', 'Sie ist kürzlich umgezogen.', ['nylig', 'ny', 'nye'], 'nylig', 'B2-utvidet-partisipp')
L.adjf('den ___ bilen (selge)', 'bestimmte Form des Partizips', ['solgte'], 'B2-utvidet-partisipp')
L.adjf('et ___ bein (brekke)', 'unbestimmt, Neutrum', ['brukket'], 'B2-utvidet-partisipp')
L.adjf('de ___ pengene (samle inn)', 'bestimmt Plural', ['innsamlede', 'innsamlete'], 'B2-utvidet-partisipp')
L.mq('Rapporten som ble publisert i går, er kritisk.', ['Den i går publiserte rapporten er kritisk.'], 'Forme in ein Partizipialattribut um.', 'Partizipialattribut', 'B2-utvidet-partisipp')
L.mq('Den nylig oppussede leiligheten er dyr.', ['Leiligheten som nylig ble pusset opp, er dyr.', 'Leiligheten som nylig er pusset opp, er dyr.', 'Leiligheten som er pusset opp nylig, er dyr.'], 'Forme in einen Relativsatz um.', 'Relativsatz', 'B2-utvidet-partisipp')
L.fix('Vi fant den forsvunnet hunden.', 'Vi fant den forsvunne hunden.', 'form', 'Bestimmte Form: forsvunne.', 'B2-utvidet-partisipp')
L.fix('Han har et brukne bein.', 'Han har et brukket bein.', 'form', 'Unbestimmt Neutrum: brukket.', 'B2-utvidet-partisipp')
L.fix('De nylig ansatt lærerne er unge.', 'De nylig ansatte lærerne er unge.', 'form', 'Bestimmt Plural: ansatte.', 'B2-utvidet-partisipp')
L.tno('Die Polizei fand das gestohlene Fahrrad.', ['Politiet fant den stjålne sykkelen.', 'Politiet fant sykkelen som var stjålet.'], 'B2-utvidet-partisipp')
L.tno('Das kürzlich eröffnete Museum ist sehr beliebt.', ['Det nylig åpnede museet er veldig populært.', 'Det nylig åpnede museet er svært populært.'], 'B2-utvidet-partisipp')
L.tno('Die Befunde sind überraschend.', ['Funnene er overraskende.'], 'B2-utvidet-partisipp')
L.tde('De i fjor ansatte lærerne får lønnsøkning.', ['Die im letzten Jahr eingestellten Lehrer bekommen eine Gehaltserhöhung.', 'Die letztes Jahr eingestellten Lehrer bekommen eine Gehaltserhöhung.'], 'B2-utvidet-partisipp')
L.word_in('Bericht', 'rapport', None, 'B2-utvidet-partisipp')
L.word_in('renovieren', 'pusse opp', None, 'B2-utvidet-partisipp')
L.word_in('verschwinden', 'forsvinne', None, 'B2-utvidet-partisipp')
L.listen('Was wurde gefunden?', 'Den forrige uke stjålne Munch-grafikken er funnet.', ['Eine gestohlene Munch-Grafik', 'Ein verschwundener Hund', 'Ein gestohlenes Auto'], 'Eine gestohlene Munch-Grafik')
L.listen('Hat die Polizei Verdächtige?', 'Politiet har ingen mistenkte.', ['Nein', 'Ja, zwei', 'Ja, einen'], 'Nein')
L.dict('Den nylig publiserte rapporten viser store forskjeller.', 'Der kürzlich veröffentlichte Bericht zeigt große Unterschiede.')
L.dict('Politiet fant den stjålne bilen i går.', 'Die Polizei fand gestern das gestohlene Auto.')
L.message('Schreibe eine kurze Zeitungsmeldung (50–70 Wörter) über ein gefundenes oder verschwundenes Objekt. Benutze mindestens drei erweiterte Partizipialattribute (den nylig …, det forsvunne …, den i går …).',
          ['den stjålne', 'det forsvunne', 'den nylig …', 'den i går …'],
          'Den forsvunne hunden «Bamse» er funnet. Den ni år gamle labradoren ble borte under en tur i Nordmarka for to uker siden. En nylig pensjonert skogsarbeider fant den sultne hunden ved en hytte i går kveld. Ifølge den i dag publiserte meldingen fra eieren er Bamse i god form. – Vi er så takknemlige for all hjelp, sier den lettede eieren.',
          ['Mindestens drei Partizipialattribute.', 'Richtige Formen.', 'Nachrichtenstil.'], minWords=50)
L.speak('Den nylig oppussede leiligheten ble solgt i går.', 'Die kürzlich renovierte Wohnung wurde gestern verkauft.')
L.save()

# ---------------- L02 Präsenspartizip ----------------
L = Lesson('B2-M06-L02', 'Smilende og syngende: das Präsenspartizip',
           ['Das Präsenspartizip auf -ende bilden und verwenden', 'Feste Konstruktionen wie «komme gående» und «bli sittende» verstehen', 'Substantivierte Partizipien (de reisende) kennen'], 'B2-M06-L01')
L.rule('B2-presens-partisipp', 'Das Präsenspartizip (-ende)',
       ['Bildung: Infinitiv + -nde bzw. -ende: smile → smilende, gå → gående, synge → syngende, le → leende.',
        'Als Adjektiv, unveränderlich: en smilende jente, et sovende barn, de løpende hundene.',
        'Adverbial (wie?): Hun kom gående. (Sie kam zu Fuß.) – Han kom løpende. (Er kam angerannt.) – Typisch mit komme.',
        'bli + Partizip = bleiben, weiterhin: Hun ble sittende i bilen. (Sie blieb im Auto sitzen.) – Vi ble stående og prate. – Boka ble liggende på bordet.',
        'Substantiviert: en reisende (Reisender), de studerende, en gående (Fußgänger), de pårørende (Angehörige).',
        'Nicht übertreiben: Im Deutschen häufige Konstruktionen wie «der schnell wachsende Markt» sind auch norwegisch möglich (det raskt voksende markedet), aber in der Umgangssprache seltener.'],
       table=(['Verwendung', 'Beispiel', 'Deutsch'], [['Adjektiv', 'et sovende barn', 'ein schlafendes Kind'], ['komme + P.', 'Han kom syklende.', 'Er kam mit dem Rad.'], ['bli + P.', 'Vi ble sittende lenge.', 'Wir blieben lange sitzen.'], ['Substantiv', 'de reisende', 'die Reisenden'], ['Adverb', 'Det er overraskende bra.', 'Es ist überraschend gut.']]),
       ex=[('Et gråtende barn satt alene på benken.', 'Ein weinendes Kind saß allein auf der Bank.'),
           ('Hunden kom løpende da jeg ropte.', 'Der Hund kam angerannt, als ich rief.'),
           ('Alle reisende må vise pass.', 'Alle Reisenden müssen ihren Pass zeigen.')],
       mistakes=[('Hun ble sitte i bilen.', 'Hun ble sittende i bilen.', 'bli + Präsenspartizip.'), ('en smilet jente', 'en smilende jente', 'Präsenspartizip: -ende.')])
L.verb('gråte', 'weinen', 'gråter', 'gråt', 'har grått', 'Babyen gråt hele natta.', 'Das Baby weinte die ganze Nacht.')
L.verb('rope', 'rufen', 'roper', 'ropte', 'har ropt', 'Hun ropte på hunden.', 'Sie rief nach dem Hund.')
L.verb('vokse', 'wachsen', 'vokser', 'vokste', 'har vokst', 'Byen vokser raskt.', 'Die Stadt wächst schnell.')
L.verb('prate', 'plaudern', 'prater', 'pratet', 'har pratet', 'Vi ble stående og prate.', 'Wir blieben stehen und plauderten.')
L.noun('fotgjenger', 'm', 'Fußgänger(in)', 'fotgjengeren', 'fotgjengere', 'fotgjengerne', 'Fotgjengere må bruke fortauet.', 'Fußgänger müssen den Bürgersteig benutzen.')
L.phrase('de pårørende', 'die Angehörigen', 'De pårørende er varslet.', 'Die Angehörigen sind benachrichtigt.')
L.phrase('en reisende', 'ein(e) Reisende(r)', 'Alle reisende må vise billett.', 'Alle Reisenden müssen ihre Fahrkarte zeigen.')
L.adj('overraskende', 'überraschend', 'overraskende', 'overraskende', 'Resultatet var overraskende godt.', 'Das Ergebnis war überraschend gut.')
L.adj('irriterende', 'ärgerlich, nervig', 'irriterende', 'irriterende', 'Det er irriterende når bussen er sen.', 'Es ist nervig, wenn der Bus spät ist.')
L.adj('avgjørende', 'entscheidend', 'avgjørende', 'avgjørende', 'Det var et avgjørende øyeblikk.', 'Das war ein entscheidender Moment.')
L.examples([('Hun kom syklende til jobb i regnet.', 'Sie kam im Regen mit dem Rad zur Arbeit.'),
            ('Vi ble sittende på kafeen til midnatt.', 'Wir blieben bis Mitternacht im Café sitzen.'),
            ('Nøklene ble liggende igjen på kjøkkenbenken.', 'Die Schlüssel blieben auf der Küchenarbeitsplatte liegen.'),
            ('Det er et raskt voksende marked.', 'Es ist ein schnell wachsender Markt.'),
            ('De pårørende fikk beskjed med en gang.', 'Die Angehörigen wurden sofort benachrichtigt.')])
L.dialog('Etter festen', 'Zwei Freunde sprechen am nächsten Tag über eine Party.', ('Ola', 'Siri'), [
    ('A', 'Når kom du hjem i går?', 'Wann bist du gestern nach Hause gekommen?'),
    ('B', 'Sent! Vi ble sittende og prate til tre.', 'Spät! Wir blieben bis drei sitzen und plauderten.'),
    ('A', 'Og hvordan kom du deg hjem?', 'Und wie bist du nach Hause gekommen?'),
    ('B', 'Jeg kom gående. Det var overraskende varmt ute.', 'Ich bin zu Fuß gekommen. Es war überraschend warm draußen.'),
    ('A', 'Jeg så Per komme løpende etter bussen.', 'Ich habe Per hinter dem Bus herrennen sehen.'),
    ('B', 'Ja, jakka hans ble liggende igjen hos Lise, så han må hente den i dag.', 'Ja, seine Jacke ist bei Lise liegen geblieben, also muss er sie heute holen.')])
L.cw('Et ___ barn satt på benken.', 'Ein weinendes Kind saß auf der Bank.', ['gråtende', 'grått', 'gråte'], 'gråtende', 'B2-presens-partisipp')
L.cw('Hunden kom ___ da jeg ropte.', 'Der Hund kam angerannt, als ich rief.', ['løpende', 'løpt', 'å løpe'], 'løpende', 'B2-presens-partisipp')
L.cw('Vi ble ___ på kafeen til midnatt.', 'Wir blieben bis Mitternacht im Café sitzen.', ['sittende', 'sitte', 'sittet'], 'sittende', 'B2-presens-partisipp')
L.cw('Alle ___ må vise pass.', 'Alle Reisenden müssen den Pass zeigen.', ['reisende', 'reiser', 'reiste'], 'reisende', 'B2-presens-partisipp')
L.cw('Resultatet var ___ godt.', 'Das Ergebnis war überraschend gut.', ['overraskende', 'overrasket', 'overraske'], 'overraskende', 'B2-presens-partisipp')
L.cw('Det var et ___ øyeblikk.', 'Das war ein entscheidender Moment.', ['avgjørende', 'avgjort', 'avgjøre'], 'avgjørende', 'B2-presens-partisipp')
L.vconj('synge → Präsenspartizip', 'Infinitiv + -nde', ['syngende'], 'B2-presens-partisipp')
L.vconj('gå → Präsenspartizip', 'Infinitiv + -ende', ['gående'], 'B2-presens-partisipp')
L.vconj('le → Präsenspartizip', 'Infinitiv + -ende', ['leende'], 'B2-presens-partisipp')
L.fix('Boka ble ligge på bordet.', 'Boka ble liggende på bordet.', 'form', 'bli + Präsenspartizip.', 'B2-presens-partisipp')
L.fix('Han kom løpt mot meg.', 'Han kom løpende mot meg.', 'form', 'komme + Präsenspartizip.', 'B2-presens-partisipp')
L.fix('Det er veldig irritert når toget er sent.', 'Det er veldig irriterende når toget er sent.', 'form', 'Eigenschaft der Sache: -ende.', 'B2-presens-partisipp')
L.tno('Wir blieben stehen und plauderten.', ['Vi ble stående og prate.', 'Vi ble stående og prate sammen.'], 'B2-presens-partisipp')
L.tno('Sie kam zu Fuß.', ['Hun kom gående.'], 'B2-presens-partisipp')
L.tno('Die Angehörigen sind benachrichtigt.', ['De pårørende er varslet.', 'De pårørende har fått beskjed.'], 'B2-presens-partisipp')
L.tde('Nøklene ble liggende igjen på kjøkkenbenken.', ['Die Schlüssel blieben auf der Küchenarbeitsplatte liegen.', 'Die Schlüssel sind auf der Arbeitsplatte liegen geblieben.'], 'B2-presens-partisipp')
L.word_in('Fußgänger', ['fotgjenger', 'gående'], None, 'B2-presens-partisipp')
L.word_in('entscheidend', 'avgjørende', None, 'B2-presens-partisipp')
L.word_in('weinen', 'gråte', None, 'B2-presens-partisipp')
L.listen('Wie kam Siri nach Hause?', 'Jeg kom gående. Det var overraskende varmt ute.', ['Zu Fuß', 'Mit dem Bus', 'Mit dem Taxi'], 'Zu Fuß')
L.listen('Was hat Per vergessen?', 'Jakka hans ble liggende igjen hos Lise.', ['Seine Jacke', 'Seinen Schlüssel', 'Sein Handy'], 'Seine Jacke')
L.dict('Hunden kom løpende da jeg ropte.', 'Der Hund kam angerannt, als ich rief.')
L.dict('Vi ble sittende og prate til midnatt.', 'Wir blieben bis Mitternacht sitzen und plauderten.')
L.describe('Beschreibe eine Szene auf einem Bahnhof, Markt oder Spielplatz (6–8 Sätze). Benutze mindestens fünf Präsenspartizipien (als Adjektiv, mit komme oder bli, substantiviert).',
           ['-ende als Adjektiv', 'komme + -ende', 'bli + -ende', 'de reisende'],
           'På Oslo S er det fullt av reisende. En stressende mann kommer løpende med en stor koffert. Ved kiosken står et smilende par og deler en kanelbolle. Et gråtende barn har mistet mammaen sin, men en vennlig vekter tar seg av det. To studenter blir sittende på en benk og spille gitar. Musikken er overraskende god, og flere reisende blir stående og høre på.',
           ['Fünf Präsenspartizipien.', 'Lebendige Beschreibung.'])
L.speak('Vi ble sittende og prate, og så kom han løpende inn.', 'Wir blieben sitzen und plauderten, und dann kam er hereingerannt.')
L.save()

# ---------------- L03 Partizipialphrasen ----------------
L = Lesson('B2-M06-L03', 'Sett utenfra: Partizipialphrasen',
           ['Feste Partizipialphrasen wie «sett utenfra», «alt tatt i betraktning» verstehen und benutzen', 'Nebensätze durch kurze Partizipialphrasen ersetzen', 'Stil von Sachtexten erkennen'], 'B2-M06-L02')
L.rule('B2-partisipp-frase', 'Partizipialphrasen',
       ['Eine Partizipialphrase ersetzt einen Nebensatz und macht den Text kompakter – vor allem in Sachtexten.',
        'Feste Ausdrücke: sett utenfra (von außen betrachtet), sett i et historisk perspektiv, alt tatt i betraktning (alles in allem), regnet i kroner (in Kronen gerechnet), forutsatt at (vorausgesetzt), bortsett fra (abgesehen von), sammenlignet med (verglichen mit).',
        'Mit Komma abgetrennt am Satzanfang, danach Inversion: Sett utenfra ser alt perfekt ut. – Sammenlignet med i fjor er prisene høyere.',
        'Freie Phrasen (eher schriftlich): Født i Bergen, flyttet hun til Oslo som tjueåring. – Ferdig med arbeidet, gikk han hjem.',
        'Achtung: Das Subjekt der Phrase muss dasselbe sein wie das des Hauptsatzes. Falsch: *Født i Bergen, flyttet familien hennes … (wenn sie gemeint ist).'],
       table=(['Phrase', 'Deutsch'], [['sett utenfra', 'von außen betrachtet'], ['alt tatt i betraktning', 'alles in allem'], ['sammenlignet med', 'verglichen mit'], ['bortsett fra', 'abgesehen von'], ['regnet i kroner', 'in Kronen gerechnet'], ['født i …', 'geboren in …']]),
       ex=[('Sett utenfra virker de lykkelige.', 'Von außen betrachtet wirken sie glücklich.'),
           ('Alt tatt i betraktning var det en vellykket tur.', 'Alles in allem war es eine gelungene Tour.'),
           ('Født i Tromsø, flyttet hun til Oslo som tjueåring.', 'Geboren in Tromsø, zog sie mit zwanzig nach Oslo.')],
       mistakes=[('Sammenlignet med i fjor, prisene er høyere.', 'Sammenlignet med i fjor er prisene høyere.', 'Nach der Phrase: Inversion.'), ('Bortsett av vær, var turen fin.', 'Bortsett fra været var turen fin.', 'bortsett fra.')])
L.phrase('sett utenfra', 'von außen betrachtet', 'Sett utenfra ser huset lite ut.', 'Von außen betrachtet sieht das Haus klein aus.')
L.phrase('alt tatt i betraktning', 'alles in allem', 'Alt tatt i betraktning er jeg fornøyd.', 'Alles in allem bin ich zufrieden.')
L.phrase('sammenlignet med', 'verglichen mit', 'Sammenlignet med Tyskland er Norge dyrt.', 'Verglichen mit Deutschland ist Norwegen teuer.')
L.phrase('bortsett fra', 'abgesehen von', 'Bortsett fra regnet var det en fin dag.', 'Abgesehen vom Regen war es ein schöner Tag.')
L.phrase('ta i betraktning', 'berücksichtigen', 'Vi må ta prisen i betraktning.', 'Wir müssen den Preis berücksichtigen.')
L.verb('sammenligne', 'vergleichen', 'sammenligner', 'sammenlignet', 'har sammenlignet', 'Ikke sammenlign deg med andre.', 'Vergleich dich nicht mit anderen.')
L.verb('virke', 'wirken, funktionieren', 'virker', 'virket', 'har virket', 'Han virker sliten.', 'Er wirkt müde.')
L.noun('perspektiv', 'n', 'Perspektive', 'perspektivet', 'perspektiver', 'perspektivene', 'Sett i et historisk perspektiv er dette nytt.', 'Historisch gesehen ist das neu.')
L.noun('betraktning', 'm', 'Betrachtung, Erwägung', 'betraktningen', 'betraktninger', 'betraktningene', 'Det er flere betraktninger å gjøre.', 'Es gibt mehrere Erwägungen.')
L.adj('vellykket', 'gelungen, erfolgreich', 'vellykket', 'vellykkede', 'Det var en vellykket kveld.', 'Es war ein gelungener Abend.')
L.examples([('Sammenlignet med andre land har Norge lav arbeidsledighet.', 'Verglichen mit anderen Ländern hat Norwegen eine niedrige Arbeitslosigkeit.'),
            ('Regnet i kroner er det en stor økning.', 'In Kronen gerechnet ist es ein großer Anstieg.'),
            ('Sett i et historisk perspektiv er dette en ny utvikling.', 'Historisch gesehen ist das eine neue Entwicklung.'),
            ('Bortsett fra noen små feil er oppgaven veldig bra.', 'Abgesehen von ein paar kleinen Fehlern ist die Aufgabe sehr gut.'),
            ('Ferdig med eksamen, dro hun rett på hytta.', 'Mit der Prüfung fertig, fuhr sie direkt in die Hütte.')])
L.reading('Et liv i to land', [('Født i Hamburg i 1965, kom Klaus til Norge som ung ingeniør.', 'Geboren 1965 in Hamburg, kam Klaus als junger Ingenieur nach Norwegen.'),
                               ('Sett utenfra var det et modig valg, men for ham var det naturlig.', 'Von außen betrachtet war es eine mutige Entscheidung, aber für ihn war es natürlich.'),
                               ('Sammenlignet med Hamburg var Stavanger liten og stille.', 'Verglichen mit Hamburg war Stavanger klein und ruhig.'),
                               ('Bortsett fra været likte han alt med Norge fra første dag.', 'Abgesehen vom Wetter mochte er vom ersten Tag an alles an Norwegen.'),
                               ('Alt tatt i betraktning angrer han ikke et sekund.', 'Alles in allem bereut er keine Sekunde.')],
          [('Wann wurde Klaus geboren?', ['1965', '1956', '1985'], '1965'),
           ('Was mochte er an Norwegen nicht?', ['Das Wetter', 'Das Essen', 'Die Arbeit'], 'Das Wetter'),
           ('Bereut er seine Entscheidung?', ['Nein, keine Sekunde', 'Ja, manchmal', 'Ja, sehr'], 'Nein, keine Sekunde')])
L.cw('___ utenfra virker alt perfekt.', 'Von außen betrachtet wirkt alles perfekt.', ['Sett', 'Sitt', 'Sette'], 'Sett', 'B2-partisipp-frase')
L.cw('Alt tatt i ___ var turen fin.', 'Alles in allem war die Tour schön.', ['betraktning', 'betrakting', 'betrakte'], 'betraktning', 'B2-partisipp-frase')
L.cw('Sammenlignet med i fjor ___ prisene høyere.', 'Verglichen mit letztem Jahr sind die Preise höher.', ['er', 'prisene er', 'var i morgen'], 'er', 'B2-partisipp-frase')
L.cw('Bortsett ___ regnet var det en fin dag.', 'Abgesehen vom Regen war es ein schöner Tag.', ['fra', 'av', 'med'], 'fra', 'B2-partisipp-frase')
L.cw('Det var en ___ kveld.', 'Es war ein gelungener Abend.', ['vellykket', 'vellykkede', 'velkommen'], 'vellykket', 'B2-partisipp-frase')
L.cw('Han ___ sliten.', 'Er wirkt müde.', ['virker', 'verker', 'virket seg'], 'virker', 'B2-partisipp-frase')
L.mq('Hvis man ser det utenfra, ser det enkelt ut.', ['Sett utenfra ser det enkelt ut.'], 'Ersetze den Nebensatz durch eine Partizipialphrase.', 'Partizipialphrase', 'B2-partisipp-frase')
L.mq('Hvis vi sammenligner med i fjor, har vi solgt mer.', ['Sammenlignet med i fjor har vi solgt mer.'], 'Ersetze den Nebensatz durch eine Partizipialphrase.', 'Partizipialphrase', 'B2-partisipp-frase')
L.mq('Når man tar alt i betraktning, var det et godt år.', ['Alt tatt i betraktning var det et godt år.'], 'Ersetze den Nebensatz durch eine Partizipialphrase.', 'Partizipialphrase', 'B2-partisipp-frase')
L.fix('Sett utenfra, huset ser lite ut.', 'Sett utenfra ser huset lite ut.', 'order', 'Nach der Phrase: Inversion.', 'B2-partisipp-frase')
L.fix('Sammenlignet av Sverige er Norge dyrere.', 'Sammenlignet med Sverige er Norge dyrere.', 'preposition', 'sammenlignet med.', 'B2-partisipp-frase')
L.fix('Bortsett fra noen feil, oppgaven er bra.', 'Bortsett fra noen feil er oppgaven bra.', 'order', 'Nach der Phrase: Inversion.', 'B2-partisipp-frase')
L.tno('Alles in allem bin ich zufrieden.', ['Alt tatt i betraktning er jeg fornøyd.'], 'B2-partisipp-frase')
L.tno('Verglichen mit Deutschland ist Norwegen teuer.', ['Sammenlignet med Tyskland er Norge dyrt.'], 'B2-partisipp-frase')
L.tno('Abgesehen vom Wetter war es ein guter Urlaub.', ['Bortsett fra været var det en god ferie.'], 'B2-partisipp-frase')
L.tde('Født i Tromsø, flyttet hun til Oslo som tjueåring.', ['Geboren in Tromsø, zog sie mit zwanzig nach Oslo.', 'In Tromsø geboren, zog sie mit zwanzig nach Oslo.'], 'B2-partisipp-frase')
L.word_in('vergleichen', 'sammenligne', None, 'B2-partisipp-frase')
L.word_in('berücksichtigen', 'ta i betraktning', None, 'B2-partisipp-frase')
L.word_in('gelungen', 'vellykket', None, 'B2-partisipp-frase')
L.listen('Wie war Stavanger im Vergleich zu Hamburg?', 'Sammenlignet med Hamburg var Stavanger liten og stille.', ['Klein und ruhig', 'Groß und laut', 'Teuer und modern'], 'Klein und ruhig')
L.listen('Was sagt der letzte Satz?', 'Alt tatt i betraktning angrer han ikke et sekund.', ['Er bereut nichts.', 'Er will zurück.', 'Er ist unsicher.'], 'Er bereut nichts.')
L.dict('Sett utenfra virker de lykkelige.', 'Von außen betrachtet wirken sie glücklich.')
L.dict('Alt tatt i betraktning var det en vellykket tur.', 'Alles in allem war es eine gelungene Tour.')
L.essay('Vergleiche das Leben in deinem Heimatland mit dem Leben in Norwegen (100–120 Wörter). Benutze mindestens vier Partizipialphrasen (sammenlignet med, sett utenfra, bortsett fra, alt tatt i betraktning, regnet i …).',
        ['sammenlignet med', 'sett utenfra', 'bortsett fra', 'alt tatt i betraktning', 'Inversion'],
        'Sammenlignet med Tyskland er Norge et lite land med mye natur. Sett utenfra virker nordmenn kanskje litt reserverte, men når man blir kjent med dem, er de varme og hjelpsomme. Regnet i euro er nesten alt dyrere i Norge, spesielt mat og alkohol. Til gjengjeld er lønningene høyere. Bortsett fra prisene og de mørke vintrene er hverdagen ganske lik: Man jobber, handler og henter barna i barnehagen. Friluftslivet er derimot mye viktigere i Norge. Alt tatt i betraktning trives jeg godt her, selv om jeg savner tysk brød.',
        ['Vier Partizipialphrasen.', 'Inversion nach der Phrase.', 'Klarer Vergleich.'], minWords=100)
L.speak('Sammenlignet med i fjor er prisene høyere, men alt tatt i betraktning går det bra.', 'Verglichen mit letztem Jahr sind die Preise höher, aber alles in allem geht es gut.')
L.save()
