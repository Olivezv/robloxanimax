"""Build free neural narration and a frame-accurate timeline from board/shots.json."""
import json, math, os, re, subprocess, sys, wave
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
BOARD = json.loads((ROOT / "board/shots.json").read_text(encoding="utf-8"))["shots"]
PROJECT = json.loads((ROOT / "project.json").read_text(encoding="utf-8"))
FPS, BPM, SR = int(PROJECT.get("fps", 24)), float(PROJECT.get("bpm", 120)), 48000
VOICE = os.environ.get("NARRATOR_VOICE", "en-US-AriaNeural")
RATE = os.environ.get("NARRATOR_RATE", "+0%")
AUDIO, TMP = ROOT / "audio", ROOT / "audio" / "generated"
TMP.mkdir(parents=True, exist_ok=True)

def run(args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def word_timing(text, first_frame, seconds):
    tokens = re.findall(r"\S+", text)
    weights = [max(2, len(re.sub(r"[^A-Za-z']", "", w))) for w in tokens]
    total, cursor, result = sum(weights), 0, []
    for word, weight in zip(tokens, weights):
        a = cursor / total * seconds
        cursor += weight
        b = cursor / total * seconds
        f = first_frame + round(a * FPS)
        e = first_frame + round(b * FPS)
        result.append({"word": word, "f": f, "e": max(f + 2, e), "p": 0})
    return result

shots, clips, frame = [], [], 1
for shot in BOARD:
    text = shot["vo"].strip()
    if not text:
        raise SystemExit(f"{shot['id']}: narration is empty")
    mp3, wav_path = TMP / f"{shot['id']}.mp3", TMP / f"{shot['id']}.wav"
    run([sys.executable, "-m", "edge_tts", "--voice", VOICE, "--rate", RATE, "--text", text, "--write-media", str(mp3)])
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(wav_path)])
    with wave.open(str(wav_path), "rb") as f:
        pcm, count = f.readframes(f.getnframes()), f.getnframes()
        if (f.getframerate(), f.getnchannels(), f.getsampwidth()) != (SR, 1, 2):
            raise SystemExit(f"Unexpected PCM format: {wav_path}")
    seconds = count / SR
    lead = .12
    audio_frame = frame + round(lead * FPS)
    beat_unit = max(1, round((30.0 / BPM) * FPS))
    n = max(6, math.ceil((seconds + lead + .9) * FPS / beat_unit) * beat_unit)
    end = frame + n - 1
    line = {
        "who": "narrator", "text": text, "t": lead, "dur": seconds,
        "wav": str(wav_path), "src": [0.0, seconds], "f0": audio_frame,
        "f1": audio_frame + max(1, round(seconds * FPS)) - 1,
        "words": word_timing(text, audio_frame, seconds)
    }
    shots.append({
        "id": shot["id"], "f0": frame, "f1": end, "n": n,
        "beats": round(n / beat_unit, 2), "look": shot.get("look", "amber"),
        "vo": text, "caption": shot.get("caption", ""), "lines": [line]
    })
    clips.append((audio_frame, pcm))
    frame = end + 1

black = round(.75 * FPS)
total = frame - 1 + black
sample_count = math.ceil(total * SR / FPS)
mix = bytearray(sample_count * 2)
for audio_frame, pcm in clips:
    offset = round((audio_frame - 1) * SR / FPS) * 2
    stop = min(len(mix), offset + len(pcm))
    mix[offset:stop] = pcm[:stop-offset]
AUDIO.mkdir(parents=True, exist_ok=True)
with wave.open(str(AUDIO / "vo.wav"), "wb") as out:
    out.setnchannels(1); out.setsampwidth(2); out.setframerate(SR); out.writeframes(mix)
timeline = {"fps": FPS, "bpm": BPM, "total": total, "black": black, "shots": shots}
(AUDIO / "timeline.json").write_text(json.dumps(timeline, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"BUILT {len(shots)} shots | {total/FPS:.1f}s | voice={VOICE}", flush=True)
for s in shots:
    print(f"SHOT {s['id']} frames={s['n']} seconds={s['n']/FPS:.2f} words={len(s['lines'][0]['words'])}", flush=True)
