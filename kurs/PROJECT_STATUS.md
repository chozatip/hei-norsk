# PROJECT_STATUS – Norsk (Deutsch → Norwegisch Bokmål, A1–B2)

Stand: 16.12.2026 · Version 1.0-a1 · Ordner `kurs/` (die alte App im Hauptordner ist unverändert)

Abweichung von der Spezifikation (gewollt): Oberflächen- und Erklärungssprache ist **Deutsch** statt Russisch.

## Umgesetzt (Funktionen)

- Aufbau Niveau → Modul → Lektion; jede Lektion: Ziele, Theorie, Wortschatz, Beispiele, Dialoge, Übungen, Hören, eigene Produktion, Lernkontrolle, Zusammenfassung. Fortsetzen an der letzten Stelle, Lesezeichen.
- Design nach dem Mockup (Start „Mein Lernen“, Lektionsansicht mit Phrasenkarte, Hörverstehen mit Sprechblasen und Übersetzungsschalter), hell/dunkel, drei Textgrößen.
- Wortschatz mit vollständigen Formen (Substantive: Genus + 4 Formen; Verben: Infinitiv, Präsens, Präteritum, Perfekt; Adjektive: m/f, n, Plural), Audio, Beispielsatz, Merkliste.
- 30 Übungstypen in der Engine (Auswahl, Eingabe, Satzbau, Lücken, Diktat, Hören, Lesen, Dialog fortsetzen/aufbauen, offene Aufgaben, Sprechen mit Aufnahme …). In den A1-Lektionen werden derzeit 24 Typen von Hand verwendet, dazu automatisch erzeugte Drills (Übersetzung, Artikel, Substantivformen, Verbformen, Hören).
- Antwortprüfung: eigene Antwort, richtige Antwort, markierter Fehler, Fehlerart (Rechtschreibung, Grammatik, Wortstellung, Wortwahl, Form, Bedeutung, æ/ø/å), Regel mit Link, Zusatzbeispiel. Mehrere richtige Varianten; Großschreibung am Anfang und Schlusspunkt egal; æ ø å ≠ a o. Bildschirmtasten Æ Ø Å.
- Offene Aufgaben ohne KI: Musterantwort, Kriterien zum Abhaken, Selbsteinschätzung.
- Audio: nb-NO, Männerstimme als fertige Aufnahmen (Piper TTS, Stimme „talesyntese“), Frauenstimme = Systemstimme des Geräts (z. B. „Nora“ auf dem iPhone); Tempo 1 / 0,75 / 0,5; Wiederholen; Transkript und Übersetzung ein/aus; eigene Aufnahme und Vergleich mit dem Original. **Keine** automatische Aussprachebewertung (bewusst – keine echte Prüfung möglich).
  Alle 1 086 Texte der 22 Lektionen sind vertont; jede Aufnahme wurde auf vollständige Länge geprüft (0 auffällig kurz).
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
| A1 | 15 | 4 (M01–M04) | 22 |
| A2 | 24 | 0 | 0 |
| B1 | 30 | 0 | 0 |
| B2 | 34 | 0 | 0 |

- A1 M01 Alphabet und Aussprache: 7 Lektionen (Alphabet, Æ Ø Å, Vokallänge, Diphthonge, kj/skj/sj/ng, stumme Buchstaben, Betonung/Tonem)
- A1 M02 Erste Wörter und Ausdrücke: 5 (Begrüßen, Verabschieden, Danken/Entschuldigen, Höflich bitten, Kennenlernen)
- A1 M03 Personalpronomen und erste Verben: 5 (Pronomen, å være, å ha, Präsens, Aussagesätze)
- A1 M04 Satzbau: 5 (Satzglieder, V2-Regel, Verneinung ikke, Ja/Nein-Fragen, Fragewörter)
- Einzigartige Wörter: 248 · von Hand geschriebene Übungen: 381 (24 Typen) · Audioaufnahmen: 1 086
- Module ohne Lektionen erscheinen als „In Vorbereitung“ – es gibt keine Platzhalter-Inhalte.

## Nächste Etappe

1. A1 M05–M15 (Substantive, Zahlen, Zeit, Familie, Essen, Wohnen, Stadt, Alltag, Adjektive, Präteritum/Perfekt-Einstieg, Wiederholung) – Regel-IDs `A1-gender` und `A1-definite` werden in M05 definiert.
2. A1-Niveautest mit eigenen Prüfungsaufgaben (derzeit aus den Lektionsübungen zusammengestellt).
3. Danach A2 Modul für Modul.

## Neu bauen

```
node tools/build.mjs                       # Inhalte prüfen, curriculum.json + stats.json schreiben
python3 tools/gen_audio.py                 # fehlende Aufnahmen erzeugen (Piper, Stimme no_NO-talesyntese-medium)
python3 tools/icon.py                      # Symbole
KEYSTORE=… android/build.sh                # APK
```
