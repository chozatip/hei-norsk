import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from author import Lesson

# ---------------- L01 Nominalisierungssuffixe ----------------
L = Lesson('B2-M07-L01', 'Fra å bestemme til en beslutning',
           ['Substantive aus Verben mit -ing, -else, -sjon, -nad und Nullableitung bilden', 'Das Genus abgeleiteter Substantive vorhersagen', 'Wortfamilien systematisch erweitern'], 'B2-M06-L03')
L.rule('B2-nominalisering-form', 'Substantive aus Verben',
       ['-ing (meist maskulin/feminin): betale → betaling, lese → lesing, utvikle → utvikling, endre → endring.',
        '-else (maskulin): bekrefte → bekreftelse, oppleve → opplevelse, forklare → forklaring (!), tillate → tillatelse.',
        '-sjon (maskulin), meist bei Lehnwörtern auf -ere: organisere → organisasjon, informere → informasjon, diskutere → diskusjon.',
        '-nad (maskulin): søke → søknad, merke → merknad. Selten: -skap: kjenne → kunnskap, vite → vitenskap.',
        'Nullableitung (Stamm = Substantiv, oft Neutrum): kjøpe → et kjøp, besøke → et besøk, bytte → et bytte, løfte → et løfte, svare → et svar.',
        'Es gibt keine sichere Regel, welches Suffix ein Verb nimmt. Lerne Verb und Substantiv immer zusammen.'],
       table=(['Suffix', 'Verb → Substantiv', 'Genus'], [['-ing', 'endre → endring', 'm/f'], ['-else', 'oppleve → opplevelse', 'm'], ['-sjon', 'diskutere → diskusjon', 'm'], ['-nad', 'søke → søknad', 'm'], ['Ø', 'kjøpe → kjøp', 'n'], ['-skap', 'kjenne → kunnskap', 'm']]),
       ex=[('Endringen trer i kraft 1. januar.', 'Die Änderung tritt am 1. Januar in Kraft.'),
           ('Det var en fantastisk opplevelse.', 'Es war ein fantastisches Erlebnis.'),
           ('Du får en bekreftelse på e-post.', 'Du bekommst eine Bestätigung per E-Mail.')],
       mistakes=[('en bekreftning', 'en bekreftelse', 'bekrefte → bekreftelse.'), ('en kjøping', 'et kjøp', 'kjøpe → et kjøp.')])
L.noun('endring', 'm', 'Änderung', 'endringen', 'endringer', 'endringene', 'Det har skjedd store endringer.', 'Es hat große Änderungen gegeben.')
L.noun('opplevelse', 'm', 'Erlebnis', 'opplevelsen', 'opplevelser', 'opplevelsene', 'Turen var en opplevelse.', 'Die Tour war ein Erlebnis.')
L.noun('bekreftelse', 'm', 'Bestätigung', 'bekreftelsen', 'bekreftelser', 'bekreftelsene', 'Vi venter på bekreftelse.', 'Wir warten auf die Bestätigung.')
L.noun('utvikling', 'm', 'Entwicklung', 'utviklingen', 'utviklinger', 'utviklingene', 'Utviklingen går raskt.', 'Die Entwicklung geht schnell.')
L.noun('merknad', 'm', 'Anmerkung', 'merknaden', 'merknader', 'merknadene', 'Har du noen merknader?', 'Hast du Anmerkungen?')
L.noun('løfte', 'n', 'Versprechen', 'løftet', 'løfter', 'løftene', 'Han holdt løftet sitt.', 'Er hielt sein Versprechen.')
L.noun('kjøp', 'n', 'Kauf', 'kjøpet', 'kjøp', 'kjøpene', 'Det var et godt kjøp.', 'Das war ein guter Kauf.')
L.verb('bekrefte', 'bestätigen', 'bekrefter', 'bekreftet', 'har bekreftet', 'Kan du bekrefte bestillingen?', 'Kannst du die Bestellung bestätigen?')
L.verb('utvikle', 'entwickeln', 'utvikler', 'utviklet', 'har utviklet', 'De utvikler en ny app.', 'Sie entwickeln eine neue App.')
L.verb('oppleve', 'erleben', 'opplever', 'opplevde', 'har opplevd', 'Vi opplevde mye på reisen.', 'Wir haben auf der Reise viel erlebt.')
L.phrase('tre i kraft', 'in Kraft treten', 'Loven trer i kraft neste år.', 'Das Gesetz tritt nächstes Jahr in Kraft.')
L.examples([('Betalingen må skje innen 14 dager.', 'Die Zahlung muss innerhalb von 14 Tagen erfolgen.'),
            ('Søknaden din er mottatt.', 'Dein Antrag ist eingegangen.'),
            ('Organisasjonen hjelper flyktninger.', 'Die Organisation hilft Flüchtlingen.'),
            ('Han ga et løfte om å komme tilbake.', 'Er gab ein Versprechen zurückzukommen.'),
            ('Kunnskap er makt.', 'Wissen ist Macht.')])
L.reading('Fra kommunens nettside', [('Endringer i renovasjonen fra 1. mars', 'Änderungen bei der Müllabfuhr ab 1. März'),
                                     ('Fra 1. mars blir det endringer i hentingen av matavfall.', 'Ab 1. März gibt es Änderungen bei der Abholung von Bioabfall.'),
                                     ('Bakgrunnen er en ny organisering av renovasjonen i regionen.', 'Hintergrund ist eine neue Organisation der Müllabfuhr in der Region.'),
                                     ('Alle husstander får en bekreftelse med ny hentedag i posten.', 'Alle Haushalte erhalten eine Bestätigung mit dem neuen Abholtag per Post.'),
                                     ('Merknader kan sendes til kommunen innen 15. februar.', 'Anmerkungen können bis zum 15. Februar an die Gemeinde gesendet werden.')],
          [('Was ändert sich?', ['Die Abholung von Bioabfall', 'Die Wasserversorgung', 'Die Parkregeln'], 'Die Abholung von Bioabfall'),
           ('Wie erfahren die Haushalte den neuen Tag?', ['Per Post', 'Per SMS', 'In der Zeitung'], 'Per Post'),
           ('Bis wann kann man Anmerkungen schicken?', ['15. Februar', '1. März', '15. März'], '15. Februar')])
L.cw('Du får en ___ på e-post.', 'Du bekommst eine Bestätigung per E-Mail.', ['bekreftelse', 'bekreftning', 'bekreft'], 'bekreftelse', 'B2-nominalisering-form')
L.cw('Det var et godt ___.', 'Das war ein guter Kauf.', ['kjøp', 'kjøping', 'kjøpelse'], 'kjøp', 'B2-nominalisering-form')
L.cw('___ din er mottatt.', 'Dein Antrag ist eingegangen.', ['Søknaden', 'Søkingen', 'Søkelsen'], 'Søknaden', 'B2-nominalisering-form')
L.cw('Det var en fantastisk ___.', 'Es war ein fantastisches Erlebnis.', ['opplevelse', 'oppleving', 'opplevsjon'], 'opplevelse', 'B2-nominalisering-form')
L.cw('Loven trer i ___ neste år.', 'Das Gesetz tritt nächstes Jahr in Kraft.', ['kraft', 'makt', 'styrke'], 'kraft', 'B2-nominalisering-form')
L.cw('Han holdt ___ sitt.', 'Er hielt sein Versprechen.', ['løftet', 'løfte', 'løftene'], 'løftet', 'B2-nominalisering-form')
L.word_in('Substantiv zu «endre»', 'endring', 'Verb → Substantiv', 'B2-nominalisering-form')
L.word_in('Substantiv zu «diskutere»', 'diskusjon', 'Verb → Substantiv', 'B2-nominalisering-form')
L.word_in('Substantiv zu «besøke»', 'besøk', 'Verb → Substantiv', 'B2-nominalisering-form')
L.word_in('Substantiv zu «tillate»', 'tillatelse', 'Verb → Substantiv', 'B2-nominalisering-form')
L.nform('opplevelse', 'bestimmt Plural', ['opplevelsene'], 'B2-nominalisering-form')
L.nform('kjøp', 'unbestimmt Plural', ['kjøp'], 'B2-nominalisering-form')
L.fix('Vi venter på bekreftningen.', 'Vi venter på bekreftelsen.', 'word', 'bekrefte → bekreftelse.', 'B2-nominalisering-form')
L.fix('Det var en god kjøp.', 'Det var et godt kjøp.', 'gender', 'kjøp ist Neutrum.', 'B2-nominalisering-form')
L.fix('Takk for informeringen.', 'Takk for informasjonen.', 'word', 'informere → informasjon.', 'B2-nominalisering-form')
L.tno('Die Änderung tritt im Januar in Kraft.', ['Endringen trer i kraft i januar.'], 'B2-nominalisering-form')
L.tno('Hast du Anmerkungen?', ['Har du noen merknader?', 'Har du merknader?'], 'B2-nominalisering-form')
L.tno('Wissen ist Macht.', ['Kunnskap er makt.'], 'B2-nominalisering-form')
L.tde('Betalingen må skje innen 14 dager.', ['Die Zahlung muss innerhalb von 14 Tagen erfolgen.', 'Die Bezahlung muss innerhalb von 14 Tagen erfolgen.'], 'B2-nominalisering-form')
L.listen('Was ändert sich ab 1. März?', 'Fra 1. mars blir det endringer i hentingen av matavfall.', ['Die Abholung von Bioabfall', 'Die Öffnungszeiten', 'Die Steuern'], 'Die Abholung von Bioabfall')
L.listen('Was bekommen alle Haushalte?', 'Alle husstander får en bekreftelse med ny hentedag i posten.', ['Eine Bestätigung per Post', 'Eine neue Tonne', 'Eine Rechnung'], 'Eine Bestätigung per Post')
L.dict('Du får en bekreftelse på e-post.', 'Du bekommst eine Bestätigung per E-Mail.')
L.dict('Endringen trer i kraft neste år.', 'Die Änderung tritt nächstes Jahr in Kraft.')
L.open('Bilde zu jedem Verb das Substantiv (mit Artikel) und schreibe einen Satz damit: betale, oppleve, søke, organisere, løfte, utvikle.',
       ['betaling', 'opplevelse', 'søknad', 'organisasjon', 'løfte', 'utvikling'],
       'en betaling: Betalingen kom i går. – en opplevelse: Nordlyset var en stor opplevelse. – en søknad: Jeg sendte søknaden på fredag. – en organisasjon: Hun jobber i en stor organisasjon. – et løfte: Han brøt løftet sitt. – en utvikling: Utviklingen i byen er positiv.',
       ['Richtige Substantive.', 'Richtiges Genus.', 'Sinnvolle Sätze.'])
L.speak('Endringen trer i kraft neste år, og du får en bekreftelse i posten.', 'Die Änderung tritt nächstes Jahr in Kraft, und du bekommst eine Bestätigung per Post.')
L.save()

# ---------------- L02 Nominalstil vs. Verbalstil ----------------
L = Lesson('B2-M07-L02', 'Klarspråk: Verben statt Substantive',
           ['Nominalstil erkennen und in verständlichen Verbalstil umformen', 'Die norwegische Klarspråk-Tradition kennen', 'Je nach Textsorte den passenden Stil wählen'], 'B2-M07-L01')
L.rule('B2-nominal-verbal', 'Nominalstil und Verbalstil',
       ['Nominalstil: viele Substantive und schwache Verben (foreta, gjennomføre, skje): «Det vil bli foretatt en vurdering av søknaden.»',
        'Verbalstil: Handlung im Verb, klares Subjekt: «Vi vurderer søknaden.»',
        'In Norwegen gibt es eine starke Klarspråk-Bewegung: Behörden sollen klar, aktiv und persönlich schreiben (du/vi statt man/det).',
        'Typische Umformungen: foreta en vurdering → vurdere; gjennomføre en undersøkelse → undersøke; gi tilbakemelding → svare; ta en beslutning → bestemme; være i besittelse av → ha.',
        'Nominalstil ist nicht immer falsch: In Überschriften, Fachtexten und Listen ist er kompakt und nützlich. In Briefen und E-Mails an Bürger wirkt er schwer und unpersönlich.'],
       table=(['Nominalstil', 'Verbalstil'], [['foreta en vurdering av', 'vurdere'], ['gjennomføre en undersøkelse', 'undersøke'], ['ta en beslutning', 'bestemme'], ['gi tilbakemelding', 'svare, melde fra'], ['være i besittelse av', 'ha'], ['Det vil bli foretatt …', 'Vi …']]),
       ex=[('Det vil bli foretatt en kontroll av alle kjøretøy. → Vi kontrollerer alle bilene.', 'Es wird eine Kontrolle aller Fahrzeuge durchgeführt. → Wir kontrollieren alle Autos.'),
           ('Etter gjennomføring av kurset vil deltakerne motta kursbevis. → Når du har fullført kurset, får du kursbevis.', 'Nach Durchführung des Kurses erhalten die Teilnehmer ein Zertifikat. → Wenn du den Kurs abgeschlossen hast, bekommst du ein Zertifikat.'),
           ('Vi ber om tilbakemelding innen fredag. → Svar oss innen fredag.', 'Wir bitten um Rückmeldung bis Freitag. → Antworte uns bis Freitag.')],
       mistakes=[('Det ble tatt en beslutning om å foreta en endring.', 'Vi bestemte oss for å endre det.', 'Zu viel Nominalstil.'), ('Man bes om å gi tilbakemelding.', 'Gi oss beskjed.', 'Persönlich und aktiv.')])
L.verb('foreta', 'vornehmen, durchführen', 'foretar', 'foretok', 'har foretatt', 'Politiet foretok en ransaking.', 'Die Polizei nahm eine Durchsuchung vor.')
L.verb('gjennomføre', 'durchführen', 'gjennomfører', 'gjennomførte', 'har gjennomført', 'Vi gjennomførte prosjektet på tid.', 'Wir haben das Projekt rechtzeitig durchgeführt.')
L.verb('fullføre', 'abschließen, vollenden', 'fullfører', 'fullførte', 'har fullført', 'Hun fullførte studiet i fjor.', 'Sie hat ihr Studium letztes Jahr abgeschlossen.')
L.verb('motta', 'erhalten, empfangen', 'mottar', 'mottok', 'har mottatt', 'Vi har mottatt søknaden din.', 'Wir haben deinen Antrag erhalten.')
L.noun('tilbakemelding', 'm', 'Rückmeldung', 'tilbakemeldingen', 'tilbakemeldinger', 'tilbakemeldingene', 'Takk for tilbakemeldingen!', 'Danke für die Rückmeldung!')
L.noun('vurdering', 'm', 'Bewertung, Einschätzung', 'vurderingen', 'vurderinger', 'vurderingene', 'Vurderingen tar to uker.', 'Die Bewertung dauert zwei Wochen.')
L.noun('beslutning', 'm', 'Entscheidung', 'beslutningen', 'beslutninger', 'beslutningene', 'Det var en vanskelig beslutning.', 'Es war eine schwierige Entscheidung.')
L.noun('kursbevis', 'n', 'Kurszertifikat', 'kursbeviset', 'kursbevis', 'kursbevisene', 'Alle deltakere får kursbevis.', 'Alle Teilnehmer bekommen ein Zertifikat.')
L.mass('klarspråk', 'n', 'klare, verständliche Sprache (Behörden)', 'Kommunen satser på klarspråk.', 'Die Gemeinde setzt auf verständliche Sprache.')
L.adj('byråkratisk', 'bürokratisch', 'byråkratisk', 'byråkratiske', 'Brevet var veldig byråkratisk.', 'Der Brief war sehr bürokratisch.')
L.examples([('Vi har mottatt søknaden din og vurderer den nå.', 'Wir haben deinen Antrag erhalten und prüfen ihn jetzt.'),
            ('Gi oss beskjed hvis du ikke kan komme.', 'Gib uns Bescheid, wenn du nicht kommen kannst.'),
            ('Brevet var så byråkratisk at ingen forsto det.', 'Der Brief war so bürokratisch, dass ihn niemand verstand.'),
            ('Vi har bestemt oss for å flytte møtet.', 'Wir haben beschlossen, die Besprechung zu verlegen.'),
            ('Takk for rask tilbakemelding!', 'Danke für die schnelle Rückmeldung!')])
L.reading('To versjoner av samme brev', [('Versjon A: Det vil bli foretatt en vurdering av Deres søknad om barnehageplass.', 'Version A: Es wird eine Prüfung Ihres Antrags auf einen Kindergartenplatz vorgenommen.'),
                                         ('Etter at vurderingen er gjennomført, vil det bli gitt melding om tildeling.', 'Nach Durchführung der Prüfung wird über die Zuteilung Mitteilung gemacht.'),
                                         ('Versjon B: Vi har fått søknaden din om barnehageplass, og vi vurderer den nå.', 'Version B: Wir haben deinen Antrag auf einen Kindergartenplatz bekommen und prüfen ihn jetzt.'),
                                         ('Du får svar fra oss innen 1. mai.', 'Du bekommst bis zum 1. Mai eine Antwort von uns.'),
                                         ('Har du spørsmål, kan du ringe oss på 22 33 44 55.', 'Wenn du Fragen hast, kannst du uns unter 22 33 44 55 anrufen.')],
          [('Welche Version ist im Klarspråk-Stil?', ['Version B', 'Version A', 'Beide'], 'Version B'),
           ('Worum geht es im Brief?', ['Um einen Kindergartenplatz', 'Um eine Wohnung', 'Um eine Stelle'], 'Um einen Kindergartenplatz'),
           ('Was hat Version A, was B nicht hat?', ['Viele Substantive und Passiv', 'Eine Telefonnummer', 'Ein Datum'], 'Viele Substantive und Passiv')])
L.cw('Vi har ___ søknaden din.', 'Wir haben deinen Antrag erhalten.', ['mottatt', 'mottok', 'motta'], 'mottatt', 'B2-nominal-verbal')
L.cw('Takk for rask ___!', 'Danke für die schnelle Rückmeldung!', ['tilbakemelding', 'tilbakemelde', 'meldingtilbake'], 'tilbakemelding', 'B2-nominal-verbal')
L.cw('Hun ___ studiet i fjor.', 'Sie hat ihr Studium letztes Jahr abgeschlossen.', ['fullførte', 'fullført', 'fullfører seg'], 'fullførte', 'B2-nominal-verbal')
L.cw('Det var en vanskelig ___.', 'Es war eine schwierige Entscheidung.', ['beslutning', 'besluttelse', 'beslutt'], 'beslutning', 'B2-nominal-verbal')
L.cw('Brevet var veldig ___.', 'Der Brief war sehr bürokratisch.', ['byråkratisk', 'byråkrati', 'byråkrat'], 'byråkratisk', 'B2-nominal-verbal')
L.cw('Politiet ___ en ransaking.', 'Die Polizei nahm eine Durchsuchung vor.', ['foretok', 'foretatt', 'foretar seg'], 'foretok', 'B2-nominal-verbal')
L.mq('Det vil bli foretatt en kontroll av billettene.', ['Vi kontrollerer billettene.', 'Vi kommer til å kontrollere billettene.', 'Vi skal kontrollere billettene.'], 'Forme in Verbalstil (aktiv, mit «vi») um.', 'Verbalstil', 'B2-nominal-verbal')
L.mq('Vi ber om tilbakemelding innen fredag.', ['Svar oss innen fredag.', 'Gi oss beskjed innen fredag.', 'Gi oss svar innen fredag.'], 'Forme in Verbalstil (Imperativ) um.', 'Verbalstil', 'B2-nominal-verbal')
L.mq('Det ble tatt en beslutning om flytting av kontoret.', ['Vi bestemte at kontoret skal flytte.', 'Vi har bestemt at kontoret skal flytte.', 'Vi bestemte oss for å flytte kontoret.', 'Vi har bestemt oss for å flytte kontoret.'], 'Forme in Verbalstil (aktiv, mit «vi») um.', 'Verbalstil', 'B2-nominal-verbal')
L.pick('Welcher Satz entspricht dem Klarspråk-Ideal?', ['Du får svar innen to uker.', 'Svar vil bli gitt innen to uker.', 'Det vil foreligge et svar innen to uker.'], 'Du får svar innen to uker.', prompt='Stil', rule='B2-nominal-verbal')
L.pick('Wo ist Nominalstil sinnvoll?', ['In einer Überschrift', 'In einer SMS an Freunde', 'Im Gespräch mit Kindern'], 'In einer Überschrift', prompt='Textsorte', rule='B2-nominal-verbal')
L.fix('Det vil bli foretatt en vurdering av saken din.', ['Vi vurderer saken din.', 'Vi skal vurdere saken din.'], 'style', 'Verbalstil, aktiv.', 'B2-nominal-verbal')
L.fix('Etter gjennomføring av kurset får du bevis.', ['Når du har fullført kurset, får du bevis.', 'Når du har gjennomført kurset, får du bevis.'], 'style', 'Nebensatz statt Substantiv.', 'B2-nominal-verbal')
L.fix('Vi er i besittelse av dokumentene.', 'Vi har dokumentene.', 'style', 'være i besittelse av → ha.', 'B2-nominal-verbal')
L.tno('Wir haben deinen Antrag erhalten.', ['Vi har mottatt søknaden din.', 'Vi har fått søknaden din.'], 'B2-nominal-verbal')
L.tno('Gib uns Bescheid, wenn du nicht kommen kannst.', ['Gi oss beskjed hvis du ikke kan komme.', 'Si fra hvis du ikke kan komme.'], 'B2-nominal-verbal')
L.tno('Es war eine schwierige Entscheidung.', ['Det var en vanskelig beslutning.'], 'B2-nominal-verbal')
L.tde('Det vil bli foretatt en vurdering av Deres søknad.', ['Es wird eine Prüfung Ihres Antrags vorgenommen.', 'Ihr Antrag wird geprüft.'], 'B2-nominal-verbal')
L.word_in('Rückmeldung', 'tilbakemelding', None, 'B2-nominal-verbal')
L.word_in('Entscheidung', ['beslutning', 'avgjørelse'], None, 'B2-nominal-verbal')
L.word_in('abschließen (Studium)', 'fullføre', None, 'B2-nominal-verbal')
L.listen('Bis wann kommt die Antwort?', 'Du får svar fra oss innen 1. mai.', ['Bis 1. Mai', 'Bis 1. März', 'In einer Woche'], 'Bis 1. Mai')
L.listen('Welcher Stil ist das?', 'Vi har fått søknaden din, og vi vurderer den nå.', ['Verbalstil', 'Nominalstil', 'Telegrammstil'], 'Verbalstil')
L.dict('Vi har mottatt søknaden din og vurderer den nå.', 'Wir haben deinen Antrag erhalten und prüfen ihn jetzt.')
L.dict('Gi oss beskjed hvis du ikke kan komme.', 'Gib uns Bescheid, wenn du nicht kommen kannst.')
L.letter('Schreibe diesen Behördenbrief in Klarspråk um (60–90 Wörter): «Det vil bli gjennomført vedlikehold av vannledningsnettet i Deres område i uke 12. I denne perioden vil det forekomme avbrudd i vannforsyningen. Det anmodes om at det foretas lagring av vann i forkant. Ved spørsmål bes det om at det tas kontakt med kundesenteret.»',
         ['vi', 'du', 'aktive Verben', 'kurze Sätze', 'Imperativ'],
         'Hei! I uke 12 reparerer vi vannledningene der du bor. Denne uka kan du derfor være uten vann i noen timer. Vi anbefaler at du fyller noen flasker og bøtter med vann før vi starter. Vi gjør vårt beste for at det skal gå så raskt som mulig. Har du spørsmål, kan du ringe kundesenteret vårt på 22 33 44 55. Takk for forståelsen!',
         ['Aktiv und persönlich.', 'Keine Nominalketten.', 'Alle Informationen enthalten.'], minWords=60)
L.speak('Vi har fått søknaden din, og du får svar innen to uker.', 'Wir haben deinen Antrag bekommen, und du bekommst in zwei Wochen eine Antwort.')
L.save()

# ---------------- L03 Substantivierung von Adjektiven und Infinitiven ----------------
L = Lesson('B2-M07-L03', 'Det å reise: Substantivierung',
           ['Infinitive mit «det å» als Subjekt und Objekt verwenden', 'Substantivierte Adjektive (de eldre, det beste, noe nytt) richtig bilden', 'Abstrakte Aussagen elegant formulieren'], 'B2-M07-L02')
L.rule('B2-substantivering', 'Substantivierte Infinitive und Adjektive',
       ['«det å» + Infinitiv als Substantiv: Det å lære et nytt språk tar tid. (Das Erlernen einer neuen Sprache braucht Zeit.) – Jeg liker det å være ute.',
        'Ohne «det» nach Präposition: Hun er flink til å lage mat. – Etter å ha spist gikk vi.',
        'Substantivierte Adjektive (bestimmt, Singular: Abstraktes): det gode, det beste, det viktigste, det nye. – Det viktigste er å ha det gøy.',
        'Personen (Plural): de eldre (die Älteren), de unge, de syke, de fattige. – De eldre trenger mer hjelp.',
        'Nach noe/ingenting steht das Adjektiv im Neutrum: noe nytt, ingenting spesielt, noe godt.',
        'Im Deutschen großgeschrieben («das Gute»), im Norwegischen klein: det gode.'],
       table=(['Typ', 'Beispiel', 'Deutsch'], [['det å + Inf.', 'Det å svømme er sunt.', 'Schwimmen ist gesund.'], ['det + Adj.', 'Det beste er å vente.', 'Das Beste ist zu warten.'], ['de + Adj.', 'de eldre', 'die Älteren'], ['noe + Adj.', 'noe nytt', 'etwas Neues'], ['ingenting + Adj.', 'ingenting spesielt', 'nichts Besonderes']]),
       ex=[('Det å flytte til et nytt land er en stor overgang.', 'In ein neues Land zu ziehen, ist ein großer Übergang.'),
           ('Det viktigste er at alle er trygge.', 'Das Wichtigste ist, dass alle in Sicherheit sind.'),
           ('Har du hørt noe nytt?', 'Hast du etwas Neues gehört?')],
       mistakes=[('Har du hørt noe ny?', 'Har du hørt noe nytt?', 'noe + Neutrum.'), ('Det Gode med Norge …', 'Det gode med Norge …', 'Kleinschreibung.'), ('Å lære språk det tar tid.', 'Det å lære språk tar tid.', 'det å + Inf. als Subjekt.')])
L.noun('overgang', 'm', 'Übergang', 'overgangen', 'overganger', 'overgangene', 'Overgangen var vanskelig.', 'Der Übergang war schwierig.')
L.mass('trygghet', 'm', 'Sicherheit, Geborgenheit', 'Barn trenger trygghet.', 'Kinder brauchen Geborgenheit.')
L.adj('fattig', 'arm', 'fattig', 'fattige', 'De fattige ble enda fattigere.', 'Die Armen wurden noch ärmer.')
L.adj('ensom', 'einsam', 'ensomt', 'ensomme', 'Mange eldre er ensomme.', 'Viele Ältere sind einsam.')
L.adj('spesiell', 'besonders', 'spesielt', 'spesielle', 'Det skjedde ingenting spesielt.', 'Es ist nichts Besonderes passiert.')
L.phrase('de eldre', 'die Älteren, die Senioren', 'Kommunen satser på de eldre.', 'Die Gemeinde setzt auf die Senioren.')
L.phrase('det viktigste', 'das Wichtigste', 'Det viktigste er helsa.', 'Das Wichtigste ist die Gesundheit.')
L.phrase('noe nytt', 'etwas Neues', 'Jeg vil prøve noe nytt.', 'Ich will etwas Neues ausprobieren.')
L.verb('savne', 'vermissen', 'savner', 'savnet', 'har savnet', 'Jeg savner det å gå i fjellet.', 'Ich vermisse es, in die Berge zu gehen.')
L.examples([('Det å være ensom er et stort problem for mange eldre.', 'Einsam zu sein, ist für viele Ältere ein großes Problem.'),
            ('Det beste med jobben er kollegaene.', 'Das Beste an der Arbeit sind die Kollegen.'),
            ('De unge flytter til byene.', 'Die Jungen ziehen in die Städte.'),
            ('Vi gjorde ingenting spesielt i helgen.', 'Wir haben am Wochenende nichts Besonderes gemacht.'),
            ('Jeg savner det å kunne snakke morsmålet mitt hver dag.', 'Ich vermisse es, jeden Tag meine Muttersprache sprechen zu können.')])
L.reading('Det å bli eldre', [('Det å bli gammel i Norge er ikke alltid lett.', 'In Norwegen alt zu werden, ist nicht immer leicht.'),
                              ('Mange eldre bor alene, og det å være ensom kan gjøre en syk.', 'Viele Ältere wohnen allein, und einsam zu sein, kann einen krank machen.'),
                              ('Det viktigste for de fleste er å kunne bo hjemme så lenge som mulig.', 'Das Wichtigste für die meisten ist, so lange wie möglich zu Hause wohnen zu können.'),
                              ('Mange kommuner prøver derfor noe nytt: unge studenter bor gratis hos eldre mot å hjelpe litt til i huset.', 'Viele Gemeinden versuchen deshalb etwas Neues: Junge Studenten wohnen kostenlos bei Älteren und helfen dafür etwas im Haus.'),
                              ('Det beste med ordningen er at både de unge og de eldre får noe positivt ut av den.', 'Das Beste an dem Modell ist, dass sowohl die Jungen als auch die Älteren etwas Positives daraus ziehen.')],
          [('Was ist für die meisten Älteren das Wichtigste?', ['So lange wie möglich zu Hause zu wohnen', 'Viel zu reisen', 'Mehr Geld zu haben'], 'So lange wie möglich zu Hause zu wohnen'),
           ('Was versuchen viele Gemeinden?', ['Studenten wohnen kostenlos bei Älteren', 'Neue Altenheime', 'Höhere Renten'], 'Studenten wohnen kostenlos bei Älteren'),
           ('Was ist das Beste an dem Modell?', ['Beide Seiten profitieren', 'Es ist billig', 'Es ist neu'], 'Beide Seiten profitieren')])
L.cw('___ å lære et språk tar tid.', 'Eine Sprache zu lernen, braucht Zeit.', ['Det', 'Den', 'Et'], 'Det', 'B2-substantivering')
L.cw('Har du hørt noe ___?', 'Hast du etwas Neues gehört?', ['nytt', 'ny', 'nye'], 'nytt', 'B2-substantivering')
L.cw('Det ___ er at alle er trygge.', 'Das Wichtigste ist, dass alle sicher sind.', ['viktigste', 'viktigst', 'viktige'], 'viktigste', 'B2-substantivering')
L.cw('De ___ trenger mer hjelp.', 'Die Älteren brauchen mehr Hilfe.', ['eldre', 'eldste', 'gamle mennesker'], 'eldre', 'B2-substantivering')
L.cw('Vi gjorde ingenting ___.', 'Wir haben nichts Besonderes gemacht.', ['spesielt', 'spesiell', 'spesielle'], 'spesielt', 'B2-substantivering')
L.cw('Mange eldre er ___.', 'Viele Ältere sind einsam.', ['ensomme', 'ensomt', 'ensom'], 'ensomme', 'B2-substantivering')
L.adjf('noe ___ (god)', 'nach noe: Neutrum', ['godt'], 'B2-substantivering')
L.adjf('de ___ (fattig)', 'substantiviert, Plural', ['fattige'], 'B2-substantivering')
L.adjf('det ___ (best)', 'substantiviert, bestimmt', ['beste'], 'B2-substantivering')
L.fix('Jeg vil prøve noe ny.', 'Jeg vil prøve noe nytt.', 'form', 'noe + Neutrum.', 'B2-substantivering')
L.fix('Å reise det er dyrt.', 'Det å reise er dyrt.', 'order', 'det å + Inf. als Subjekt.', 'B2-substantivering')
L.fix('De gamle mennesker trenger hjelp.', ['De gamle trenger hjelp.', 'De eldre trenger hjelp.', 'Gamle mennesker trenger hjelp.'], 'extra', 'Substantiviertes Adjektiv ohne Substantiv.', 'B2-substantivering')
L.tno('Schwimmen ist gesund.', ['Det å svømme er sunt.', 'Å svømme er sunt.'], 'B2-substantivering')
L.tno('Das Beste ist zu warten.', ['Det beste er å vente.'], 'B2-substantivering')
L.tno('Ich will etwas Neues ausprobieren.', ['Jeg vil prøve noe nytt.'], 'B2-substantivering')
L.tde('Det å flytte til et nytt land er en stor overgang.', ['In ein neues Land zu ziehen, ist ein großer Übergang.', 'Der Umzug in ein neues Land ist ein großer Übergang.'], 'B2-substantivering')
L.word_in('einsam', 'ensom', None, 'B2-substantivering')
L.word_in('Übergang', 'overgang', None, 'B2-substantivering')
L.word_in('vermissen', 'savne', None, 'B2-substantivering')
L.listen('Was kann krank machen?', 'Det å være ensom kan gjøre en syk.', ['Einsam zu sein', 'Zu viel zu arbeiten', 'Schlecht zu essen'], 'Einsam zu sein')
L.listen('Wer wohnt bei den Älteren?', 'Unge studenter bor gratis hos eldre.', ['Junge Studenten', 'Krankenpfleger', 'Ihre Enkel'], 'Junge Studenten')
L.dict('Det å lære et nytt språk tar tid.', 'Eine neue Sprache zu lernen, braucht Zeit.')
L.dict('Det viktigste er at alle er trygge.', 'Das Wichtigste ist, dass alle in Sicherheit sind.')
L.essay('Was ist das Beste und das Schwierigste daran, in einem neuen Land zu leben? Schreibe 100–120 Wörter. Benutze mindestens dreimal «det å …», zwei substantivierte Adjektive (det beste, det vanskeligste, de unge …) und «noe/ingenting + Adjektiv».',
        ['det å', 'det beste', 'det vanskeligste', 'noe nytt', 'de eldre / de unge'],
        'Det å flytte til et nytt land er en stor overgang. Det beste er at man hver dag lærer noe nytt: nye ord, nye vaner, ny mat. Det å oppdage en annen kultur gjør livet rikere. Det vanskeligste for meg var det å ikke forstå hva folk sa. Jeg følte meg ofte dum, selv om jeg ikke var det. Jeg savner også det å kunne spøke på morsmålet mitt. Jeg har merket at de unge ofte er mer åpne enn de eldre, men alle har vært vennlige. Det viktigste er å være tålmodig. Ingenting skjer over natta, men det blir bedre.',
        ['Dreimal det å.', 'Substantivierte Adjektive.', 'noe/ingenting + Neutrum.'], minWords=100)
L.speak('Det å lære et nytt språk tar tid, men det beste er at man lærer noe nytt hver dag.', 'Eine neue Sprache zu lernen, braucht Zeit, aber das Beste ist, dass man jeden Tag etwas Neues lernt.')
L.save()
