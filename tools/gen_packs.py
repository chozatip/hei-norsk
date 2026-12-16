# Erzeugt audio/pN.json: {slug: base64-mp3}. Braucht: pip install piper-tts, ffmpeg, Stimme no-talesyntese-medium.
import json, re, sys, subprocess, base64, os
from piper import PiperVoice, SynthesisConfig
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/piper/voice/no-talesyntese-medium.onnx'
v = PiperVoice.load(VOICE); SR = v.config.sample_rate
cfg = SynthesisConfig(length_scale=1.2, noise_scale=0.6, noise_w_scale=0.7)
def slug(s):
    s = s.lower().replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
# Gesprochene Formen, wo die Synthese buchstabengetreu liest
FIX = [(r'\b17\. mai\b', 'syttende mai'), (r'\b1814\b', 'atten fjorten'), (r'\b1905\b', 'nitten null fem'), (r'\bM\b', 'emm'),
       (r'\bgod morgen\b', 'go mårn'), (r'\bi morgen\b', 'i mårn'), (r'\bgod\b', 'go'), (r'\bog\b', 'å'),
       (r'\b(man|tirs|ons|tors|fre|lør|søn)dag\b', r'\1da'), (r'\bdet\b', 'de'), (r'\bmeg\b', 'mæi'), (r'\bdeg\b', 'dæi'),
       (r'\bseg\b', 'sæi'), (r'\bgodt\b', 'gått'), (r'\bselvfølgelig\b', 'sellfølgeli'), (r'\btid\b', 'ti'), (r'\bvondt\b', 'vunt'),
       (r'\bjeg\b', 'jæi')]
def prep(t):
    t = t.replace('…', ' ').strip()
    for a, b in FIX: t = re.sub(a, b, t, flags=re.I)
    return t
def pcm(text):
    return b''.join(c.audio_int16_bytes for c in v.synthesize(text, cfg))
def clip(t):
    # Jeder Teil zwischen Satzzeichen separat, mit kurzer Pause: nichts wird verschluckt
    parts = [p.strip() for p in re.split(r'(?<=[,.!?])\s+', prep(t)) if p.strip(' ,.!?')]
    sil = lambda s: b'\0\0' * int(SR * s)
    raw = sil(0.05)
    for i, p in enumerate(parts):
        raw += pcm(p) + sil(0.25 if p.endswith(',') else 0.4 if i < len(parts) - 1 else 0.15)
    mp3 = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                          '-af', 'loudnorm=I=-18:TP=-2', '-ar', '22050', '-b:a', '40k', '-f', 'mp3', '-'],
                         input=raw, capture_output=True, check=True).stdout
    return base64.b64encode(mp3).decode()
packs = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools', 'packs.js')], capture_output=True, text=True, check=True).stdout)
only = set(sys.argv[2:])
for name, texts in packs.items():
    if only and name not in only: continue
    out = {}
    for t in texts:
        k = slug(t)
        if k and k not in out: out[k] = clip(t)
    with open(os.path.join(ROOT, 'audio', name + '.json'), 'w') as f: json.dump(out, f, separators=(',', ':'))
    print(name, len(out), flush=True)
