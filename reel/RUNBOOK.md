# EZOXIFY REEL SHORTS — runbook (English only, since 2026-12-22)

Aizaz's brief (2026-12-22, after studying a 19M-view reel frame by frame): flat **2D cartoon characters in a realistic
3D world**, reel-paced camera (a new shot every ~1.5 s), reel captions, a natural voice, real lip-sync, a properly
researched topic told as a **story with stakes**. ENGLISH ONLY on YouTube, TikTok and Instagram (no Hindi version).
Pilot: `reel/stories/2026-12-22-taipei101-damper.json` (Taipei 101's 660-ton ball) — copy its structure.

## 0. Setup (~3 min)
```bash
R=/home/claude/ezox-howitworks-shorts      # or your clone
(cd $R/reel/engine && npm install --no-audit --no-fund --ignore-scripts --silent)
pip install --break-system-packages -q soundfile opencv-python-headless numpy kokoro-onnx
pip install --break-system-packages -q "earshot @ git+https://github.com/Leonxlnx/earshot"
# CC0 assets from Poly Haven (polyhaven.com) -> reel/engine/assets/ (git-ignored, ~120 MB)
python3 $R/reel/fetch_assets.py hdri:kloofendal_48d_partly_cloudy_puresky:2k hdri:entrance_hall:1k \
  tex:clean_asphalt:1k tex:concrete_floor_02:1k tex:brushed_concrete:1k tex:laminate_floor_02:1k tex:metal_plate:1k \
  tex:concrete_pavement:1k tex:rectangular_facade_tiles:1k model:metal_office_desk:1k model:desk_lamp_arm_01:1k \
  model:office_notepads:1k model:potted_plant_01:1k model:hanging_industrial_lamp:1k model:street_lamp_01:1k \
  model:modular_street_seating:1k model:modern_arm_chair_01:1k
P=/home/claude/run/proj; mkdir -p $P
```
Never use Poly Haven trees (1.6 M triangles each — the engine has cheap stylised trees). Search more assets with
`curl -s "https://api.polyhaven.com/assets?t=models"` (also `t=textures`, `t=hdris`) and add them to the fetch line.

## 1. Topic + research (the story is 80% of the views)
- Reel formula (from the 19M reel): a **strange real thing** in frame 1 (pipe with 1,000 loops / a 660-ton ball in a
  tower) → "On purpose." → stakes (prize, danger, deadline) → the obvious fix (a character says it) → the "crazy"
  fix (another character says it) → the test (storm/race/disaster) → the payoff with a number → a smug one-liner
  → loop back to the first shot. 50–65 s is fine when every 1.5 s shows something new.
- Best topic type: **"why is this real thing built so weirdly?"** (engineering/nature secrets with a visible object):
  expansion loops in pipelines, the Taipei 101 damper, why plane windows are round, Panama canal locks, the Leaning
  Tower fix, the Falkirk Wheel, the Thames Barrier, the Tacoma Narrows bridge (no deaths of people — skip gore).
- 2–3 web searches + open the pages (web-fetch agent); every number on screen must be in a source. Dialogue lines are
  a dramatisation by unnamed cartoon characters — never put words in a real person's mouth.

## 2. Story file → `$P/story.json`
```json
{"title": "≤60 chars + 1 emoji + #shorts", "description": "2 lines + 1 easy question", "tags": [...],
 "voice": "iP95p4xoKVk53GoZ742B",
 "lines": [ {"say": "Engineers hung a 660-ton steel ball inside a skyscraper.", "shots": [{"w": 0, ...}, {"w": 3, ...}]},
            {"say": "Just pile on more steel!", "speaker": "boss", "shots": [...]} ]}
```
- `say` = exactly what is spoken (digits fine: "660-ton", "40%"); captions are made from it automatically (1–3 words).
- `speaker` (optional) = a character id; that line is voiced by the character's own voice AND drives its lip-sync.
  Cast voices (ElevenLabs premade): boss = Bill, eng = Liam, kid = Laura, worker = Jessica (`cast_voices` to change).
- 2–3 character lines per video (short, punchy, funny) — they make it a story instead of a lecture.
- `shots[].w` = the word of that line where the cut happens. Aim for a new shot every 1.2–2 s (35–40 shots / minute).
- Voice = natural storyteller, not drama and not flat (Aizaz): eleven_multilingual_v2, stability 0.4 (natural ups and
  downs), style 0.3, speed 1.05, NO audio tags; punctuation does the acting ("?" lifts, "!" punches, short sentences =
  pace). `tighten()` cuts any pause longer than 0.3 s. Each line is generated with its neighbours as context.

## 3. Shots (engine keys)
- `set`: `city` (real-scale city, Taipei 101 at the origin, plaza "stage" for characters around angle 2.16 rad,
  e.g. a character at [-27.7,0,41.6]), `office` (top-floor office, local coords: desk top y=0.79 at z=-2.4, windows
  at z=-6), `damper` (atrium, ball centre at 0, balcony floor y=-1 on the -z side r 8.2–12.4, room floor y=-7),
  `xray` (city + see-through tower top showing the ball). New topic = new set: add a `buildXxx()` group in
  engine.js with PBR textures + Poly Haven models + a few procedural pieces, register it in `groups` and `SETVIS`.
- `env`: `day` | `storm` (dark, rain) | `interior` | `office`. `trans`: `dip` (dip to black, for the "But…/Then…"
  turn) or `flash` (one big reveal).
- `cam`: `{"from":[x,y,z], "to":[...], "look":[...], "look_to":[...], "fov": 35-55, "ease": "inout|out|lin",
  "dof": {"aperture": 0.0005}, "roll": deg, "roll_to": deg}` or `{"orbit": {"c":[...], "r":, "a0":, "a1":, "h":, "h_to":}}`.
  Every shot MOVES (push, pull, crane, orbit, drone fly-by). Handheld wobble is automatic.
- `chars`: `{"id","look": "eng|boss|worker|kid|you","pos":[x,y,z],"pose","expr","mouth","hold": "cup|phone|clipboard",
  "at": s, "to_pose", "to_expr", "walk_to": [x,z], "sway": [amp, speed]}`. Poses: idle point wave cheer shrug hold
  present scared hips phone think talk. Expressions: normal happy smug shock worried sick closed angry.
- `fx`: `rain`, `wind`, `sway: [amp, speed, end_scale]` (tower), `ball: [angle, speed]`, `build` (plates stack),
  `beams`/`beams_drop`, `quake`, `shake`, `office_sway`, `spill`, `nolamp`, `marks`,
  `clean: 1` = **highlight mode**: every other building turns clean white so the hero building pops (Aizaz's favourite
  look — use it on every "this building/object" explainer shot),
  `xray: {"fade": [t0, t1]}` = the hero's walls fade to glass between t0 and t1 s, inner floors + the hidden object appear,
  `measure: {"x","z","top": 508, "grow": [t0, t1], "unit": "m"}` = a yellow line that grows from the ground with a live
  counter ("0 m" → "508 m"); pair it with a `keys` camera that climbs ground → top → pulls back.
- `cam.keys`: `[{"t":0,"pos":[..],"look":[..],"fov":42}, {"t":0.62,...}, {"t":1,...}]` = one continuous move through
  several points (each segment eases) — use for reveals ("start at the base, rise to the top, then zoom out").
- `trans`: `zoom` (punch-in out of the old shot, settle into the new — the default "scene change" look), `dip` (turn
  of the story), `flash` (one big reveal), none = hard cut. Use a mix: mostly cuts + 4–6 zooms + 1 dip + 1 flash.
- `set: "studio"` = a clean seamless light-grey cyclorama (any topic): put props/characters there for cut-away
  explanations (what's inside, how it moves) when the real location would be cluttered.
- **Portrait framing rules (learned the hard way):** the visible half-width is `dist × tan(fov/2) × 0.5625` — at 3 m and
  fov 40 that is only 0.6 m, so characters must stand within ±0.5 m of the look line. Captions sit at 65 % of the
  height: for a close-up put the camera at head-height − 1.1 m and look 0.3 m BELOW the head so the face is in the top
  third (office: cam y≈1.15, look y≈0.92; balcony: cam y≈0.05, look y≈-0.12). Check what is behind the camera
  (podium box x −15…95, z −30…50; the TAIPEI 101 sign at z 34) — a camera inside a box gives a black/wall frame.

## 3b. Clean, professional look (Aizaz 2026-12-22: "gandi / mixed — I can't tell what is what")
- ONE subject per shot, readable in 0.5 s: hero object big and centred, background calmer (clean mode, DOF, sky).
- No clutter in front of the subject (cables, rods, signs, trees between camera and subject).
- Grain is off, vignette light, bloom low — keep it that way. Prefer day light; storm only for the storm beat.
- Every number appears ON the picture (measure line, label, counter), not just in the voice.

## 3c. Testing — never render the whole video to test (Aizaz's rule)
1. `--stills` (one frame per shot) → look, fix.  2. `--check` (3 frames per shot + automatic tests: head cut by the
frame, character hidden behind something, caption over a face, tiny character, black/flat frame, shot < 0.5 s) →
fix until it prints `CHECK OK`.  3. `--preview A-B` renders at most 10 s with voice for motion/transition tests (only
the parts that move in new ways).  4. Only then the full render, ONCE.

## 4. Commands
```bash
export ELEVEN_API_KEY=...                     # env only, never in a file
python3 $R/reel/make_reel.py --project $P --voice      # per-line TTS (cached in $P/audio/lines), word timings, lip-sync, spec.json
python3 $R/reel/make_reel.py --project $P --stills     # one still per shot -> $P/out/contact.jpg  (~2 min)
python3 $R/reel/make_reel.py --project $P --build --stills --only 4,19   # after editing shots (no new TTS)
python3 $R/reel/make_reel.py --project $P --check      # automatic test of every shot (must say CHECK OK)
python3 $R/reel/make_reel.py --project $P --preview 12-20   # <=10 s motion test with voice -> out/preview.mp4
SPEC=$P/spec.json nohup node $R/reel/engine/render.mjs video $P/out/silent.mp4 30 > $P/render.log 2>&1 &   # ~3.4 s/frame
python3 $R/reel/make_reel.py --project $P --mix        # music + earshot sfx + voice -> $P/out/short.mp4
python3 $R/reel/make_reel.py --project $P --thumb 0.6  # clean frame for the thumbnail
```
Look at the whole contact sheet, fix every shot that is cut, blocked, too close or has a caption over a face, and
re-check only those. Then render (a 60 s video ≈ 1.5 h — wait with long sleeps, read `grep frame render.log | tail -1`).
If ElevenLabs fails (401/402 payment): `--kokoro` makes a free voice (Kokoro-82M, voice `am_michael`) — say so.

## 5. Publish (English everywhere)
Branch `media-toon` (commit-pinned raw URLs), YouTube `upload_video` with short.mp4 (category 27 Education, en),
TikTok + Instagram Reel via Buffer with the SAME English short.mp4 and an English caption
(hook line + blank line + question + `#howitworks #engineering #science #fyp|#reels #EZOXIFY`). Log to toon/log.json with
`"shape": "reel", "style": "reel2d3d", "tiktok_lang": "en"`, save story.json as `reel/stories/<date>-<slug>.json`.
