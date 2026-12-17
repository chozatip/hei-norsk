import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Adjektiv/Substantiv + å ----------------
L = Lesson('B1-M10-L01', 'Det er vanskelig å …',
           ['Infinitiv mit «å» nach Adjektiven und Substantiven benutzen', 'Feste Ausdrücke mit Infinitiv kennen (det er på tide å …)', 'Den Infinitiv als Subjekt verwenden'], 'B1-M09-L03')
L.rule('B1-infinitiv-adj', 'å + Infinitiv nach Adjektiv, Substantiv und als Subjekt',
       ['Nach «det er + Adjektiv»: Det er vanskelig å lære norsk. Det er viktig å sove nok. Det er lov/forbudt å …',
        'Nach Substantiven: Jeg har lyst til å … / Jeg har tid til å … / Det er på tide å … (Es ist an der Zeit …) / Det er ingen vits i å … (Es hat keinen Sinn …) / muligheten til å …',
        'Infinitiv als Subjekt: Å lære et nytt språk tar tid. (Eine neue Sprache zu lernen braucht Zeit.) – meist mit «det»: Det tar tid å lære et nytt språk.',
        'Achtung: «å» bleibt immer direkt vor dem Verb – auch verneint: Det er viktig ikke å glemme … / Det er viktig å ikke glemme … (beides üblich).',
        'Deutsch «zu» = å, aber «um … zu» = for å (nächste Lektion).'],
       formula='Det er + Adjektiv + å + Infinitiv',
       ex=[('Det er på tide å gå hjem.', 'Es ist Zeit, nach Hause zu gehen.'), ('Å bo i Norge er dyrt.', 'In Norwegen zu wohnen ist teuer.'), ('Det er ingen vits i å vente lenger.', 'Es hat keinen Sinn, länger zu warten.')],
       mistakes=[('Det er vanskelig lære norsk.', 'Det er vanskelig å lære norsk.', 'Nach Adjektiv: å.'), ('Jeg har lyst å reise.', 'Jeg har lyst til å reise.', 'lyst til å.'), ('Det er tid å gå.', 'Det er på tide å gå.', 'Feste Wendung: på tide.')])
L.phrase('det er på tide å', 'es ist an der Zeit zu', 'Det er på tide å pusse opp.', 'Es ist an der Zeit zu renovieren.')
L.phrase('det er ingen vits i å', 'es hat keinen Sinn zu', 'Det er ingen vits i å krangle.', 'Es hat keinen Sinn zu streiten.')
L.phrase('ha tid til å', 'Zeit haben zu', 'Jeg har ikke tid til å lese.', 'Ich habe keine Zeit zu lesen.')
L.noun('mulighet', 'm', 'Möglichkeit', 'muligheten', 'muligheter', 'mulighetene', 'Jeg fikk muligheten til å studere.', 'Ich bekam die Möglichkeit zu studieren.')
L.noun('vane', 'm', 'Gewohnheit', 'vanen', 'vaner', 'vanene', 'Det er en dårlig vane å bite negler.', 'Es ist eine schlechte Gewohnheit, Nägel zu kauen.')
L.adj('nødvendig', 'notwendig', 'nødvendig', 'nødvendige', 'Er det nødvendig å bestille?', 'Ist es notwendig zu reservieren?')
L.adj('frivillig', 'freiwillig', 'frivillig', 'frivillige', 'Det er frivillig å delta.', 'Die Teilnahme ist freiwillig.')
L.adj('uvanlig', 'ungewöhnlich', 'uvanlig', 'uvanlige', 'Det er uvanlig å se elg i byen.', 'Es ist ungewöhnlich, in der Stadt Elche zu sehen.')
L.verb('delta', 'teilnehmen', 'deltar', 'deltok', 'har deltatt', 'Alle kan delta.', 'Alle können teilnehmen.')
L.examples([('Det er lett å glemme at det er mørkt så tidlig.', 'Man vergisst leicht, dass es so früh dunkel ist.'), ('Er det nødvendig å ha med pass?', 'Ist es notwendig, den Pass mitzunehmen?'),
            ('Å stå opp klokka fem er ikke noe for meg.', 'Um fünf aufzustehen ist nichts für mich.'), ('Det er viktig å ikke gi opp.', 'Es ist wichtig, nicht aufzugeben.'), ('Jeg fikk muligheten til å jobbe i Tromsø et år.', 'Ich bekam die Möglichkeit, ein Jahr in Tromsø zu arbeiten.')])
L.dialog('Nyttårsforsetter', 'Zwei Freunde am 1. Januar.', ('Sara', 'Viktor'), [
    ('A', 'Har du noen nyttårsforsetter?', 'Hast du gute Vorsätze fürs neue Jahr?'),
    ('B', 'Ja, det er på tide å begynne å trene igjen.', 'Ja, es ist Zeit, wieder mit dem Training anzufangen.'),
    ('A', 'Det sa du i fjor også.', 'Das hast du letztes Jahr auch gesagt.'),
    ('B', 'Jeg vet. Det er vanskelig å finne tid til å trene når man jobber så mye.', 'Ich weiß. Es ist schwer, Zeit zum Trainieren zu finden, wenn man so viel arbeitet.'),
    ('A', 'Det er ingen vits i å sette for store mål. Begynn med to ganger i uka.', 'Es hat keinen Sinn, zu große Ziele zu setzen. Fang mit zweimal pro Woche an.'),
    ('B', 'God idé. Å gå til jobben er kanskje en start.', 'Gute Idee. Zu Fuß zur Arbeit zu gehen ist vielleicht ein Anfang.')])
L.cw('Det er vanskelig ___ lære norsk.', 'Es ist schwierig, Norwegisch zu lernen.', ['å', '–', 'for å'], 'å', 'B1-infinitiv-adj')
L.cw('Det er på ___ å gå hjem.', 'Es ist Zeit, nach Hause zu gehen.', ['tide', 'tid', 'tiden'], 'tide', 'B1-infinitiv-adj')
L.cw('Det er ingen ___ i å vente.', 'Es hat keinen Sinn zu warten.', ['vits', 'mening', 'sans'], 'vits', 'B1-infinitiv-adj')
L.cw('Jeg har ikke tid ___ å lese.', 'Ich habe keine Zeit zu lesen.', ['til', 'for', 'om'], 'til', 'B1-infinitiv-adj')
L.cw('___ bo i Norge er dyrt.', 'In Norwegen zu wohnen ist teuer.', ['Å', 'At', 'For å'], 'Å', 'B1-infinitiv-adj')
L.cw('Det er ___ å delta.', 'Die Teilnahme ist freiwillig.', ['frivillig', 'frivillige', 'frivilligt'], 'frivillig', 'B1-infinitiv-adj')
L.fix('Det er viktig sove nok.', 'Det er viktig å sove nok.', 'missing', 'Nach «det er + Adjektiv»: å.', 'B1-infinitiv-adj')
L.fix('Jeg har lyst å se filmen.', 'Jeg har lyst til å se filmen.', 'missing', 'lyst til å.', 'B1-infinitiv-adj')
L.mq('Å lære et språk tar tid.', ['Det tar tid å lære et språk.'], 'Beginne den Satz mit «Det».', 'det … å', 'B1-infinitiv-adj')
L.mq('Det er dyrt å bo i Oslo.', ['Å bo i Oslo er dyrt.'], 'Beginne den Satz mit «Å».', 'Infinitiv als Subjekt', 'B1-infinitiv-adj')
L.tno('Es ist an der Zeit, das Haus zu streichen.', ['Det er på tide å male huset.'], 'B1-infinitiv-adj')
L.tno('Ist es notwendig, einen Tisch zu reservieren?', ['Er det nødvendig å bestille bord?'], 'B1-infinitiv-adj')
L.tno('Es ist wichtig, nicht aufzugeben.', ['Det er viktig å ikke gi opp.', 'Det er viktig ikke å gi opp.'], 'B1-infinitiv-adj')
L.tde('Det er lett å glemme at det er mørkt så tidlig.', ['Man vergisst leicht, dass es so früh dunkel ist.', 'Es ist leicht zu vergessen, dass es so früh dunkel ist.'], 'B1-infinitiv-adj')
L.word_in('Gewohnheit', 'vane', None, 'B1-infinitiv-adj')
L.word_in('notwendig', 'nødvendig', None, 'B1-infinitiv-adj')
L.word_in('teilnehmen', 'delta', None, 'B1-infinitiv-adj')
L.listen('Was will Viktor anfangen?', 'Det er på tide å begynne å trene igjen.', ['Wieder zu trainieren', 'Weniger zu arbeiten', 'Norwegisch zu lernen'], 'Wieder zu trainieren')
L.listen('Was rät Sara?', 'Det er ingen vits i å sette for store mål.', ['Keine zu großen Ziele setzen', 'Jeden Tag trainieren', 'Einen Trainer nehmen'], 'Keine zu großen Ziele setzen')
L.dict('Det er på tide å gå hjem.', 'Es ist Zeit, nach Hause zu gehen.')
L.dict('Å bo i Norge er dyrt.', 'In Norwegen zu wohnen ist teuer.')
L.open('Schreibe 6 Sätze über das Leben in deiner Stadt oder in Norwegen: Was ist leicht, schwer, wichtig, teuer, ungewöhnlich? Benutze mindestens einmal «Å …» als Subjekt und einen festen Ausdruck.',
       ['det er lett å', 'det er vanskelig å', 'å … er', 'det er på tide å', 'det er ingen vits i å'],
       'Det er lett å komme seg rundt i Oslo med kollektivtransport. Det er vanskelig å finne en billig leilighet. Å spise ute er veldig dyrt. Det er viktig å ha gode klær om vinteren. Det er uvanlig å se folk som går over på rødt lys. Nå er det på tide å lære meg å gå på ski!',
       ['å nach Adjektiven.', 'Infinitiv als Subjekt.'])
L.speak('Det er vanskelig å finne tid til å trene.', 'Es ist schwer, Zeit zum Trainieren zu finden.')
L.save()

# ---------------- L02 Präposition + å ----------------
L = Lesson('B1-M10-L02', 'For å, uten å, i stedet for å',
           ['Zweck mit «for å» ausdrücken (um … zu)', '«uten å», «i stedet for å», «ved å» und «etter å ha» benutzen', 'Präpositionen vor Infinitiven richtig einsetzen'], 'B1-M10-L01')
L.rule('B1-prep-infinitiv', 'Präposition + å + Infinitiv',
       ['for å = um … zu (Zweck): Jeg lærer norsk for å få jobb.',
        'uten å = ohne … zu: Han gikk uten å si ha det.',
        'i stedet for å = (an)statt … zu: I stedet for å klage, burde du gjøre noe.',
        'ved å = indem, dadurch dass: Du sparer penger ved å sykle.',
        'etter å ha + Partizip = nachdem … (hat/hatte): Etter å ha spist, gikk vi en tur. (Subjekt muss gleich sein!)',
        'før … : Hier keine Infinitivkonstruktion mit «før å»; man sagt: før du går / før vi spiser.',
        'Andere Präpositionen: interessert i å, flink til å, redd for å, glad i å, vant til å (gewohnt sein), lei av å.'],
       table=(['Norwegisch', 'Deutsch'], [['for å', 'um … zu'], ['uten å', 'ohne … zu'], ['i stedet for å', 'statt … zu'], ['ved å', 'indem'], ['etter å ha + Partizip', 'nachdem'], ['vant til å', 'gewohnt sein zu']]),
       ex=[('Hun flyttet til Oslo for å studere.', 'Sie zog nach Oslo, um zu studieren.'), ('Han forlot festen uten å si ha det.', 'Er verließ die Party, ohne sich zu verabschieden.'), ('Etter å ha jobbet i ti timer, var jeg helt utslitt.', 'Nachdem ich zehn Stunden gearbeitet hatte, war ich völlig erschöpft.')],
       mistakes=[('Jeg kom å hjelpe.', 'Jeg kom for å hjelpe.', 'Zweck: for å.'), ('Uten si noe gikk han.', 'Uten å si noe gikk han.', 'uten å + Infinitiv.'), ('Etter å spise gikk vi.', 'Etter å ha spist gikk vi.', 'etter å ha + Partizip.'), ('Før å gå, …', 'Før du går, …', 'Kein «før å».')])
L.phrase('for å', 'um … zu', 'Jeg sparer for å kjøpe bil.', 'Ich spare, um ein Auto zu kaufen.')
L.phrase('uten å', 'ohne … zu', 'Han gikk uten å betale.', 'Er ging, ohne zu bezahlen.')
L.phrase('i stedet for å', 'statt … zu', 'I stedet for å kjøre, syklet hun.', 'Statt zu fahren, radelte sie.')
L.phrase('ved å', 'indem', 'Man lærer ved å prøve.', 'Man lernt, indem man es ausprobiert.')
L.phrase('etter å ha', 'nachdem … (hat)', 'Etter å ha lest boka, så jeg filmen.', 'Nachdem ich das Buch gelesen hatte, sah ich den Film.')
L.adj('vant', 'gewohnt', 'vant', 'vante', 'Jeg er vant til å stå opp tidlig.', 'Ich bin gewohnt, früh aufzustehen.')
L.adj('utslitt', 'erschöpft', 'utslitt', 'utslitte', 'Jeg er helt utslitt.', 'Ich bin völlig erschöpft.')
L.verb('spare', 'sparen', 'sparer', 'sparte', 'har spart', 'Vi sparer til ferie.', 'Wir sparen für den Urlaub.')
L.verb('forlate', 'verlassen', 'forlater', 'forlot', 'har forlatt', 'Han forlot rommet uten å si noe.', 'Er verließ den Raum, ohne etwas zu sagen.')
L.verb('forbedre', 'verbessern', 'forbedrer', 'forbedret', 'har forbedret', 'Jeg ser på serier for å forbedre norsken.', 'Ich schaue Serien, um mein Norwegisch zu verbessern.')
L.examples([('Jeg hører på podkaster for å forbedre uttalen.', 'Ich höre Podcasts, um meine Aussprache zu verbessern.'), ('Hun lånte boka uten å spørre.', 'Sie lieh sich das Buch, ohne zu fragen.'),
            ('I stedet for å ta fly, tok vi nattoget.', 'Statt zu fliegen, nahmen wir den Nachtzug.'), ('Du kan spare mye strøm ved å senke temperaturen.', 'Du kannst viel Strom sparen, indem du die Temperatur senkst.'), ('Etter å ha bodd i Norge i fem år, er jeg vant til mørket.', 'Nachdem ich fünf Jahre in Norwegen gewohnt habe, bin ich an die Dunkelheit gewöhnt.')])
L.reading('Tips for å lære norsk raskere', [('Mange spør hvordan de kan lære norsk raskere. Her er noen råd:', 'Viele fragen, wie sie schneller Norwegisch lernen können. Hier sind einige Tipps:'),
                                            ('Bytt språk på telefonen for å se norske ord hver dag.', 'Stell die Sprache am Handy um, um jeden Tag norwegische Wörter zu sehen.'),
                                            ('I stedet for å se serier med engelsk tekst, bruk norsk tekst.', 'Statt Serien mit englischen Untertiteln zu schauen, benutze norwegische.'),
                                            ('Du lærer mest ved å snakke – også uten å være perfekt.', 'Du lernst am meisten, indem du sprichst – auch ohne perfekt zu sein.'),
                                            ('Etter å ha lært et nytt ord, prøv å bruke det i en setning samme dag.', 'Nachdem du ein neues Wort gelernt hast, versuche, es am selben Tag in einem Satz zu benutzen.')],
          [('Warum soll man die Handysprache umstellen?', ['Um täglich norwegische Wörter zu sehen', 'Um Akku zu sparen', 'Um Apps zu finden'], 'Um täglich norwegische Wörter zu sehen'),
           ('Welche Untertitel werden empfohlen?', ['Norwegische', 'Englische', 'Keine'], 'Norwegische'),
           ('Wodurch lernt man laut Text am meisten?', ['Durch Sprechen', 'Durch Grammatikbücher', 'Durch Radio'], 'Durch Sprechen')])
L.cw('Hun flyttet til Oslo ___ å studere.', 'Sie zog nach Oslo, um zu studieren.', ['for', 'til', 'om'], 'for', 'B1-prep-infinitiv')
L.cw('Han gikk ___ å si ha det.', 'Er ging, ohne sich zu verabschieden.', ['uten', 'for', 'ved'], 'uten', 'B1-prep-infinitiv')
L.cw('I stedet ___ å klage, burde du gjøre noe.', 'Statt dich zu beschweren, solltest du etwas tun.', ['for', 'av', 'til'], 'for', 'B1-prep-infinitiv')
L.cw('Du sparer penger ___ å sykle.', 'Du sparst Geld, indem du Rad fährst.', ['ved', 'med', 'for'], 'ved', 'B1-prep-infinitiv')
L.cw('Etter å ___ spist, gikk vi en tur.', 'Nachdem wir gegessen hatten, gingen wir spazieren.', ['ha', 'har', 'hadde'], 'ha', 'B1-prep-infinitiv')
L.cw('Jeg er vant ___ å stå opp tidlig.', 'Ich bin gewohnt, früh aufzustehen.', ['til', 'med', 'for'], 'til', 'B1-prep-infinitiv')
L.cw('Hun er flink ___ å lage mat.', 'Sie kann gut kochen.', ['til', 'i', 'på'], 'til', 'B1-prep-infinitiv')
L.fix('Jeg kom å hjelpe deg.', 'Jeg kom for å hjelpe deg.', 'missing', 'Zweck: for å.', 'B1-prep-infinitiv')
L.fix('Etter å spise middag, så vi film.', 'Etter å ha spist middag, så vi film.', 'form', 'etter å ha + Partizip.', 'B1-prep-infinitiv')
L.fix('Han lånte bilen uten spørre.', 'Han lånte bilen uten å spørre.', 'missing', 'uten å + Infinitiv.', 'B1-prep-infinitiv')
L.mq('Jeg lærer norsk. Jeg vil få jobb i Norge.', ['Jeg lærer norsk for å få jobb i Norge.'], 'Verbinde mit «for å».', 'for å', 'B1-prep-infinitiv')
L.mq('Han gikk. Han betalte ikke.', ['Han gikk uten å betale.'], 'Verbinde mit «uten å».', 'uten å', 'B1-prep-infinitiv')
L.mq('Hun tok ikke bussen. Hun gikk.', ['I stedet for å ta bussen, gikk hun.', 'Hun gikk i stedet for å ta bussen.'], 'Verbinde mit «i stedet for å».', 'i stedet for å', 'B1-prep-infinitiv')
L.tno('Ich spare, um ein Auto zu kaufen.', ['Jeg sparer for å kjøpe bil.', 'Jeg sparer for å kjøpe en bil.'], 'B1-prep-infinitiv')
L.tno('Man lernt, indem man spricht.', ['Man lærer ved å snakke.'], 'B1-prep-infinitiv')
L.tno('Nachdem ich das Buch gelesen hatte, sah ich den Film.', ['Etter å ha lest boka, så jeg filmen.', 'Etter å ha lest boken, så jeg filmen.'], 'B1-prep-infinitiv')
L.tde('I stedet for å ta fly, tok vi nattoget.', ['Statt zu fliegen, nahmen wir den Nachtzug.', 'Anstatt das Flugzeug zu nehmen, nahmen wir den Nachtzug.'], 'B1-prep-infinitiv')
L.word_in('erschöpft', 'utslitt', None, 'B1-prep-infinitiv')
L.word_in('verbessern', 'forbedre', None, 'B1-prep-infinitiv')
L.word_in('verlassen', 'forlate', None, 'B1-prep-infinitiv')
L.listen('Was soll man nach dem Lernen eines Wortes tun?', 'Etter å ha lært et nytt ord, prøv å bruke det i en setning samme dag.', ['Es am selben Tag benutzen', 'Es aufschreiben', 'Es zehnmal wiederholen'], 'Es am selben Tag benutzen')
L.listen('Wie lernt man am meisten?', 'Du lærer mest ved å snakke – også uten å være perfekt.', ['Durch Sprechen, auch wenn es nicht perfekt ist', 'Durch Lesen', 'Durch perfekte Grammatik'], 'Durch Sprechen, auch wenn es nicht perfekt ist')
L.dict('Hun flyttet til Oslo for å studere.', 'Sie zog nach Oslo, um zu studieren.')
L.dict('Etter å ha jobbet i ti timer, var jeg helt utslitt.', 'Nachdem ich zehn Stunden gearbeitet hatte, war ich völlig erschöpft.')
L.essay('Gib Tipps zu einem Thema, das du gut kennst (Geld sparen, gesund leben, eine Sprache lernen). 80–100 Wörter mit «for å», «uten å», «i stedet for å», «ved å» und «etter å ha».',
        ['for å', 'uten å', 'i stedet for å', 'ved å', 'etter å ha'],
        'Det er lettere enn man tror å spare penger. For å få oversikt bør du skrive ned alt du bruker i en måned. Mange kjøper ting uten å tenke over om de trenger dem. I stedet for å kjøpe kaffe på vei til jobben, kan du ta med termos. Du kan også spare mye ved å lage matpakke. Etter å ha gjort dette i noen måneder, vil du se at kontoen vokser. Og husk: Det er lov å kose seg av og til!',
        ['Präpositionen + å korrekt.', 'etter å ha + Partizip.'], minWords=80)
L.speak('Jeg ser på norske serier for å forbedre norsken min.', 'Ich schaue norwegische Serien, um mein Norwegisch zu verbessern.')
L.save()

# ---------------- L03 Verb + Objekt + Infinitiv ----------------
L = Lesson('B1-M10-L03', 'Hun fikk meg til å le: la, få, se, høre',
           ['Konstruktionen «la / se / høre + Objekt + Infinitiv» (ohne å) benutzen', '«få noen til å» (jemanden dazu bringen) verwenden', '«hjelpe noen (med å)» und «be noen (om å)» richtig bilden'], 'B1-M10-L02')
L.rule('B1-objekt-infinitiv', 'Verb + Objekt + Infinitiv',
       ['OHNE å: la (lassen), se (sehen), høre (hören), kjenne (spüren) + Objekt + Infinitiv: La meg hjelpe deg! Jeg så ham gå. Vi hørte henne synge.',
        'MIT til å: få noen til å (jdn. dazu bringen): Hun fikk meg til å le. Filmen fikk meg til å tenke.',
        'hjelpe noen (med å): Kan du hjelpe meg (med å) bære? – beides möglich.',
        'be noen (om å): Hun ba meg (om å) vente.',
        'få + Partizip = (sich) etwas machen lassen: Jeg må få reparert bilen. (Ich muss das Auto reparieren lassen.)'],
       table=(['Konstruktion', 'Beispiel', 'Deutsch'], [['la + Obj. + Inf.', 'La barna leke!', 'Lass die Kinder spielen!'], ['se + Obj. + Inf.', 'Jeg så ham falle.', 'Ich sah ihn fallen.'], ['få + Obj. + til å', 'Hun fikk meg til å le.', 'Sie brachte mich zum Lachen.'], ['få + Partizip', 'Jeg fikk klipt håret.', 'Ich habe mir die Haare schneiden lassen.']]),
       ex=[('La meg tenke litt.', 'Lass mich ein bisschen nachdenken.'), ('Vi hørte noen rope om hjelp.', 'Wir hörten jemanden um Hilfe rufen.'), ('Hva fikk deg til å flytte til Norge?', 'Was hat dich dazu gebracht, nach Norwegen zu ziehen?')],
       mistakes=[('La meg å hjelpe.', 'La meg hjelpe.', 'Nach «la» kein å.'), ('Jeg så ham å komme.', 'Jeg så ham komme.', 'Nach «se» kein å.'), ('Hun fikk meg å le.', 'Hun fikk meg til å le.', 'få noen til å.')])
L.verb('la', 'lassen', 'lar', 'lot', 'har latt', 'La meg prøve!', 'Lass mich versuchen!')
L.verb('få til', 'schaffen, hinbekommen', 'får til', 'fikk til', 'har fått til', 'Jeg fikk det ikke til.', 'Ich habe es nicht hinbekommen.')
L.verb('le', 'lachen', 'ler', 'lo', 'har ledd', 'Hun fikk alle til å le.', 'Sie brachte alle zum Lachen.')
L.verb('rope', 'rufen', 'roper', 'ropte', 'har ropt', 'Noen ropte om hjelp.', 'Jemand rief um Hilfe.')
L.verb('bære', 'tragen', 'bærer', 'bar', 'har båret', 'Kan du hjelpe meg å bære sofaen?', 'Kannst du mir helfen, das Sofa zu tragen?')
L.verb('klippe', 'schneiden', 'klipper', 'klipte', 'har klipt', 'Jeg må få klipt håret.', 'Ich muss mir die Haare schneiden lassen.')
L.verb('overtale', 'überreden', 'overtaler', 'overtalte', 'har overtalt', 'Hun overtalte meg til å bli med.', 'Sie überredete mich mitzukommen.')
L.verb('tvinge', 'zwingen', 'tvinger', 'tvang', 'har tvunget', 'Ingen kan tvinge deg til å gjøre det.', 'Niemand kann dich zwingen, das zu tun.')
L.examples([('Foreldrene lot oss være oppe til midnatt.', 'Die Eltern ließen uns bis Mitternacht aufbleiben.'), ('Jeg så toget kjøre fra meg.', 'Ich sah den Zug vor meiner Nase abfahren.'),
            ('Hva fikk deg til å begynne å lære norsk?', 'Was hat dich dazu gebracht, Norwegisch zu lernen?'), ('Vi må få malt huset før vinteren.', 'Wir müssen das Haus vor dem Winter streichen lassen.'), ('Hun overtalte meg til å bli med på tur.', 'Sie überredete mich, mit auf Tour zu kommen.')])
L.dialog('Hvorfor Norge?', 'Eine Journalistin interviewt einen Zugezogenen.', ('Journalist', 'Diego'), [
    ('A', 'Hva fikk deg til å flytte fra Spania til Bodø?', 'Was hat dich dazu gebracht, von Spanien nach Bodø zu ziehen?'),
    ('B', 'Kjærligheten! Kona mi overtalte meg til å prøve et år.', 'Die Liebe! Meine Frau hat mich überredet, es ein Jahr zu probieren.'),
    ('A', 'Og hva syntes du om mørketida?', 'Und was hieltest du von der Polarnacht?'),
    ('B', 'Det første året fikk den meg nesten til å reise hjem. Men så så jeg nordlyset danse over byen.', 'Im ersten Jahr hat sie mich fast dazu gebracht, nach Hause zu fahren. Aber dann sah ich das Nordlicht über der Stadt tanzen.'),
    ('A', 'Og da ble du?', 'Und dann bist du geblieben?'),
    ('B', 'Ja. La meg si det sånn: Nå ville ingen fått meg til å flytte herfra.', 'Ja. Lass es mich so sagen: Jetzt würde mich niemand dazu bringen, von hier wegzuziehen.')])
L.cw('La meg ___ deg!', 'Lass mich dir helfen!', ['hjelpe', 'å hjelpe', 'hjelper'], 'hjelpe', 'B1-objekt-infinitiv')
L.cw('Jeg så ham ___.', 'Ich sah ihn fallen.', ['falle', 'å falle', 'falt'], 'falle', 'B1-objekt-infinitiv')
L.cw('Hun fikk meg ___ å le.', 'Sie brachte mich zum Lachen.', ['til', 'for', 'om'], 'til', 'B1-objekt-infinitiv')
L.cw('Jeg må få ___ bilen.', 'Ich muss das Auto reparieren lassen.', ['reparert', 'reparere', 'å reparere'], 'reparert', 'B1-objekt-infinitiv')
L.cw('Vi hørte noen ___ om hjelp.', 'Wir hörten jemanden um Hilfe rufen.', ['rope', 'å rope', 'ropte'], 'rope', 'B1-objekt-infinitiv')
L.cw('Ingen kan tvinge deg ___ å gjøre det.', 'Niemand kann dich zwingen, das zu tun.', ['til', 'for', 'med'], 'til', 'B1-objekt-infinitiv')
L.cw('Foreldrene ___ oss være oppe lenge.', 'Die Eltern ließen uns lange aufbleiben.', ['lot', 'lar', 'latt'], 'lot', 'B1-objekt-infinitiv')
L.fix('La meg å tenke.', 'La meg tenke.', 'extra', 'Nach «la» kein å.', 'B1-objekt-infinitiv')
L.fix('Filmen fikk meg å gråte.', 'Filmen fikk meg til å gråte.', 'missing', 'få noen til å.', 'B1-objekt-infinitiv')
L.fix('Jeg hørte henne å synge.', 'Jeg hørte henne synge.', 'extra', 'Nach «høre» kein å.', 'B1-objekt-infinitiv')
L.mq('Frisøren klipte håret mitt. (få)', ['Jeg fikk klipt håret.', 'Jeg fikk klipt håret mitt.'], 'Formuliere mit «få + Partizip».', 'machen lassen', 'B1-objekt-infinitiv')
L.tno('Was hat dich dazu gebracht, Norwegisch zu lernen?', ['Hva fikk deg til å lære norsk?', 'Hva fikk deg til å begynne å lære norsk?'], 'B1-objekt-infinitiv')
L.tno('Lass die Kinder spielen!', ['La barna leke!'], 'B1-objekt-infinitiv')
L.tno('Sie überredete mich mitzukommen.', ['Hun overtalte meg til å bli med.', 'Hun overtalte meg til å komme med.'], 'B1-objekt-infinitiv')
L.tde('Jeg så toget kjøre fra meg.', ['Ich sah den Zug vor meiner Nase abfahren.', 'Ich sah den Zug ohne mich abfahren.'], 'B1-objekt-infinitiv')
L.vconj('le – Präteritum', 'unregelmäßig', ['lo'], 'B1-objekt-infinitiv')
L.vconj('la – Präteritum', 'unregelmäßig', ['lot'], 'B1-objekt-infinitiv')
L.word_in('überreden', 'overtale', None, 'B1-objekt-infinitiv')
L.word_in('zwingen', 'tvinge', None, 'B1-objekt-infinitiv')
L.listen('Wer überredete Diego?', 'Kona mi overtalte meg til å prøve et år.', ['Seine Frau', 'Sein Chef', 'Seine Mutter'], 'Seine Frau')
L.listen('Was hielt ihn in Bodø?', 'Men så så jeg nordlyset danse over byen.', ['Das Nordlicht', 'Die Arbeit', 'Das Wetter'], 'Das Nordlicht')
L.dict('Hva fikk deg til å flytte til Norge?', 'Was hat dich dazu gebracht, nach Norwegen zu ziehen?')
L.dict('Vi må få malt huset før vinteren.', 'Wir müssen das Haus vor dem Winter streichen lassen.')
L.open('«Hva fikk deg til å …?» Beantworte die Frage zu einer wichtigen Entscheidung (Umzug, Beruf, Norwegisch lernen). 5–7 Sätze mit «få … til å», «la», «se/høre … + Infinitiv» und «overtale».',
       ['det som fikk meg til å', 'la meg', 'jeg så', 'overtalte meg til å', 'ingen kunne få meg til å'],
       'Det som fikk meg til å lære norsk, var en reise til Lofoten. Jeg så fiskerne jobbe i den kalde vinden og hørte dem snakke en dialekt jeg ikke forsto. Jeg ville forstå dem! Vennen min overtalte meg til å ta et kurs. Lærerne lot oss snakke mye fra første time. Nå kan ingen få meg til å slutte.',
       ['Kein å nach la/se/høre.', 'få … til å korrekt.'])
L.speak('Hva fikk deg til å flytte til Norge?', 'Was hat dich dazu gebracht, nach Norwegen zu ziehen?')
L.save()
