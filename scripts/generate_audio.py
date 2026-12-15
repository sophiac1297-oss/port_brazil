"""Run from repository root after installing piper-tts and ffmpeg."""
import hashlib, json, subprocess, sys, tempfile
from pathlib import Path
from piper import PiperVoice
root = Path(__file__).resolve().parents[1]
model = Path(sys.argv[1]).resolve()
voice = PiperVoice.load(str(model))
js = (root / "data.js").read_text()
# Evaluate trusted local curriculum with Node, not arbitrary remote input.
rows = json.loads(subprocess.check_output(["node", "-e", js + "\nconsole.log(JSON.stringify(raw));"], text=True))
texts = sorted({t for s in rows for t in [s[2], s[5], *[w.split("=")[0] for w in s[4].split(";")]]})
out = root / "audio"
out.mkdir(exist_ok=True)
import wave
for t in texts:
    dest = out / (hashlib.sha256(t.encode()).hexdigest() + ".mp3")
    if dest.exists(): continue
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "speech.wav"
        with wave.open(str(wav), "wb") as f:
            voice.synthesize_wav(t, f)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-q:a", "4", str(dest)], check=True)
    print(dest.name, t[:60])
