# Aktualisiert den Abschnitt "Inhalte – erstellt" in PROJECT_STATUS.md aus curriculum.json und stats.json.
import json, os, re, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cur = json.load(open(f'{R}/content/curriculum.json')); st = json.load(open(f'{R}/content/stats.json'))
audio = len([f for f in os.listdir(f'{R}/audio') if f.endswith('.mp3')])
rows = ['| Niveau | Module gesamt | Module mit Lektionen | Lektionen |', '|---|---|---|---|']
mods = []
for lv in cur['levels']:
    done = [m for m in lv['modules'] if m['lessons']]
    rows.append(f"| {lv['id']} | {len(lv['modules'])} | {len(done)} | {sum(len(m['lessons']) for m in lv['modules'])} |")
    for m in done:
        mods.append(f"- {lv['id']} M{m['number']:02d} {m['title']}: {len(m['lessons'])} ({', '.join(l['title'] for l in m['lessons'])})")
sec = ('## Inhalte – erstellt\n\n' + '\n'.join(rows) + '\n\n' + '\n'.join(mods) +
       f"\n- Einzigartige Wörter: {st['uniqueWords']} · von Hand geschriebene Übungen: {st['handExercises']} ({st['exerciseTypesUsed']} Typen) · Audioaufnahmen: {audio}\n" +
       ("- Alle Module haben Lektionen; nichts ist gesperrt oder „In Vorbereitung“.\n\n" if all(m['lessons'] for lv in cur['levels'] for m in lv['modules'])
        else "- Module ohne Lektionen erscheinen als „In Vorbereitung“ – es gibt keine Platzhalter-Inhalte.\n\n"))
p = f'{R}/PROJECT_STATUS.md'; s = open(p).read()
s = re.sub(r'## Inhalte – erstellt\n.*?(?=## Nächste Etappe)', sec, s, flags=re.S)
s = re.sub(r'Stand: [0-9.]+', 'Stand: ' + datetime.date.today().strftime('%d.%m.%Y'), s)
s = re.sub(r'Alle [0-9 ]+ Texte der \d+ Lektionen', f"Alle {audio} Texte der {st['lessons']} Lektionen", s)
open(p, 'w').write(s)
