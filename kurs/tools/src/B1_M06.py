import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 bli-Passiv ----------------
L = Lesson('B1-M06-L01', 'Huset ble bygd i 1890: bli-passiv',
           ['Das Passiv mit «bli» in Präsens und Präteritum bilden', 'Den Handelnden mit «av» angeben', 'Aktiv- in Passivsätze umformen'], 'B1-M05-L03')
L.rule('B1-bli-passiv', 'Passiv mit bli + Perfektpartizip',
       ['Form: bli (blir / ble / har blitt) + Perfektpartizip: Huset blir malt. Huset ble malt. Huset har blitt malt.',
        'Wer etwas tut, steht mit «av»: Boka ble skrevet av Jo Nesbø. Oft lässt man den Handelnden weg.',
        'Aktiv → Passiv: Objekt wird Subjekt. Aktiv: Politiet stoppet bilen. → Passiv: Bilen ble stoppet (av politiet).',
        'Deutsch «werden» = bli: Das Haus wurde 1890 gebaut = Huset ble bygd i 1890.',
        'Partizip bei «bli» im Plural: In der Regel unverändert (Husene ble solgt). Bei starken Verben ist auch -e möglich (Brevene ble skrevne), das ist aber selten.'],
       formula='Subjekt + bli (blir/ble/har blitt) + Partizip (+ av …)',
       table=(['Zeit', 'Passiv'], [['Präsens', 'Bilen blir reparert.'], ['Präteritum', 'Bilen ble reparert.'], ['Perfekt', 'Bilen har blitt reparert.'], ['Plusquamperfekt', 'Bilen hadde blitt reparert.'], ['Futur', 'Bilen skal bli reparert.']]),
       ex=[('Kirken ble bygd på 1200-tallet.', 'Die Kirche wurde im 13. Jahrhundert gebaut.'), ('Pakken blir levert i morgen.', 'Das Paket wird morgen geliefert.'), ('Romanen ble oversatt til femti språk.', 'Der Roman wurde in fünfzig Sprachen übersetzt.')],
       mistakes=[('Huset ble bygget av 1890.', 'Huset ble bygget i 1890.', '«av» nur für den Handelnden.'), ('Bilen blir reparere.', 'Bilen blir reparert.', 'bli + Partizip.'), ('Boka ble skrevet fra Ibsen.', 'Boka ble skrevet av Ibsen.', 'Handelnder: av.')])
L.verb('bygge', 'bauen', 'bygger', 'bygde', 'har bygd', 'Huset ble bygd i 1890.', 'Das Haus wurde 1890 gebaut.')
L.verb('oversette', 'übersetzen', 'oversetter', 'oversatte', 'har oversatt', 'Boka er oversatt til norsk.', 'Das Buch ist ins Norwegische übersetzt.')
L.verb('levere', 'liefern, abgeben', 'leverer', 'leverte', 'har levert', 'Pakken ble levert i går.', 'Das Paket wurde gestern geliefert.')
L.verb('reparere', 'reparieren', 'reparerer', 'reparerte', 'har reparert', 'Taket må repareres.', 'Das Dach muss repariert werden.')
L.verb('oppfinne', 'erfinden', 'oppfinner', 'oppfant', 'har oppfunnet', 'Ostehøvelen ble oppfunnet i Norge.', 'Der Käsehobel wurde in Norwegen erfunden.')
L.verb('grunnlegge', 'gründen', 'grunnlegger', 'grunnla', 'har grunnlagt', 'Byen ble grunnlagt i 1070.', 'Die Stadt wurde 1070 gegründet.')
L.verb('velge', 'wählen', 'velger', 'valgte', 'har valgt', 'Hun ble valgt til leder.', 'Sie wurde zur Vorsitzenden gewählt.')
L.noun('ostehøvel', 'm', 'Käsehobel', 'ostehøvelen', 'ostehøvler', 'ostehøvlene', 'Ostehøvelen er en norsk oppfinnelse.', 'Der Käsehobel ist eine norwegische Erfindung.')
L.noun('oppfinnelse', 'm', 'Erfindung', 'oppfinnelsen', 'oppfinnelser', 'oppfinnelsene', 'Binders er også en norsk oppfinnelse.', 'Die Büroklammer ist auch eine norwegische Erfindung.')
L.noun('århundre', 'n', 'Jahrhundert', 'århundret', 'århundrer', 'århundrene', 'i det 19. århundre', 'im 19. Jahrhundert')
L.examples([('Ostehøvelen ble oppfunnet av Thor Bjørklund i 1925.', 'Der Käsehobel wurde 1925 von Thor Bjørklund erfunden.'), ('Oslo ble grunnlagt rundt år 1000.', 'Oslo wurde um das Jahr 1000 gegründet.'),
            ('Vinneren blir annonsert i kveld.', 'Der Gewinner wird heute Abend bekanntgegeben.'), ('Møtet ble avlyst på grunn av sykdom.', 'Die Besprechung wurde wegen Krankheit abgesagt.'), ('Alle søknadene blir lest nøye.', 'Alle Bewerbungen werden sorgfältig gelesen.')])
L.reading('Norske oppfinnelser', [('Mange tror at binders ble oppfunnet i Norge. Det stemmer bare delvis.', 'Viele glauben, dass die Büroklammer in Norwegen erfunden wurde. Das stimmt nur teilweise.'),
                                  ('Johan Vaaler fikk patent på en binders i 1901, men lignende modeller ble laget i USA og England samtidig.', 'Johan Vaaler bekam 1901 ein Patent auf eine Büroklammer, aber ähnliche Modelle wurden gleichzeitig in den USA und England hergestellt.'),
                                  ('Ostehøvelen derimot er helt norsk. Den ble oppfunnet av snekkeren Thor Bjørklund på Lillehammer.', 'Der Käsehobel dagegen ist ganz norwegisch. Er wurde vom Tischler Thor Bjørklund in Lillehammer erfunden.'),
                                  ('Også aerosolboksen ble utviklet av en nordmann, Erik Rotheim, i 1926.', 'Auch die Spraydose wurde von einem Norweger, Erik Rotheim, 1926 entwickelt.'),
                                  ('I dag blir slike oppfinnelser brukt over hele verden.', 'Heute werden solche Erfindungen auf der ganzen Welt benutzt.')],
          [('Wer erfand den Käsehobel?', ['Thor Bjørklund', 'Johan Vaaler', 'Erik Rotheim'], 'Thor Bjørklund'),
           ('Warum ist die Büroklammer nur «teilweise» norwegisch?', ['Ähnliche Modelle gab es gleichzeitig in anderen Ländern.', 'Sie wurde in Schweden erfunden.', 'Vaaler bekam kein Patent.'], 'Ähnliche Modelle gab es gleichzeitig in anderen Ländern.'),
           ('Was wurde 1926 entwickelt?', ['Die Spraydose', 'Der Käsehobel', 'Die Büroklammer'], 'Die Spraydose')])
L.cw('Huset ___ bygd i 1890.', 'Das Haus wurde 1890 gebaut.', ['ble', 'blir', 'var blitt'], 'ble', 'B1-bli-passiv')
L.cw('Pakken blir ___ i morgen.', 'Das Paket wird morgen geliefert.', ['levert', 'levere', 'leverte'], 'levert', 'B1-bli-passiv')
L.cw('Boka ble skrevet ___ Knut Hamsun.', 'Das Buch wurde von Knut Hamsun geschrieben.', ['av', 'fra', 'med'], 'av', 'B1-bli-passiv')
L.cw('Byen ble ___ i 1070.', 'Die Stadt wurde 1070 gegründet.', ['grunnlagt', 'grunnla', 'grunnlegge'], 'grunnlagt', 'B1-bli-passiv')
L.cw('Bilen har ___ reparert.', 'Das Auto ist repariert worden.', ['blitt', 'bli', 'ble'], 'blitt', 'B1-bli-passiv')
L.cw('Hun ble ___ til leder.', 'Sie wurde zur Vorsitzenden gewählt.', ['valgt', 'valgte', 'velge'], 'valgt', 'B1-bli-passiv')
L.fix('Boka ble skrevet fra Ibsen.', 'Boka ble skrevet av Ibsen.', 'preposition', 'Handelnder im Passiv: av.', 'B1-bli-passiv')
L.fix('Taket blir reparere neste uke.', 'Taket blir reparert neste uke.', 'form', 'bli + Partizip.', 'B1-bli-passiv')
L.mq('Politiet stoppet bilen.', ['Bilen ble stoppet av politiet.', 'Bilen ble stoppet.'], 'Forme ins Passiv um.', 'Passiv', 'B1-bli-passiv')
L.mq('Ibsen skrev «Et dukkehjem».', ['«Et dukkehjem» ble skrevet av Ibsen.', 'Et dukkehjem ble skrevet av Ibsen.'], 'Forme ins Passiv um.', 'Passiv', 'B1-bli-passiv')
L.mq('Naboen maler huset.', ['Huset blir malt av naboen.', 'Huset blir malt.'], 'Forme ins Passiv um (Präsens).', 'Passiv', 'B1-bli-passiv')
L.build('Die Kirche wurde im 13. Jahrhundert gebaut.', 'Kirken ble bygd på 1200-tallet .', ['blir', 'av'], 'B1-bli-passiv')
L.tno('Das Paket wurde gestern geliefert.', ['Pakken ble levert i går.'], 'B1-bli-passiv')
L.tno('Die Besprechung wurde abgesagt.', ['Møtet ble avlyst.'], 'B1-bli-passiv')
L.tno('Der Roman wurde ins Deutsche übersetzt.', ['Romanen ble oversatt til tysk.'], 'B1-bli-passiv')
L.tde('Alle søknadene blir lest nøye.', ['Alle Bewerbungen werden sorgfältig gelesen.'], 'B1-bli-passiv')
L.vconj('oppfinne – Perfektpartizip', 'unregelmäßig', ['oppfunnet'], 'B1-bli-passiv')
L.word_in('Erfindung', 'oppfinnelse', None, 'B1-bli-passiv')
L.word_in('gründen', 'grunnlegge', None, 'B1-bli-passiv')
L.word_in('übersetzen', 'oversette', None, 'B1-bli-passiv')
L.listen('Wann bekam Vaaler sein Patent?', 'Johan Vaaler fikk patent på en binders i 1901.', ['1901', '1925', '1926'], '1901')
L.listen('Was passiert heute mit den Erfindungen?', 'I dag blir slike oppfinnelser brukt over hele verden.', ['Sie werden weltweit benutzt.', 'Sie sind vergessen.', 'Sie stehen im Museum.'], 'Sie werden weltweit benutzt.')
L.dict('Ostehøvelen ble oppfunnet av Thor Bjørklund.', 'Der Käsehobel wurde von Thor Bjørklund erfunden.')
L.dict('Vinneren blir annonsert i kveld.', 'Der Gewinner wird heute Abend bekanntgegeben.')
L.open('Beschreibe ein Gebäude, eine Stadt oder eine Erfindung aus deinem Heimatland im Passiv (5–6 Sätze): Wann wurde es gebaut/erfunden/gegründet, von wem, wofür wird es heute benutzt?',
       ['ble bygd', 'ble grunnlagt', 'ble oppfunnet av', 'blir brukt', 'har blitt'],
       'Kölner Dom er en stor katedral i Tyskland. Byggingen ble startet i 1248, men kirken ble ikke ferdig før i 1880. Den ble nesten ødelagt under andre verdenskrig, men den ble reparert. I dag blir kirken besøkt av seks millioner turister hvert år. Den har blitt et symbol for byen.',
       ['bli-Passiv in verschiedenen Zeiten.', 'av für den Handelnden.'])
L.speak('Ostehøvelen ble oppfunnet i Norge i 1925.', 'Der Käsehobel wurde 1925 in Norwegen erfunden.')
L.save()

# ---------------- L02 Passiv mit Modalverben ----------------
L = Lesson('B1-M06-L02', 'Det må bli gjort: Passiv mit Modalverben',
           ['Passiv mit Modalverben (må, kan, skal, bør) bilden', 'Passiv im Perfekt und Plusquamperfekt verwenden', 'Aufgaben und Regeln unpersönlich formulieren'], 'B1-M06-L01')
L.rule('B1-passiv-modal', 'Passiv mit Modalverben und in allen Zeiten',
       ['Modalverb + bli + Partizip: Dette må bli gjort i dag. Søknaden skal bli behandlet raskt. Det kan bli vanskelig å … (Achtung: hier «bli» = werden, kein Passiv).',
        'Häufig auch mit s-Passiv (nächstes Modul): Dette må gjøres i dag. Beide Formen sind korrekt.',
        'Perfekt: har blitt + Partizip: Saken har blitt diskutert lenge.',
        'Plusquamperfekt: hadde blitt + Partizip: Da vi kom, hadde maten allerede blitt servert.',
        'Ergebnis/Zustand mit «være»: Døra er låst. (Zustand) – Døra ble låst. (Vorgang)'],
       table=(['Vorgang (bli)', 'Zustand (være)'], [['Butikken ble stengt klokka seks.', 'Butikken er stengt.'], ['Billettene ble solgt på en time.', 'Billettene er utsolgt.'], ['Rommet blir malt.', 'Rommet er malt.']]),
       ex=[('Oppgaven må bli levert innen fredag.', 'Die Aufgabe muss bis Freitag abgegeben werden.'), ('Saken har blitt diskutert i flere år.', 'Die Sache wird seit mehreren Jahren diskutiert.'), ('Døra er låst – den ble låst klokka ti.', 'Die Tür ist abgeschlossen – sie wurde um zehn abgeschlossen.')],
       mistakes=[('Det må blir gjort.', 'Det må bli gjort.', 'Nach Modalverb Infinitiv «bli».'), ('Saken har blitt diskuterer.', 'Saken har blitt diskutert.', 'Partizip.'), ('Butikken blir stengt nå. (Zustand gemeint)', 'Butikken er stengt nå.', 'Zustand: være.')])
L.verb('behandle', 'behandeln, bearbeiten', 'behandler', 'behandlet', 'har behandlet', 'Søknaden din blir behandlet.', 'Dein Antrag wird bearbeitet.')
L.verb('diskutere', 'diskutieren', 'diskuterer', 'diskuterte', 'har diskutert', 'Saken ble diskutert på møtet.', 'Die Sache wurde in der Besprechung diskutiert.')
L.verb('godkjenne', 'genehmigen, anerkennen', 'godkjenner', 'godkjente', 'har godkjent', 'Utdanningen min ble godkjent.', 'Meine Ausbildung wurde anerkannt.')
L.verb('servere', 'servieren', 'serverer', 'serverte', 'har servert', 'Middagen blir servert klokka sju.', 'Das Abendessen wird um sieben serviert.')
L.verb('stenge', 'schließen', 'stenger', 'stengte', 'har stengt', 'Veien ble stengt på grunn av ras.', 'Die Straße wurde wegen eines Erdrutschs gesperrt.')
L.adj('utsolgt', 'ausverkauft', 'utsolgt', 'utsolgte', 'Konserten er utsolgt.', 'Das Konzert ist ausverkauft.')
L.noun('sak', 'm', 'Sache, Angelegenheit, Fall', 'saken', 'saker', 'sakene', 'Saken er ikke avgjort ennå.', 'Die Sache ist noch nicht entschieden.')
L.noun('søknad', 'm', 'Antrag, Bewerbung', 'søknaden', 'søknader', 'søknadene', 'Søknaden må sendes elektronisk.', 'Der Antrag muss elektronisch geschickt werden.')
L.noun('saksbehandlingstid', 'm', 'Bearbeitungszeit', 'saksbehandlingstiden', 'saksbehandlingstider', 'saksbehandlingstidene', 'Saksbehandlingstiden er tre måneder.', 'Die Bearbeitungszeit beträgt drei Monate.')
L.examples([('Søknaden din har blitt mottatt og vil bli behandlet innen fire uker.', 'Dein Antrag ist eingegangen und wird innerhalb von vier Wochen bearbeitet.'), ('Veien ble stengt etter ulykken.', 'Die Straße wurde nach dem Unfall gesperrt.'),
            ('Huset bør bli malt før vinteren.', 'Das Haus sollte vor dem Winter gestrichen werden.'), ('Da vi kom, hadde alle billettene blitt solgt.', 'Als wir kamen, waren alle Tickets verkauft worden.'), ('Er utdanningen din godkjent i Norge?', 'Ist deine Ausbildung in Norwegen anerkannt?')])
L.reading('Svar fra UDI', [('Vi bekrefter at søknaden din om familiegjenforening har blitt mottatt.', 'Wir bestätigen, dass dein Antrag auf Familienzusammenführung eingegangen ist.'),
                           ('Søknaden vil bli behandlet i den rekkefølgen den kom inn.', 'Der Antrag wird in der Reihenfolge seines Eingangs bearbeitet.'),
                           ('Saksbehandlingstiden er for tiden omtrent ti måneder.', 'Die Bearbeitungszeit beträgt derzeit etwa zehn Monate.'),
                           ('Dersom det mangler dokumenter, vil du bli kontaktet per e-post.', 'Falls Dokumente fehlen, wirst du per E-Mail kontaktiert.'),
                           ('Alle dokumenter må bli lastet opp i PDF-format.', 'Alle Dokumente müssen im PDF-Format hochgeladen werden.')],
          [('Was bestätigt UDI?', ['Dass der Antrag eingegangen ist', 'Dass der Antrag genehmigt ist', 'Dass Dokumente fehlen'], 'Dass der Antrag eingegangen ist'),
           ('Wie lange dauert die Bearbeitung ungefähr?', ['Zehn Monate', 'Vier Wochen', 'Ein Jahr'], 'Zehn Monate'),
           ('Was passiert, wenn Dokumente fehlen?', ['Man wird per E-Mail kontaktiert.', 'Der Antrag wird abgelehnt.', 'Man muss anrufen.'], 'Man wird per E-Mail kontaktiert.')])
L.cw('Oppgaven må ___ levert innen fredag.', 'Die Aufgabe muss bis Freitag abgegeben werden.', ['bli', 'blir', 'blitt'], 'bli', 'B1-passiv-modal')
L.cw('Saken har ___ diskutert lenge.', 'Die Sache wird schon lange diskutiert.', ['blitt', 'bli', 'blir'], 'blitt', 'B1-passiv-modal')
L.cw('Da vi kom, ___ maten blitt servert.', 'Als wir kamen, war das Essen serviert worden.', ['hadde', 'har', 'var'], 'hadde', 'B1-passiv-modal')
L.cw('Konserten er ___.', 'Das Konzert ist ausverkauft.', ['utsolgt', 'blitt solgt', 'solgte'], 'utsolgt', 'B1-passiv-modal')
L.cw('Butikken ___ stengt nå.', 'Das Geschäft ist jetzt geschlossen.', ['er', 'blir', 'ble'], 'er', 'B1-passiv-modal')
L.cw('Søknaden din vil bli ___ innen fire uker.', 'Dein Antrag wird innerhalb von vier Wochen bearbeitet.', ['behandlet', 'behandle', 'behandler'], 'behandlet', 'B1-passiv-modal')
L.fix('Rommet må blir ryddet.', 'Rommet må bli ryddet.', 'form', 'Nach Modalverb: bli.', 'B1-passiv-modal')
L.fix('Utdanningen min har blitt godkjenne.', 'Utdanningen min har blitt godkjent.', 'form', 'Partizip: godkjent.', 'B1-passiv-modal')
L.pick('Welcher Satz beschreibt einen Zustand?', ['Døra er låst.', 'Døra ble låst.', 'Døra blir låst.'], 'Døra er låst.', prompt='Zustand oder Vorgang?', rule='B1-passiv-modal')
L.mq('Noen må vaske bilen.', ['Bilen må bli vasket.', 'Bilen må vaskes.'], 'Forme ins Passiv um.', 'Passiv mit Modalverb', 'B1-passiv-modal')
L.mq('Vi bør male huset.', ['Huset bør bli malt.', 'Huset bør males.'], 'Forme ins Passiv um.', 'Passiv mit Modalverb', 'B1-passiv-modal')
L.tno('Die Straße wurde gesperrt.', ['Veien ble stengt.'], 'B1-passiv-modal')
L.tno('Meine Ausbildung wurde anerkannt.', ['Utdanningen min ble godkjent.', 'Utdanningen min har blitt godkjent.'], 'B1-passiv-modal')
L.tno('Das muss heute gemacht werden.', ['Dette må bli gjort i dag.', 'Det må bli gjort i dag.', 'Dette må gjøres i dag.', 'Det må gjøres i dag.'], 'B1-passiv-modal')
L.tde('Da vi kom, hadde alle billettene blitt solgt.', ['Als wir kamen, waren alle Tickets verkauft worden.', 'Als wir ankamen, waren alle Karten schon verkauft.'], 'B1-passiv-modal')
L.word_in('Antrag', 'søknad', None, 'B1-passiv-modal')
L.word_in('ausverkauft', 'utsolgt', None, 'B1-passiv-modal')
L.word_in('genehmigen, anerkennen', 'godkjenne', None, 'B1-passiv-modal')
L.listen('Wie lange dauert die Bearbeitung?', 'Saksbehandlingstiden er for tiden omtrent ti måneder.', ['Etwa zehn Monate', 'Etwa zwei Monate', 'Genau ein Jahr'], 'Etwa zehn Monate')
L.listen('In welchem Format müssen Dokumente sein?', 'Alle dokumenter må bli lastet opp i PDF-format.', ['PDF', 'Word', 'Papier'], 'PDF')
L.dict('Søknaden din vil bli behandlet innen fire uker.', 'Dein Antrag wird innerhalb von vier Wochen bearbeitet.')
L.dict('Huset bør bli malt før vinteren.', 'Das Haus sollte vor dem Winter gestrichen werden.')
L.open('Du organisierst ein Fest. Schreibe eine Aufgabenliste im Passiv (6 Punkte): Was muss / soll / kann noch gemacht werden, was ist schon erledigt?',
       ['må bli', 'skal bli', 'har blitt', 'er allerede', 'kan bli'],
       'Invitasjonene har allerede blitt sendt. Lokalet er booket. Maten må bli bestilt innen tirsdag. Kaken skal bli bakt av tante Ruth. Bordene kan bli dekket på lørdag formiddag. Musikken bør bli testet før gjestene kommer.',
       ['Passiv mit Modalverben.', 'Zustand vs. Vorgang.'])
L.speak('Søknaden din har blitt mottatt og vil bli behandlet snart.', 'Dein Antrag ist eingegangen und wird bald bearbeitet.')
L.save()

# ---------------- L03 Prozesse ----------------
L = Lesson('B1-M06-L03', 'Slik blir brunost laget: Prozesse beschreiben',
           ['Herstellungsprozesse im Passiv beschreiben', 'Entscheiden, wann Aktiv und wann Passiv besser klingt', 'Reihenfolgewörter in Sachtexten einsetzen'], 'B1-M06-L02')
L.rule('B1-passiv-prosess', 'Passiv in Sachtexten',
       ['In Beschreibungen von Prozessen ist das Passiv typisch, weil die Handlung wichtiger ist als der Handelnde: Melken blir kokt i mange timer.',
        'Reihenfolge: først, deretter, så, etter det, når … er ferdig, til slutt.',
        'Aktiv ist oft natürlicher, wenn eine Person wichtig ist: Bonden koker myse. – Mit «man» auch unpersönlich: Man koker mysen.',
        'Gute Texte mischen Aktiv, Passiv und «man». Zu viele Passivsätze hintereinander wirken schwer.'],
       ex=[('Først blir melken varmet opp.', 'Zuerst wird die Milch erhitzt.'), ('Deretter blir osten presset.', 'Danach wird der Käse gepresst.'), ('Til slutt blir den pakket og sendt til butikkene.', 'Zum Schluss wird er verpackt und an die Geschäfte geschickt.')],
       mistakes=[('Først melken blir varmet.', 'Først blir melken varmet.', 'V2: Verb an zweiter Stelle.'), ('Etter det blir den pakke.', 'Etter det blir den pakket.', 'Partizip.')])
L.mass('brunost', 'm', 'Braunkäse', 'Brunost er søt og brun.', 'Braunkäse ist süß und braun.')
L.mass('myse', 'm', 'Molke', 'Brunost lages av myse.', 'Braunkäse wird aus Molke hergestellt.')
L.mass('fløte', 'm', 'Sahne', 'Man tilsetter fløte.', 'Man fügt Sahne hinzu.')
L.verb('koke', 'kochen', 'koker', 'kokte', 'har kokt', 'Mysen blir kokt i mange timer.', 'Die Molke wird viele Stunden gekocht.')
L.verb('røre', 'rühren', 'rører', 'rørte', 'har rørt', 'Massen må røres hele tiden.', 'Die Masse muss ständig gerührt werden.')
L.verb('tilsette', 'hinzufügen', 'tilsetter', 'tilsatte', 'har tilsatt', 'Det blir tilsatt fløte og melk.', 'Es werden Sahne und Milch hinzugefügt.')
L.verb('helle', 'gießen', 'heller', 'helte', 'har helt', 'Massen blir helt i former.', 'Die Masse wird in Formen gegossen.')
L.verb('avkjøle', 'abkühlen', 'avkjøler', 'avkjølte', 'har avkjølt', 'Osten blir avkjølt over natta.', 'Der Käse wird über Nacht abgekühlt.')
L.verb('pakke', 'verpacken', 'pakker', 'pakket', 'har pakket', 'Til slutt blir osten pakket.', 'Zum Schluss wird der Käse verpackt.')
L.verb('produsere', 'produzieren', 'produserer', 'produserte', 'har produsert', 'Det blir produsert 12 000 tonn brunost i året.', 'Es werden jährlich 12 000 Tonnen Braunkäse produziert.')
L.noun('form', 'm', 'Form', 'formen', 'former', 'formene', 'Hell røren i formen.', 'Gieß den Teig in die Form.')
L.examples([('Brunost blir laget av myse, melk og fløte.', 'Braunkäse wird aus Molke, Milch und Sahne hergestellt.'), ('Mysen blir kokt til vannet har fordampet.', 'Die Molke wird gekocht, bis das Wasser verdampft ist.'),
            ('Massen må røres hele tiden, ellers svir den seg.', 'Die Masse muss ständig gerührt werden, sonst brennt sie an.'), ('Etter det blir osten helt i former og avkjølt.', 'Danach wird der Käse in Formen gegossen und abgekühlt.'), ('Hvert år blir det produsert tusenvis av tonn.', 'Jedes Jahr werden Tausende Tonnen produziert.')])
L.reading('Slik lages brunost', [('Brunost er ikke egentlig en ost, men et melkeprodukt laget av myse.', 'Braunkäse ist eigentlich kein Käse, sondern ein Milchprodukt aus Molke.'),
                                 ('Mysen er det som blir igjen når man lager vanlig ost.', 'Molke ist das, was übrig bleibt, wenn man normalen Käse herstellt.'),
                                 ('Først blir mysen kokt i flere timer. Etter hvert blir den tykk og brun, fordi sukkeret karamelliserer.', 'Zuerst wird die Molke mehrere Stunden gekocht. Nach und nach wird sie dick und braun, weil der Zucker karamellisiert.'),
                                 ('Så blir det tilsatt fløte eller geitmelk, og massen blir rørt hele tiden.', 'Dann werden Sahne oder Ziegenmilch hinzugefügt, und die Masse wird ständig gerührt.'),
                                 ('Når massen er ferdig, blir den helt i former og avkjølt. Til slutt blir osten pakket og sendt ut.', 'Wenn die Masse fertig ist, wird sie in Formen gegossen und abgekühlt. Zum Schluss wird der Käse verpackt und verschickt.')],
          [('Woraus wird Braunkäse hauptsächlich gemacht?', ['Aus Molke', 'Aus Butter', 'Aus Joghurt'], 'Aus Molke'),
           ('Warum wird er braun?', ['Der Zucker karamellisiert.', 'Man fügt Kakao hinzu.', 'Er wird geräuchert.'], 'Der Zucker karamellisiert.'),
           ('Was passiert direkt nach dem Gießen in Formen?', ['Er wird abgekühlt.', 'Er wird gekocht.', 'Er wird gesalzen.'], 'Er wird abgekühlt.')])
L.cw('Først ___ melken varmet opp.', 'Zuerst wird die Milch erhitzt.', ['blir', 'melken blir', 'ble blitt'], 'blir', 'B1-passiv-prosess')
L.cw('Brunost blir laget ___ myse.', 'Braunkäse wird aus Molke gemacht.', ['av', 'fra', 'med'], 'av', 'B1-passiv-prosess')
L.cw('Massen må ___ hele tiden.', 'Die Masse muss ständig gerührt werden.', ['røres', 'røre', 'rører'], 'røres', 'B1-passiv-prosess')
L.cw('Det blir ___ fløte.', 'Es wird Sahne hinzugefügt.', ['tilsatt', 'tilsette', 'tilsatte'], 'tilsatt', 'B1-passiv-prosess')
L.cw('Til ___ blir osten pakket.', 'Zum Schluss wird der Käse verpackt.', ['slutt', 'sist', 'siste'], 'slutt', 'B1-passiv-prosess')
L.fix('Deretter osten blir presset.', 'Deretter blir osten presset.', 'order', 'V2 nach «Deretter».', 'B1-passiv-prosess')
L.fix('Brunost blir laget fra myse.', 'Brunost blir laget av myse.', 'preposition', 'Material: av.', 'B1-passiv-prosess')
L.build('Danach wird die Masse in Formen gegossen.', 'Etter det blir massen helt i former .', ['massen blir', 'av'], 'B1-passiv-prosess')
L.mq('Man pakker osten og sender den til butikkene.', ['Osten blir pakket og sendt til butikkene.'], 'Forme ins bli-Passiv um.', 'Passiv', 'B1-passiv-prosess')
L.tno('Zuerst wird die Molke gekocht.', ['Først blir mysen kokt.'], 'B1-passiv-prosess')
L.tno('Jedes Jahr werden Tausende Tonnen produziert.', ['Hvert år blir det produsert tusenvis av tonn.', 'Hvert år blir tusenvis av tonn produsert.'], 'B1-passiv-prosess')
L.tno('Der Käse wird über Nacht abgekühlt.', ['Osten blir avkjølt over natta.', 'Osten blir avkjølt over natten.'], 'B1-passiv-prosess')
L.tde('Massen må røres hele tiden, ellers svir den seg.', ['Die Masse muss ständig gerührt werden, sonst brennt sie an.'], 'B1-passiv-prosess')
L.word_in('Molke', 'myse', None, 'B1-passiv-prosess')
L.word_in('Sahne', 'fløte', None, 'B1-passiv-prosess')
L.word_in('hinzufügen', 'tilsette', None, 'B1-passiv-prosess')
L.listen('Was ist Molke?', 'Mysen er det som blir igjen når man lager vanlig ost.', ['Was bei der Käseherstellung übrig bleibt', 'Eine Art Sahne', 'Ziegenmilch'], 'Was bei der Käseherstellung übrig bleibt')
L.listen('Was wird zur Molke hinzugefügt?', 'Så blir det tilsatt fløte eller geitmelk.', ['Sahne oder Ziegenmilch', 'Zucker', 'Salz'], 'Sahne oder Ziegenmilch')
L.dict('Brunost blir laget av myse, melk og fløte.', 'Braunkäse wird aus Molke, Milch und Sahne hergestellt.')
L.dict('Til slutt blir osten pakket og sendt ut.', 'Zum Schluss wird der Käse verpackt und verschickt.')
L.essay('Beschreibe, wie ein typisches Produkt oder Gericht aus deinem Land hergestellt wird (z. B. Brot, Bier, Brezel, Schokolade). 80–100 Wörter, mit Reihenfolgewörtern; mische Passiv, Aktiv und «man».',
        ['først blir', 'deretter', 'man', 'når … er ferdig', 'til slutt'],
        'Brezel er et typisk bakverk fra Sør-Tyskland. Først blir mel, vann, gjær og salt blandet til en deig. Deigen må hvile i omtrent en time. Deretter blir den rullet ut til lange pølser, og man former dem til den typiske brezel-formen. Så blir brezlene dyppet kort i lut. Det gir den brune fargen. Etter det strør man grovt salt på toppen. Når ovnen er varm, blir de stekt i femten minutter. Til slutt blir de spist – helst varme, med smør!',
        ['Klare Reihenfolge.', 'Mischung aus Passiv, Aktiv und «man».', 'V2 nach Reihenfolgewörtern.'], minWords=80)
L.speak('Først blir mysen kokt, og så blir det tilsatt fløte.', 'Zuerst wird die Molke gekocht, und dann wird Sahne hinzugefügt.')
L.save()
