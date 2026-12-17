# PROJECT_STATUS – Norsk (Deutsch → Norwegisch Bokmål, A1–B2)

Stand: 17.12.2026 · Version 1.0-a1 · Ordner `kurs/` (die alte App im Hauptordner ist unverändert)

Abweichung von der Spezifikation (gewollt): Oberflächen- und Erklärungssprache ist **Deutsch** statt Russisch.

## Umgesetzt (Funktionen)

- Aufbau Niveau → Modul → Lektion; jede Lektion: Ziele, Theorie, Wortschatz, Beispiele, Dialoge, Übungen, Hören, eigene Produktion, Lernkontrolle, Zusammenfassung. Fortsetzen an der letzten Stelle, Lesezeichen.
- Design nach dem Mockup (Start „Mein Lernen“, Lektionsansicht mit Phrasenkarte, Hörverstehen mit Sprechblasen und Übersetzungsschalter), hell/dunkel, drei Textgrößen.
- Wortschatz mit vollständigen Formen (Substantive: Genus + 4 Formen; Verben: Infinitiv, Präsens, Präteritum, Perfekt; Adjektive: m/f, n, Plural), Audio, Beispielsatz, Merkliste.
- 30 Übungstypen in der Engine (Auswahl, Eingabe, Satzbau, Lücken, Diktat, Hören, Lesen, Dialog fortsetzen/aufbauen, offene Aufgaben, Sprechen mit Aufnahme …). In den A1-Lektionen werden derzeit 24 Typen von Hand verwendet, dazu automatisch erzeugte Drills (Übersetzung, Artikel, Substantivformen, Verbformen, Hören).
- Antwortprüfung: eigene Antwort, richtige Antwort, markierter Fehler, Fehlerart (Rechtschreibung, Grammatik, Wortstellung, Wortwahl, Form, Bedeutung, æ/ø/å), Regel mit Link, Zusatzbeispiel. Mehrere richtige Varianten; Großschreibung am Anfang und Schlusspunkt egal; æ ø å ≠ a o. Bildschirmtasten Æ Ø Å.
- Offene Aufgaben ohne KI: Musterantwort, Kriterien zum Abhaken, Selbsteinschätzung.
- Audio: nb-NO, Männerstimme als fertige Aufnahmen (Piper TTS, Stimme „talesyntese“), Frauenstimme = Systemstimme des Geräts (z. B. „Nora“ auf dem iPhone); Tempo 1 / 0,75 / 0,5; Wiederholen; Transkript und Übersetzung ein/aus; eigene Aufnahme und Vergleich mit dem Original. **Keine** automatische Aussprachebewertung (bewusst – keine echte Prüfung möglich).
  Alle 18225 Texte der 333 Lektionen sind vertont; jede Aufnahme wurde auf vollständige Länge geprüft (0 auffällig kurz).
- Wiederholung mit SM-2 (Wörter: neu → gelernt → gefestigt), schwierige Wörter, Fehlerbereich (Fehler verschwinden nach richtiger Wiederholung).
- Tests: Lernkontrolle nach jeder Lektion, Modultest, Niveautest (Lesen, Hören, Schreiben, Sprechen, Grammatik, Wortschatz), Schwelle 80 %, nichts wird gesperrt. Hinweis: kein offizielles GER/CEFR-Zertifikat.
- Bereiche: Start, Kurs, Wörterbuch (Suche, Formen), Grammatik (alle Regeln), Hören (Wörter, Sätze, Dialoge, Texte, Diktat), Sprechen, Wiederholung, Statistik, Einstellungen (Design, Textgröße, Stimme, Tempo, Autoplay, Übersetzung, Export/Import, Zurücksetzen).
- Dialog-Szenarien mit Verzweigung (statt KI-Gespräch).
- Inhalte als JSON getrennt vom Code (`content/`), Prüfskript `tools/build.mjs` (Pflichtfelder, Formen, Regelverweise).
- Offline: Service Worker (`sw.js`) speichert App, alle Lektionen und gehörte Aufnahmen.
- Android-App (`android/`, Paket `de.heinorsk.kurs`, Name „Norsk“): läuft komplett offline mit allen Aufnahmen, Mikrofon für eigene Aufnahmen, Import/Export, Zurück-Taste. Wird neben der alten App installiert.

## Nicht umgesetzt / bekannte Grenzen

- **KI-Gesprächspartner**: nicht vorhanden (keine API). Stattdessen Szenarien mit Antwortauswahl. Die App sagt das offen.
- **Frauenstimme** nur über die Systemstimme des Geräts; fehlt diese, wird die Männerstimme verwendet.
- FSRS nicht umgesetzt (SM-2 wird verwendet).
- Aussprache der Piper-Stimme: wenige Wörter werden über eine Korrekturliste (`tools/gen_audio.py`, FIX) umschrieben (z. B. og → å, meg → mæi). Weitere Abweichungen sind möglich.

## Inhalte – erstellt

| Niveau | Module gesamt | Module mit Lektionen | Lektionen |
|---|---|---|---|
| A1 | 15 | 15 | 69 |
| A2 | 24 | 24 | 72 |
| B1 | 30 | 30 | 90 |
| B2 | 34 | 34 | 102 |

- A1 M01 Alphabet und Aussprache: 7 (Das norwegische Alphabet, Die Buchstaben Æ, Ø und Å, Vokale: lang und kurz, Diphthonge: ei, øy, au, kj, skj, sj, ng und andere Verbindungen, Stumme Buchstaben, Betonung und Sprachmelodie)
- A1 M02 Erste Wörter und Ausdrücke: 5 (Begrüßen, Sich verabschieden, Danken und sich entschuldigen, Höflich bitten und nachfragen, Kennenlernen)
- A1 M03 Personalpronomen und erste Verben: 5 (Personalpronomen, Das Verb «å være» (sein), Das Verb «å ha» (haben), Das Präsens, Einfache Aussagesätze)
- A1 M04 Satzbau: 5 (Satzglieder: Wer, was, wo, wann?, Die V2-Regel, Verneinung mit «ikke», Ja/Nein-Fragen, Fragewörter)
- A1 M05 Substantive: 5 (Das Geschlecht: en, ei, et, Bestimmte Form im Singular, Mehrzahl: biler, hus, epler, Bestimmter Plural: bilene, husene, Unregelmäßige Substantive)
- A1 M06 Zahlen und Zeit: 6 (Zahlen von 0 bis 20, Große Zahlen und das Alter, Die Uhrzeit, Wochentage und Tageszeiten, Ordnungszahlen und Datum, Monate und Jahreszeiten)
- A1 M07 Familie und Menschen: 4 (Die Familie, Menschen beschreiben, Possessivpronomen: min, din, hans …, Objektformen: meg, deg, ham …)
- A1 M08 Alltag: 4 (Mein Tagesablauf, Reflexive Verben: seg, Wie oft? Häufigkeitsadverbien, Zeitangaben: i, på, om, før, etter)
- A1 M09 Adjektive: 4 (Adjektive: stor, stort, store, Farben, Größe, Form und Material, Adjektive im Satz: Gefühle und Meinungen)
- A1 M10 Wohnung und Umgebung: 4 (Die Wohnung und ihre Zimmer, Möbel und Haushaltsgegenstände, Wo ist das? Präpositionen des Ortes, Det er … / Det står … : Was gibt es wo?)
- A1 M11 Essen und Einkaufen: 4 (Lebensmittel, Getränke und Mengenangaben, Im Supermarkt einkaufen, Im Café und Restaurant)
- A1 M12 Stadt und Verkehr: 4 (Orte in der Stadt, Nach dem Weg fragen, Mit Bus, Bahn und Fähre, Wo ist …? Orte erfragen und beschreiben)
- A1 M13 Modalverben: 5 (Können: kan, Wollen: vil, vil gjerne, Pläne: skal, Müssen und sollten: må, bør, Infinitiv mit und ohne «å»)
- A1 M14 Erste Schritte in der Vergangenheit: 4 (Präteritum: jobbet, spiste, Präteritum: prøvde, bodde, Unregelmäßige Verben im Präteritum, Von einem vergangenen Tag erzählen)
- A1 M15 Abschlusswiederholung und Prüfung A1: 3 (Wiederholung: Grammatik A1, Wiederholung: Alltagssituationen, Probeprüfung A1)
- A2 M01 Wiederholung und Erweiterung der A1-Grammatik: 3 (Sätze verbinden: og, men, eller, for, så, Zusammengesetzte Wörter, Alle, hver, ingen, begge)
- A2 M02 Preteritum und die Gruppen der regelmäßigen Verben: 3 (Die vier Gruppen der regelmäßigen Verben, Weitere unregelmäßige Verben, Kunne, måtte, skulle: Modalverben in der Vergangenheit)
- A2 M03 Presens perfektum: 3 (Presens perfektum: har spist, har gått, Har du noen gang …? Über Erfahrungen sprechen, Wie lange schon? Perfekt mit i og siden)
- A2 M04 Preteritum oder Presens perfektum?: 3 (Preteritum oder Perfekt? Die Grundregel, Erst Perfekt, dann Präteritum: so erzählt man, Präsens, Präteritum, Perfekt im Text)
- A2 M05 Zukunft ausdrücken: 3 (Skal oder kommer til å?, Om to uker: Präsens für die Zukunft, Det blir sol: Wetter und Pläne fürs Wochenende)
- A2 M06 Inversion und erweiterte V2-Regel: 3 (Inversion: Was steht am Satzanfang?, Wo stehen ikke, alltid und også?, Das Satzschema: Ort, Art und Zeit)
- A2 M07 Unterordnende Konjunktionen und Nebensätze: 3 (Nebensätze der Zeit: mens, før, etter at, Selv om, siden, så … at, Indirekte Fragen: Vet du hvor …?)
- A2 M08 Fordi, at, hvis, når, da: 3 (Fordi und at: Gründe und Meinungen, Hvis oder når? Bedingung und Zeit, Da eller når? «Als» und «wenn» in der Vergangenheit)
- A2 M09 Wortstellung im Nebensatz: 3 (Ikke im Nebensatz: fordi jeg ikke har tid, Relativsätze mit som, Lange Sätze bauen: Haupt- und Nebensatz kombiniert)
- A2 M10 Komparativ und Superlativ: 3 (Komparativ: større, billigere, mer interessant, Superlativ: billigst, den største, God – bedre – best: unregelmäßige Steigerung)
- A2 M11 Bestimmte Form der Adjektive: 3 (Die bestimmte Form der Adjektive, Min nye jobb: Possessiv und Adjektiv, Genitiv: Olas nye bil, Norges største by)
- A2 M12 Doppelte Bestimmtheit: 3 (Doppelte Bestimmtheit: den store byen, Denne, dette, disse: dieser und jener, Ausnahmen: hele dagen, neste uke, samme sted)
- A2 M13 Sin, sitt, sine und andere Possessivformen: 3 (Sin oder hans? Das reflexive Possessiv, Sin im Haupt- und Nebensatz, Hvem sin? Besitz erfragen und erklären)
- A2 M14 Reflexive Konstruktionen: 3 (Reflexive Verben: glede seg, skynde seg, Seg selv und hverandre, Møtes, ses, trives: Verben auf -s)
- A2 M15 Präpositionen des Ortes, der Zeit und der Richtung: 3 (Hjemme oder hjem? Ort und Richtung, Zeitpräpositionen: i, på, om, for … siden, Verben mit festen Präpositionen)
- A2 M16 Gesundheit und Befinden: 3 (Jeg har vondt i hodet: Körper und Beschwerden, Hos fastlegen: beim Hausarzt, Du bør hvile: Ratschläge und gesundes Leben)
- A2 M17 Arbeit und Ausbildung: 3 (Hva jobber du som? Beruf und Arbeitsplatz, Søke jobb: Stellenanzeige und Bewerbung, Skole og utdanning: Ausbildung in Norwegen)
- A2 M18 Reisen und Hotels: 3 (En tur til Nord-Norge: eine Reise planen, På hotellet: einchecken, fragen, reklamieren, Forsinket og kansellert: Probleme unterwegs)
- A2 M19 Wohnen und Alltagssituationen: 3 (Leilighet til leie: Wohnungssuche, Naboer og husordensregler, Bank, post og offentlige kontorer)
- A2 M20 Telefonate und Schriftverkehr: 3 (I telefonen: Telefonieren, E-post og brev, Avtaler: flytte og avlyse)
- A2 M21 Wetter und Natur: 3 (Hvordan er været?, Årstidene i Norge, Ut i naturen: friluftsliv)
- A2 M22 Gefühle, Wünsche und Vorlieben: 3 (Hvordan har du det? Følelser, Ønsker og drømmer, Hva foretrekker du?)
- A2 M23 Über Vergangenes erzählen und Zukunft planen: 3 (Livet mitt så langt, Da jeg var liten, Planer for framtida)
- A2 M24 Wiederholung und Prüfung A2: 3 (Wiederholung: Grammatik A2, Wiederholung: Alltag und Kommunikation A2, Probeprüfung A2)
- B1 M01 Vertiefte Wiederholung der Zeiten: 3 (Preteritum eller perfektum?, Holder på å … – gerade dabei sein, Å fortelle en historie)
- B1 M02 Pluskvamperfektum: 3 (Pluskvamperfektum: hadde gjort, Etter at han hadde …: Zeitenfolge, Hva hadde skjedd? Rapporter og nyheter)
- B1 M03 Zukunft in der Vergangenheit: 3 (Vi skulle reise …: Pläne in der Vergangenheit, Hun kom til å angre: kom til å, skulle til å, Han lovet at han skulle komme)
- B1 M04 Bedingungssätze: 3 (Hvis, dersom, med mindre, Hvis jeg var deg …, Hvis jeg hadde visst det …)
- B1 M05 Reale und hypothetische Situationen: 3 (Han må ha glemt det: Vermutungen, Som om, tenk om, hva om, Ville det vært mulig …? Höfliche Anfragen)
- B1 M06 Passiv mit bli: 3 (Huset ble bygd i 1890: bli-passiv, Det må bli gjort: Passiv mit Modalverben, Slik blir brunost laget: Prozesse beschreiben)
- B1 M07 S-Passiv: 3 (Huset selges: s-passiv, Vi ses! Verben mit -s ohne Passiv, Røyking forbudt: Regeln und Anleitungen)
- B1 M08 Relativsätze mit som: 3 (Huset (som) jeg bor i, Stedet der vi møttes: der, da, hvis, Alt som skjedde: det som, noe som, hva)
- B1 M09 Indirekte Rede: 3 (Hun sa at hun var syk: Aussagen wiedergeben, Han spurte om jeg var gift: indirekte Fragen, Hun ba meg om å vente: Bitten und Aufforderungen)
- B1 M10 Infinitivkonstruktionen: 3 (Det er vanskelig å …, For å, uten å, i stedet for å, Hun fikk meg til å le: la, få, se, høre)
- B1 M11 Komplexe Konjunktionen und Verbindungswörter: 3 (Selv om, likevel, til tross for, Ettersom, derfor, slik at, Dessuten, både … og, ikke bare … men også)
- B1 M12 Partikelverben: 3 (Finne ut, gi opp, legge merke til, Ta den på! Wortstellung bei Partikelverben, Oppdage eller finne ut? Präfixverben und Partikelverben)
- B1 M13 Feste Wendungen: 3 (Ta det med ro! Alltagswendungen, Ta en beslutning: feste Verbindungen, Ingen ko på isen: Redewendungen und Sprichwörter)
- B1 M14 Wortbildung und Komposita: 3 (Barnehage og arbeidsplass: Komposita, Frihet, opplevelse, åpning: Suffixe, Uhøflig og misforstått: Präfixe)
- B1 M15 Die eigene Meinung ausdrücken: 3 (Jeg synes, jeg tror, jeg mener, For og imot: argumentere, Et leserinnlegg: Meinung schriftlich)
- B1 M16 Zustimmung und Widerspruch: 3 (Det er jeg enig i: zustimmen, Ja, men …: höflich widersprechen, På møtet: eine Diskussion führen)
- B1 M17 Entscheidungen begründen: 3 (Jeg har bestemt meg: sich entscheiden, Jeg valgte toget, for …: begründen, Hvis jeg var deg …: raten und empfehlen)
- B1 M18 Ereignisse und Eindrücke beschreiben: 3 (Da det skjedde: Ereignisse erzählen, Imponert og skuffet: Eindrücke, Det ser ut som …: Sinneseindrücke)
- B1 M19 Arbeit und berufliche Kommunikation: 3 (Jobbintervjuet, Viser til møtet: formelle E-Mails, Ansvar og rettigheter på jobben)
- B1 M20 Gesellschaft und Behörden: 3 (NAV, Skatteetaten og skjemaer, Personnummer og timeavtale, Demokrati og stemmerett)
- B1 M21 Finanzen und Alltagsökonomie: 3 (Banken, Vipps og regninger, Jo mer man sparer …: Budget, Boligmarkedet: uansett hva det koster)
- B1 M22 Kultur und Traditionen: 3 (Jul, påske og 17. mai, Matpakke og dugnad: Bräuche, Ibsen, Munch og Grieg)
- B1 M23 Nachrichten und Medien: 3 (Nyhetene: ifølge politiet, Å google, å dele, å laste ned, Overskrifter og avisartikler)
- B1 M24 Formelle und informelle Korrespondenz: 3 (Gratulerer og kondolerer: private Nachrichten, Et klagebrev, Søknadsbrevet)
- B1 M25 Natürliche gesprochene Sprache verstehen: 3 (Liksom, altså, sånn: Umgangssprache, Da, jo, vel, nå: kleine Wörter, Hæ? Unnskyld, hva sa du?)
- B1 M26 Einführung in die norwegischen Dialekte: 3 (Bokmål og nynorsk, Ka sa du? Dialekter i Norge, Boka eller boken? Varianten im Bokmål)
- B1 M27 Gespräche selbstständig führen: 3 (Småprat: …, gjør du ikke?, Så kjekt! Det mener du ikke!, Apropos …: ein Gespräch lenken)
- B1 M28 Zusammenhängende Texte schreiben: 3 (Innledning, hoveddel, avslutning, Variert språk: lebendig erzählen, Tall og statistikk: en rapport)
- B1 M29 Umfassende Wiederholung: 3 (Wiederholung: Zeiten, Konjunktiv, Passiv, Wiederholung: Satzbau und Textbindung, Wiederholung: Wortschatz und Kommunikation B1)
- B1 M30 Abschlussprüfung B1: 3 (Abschlussprüfung B1: Lesen og lytting, Abschlussprüfung B1: Grammatikk og ordforråd, Abschlussprüfung B1: Skriving og muntlig)
- B2 M01 Komplexe grammatische Konstruktionen: 3 (Setninger i setninger: komplexe Satzgefüge, Uten å ha sett: erweiterte Infinitive, Det var hun som …: Spaltsätze)
- B2 M02 Wortstellung vertieft: 3 (Jo, nok, vel, ikke: Adverbien in Reihe, Jeg så ham ikke: Pronomen vor ikke, Det står en mann ute: Informationsstruktur)
- B2 M03 Stilistische Unterschiede der Zeitformen: 3 (Har skjedd eller skjedde? Zeiten in Nachrichten, Så kommer det en bjørn: lebendig erzählen, Det var hyggelig! Präteritum mit Gegenwartsbezug)
- B2 M04 Erweiterte Bedingungssätze: 3 (Kommer du, så kommer jeg: Bedingung ohne hvis, Med mindre, i tilfelle, forutsatt at, Hadde jeg lært det før … gemischte Zeitebenen)
- B2 M05 Modalität und Bedeutungsnuancen: 3 (Det kunne vært en idé: vorsichtig formulieren, Du må gjerne! Die vielen Gesichter von «må», Åpenbart, angivelig, muligens: Gewissheit abstufen)
- B2 M06 Partizipialkonstruktionen: 3 (Den nylig oppussede leiligheten, Smilende og syngende: das Präsenspartizip, Sett utenfra: Partizipialphrasen)
- B2 M07 Nominalisierung: 3 (Fra å bestemme til en beslutning, Klarspråk: Verben statt Substantive, Det å reise: Substantivierung)
- B2 M08 Fortgeschrittene Passivkonstruktionen: 3 (Det sies at …: unpersönliches Passiv, Få bilen reparert: etwas machen lassen, Er stengt eller blir stengt? Zustand und Vorgang)
- B2 M09 Synonyme und Bedeutungsnuancen: 3 (Se, kikke, stirre, glo, Stor, svær, diger: Adjektive abstufen, Jobb, arbeid, yrke, stilling)
- B2 M10 Antonyme und Mehrdeutigkeit: 3 (Lykkelig – ulykkelig: Gegensätze bilden, Ta, slå, holde: Verben mit vielen Bedeutungen, Rar, snill, gift: falsche Freunde)
- B2 M11 Idiomatische Ausdrücke: 3 (Is i magen: Redewendungen mit Körperteilen, Å være på bærtur: Bilder aus der Natur, Øvelse gjør mester: Sprichwörter)
- B2 M12 Umgangssprache: 3 (Altså, liksom, sånn: wie Norweger wirklich reden, Digg, sykt, chille: Jugendsprache, Har'kke tid, mvh: gesprochene Kurzformen und Chat)
- B2 M13 Formelles und informelles Register: 3 (Du, De eller dere? Anrede im Norwegischen, Få eller motta? Wörter in zwei Registern, Stilbrudd: den Ton treffen)
- B2 M14 Argumentation und Gegenargumentation: 3 (Påstand, begrunnelse, eksempel, Riktignok … men: Gegenargumente aufgreifen, Hersketeknikker og stråmenn)
- B2 M15 Diskussionen und Debatten: 3 (Ordet er ditt: eine Debatte leiten, Delvis enig: Standpunkte nuancieren, Hva mener du konkret? Nachfragen in Debatten)
- B2 M16 Informationen analysieren: 3 (Kildekritikk: Hvem sier hva – og hvorfor?, Fakta eller mening? Textsorten der Presse, Halvert og doblet: Zahlen deuten)
- B2 M17 Komplexe Texte verstehen: 3 (Lange setninger: den Kern finden, Førstnevnte og sistnevnte: Verweise im Text, Mellom linjene: Ironie und Andeutungen)
- B2 M18 Nachrichten und Interviews verstehen: 3 (Dagsrevyen: Nachrichtensprache verstehen, Hevder, innrømmer, avviser: Wer sagt was?, Svarte hun egentlig? Interviews verstehen)
- B2 M19 Politik und Gesellschaft: 3 (Storting og regjering: das politische System, Velferdsstaten: Rechte, Steuern, Gemeinschaft, Integrering: Nuanciert über Gruppen sprechen)
- B2 M20 Wirtschaft: 3 (Renten og kronekursen: Wirtschaftsnachrichten, Boliglån og budsjett: Privatfinanzen, Trepartssamarbeidet: Arbeitsleben und Unternehmen)
- B2 M21 Wissenschaft und Technik: 3 (Ny studie viser …: Forschung verstehen, Kunstig intelligens: Chancen und Risiken, Slik fungerer det: Prozesse beschreiben)
- B2 M22 Umwelt: 3 (Innen 2030: Klimaziele verstehen, Miljøvennlig og plastfri: Umweltwortschatz bilden, Vindkraft eller villmark? Interessen abwägen)
- B2 M23 Kultur und Kunst: 3 (Terningkast fem: Rezensionen lesen und schreiben, Ibsen, Munch og Fosse: Kulturgeschichte, Den traff meg: Eindrücke von Musik, Film und Serien)
- B2 M24 Psychologie und zwischenmenschliche Beziehungen: 3 (Flau, lettet, oppgitt: Gefühle präzise benennen, Psykisk helse: Einfühlsam sprechen, Jeg opplever at …: Konflikte konstruktiv lösen)
- B2 M25 Berufliche Kommunikation: 3 (Neste punkt på dagsorden: Besprechungen, Som dere ser av grafen: Präsentationen halten, Tilbakemeldinger: Feedback geben und annehmen)
- B2 M26 Verhandlungen und Konfliktlösung: 3 (Møtes på halvveien: Verhandeln, Jeg har krav på …: Reklamieren mit Rechten, Hva skal til?: Zwischen Streitenden vermitteln)
- B2 M27 Offizielle Briefe schreiben: 3 (Jeg viser til …: Briefe an Behörden, Jeg klager herved på vedtaket: Widerspruch einlegen, Jeg søker herved om …: Anträge stellen)
- B2 M28 Argumentative Essays schreiben: 3 (Innledning og problemstilling: den Essay eröffnen, Påstand, begrunnelse, belegg: Argumente aufbauen, Alt i alt: Schluss und sprachlicher Feinschliff)
- B2 M29 Zusammenfassen und Nacherzählen: 3 (Sammendrag: Sachtexte zusammenfassen, Hun sa at hun skulle komme dagen etter: Gespräche wiedergeben, Kort fortalt: Mündlich nacherzählen)
- B2 M30 Verschiedene Dialekte verstehen: 3 (Øst, vest, nord og Trøndelag: Dialektgruppen, Ka, kæm og kordan: Dialektwörter erkennen, Kjekk i Bergen, kjekk i Oslo: Dialekte im Alltag)
- B2 M31 Spontane gesprochene Sprache: 3 (Hva heter det igjen?: Umschreiben und sich korrigieren, Å ja? Sier du det?: Aktiv zuhören, Kaffe? – Gjerne.: Verkürzte Sätze im Gespräch)
- B2 M32 Typische Fehler korrigieren: 3 (Falske venner: Falsche Freunde Deutsch–Norwegisch, Ikke etter verbet?: Typische Grammatikfehler, Lammelår eller lamme lår?: Rechtschreibung)
- B2 M33 Umfassende Wiederholung: 3 (Wiederholung: Grammatik auf B2-Niveau, Wiederholung: Wortschatz, Register und Redewendungen, Wiederholung: Argumentieren, Texte und Gespräche)
- B2 M34 Abschlussprüfung B2: 3 (Abschlussprüfung B2: Lesing og lytting, Abschlussprüfung B2: Grammatikk og ordforråd, Abschlussprüfung B2: Skriving og muntlig)
- Einzigartige Wörter: 2453 · von Hand geschriebene Übungen: 7524 (28 Typen) · Audioaufnahmen: 18225
- Alle Module haben Lektionen; nichts ist gesperrt oder „In Vorbereitung“.

## Nächste Etappe

1. Alle Inhalte A1–B2 sind erstellt (103 Module, 333 Lektionen).
2. Offen, auf Wunsch: Audio komprimieren, um die App zu verkleinern; weitere Korrekturen nach Rückmeldung aus der Nutzung.

## Neu bauen

```
node tools/build.mjs                       # Inhalte prüfen, curriculum.json + stats.json schreiben
python3 tools/gen_audio.py                 # fehlende Aufnahmen erzeugen (Piper, Stimme no_NO-talesyntese-medium)
python3 tools/icon.py                      # Symbole
KEYSTORE=… android/build.sh                # APK
```
