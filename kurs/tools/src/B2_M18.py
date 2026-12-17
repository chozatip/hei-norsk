import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Nachrichtensprache ----------------
L = Lesson('B2-M18-L01', 'Dagsrevyen: Nachrichtensprache verstehen',
           ['Typische Formeln aus Radio- und Fernsehnachrichten verstehen', 'Den Wortschatz von Polizei- und Gerichtsmeldungen kennen', 'Eine kurze Nachricht selbst formulieren'], 'B2-M17-L03')
L.rule('B2-nyhetsformler', 'Formeln der gesprochenen Nachrichten',
       ['Nachrichten nennen fast immer die Quelle: Ifølge NRK … (laut) – Politiet opplyser at … – Det melder Reuters. – Det bekrefter kommunen overfor NTB. (gegenüber)',
        'Unsichere Informationen: Det meldes om flere skadde. (Es wird von … berichtet) – Det skal ha brent i flere timer. (soll gebrannt haben) – Etter det NRK erfarer … (nach Informationen von NRK)',
        'Polizei und Gericht – die Stufen: mistenkt (verdächtigt) → pågrepet (festgenommen) → siktet (beschuldigt, Ermittlungsverfahren) → tiltalt (angeklagt) → dømt (verurteilt) / frifunnet (freigesprochen).',
        'Typischer Aufbau: Das Wichtigste zuerst (Hva skjedde, hvor, når?), dann Details und Zitate, zuletzt Hintergrund.',
        'Zeit in Meldungen: i natt (heute Nacht / letzte Nacht), i morges (heute Morgen), i ettermiddag (heute Nachmittag), i går kveld (gestern Abend).'],
       table=(['Formel', 'Bedeutung'], [['Ifølge politiet …', 'Laut Polizei …'], ['Det meldes om …', 'Es wird von … berichtet'], ['… skal ha …', 'soll … haben (unbestätigt)'], ['Etter det NRK erfarer …', 'Nach Informationen von NRK …'], ['… bekrefter overfor NTB', 'bestätigt gegenüber NTB'], ['Saken oppdateres.', 'Die Meldung wird aktualisiert.']]),
       ex=[('Ifølge politiet ble ingen alvorlig skadet.', 'Laut Polizei wurde niemand schwer verletzt.'),
           ('Mannen skal ha kjørt for fort.', 'Der Mann soll zu schnell gefahren sein.'),
           ('En kvinne i 30-årene er siktet for ran.', 'Eine Frau in den Dreißigern ist wegen Raubes beschuldigt.')],
       mistakes=[('Mannen er tiltalt (direkt nach der Festnahme).', 'Mannen er pågrepet og siktet.', 'tiltalt kommt erst später (Anklage).'), ('Ifølge av politiet …', 'Ifølge politiet …', 'ifølge ohne Präposition.')])
L.noun('melding', 'm', 'Meldung', 'meldingen', 'meldinger', 'meldingene', 'Politiet fikk meldingen klokka tre.', 'Die Polizei bekam die Meldung um drei Uhr.')
L.noun('ulykke', 'm', 'Unfall, Unglück', 'ulykken', 'ulykker', 'ulykkene', 'Ulykken skjedde på E6 i natt.', 'Der Unfall geschah heute Nacht auf der E6.', defSgAlt='ulykka')
L.noun('vitne', 'n', 'Zeuge, Zeugin', 'vitnet', 'vitner', 'vitnene', 'Politiet søker etter vitner.', 'Die Polizei sucht nach Zeugen.')
L.noun('rettssak', 'm', 'Gerichtsprozess', 'rettssaken', 'rettssaker', 'rettssakene', 'Rettssaken starter i januar.', 'Der Prozess beginnt im Januar.')
L.adj('siktet', 'beschuldigt (im Ermittlungsverfahren)', 'siktet', 'siktede', 'Han er siktet for innbrudd.', 'Er ist wegen Einbruchs beschuldigt.')
L.adj('tiltalt', 'angeklagt', 'tiltalt', 'tiltalte', 'Hun er tiltalt for bedrageri.', 'Sie ist wegen Betrugs angeklagt.')
L.verb('melde', 'melden, berichten', 'melder', 'meldte', 'har meldt', 'Det melder NTB.', 'Das meldet NTB.')
L.verb('pågripe', 'festnehmen', 'pågriper', 'pågrep', 'har pågrepet', 'Politiet pågrep to menn i natt.', 'Die Polizei nahm heute Nacht zwei Männer fest.')
L.verb('bekrefte', 'bestätigen', 'bekrefter', 'bekreftet', 'har bekreftet', 'Kommunen bekrefter saken.', 'Die Gemeinde bestätigt die Sache.')
L.verb('frifinne', 'freisprechen', 'frifinner', 'frifant', 'har frifunnet', 'Hun ble frifunnet i lagmannsretten.', 'Sie wurde vom Berufungsgericht freigesprochen.')
L.word('ifølge', 'laut, zufolge', 'prep', 'Ifølge meldingen blir det storm.', 'Laut der Meldung gibt es Sturm.')
L.examples([('Det meldes om kø på flere veier rundt Oslo.', 'Es wird von Stau auf mehreren Straßen rund um Oslo berichtet.'),
            ('Etter det NRK erfarer, skal statsministeren gå av.', 'Nach Informationen von NRK soll die Ministerpräsidentin zurücktreten.'),
            ('Politiet søker etter vitner som var i området i går kveld.', 'Die Polizei sucht nach Zeugen, die gestern Abend in der Gegend waren.'),
            ('Mannen ble dømt til to års fengsel.', 'Der Mann wurde zu zwei Jahren Gefängnis verurteilt.'),
            ('Saken oppdateres.', 'Die Meldung wird aktualisiert.')])
L.reading('Nyhetssending kl. 07', [('God morgen, her er nyhetene.', 'Guten Morgen, hier sind die Nachrichten.'),
                                    ('En mann i 40-årene er pågrepet etter et ran av en bensinstasjon i Drammen i natt.', 'Ein Mann in den Vierzigern ist nach einem Überfall auf eine Tankstelle in Drammen heute Nacht festgenommen worden.'),
                                    ('Ifølge politiet skal han ha truet de ansatte med kniv.', 'Laut Polizei soll er die Angestellten mit einem Messer bedroht haben.'),
                                    ('Ingen ble fysisk skadet. Mannen er siktet for grovt ran, opplyser operasjonslederen.', 'Niemand wurde körperlich verletzt. Der Mann ist wegen schweren Raubes beschuldigt, teilt der Einsatzleiter mit.'),
                                    ('Politiet søker fortsatt etter vitner. Saken oppdateres.', 'Die Polizei sucht weiterhin nach Zeugen. Die Meldung wird aktualisiert.')],
          [('Was ist passiert?', ['Ein Überfall auf eine Tankstelle', 'Ein Verkehrsunfall', 'Ein Brand'], 'Ein Überfall auf eine Tankstelle'),
           ('Was bedeutet «skal ha truet» hier?', ['Er soll gedroht haben (nicht bestätigt).', 'Er muss drohen.', 'Er wird drohen.'], 'Er soll gedroht haben (nicht bestätigt).'),
           ('Welchen Status hat der Mann jetzt?', ['Er ist beschuldigt (siktet).', 'Er ist verurteilt.', 'Er ist freigesprochen.'], 'Er ist beschuldigt (siktet).')])
L.cw('___ politiet ble ingen skadet.', 'Laut Polizei wurde niemand verletzt.', ['Ifølge', 'Etter', 'Fra'], 'Ifølge', 'B2-nyhetsformler')
L.cw('Det ___ om flere skadde.', 'Es wird von mehreren Verletzten berichtet.', ['meldes', 'melder', 'meldt'], 'meldes', 'B2-nyhetsformler')
L.cw('Mannen skal ___ kjørt for fort.', 'Der Mann soll zu schnell gefahren sein.', ['ha', 'være', 'bli'], 'ha', 'B2-nyhetsformler')
L.cw('Politiet ___ to menn i natt.', 'Die Polizei nahm heute Nacht zwei Männer fest.', ['pågrep', 'pågriper', 'pågrepet'], 'pågrep', 'B2-nyhetsformler')
L.cw('Hun ble ___ i lagmannsretten.', 'Sie wurde vom Berufungsgericht freigesprochen.', ['frifunnet', 'frifant', 'frifinne'], 'frifunnet', 'B2-nyhetsformler')
L.cw('Politiet søker etter ___.', 'Die Polizei sucht nach Zeugen.', ['vitner', 'vitne', 'vitnene'], 'vitner', 'B2-nyhetsformler')
L.pick('Was kommt in einem Strafverfahren zuerst?', ['siktet', 'tiltalt', 'dømt'], 'siktet', prompt='Reihenfolge', rule='B2-nyhetsformler')
L.pick('Welche Formulierung zeigt, dass eine Information noch nicht bestätigt ist?', ['Brannen skal ha startet på kjøkkenet.', 'Brannen startet på kjøkkenet.', 'Brannen har startet på kjøkkenet.'], 'Brannen skal ha startet på kjøkkenet.', prompt='Unsicherheit', rule='B2-nyhetsformler')
L.fix('Ifølge av NRK er veien stengt.', 'Ifølge NRK er veien stengt.', 'extra', 'ifølge ohne «av».', 'B2-nyhetsformler')
L.fix('Det bekrefter kommunen til NTB.', 'Det bekrefter kommunen overfor NTB.', 'preposition', 'bekrefte overfor.', 'B2-nyhetsformler')
L.fix('Mannen skal ha være full.', 'Mannen skal ha vært full.', 'form', 'skal ha + Partizip.', 'B2-nyhetsformler')
L.tno('Laut Polizei wurde niemand schwer verletzt.', ['Ifølge politiet ble ingen alvorlig skadet.', 'Ifølge politiet ble ingen hardt skadet.'], 'B2-nyhetsformler')
L.tno('Die Polizei sucht nach Zeugen.', ['Politiet søker etter vitner.', 'Politiet leter etter vitner.'], 'B2-nyhetsformler')
L.tno('Der Prozess beginnt im Januar.', ['Rettssaken starter i januar.', 'Rettssaken begynner i januar.'], 'B2-nyhetsformler')
L.tde('Etter det NRK erfarer, skal statsministeren gå av.', ['Nach Informationen von NRK soll die Ministerpräsidentin zurücktreten.', 'Nach Informationen von NRK soll der Ministerpräsident zurücktreten.'], 'B2-nyhetsformler')
L.word_in('festnehmen', 'pågripe', None, 'B2-nyhetsformler')
L.word_in('bestätigen', 'bekrefte', None, 'B2-nyhetsformler')
L.word_in('Unfall', 'ulykke', None, 'B2-nyhetsformler')
L.listen('Wo fand der Überfall statt?', 'En mann er pågrepet etter et ran av en bensinstasjon i Drammen i natt.', ['In Drammen', 'In Bergen', 'In Oslo'], 'In Drammen')
L.listen('Wann geschah der Unfall?', 'Ulykken skjedde på E6 i natt.', ['Heute Nacht', 'Gestern Mittag', 'Vor einer Woche'], 'Heute Nacht')
L.listen_in('Wie viele Jahre Gefängnis bekam der Mann? Schreibe die Zahl.', 'Mannen ble dømt til tre års fengsel i Oslo tingrett.', ['3', 'tre'])
L.dict('Ifølge politiet skal han ha truet de ansatte med kniv.', 'Laut Polizei soll er die Angestellten mit einem Messer bedroht haben.')
L.dict('Politiet søker etter vitner som var i området i går kveld.', 'Die Polizei sucht nach Zeugen, die gestern Abend in der Gegend waren.')
L.message('Schreibe eine kurze Radionachricht (50–70 Wörter) über dieses Ereignis: Brand in einem Wohnhaus in Trondheim heute Nacht, 20 Personen evakuiert, zwei leicht verletzt, Ursache unklar, vielleicht eine Kerze.',
          ['ifølge', 'det meldes om', 'skal ha', 'opplyser', 'i natt'],
          'Det brant i et boligbygg i Trondheim i natt. Ifølge brannvesenet ble 20 personer evakuert. To personer ble lettere skadet og er kjørt til sykehus. Det er ennå ikke kjent hva som forårsaket brannen, men den skal ha startet i en leilighet i tredje etasje. – Vi undersøker om et stearinlys kan være årsaken, opplyser politiet. Saken oppdateres.',
          ['Wichtigstes zuerst.', 'Quelle genannt.', 'Unsicheres mit «skal ha».'], minWords=45)
L.speak('Ifølge politiet ble ingen alvorlig skadet. Saken oppdateres.', 'Laut Polizei wurde niemand schwer verletzt. Die Meldung wird aktualisiert.')
L.save()

# ---------------- L02 Redeverben ----------------
L = Lesson('B2-M18-L02', 'Hevder, innrømmer, avviser: Wer sagt was?',
           ['Redeverben mit ihrer Bedeutungsnuance verstehen', 'Aussagen anderer neutral oder wertend wiedergeben', 'Die Haltung eines Journalisten an seinen Verben erkennen'], 'B2-M18-L01')
L.rule('B2-referatverb', 'Redeverben und ihre Nuancen',
       ['Neutral: si, fortelle, opplyse (mitteilen), uttale (äußern), forklare.',
        'Distanz / Zweifel: hevde (behaupten), påstå (behaupten, oft: ohne Beweis). Wer «påstår» schreibt, zweifelt oft.',
        'Zugeben oder bestreiten: innrømme (zugeben), erkjenne (einräumen), benekte (bestreiten, leugnen), avvise (zurückweisen).',
        'Betonen und warnen: understreke (unterstreichen), presisere (präzisieren, klarstellen), advare mot (warnen vor), varsle (ankündigen; Missstände melden).',
        'Gefühle: beklage (bedauern), kritisere, rose (loben), true med (drohen mit).',
        'Konstruktion: Verb + at-Satz (Hun hevder at …) oder Verb + Objekt (Han avviser kritikken). Vorsicht: innrømme noe / benekte noe / beklage noe – ohne Präposition.'],
       table=(['Verb', 'Deutsch', 'Haltung'], [['opplyse', 'mitteilen', 'neutral'], ['hevde', 'behaupten', 'leichte Distanz'], ['påstå', 'behaupten', 'Zweifel'], ['innrømme', 'zugeben', 'Schuld'], ['benekte', 'bestreiten', 'Abwehr'], ['avvise', 'zurückweisen', 'Abwehr'], ['understreke', 'betonen', 'Nachdruck'], ['beklage', 'bedauern', 'Entschuldigung']]),
       ex=[('Ministeren innrømmer at det ble gjort feil.', 'Der Minister gibt zu, dass Fehler gemacht wurden.'),
           ('Selskapet avviser kritikken.', 'Das Unternehmen weist die Kritik zurück.'),
           ('Hun understreker at ingen har mistet jobben.', 'Sie betont, dass niemand den Job verloren hat.')],
       mistakes=[('Han innrømmer om feilen.', 'Han innrømmer feilen.', 'innrømme ohne «om».'), ('Hun benekter at hun ikke var der.', 'Hun benekter at hun var der.', 'benekte enthält schon das Nein.')])
L.verb('hevde', 'behaupten', 'hevder', 'hevdet', 'har hevdet', 'Hun hevder at hun er uskyldig.', 'Sie behauptet, dass sie unschuldig ist.')
L.verb('påstå', 'behaupten', 'påstår', 'påstod', 'har påstått', 'Han påstår at han ikke visste noe.', 'Er behauptet, dass er nichts wusste.')
L.verb('innrømme', 'zugeben', 'innrømmer', 'innrømmet', 'har innrømmet', 'Hun innrømmet feilen.', 'Sie gab den Fehler zu.')
L.verb('benekte', 'bestreiten, leugnen', 'benekter', 'benektet', 'har benektet', 'Han benekter alt.', 'Er bestreitet alles.')
L.verb('avvise', 'zurückweisen, ablehnen', 'avviser', 'avviste', 'har avvist', 'Regjeringen avviser forslaget.', 'Die Regierung weist den Vorschlag zurück.')
L.verb('understreke', 'betonen, unterstreichen', 'understreker', 'understreket', 'har understreket', 'Legen understreker at det ikke er farlig.', 'Die Ärztin betont, dass es nicht gefährlich ist.')
L.verb('beklage', 'bedauern', 'beklager', 'beklaget', 'har beklaget', 'Selskapet beklager hendelsen.', 'Das Unternehmen bedauert den Vorfall.')
L.verb('presisere', 'klarstellen, präzisieren', 'presiserer', 'presiserte', 'har presisert', 'Jeg vil presisere at dette er min private mening.', 'Ich möchte klarstellen, dass dies meine private Meinung ist.')
L.verb('advare', 'warnen', 'advarer', 'advarte', 'har advart', 'Meteorologene advarer mot glatte veier.', 'Die Meteorologen warnen vor glatten Straßen.')
L.noun('uttalelse', 'm', 'Äußerung, Stellungnahme', 'uttalelsen', 'uttalelser', 'uttalelsene', 'Uttalelsen skapte reaksjoner.', 'Die Äußerung löste Reaktionen aus.')
L.examples([('Rektor beklager at foreldrene ikke ble informert.', 'Die Schulleiterin bedauert, dass die Eltern nicht informiert wurden.'),
            ('Han påstår at bilen ble stjålet, men politiet tror ham ikke.', 'Er behauptet, dass das Auto gestohlen wurde, aber die Polizei glaubt ihm nicht.'),
            ('Direktøren benekter at hun visste om problemene.', 'Die Direktorin bestreitet, von den Problemen gewusst zu haben.'),
            ('Forskerne advarer mot å trekke for raske konklusjoner.', 'Die Forscher warnen davor, zu schnelle Schlüsse zu ziehen.'),
            ('I en uttalelse presiserer departementet at ingen regler er brutt.', 'In einer Stellungnahme stellt das Ministerium klar, dass keine Regeln gebrochen wurden.')])
L.dialog('Etter skandalen', 'Zwei Kollegen sprechen über einen Zeitungsartikel.', ('Siri', 'Ole'), [
    ('A', 'Har du lest om ordføreren? Hun innrømmer endelig at hun fikk gaver fra entreprenøren.', 'Hast du über die Bürgermeisterin gelesen? Sie gibt endlich zu, dass sie Geschenke vom Bauunternehmer bekommen hat.'),
    ('B', 'Innrømmer? I går benektet hun jo alt.', 'Gibt zu? Gestern hat sie doch alles bestritten.'),
    ('A', 'Ja, men nå beklager hun og understreker at det ikke påvirket noen beslutninger.', 'Ja, aber jetzt bedauert sie es und betont, dass es keine Entscheidungen beeinflusst hat.'),
    ('B', 'Det påstår hun, ja. Opposisjonen hevder noe annet.', 'Das behauptet sie, ja. Die Opposition behauptet etwas anderes.'),
    ('A', 'De krever at hun går av, men det avviser hun.', 'Sie fordern ihren Rücktritt, aber das weist sie zurück.')])
L.reading('Strømselskapet svarer', [('Strømselskapet Nordkraft får sterk kritikk etter at tusenvis av kunder fikk for høye regninger.', 'Der Stromversorger Nordkraft wird stark kritisiert, nachdem Tausende Kunden zu hohe Rechnungen bekommen haben.'),
                                    ('Forbrukerrådet hevder at selskapet har visst om feilen i flere måneder.', 'Der Verbraucherrat behauptet, dass das Unternehmen seit mehreren Monaten von dem Fehler wusste.'),
                                    ('Det benekter administrerende direktør Kari Lunde.', 'Das bestreitet die Geschäftsführerin Kari Lunde.'),
                                    ('Hun innrømmer likevel at selskapet burde ha reagert raskere, og beklager overfor kundene.', 'Sie räumt dennoch ein, dass das Unternehmen schneller hätte reagieren sollen, und entschuldigt sich bei den Kunden.'),
                                    ('Lunde understreker at alle skal få pengene tilbake før jul.', 'Lunde betont, dass alle das Geld vor Weihnachten zurückbekommen sollen.')],
          [('Was behauptet der Verbraucherrat?', ['Die Firma wusste seit Monaten von dem Fehler.', 'Die Rechnungen waren zu niedrig.', 'Die Firma ist pleite.'], 'Die Firma wusste seit Monaten von dem Fehler.'),
           ('Was gibt die Direktorin zu?', ['Man hätte schneller reagieren sollen.', 'Man wusste seit Monaten Bescheid.', 'Es gibt keinen Fehler.'], 'Man hätte schneller reagieren sollen.'),
           ('Was betont sie?', ['Alle bekommen das Geld vor Weihnachten zurück.', 'Niemand bekommt Geld zurück.', 'Die Preise steigen.'], 'Alle bekommen das Geld vor Weihnachten zurück.')])
L.cw('Han ___ at han ikke visste noe, men ingen tror ham.', 'Er behauptet, nichts gewusst zu haben, aber niemand glaubt ihm.', ['påstår', 'innrømmer', 'beklager'], 'påstår', 'B2-referatverb')
L.cw('Hun ___ feilen og ba om unnskyldning.', 'Sie gab den Fehler zu und bat um Entschuldigung.', ['innrømmet', 'benektet', 'avviste'], 'innrømmet', 'B2-referatverb')
L.cw('Regjeringen ___ forslaget fra opposisjonen.', 'Die Regierung weist den Vorschlag der Opposition zurück.', ['avviser', 'innrømmer', 'opplyser'], 'avviser', 'B2-referatverb')
L.cw('Meteorologene advarer ___ glatte veier.', 'Die Meteorologen warnen vor glatten Straßen.', ['mot', 'for', 'om'], 'mot', 'B2-referatverb')
L.cw('Selskapet ___ hendelsen.', 'Das Unternehmen bedauert den Vorfall.', ['beklager', 'klager', 'beklagde'], 'beklager', 'B2-referatverb')
L.cw('Legen ___ at det ikke er farlig.', 'Die Ärztin betont, dass es nicht gefährlich ist.', ['understreker', 'understreke', 'understreket'], 'understreker', 'B2-referatverb')
L.pick('Welches Verb zeigt am meisten Zweifel des Journalisten?', ['påstår', 'opplyser', 'forteller'], 'påstår', prompt='Haltung', rule='B2-referatverb')
L.pick('«Det var ikke jeg!» – Wie gibt man das wieder?', ['Han benekter at det var ham.', 'Han innrømmer at det var ham.', 'Han beklager at det var ham.'], 'Han benekter at det var ham.', prompt='Wiedergabe', rule='B2-referatverb')
L.pick('«Ja, vi gjorde en feil.» – Wie gibt man das wieder?', ['Hun innrømmer at de gjorde en feil.', 'Hun avviser at de gjorde en feil.', 'Hun påstår at de ikke gjorde noe.'], 'Hun innrømmer at de gjorde en feil.', prompt='Wiedergabe', rule='B2-referatverb')
L.fix('Han innrømmer om at han løy.', 'Han innrømmer at han løy.', 'extra', 'innrømme at – ohne «om».', 'B2-referatverb')
L.fix('Hun benekter at hun ikke tok pengene.', 'Hun benekter at hun tok pengene.', 'meaning', 'benekte enthält schon die Verneinung.', 'B2-referatverb')
L.fix('Forskerne advarer for å trekke raske konklusjoner.', 'Forskerne advarer mot å trekke raske konklusjoner.', 'preposition', 'advare mot.', 'B2-referatverb')
L.tno('Das Unternehmen weist die Kritik zurück.', ['Selskapet avviser kritikken.', 'Firmaet avviser kritikken.', 'Bedriften avviser kritikken.'], 'B2-referatverb')
L.tno('Der Minister gibt zu, dass Fehler gemacht wurden.', ['Ministeren innrømmer at det ble gjort feil.', 'Statsråden innrømmer at det ble gjort feil.', 'Ministeren innrømmer at det er gjort feil.'], 'B2-referatverb')
L.tno('Er bestreitet alles.', ['Han benekter alt.', 'Han nekter for alt.'], 'B2-referatverb')
L.tde('Direktøren benekter at hun visste om problemene.', ['Die Direktorin bestreitet, von den Problemen gewusst zu haben.', 'Die Direktorin bestreitet, dass sie von den Problemen wusste.'], 'B2-referatverb')
L.word_in('zugeben', 'innrømme', None, 'B2-referatverb')
L.word_in('behaupten', ['hevde', 'påstå'], None, 'B2-referatverb')
L.word_in('Stellungnahme', 'uttalelse', None, 'B2-referatverb')
L.cont('Opposisjonen krever at du går av. Hva svarer du?', 'Die Opposition fordert deinen Rücktritt. Was antwortest du?', ['Det avviser jeg. Jeg har ikke gjort noe galt.', 'Det innrømmer jeg ikke om.', 'Jeg beklager været.'], 'Det avviser jeg. Jeg har ikke gjort noe galt.', rule='B2-referatverb')
L.listen('Was macht die Direktorin?', 'Det benekter administrerende direktør Kari Lunde.', ['Sie bestreitet es.', 'Sie gibt es zu.', 'Sie bedauert es.'], 'Sie bestreitet es.')
L.listen('Wovor warnen die Forscher?', 'Forskerne advarer mot å trekke for raske konklusjoner.', ['Vor zu schnellen Schlüssen', 'Vor dem Wetter', 'Vor hohen Preisen'], 'Vor zu schnellen Schlüssen')
L.dict('Hun innrømmer at selskapet burde ha reagert raskere.', 'Sie räumt ein, dass das Unternehmen schneller hätte reagieren sollen.')
L.dict('Opposisjonen hevder noe annet.', 'Die Opposition behauptet etwas anderes.')
L.retell('Gib den Artikel über Nordkraft in 5–7 Sätzen wieder. Verwende mindestens vier verschiedene Redeverben.',
         ['hevde', 'benekte', 'innrømme', 'beklage', 'understreke'],
         'Strømselskapet Nordkraft blir kritisert fordi mange kunder fikk for høye regninger. Forbrukerrådet hevder at selskapet har kjent til feilen lenge. Direktør Kari Lunde benekter dette. Hun innrømmer likevel at selskapet burde ha reagert raskere, og hun beklager overfor kundene. Til slutt understreker hun at alle skal få pengene tilbake før jul.',
         ['Mindestens vier Redeverben.', 'Haltungen korrekt wiedergegeben.'],
         text=['Strømselskapet Nordkraft får sterk kritikk etter at tusenvis av kunder fikk for høye regninger.', 'Forbrukerrådet hevder at selskapet har visst om feilen i flere måneder.', 'Det benekter administrerende direktør Kari Lunde.', 'Hun innrømmer likevel at selskapet burde ha reagert raskere, og beklager overfor kundene.', 'Lunde understreker at alle skal få pengene tilbake før jul.'])
L.speak('Selskapet avviser kritikken, men beklager hendelsen.', 'Das Unternehmen weist die Kritik zurück, bedauert aber den Vorfall.')
L.save()

# ---------------- L03 Interviews ----------------
L = Lesson('B2-M18-L03', 'Svarte hun egentlig? Interviews verstehen',
           ['Ausweichende Antworten in Interviews erkennen', 'Typische Fragen und Nachfragen von Journalisten verstehen', 'Selbst ein kurzes Interview führen und geben'], 'B2-M18-L02')
L.rule('B2-intervju', 'Interviews: Fragen, Nachfragen und Ausweichen',
       ['Journalisten fragen nach: Men svarte du egentlig på spørsmålet? – Kan du være mer konkret? – Ja eller nei? – Så du utelukker ikke at …? (Sie schließen also nicht aus, dass …?)',
        'Ausweichen (unnvikende svar): Det vil jeg ikke kommentere. – Det er for tidlig å si. – Jeg skal ikke spekulere i det. – Det viktigste nå er … – Det får andre vurdere.',
        'Themenwechsel als Strategie: La meg heller si noe om … – Det jeg er opptatt av, er …',
        'Höfliches Zeitgewinnen: Det er et godt spørsmål. – La meg tenke litt. – Hvis jeg forstår deg riktig, spør du om …',
        'Klare Antworten: Ja, det kan jeg bekrefte. – Nei, det er ikke riktig. – Det kan jeg love. – Det utelukker jeg.'],
       table=(['Ausdruck', 'Funktion'], [['Det vil jeg ikke kommentere.', 'ausweichen'], ['Det er for tidlig å si.', 'ausweichen'], ['Jeg skal ikke spekulere i det.', 'ausweichen'], ['Kan du være mer konkret?', 'nachfragen'], ['Så du utelukker ikke …?', 'festnageln'], ['Det kan jeg bekrefte.', 'klar antworten']]),
       ex=[('– Går du av? – Det er for tidlig å si.', '– Treten Sie zurück? – Dafür ist es zu früh.'),
           ('– Så du utelukker ikke skatteøkning? – Jeg skal ikke spekulere i det.', '– Sie schließen also eine Steuererhöhung nicht aus? – Darüber werde ich nicht spekulieren.'),
           ('– Kan du bekrefte at fabrikken legges ned? – Nei, det er ikke riktig.', '– Können Sie bestätigen, dass die Fabrik geschlossen wird? – Nein, das stimmt nicht.')],
       mistakes=[('Jeg skal ikke spekulere om det.', 'Jeg skal ikke spekulere i det.', 'spekulere i.'), ('Det vil jeg ikke kommentere det.', 'Det vil jeg ikke kommentere.', '«Det» nur einmal.')])
L.noun('intervju', 'n', 'Interview', 'intervjuet', 'intervjuer', 'intervjuene', 'Hun ga et intervju til NRK.', 'Sie gab NRK ein Interview.')
L.noun('oppfølgingsspørsmål', 'n', 'Nachfrage', 'oppfølgingsspørsmålet', 'oppfølgingsspørsmål', 'oppfølgingsspørsmålene', 'Journalisten stilte et godt oppfølgingsspørsmål.', 'Der Journalist stellte eine gute Nachfrage.')
L.noun('statsråd', 'm', 'Minister(in)', 'statsråden', 'statsråder', 'statsrådene', 'Statsråden ville ikke svare.', 'Die Ministerin wollte nicht antworten.')
L.adj('unnvikende', 'ausweichend', 'unnvikende', 'unnvikende', 'Svaret var unnvikende.', 'Die Antwort war ausweichend.')
L.adj('konkret', 'konkret', 'konkret', 'konkrete', 'Kan du være mer konkret?', 'Können Sie konkreter sein?')
L.verb('utelukke', 'ausschließen', 'utelukker', 'utelukket', 'har utelukket', 'Jeg utelukker ingenting.', 'Ich schließe nichts aus.')
L.verb('spekulere', 'spekulieren', 'spekulerer', 'spekulerte', 'har spekulert', 'Vi vil ikke spekulere i årsaken.', 'Wir wollen nicht über die Ursache spekulieren.')
L.verb('kommentere', 'kommentieren', 'kommenterer', 'kommenterte', 'har kommentert', 'Det vil jeg ikke kommentere.', 'Das möchte ich nicht kommentieren.')
L.verb('vri seg unna', 'sich herauswinden', 'vrir seg unna', 'vred seg unna', 'har vridd seg unna', 'Han prøvde å vri seg unna spørsmålet.', 'Er versuchte, sich um die Frage herumzuwinden.')
L.phrase('stå til ansvar', 'Rechenschaft ablegen', 'Politikere må stå til ansvar for det de gjør.', 'Politiker müssen für ihr Handeln Rechenschaft ablegen.')
L.examples([('Statsråden ga et unnvikende svar.', 'Die Ministerin gab eine ausweichende Antwort.'),
            ('Det er et godt spørsmål, men la meg først si noe om bakgrunnen.', 'Das ist eine gute Frage, aber lassen Sie mich zuerst etwas zum Hintergrund sagen.'),
            ('Du svarte ikke på spørsmålet mitt.', 'Sie haben meine Frage nicht beantwortet.'),
            ('Jeg utelukker ikke at vi må kutte.', 'Ich schließe nicht aus, dass wir kürzen müssen.'),
            ('Hvis jeg forstår deg riktig, spør du om prisen.', 'Wenn ich Sie richtig verstehe, fragen Sie nach dem Preis.')])
L.dialog('Dagsnytt 18', 'Eine Journalistin interviewt den Gesundheitsminister zu Krankenhausschließungen.', ('Journalist', 'Statsråd'), [
    ('A', 'Blir fødeavdelingen i Lofoten lagt ned, ja eller nei?', 'Wird die Geburtsstation auf den Lofoten geschlossen, ja oder nein?'),
    ('B', 'Det viktigste for regjeringen er at alle fødende får et trygt tilbud.', 'Das Wichtigste für die Regierung ist, dass alle Gebärenden ein sicheres Angebot bekommen.'),
    ('A', 'Men det var ikke det jeg spurte om. Utelukker du en nedleggelse?', 'Aber danach habe ich nicht gefragt. Schließen Sie eine Schließung aus?'),
    ('B', 'Jeg skal ikke spekulere i det før utredningen er ferdig.', 'Darüber werde ich nicht spekulieren, bevor die Untersuchung fertig ist.'),
    ('A', 'Så du utelukker det ikke?', 'Sie schließen es also nicht aus?'),
    ('B', 'Det er for tidlig å si. Men jeg kan love at lokalbefolkningen blir hørt.', 'Dafür ist es zu früh. Aber ich kann versprechen, dass die Bevölkerung vor Ort angehört wird.')])
L.cw('Det vil jeg ikke ___.', 'Das möchte ich nicht kommentieren.', ['kommentere', 'kommenterer', 'kommentar'], 'kommentere', 'B2-intervju')
L.cw('Jeg skal ikke spekulere ___ det.', 'Darüber werde ich nicht spekulieren.', ['i', 'om', 'på'], 'i', 'B2-intervju')
L.cw('Så du ___ ikke en skatteøkning?', 'Sie schließen also eine Steuererhöhung nicht aus?', ['utelukker', 'utelukke', 'utelukket'], 'utelukker', 'B2-intervju')
L.cw('Kan du være mer ___?', 'Können Sie konkreter sein?', ['konkret', 'konkrete', 'konkretere'], 'konkret', 'B2-intervju')
L.cw('Svaret var ___.', 'Die Antwort war ausweichend.', ['unnvikende', 'unnvikt', 'unngått'], 'unnvikende', 'B2-intervju')
L.cw('Det er for ___ å si.', 'Dafür ist es zu früh.', ['tidlig', 'tidlige', 'sent'], 'tidlig', 'B2-intervju')
L.pick('Welche Antwort ist KEIN Ausweichen?', ['Ja, det kan jeg bekrefte.', 'Det er for tidlig å si.', 'Det får andre vurdere.'], 'Ja, det kan jeg bekrefte.', prompt='Strategie', rule='B2-intervju')
L.pick('Mit welcher Frage nagelt die Journalistin den Politiker fest?', ['Så du utelukker ikke det?', 'Hvordan har du det?', 'Vil du ha kaffe?'], 'Så du utelukker ikke det?', prompt='Strategie', rule='B2-intervju')
L.fix('Jeg vil ikke spekulere om årsaken.', 'Jeg vil ikke spekulere i årsaken.', 'preposition', 'spekulere i.', 'B2-intervju')
L.fix('Det vil jeg ikke kommentere det.', 'Det vil jeg ikke kommentere.', 'extra', 'Objekt nur einmal.', 'B2-intervju')
L.fix('Du svarte ikke spørsmålet mitt.', 'Du svarte ikke på spørsmålet mitt.', 'missing', 'svare på.', 'B2-intervju')
L.tno('Ich schließe nichts aus.', ['Jeg utelukker ingenting.', 'Jeg utelukker ikke noe.'], 'B2-intervju')
L.tno('Sie haben meine Frage nicht beantwortet.', ['Du svarte ikke på spørsmålet mitt.', 'Du har ikke svart på spørsmålet mitt.', 'De svarte ikke på spørsmålet mitt.'], 'B2-intervju')
L.tno('Wenn ich Sie richtig verstehe, fragen Sie nach dem Preis.', ['Hvis jeg forstår deg riktig, spør du om prisen.', 'Om jeg forstår deg riktig, spør du om prisen.'], 'B2-intervju')
L.tde('Politikere må stå til ansvar for det de gjør.', ['Politiker müssen für ihr Handeln Rechenschaft ablegen.', 'Politiker müssen für das, was sie tun, Rechenschaft ablegen.'], 'B2-intervju')
L.word_in('ausschließen', 'utelukke', None, 'B2-intervju')
L.word_in('ausweichend', 'unnvikende', None, 'B2-intervju')
L.word_in('Nachfrage', 'oppfølgingsspørsmål', None, 'B2-intervju')
L.cont('Blir skatten høyere neste år, ja eller nei?', 'Werden die Steuern nächstes Jahr höher, ja oder nein?', ['Det er for tidlig å si.', 'Ja, i går.', 'Takk for maten.'], 'Det er for tidlig å si.', rule='B2-intervju')
L.listen('Was verspricht der Minister?', 'Men jeg kan love at lokalbefolkningen blir hørt.', ['Dass die Bevölkerung angehört wird', 'Dass nichts geschlossen wird', 'Dass er zurücktritt'], 'Dass die Bevölkerung angehört wird')
L.listen('Wie reagiert der Minister auf die Ja-oder-Nein-Frage?', 'Jeg skal ikke spekulere i det før utredningen er ferdig.', ['Er weicht aus.', 'Er sagt ja.', 'Er sagt nein.'], 'Er weicht aus.')
L.dict('Statsråden ga et unnvikende svar.', 'Die Ministerin gab eine ausweichende Antwort.')
L.dict('Så du utelukker ikke at fabrikken blir lagt ned?', 'Sie schließen also nicht aus, dass die Fabrik geschlossen wird?')
L.dbuild('Schreibe ein kurzes Interview (8–10 Repliken) zwischen einer Journalistin und dem Chef einer Fabrik, in der Stellen abgebaut werden sollen. Der Chef weicht aus, die Journalistin fragt nach.',
         ['Det er for tidlig å si', 'Kan du være mer konkret?', 'utelukke', 'Det vil jeg ikke kommentere', 'svare på spørsmålet'],
         'J: Hvor mange ansatte mister jobben? – S: Vi jobber med en plan for framtiden. – J: Kan du være mer konkret? – S: Det er for tidlig å si. – J: Avisen skriver at 80 stillinger forsvinner. Stemmer det? – S: Det vil jeg ikke kommentere. – J: Så du utelukker det ikke? – S: Jeg utelukker ingenting, men vi skal gjøre alt for å unngå oppsigelser. – J: Du har fortsatt ikke svart på spørsmålet. – S: Vi informerer de ansatte først, og så pressen.',
         ['Ausweichende Antworten.', 'Nachfragen.', 'Natürliche Interviewsprache.'])
L.speak('Det er et godt spørsmål, men det er for tidlig å si.', 'Das ist eine gute Frage, aber dafür ist es zu früh.')
L.save()
