# Erzeugt audio/<hash>.mp3 für jeden norwegischen Text des Kurses (Piper TTS, Stimme no_NO talesyntese, ostnorwegisch).
# Voraussetzungen: pip install piper-tts; ffmpeg; Stimme no-talesyntese-medium.onnx
# Aufruf: python3 tools/gen_audio.py [STIMME.onnx] [--prune] [--force]
#
# Jeder Teilsatz (an . , ! ? : getrennt) wird einzeln synthetisiert und mit Pause verbunden,
# damit nichts verschluckt wird. Danach wird jede Datei geprüft: Dauer muss zur Wortzahl passen.
import json, re, sys, subprocess, os
import numpy as np
from piper import PiperVoice, SynthesisConfig

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'audio')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
VOICE = args[0] if args else '/tmp/piper/voice/no-talesyntese-medium.onnx'
PRUNE = '--prune' in sys.argv
FORCE = '--force' in sys.argv

def norm(t):
    import unicodedata
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t)).strip()

def fnv(t):
    h = 0x811c9dc5
    for b in norm(t).encode('utf-8'):
        h ^= b
        h = (h * 0x01000193) & 0xffffffff
    return '%08x' % h

# Ausspracheschreibung, wo die Synthese buchstabengetreu liest (ostnorwegische Standardaussprache)
FIX = [(r'\bgod morgen\b', 'go mårn'), (r'\bi morgen\b', 'i mårn'), (r'\bmorgen\b', 'mårn'), (r'\bgod\b', 'go'), (r'\bgodt\b', 'gått'),
       (r'\bog\b', 'å'), (r'\bmeg\b', 'mæi'), (r'\bdeg\b', 'dæi'), (r'\bseg\b', 'sæi'),
       (r'\b(man|tirs|ons|tors|fre|lør|søn)dag\b', r'\1da'), (r'\bselvfølgelig\b', 'sellfølgeli'), (r'\btid\b', 'ti'),
       (r'\bvondt\b', 'vunt'), (r'\bvær så god\b', 'værsågo')]
def prep(t):
    t = t.replace('…', '.').replace('–', ',').replace('«', '').replace('»', '').strip()
    for a, b in FIX:
        t = re.sub(a, b, t, flags=re.I)
    return t

v = PiperVoice.load(VOICE)
SR = v.config.sample_rate
cfg = SynthesisConfig(length_scale=1.1, noise_scale=0.6, noise_w_scale=0.7)

def pcm(text):
    return b''.join(c.audio_int16_bytes for c in v.synthesize(text, cfg))

def synth(text):
    parts = [p.strip() for p in re.split(r'(?<=[,.!?:;])\s+', prep(text)) if p.strip(' ,.!?:;')]
    sil = lambda s: b'\0\0' * int(SR * s)
    raw = sil(0.06)
    for i, p in enumerate(parts):
        raw += pcm(p) + sil(0.22 if p.endswith(',') else 0.45 if i < len(parts) - 1 else 0.18)
    return raw

def to_mp3(raw, path):
    # Spitzenwert-Normalisierung (loudnorm + LAME stürzt bei manchen kurzen Clips ab)
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    peak = float(np.abs(a).max()) or 1.0
    a = np.clip(a * (0.89 * 32767 / peak), -32767, 32767).astype(np.int16)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    '-ac', '1', '-b:a', '48k', path], input=a.tobytes(), check=True)

def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

texts = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools', 'build.mjs'), '--texts'], capture_output=True, text=True, check=True).stdout)
os.makedirs(OUT, exist_ok=True)
want = {}
for t in texts:
    k = fnv(t)
    if k in want and norm(want[k]) != norm(t):
        print('KOLLISION', k, want[k], '|', t); sys.exit(1)
    want[k] = t

# bekannte Längen aus dem letzten Lauf wiederverwenden (ffprobe auf >10 000 Dateien ist langsam)
old = {}
try:
    with open(os.path.join(OUT, 'index.json')) as f:
        old = {k: v[1] for k, v in json.load(f).items() if norm(v[0]) == norm(want.get(k, ''))}
except (OSError, ValueError):
    pass

made = 0; bad = []; fresh = set()
for k, t in want.items():
    path = os.path.join(OUT, k + '.mp3')
    if os.path.exists(path) and not FORCE:
        continue
    raw = synth(t)
    to_mp3(raw, path)
    fresh.add(k)
    made += 1
    if made % 50 == 0: print(made, 'neu', flush=True)

# Prüfung: jede Aufnahme muss zur Länge des Textes passen (Schutz gegen abgeschnittene Aufnahmen)
manifest = {}
for k, t in want.items():
    path = os.path.join(OUT, k + '.mp3')
    d = old[k] if (k in old and k not in fresh and not FORCE) else duration(path)
    words = len(re.findall(r"[\wæøåÆØÅ]+", t))
    syll = len(re.findall(r'[aeiouyæøå]+', t.lower()))
    manifest[k] = round(d, 2)
    if d < 0.12 * syll + 0.25 or (words >= 3 and d < 0.19 * words):
        bad.append((k, t, d))
with open(os.path.join(OUT, 'index.json'), 'w') as f:
    json.dump({k: [want[k], manifest[k]] for k in sorted(want)}, f, ensure_ascii=False, separators=(',', ':'))

if PRUNE:
    for fn in os.listdir(OUT):
        if fn.endswith('.mp3') and fn[:-4] not in want:
            os.remove(os.path.join(OUT, fn))
print(f'{len(want)} Texte, {made} neu erzeugt, {len(bad)} verdächtig kurz')
for b in bad: print('ZU KURZ:', b)
