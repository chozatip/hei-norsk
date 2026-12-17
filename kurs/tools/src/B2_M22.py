import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Klimaziele ----------------
L = Lesson('B2-M22-L01', 'Innen 2030: Klimaziele verstehen',
           ['Klimanachrichten und Klimaziele verstehen', 'Zeit- und Vergleichsangaben präzise verwenden (innen, sammenlignet med, med … prosent)', 'Über Ursachen und Folgen des Klimawandels sprechen'], 'B2-M21-L03')
L.rule('B2-klimamaal', 'Ziele, Fristen und Vergleiche',
       ['Frist: innen 2030 (bis spätestens 2030) – innen utgangen av året (bis Jahresende) – fram til 2050 (bis 2050, Zeitraum).',
        'Vergleich: sammenlignet med 1990-nivå (im Vergleich zum Niveau von 1990) – i forhold til i fjor (im Verhältnis zu) – mot (gegenüber): 3 prosent mot 5 prosent i fjor.',
        'Differenz mit «med»: Utslippene skal kuttes med 55 prosent. – Temperaturen har steget med 1,2 grader. (um) – Endwert mit «til»: redusere til netto null (auf).',
        'Wortschatz: utslipp (Emissionen), klimagasser (Treibhausgase), CO₂ (sprich: se-o-to), fornybar energi, fossilt brensel, global oppvarming, havnivå, ekstremvær, netto null (Nettonull), karbonfangst (CO₂-Abscheidung).',
        'Norwegisches Paradox: Norge har nesten bare fornybar strøm, men eksporterer olje og gass. Dies ist ein häufiges Debattenthema.'],
       table=(['Ausdruck', 'Deutsch'], [['innen 2030', 'bis (spätestens) 2030'], ['sammenlignet med', 'im Vergleich zu'], ['kutte med 55 prosent', 'um 55 Prozent senken'], ['redusere til netto null', 'auf Nettonull senken'], ['stige med 1,2 grader', 'um 1,2 Grad steigen']]),
       ex=[('Norge skal kutte utslippene med 55 prosent innen 2030.', 'Norwegen soll die Emissionen bis 2030 um 55 Prozent senken.'),
           ('Sammenlignet med 1990 har utslippene bare gått litt ned.', 'Im Vergleich zu 1990 sind die Emissionen nur wenig gesunken.'),
           ('Havnivået kan stige med en meter innen år 2100.', 'Der Meeresspiegel kann bis zum Jahr 2100 um einen Meter steigen.')],
       mistakes=[('Vi skal kutte utslippene til 55 prosent (= um).', 'Vi skal kutte utslippene med 55 prosent.', 'med = um.'), ('Til 2030 skal vi være ferdige.', 'Innen 2030 skal vi være ferdige.', 'Frist = innen.')])
L.noun('utslipp', 'n', 'Emission, Ausstoß', 'utslippet', 'utslipp', 'utslippene', 'Utslippene må ned.', 'Die Emissionen müssen sinken.')
L.noun('klimagass', 'm', 'Treibhausgas', 'klimagassen', 'klimagasser', 'klimagassene', 'Metan er en sterk klimagass.', 'Methan ist ein starkes Treibhausgas.')
L.mass('global oppvarming', 'm', 'Erderwärmung', 'Global oppvarming fører til mer ekstremvær.', 'Die Erderwärmung führt zu mehr Extremwetter.')
L.mass('ekstremvær', 'n', 'Extremwetter', 'Ekstremværet «Hans» førte til store flommer.', 'Das Unwetter «Hans» führte zu großen Überschwemmungen.')
L.mass('havnivå', 'n', 'Meeresspiegel', 'Havnivået stiger.', 'Der Meeresspiegel steigt.')
L.adj('fornybar', 'erneuerbar', 'fornybart', 'fornybare', 'Vi trenger mer fornybar energi.', 'Wir brauchen mehr erneuerbare Energie.')
L.adj('fossil', 'fossil', 'fossilt', 'fossile', 'Fossilt brensel gir store utslipp.', 'Fossile Brennstoffe verursachen große Emissionen.')
L.verb('kutte', 'kürzen, senken', 'kutter', 'kuttet', 'har kuttet', 'Vi må kutte utslippene raskt.', 'Wir müssen die Emissionen schnell senken.')
L.verb('redusere', 'reduzieren', 'reduserer', 'reduserte', 'har redusert', 'Byen har redusert biltrafikken.', 'Die Stadt hat den Autoverkehr reduziert.')
L.word('innen', 'bis (spätestens), innerhalb', 'prep', 'Svar innen fredag.', 'Antworte bis Freitag.')
L.phrase('sammenlignet med', 'im Vergleich zu', 'Sammenlignet med i fjor er det kaldere.', 'Im Vergleich zum letzten Jahr ist es kälter.')
L.examples([('Temperaturen har steget med 1,2 grader siden førindustriell tid.', 'Die Temperatur ist seit vorindustrieller Zeit um 1,2 Grad gestiegen.'),
            ('Målet er netto null utslipp innen 2050.', 'Das Ziel sind Nettonull-Emissionen bis 2050.'),
            ('Utslippene fra veitrafikken falt med 4 prosent i fjor.', 'Die Emissionen aus dem Straßenverkehr sanken im letzten Jahr um 4 Prozent.'),
            ('Norge eksporterer olje og gass, men bruker selv nesten bare fornybar strøm.', 'Norwegen exportiert Öl und Gas, nutzt selbst aber fast nur erneuerbaren Strom.'),
            ('Ekstremvær blir vanligere i takt med global oppvarming.', 'Extremwetter wird im Takt mit der Erderwärmung häufiger.')])
L.reading('Klimaregnskapet', [('Norges utslipp av klimagasser var i fjor 46 millioner tonn CO₂-ekvivalenter.', 'Norwegens Treibhausgasemissionen lagen letztes Jahr bei 46 Millionen Tonnen CO₂-Äquivalenten.'),
                              ('Sammenlignet med 1990 er det en nedgang på rundt 11 prosent.', 'Im Vergleich zu 1990 ist das ein Rückgang von rund 11 Prozent.'),
                              ('Målet er å kutte utslippene med 55 prosent innen 2030, så det gjenstår mye.', 'Das Ziel ist, die Emissionen bis 2030 um 55 Prozent zu senken, es bleibt also viel zu tun.'),
                              ('Størst nedgang har det vært i veitrafikken, fordi så mange har kjøpt elbil.', 'Den größten Rückgang gab es im Straßenverkehr, weil so viele ein E-Auto gekauft haben.'),
                              ('Olje- og gassproduksjonen står fortsatt for omtrent en fjerdedel av utslippene.', 'Die Öl- und Gasförderung ist weiterhin für etwa ein Viertel der Emissionen verantwortlich.')],
          [('Um wie viel sind die Emissionen seit 1990 gesunken?', ['Rund 11 Prozent', 'Rund 55 Prozent', 'Gar nicht'], 'Rund 11 Prozent'),
           ('Was ist das Ziel für 2030?', ['Minus 55 Prozent', 'Minus 11 Prozent', 'Nettonull'], 'Minus 55 Prozent'),
           ('Wo gab es den größten Rückgang?', ['Im Straßenverkehr', 'In der Ölförderung', 'In der Landwirtschaft'], 'Im Straßenverkehr')])
L.prep('Vi skal kutte utslippene ___ 55 prosent.', 'Wir sollen die Emissionen um 55 Prozent senken.', ['med', 'til', 'på'], 'med', 'B2-klimamaal')
L.prep('Målet skal nås ___ 2030.', 'Das Ziel soll bis 2030 erreicht werden.', ['innen', 'til', 'på'], 'innen', 'B2-klimamaal')
L.prep('Utslippene skal reduseres ___ netto null.', 'Die Emissionen sollen auf Nettonull gesenkt werden.', ['til', 'med', 'innen'], 'til', 'B2-klimamaal')
L.cw('___ med 1990 har utslippene gått litt ned.', 'Im Vergleich zu 1990 sind die Emissionen etwas gesunken.', ['Sammenlignet', 'Sammenligning', 'Sammenlign'], 'Sammenlignet', 'B2-klimamaal')
L.cw('Vi trenger mer ___ energi.', 'Wir brauchen mehr erneuerbare Energie.', ['fornybar', 'fornybart', 'fossil'], 'fornybar', 'B2-klimamaal')
L.cw('___ stiger.', 'Der Meeresspiegel steigt.', ['Havnivået', 'Havnivå', 'Havet nivå'], 'Havnivået', 'B2-klimamaal')
L.pick('Temperatur 2020: 14,8 °C, 2024: 15,3 °C. Welcher Satz stimmt?', ['Temperaturen steg med 0,5 grader.', 'Temperaturen steg til 0,5 grader.', 'Temperaturen steg innen 0,5 grader.'], 'Temperaturen steg med 0,5 grader.', prompt='Präposition', rule='B2-klimamaal')
L.pick('Was ist das «norwegische Paradox» in der Klimadebatte?', ['Fast nur erneuerbarer Strom, aber Export von Öl und Gas', 'Viel Kohlestrom, aber keine Autos', 'Keine Wasserkraft, aber viele E-Autos'], 'Fast nur erneuerbarer Strom, aber Export von Öl und Gas', prompt='Landeskunde', rule='B2-klimamaal')
L.fix('Vi skal kutte utslippene til 55 prosent innen 2030.', 'Vi skal kutte utslippene med 55 prosent innen 2030.', 'preposition', 'Differenz: med.', 'B2-klimamaal')
L.fix('Til 2050 skal Norge være klimanøytralt.', 'Innen 2050 skal Norge være klimanøytralt.', 'preposition', 'Frist: innen.', 'B2-klimamaal')
L.fix('Sammenlignet til i fjor er det varmere.', 'Sammenlignet med i fjor er det varmere.', 'preposition', 'sammenlignet med.', 'B2-klimamaal')
L.tno('Die Emissionen müssen sinken.', ['Utslippene må ned.', 'Utslippene må gå ned.', 'Utslippene må reduseres.'], 'B2-klimamaal')
L.tno('Norwegen soll die Emissionen bis 2030 um 55 Prozent senken.', ['Norge skal kutte utslippene med 55 prosent innen 2030.', 'Norge skal redusere utslippene med 55 prosent innen 2030.'], 'B2-klimamaal')
L.tno('Methan ist ein starkes Treibhausgas.', ['Metan er en sterk klimagass.'], 'B2-klimamaal')
L.tde('Ekstremvær blir vanligere i takt med global oppvarming.', ['Extremwetter wird im Takt mit der Erderwärmung häufiger.', 'Extremwetter wird mit der globalen Erwärmung häufiger.'], 'B2-klimamaal')
L.word_in('Emission', 'utslipp', None, 'B2-klimamaal')
L.word_in('erneuerbar', 'fornybar', None, 'B2-klimamaal')
L.word_in('Treibhausgas', 'klimagass', None, 'B2-klimamaal')
L.listen('Wie viel der Emissionen stammt aus Öl und Gas?', 'Olje- og gassproduksjonen står fortsatt for omtrent en fjerdedel av utslippene.', ['Etwa ein Viertel', 'Etwa die Hälfte', 'Fast nichts'], 'Etwa ein Viertel')
L.listen_in('Um wie viel Prozent sanken die Emissionen im Straßenverkehr? Schreibe die Zahl.', 'Utslippene fra veitrafikken falt med fire prosent i fjor.', ['4', 'fire'])
L.dict('Norge skal kutte utslippene med femtifem prosent innen 2030.', 'Norwegen soll die Emissionen bis 2030 um fünfundfünfzig Prozent senken.')
L.dict('Sammenlignet med i fjor er utslippene lavere.', 'Im Vergleich zum letzten Jahr sind die Emissionen niedriger.')
L.describe('Beschreibe die (erfundenen) Klimadaten einer Stadt in 70–90 Wörtern: Emissionen 1990: 400 000 t, 2024: 300 000 t, Ziel 2030: 180 000 t. Verkehr: −35 % seit 2015, Gebäude: +5 %.',
           ['sammenlignet med', 'med … prosent', 'innen', 'til', 'gjenstår'],
           'Byens utslipp var 400 000 tonn i 1990. I 2024 var de 300 000 tonn, altså en nedgang på 25 prosent sammenlignet med 1990. Målet er å redusere utslippene til 180 000 tonn innen 2030. Det betyr at utslippene må kuttes med ytterligere 40 prosent på bare seks år, så det gjenstår mye. Utslippene fra trafikken har falt med 35 prosent siden 2015, mens utslippene fra bygg har økt med 5 prosent. Byen bør derfor satse mer på energieffektive bygg.',
           ['med/til/innen korrekt.', 'Vergleiche präzise.'])
L.speak('Utslippene skal kuttes med femtifem prosent innen 2030.', 'Die Emissionen sollen bis 2030 um fünfundfünfzig Prozent gesenkt werden.')
L.save()

# ---------------- L02 Grüner Alltag ----------------
L = Lesson('B2-M22-L02', 'Miljøvennlig og plastfri: Umweltwortschatz bilden',
           ['Zusammengesetzte Adjektive mit -vennlig, -fri, -nøytral, -effektiv bilden und verstehen', 'Über umweltfreundliches Verhalten im Alltag sprechen', 'Greenwashing erkennen'], 'B2-M22-L01')
L.rule('B2-adj-suffiks', 'Adjektive mit -vennlig, -fri, -nøytral, -effektiv, -kritisk',
       ['-vennlig = freundlich, geeignet für: miljøvennlig, klimavennlig, barnevennlig, brukervennlig (benutzerfreundlich), sykkelvennlig.',
        '-fri = ohne: plastfri, fossilfri, røykfri, bilfri, avgiftsfri, glutenfri.',
        '-nøytral = ausgeglichen: klimanøytral, karbonnøytral, kjønnsnøytral.',
        '-effektiv = sparsam, wirksam: energieffektiv, kostnadseffektiv, tidseffektiv.',
        'Steigerung mit mer/mest: mer miljøvennlig, mest energieffektiv (lange Adjektive, nicht -ere/-est).',
        'Neutrum: -vennlig, -fri bekommen -t: et miljøvennlig valg (-lig ohne -t!), et plastfritt alternativ, et klimanøytralt selskap. Plural: plastfrie, klimanøytrale.',
        'Greenwashing (grønnvasking): wenn eine Firma sich «grønn» oder «klimanøytral» nennt, ohne es zu belegen. In Norwegen dürfen solche Aussagen nicht irreführend sein (Forbrukertilsynet).'],
       table=(['Suffix', 'Bedeutung', 'Beispiele'], [['-vennlig', 'freundlich für', 'miljøvennlig, brukervennlig'], ['-fri', 'ohne', 'plastfri, fossilfri'], ['-nøytral', 'ausgeglichen', 'klimanøytral'], ['-effektiv', 'sparsam', 'energieffektiv']]),
       ex=[('Vi prøver å ha en plastfri husholdning.', 'Wir versuchen, einen plastikfreien Haushalt zu führen.'),
           ('Varmepumpen er mer energieffektiv enn panelovner.', 'Die Wärmepumpe ist energieeffizienter als Elektroheizkörper.'),
           ('Flyselskapet påstår at reisen er klimanøytral.', 'Die Fluggesellschaft behauptet, die Reise sei klimaneutral.')],
       mistakes=[('et miljøvennligt valg', 'et miljøvennlig valg', '-lig bekommt kein -t.'), ('miljøvennligere', 'mer miljøvennlig', 'Lange Adjektive: mer/mest.')])
L.adj('miljøvennlig', 'umweltfreundlich', 'miljøvennlig', 'miljøvennlige', 'Tog er mer miljøvennlig enn fly.', 'Zug ist umweltfreundlicher als Flugzeug.')
L.adj('plastfri', 'plastikfrei', 'plastfritt', 'plastfrie', 'Butikken er helt plastfri.', 'Der Laden ist komplett plastikfrei.')
L.adj('klimanøytral', 'klimaneutral', 'klimanøytralt', 'klimanøytrale', 'Ingen flyreise er klimanøytral.', 'Keine Flugreise ist klimaneutral.')
L.adj('energieffektiv', 'energieffizient', 'energieffektivt', 'energieffektive', 'Huset er svært energieffektivt.', 'Das Haus ist sehr energieeffizient.')
L.adj('brukervennlig', 'benutzerfreundlich', 'brukervennlig', 'brukervennlige', 'Appen er brukervennlig.', 'Die App ist benutzerfreundlich.')
L.adj('fossilfri', 'fossilfrei', 'fossilfritt', 'fossilfrie', 'Byggeplassen er fossilfri.', 'Die Baustelle ist fossilfrei.')
L.mass('grønnvasking', 'm', 'Greenwashing', 'Det er ren grønnvasking.', 'Das ist reines Greenwashing.')
L.mass('gjenbruk', 'n', 'Wiederverwendung', 'Gjenbruk er bedre enn gjenvinning.', 'Wiederverwendung ist besser als Recycling.')
L.mass('matsvinn', 'n', 'Lebensmittelverschwendung', 'Vi må redusere matsvinnet.', 'Wir müssen die Lebensmittelverschwendung reduzieren.')
L.noun('varmepumpe', 'm', 'Wärmepumpe', 'varmepumpen', 'varmepumper', 'varmepumpene', 'Vi har installert en varmepumpe.', 'Wir haben eine Wärmepumpe installiert.')
L.verb('kildesortere', 'Müll trennen', 'kildesorterer', 'kildesorterte', 'har kildesortert', 'I Norge kildesorterer nesten alle.', 'In Norwegen trennen fast alle ihren Müll.')
L.examples([('Panteautomaten tar imot flasker og bokser.', 'Der Pfandautomat nimmt Flaschen und Dosen an.'),
            ('Gjenbruk er mer miljøvennlig enn å kjøpe nytt.', 'Wiederverwendung ist umweltfreundlicher als Neues zu kaufen.'),
            ('Kommunen har bilfrie søndager i sentrum.', 'Die Gemeinde hat autofreie Sonntage im Zentrum.'),
            ('Et energieffektivt hus bruker lite strøm.', 'Ein energieeffizientes Haus verbraucht wenig Strom.'),
            ('Reklamen ble stoppet fordi den var grønnvasking.', 'Die Werbung wurde gestoppt, weil sie Greenwashing war.')])
L.reading('Den grønne familien', [('Familien Haugen har bestemt seg for å leve mer miljøvennlig.', 'Familie Haugen hat beschlossen, umweltfreundlicher zu leben.'),
                                   ('De har byttet ut panelovnene med en energieffektiv varmepumpe og kildesorterer alt avfall.', 'Sie haben die Elektroheizkörper durch eine energieeffiziente Wärmepumpe ersetzt und trennen allen Müll.'),
                                   ('Klær kjøper de helst brukt, og de planlegger middagene for å unngå matsvinn.', 'Kleidung kaufen sie am liebsten gebraucht, und sie planen die Abendessen, um Lebensmittelverschwendung zu vermeiden.'),
                                   ('Sommerferien i Hellas ble likevel en diskusjon: Flyselskapet lovet en «klimanøytral» reise.', 'Der Sommerurlaub in Griechenland wurde trotzdem zur Diskussion: Die Fluggesellschaft versprach eine «klimaneutrale» Reise.'),
                                   ('Datteren mente det var grønnvasking, og familien tok toget i stedet – det tok tre dager.', 'Die Tochter meinte, das sei Greenwashing, und die Familie nahm stattdessen den Zug – es dauerte drei Tage.')],
          [('Was haben die Haugens installiert?', ['Eine Wärmepumpe', 'Solarzellen', 'Ein Windrad'], 'Eine Wärmepumpe'),
           ('Wie vermeiden sie Lebensmittelverschwendung?', ['Sie planen die Abendessen.', 'Sie essen nur im Restaurant.', 'Sie kaufen nichts.'], 'Sie planen die Abendessen.'),
           ('Warum nahmen sie den Zug?', ['Die Tochter hielt «klimaneutral» für Greenwashing.', 'Der Flug war ausgebucht.', 'Zug war billiger.'], 'Die Tochter hielt «klimaneutral» für Greenwashing.')])
L.cw('Det er et ___ valg.', 'Das ist eine umweltfreundliche Wahl.', ['miljøvennlig', 'miljøvennligt', 'miljøvennlige'], 'miljøvennlig', 'B2-adj-suffiks')
L.cw('Vi har et ___ alternativ.', 'Wir haben eine plastikfreie Alternative.', ['plastfritt', 'plastfri', 'plastfrie'], 'plastfritt', 'B2-adj-suffiks')
L.cw('Tog er ___ miljøvennlig enn fly.', 'Zug ist umweltfreundlicher als Flugzeug.', ['mer', 'mye', 'mest'], 'mer', 'B2-adj-suffiks')
L.cw('Huset er svært ___.', 'Das Haus ist sehr energieeffizient.', ['energieffektivt', 'energieffektiv', 'energieffektive'], 'energieffektivt', 'B2-adj-suffiks')
L.cw('Kommunen har ___ søndager.', 'Die Gemeinde hat autofreie Sonntage.', ['bilfrie', 'bilfri', 'bilfritt'], 'bilfrie', 'B2-adj-suffiks')
L.cw('Appen er veldig ___.', 'Die App ist sehr benutzerfreundlich.', ['brukervennlig', 'brukerfri', 'brukereffektiv'], 'brukervennlig', 'B2-adj-suffiks')
L.pick('Was bedeutet «røykfri»?', ['Rauchfrei', 'Raucherfreundlich', 'Rauchneutral'], 'Rauchfrei', prompt='Suffix', rule='B2-adj-suffiks')
L.pick('Welcher Satz ist wahrscheinlich Greenwashing?', ['Kjøp vår nye SUV – helt klimanøytral!', 'Bussen går på biogass fra matavfall.', 'Varmepumpen bruker 60 prosent mindre strøm.'], 'Kjøp vår nye SUV – helt klimanøytral!', prompt='Kritisch lesen', rule='B2-adj-suffiks')
L.fix('Det er et miljøvennligt alternativ.', 'Det er et miljøvennlig alternativ.', 'form', '-lig ohne -t.', 'B2-adj-suffiks')
L.fix('Tog er miljøvennligere enn fly.', 'Tog er mer miljøvennlig enn fly.', 'form', 'Lange Adjektive: mer.', 'B2-adj-suffiks')
L.fix('Vi har et plastfri kjøkken.', 'Vi har et plastfritt kjøkken.', 'form', 'Neutrum: plastfritt.', 'B2-adj-suffiks')
L.tno('Keine Flugreise ist klimaneutral.', ['Ingen flyreise er klimanøytral.', 'Ingen flyreiser er klimanøytrale.'], 'B2-adj-suffiks')
L.tno('Wiederverwendung ist besser als Recycling.', ['Gjenbruk er bedre enn gjenvinning.'], 'B2-adj-suffiks')
L.tno('Wir müssen die Lebensmittelverschwendung reduzieren.', ['Vi må redusere matsvinnet.', 'Vi må redusere matsvinn.'], 'B2-adj-suffiks')
L.tde('Reklamen ble stoppet fordi den var grønnvasking.', ['Die Werbung wurde gestoppt, weil sie Greenwashing war.'], 'B2-adj-suffiks')
L.word_in('umweltfreundlich', 'miljøvennlig', None, 'B2-adj-suffiks')
L.word_in('Wärmepumpe', 'varmepumpe', None, 'B2-adj-suffiks')
L.word_in('Müll trennen', 'kildesortere', None, 'B2-adj-suffiks')
L.listen('Was haben die Haugens ersetzt?', 'De har byttet ut panelovnene med en energieffektiv varmepumpe.', ['Die Elektroheizkörper', 'Das Auto', 'Die Fenster'], 'Die Elektroheizkörper')
L.listen('Wie lange dauerte die Zugreise?', 'Familien tok toget i stedet, og det tok tre dager.', ['Drei Tage', 'Drei Stunden', 'Eine Woche'], 'Drei Tage')
L.dict('Gjenbruk er mer miljøvennlig enn å kjøpe nytt.', 'Wiederverwendung ist umweltfreundlicher als Neues zu kaufen.')
L.dict('Et energieffektivt hus bruker lite strøm.', 'Ein energieeffizientes Haus verbraucht wenig Strom.')
L.message('Deine Gemeinde fragt in einer Umfrage: «Hva kan kommunen gjøre for å bli mer miljøvennlig?» Schreibe eine Antwort (60–80 Wörter) mit drei konkreten Vorschlägen.',
          ['miljøvennlig', 'bilfri', 'energieffektiv', 'gjenbruk', 'matsvinn'],
          'Jeg har tre forslag. For det første bør kommunen innføre bilfrie søndager i sentrum, slik at folk oppdager hvor hyggelig byen er uten biler. For det andre kan kommunale bygg bli mer energieffektive, for eksempel med varmepumper og bedre isolasjon. For det tredje foreslår jeg en gjenbruksstasjon der man kan levere og hente møbler og klær gratis. Skolene kan også jobbe mer med å redusere matsvinn i kantinene.',
          ['Drei Vorschläge.', 'Zusammengesetzte Adjektive korrekt.'], minWords=55)
L.speak('Tog er mer miljøvennlig enn fly, men det tar lengre tid.', 'Zug ist umweltfreundlicher als Flugzeug, aber es dauert länger.')
L.save()

# ---------------- L03 Interessenkonflikte ----------------
L = Lesson('B2-M22-L03', 'Vindkraft eller villmark? Interessen abwägen',
           ['Interessenkonflikte in Natur- und Umweltfragen verstehen', 'Abwägungen sprachlich ausdrücken (veie opp mot, gå på bekostning av, ta hensyn til)', 'Einen ausgewogenen Standpunkt formulieren'], 'B2-M22-L02')
L.rule('B2-avveining', 'Abwägen: Interessen gegeneinander stellen',
       ['veie noe opp mot noe (etwas gegen etwas abwägen): Vi må veie behovet for strøm opp mot naturverdiene.',
        'gå på bekostning av (auf Kosten von … gehen): Vindkraft skal ikke gå på bekostning av reindrifta.',
        'ta hensyn til (Rücksicht nehmen auf) – hensynet til … (die Rücksicht auf …): Av hensyn til naturen … (aus Rücksicht auf)',
        'til fordel for (zugunsten von) – til skade for (zum Schaden von) – på den ene siden … på den andre siden …',
        'Ausgewogener Schluss: Det finnes ingen enkle svar. – Det handler om å finne en balanse mellom … og … – Etter en samlet vurdering mener jeg …',
        'Hintergrund: Der Fosen-Fall – das Oberste Gericht (Høyesterett) entschied 2021, dass Windkraftanlagen die Rechte der samischen Rentierzüchter verletzten.'],
       table=(['Ausdruck', 'Deutsch'], [['veie opp mot', 'abwägen gegen'], ['gå på bekostning av', 'auf Kosten gehen von'], ['ta hensyn til', 'Rücksicht nehmen auf'], ['av hensyn til', 'aus Rücksicht auf'], ['til fordel for', 'zugunsten'], ['finne en balanse mellom', 'eine Balance finden zwischen']]),
       ex=[('Vi må veie fordelene opp mot ulempene.', 'Wir müssen die Vorteile gegen die Nachteile abwägen.'),
           ('Utbyggingen gikk på bekostning av viktige beiteområder.', 'Der Ausbau ging auf Kosten wichtiger Weidegebiete.'),
           ('Av hensyn til fuglelivet ble prosjektet stoppet.', 'Aus Rücksicht auf die Vogelwelt wurde das Projekt gestoppt.')],
       mistakes=[('Vi må ta hensyn på naturen.', 'Vi må ta hensyn til naturen.', 'hensyn til.'), ('Det går på kostnad av naturen.', 'Det går på bekostning av naturen.', 'på bekostning av.')])
L.mass('vindkraft', 'm', 'Windkraft', 'Vindkraft er omstridt i Norge.', 'Windkraft ist in Norwegen umstritten.')
L.mass('villmark', 'm', 'Wildnis', 'Det finnes lite urørt villmark igjen.', 'Es gibt nur noch wenig unberührte Wildnis.')
L.mass('reindrift', 'm', 'Rentierzucht', 'Reindrift er viktig for samisk kultur.', 'Rentierzucht ist wichtig für die samische Kultur.')
L.noun('hensyn', 'n', 'Rücksicht, Gesichtspunkt', 'hensynet', 'hensyn', 'hensynene', 'Vi må ta mange hensyn.', 'Wir müssen auf vieles Rücksicht nehmen.')
L.noun('inngrep', 'n', 'Eingriff', 'inngrepet', 'inngrep', 'inngrepene', 'Veien er et stort inngrep i naturen.', 'Die Straße ist ein großer Eingriff in die Natur.')
L.noun('ulempe', 'm', 'Nachteil', 'ulempen', 'ulemper', 'ulempene', 'Hva er ulempene?', 'Was sind die Nachteile?')
L.adj('omstridt', 'umstritten', 'omstridt', 'omstridte', 'Saken er svært omstridt.', 'Die Sache ist sehr umstritten.')
L.adj('urørt', 'unberührt', 'urørt', 'urørte', 'Vi vil bevare urørt natur.', 'Wir wollen unberührte Natur bewahren.')
L.verb('bevare', 'bewahren, erhalten', 'bevarer', 'bevarte', 'har bevart', 'Vi må bevare naturen for framtidige generasjoner.', 'Wir müssen die Natur für künftige Generationen bewahren.')
L.phrase('veie opp mot', 'abwägen gegen', 'Fordelene må veies opp mot ulempene.', 'Die Vorteile müssen gegen die Nachteile abgewogen werden.')
L.phrase('gå på bekostning av', 'auf Kosten von etwas gehen', 'Det skal ikke gå på bekostning av sikkerheten.', 'Das soll nicht auf Kosten der Sicherheit gehen.')
L.examples([('Det handler om å finne en balanse mellom vern og bruk.', 'Es geht darum, eine Balance zwischen Schutz und Nutzung zu finden.'),
            ('Høyesterett slo fast at turbinene var ulovlige.', 'Das Oberste Gericht stellte fest, dass die Turbinen rechtswidrig waren.'),
            ('Mange mener at havvind er et bedre alternativ enn vindkraft på land.', 'Viele meinen, dass Offshore-Wind eine bessere Alternative ist als Windkraft an Land.'),
            ('Beslutningen ble tatt til fordel for industrien.', 'Die Entscheidung wurde zugunsten der Industrie getroffen.'),
            ('Det finnes ingen enkle svar på dette.', 'Darauf gibt es keine einfachen Antworten.')])
L.dialog('Folkemøtet', 'Auf einer Bürgerversammlung wird über einen Windpark diskutiert.', ('Utbygger', 'Innbygger'), [
    ('A', 'Vindparken vil gi strøm til 40 000 husstander og 30 nye arbeidsplasser.', 'Der Windpark wird Strom für 40 000 Haushalte und 30 neue Arbeitsplätze bringen.'),
    ('B', 'Men det går på bekostning av et av de siste urørte områdene i kommunen.', 'Aber das geht auf Kosten eines der letzten unberührten Gebiete der Gemeinde.'),
    ('A', 'Vi har tatt hensyn til det. Turbinene plasseres langt fra turstiene.', 'Darauf haben wir Rücksicht genommen. Die Turbinen werden weit von den Wanderwegen aufgestellt.'),
    ('B', 'Og reindrifta? Området er vinterbeite for reinen.', 'Und die Rentierzucht? Das Gebiet ist Winterweide für die Rentiere.'),
    ('A', 'Det er et viktig hensyn som må veies opp mot behovet for fornybar energi.', 'Das ist ein wichtiger Gesichtspunkt, der gegen den Bedarf an erneuerbarer Energie abgewogen werden muss.'),
    ('B', 'Etter Fosen-dommen burde dere vite at det ikke er nok å love noe.', 'Nach dem Fosen-Urteil solltet ihr wissen, dass es nicht reicht, etwas zu versprechen.')])
L.prep('Vi må ta hensyn ___ naturen.', 'Wir müssen Rücksicht auf die Natur nehmen.', ['til', 'på', 'for'], 'til', 'B2-avveining')
L.prep('Det skal ikke gå på bekostning ___ sikkerheten.', 'Das soll nicht auf Kosten der Sicherheit gehen.', ['av', 'for', 'til'], 'av', 'B2-avveining')
L.prep('Fordelene må veies opp ___ ulempene.', 'Die Vorteile müssen gegen die Nachteile abgewogen werden.', ['mot', 'med', 'til'], 'mot', 'B2-avveining')
L.prep('Beslutningen ble tatt til fordel ___ industrien.', 'Die Entscheidung wurde zugunsten der Industrie getroffen.', ['for', 'av', 'til'], 'for', 'B2-avveining')
L.cw('Av ___ til fuglelivet ble prosjektet stoppet.', 'Aus Rücksicht auf die Vogelwelt wurde das Projekt gestoppt.', ['hensyn', 'hensynet', 'hensikt'], 'hensyn', 'B2-avveining')
L.cw('Saken er svært ___.', 'Die Sache ist sehr umstritten.', ['omstridt', 'omstridd', 'omstrid'], 'omstridt', 'B2-avveining')
L.pick('Welcher Satz drückt eine ausgewogene Haltung aus?', ['Det handler om å finne en balanse mellom vern og bruk.', 'Natur er viktigere enn alt.', 'Vi må bygge overalt.'], 'Det handler om å finne en balanse mellom vern og bruk.', prompt='Haltung', rule='B2-avveining')
L.pick('Worum ging es im Fosen-Fall?', ['Windkraftanlagen verletzten Rechte samischer Rentierzüchter.', 'Eine Ölplattform explodierte.', 'Ein Nationalpark wurde gegründet.'], 'Windkraftanlagen verletzten Rechte samischer Rentierzüchter.', prompt='Landeskunde', rule='B2-avveining')
L.fix('Vi må ta hensyn på de som bor der.', 'Vi må ta hensyn til de som bor der.', 'preposition', 'hensyn til.', 'B2-avveining')
L.fix('Det går på kostnad av naturen.', 'Det går på bekostning av naturen.', 'word', 'på bekostning av.', 'B2-avveining')
L.fix('Vi må veie fordelene mot opp ulempene.', 'Vi må veie fordelene opp mot ulempene.', 'order', 'veie … opp mot.', 'B2-avveining')
L.tno('Die Straße ist ein großer Eingriff in die Natur.', ['Veien er et stort inngrep i naturen.'], 'B2-avveining')
L.tno('Was sind die Nachteile?', ['Hva er ulempene?'], 'B2-avveining')
L.tno('Wir müssen die Natur für künftige Generationen bewahren.', ['Vi må bevare naturen for framtidige generasjoner.', 'Vi må bevare naturen for fremtidige generasjoner.'], 'B2-avveining')
L.tde('Det handler om å finne en balanse mellom vern og bruk.', ['Es geht darum, eine Balance zwischen Schutz und Nutzung zu finden.'], 'B2-avveining')
L.word_in('Eingriff', 'inngrep', None, 'B2-avveining')
L.word_in('umstritten', 'omstridt', None, 'B2-avveining')
L.word_in('Nachteil', 'ulempe', None, 'B2-avveining')
L.cont('Vindkraft er jo fornybar. Hvorfor er du imot?', 'Windkraft ist doch erneuerbar. Warum bist du dagegen?', ['Jeg er ikke imot, men det må ikke gå på bekostning av urørt natur.', 'Fordi jeg liker vind.', 'Det har jeg ikke hensyn til.'], 'Jeg er ikke imot, men det må ikke gå på bekostning av urørt natur.', rule='B2-avveining')
L.listen('Wie viele Haushalte soll der Windpark versorgen?', 'Vindparken vil gi strøm til 40 000 husstander.', ['40 000', '4000', '400 000'], '40 000')
L.listen('Wofür ist das Gebiet wichtig?', 'Området er vinterbeite for reinen.', ['Als Winterweide für Rentiere', 'Als Skigebiet', 'Als Fischgebiet'], 'Als Winterweide für Rentiere')
L.dict('Vi må veie fordelene opp mot ulempene.', 'Wir müssen die Vorteile gegen die Nachteile abwägen.')
L.dict('Av hensyn til fuglelivet ble prosjektet stoppet.', 'Aus Rücksicht auf die Vogelwelt wurde das Projekt gestoppt.')
L.essay('Soll in einem unberührten Berggebiet ein Windpark gebaut werden? Schreibe einen ausgewogenen Text (120–150 Wörter), der Interessen abwägt und mit einer begründeten Meinung endet.',
        ['veie opp mot', 'gå på bekostning av', 'ta hensyn til', 'til fordel for', 'finne en balanse', 'etter en samlet vurdering'],
        'Norge trenger mer fornybar energi for å nå klimamålene, og vindkraft kan gi mye strøm. En vindpark kan også gi nye arbeidsplasser og inntekter til kommunen. På den andre siden er utbyggingen et stort inngrep i naturen. Veier, turbiner og kraftlinjer går på bekostning av urørte områder, fugleliv og friluftsliv. I mange områder må man også ta hensyn til reindrifta og samiske rettigheter, slik Fosen-saken viste. Vi må derfor veie behovet for strøm opp mot verdien av naturen. Etter en samlet vurdering mener jeg at vi ikke bør bygge i de siste urørte områdene. Det er bedre å satse på havvind, energieffektivisering og områder som allerede er bygget ut. Det handler om å finne en balanse mellom vern og bruk.',
        ['Beide Seiten.', 'Abwägungsausdrücke.', 'Begründeter Schluss.'], minWords=110)
L.speak('Vi må veie behovet for strøm opp mot verdien av naturen.', 'Wir müssen den Strombedarf gegen den Wert der Natur abwägen.')
L.save()
