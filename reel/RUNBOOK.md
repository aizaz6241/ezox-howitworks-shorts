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
# only for the Pisa sets / night env: hdri:qwantani_moonrise_puresky:2k tex:marble_01:1k tex:leafy_grass:1k tex:clay_roof_tiles_02:1k
#   tex:brown_mud_dry:1k tex:dirt:1k tex:excavated_soil_wall:1k tex:clay_floor_001:1k
```
Never use Poly Haven trees (1.6 M triangles each — the engine has cheap stylised trees). Search more assets with
`curl -s "https://api.polyhaven.com/assets?t=models"` (also `t=textures`, `t=hdris`) and add them to the fetch line.

## 1. Topic + research (the story is 80% of the views)
- Reel formula (from the 19M reel): a **strange real thing** in frame 1 (pipe with 1,000 loops / a 660-ton ball in a
  tower) → "On purpose." → stakes (prize, danger, deadline) → the obvious fix (a character says it) → the "crazy"
  fix (another character says it) → the test (storm/race/disaster) → the payoff with a number → a smug one-liner
  → loop back to the first shot. 50–65 s is fine when every 1.5 s shows something new.
- **Channel niche (Aizaz, 2026-12-22): "the hidden reason behind real things"** — so YouTube learns who the channel is
  for. Rotate ONLY these 3 lanes (log `"bucket"` as the lane name; never the same lane twice in a row):
  1. `engineering` — why a famous structure/machine is built so weirdly (pipeline expansion loops, the Taipei 101
     damper, round plane windows, Panama canal locks, the Leaning Tower fix, the Falkirk Wheel, the Thames Barrier).
  2. `nature` — how nature or space solves an extreme problem, told as "built like this" (giraffe blood pressure,
     the bombardier beetle, why the Moon always shows one face, honeycomb hexagons).
  3. `inventions` — the true accident/fix/rivalry behind an everyday thing (the microwave and the chocolate bar,
     why the QWERTY keyboard, the black box recorder) — no gore, no politics, no living private people.
- **Pick the BEST topic, not the first one:** list 6 candidates in today's lane, score each 1–5 on: strange thing
  visible in frame 1 · a question everybody wants answered · stakes/conflict for 2 characters · a payoff with a number
  · can we show it beautifully (library + what we can build well). Make the highest total; write the scores in the log.
- Research properly: 2–3 web searches, then OPEN the pages your facts rest on (web-fetch agent); every number on
  screen must be in a source (list the URLs in the log). Dialogue lines are a dramatisation by unnamed cartoon
  characters — never put words in a real person's mouth.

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

## 3c. SCENE BY SCENE (Aizaz's system, 2026-12-22) — plan, build, render and review one small scene at a time
1. **Scene plan first** (`$P/scene_plan.md`, before any building): split the script into scenes of 5–10 s (a 50 s
   video = 6–10 scenes) and give every line a `"scene": "<name>"` in story.json. For each scene write: what is on
   screen, which library items are used and what must be BUILT new (check LIBRARY.md), the hero object and its
   highlight colour, the camera move(s), the characters and their poses, the transition in and out.
2. **Build anything missing** properly (LIBRARY.md rule) — detailed, realistic textures, good-looking — and add it to the
   library (engine function + `library/<name>.jpg` + a line in LIBRARY.md).
3. **One scene at a time, in order** (no parallel agents): `--build` → `--stills --only <its shots>` (look) →
   `--check-scene N` (must print CHECK OK) → `--scene N` (renders only that scene, 2–5 min) → LOOK at
   `out/scenes/sNN.jpg` (a frame every 0.5 s): hands/limbs in place, nobody inside a wall or prop, nothing cut,
   one clear subject, clean and pretty, the animation reads. Anything wrong → fix → `--scene N` again (only that
   scene). Then the next scene. If one scene still fails after 3 fixes, SIMPLIFY it (fewer things, simpler camera)
   instead of blocking the video.
4. If you change engine code that earlier scenes use, re-render those scenes too (`--assemble` refuses scenes whose
   shots/captions changed, but cannot see engine changes).
5. **Assemble + final review**: `--assemble` joins the scene files (exact frames, so the zoom/dip/flash transitions
   baked into the frames stay seamless), adds voice + music + sfx and runs the FINAL REVIEW: length and frame count,
   loudness (−14 LUFS), true peak, voice gaps > 0.8 s, and `out/final_review.jpg` (frames just before/after every
   scene cut + every 2 s). It must print REVIEW OK and you must LOOK at the sheet. Never post a video that fails.
`--preview A-B` (≤ 10 s with voice) is still there for a quick motion test. Never render the whole video to test.

## 4. Commands
```bash
export ELEVEN_API_KEY=...                     # env only, never in a file
python3 $R/reel/make_reel.py --project $P --voice      # per-line TTS (cached in $P/audio/lines), word timings, lip-sync, spec.json
python3 $R/reel/make_reel.py --project $P --stills     # one still per shot -> $P/out/contact.jpg  (~2 min)
python3 $R/reel/make_reel.py --project $P --build --stills --only 4,19   # after editing shots (no new TTS)
python3 $R/reel/make_reel.py --project $P --check      # automatic test of every shot (must say CHECK OK)
python3 $R/reel/make_reel.py --project $P --preview 12-20   # <=10 s motion test with voice -> out/preview.mp4
python3 $R/reel/make_reel.py --project $P --check-scene 3     # automatic test of scene 3's shots
python3 $R/reel/make_reel.py --project $P --scene 3           # render scene 3 only -> out/scenes/s03.mp4 + s03.jpg
python3 $R/reel/make_reel.py --project $P --assemble          # join scenes + sound + FINAL REVIEW -> out/short.mp4
python3 $R/reel/make_reel.py --project $P --review            # final review again (after a --mix)
python3 $R/reel/make_reel.py --project $P --thumb 0.6  # clean frame for the thumbnail
```
Rendering speed ≈ 1.3–3.5 s per frame (30 fps): a 7 s scene ≈ 5–10 min. Run long renders with
`setsid nohup … &` and wait with long sleeps (a foreground `timeout` kills them).
If ElevenLabs fails (401/402 payment): `--kokoro` makes a free voice (Kokoro-82M, voice `am_michael`) — say so.

## 5. Publish (English everywhere)
Branch `media-toon` (commit-pinned raw URLs), YouTube `upload_video` with short.mp4 (category 27 Education, en),
TikTok + Instagram Reel via Buffer with the SAME English short.mp4 and an English caption
(hook line + blank line + question + `#howitworks #engineering #science #fyp|#reels #EZOXIFY`). Log to toon/log.json with
`"shape": "reel", "style": "reel2d3d", "tiktok_lang": "en"`, save story.json as `reel/stories/<date>-<slug>.json`.

## 6. Learned while making (add 1–4 lines per video)
- 2026-12-22 (Pisa): a new topic set goes in its OWN file (`engine/pisa.js`, a factory that gets the engine helpers) and is built only when a shot
  uses it. Test a new set first with a 13-shot throw-away spec (`SPEC=t.json node render.mjs stills …`, 30 s) before writing the story shots.
- Poly Haven colours are often wrong for the job (tan "marble", brown grass): recolour the diffuse map in a canvas (`regrade()` in pisa.js).
- A white hero disappears in the white `clean` world → make the clean world blue-grey (done for Pisa). A hero side facing away from the sun
  looks dirty grey → `sunDir` on that shot.
- "Before/after by a few inches": a BackSide-only outline shows only the gap; camera 9–10 m away, face-on, with `hmeasure`.
- `scared` arms are wide: at 4 m / fov 42 keep the character within ±0.36 m of centre or a hand is cut (the check only tests the head).
- `--voice` first with dummy shots: the real word times decide where the cuts and animations go. Scene render ≈ 1.7 s per frame on 2 CPUs.
- RUN TYPE (Aizaz): a run started by hand ALWAYS makes and posts a new video, even on a day that already has one; only the automatic
  (scheduled) run stops when today is already posted.
