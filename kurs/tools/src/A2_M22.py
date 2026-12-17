import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Gefühle ----------------
L = Lesson('A2-M22-L01', 'Hvordan har du det? Følelser',
           ['Gefühle benennen', 'Sagen, worüber man sich freut oder ärgert (Präpositionen)', '«bli» + Adjektiv für Gefühlsänderungen benutzen'], 'A2-M21-L03')
L.rule('A2-folelser', 'Gefühle mit Präpositionen',
       ['være glad for (sich freuen über): Jeg er glad for gaven. – være glad i (gern haben, lieben): Jeg er glad i deg.',
        'være lei seg (traurig sein): Hun er lei seg. – være lei av (genug haben von): Jeg er lei av regnet.',
        'være sint på (wütend auf jdn.): Han er sint på meg. – sint for (wegen): Hun er sint for at jeg kom for sent.',
        'være redd for (Angst haben vor), være skuffet over (enttäuscht von), være stolt av (stolz auf), være fornøyd med (zufrieden mit), være nervøs for (nervös wegen).',
        'Veränderung: bli + Adjektiv: Jeg ble glad / sint / redd. (Ich wurde … / Ich habe mich gefreut …)'],
       table=(['Gefühl', 'Präposition', 'Beispiel'], [['glad', 'for / i', 'glad for hjelpen / glad i deg'], ['lei seg', '(over)', 'lei seg over det som skjedde'], ['sint', 'på', 'sint på sjefen'], ['redd', 'for', 'redd for hunder'], ['stolt', 'av', 'stolt av barna'], ['fornøyd', 'med', 'fornøyd med jobben'], ['skuffet', 'over', 'skuffet over resultatet']]),
       ex=[('Jeg er så glad for at du kom!', 'Ich freue mich so, dass du gekommen bist!'), ('Hun er redd for edderkopper.', 'Sie hat Angst vor Spinnen.'), ('Vi er veldig stolte av deg.', 'Wir sind sehr stolz auf dich.')],
       mistakes=[('Jeg er glad i gaven.', 'Jeg er glad for gaven.', 'glad i = jemanden/etwas lieben; glad for = sich freuen über.'), ('Han er sint med meg.', 'Han er sint på meg.', 'sint på + Person.'), ('Jeg er lei.', 'Jeg er lei meg.', 'Traurig = lei seg (mit Reflexivpronomen).')])
L.adj('glad', 'froh, glücklich', 'glad', 'glade', 'Hun ble glad da hun så meg.', 'Sie hat sich gefreut, als sie mich sah.')
L.adj('sint', 'wütend', 'sint', 'sinte', 'Han er sint på naboen.', 'Er ist wütend auf den Nachbarn.')
L.adj('redd', 'ängstlich, erschrocken', 'redd', 'redde', 'Barnet er redd for mørket.', 'Das Kind hat Angst vor der Dunkelheit.')
L.adj('skuffet', 'enttäuscht', 'skuffet', 'skuffede', 'Jeg er skuffet over filmen.', 'Ich bin vom Film enttäuscht.')
L.adj('stolt', 'stolz', 'stolt', 'stolte', 'Hun er stolt av sønnen sin.', 'Sie ist stolz auf ihren Sohn.')
L.adj('fornøyd', 'zufrieden', 'fornøyd', 'fornøyde', 'Er du fornøyd med den nye jobben?', 'Bist du mit dem neuen Job zufrieden?')
L.adj('nervøs', 'nervös', 'nervøst', 'nervøse', 'Jeg er nervøs for eksamen.', 'Ich bin wegen der Prüfung nervös.')
L.adj('ensom', 'einsam', 'ensomt', 'ensomme', 'Han følte seg ensom i den nye byen.', 'Er fühlte sich in der neuen Stadt einsam.')
L.phrase('være lei seg', 'traurig sein', 'Hun er lei seg fordi katten er syk.', 'Sie ist traurig, weil die Katze krank ist.')
L.phrase('være glad i', 'gern haben, lieben', 'Jeg er glad i deg.', 'Ich hab dich lieb.')
L.verb('føle seg', 'sich fühlen', 'føler seg', 'følte seg', 'har følt seg', 'Jeg føler meg mye bedre i dag.', 'Ich fühle mich heute viel besser.')
L.mass('glede', 'm', 'Freude', 'Til min store glede vant vi.', 'Zu meiner großen Freude haben wir gewonnen.')
L.examples([('Jeg ble så glad da jeg fikk jobben!', 'Ich habe mich so gefreut, als ich den Job bekam!'), ('Hvorfor er du lei deg?', 'Warum bist du traurig?'),
            ('Jeg er lei av å vente.', 'Ich habe es satt zu warten.'), ('Mamma ble sint fordi vi kom hjem for sent.', 'Mama wurde wütend, weil wir zu spät nach Hause kamen.'), ('Hun føler seg ensom etter flyttingen.', 'Sie fühlt sich nach dem Umzug einsam.')])
L.dialog('Hva er i veien?', 'Eine Freundin bemerkt, dass Tom traurig ist.', ('Ella', 'Tom'), [
    ('A', 'Du ser lei deg ut. Er det noe i veien?', 'Du siehst traurig aus. Ist etwas los?'),
    ('B', 'Ja, litt. Jeg fikk ikke jobben jeg søkte på.', 'Ja, ein bisschen. Ich habe den Job nicht bekommen, auf den ich mich beworben habe.'),
    ('A', 'Å nei, det var leit. Du må være skuffet.', 'Oh nein, das tut mir leid. Du musst enttäuscht sein.'),
    ('B', 'Veldig. Jeg var så sikker på at intervjuet gikk bra.', 'Sehr. Ich war mir so sicher, dass das Vorstellungsgespräch gut lief.'),
    ('A', 'Jeg er stolt av deg uansett. Du kommer til å finne noe bedre.', 'Ich bin trotzdem stolz auf dich. Du wirst etwas Besseres finden.'),
    ('B', 'Takk, det er godt å høre. Jeg er glad for at du er her.', 'Danke, das tut gut zu hören. Ich bin froh, dass du da bist.')])
L.cw('Jeg er glad ___ gaven.', 'Ich freue mich über das Geschenk.', ['for', 'i', 'på'], 'for', 'A2-folelser')
L.cw('Jeg er så glad ___ deg.', 'Ich hab dich so lieb.', ['i', 'for', 'av'], 'i', 'A2-folelser')
L.cw('Sjefen er sint ___ meg.', 'Der Chef ist wütend auf mich.', ['på', 'med', 'for'], 'på', 'A2-folelser')
L.cw('Hun er redd ___ hunder.', 'Sie hat Angst vor Hunden.', ['for', 'av', 'på'], 'for', 'A2-folelser')
L.cw('Vi er stolte ___ deg.', 'Wir sind stolz auf dich.', ['av', 'på', 'over'], 'av', 'A2-folelser')
L.cw('Er du fornøyd ___ hotellet?', 'Bist du mit dem Hotel zufrieden?', ['med', 'av', 'for'], 'med', 'A2-folelser')
L.cw('Jeg er skuffet ___ resultatet.', 'Ich bin vom Ergebnis enttäuscht.', ['over', 'på', 'i'], 'over', 'A2-folelser')
L.cw('Hvorfor er du lei ___?', 'Warum bist du traurig?', ['deg', 'seg', 'du'], 'deg', 'A2-folelser')
L.fix('Jeg er glad i hjelpen din.', 'Jeg er glad for hjelpen din.', 'preposition', 'Sich über etwas freuen = glad for.', 'A2-folelser')
L.fix('Hun er sint med kjæresten sin.', 'Hun er sint på kjæresten sin.', 'preposition', 'sint på + Person.', 'A2-folelser')
L.adjf('Vi er ___ (stolt) av barna våre.', 'Plural', ['stolte'], 'A2-folelser')
L.tno('Ich habe mich so gefreut, als ich den Brief bekam.', ['Jeg ble så glad da jeg fikk brevet.'], 'A2-folelser')
L.tno('Ich habe den Regen satt.', ['Jeg er lei av regnet.'], 'A2-folelser')
L.tno('Er fühlt sich einsam.', ['Han føler seg ensom.'], 'A2-folelser')
L.tde('Jeg er nervøs for eksamen i morgen.', ['Ich bin wegen der Prüfung morgen nervös.', 'Ich bin nervös wegen der Prüfung morgen.'], 'A2-folelser')
L.word_in('enttäuscht', 'skuffet', None, 'A2-folelser')
L.word_in('zufrieden', 'fornøyd', None, 'A2-folelser')
L.listen('Warum ist Tom traurig?', 'Jeg fikk ikke jobben jeg søkte på.', ['Er hat den Job nicht bekommen.', 'Er hat seine Wohnung verloren.', 'Seine Freundin ist weggezogen.'], 'Er hat den Job nicht bekommen.')
L.listen('Was sagt Ella?', 'Jeg er stolt av deg uansett.', ['Sie ist trotzdem stolz auf ihn.', 'Sie ist auch enttäuscht.', 'Sie ist wütend auf den Chef.'], 'Sie ist trotzdem stolz auf ihn.')
L.dict('Jeg er så glad for at du kom.', 'Ich freue mich so, dass du gekommen bist.')
L.dict('Hun er redd for mørket.', 'Sie hat Angst vor der Dunkelheit.')
L.open('Schreibe über drei Situationen: Wann hast du dich zuletzt gefreut, geärgert und wann warst du nervös? (ble glad / sint / nervøs … da …)',
       ['jeg ble glad da', 'jeg ble sint fordi', 'jeg var nervøs for', 'stolt av'],
       'Jeg ble veldig glad da søsteren min fikk en baby i mars. Forrige uke ble jeg sint fordi bussen ikke kom, og jeg kom for sent på jobb. Jeg var nervøs for norskprøven, men det gikk bra. Nå er jeg stolt av meg selv.',
       ['Richtige Präpositionen.', 'bli/være richtig verwendet.'])
L.speak('Jeg er glad for at du er her.', 'Ich bin froh, dass du da bist.')
L.save()

# ---------------- L02 Wünsche ----------------
L = Lesson('A2-M22-L02', 'Ønsker og drømmer',
           ['Wünsche höflich und stark ausdrücken', '«skulle ønske» und «hadde lyst til» benutzen', 'Über Träume sprechen: Hvis jeg hadde …, ville jeg …'], 'A2-M22-L01')
L.rule('A2-onske', 'Wünsche ausdrücken',
       ['Lust: Jeg har lyst til å … (Ich habe Lust zu …). Vergangen/höflich: Jeg hadde lyst til å …',
        'Höflich wollen: Jeg vil gjerne … / Jeg skulle gjerne hatt … (Ich hätte gern …).',
        'Unerfüllbarer Wunsch: Jeg skulle ønske (at) jeg hadde mer tid. (Ich wünschte, ich hätte mehr Zeit.) – Nach «skulle ønske» steht Präteritum.',
        'Traum / Bedingung: Hvis jeg hadde mye penger, ville jeg reist rundt i verden. (Wenn ich viel Geld hätte, würde ich um die Welt reisen.) Muster: Hvis + Präteritum, ville + Infinitiv/Perfektpartizip.',
        'drømme om (träumen von): Jeg drømmer om et hus ved sjøen.'],
       formula='Hvis + Präteritum …, ville + (ha) + Verb …',
       ex=[('Jeg skulle ønske det var sommer.', 'Ich wünschte, es wäre Sommer.'), ('Hvis jeg hadde tid, ville jeg lære å spille gitar.', 'Wenn ich Zeit hätte, würde ich Gitarre spielen lernen.'), ('Jeg skulle gjerne hatt en kopp kaffe.', 'Ich hätte gern eine Tasse Kaffee.')],
       mistakes=[('Jeg skulle ønske jeg har mer tid.', 'Jeg skulle ønske jeg hadde mer tid.', 'Nach «skulle ønske» steht Präteritum.'), ('Hvis jeg har penger, ville jeg kjøpe en båt.', 'Hvis jeg hadde penger, ville jeg kjøpt en båt.', 'Irreal: hvis + Präteritum.'), ('Jeg drømmer av et hus.', 'Jeg drømmer om et hus.', 'drømme om.')])
L.noun('ønske', 'n', 'Wunsch', 'ønsket', 'ønsker', 'ønskene', 'Hva er ditt største ønske?', 'Was ist dein größter Wunsch?')
L.noun('drøm', 'm', 'Traum', 'drømmen', 'drømmer', 'drømmene', 'Det er drømmen min å bo i Norge.', 'Es ist mein Traum, in Norwegen zu leben.')
L.mass('lyst', 'm', 'Lust', 'Jeg har ikke lyst til å gå ut i kveld.', 'Ich habe heute Abend keine Lust auszugehen.')
L.verb('ønske', 'wünschen', 'ønsker', 'ønsket', 'har ønsket', 'Jeg ønsker deg god bedring.', 'Ich wünsche dir gute Besserung.')
L.verb('drømme', 'träumen', 'drømmer', 'drømte', 'har drømt', 'Hun drømmer om å bli lege.', 'Sie träumt davon, Ärztin zu werden.')
L.verb('håpe', 'hoffen', 'håper', 'håpet', 'har håpet', 'Jeg håper det blir fint vær.', 'Ich hoffe, es wird schönes Wetter.')
L.phrase('skulle ønske', 'wünschte (irreal)', 'Jeg skulle ønske jeg kunne fly.', 'Ich wünschte, ich könnte fliegen.')
L.phrase('ha lyst til', 'Lust haben zu', 'Har du lyst til å bli med?', 'Hast du Lust mitzukommen?')
L.examples([('Hvis jeg vant i Lotto, ville jeg kjøpt en hytte på fjellet.', 'Wenn ich im Lotto gewinnen würde, würde ich eine Hütte in den Bergen kaufen.'), ('Jeg skulle ønske at du kunne bli lenger.', 'Ich wünschte, du könntest länger bleiben.'),
            ('Har du lyst til å se en film i kveld?', 'Hast du Lust, heute Abend einen Film zu schauen?'), ('Jeg håper at vi ses snart igjen.', 'Ich hoffe, dass wir uns bald wiedersehen.'), ('Barna ønsker seg en hund til jul.', 'Die Kinder wünschen sich zu Weihnachten einen Hund.')])
L.dialog('Hvis du kunne velge …', 'Zwei Kollegen in der Mittagspause.', ('Aisha', 'Kim'), [
    ('A', 'Hvis du kunne bo hvor som helst, hvor ville du bodd?', 'Wenn du überall wohnen könntest, wo würdest du wohnen?'),
    ('B', 'I en liten by ved havet. Jeg drømmer om å ha en båt.', 'In einer kleinen Stadt am Meer. Ich träume davon, ein Boot zu haben.'),
    ('A', 'Det høres fint ut. Jeg skulle ønske jeg hadde mer fritid.', 'Das klingt schön. Ich wünschte, ich hätte mehr Freizeit.'),
    ('B', 'Hva ville du gjort da?', 'Was würdest du dann machen?'),
    ('A', 'Jeg ville lært meg å male. Det har jeg hatt lyst til lenge.', 'Ich würde malen lernen. Darauf habe ich schon lange Lust.'),
    ('B', 'Du kan jo begynne med et kveldskurs!', 'Du kannst ja mit einem Abendkurs anfangen!')])
L.cw('Jeg skulle ønske jeg ___ mer tid.', 'Ich wünschte, ich hätte mehr Zeit.', ['hadde', 'har', 'ha'], 'hadde', 'A2-onske')
L.cw('Hvis jeg ___ rik, ville jeg reist mye.', 'Wenn ich reich wäre, würde ich viel reisen.', ['var', 'er', 'blir'], 'var', 'A2-onske')
L.cw('Har du lyst ___ å bli med?', 'Hast du Lust mitzukommen?', ['til', 'på', 'for'], 'til', 'A2-onske')
L.cw('Hun drømmer ___ å bli lege.', 'Sie träumt davon, Ärztin zu werden.', ['om', 'av', 'på'], 'om', 'A2-onske')
L.cw('Jeg skulle gjerne ___ en kaffe.', 'Ich hätte gern einen Kaffee.', ['hatt', 'ha', 'hadde'], 'hatt', 'A2-onske')
L.cw('Jeg ___ at det blir fint vær i morgen.', 'Ich hoffe, dass es morgen schönes Wetter gibt.', ['håper', 'ønsker', 'drømmer'], 'håper', 'A2-onske')
L.fix('Jeg skulle ønske jeg kan snakke flytende norsk.', 'Jeg skulle ønske jeg kunne snakke flytende norsk.', 'form', 'Nach «skulle ønske» Präteritum: kunne.', 'A2-onske')
L.fix('Hvis jeg har tid, ville jeg hjulpet deg.', 'Hvis jeg hadde tid, ville jeg hjulpet deg.', 'form', 'Irreale Bedingung: hvis + Präteritum.', 'A2-onske')
L.mq('Jeg har ikke bil.', ['Jeg skulle ønske jeg hadde bil.', 'Jeg skulle ønske jeg hadde en bil.', 'Jeg skulle ønske at jeg hadde bil.', 'Jeg skulle ønske at jeg hadde en bil.'], 'Mache einen Wunsch daraus.', 'skulle ønske …', 'A2-onske')
L.mq('Jeg kan ikke svømme.', ['Jeg skulle ønske jeg kunne svømme.', 'Jeg skulle ønske at jeg kunne svømme.'], 'Mache einen Wunsch daraus.', 'skulle ønske …', 'A2-onske')
L.build('Wenn ich Zeit hätte, würde ich dir helfen.', 'Hvis jeg hadde tid , ville jeg hjulpet deg .', ['har', 'vil'], 'A2-onske')
L.tno('Ich wünschte, es wäre Wochenende.', ['Jeg skulle ønske det var helg.', 'Jeg skulle ønske at det var helg.'], 'A2-onske')
L.tno('Hast du Lust, ins Kino zu gehen?', ['Har du lyst til å gå på kino?'], 'A2-onske')
L.tno('Ich hoffe, dass wir uns bald sehen.', ['Jeg håper at vi ses snart.', 'Jeg håper vi ses snart.', 'Jeg håper at vi sees snart.'], 'A2-onske')
L.tde('Barna ønsker seg en hund til jul.', ['Die Kinder wünschen sich zu Weihnachten einen Hund.', 'Die Kinder wünschen sich einen Hund zu Weihnachten.'], 'A2-onske')
L.word_in('Traum', 'drøm', None, 'A2-onske')
L.word_in('hoffen', 'håpe', None, 'A2-onske')
L.listen('Wovon träumt Kim?', 'Jeg drømmer om å ha en båt.', ['Von einem Boot', 'Von einem Haus in den Bergen', 'Von einer Weltreise'], 'Von einem Boot')
L.listen('Was würde Aisha mit mehr Freizeit machen?', 'Jeg ville lært meg å male.', ['Malen lernen', 'Segeln', 'Reisen'], 'Malen lernen')
L.dict('Jeg skulle ønske du kunne bli lenger.', 'Ich wünschte, du könntest länger bleiben.')
L.dict('Har du lyst til å bli med på kino?', 'Hast du Lust, mit ins Kino zu kommen?')
L.open('Was würdest du tun, wenn du ein Jahr frei und genug Geld hättest? Schreibe 5–6 Sätze und einen Wunsch mit «skulle ønske».',
       ['hvis jeg hadde', 'ville jeg', 'jeg drømmer om', 'jeg skulle ønske'],
       'Hvis jeg hadde ett år fri, ville jeg reist til Nord-Norge. Jeg ville bodd på en gård og lært å fiske. Jeg drømmer om å se nordlyset. Jeg ville også lest mange norske bøker. Jeg skulle ønske jeg kunne gjøre det nå, men jeg må jobbe.',
       ['Irreale Bedingung korrekt.', 'skulle ønske + Präteritum.'])
L.speak('Hvis jeg hadde mer tid, ville jeg lært å spille gitar.', 'Wenn ich mehr Zeit hätte, würde ich Gitarre spielen lernen.')
L.save()

# ---------------- L03 Vorlieben ----------------
L = Lesson('A2-M22-L03', 'Hva foretrekker du?',
           ['Vorlieben vergleichen: liker best, foretrekker, heller', 'Meinungen begründen', 'Über Hobbys und Geschmack sprechen'], 'A2-M22-L02')
L.rule('A2-preferanse', 'Vorlieben: liker bedre / best, foretrekker, heller',
       ['like – like bedre – like best: Jeg liker te bedre enn kaffe. Jeg liker vinteren best.',
        'foretrekke (bevorzugen): Jeg foretrekker tog framfor fly. / Jeg foretrekker å lese.',
        'heller (lieber): Jeg vil heller gå enn å kjøre. Skal vi heller ta bussen?',
        'Begründen: Jeg synes (at) … fordi … / Det beste med … er at … / Det verste med … er …',
        'Egal: Det spiller ingen rolle (Das spielt keine Rolle). Det er det samme for meg.'],
       table=(['Ausdruck', 'Bedeutung'], [['liker … bedre enn', 'mag … lieber als'], ['liker … best', 'mag … am liebsten'], ['foretrekker … framfor', 'bevorzuge … gegenüber'], ['vil heller … enn', 'würde lieber … als'], ['det spiller ingen rolle', 'es ist egal']]),
       ex=[('Jeg liker fisk bedre enn kjøtt.', 'Ich mag Fisch lieber als Fleisch.'), ('Jeg foretrekker å jobbe hjemmefra.', 'Ich arbeite lieber von zu Hause aus.'), ('Skal vi heller gå på kafé?', 'Sollen wir lieber ins Café gehen?')],
       mistakes=[('Jeg liker te mer bedre.', 'Jeg liker te bedre.', 'bedre ist schon Komparativ.'), ('Jeg foretrekker te enn kaffe.', 'Jeg foretrekker te framfor kaffe.', 'foretrekke … framfor.'), ('Jeg liker mest vinteren.', 'Jeg liker vinteren best.', 'liker … best.')])
L.verb('foretrekke', 'bevorzugen', 'foretrekker', 'foretrakk', 'har foretrukket', 'Hun foretrekker å sykle til jobben.', 'Sie fährt lieber mit dem Rad zur Arbeit.')
L.word('heller', 'lieber, eher', 'adverb', 'Jeg vil heller bli hjemme.', 'Ich bleibe lieber zu Hause.')
L.word('framfor', 'gegenüber, statt', 'preposition', 'Jeg velger tog framfor fly.', 'Ich wähle den Zug statt des Flugzeugs.')
L.noun('smak', 'm', 'Geschmack', 'smaken', 'smaker', 'smakene', 'Det er en smakssak.', 'Das ist Geschmackssache.')
L.noun('hobby', 'm', 'Hobby', 'hobbyen', 'hobbyer', 'hobbyene', 'Hva er hobbyene dine?', 'Was sind deine Hobbys?')
L.noun('fordel', 'm', 'Vorteil', 'fordelen', 'fordeler', 'fordelene', 'En fordel med tog er at man kan lese.', 'Ein Vorteil des Zuges ist, dass man lesen kann.')
L.noun('ulempe', 'm', 'Nachteil', 'ulempen', 'ulemper', 'ulempene', 'Ulempen er at det tar lang tid.', 'Der Nachteil ist, dass es lange dauert.')
L.verb('velge', 'wählen', 'velger', 'valgte', 'har valgt', 'Jeg valgte den røde.', 'Ich habe die rote gewählt.')
L.phrase('det spiller ingen rolle', 'das ist egal', 'Det spiller ingen rolle for meg.', 'Das ist mir egal.')
L.examples([('Hva liker du best: å lese eller å se på film?', 'Was machst du lieber: lesen oder Filme schauen?'), ('Det beste med å bo på landet er roen.', 'Das Beste am Leben auf dem Land ist die Ruhe.'),
            ('Jeg vil heller gå tur enn å sitte inne.', 'Ich gehe lieber spazieren, als drinnen zu sitzen.'), ('Fordelen med byen er at alt er i nærheten.', 'Der Vorteil der Stadt ist, dass alles in der Nähe ist.'), ('Vi kan spise pizza eller sushi – det er det samme for meg.', 'Wir können Pizza oder Sushi essen – mir ist es egal.')])
L.dialog('By eller land?', 'Zwei Freunde diskutieren, wo sie wohnen möchten.', ('Nora', 'Ali'), [
    ('A', 'Vil du heller bo i byen eller på landet?', 'Würdest du lieber in der Stadt oder auf dem Land wohnen?'),
    ('B', 'Jeg foretrekker byen. Det er mer liv, og jeg trenger ikke bil.', 'Ich bevorzuge die Stadt. Da ist mehr los, und ich brauche kein Auto.'),
    ('A', 'Men ulempen er at det er dyrt og mye bråk.', 'Aber der Nachteil ist, dass es teuer und laut ist.'),
    ('B', 'Det stemmer. Hva liker du best med landet?', 'Das stimmt. Was magst du am meisten am Land?'),
    ('A', 'Roen og naturen. Jeg liker skogen bedre enn kafeer.', 'Die Ruhe und die Natur. Ich mag den Wald lieber als Cafés.'),
    ('B', 'Ja, det er en smakssak.', 'Ja, das ist Geschmackssache.')])
L.cw('Jeg liker te ___ enn kaffe.', 'Ich mag Tee lieber als Kaffee.', ['bedre', 'best', 'mer'], 'bedre', 'A2-preferanse')
L.cw('Jeg liker sommeren ___.', 'Ich mag den Sommer am liebsten.', ['best', 'bedre', 'mest'], 'best', 'A2-preferanse')
L.cw('Jeg foretrekker tog ___ fly.', 'Ich ziehe den Zug dem Flugzeug vor.', ['framfor', 'enn', 'som'], 'framfor', 'A2-preferanse')
L.cw('Jeg vil ___ bli hjemme i kveld.', 'Ich bleibe heute Abend lieber zu Hause.', ['heller', 'bedre', 'gjerne'], 'heller', 'A2-preferanse')
L.cw('Det spiller ingen ___.', 'Das ist egal.', ['rolle', 'roll', 'sak'], 'rolle', 'A2-preferanse')
L.cw('Hun ___ å sykle før hun begynte å jobbe hjemme.', 'Sie fuhr lieber Rad, bevor sie anfing, von zu Hause zu arbeiten.', ['foretrakk', 'foretrekker', 'foretrukket'], 'foretrakk', 'A2-preferanse')
L.fix('Jeg foretrekker kaffe enn te.', 'Jeg foretrekker kaffe framfor te.', 'word', 'foretrekke … framfor.', 'A2-preferanse')
L.fix('Jeg liker mest pizza.', 'Jeg liker pizza best.', 'word', 'liker … best.', 'A2-preferanse')
L.vconj('foretrekke – Präteritum', 'unregelmäßig', ['foretrakk'], 'A2-preferanse')
L.tno('Ich mag Fisch lieber als Fleisch.', ['Jeg liker fisk bedre enn kjøtt.'], 'A2-preferanse')
L.tno('Sollen wir lieber den Bus nehmen?', ['Skal vi heller ta bussen?'], 'A2-preferanse')
L.tno('Der Vorteil ist, dass es billig ist.', ['Fordelen er at det er billig.'], 'A2-preferanse')
L.tde('Det beste med å bo på landet er roen.', ['Das Beste am Leben auf dem Land ist die Ruhe.', 'Das Beste daran, auf dem Land zu wohnen, ist die Ruhe.'], 'A2-preferanse')
L.word_in('Nachteil', 'ulempe', None, 'A2-preferanse')
L.word_in('Vorteil', 'fordel', None, 'A2-preferanse')
L.word_in('bevorzugen', 'foretrekke', None, 'A2-preferanse')
L.listen('Warum mag Ali die Stadt?', 'Det er mer liv, og jeg trenger ikke bil.', ['Mehr los und kein Auto nötig', 'Günstige Wohnungen', 'Viel Ruhe'], 'Mehr los und kein Auto nötig')
L.listen('Was mag Nora am Land?', 'Roen og naturen.', ['Die Ruhe und die Natur', 'Die Cafés', 'Die Nachbarn'], 'Die Ruhe und die Natur')
L.dict('Jeg vil heller gå tur enn å sitte inne.', 'Ich gehe lieber spazieren, als drinnen zu sitzen.')
L.dict('Fordelen med byen er at alt er i nærheten.', 'Der Vorteil der Stadt ist, dass alles in der Nähe ist.')
L.essay('Stadt oder Land? Schreibe, wo du lieber wohnst. Nenne mindestens zwei Vorteile und einen Nachteil und begründe deine Meinung.',
        ['jeg foretrekker', 'fordelen med … er at', 'ulempen er at', 'jeg liker … bedre enn', 'derfor'],
        'Jeg foretrekker å bo i byen. Fordelen med byen er at alt er i nærheten: butikker, jobben og venner. En annen fordel er at jeg ikke trenger bil, fordi bussen går hvert tiende minutt. Ulempen er at leilighetene er dyre og at det er mye bråk om natta. Likevel liker jeg byen bedre enn landet, fordi jeg liker å gå på kafé og konserter. Derfor vil jeg bli boende i byen.',
        ['Vorteile und Nachteil.', 'Vergleichsformen korrekt.', 'Begründung mit fordi/derfor.'], minWords=60)
L.speak('Jeg foretrekker byen, men jeg liker naturen bedre enn kafeer.', 'Ich bevorzuge die Stadt, aber ich mag die Natur lieber als Cafés.')
L.save()
