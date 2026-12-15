"""Voice-over (English by default: Nixon) for one Short, line by line, with ElevenLabs (word timings included).

    ELEVEN_API_KEY=... python3 tts_eleven.py --project <dir> [--voice ID] [--model eleven_v4]
    ELEVEN_API_KEY=... python3 tts_eleven.py --project <dir> --lang hi      # Hindi "Bunty" -> <dir>/hi/audio/...

--lang hi reads each line's "spoken_hi" (Devanagari, what is voiced) and "text_hi" (Roman Hindi, the caption)
and writes the same files under <dir>/hi/audio/ (word times are Roman words spread over the spoken ones).
Exit 6 = the Hindi voice failed (the run goes on in English only). Then run tools/dual_sync.py.

Default voice: Nixon (since 2026-12-16; Jon before). If a voice is missing from the account it falls back
Nixon -> Mike -> Jon -> James -> Michael -> George (premade); George is also used if the plan refuses library voices.
Older Urdu voices (Aizaz clone, Saira) still work with --voice.

Reads <project>/script.json (takes -> lines with "spoken"), writes:
  audio/lines/segNN.wav       one trimmed clip per line (48 kHz mono)
  audio/segments.json         what build_narration.py expects
  audio/word_times.json       {line_id: [{"w": word, "t": seconds from clip start}]}
Then run the skill's build_narration.py --project <dir>.
"""
import argparse, base64, json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.request, wave

import numpy as np

NIXON = "x0zyVzEOyBsW5ZIYSbLe"      # Nixon - warm, natural male storyteller; channel voice since 2026-12-16 (Aizaz's pick)
MIKE = "sEvGe9OwdHzYMnAxOHZM"       # Mike Mills - natural American male (first fallback)
JON = "MFZUKuGQUsGJPQjTS4wC"        # Jon - Warm & Grounded Storyteller (English, male, hyper-real); default 2026-11-30 → 12-15
JAMES = "EkK5I93UQWFDigLMpZcX"      # James - Husky, Engaging and Bold (English alternative)
MICHAEL = "uju3wxzG5OhpWcoi3SMy"    # Michael C. Vincent - Confident, Expressive (English alternative)
AIZAZ = "s4UUaKxuBYSzNp8rr3tk"      # Aizaz - the channel owner's own cloned Urdu voice (male); default since 2026-11-27
SAIRA = "hA0RyxVmITMttngSpcOF"      # Saira - Rich, Poetic Urdu Storyteller (needs a paid plan via API)
FALLBACK = "JBFqnCBsd6RMkjVDRZzb"   # George (premade; works on the free plan)
BUNTY = "FZkK3TvQ0pjyDmT8fzIW"      # Bunty - "Reel Perfect Voice" (Hindi, male) - TikTok/Instagram version (Aizaz 2026-12-16)
SR = 48000


VOICE_SETTINGS = {"stability": 0.3, "similarity_boost": 0.8, "style": 0.5, "use_speaker_boost": True, "speed": 1.06}  # expressive: audio tags work


def tts(key, voice, model, text, prev_text=None, next_text=None):
    body = {"text": text, "model_id": model, "voice_settings": VOICE_SETTINGS}
    if prev_text: body["previous_text"] = prev_text
    if next_text: body["next_text"] = next_text
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128"
    for attempt in range(4):
        req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e:
            msg = e.read()[:400].decode("utf8", "replace")
            if e.code in (400, 422) and ("previous_text" in body or "next_text" in body):
                body.pop("previous_text", None); body.pop("next_text", None); continue
            if e.code in (402, 401):
                raise RuntimeError(f"ELEVEN {e.code}: {msg}")
            if attempt == 3:
                raise RuntimeError(f"ELEVEN {e.code}: {msg}")
        except urllib.error.URLError:
            if attempt == 3: raise
        time.sleep(3 * (attempt + 1))


def decode(mp3_bytes):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"],
                       input=mp3_bytes, capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def trim(a, thr_db=-46, pad=0.04):
    hop = int(0.01 * SR); thr = 10 ** (thr_db / 20)
    env = np.array([np.abs(a[k:k + hop]).max() for k in range(0, len(a), hop)]) if len(a) else np.zeros(1)
    on = np.where(env > thr)[0]
    if len(on) == 0: return a, 0.0
    i0 = max(0, on[0] * hop - int(pad * SR)); i1 = min(len(a), (on[-1] + 1) * hop + int(pad * SR))
    c = a[i0:i1].copy(); f = int(0.008 * SR)
    c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    return c, i0 / SR


def strip_tags(t):
    return " ".join(re.sub(r"\[[^\]]*\]", " ", t).split())


def roman_times(dev, roman):
    """Roman caption words spread over the spoken Devanagari word start times, by position"""
    rw = strip_tags(roman).split(); n = len(dev)
    if not n: return []
    out = []
    for j, w in enumerate(rw):
        pos = j * n / len(rw); k = int(pos)
        nxt = dev[k + 1]["t"] if k + 1 < n else dev[k]["t"] + 0.35
        out.append({"w": w, "t": round(dev[k]["t"] + (pos - k) * (nxt - dev[k]["t"]), 3)})
    return out


def word_times(text, alignment, offset):
    chars = alignment["characters"]; starts = alignment["character_start_times_seconds"]
    out, i, cur, t0, tag = [], 0, "", None, False
    for ch, st in zip(chars, starts):
        if ch == "[": tag = True; continue          # audio tags like [whispers] are acted, not spoken: skip them
        if tag:
            tag = ch != "]"; continue
        if ch.isspace():
            if cur: out.append({"w": cur, "t": round(max(0.0, t0 - offset), 3)})
            cur, t0 = "", None
        else:
            if t0 is None: t0 = st
            cur += ch
    if cur: out.append({"w": cur, "t": round(max(0.0, t0 - offset), 3)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--voice", default=None)
    ap.add_argument("--model", default="eleven_v4")
    ap.add_argument("--lang", default="en", choices=["en", "hi"])
    a = ap.parse_args()
    key = os.environ.get("ELEVEN_API_KEY") or sys.exit("set ELEVEN_API_KEY")
    hi = a.lang == "hi"
    root = pathlib.Path(a.project)
    proj = root / "hi" if hi else root
    script = json.load(open(root / "script.json"))
    (proj / "audio/lines").mkdir(parents=True, exist_ok=True)
    flat = [(take["take"], l, li == len(take["lines"]) - 1) for take in script["takes"] for li, l in enumerate(take["lines"])]
    SPK, CAP = ("spoken_hi", "text_hi") if hi else ("spoken", "text")
    if hi and not all(l.get(SPK) and l.get(CAP) for _, l, _ in flat):
        sys.exit("--lang hi needs spoken_hi + text_hi on every line")
    voice = a.voice or (BUNTY if hi else NIXON)
    segs, wt = [], {}
    for k, (take, l, last) in enumerate(flat):
        prev_t = strip_tags(flat[k - 1][1][SPK]) if k else None
        next_t = strip_tags(flat[k + 1][1][SPK]) if k + 1 < len(flat) else None
        try:
            d = tts(key, voice, a.model, l[SPK], prev_t, next_t)
        except RuntimeError as e:
            if hi:
                print(f"Hindi voice failed: {e}", file=sys.stderr); sys.exit(6)
            nxt = {NIXON: MIKE, MIKE: JON, JON: JAMES, JAMES: MICHAEL, MICHAEL: FALLBACK, AIZAZ: SAIRA}.get(voice)
            if nxt and ("404" in str(e) or "voice_not_found" in str(e)):
                print(f"voice {voice} not found on this account -> falling back to {nxt}", file=sys.stderr)
                return main_with_voice(a, nxt)
            if "402" in str(e) and voice != FALLBACK:
                print("paid voice refused on this plan -> falling back to premade voice for the whole Short", file=sys.stderr)
                voice = FALLBACK
                return main_with_voice(a, voice)
            raise
        audio = decode(base64.b64decode(d["audio_base64"]))
        clip, off = trim(audio)
        with wave.open(str(proj / f"audio/lines/seg{l['id']:02d}.wav"), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(clip, -1, 1) * 32767).astype(np.int16).tobytes())
        w = word_times(l[SPK], d["alignment"], off)
        wt[str(l["id"])] = roman_times(w, l[CAP]) if hi else w
        gap = l.get("gap_after", 0.35 if k == 0 else (0.3 if last else 0.18))
        # "vo" = the words the captions show: never the [audio tags] (they are acted, not spoken)
        segs.append({"id": l["id"], "scene": take, "caption": l[CAP], "vo": strip_tags(l[CAP]) if hi else strip_tags(l["spoken"]), "gap_after": gap})
        print(f"line {l['id']}: {len(clip) / SR:.2f}s")
    json.dump({"segments": segs}, open(proj / "audio/segments.json", "w"), ensure_ascii=False, indent=1)
    json.dump(wt, open(proj / "audio/word_times.json", "w"), ensure_ascii=False, indent=0)
    json.dump({"voice": voice, "model": a.model}, open(proj / "audio/voice_used.json", "w"))


def main_with_voice(a, voice):
    sys.argv = [sys.argv[0], "--project", a.project, "--voice", voice, "--model", a.model, "--lang", a.lang]
    return main()


if __name__ == "__main__":
    main()
