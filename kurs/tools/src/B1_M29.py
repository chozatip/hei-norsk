import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Grammatik I: Zeiten, Modus, Passiv ----------------
L = Lesson('B1-M29-L01', 'Wiederholung: Zeiten, Konjunktiv, Passiv',
           ['Zeiten, Irrealis und Passiv auf B1-Niveau wiederholen', 'Typische Fehler in diesen Bereichen erkennen und korrigieren'], 'B1-M28-L03', kind='review')
L.text('Verben auf B1-Niveau – Überblick', [
    'Präteritum vs. Perfekt: Zeitpunkt in der Vergangenheit → Präteritum (I fjor flyttet vi). Erfahrung/Dauer bis jetzt → Perfekt (Jeg har bodd her i fem år). Plusquamperfekt für die Vorvergangenheit: Da vi kom, hadde filmen begynt.',
    'Zukunft in der Vergangenheit: Han sa at han skulle komme. – Det kom til å bli en lang natt.',
    'Bedingung und Irrealis: Hvis jeg har tid, kommer jeg (real). Hvis jeg hadde tid, ville jeg kommet (irreal Gegenwart). Hvis jeg hadde hatt tid, ville jeg ha kommet (irreal Vergangenheit).',
    'Passiv: bli-Passiv für Vorgänge (Huset ble bygget i 1950), s-Passiv nach Modalverben und für Regeln (Skjemaet må fylles ut; Det selges is her). Mit Handelndem: av (Boka ble skrevet av Ibsen).',
    '«skal ha» + Partizip = angeblich: Han skal ha vunnet. – ifølge = laut.',
    'Partizipien als Adjektive: spennende (wirkt so) vs. spent (fühlt sich so); skuffet – skuffede.'],
       ex=[('Hvis jeg hadde visst det, ville jeg ha ringt deg.', 'Wenn ich das gewusst hätte, hätte ich dich angerufen.'), ('Brua ble åpnet i går av ordføreren.', 'Die Brücke wurde gestern vom Bürgermeister eröffnet.'), ('Søknaden må sendes innen fredag.', 'Der Antrag muss bis Freitag geschickt werden.'),
           ('Da jeg kom hjem, hadde alle allerede spist.', 'Als ich nach Hause kam, hatten alle schon gegessen.'), ('Hun sa at hun skulle ringe senere.', 'Sie sagte, dass sie später anrufen würde.')])
L.verb('repetere', 'wiederholen', 'repeterer', 'repeterte', 'har repetert', 'Vi repeterer B1-grammatikken.', 'Wir wiederholen die B1-Grammatik.')
L.cw('I fjor ___ vi til Tromsø.', 'Letztes Jahr sind wir nach Tromsø gezogen.', ['flyttet', 'har flyttet', 'hadde flyttet'], 'flyttet', 'B1-pret-perf')
L.cw('Da vi kom, ___ filmen allerede begynt.', 'Als wir kamen, hatte der Film schon begonnen.', ['hadde', 'har', 'var'], 'hadde', 'B1-pluskv-form')
L.cw('Han sa at han ___ komme klokka fem.', 'Er sagte, dass er um fünf kommen würde.', ['skulle', 'skal', 'ville ha'], 'skulle', 'B1-skulle')
L.cw('Hvis jeg ___ rik, ville jeg kjøpt en hytte.', 'Wenn ich reich wäre, würde ich eine Hütte kaufen.', ['var', 'er', 'hadde vært'], 'var', 'B1-irreal-naa')
L.cw('Hvis du hadde spurt, ville jeg ___ hjulpet deg.', 'Wenn du gefragt hättest, hätte ich dir geholfen.', ['ha', 'har', 'hadde'], 'ha', 'B1-irreal-fortid')
L.cw('Huset ___ bygget i 1920.', 'Das Haus wurde 1920 gebaut.', ['ble', 'var blitt', 'har'], 'ble', 'B1-bli-passiv')
L.cw('Skjemaet må ___ ut.', 'Das Formular muss ausgefüllt werden.', ['fylles', 'fylle', 'fylt'], 'fylles', 'B1-passiv-modal')
L.cw('Boka ble skrevet ___ Ibsen.', 'Das Buch wurde von Ibsen geschrieben.', ['av', 'fra', 'med'], 'av', 'B1-bli-passiv')
L.cw('Tyven skal ___ kommet gjennom vinduet.', 'Der Dieb soll durchs Fenster gekommen sein.', ['ha', 'har', 'være'], 'ha', 'B1-skal-ha')
L.cw('Filmen var veldig ___.', 'Der Film war sehr spannend.', ['spennende', 'spent', 'spennet'], 'spennende', 'B1-partisipp-adj')
L.cw('Vi var ___ over resultatet.', 'Wir waren vom Ergebnis enttäuscht.', ['skuffede', 'skuffende', 'skuffet seg'], 'skuffede', 'B1-partisipp-adj')
L.cw('Det ___ å bli regn i morgen.', 'Es wird morgen regnen (Vorhersage).', ['kommer til', 'skal', 'vil ha'], 'kommer til', 'B1-kom-til-aa')
L.fix('Jeg har flyttet til Norge i 2019.', 'Jeg flyttet til Norge i 2019.', 'form', 'Zeitpunkt → Präteritum.', 'B1-pret-perf')
L.fix('Hvis jeg hadde tid, jeg ville hjelpe deg.', 'Hvis jeg hadde tid, ville jeg hjelpe deg.', 'order', 'Nach Nebensatz: Verb zuerst.', 'B1-irreal-naa')
L.fix('Hvis jeg visste det, ville jeg ha ringt. (gestern)', 'Hvis jeg hadde visst det, ville jeg ha ringt.', 'form', 'Irreal Vergangenheit: hadde + Partizip.', 'B1-irreal-fortid')
L.fix('Skjemaet må fylle ut.', 'Skjemaet må fylles ut.', 'form', 'Nach Modalverb: s-Passiv.', 'B1-passiv-modal')
L.fix('Huset ble bygget fra en kjent arkitekt.', 'Huset ble bygget av en kjent arkitekt.', 'preposition', 'Handelnder: av.', 'B1-bli-passiv')
L.fix('Han skal har stjålet en bil.', 'Han skal ha stjålet en bil.', 'form', 'skal + ha.', 'B1-skal-ha')
L.fix('Jeg var veldig spennende før eksamen.', 'Jeg var veldig spent før eksamen.', 'form', 'Gefühl → spent.', 'B1-partisipp-adj')
L.tense('Vi bygger et nytt hus.', 'Passiv Präteritum (bli)', ['Et nytt hus ble bygget.', 'Et nytt hus ble bygd.'], 'B1-bli-passiv')
L.tense('Hvis jeg har penger, reiser jeg.', 'irreal Gegenwart', ['Hvis jeg hadde penger, ville jeg reist.', 'Hvis jeg hadde penger, ville jeg reise.', 'Hvis jeg hadde penger, ville jeg ha reist.'], 'B1-irreal-naa')
L.tense('Vi spiser. Så går vi.', 'Plusquamperfekt mit «etter at»', ['Etter at vi hadde spist, gikk vi.'], 'B1-pluskv-bruk')
L.tno('Wenn ich du wäre, würde ich die Stelle annehmen.', ['Hvis jeg var deg, ville jeg tatt jobben.', 'Hvis jeg var deg, ville jeg ta jobben.', 'Hvis jeg var deg, ville jeg takket ja til jobben.'], 'B1-rad-anbefaling')
L.tno('Die Brücke wurde gestern eröffnet.', ['Brua ble åpnet i går.', 'Broen ble åpnet i går.'], 'B1-bli-passiv')
L.tno('Hier werden Fahrräder verkauft.', ['Her selges sykler.', 'Det selges sykler her.'], 'B1-s-passiv')
L.tno('Er soll krank sein.', ['Han skal være syk.'], 'B1-skal-ha')
L.tde('Hvis jeg hadde visst det, ville jeg ha ringt deg.', ['Wenn ich das gewusst hätte, hätte ich dich angerufen.'], 'B1-irreal-fortid')
L.tde('Hun sa at hun skulle ringe senere.', ['Sie sagte, dass sie später anrufen würde.', 'Sie sagte, sie werde später anrufen.'], 'B1-skulle')
L.dict('Søknaden må sendes innen fredag.', 'Der Antrag muss bis Freitag geschickt werden.')
L.speak('Hvis jeg hadde hatt mer tid, ville jeg ha lært norsk raskere.', 'Wenn ich mehr Zeit gehabt hätte, hätte ich schneller Norwegisch gelernt.')
L.save()

# ---------------- L02 Grammatik II: Satzbau, Konnektoren ----------------
L = Lesson('B1-M29-L02', 'Wiederholung: Satzbau und Textbindung',
           ['Wortstellung, Nebensätze und Konnektoren auf B1-Niveau wiederholen', 'Adverbstellung und indirekte Rede sicher anwenden'], 'B1-M29-L01', kind='review')
L.text('Satzbau auf B1-Niveau – Überblick', [
    'V2 immer im Hauptsatz: Heldigvis HADDE vi kart. – Dessuten ER det billig. – Den dagen GLEMMER jeg aldri.',
    'Nebensatz: Satzadverbien (ikke, aldri, egentlig, kanskje, nok) VOR dem Verb: … fordi jeg ikke har tid; … at hun egentlig ikke vil.',
    'for (denn) = Hauptsatz: …, for jeg har ikke tid. fordi/siden/ettersom = Nebensatz. nemlig steht nach dem Verb: Jeg er nemlig syk.',
    'Indirekte Rede: Han sa at han var trøtt. – Hun spurte om jeg kom. – Hun spurte hvor jeg bodde. (Keine Inversion in der indirekten Frage!) – Hva som / hvem som als Subjekt.',
    'Relativsätze: som (Subjekt und Objekt; als Objekt weglassbar), der (Ort), da (Zeit). «noe som» bezieht sich auf den ganzen Satz.',
    'Konnektoren: selv om, likevel, derimot, mens, i stedet for å, uansett hva, jo … jo/desto.'],
       ex=[('Selv om det regnet, gikk vi tur.', 'Obwohl es regnete, gingen wir spazieren.'), ('Hun spurte hvor jeg kom fra.', 'Sie fragte, woher ich komme.'), ('Jeg kan ikke komme, for jeg har ikke tid.', 'Ich kann nicht kommen, denn ich habe keine Zeit.'),
           ('Jo mer du øver, jo bedre blir du.', 'Je mehr du übst, desto besser wirst du.'), ('Han snakker fire språk, noe som er nyttig.', 'Er spricht vier Sprachen, was nützlich ist.')])
L.cw('Dessuten ___ det billig.', 'Außerdem ist es billig.', ['er', 'det er', 'være'], 'er', 'B1-argumentasjon')
L.cw('Jeg tror at hun ___ ikke kommer.', 'Ich glaube, dass sie eigentlich nicht kommt.', ['egentlig', 'kommer', 'er'], 'egentlig', 'B1-meningsadverb')
L.cw('Vi blir hjemme, ___ vi har ikke bil.', 'Wir bleiben zu Hause, denn wir haben kein Auto.', ['for', 'fordi', 'siden'], 'for', 'B1-for-nemlig')
L.cw('Hun spurte ___ jeg ville ha kaffe.', 'Sie fragte, ob ich Kaffee wollte.', ['om', 'hvis', 'at'], 'om', 'B1-indirekte-sporsmal')
L.cw('Jeg vet ikke hva ___ skjedde.', 'Ich weiß nicht, was passiert ist.', ['som', 'at', 'det'], 'som', 'B1-det-som')
L.cw('Byen ___ jeg ble født, er liten.', 'Die Stadt, in der ich geboren wurde, ist klein.', ['der', 'da', 'hvor som'], 'der', 'B1-relativ-der-da')
L.cw('___ det var dyrt, kjøpte vi det.', 'Obwohl es teuer war, kauften wir es.', ['Selv om', 'Likevel', 'Derfor'], 'Selv om', 'B1-motsetning')
L.cw('Jo eldre jeg blir, ___ mer forstår jeg.', 'Je älter ich werde, desto mehr verstehe ich.', ['jo', 'så', 'enn'], 'jo', 'B1-jo-desto')
L.cw('Uansett hva ___ skjer, ringer jeg.', 'Egal was passiert, ich rufe an.', ['som', 'det', 'at'], 'som', 'B1-uansett')
L.cw('Jeg snakker tre språk, ___ er nyttig.', 'Ich spreche drei Sprachen, was nützlich ist.', ['noe som', 'som', 'hva'], 'noe som', 'B1-soknad')
L.build('Sie fragte, wo ich wohne.', 'Hun spurte hvor jeg bodde .', ['bodde jeg'], 'B1-indirekte-sporsmal')
L.build('…, weil ich keine Zeit habe.', 'fordi jeg ikke har tid', ['har ikke'], 'B1-for-nemlig')
L.build('Zum Glück hatten wir eine Karte.', 'Heldigvis hadde vi kart .', ['vi hadde'], 'B1-variasjon')
L.fix('Hun spurte hvor bodde jeg.', 'Hun spurte hvor jeg bodde.', 'order', 'Indirekte Frage: keine Inversion.', 'B1-indirekte-sporsmal')
L.fix('Jeg vet ikke hvem kommer.', 'Jeg vet ikke hvem som kommer.', 'missing', 'hvem als Subjekt: hvem som.', 'B1-det-som')
L.fix('Vi kom for sent, fordi bussen kom ikke.', 'Vi kom for sent, fordi bussen ikke kom.', 'order', 'Nebensatz: ikke vor dem Verb.', 'B1-for-nemlig')
L.fix('Selv om det regnet, vi gikk tur.', 'Selv om det regnet, gikk vi tur.', 'order', 'Nach Nebensatz: Verb zuerst.', 'B1-motsetning')
L.fix('Nemlig jeg er syk.', 'Jeg er nemlig syk.', 'order', 'nemlig nach dem Verb.', 'B1-for-nemlig')
L.fix('I går sa han at han er trøtt.', 'I går sa han at han var trøtt.', 'form', 'Indirekte Rede: Zeitverschiebung.', 'B1-indirekte-utsagn')
L.mq('«Kommer du i morgen?» spurte hun.', ['Hun spurte om jeg kom i morgen.', 'Hun spurte om jeg kommer i morgen.', 'Hun spurte om jeg kom dagen etter.'], 'Indirekte Rede.', 'Indirekte Frage', 'B1-indirekte-sporsmal')
L.mq('«Ring meg!» sa hun.', ['Hun ba meg ringe henne.', 'Hun ba meg om å ringe henne.', 'Hun sa at jeg skulle ringe henne.'], 'Indirekte Aufforderung.', 'Indirekte Rede', 'B1-indirekte-oppfordring')
L.tno('Obwohl ich müde war, ging ich zur Arbeit.', ['Selv om jeg var trøtt, gikk jeg på jobb.', 'Selv om jeg var sliten, gikk jeg på jobb.', 'Selv om jeg var trøtt, gikk jeg på jobben.'], 'B1-motsetning')
L.tno('Ich weiß nicht, was passiert ist.', ['Jeg vet ikke hva som skjedde.', 'Jeg vet ikke hva som har skjedd.'], 'B1-det-som')
L.tno('Die Stadt, in der ich wohne, ist schön.', ['Byen der jeg bor, er fin.', 'Byen jeg bor i, er fin.', 'Byen hvor jeg bor, er fin.'], 'B1-relativ-der-da')
L.tde('Jo mer du øver, jo bedre blir du.', ['Je mehr du übst, desto besser wirst du.'], 'B1-jo-desto')
L.tde('Han ba meg om å komme tidlig.', ['Er bat mich, früh zu kommen.'], 'B1-indirekte-oppfordring')
L.dict('Selv om det regnet, gikk vi tur.', 'Obwohl es regnete, gingen wir spazieren.')
L.speak('Hun spurte hvor jeg kom fra, og jeg sa at jeg egentlig er fra Wien.', 'Sie fragte, woher ich komme, und ich sagte, dass ich eigentlich aus Wien bin.')
L.save()

# ---------------- L03 Wortschatz und Kommunikation ----------------
L = Lesson('B1-M29-L03', 'Wiederholung: Wortschatz und Kommunikation B1',
           ['Wichtige Redemittel und Wortfelder aus B1 wiederholen', 'Situationsgerecht reagieren (Meinung, Zustimmung, Beschwerde, Smalltalk)'], 'B1-M29-L02', kind='review')
L.text('Kommunikation auf B1-Niveau – Überblick', [
    'Meinung: Jeg synes (Eindruck) – Jeg tror (Vermutung) – Jeg mener at (begründete Meinung) – Etter min mening …',
    'Zustimmen/Widersprechen: Det er jeg enig i. – Det har du rett i. – Jeg ser det litt annerledes. – Jo (auf verneinte Fragen). – Tvert imot!',
    'Argumentieren: For det første … Dessuten … På den ene siden … på den andre siden … Alt i alt …',
    'Höflich bitten und klagen: Kunne du …? – Jeg ber om at … – Jeg ville satt pris på om … – Jeg viser til …',
    'Smalltalk: …, er det ikke? / …, gjør du ikke? – Enn du? – Forresten … – Nå må jeg komme meg av gårde.',
    'Wortbildung: u- (uhøflig), mis- (misforstå), -het (frihet), -ing (løsning), Komposita (arbeidsplass – Genus nach dem letzten Teil).',
    'Feste Wendungen: Takk for sist! – Det lønner seg. – Det kommer an på. – Ta det med ro!'],
       ex=[('Det er jeg helt enig i.', 'Da stimme ich völlig zu.'), ('Jeg ser det litt annerledes.', 'Ich sehe das etwas anders.'), ('Takk for sist!', 'Danke für das letzte Treffen!'),
           ('Det lønner seg å bestille tidlig.', 'Es lohnt sich, früh zu buchen.'), ('Jeg ville satt pris på et raskt svar.', 'Ich würde mich über eine schnelle Antwort freuen.')])
L.cw('Jeg ___ det blir regn i morgen.', 'Ich glaube, es regnet morgen.', ['tror', 'synes', 'mener'], 'tror', 'B1-mene-synes-tro')
L.cw('Det er jeg enig ___.', 'Da stimme ich zu.', ['i', 'med', 'på'], 'i', 'B1-enighet')
L.cw('– Du liker ikke fisk? – ___, jeg elsker fisk!', '– Du magst keinen Fisch? – Doch, ich liebe Fisch!', ['Jo', 'Ja', 'Nei'], 'Jo', 'B1-uenighet')
L.cw('På den ene siden er det dyrt, på den ___ siden er det praktisk.', 'Einerseits ist es teuer, andererseits praktisch.', ['andre', 'annen', 'neste'], 'andre', 'B1-argumentasjon')
L.cw('Det ___ seg å kjøpe årskort.', 'Es lohnt sich, eine Jahreskarte zu kaufen.', ['lønner', 'betaler', 'koster'], 'lønner', 'B1-rad-anbefaling')
L.cw('Det var ___ å avbryte.', 'Es war unhöflich zu unterbrechen.', ['uhøflig', 'mishøflig', 'ikkehøflig'], 'uhøflig', 'B1-prefiks')
L.cw('Vi fant en god ___.', 'Wir fanden eine gute Lösung.', ['løsning', 'løshet', 'løselse'], 'løsning', 'B1-suffiks')
L.cw('Hun jobber på et ___.', 'Sie arbeitet in einem Krankenhaus.', ['sykehus', 'syke hus', 'sykhus'], 'sykehus', 'B1-sammensetning')
L.cw('Du bor i Bergen, ___ du ikke?', 'Du wohnst in Bergen, oder nicht?', ['gjør', 'bor', 'er'], 'gjør', 'B1-halesporsmal')
L.cw('Takk for ___!', 'Danke für das letzte Treffen!', ['sist', 'siste', 'sidst'], 'sist', 'B1-hilsen')
L.cw('Jeg har jobbet her ___ fem år.', 'Ich arbeite seit fünf Jahren hier.', ['i', 'siden', 'for'], 'i', 'B1-tidsrom')
L.cw('Du ___ ikke komme før ni. (musst nicht)', 'Du musst nicht vor neun kommen.', ['trenger', 'må', 'har lov'], 'trenger', 'B1-plikt-rett')
L.cont('Jeg synes vi burde ha flere sykkelveier.', 'Ich finde, wir sollten mehr Radwege haben.', ['Det er jeg helt enig i!', 'Gratulerer med dagen!', 'God bedring!'], 'Det er jeg helt enig i!', rule='B1-enighet')
L.cont('Jeg har fått jobben i Tromsø!', 'Ich habe die Stelle in Tromsø bekommen!', ['Så kjekt! Gratulerer!', 'Det var leit å høre.', 'Tvert imot!'], 'Så kjekt! Gratulerer!', rule='B1-utrop')
L.cont('Unnskyld, hva betyr «dugnad»?', 'Entschuldigung, was bedeutet «dugnad»?', ['Det er når naboer jobber sammen frivillig.', 'Det er jeg enig i.', 'Lykke til!'], 'Det er når naboer jobber sammen frivillig.', rule='B1-oppklaring')
L.cont('Vi har ikke mottatt betaling for fakturaen.', 'Wir haben keine Zahlung für die Rechnung erhalten.', ['Beklager, jeg betaler i dag.', 'For et vær!', 'Det er nå engang sånn.'], 'Beklager, jeg betaler i dag.', rule='B1-formell-epost')
L.fix('Jeg tenker at det er en god idé.', ['Jeg synes at det er en god idé.', 'Jeg synes det er en god idé.', 'Jeg mener at det er en god idé.'], 'word', 'tenke nicht für Meinungen.', 'B1-mene-synes-tro')
L.fix('Gratulerer til bursdagen!', 'Gratulerer med bursdagen!', 'preposition', 'gratulere med.', 'B1-hilsen')
L.fix('En sykehus ligger i sentrum.', 'Et sykehus ligger i sentrum.', 'gender', 'Genus nach dem letzten Teil (et hus).', 'B1-sammensetning')
L.fix('Du må ikke komme i morgen. (= musst nicht)', ['Du trenger ikke komme i morgen.', 'Du trenger ikke å komme i morgen.', 'Du slipper å komme i morgen.'], 'word', 'må ikke = darf nicht.', 'B1-plikt-rett')
L.tno('Ich sehe das etwas anders.', ['Jeg ser det litt annerledes.'], 'B1-uenighet')
L.tno('Was meinst du damit?', ['Hva mener du med det?'], 'B1-diskusjon')
L.tno('Ich würde mich über eine schnelle Antwort freuen.', ['Jeg ville satt pris på et raskt svar.'], 'B1-klage')
L.tde('Det kommer an på været.', ['Es kommt auf das Wetter an.'], 'B1-uenighet')
L.word_in('Vorschlag', 'forslag', None, 'B1-enighet')
L.word_in('Erfahrung', 'erfaring', None, 'B1-tidsrom')
L.word_in('Bescheid (Behörde)', 'vedtak', None, 'B1-nominalstil')
L.word_in('Gewohnheit', 'vane', None, 'B1-vane')
L.dict('Jeg ser det litt annerledes, men jeg skjønner hva du mener.', 'Ich sehe das etwas anders, aber ich verstehe, was du meinst.')
L.speak('Det har du rett i, men på den andre siden er det ganske dyrt.', 'Da hast du recht, aber andererseits ist es ziemlich teuer.')
L.save()
