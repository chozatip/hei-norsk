# Hei Norsk – Norwegisch für Anfänger (Prototyp v0.1)

Mobile-first Web-App ohne Server und ohne Build-Schritt. Oberfläche auf Deutsch, Lernsprache Norwegisch (Bokmål).

## Dateien
- `index.html` – Gerüst und Navigation
- `style.css` – Design (hell/dunkel, Telegram-Farbschema wird übernommen)
- `content.js` – alle Lerninhalte: 10 Lektionen (Oslo → Tromsø) und der Aussprache-Trainer. Neue Lektionen einfach hier ergänzen.
- `app.js` – App-Logik: Lektionen, Übungen, Karteikarten (Leitner-System), XP, Serie, Tagesziel

## Funktionen (v0.3)
- 40 Lektionen: A1 (1–10), A2 (11–25), B1 (26–40), Lektionen 11–40 in `content2.js`
- Flagge oben rechts, Farbschema auto / dunkel / hell
- Ton: je Lektion ein Paket `audio/pN.json` (base64-MP3), erzeugt mit `tools/gen_packs.py` (Pausen an Kommas, nichts wird verschluckt)

- Schlichtes, strenges Design: Monospace, keine Rundungen, ASCII-Elemente, keine Punkte/Serien/Abzeichen
- 10 Lektionen: Wortliste mit Ton, Aussprache-Notiz, Grammatik-Notiz, Beispielsätze; Lektionen 6–10 mit Dialog (abspielbar, Übersetzung ein/aus)
- Nur schriftliche Übungen: Deutsch → Norwegisch schreiben, Diktat, Lückentext, Dialogzeilen übersetzen; Tasten für æ ø å; tolerant bei ae/oe/aa und einzelnen Tippfehlern (mit Hinweis); falsche Aufgaben kommen am Ende erneut
- Karteikarten: Deutsch sehen, Norwegisch tippen (Leitner-Abstände 1–60 Tage)
- Android-Zurück-Taste und Telegram-Zurück-Taste werden unterstützt

## Lokal starten
Beliebigen statischen Server im Ordner starten, z. B. `python3 -m http.server 8000`, dann http://localhost:8000 öffnen.

## Als Telegram Mini App
Die App erkennt automatisch, wenn sie in Telegram läuft (`tgWebAppData` in der URL), lädt dann
`https://telegram.org/js/telegram-web-app.js` und nutzt: `ready()`, `expand()`, Farbschema (hell/dunkel),
Telegram-Zurück-Taste in Lektionen, haptisches Feedback.

Schritte:
1. Ordner auf einem HTTPS-Host veröffentlichen (z. B. GitHub Pages, Netlify, Cloudflare Pages).
2. In Telegram bei @BotFather einen Bot anlegen (`/newbot`), dann `/newapp` und die HTTPS-URL angeben
   (oder `/setmenubutton`, um die App über den Menü-Knopf des Bots zu öffnen).

## Nächste Schritte (Ideen)
- Optional: Aufnahmen von Muttersprachlern statt synthetischer Stimme
- Fortschritt über `Telegram.WebApp.CloudStorage` geräteübergreifend speichern (Store-Objekt in `app.js` austauschen)
- Sprechübungen mit Aussprache-Bewertung, mehr Lektionen, kleine Dialoge/Geschichten

## Android-App (APK)
- Fertige Datei: `release/HeiNorsk-0.3.apk` (Testversion, mit `android/debug.keystore` signiert, Passwort `android`; immer denselben Schlüssel verwenden, damit Updates installierbar bleiben, nicht für den Play Store)
- Quellcode der Android-Hülle: `android/` (WebView, lädt die Web-App inkl. Audio offline aus den App-Daten; Zurück-Taste führt in der App zurück)
- Neu bauen: `android/build.sh` (benötigt die Ubuntu-Pakete android-sdk-build-tools, android-sdk-platform-23, dalvik-exchange, apksigner, zipalign)
