import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Idiome mit Körperteilen ----------------
L = Lesson('B2-M11-L01', 'Is i magen: Redewendungen mit Körperteilen',
           ['Häufige Redewendungen mit Körperteilen verstehen', 'Idiome passend zur Situation verwenden', 'Unterschiede zu deutschen Entsprechungen erkennen'], 'B2-M10-L03')
L.rule('B2-idiom-kropp', 'Redewendungen mit Körperteilen',
       ['Viele norwegische Idiome nutzen Körperteile – oft anders als im Deutschen.',
        'ha is i magen = einen kühlen Kopf bewahren (wörtl. Eis im Bauch) – få kalde føtter = kalte Füße bekommen (wie im Deutschen).',
        'ha bein i nesa = durchsetzungsstark sein (wörtl. Knochen in der Nase) – ha hjertet på rett sted = das Herz am rechten Fleck haben.',
        'holde tunga rett i munnen = sich konzentrieren, aufpassen (wörtl. die Zunge gerade im Mund halten) – stikke fingeren i jorda = auf den Boden der Tatsachen zurückkommen.',
        'ikke løfte en finger = keinen Finger rühren – legge seg flat = klein beigeben, sich entschuldigen – ta beina fatt = zu Fuß gehen.',
        'Idiome sind fest: Man ändert die Wörter nicht (nicht: *ha is i hodet). Die Zeitform des Verbs passt man aber an: Hun hadde is i magen.'],
       table=(['Norwegisch', 'Deutsch'], [['ha is i magen', 'einen kühlen Kopf bewahren'], ['ha bein i nesa', 'durchsetzungsstark sein'], ['holde tunga rett i munnen', 'sich konzentrieren'], ['stikke fingeren i jorda', 'realistisch werden'], ['legge seg flat', 'klein beigeben'], ['ikke løfte en finger', 'keinen Finger rühren']]),
       ex=[('Keeperen hadde is i magen og reddet straffesparket.', 'Der Torwart bewahrte einen kühlen Kopf und hielt den Elfmeter.'),
           ('Nå må du holde tunga rett i munnen – dette er vanskelig.', 'Jetzt musst du dich konzentrieren – das ist schwierig.'),
           ('Etter kritikken la direktøren seg flat.', 'Nach der Kritik gab der Direktor klein bei.')],
       mistakes=[('Hun har is i hodet.', 'Hun har is i magen.', 'Feste Form: is i magen.'), ('Han løftet ikke en hånd.', 'Han løftet ikke en finger.', 'Feste Form: en finger.')])
L.phrase('ha is i magen', 'einen kühlen Kopf bewahren', 'Du må ha is i magen før eksamen.', 'Du musst vor der Prüfung einen kühlen Kopf bewahren.')
L.phrase('få kalde føtter', 'kalte Füße bekommen', 'Han fikk kalde føtter før bryllupet.', 'Er bekam vor der Hochzeit kalte Füße.')
L.phrase('ha bein i nesa', 'durchsetzungsstark sein', 'Den nye sjefen har bein i nesa.', 'Die neue Chefin ist durchsetzungsstark.')
L.phrase('ha hjertet på rett sted', 'das Herz am rechten Fleck haben', 'Hun er streng, men har hjertet på rett sted.', 'Sie ist streng, hat aber das Herz am rechten Fleck.')
L.phrase('holde tunga rett i munnen', 'sich konzentrieren', 'Her må man holde tunga rett i munnen.', 'Hier muss man sich konzentrieren.')
L.phrase('stikke fingeren i jorda', 'auf den Boden der Tatsachen kommen', 'Vi må stikke fingeren i jorda – vi har ikke råd.', 'Wir müssen realistisch sein – wir können es uns nicht leisten.')
L.phrase('legge seg flat', 'klein beigeben, sich entschuldigen', 'Firmaet la seg flat og beklaget.', 'Die Firma gab klein bei und entschuldigte sich.')
L.phrase('ikke løfte en finger', 'keinen Finger rühren', 'Han løfter ikke en finger hjemme.', 'Er rührt zu Hause keinen Finger.')
L.phrase('ta beina fatt', 'zu Fuß gehen, losmarschieren', 'Bussen kom ikke, så vi tok beina fatt.', 'Der Bus kam nicht, also gingen wir zu Fuß.')
L.phrase('med hånda på hjertet', 'Hand aufs Herz', 'Med hånda på hjertet: Har du lest boka?', 'Hand aufs Herz: Hast du das Buch gelesen?')
L.examples([('Hun fikk kalde føtter og trakk søknaden.', 'Sie bekam kalte Füße und zog die Bewerbung zurück.'),
            ('Man trenger bein i nesa for å bli leder.', 'Man muss durchsetzungsstark sein, um Chef zu werden.'),
            ('Treneren ba laget stikke fingeren i jorda etter seieren.', 'Der Trainer bat die Mannschaft, nach dem Sieg auf dem Boden zu bleiben.'),
            ('Med hånda på hjertet – jeg visste ingenting.', 'Hand aufs Herz – ich wusste nichts.'),
            ('Naboen er litt sur, men han har hjertet på rett sted.', 'Der Nachbar ist etwas mürrisch, aber er hat das Herz am rechten Fleck.')])
L.dialog('Før jobbintervjuet', 'Ein Freund macht einem anderen Mut.', ('Jonas', 'Ali'), [
    ('A', 'Jeg har så kalde føtter. Kanskje jeg bare dropper intervjuet.', 'Ich habe so kalte Füße. Vielleicht lasse ich das Gespräch einfach sausen.'),
    ('B', 'Nei da! Du må ha is i magen. Du er perfekt for stillingen.', 'Ach was! Du musst einen kühlen Kopf bewahren. Du passt perfekt auf die Stelle.'),
    ('A', 'Men sjefen der har visst bein i nesa.', 'Aber der Chef dort soll sehr durchsetzungsstark sein.'),
    ('B', 'Det er bra. Og med hånda på hjertet: Du har jo også bein i nesa.', 'Das ist gut. Und Hand aufs Herz: Du bist ja auch durchsetzungsstark.'),
    ('A', 'Ok. Jeg skal holde tunga rett i munnen og svare rolig.', 'Okay. Ich werde mich konzentrieren und ruhig antworten.'),
    ('B', 'Sånn ja! Lykke til!', 'So ist es richtig! Viel Glück!')])
L.cw('Keeperen hadde is i ___.', 'Der Torwart bewahrte einen kühlen Kopf.', ['magen', 'hodet', 'hjertet'], 'magen', 'B2-idiom-kropp')
L.cw('Han fikk kalde ___ før bryllupet.', 'Er bekam vor der Hochzeit kalte Füße.', ['føtter', 'hender', 'ører'], 'føtter', 'B2-idiom-kropp')
L.cw('Den nye sjefen har bein i ___.', 'Die neue Chefin ist durchsetzungsstark.', ['nesa', 'armen', 'ryggen'], 'nesa', 'B2-idiom-kropp')
L.cw('Han løfter ikke en ___ hjemme.', 'Er rührt zu Hause keinen Finger.', ['finger', 'hånd', 'fot'], 'finger', 'B2-idiom-kropp')
L.cw('Vi må stikke ___ i jorda.', 'Wir müssen realistisch sein.', ['fingeren', 'hånda', 'foten'], 'fingeren', 'B2-idiom-kropp')
L.cw('Her må man holde tunga rett i ___.', 'Hier muss man sich konzentrieren.', ['munnen', 'magen', 'hodet'], 'munnen', 'B2-idiom-kropp')
L.pick('Was bedeutet «Firmaet la seg flat»?', ['Die Firma gab klein bei.', 'Die Firma ging pleite.', 'Die Firma machte Urlaub.'], 'Die Firma gab klein bei.', prompt='Bedeutung', rule='B2-idiom-kropp')
L.pick('Welches Idiom passt zu jemandem, der in Stress ruhig bleibt?', ['ha is i magen', 'få kalde føtter', 'legge seg flat'], 'ha is i magen', prompt='Situation', rule='B2-idiom-kropp')
L.cont('Jeg tør ikke holde talen i morgen.', 'Ich traue mich nicht, morgen die Rede zu halten.', ['Ikke få kalde føtter nå! Du klarer det.', 'Ta beina fatt!', 'Legg deg flat!'], 'Ikke få kalde føtter nå! Du klarer det.', rule='B2-idiom-kropp')
L.cont('Vi kjøper en hytte til fem millioner!', 'Wir kaufen eine Hütte für fünf Millionen!', ['Nå må dere stikke fingeren i jorda.', 'Dere har is i magen.', 'Med hånda på hjertet.'], 'Nå må dere stikke fingeren i jorda.', rule='B2-idiom-kropp')
L.fix('Hun har is i hodet under eksamen.', 'Hun har is i magen under eksamen.', 'word', 'Feste Form: is i magen.', 'B2-idiom-kropp')
L.fix('Han løftet ikke en hånd for å hjelpe.', 'Han løftet ikke en finger for å hjelpe.', 'word', 'Feste Form: en finger.', 'B2-idiom-kropp')
L.fix('Han har bein i armen og får alltid viljen sin.', 'Han har bein i nesa og får alltid viljen sin.', 'word', 'Feste Form: bein i nesa.', 'B2-idiom-kropp')
L.tno('Er bekam kalte Füße.', ['Han fikk kalde føtter.'], 'B2-idiom-kropp')
L.tno('Hand aufs Herz: Hast du es vergessen?', ['Med hånda på hjertet: Har du glemt det?', 'Med hånden på hjertet: Har du glemt det?'], 'B2-idiom-kropp')
L.tno('Er rührt keinen Finger.', ['Han løfter ikke en finger.', 'Han rører ikke en finger.'], 'B2-idiom-kropp')
L.tde('Naboen er litt sur, men han har hjertet på rett sted.', ['Der Nachbar ist etwas mürrisch, aber er hat das Herz am rechten Fleck.', 'Der Nachbar ist etwas grummelig, aber er hat das Herz am rechten Fleck.'], 'B2-idiom-kropp')
L.word_in('einen kühlen Kopf bewahren', 'ha is i magen', None, 'B2-idiom-kropp')
L.word_in('klein beigeben', 'legge seg flat', None, 'B2-idiom-kropp')
L.word_in('zu Fuß losgehen', 'ta beina fatt', None, 'B2-idiom-kropp')
L.listen('Was rät Ali seinem Freund?', 'Du må ha is i magen. Du er perfekt for stillingen.', ['Ruhig zu bleiben', 'Abzusagen', 'Sich zu entschuldigen'], 'Ruhig zu bleiben')
L.listen('Was will Jonas tun?', 'Jeg skal holde tunga rett i munnen og svare rolig.', ['Sich konzentrieren und ruhig antworten', 'Viel reden', 'Nach Hause gehen'], 'Sich konzentrieren und ruhig antworten')
L.dict('Keeperen hadde is i magen og reddet straffesparket.', 'Der Torwart bewahrte einen kühlen Kopf und hielt den Elfmeter.')
L.dict('Han fikk kalde føtter og trakk søknaden.', 'Er bekam kalte Füße und zog die Bewerbung zurück.')
L.describe('Beschreibe zwei Menschen, die du kennst (Kollege, Familienmitglied, Trainer …), in 6–8 Sätzen. Benutze mindestens vier Redewendungen mit Körperteilen.',
           ['ha bein i nesa', 'ha hjertet på rett sted', 'ha is i magen', 'ikke løfte en finger', 'få kalde føtter'],
           'Min gamle håndballtrener, Grete, hadde virkelig bein i nesa. Hun krevde mye, men hun hadde hjertet på rett sted og tok seg alltid tid til oss. I viktige kamper hadde hun is i magen, selv når vi lå under. Broren min er helt annerledes. Hjemme løfter han ikke en finger, og han får kalde føtter hver gang han skal ta en beslutning. Men med hånda på hjertet: Han er den morsomste personen jeg kjenner.',
           ['Vier Redewendungen korrekt.', 'Anschauliche Beschreibung.'])
L.speak('Ikke få kalde føtter nå – du må ha is i magen!', 'Bekomm jetzt keine kalten Füße – du musst einen kühlen Kopf bewahren!')
L.save()

# ---------------- L02 Idiome aus Natur und Tierwelt ----------------
L = Lesson('B2-M11-L02', 'Å være på bærtur: Bilder aus der Natur',
           ['Redewendungen mit Tieren und Natur verstehen', 'Norwegische und deutsche Bilder vergleichen', 'Idiome in Gesprächen natürlich einsetzen'], 'B2-M11-L01')
L.rule('B2-idiom-natur', 'Redewendungen aus Natur und Tierwelt',
       ['Gleiches Bild wie im Deutschen: slå to fluer i en smekk (zwei Fliegen mit einer Klappe schlagen), kjøpe katta i sekken (die Katze im Sack kaufen), ikke se skogen for bare trær (den Wald vor lauter Bäumen nicht sehen), det ligger en hund begravet (da liegt der Hund begraben).',
        'Anderes Bild: være på bærtur (wörtl. auf Beerentour sein) = auf dem Holzweg sein, total danebenliegen. – gå over bekken etter vann (über den Bach gehen, um Wasser zu holen) = einen unnötigen Umweg machen.',
        'ro seg i land (sich an Land rudern) = sich aus einer peinlichen Lage herauswinden. – sitte midt i smørøyet (mitten im Butterauge sitzen) = wie die Made im Speck leben.',
        'bevege seg ut på tynn is = sich aufs Glatteis begeben. – ha mange baller i lufta = viele Dinge gleichzeitig jonglieren.',
        'Achtung: Die Bilder stimmen nicht immer überein. Wer «auf dem Holzweg» wörtlich übersetzt (*på tømmerveien), wird nicht verstanden.'],
       table=(['Norwegisch', 'Deutsch'], [['være på bærtur', 'auf dem Holzweg sein'], ['gå over bekken etter vann', 'umständlich vorgehen'], ['ro seg i land', 'sich herauswinden'], ['midt i smørøyet', 'wie die Made im Speck'], ['bevege seg ut på tynn is', 'sich aufs Glatteis begeben'], ['slå to fluer i en smekk', 'zwei Fliegen mit einer Klappe']]),
       ex=[('Hvis du tror at det blir billig, er du på bærtur.', 'Wenn du glaubst, dass es billig wird, bist du auf dem Holzweg.'),
           ('Politikeren prøvde å ro seg i land etter tabben.', 'Der Politiker versuchte, sich nach dem Fehler herauszuwinden.'),
           ('Vi slo to fluer i en smekk og handlet på veien hjem.', 'Wir schlugen zwei Fliegen mit einer Klappe und kauften auf dem Heimweg ein.')],
       mistakes=[('Du er på tømmerveien.', 'Du er på bærtur.', 'Norwegisches Bild: bærtur.'), ('slå to fluer med en klaff', 'slå to fluer i en smekk', 'Feste Form.')])
L.phrase('være på bærtur', 'auf dem Holzweg sein', 'Med det svaret er du helt på bærtur.', 'Mit der Antwort liegst du völlig daneben.')
L.phrase('gå over bekken etter vann', 'einen unnötigen Umweg machen', 'Hvorfor gå over bekken etter vann? Spør henne direkte!', 'Warum so umständlich? Frag sie direkt!')
L.phrase('ro seg i land', 'sich herauswinden', 'Han prøvde å ro seg i land, men ingen trodde ham.', 'Er versuchte, sich herauszuwinden, aber niemand glaubte ihm.')
L.phrase('midt i smørøyet', 'wie die Made im Speck', 'Hun bor midt i smørøyet, rett ved stranda.', 'Sie wohnt wie die Made im Speck, direkt am Strand.')
L.phrase('bevege seg ut på tynn is', 'sich aufs Glatteis begeben', 'Nå beveger du deg ut på tynn is.', 'Jetzt begibst du dich aufs Glatteis.')
L.phrase('slå to fluer i en smekk', 'zwei Fliegen mit einer Klappe schlagen', 'Vi slo to fluer i en smekk.', 'Wir schlugen zwei Fliegen mit einer Klappe.')
L.phrase('kjøpe katta i sekken', 'die Katze im Sack kaufen', 'Se på bilen først – ikke kjøp katta i sekken!', 'Sieh dir das Auto zuerst an – kauf nicht die Katze im Sack!')
L.phrase('ha mange baller i lufta', 'viele Dinge gleichzeitig machen', 'Hun har alltid mange baller i lufta.', 'Sie jongliert immer viele Dinge gleichzeitig.')
L.noun('tabbe', 'm', 'Patzer, Fehler', 'tabben', 'tabber', 'tabbene', 'Det var en skikkelig tabbe.', 'Das war ein richtiger Patzer.')
L.noun('smekk', 'm', 'Klaps, Schlag', 'smekken', 'smekker', 'smekkene', 'Døra gikk igjen med et smekk.', 'Die Tür fiel mit einem Knall zu.')
L.examples([('Jeg tror det ligger en hund begravet her.', 'Ich glaube, da liegt der Hund begraben.'),
            ('Han ser ikke skogen for bare trær.', 'Er sieht den Wald vor lauter Bäumen nicht.'),
            ('Med to jobber og tre barn har hun mange baller i lufta.', 'Mit zwei Jobs und drei Kindern jongliert sie viele Dinge gleichzeitig.'),
            ('Ikke kjøp leiligheten uten visning – da kjøper du katta i sekken.', 'Kauf die Wohnung nicht ohne Besichtigung – dann kaufst du die Katze im Sack.'),
            ('Pensjonisten lever midt i smørøyet i Spania.', 'Der Rentner lebt in Spanien wie die Made im Speck.')])
L.reading('Ministerens tabbe', [('I går kom samferdselsministeren med en uheldig uttalelse på TV.', 'Gestern machte der Verkehrsminister eine unglückliche Aussage im Fernsehen.'),
                                ('Han sa at alle som tar bussen, «sitter midt i smørøyet».', 'Er sagte, dass alle, die den Bus nehmen, «wie die Made im Speck leben».'),
                                ('Mange pendlere mente at ministeren var helt på bærtur.', 'Viele Pendler meinten, dass der Minister völlig auf dem Holzweg sei.'),
                                ('I dag prøvde han å ro seg i land: – Jeg mente at bussene er blitt bedre, ikke at de er perfekte.', 'Heute versuchte er, sich herauszuwinden: – Ich meinte, dass die Busse besser geworden sind, nicht, dass sie perfekt sind.'),
                                ('Opposisjonen mener at ministeren beveget seg ut på tynn is.', 'Die Opposition meint, dass sich der Minister aufs Glatteis begeben hat.')],
          [('Wer machte die Aussage?', ['Der Verkehrsminister', 'Ein Busfahrer', 'Ein Journalist'], 'Der Verkehrsminister'),
           ('Was meinten viele Pendler?', ['Dass er völlig danebenlag', 'Dass er recht hatte', 'Dass die Busse perfekt sind'], 'Dass er völlig danebenlag'),
           ('Was tat er heute?', ['Er versuchte, sich herauszuwinden.', 'Er trat zurück.', 'Er fuhr Bus.'], 'Er versuchte, sich herauszuwinden.')])
L.cw('Hvis du tror det, er du på ___.', 'Wenn du das glaubst, bist du auf dem Holzweg.', ['bærtur', 'skitur', 'fjelltur'], 'bærtur', 'B2-idiom-natur')
L.cw('Han prøvde å ro seg i ___.', 'Er versuchte, sich herauszuwinden.', ['land', 'båt', 'havn'], 'land', 'B2-idiom-natur')
L.cw('Vi slo to fluer i en ___.', 'Wir schlugen zwei Fliegen mit einer Klappe.', ['smekk', 'klapp', 'slag'], 'smekk', 'B2-idiom-natur')
L.cw('Hun bor midt i ___.', 'Sie lebt wie die Made im Speck.', ['smørøyet', 'smøret', 'fløten'], 'smørøyet', 'B2-idiom-natur')
L.cw('Ikke kjøp ___ i sekken!', 'Kauf nicht die Katze im Sack!', ['katta', 'hunden', 'grisen'], 'katta', 'B2-idiom-natur')
L.cw('Han ser ikke skogen for bare ___.', 'Er sieht den Wald vor lauter Bäumen nicht.', ['trær', 'blader', 'busker'], 'trær', 'B2-idiom-natur')
L.pick('Was bedeutet «gå over bekken etter vann»?', ['einen unnötigen Umweg machen', 'Wasser holen', 'schwimmen gehen'], 'einen unnötigen Umweg machen', prompt='Bedeutung', rule='B2-idiom-natur')
L.pick('Welches Idiom passt zu jemandem mit drei Jobs?', ['ha mange baller i lufta', 'sitte midt i smørøyet', 'være på bærtur'], 'ha mange baller i lufta', prompt='Situation', rule='B2-idiom-natur')
L.cont('Jeg tror sjefen kommer til å gi meg dobbel lønn.', 'Ich glaube, der Chef gibt mir doppeltes Gehalt.', ['Da er du nok på bærtur.', 'Da slår du to fluer i en smekk.', 'Da ror du deg i land.'], 'Da er du nok på bærtur.', rule='B2-idiom-natur')
L.fix('Du er helt på tømmervei med det svaret.', 'Du er helt på bærtur med det svaret.', 'word', 'Norwegisches Bild: bærtur.', 'B2-idiom-natur')
L.fix('Vi slo to fluer med en klaff.', 'Vi slo to fluer i en smekk.', 'word', 'Feste Form.', 'B2-idiom-natur')
L.fix('Nå beveger du deg ut på glatt is.', 'Nå beveger du deg ut på tynn is.', 'word', 'Feste Form: tynn is.', 'B2-idiom-natur')
L.tno('Da liegt der Hund begraben.', ['Der ligger hunden begravet.', 'Det ligger en hund begravet her.', 'Det er der hunden ligger begravet.'], 'B2-idiom-natur')
L.tno('Wir schlugen zwei Fliegen mit einer Klappe.', ['Vi slo to fluer i en smekk.'], 'B2-idiom-natur')
L.tno('Das war ein richtiger Patzer.', ['Det var en skikkelig tabbe.'], 'B2-idiom-natur')
L.tde('Hvorfor gå over bekken etter vann? Spør henne direkte!', ['Warum so umständlich? Frag sie direkt!', 'Warum so kompliziert? Frag sie direkt!'], 'B2-idiom-natur')
L.word_in('auf dem Holzweg sein', 'være på bærtur', None, 'B2-idiom-natur')
L.word_in('Patzer', 'tabbe', None, 'B2-idiom-natur')
L.word_in('die Katze im Sack kaufen', 'kjøpe katta i sekken', None, 'B2-idiom-natur')
L.listen('Was sagte der Minister über Busfahrer?', 'Han sa at alle som tar bussen, sitter midt i smørøyet.', ['Dass sie es sehr gut haben', 'Dass sie zu viel zahlen', 'Dass sie zu spät kommen'], 'Dass sie es sehr gut haben')
L.listen('Was meint die Opposition?', 'Opposisjonen mener at ministeren beveget seg ut på tynn is.', ['Er hat sich aufs Glatteis begeben.', 'Er hat recht.', 'Er sollte Bus fahren.'], 'Er hat sich aufs Glatteis begeben.')
L.dict('Med det svaret er du helt på bærtur.', 'Mit der Antwort liegst du völlig daneben.')
L.dict('Vi slo to fluer i en smekk.', 'Wir schlugen zwei Fliegen mit einer Klappe.')
L.dbuild('Schreibe einen Dialog (8–10 Zeilen) zwischen zwei Freunden, die über einen Wohnungskauf, eine Reise oder einen neuen Job sprechen. Benutze mindestens vier Redewendungen aus dieser Lektion.',
         ['være på bærtur', 'kjøpe katta i sekken', 'slå to fluer i en smekk', 'midt i smørøyet', 'gå over bekken etter vann'],
         'A: Vi har funnet en leilighet på Grünerløkka! B: Så flott! Har dere vært på visning? A: Nei, vi kjøper den bare fra bildene. B: Da kjøper dere katta i sekken! A: Kanskje. Men den ligger midt i smørøyet, rett ved parken. B: Hvis dere tror at det ikke finnes problemer, er dere på bærtur. Ta med en takstmann. A: God idé. Da kan vi slå to fluer i en smekk og spørre om oppussing også. B: Akkurat. Og hvorfor gå over bekken etter vann? Ring megleren i dag.',
         ['Vier Redewendungen.', 'Natürlicher Dialog.'])
L.speak('Hvis du tror det blir lett, er du på bærtur.', 'Wenn du glaubst, dass es leicht wird, bist du auf dem Holzweg.')
L.save()

# ---------------- L03 Sprichwörter ----------------
L = Lesson('B2-M11-L03', 'Øvelse gjør mester: Sprichwörter',
           ['Bekannte norwegische Sprichwörter verstehen', 'Sprichwörter im Gespräch passend zitieren', 'Abgewandelte Sprichwörter in Medien erkennen'], 'B2-M11-L02')
L.rule('B2-ordtak', 'Norwegische Sprichwörter',
       ['Viele Sprichwörter entsprechen den deutschen: Øvelse gjør mester (Übung macht den Meister), Morgenstund har gull i munn (Morgenstund hat Gold im Mund), Når katten er borte, danser musene på bordet.',
        'Typisch norwegisch: Det finnes ikke dårlig vær, bare dårlige klær. (Es gibt kein schlechtes Wetter, nur falsche Kleidung.) – Ut på tur, aldri sur. (Wer wandert, ist nie schlecht gelaunt.)',
        'Weitere: Mange bekker små gjør en stor å. (Kleinvieh macht auch Mist.) – Bedre føre var enn etter snar. (Vorsicht ist besser als Nachsicht.) – Man skal ikke skue hunden på hårene. (Man soll nicht nach dem Äußeren urteilen.)',
        'Im Gespräch oft nur halb zitiert: «Ja, du vet hva de sier: Øvelse gjør …» – der andere ergänzt.',
        'Zeitungen wandeln Sprichwörter gern ab: «Det finnes ikke dårlig vær, bare dårlige veier» (über Straßen).'],
       table=(['Norwegisch', 'Deutsche Entsprechung'], [['Øvelse gjør mester.', 'Übung macht den Meister.'], ['Mange bekker små gjør en stor å.', 'Kleinvieh macht auch Mist.'], ['Bedre føre var enn etter snar.', 'Vorsicht ist besser als Nachsicht.'], ['Man skal ikke skue hunden på hårene.', 'Man soll nicht nach dem Äußeren urteilen.'], ['Det finnes ikke dårlig vær, bare dårlige klær.', 'Es gibt kein schlechtes Wetter, nur falsche Kleidung.']]),
       ex=[('– Jeg snakker fortsatt dårlig norsk. – Øvelse gjør mester!', '– Ich spreche noch schlecht Norwegisch. – Übung macht den Meister!'),
           ('Jeg sparer hundre kroner i uka. Mange bekker små gjør en stor å.', 'Ich spare hundert Kronen pro Woche. Kleinvieh macht auch Mist.'),
           ('Ta med regnjakke – bedre føre var enn etter snar.', 'Nimm eine Regenjacke mit – Vorsicht ist besser als Nachsicht.')],
       mistakes=[('Det finnes ikke dårlig vær, bare feil klær.', 'Det finnes ikke dårlig vær, bare dårlige klær.', 'Feste Form.'), ('Øving gjør mesteren.', 'Øvelse gjør mester.', 'Feste Form.')])
L.phrase('øvelse gjør mester', 'Übung macht den Meister', 'Ikke gi opp – øvelse gjør mester!', 'Gib nicht auf – Übung macht den Meister!')
L.phrase('morgenstund har gull i munn', 'Morgenstund hat Gold im Mund', 'Jeg står opp klokka fem. Morgenstund har gull i munn!', 'Ich stehe um fünf auf. Morgenstund hat Gold im Mund!')
L.phrase('mange bekker små gjør en stor å', 'Kleinvieh macht auch Mist', 'Spar litt hver måned – mange bekker små gjør en stor å.', 'Spar jeden Monat ein bisschen – Kleinvieh macht auch Mist.')
L.phrase('bedre føre var enn etter snar', 'Vorsicht ist besser als Nachsicht', 'Vi tar med ekstra mat. Bedre føre var enn etter snar.', 'Wir nehmen extra Essen mit. Vorsicht ist besser als Nachsicht.')
L.phrase('man skal ikke skue hunden på hårene', 'man soll nicht nach dem Äußeren urteilen', 'Han ser streng ut, men man skal ikke skue hunden på hårene.', 'Er sieht streng aus, aber man soll nicht nach dem Äußeren urteilen.')
L.phrase('ut på tur, aldri sur', 'wer wandert, ist nie schlecht gelaunt', 'Kom igjen, ut på tur, aldri sur!', 'Komm schon, raus in die Natur!')
L.phrase('når katten er borte, danser musene på bordet', 'wenn die Katze aus dem Haus ist, tanzen die Mäuse', 'Sjefen er på ferie – når katten er borte …', 'Der Chef ist im Urlaub – wenn die Katze aus dem Haus ist …')
L.noun('ordtak', 'n', 'Sprichwort', 'ordtaket', 'ordtak', 'ordtakene', 'Kjenner du dette ordtaket?', 'Kennst du dieses Sprichwort?')
L.verb('skue', 'schauen, beurteilen (alt)', 'skuer', 'skuet', 'har skuet', 'Man skal ikke skue hunden på hårene.', 'Man soll nicht nach dem Äußeren urteilen.')
L.verb('sitere', 'zitieren', 'siterer', 'siterte', 'har sitert', 'Hun siterte et gammelt ordtak.', 'Sie zitierte ein altes Sprichwort.')
L.examples([('Det regner, men det finnes ikke dårlig vær, bare dårlige klær.', 'Es regnet, aber es gibt kein schlechtes Wetter, nur falsche Kleidung.'),
            ('Lærerne var på kurs, og elevene festet – når katten er borte …', 'Die Lehrer waren auf Fortbildung, und die Schüler feierten – wenn die Katze aus dem Haus ist …'),
            ('Huset så lite ut, men man skal ikke skue hunden på hårene.', 'Das Haus sah klein aus, aber man soll nicht nach dem Äußeren urteilen.'),
            ('Bestefar sier alltid: Ut på tur, aldri sur.', 'Opa sagt immer: Wer wandert, ist nie schlecht gelaunt.'),
            ('Det finnes et ordtak for nesten alt.', 'Es gibt für fast alles ein Sprichwort.')])
L.reading('Bestemors ordtak', [('Bestemor hadde et ordtak for enhver situasjon.', 'Oma hatte für jede Situation ein Sprichwort.'),
                               ('Når vi klaget over regnet, sa hun: «Det finnes ikke dårlig vær, bare dårlige klær.»', 'Wenn wir uns über den Regen beschwerten, sagte sie: «Es gibt kein schlechtes Wetter, nur falsche Kleidung.»'),
                               ('Når vi ville sove lenge, sa hun: «Morgenstund har gull i munn.»', 'Wenn wir lange schlafen wollten, sagte sie: «Morgenstund hat Gold im Mund.»'),
                               ('Og når vi sparte til en sykkel, sa hun: «Mange bekker små gjør en stor å.»', 'Und wenn wir auf ein Fahrrad sparten, sagte sie: «Kleinvieh macht auch Mist.»'),
                               ('Hun hadde nesten alltid rett. Det irriterte oss litt – men i dag siterer jeg henne selv.', 'Sie hatte fast immer recht. Das ärgerte uns ein bisschen – aber heute zitiere ich sie selbst.')],
          [('Was sagte Oma, wenn es regnete?', ['Es gibt kein schlechtes Wetter, nur falsche Kleidung.', 'Morgenstund hat Gold im Mund.', 'Übung macht den Meister.'], 'Es gibt kein schlechtes Wetter, nur falsche Kleidung.'),
           ('Worauf sparten die Kinder?', ['Auf ein Fahrrad', 'Auf ein Auto', 'Auf eine Reise'], 'Auf ein Fahrrad'),
           ('Was tut die erzählende Person heute?', ['Sie zitiert die Oma selbst.', 'Sie vergisst die Sprichwörter.', 'Sie lacht über die Oma.'], 'Sie zitiert die Oma selbst.')])
L.cw('Øvelse gjør ___.', 'Übung macht den Meister.', ['mester', 'mesteren', 'master'], 'mester', 'B2-ordtak')
L.cw('Det finnes ikke dårlig vær, bare dårlige ___.', 'Es gibt kein schlechtes Wetter, nur falsche Kleidung.', ['klær', 'sko', 'folk'], 'klær', 'B2-ordtak')
L.cw('Mange bekker små gjør en stor ___.', 'Kleinvieh macht auch Mist.', ['å', 'sjø', 'elv'], 'å', 'B2-ordtak')
L.cw('Bedre føre var enn etter ___.', 'Vorsicht ist besser als Nachsicht.', ['snar', 'snart', 'senere'], 'snar', 'B2-ordtak')
L.cw('Ut på tur, aldri ___.', 'Wer wandert, ist nie schlecht gelaunt.', ['sur', 'sliten', 'syk'], 'sur', 'B2-ordtak')
L.cw('Morgenstund har gull i ___.', 'Morgenstund hat Gold im Mund.', ['munn', 'hånd', 'lomma'], 'munn', 'B2-ordtak')
L.cont('Jeg klarer aldri å spille denne sangen riktig.', 'Ich schaffe es nie, dieses Lied richtig zu spielen.', ['Øvelse gjør mester!', 'Morgenstund har gull i munn!', 'Bedre føre var enn etter snar!'], 'Øvelse gjør mester!', rule='B2-ordtak')
L.cont('Han ser så streng ut, den nye læreren.', 'Er sieht so streng aus, der neue Lehrer.', ['Man skal ikke skue hunden på hårene.', 'Ut på tur, aldri sur.', 'Mange bekker små gjør en stor å.'], 'Man skal ikke skue hunden på hårene.', rule='B2-ordtak')
L.cont('Skal vi ta med førstehjelpsskrin på turen?', 'Sollen wir einen Erste-Hilfe-Kasten auf die Tour mitnehmen?', ['Ja, bedre føre var enn etter snar.', 'Nei, øvelse gjør mester.', 'Når katten er borte …'], 'Ja, bedre føre var enn etter snar.', rule='B2-ordtak')
L.fix('Det finnes ikke dårlig vær, bare feil klær.', 'Det finnes ikke dårlig vær, bare dårlige klær.', 'word', 'Feste Form: dårlige klær.', 'B2-ordtak')
L.fix('Øving gjør mesteren.', 'Øvelse gjør mester.', 'form', 'Feste Form.', 'B2-ordtak')
L.fix('Når katten er borte, synger musene på bordet.', 'Når katten er borte, danser musene på bordet.', 'word', 'Feste Form: danser.', 'B2-ordtak')
L.tno('Übung macht den Meister.', ['Øvelse gjør mester.'], 'B2-ordtak')
L.tno('Kennst du dieses Sprichwort?', ['Kjenner du dette ordtaket?'], 'B2-ordtak')
L.tno('Vorsicht ist besser als Nachsicht.', ['Bedre føre var enn etter snar.'], 'B2-ordtak')
L.tde('Huset så lite ut, men man skal ikke skue hunden på hårene.', ['Das Haus sah klein aus, aber man soll nicht nach dem Äußeren urteilen.'], 'B2-ordtak')
L.word_in('Sprichwort', 'ordtak', None, 'B2-ordtak')
L.word_in('zitieren', 'sitere', None, 'B2-ordtak')
L.word_in('Morgenstund hat Gold im Mund', 'morgenstund har gull i munn', None, 'B2-ordtak')
L.listen('Was sagte Oma, wenn die Kinder lange schlafen wollten?', 'Morgenstund har gull i munn.', ['Morgenstund hat Gold im Mund.', 'Übung macht den Meister.', 'Kleinvieh macht auch Mist.'], 'Morgenstund hat Gold im Mund.')
L.listen('Was gibt es laut Sprichwort nicht?', 'Det finnes ikke dårlig vær, bare dårlige klær.', ['Schlechtes Wetter', 'Schlechte Kleidung', 'Gutes Wetter'], 'Schlechtes Wetter')
L.dict('Øvelse gjør mester.', 'Übung macht den Meister.')
L.dict('Mange bekker små gjør en stor å.', 'Kleinvieh macht auch Mist.')
L.essay('Wähle ein norwegisches Sprichwort und schreibe 100–120 Wörter darüber: Was bedeutet es? Gibt es ein deutsches Gegenstück? Erzähle eine Situation, in der es für dich gepasst hat. Benutze mindestens zwei weitere Sprichwörter oder Redewendungen.',
        ['ordtak', 'bety', 'tilsvarende', 'en gang', 'sitere'],
        'Mitt favorittordtak er «Det finnes ikke dårlig vær, bare dårlige klær». Det betyr at man ikke skal skylde på været, men kle seg riktig. På tysk har vi et lignende ordtak, men i Norge hører man det mye oftere. Første vinteren i Trondheim gikk jeg i en tynn jakke og frøs hele tiden. En kollega sa bare: «Ut på tur, aldri sur – men med ull!» Jeg kjøpte ullundertøy, og plutselig var vinteren mye hyggeligere. Nå går jeg tur i all slags vær. Bedre føre var enn etter snar, så jeg har alltid en ekstra genser i sekken.',
        ['Bedeutung erklärt.', 'Persönliches Beispiel.', 'Weitere Sprichwörter.'], minWords=100)
L.speak('Det finnes ikke dårlig vær, bare dårlige klær – og øvelse gjør mester.', 'Es gibt kein schlechtes Wetter, nur falsche Kleidung – und Übung macht den Meister.')
L.save()
