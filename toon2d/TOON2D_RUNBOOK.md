# EZOXIFY 2D+3D SHORTS — runbook (2D hand-drawn characters in a 3D world)

Style test started 2026-12-13: the daily Short alternates between this style and the Blender 3D style
(`toon3d/TOON3D_RUNBOOK.md`). Same story rules, same growth loop, same publishing — only the renderer differs.
Owner's standing instruction: no approval, never stop to ask, take the most reasonable choice and keep going.

**Save credits:** do NOT read `engine/engine.js` or `make2d.py` — everything you need is here. Write one
`story.json`, run 3 commands, look at ONE contact sheet (re-check only fixed shots), wait with long sleeps.

## 0. Setup (fresh machine, ~1 min)
```bash
W=/home/claude/run; mkdir -p $W && cd $W
git clone -q --depth 1 https://github.com/aizaz6241/ezox-howitworks-shorts.git repo   # after add_repo (push)
git -C repo fetch -q --depth 1 origin media-toon:media-toon 2>/dev/null || true
R=$W/repo; T2=$R/toon2d
(cd $T2/engine && npm install --no-audit --no-fund --ignore-scripts --silent)       # three + playwright + font
pip install --break-system-packages -q soundfile opencv-python-headless numpy
pip install --break-system-packages -q "earshot @ git+https://github.com/Leonxlnx/earshot"   # real sound effects (MIT, ~10 s)
mkdir -p $R/fonts && curl -sL -o $R/fonts/Poppins-ExtraBold.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-ExtraBold.ttf
P=$W/proj; mkdir -p $P
```
Chromium is pre-installed at /opt/pw-browsers (the renderer finds it). Rendering uses software WebGL: ~0.5–0.7 s/frame.

## 1–2. Resume check, learn from the last videos, pick the story
Exactly as `toon3d/TOON3D_RUNBOOK.md` steps 1, 1b and 2 (analytics read → yt_stats → LEARNINGS → one experiment;
cute/warm/surprising TRUE story, 2–3 web searches max, never repeat anything in `toon/log.json`).

## 3. Script → `$P/story.json`
Same writing rules as the 3D runbook step 3 (6–9 lines, 60–75 words, hook ≤ 8 words and < 3 s, last line loops
back to the hook, hookscore + beats check once). Extra rule learned on day 1: **numbers are slow to SAY**
("2,551" took 2.5 s) → say short words ("walked across America") and SHOW the number with `hero`.
```json
{"title": "≤60 chars + 1 emoji + #shorts", "description": "2 lines, no spoiler", "tags": ["8-12 tags"],
 "music": "warm | sad | epic | none",
 "location": {"text": "USA, 1923", "line": 2},
 "hero": [{"text": "2,551 MILES", "line": 1, "at": 0.5, "hold": 1.7}],
 "lines": [ {"say": "[excited] A lost dog walked across America… alone.", "hi": ["across", "America", "alone"],
             "say_hi": "[excited] एक खोया हुआ कुत्ता… अकेले पूरा अमेरिका पार कर गया।",
             "cap_hi": "Ek khoya hua kutta… akele poora America paar kar gaya.", "hi_hi": ["akele", "America"],
             "shot": { ...one shot per line, see menu... }} ]}
```
`say_hi` / `cap_hi` / `hi_hi` = the Hindi twin of the line (voiced in Devanagari, captioned in Roman Hindi) —
rules in playbook C3. Every line needs them (full example: `toon2d/stories/2026-12-16-bobbie-hindi-example.json`).
`hi` = words shown yellow in the captions. `say` may hold ONE audio tag per line (playbook C2: `[whispers]`, `[excited]`, `[pause]`…); captions drop it. `hero` = a BIG pop-up word on screen (1 or 2 per video).

**SHOW-IT RULE (Aizaz, 2026-12-14): every shot shows what its line says — playbook D0.** If a set/prop/animal the
story needs is not in the menu below, add it to the 2D engine as a new kind (keep the drawing style), use it,
and list it in this menu for next time. Never swap it for a generic set.

### Shot menu (one `"shot"` per line)
- **set**: `town` (street + houses + lamps), `road` (country road, fields, poles, far mountains), `snow` (snowy
  pines + mountains, falling snow), `desert` (cactus, mesas), `park` (trees, pond, flowers, bench), `home` (cosy
  room: table, sofa, rug, window), `station` (platform, rails, station house), `camp` (army tents, crates),
  `space` (Moon surface, Earth + stars — time `space`), `beach` (sand, sea, palms), `classroom` (blackboard, desks),
  `deepspace` (only stars, no ground — for sun/planet shots; time `space`),
  `prison` (1920s stone cell block: barred cell doors, high barred window — time `indoor`),
  `studio` + `"bg": "#hex"` (clean coloured backdrop for numbers, "BUT…", abstract what-if moments).
- **time**: `day`, `sunset`, `night` (stars, lamps glow), `snow` (soft white light), `indoor` (home/classroom/studio
  default), `space` (space default).
- **fx** (optional): `["snow"]`, `["rain"]`, `["dust"]`, `["fireflies"]` (snow set adds snow by itself).
- **trans** (into this shot): `cut` (default), `black` (dip to black — use on the "But…" turn), `flash` (white pop
  — use on the big surprise).
- **props**: `{"kind": "car|crate|bench|table|sofa|suitcase|ball|bowl|fire|sign|snowman|bars|doorway|fridge|film", "x":0, "z":0, "ry":0,
  "color": "#hex", "text": "FOR sign", "scale": 1}`. `bars` = iron cell bars (`"w"`, `"h"`, default 2.4×2.2) — put at z 0.55 in front of a char at z 0 for "behind bars"; `doorway` = wall (`"w"` 4.2, `"color"`) with an open door to a bright next room (`"glow"`, `"open"` angle) — put at z −0.9 behind a char at z 0; `fridge` (kitchen); `film` = glowing film strip of little day "scenes" (memories), place with `"y"` ~1.95 above a char on a studio shot (`"w"` 3.0); keep sign text ≤ 10 chars and signs within x −0.6…+0.7 or the frame cuts them.
  Space/what-if props (2026-12-21, all billboards facing the camera): `sun` (giant hand-drawn Sun with a face: `"w"` diameter, `"expr"`, `"glasses": true`,
  `"vanish_at"` seconds → puff + dashed ghost outline, `"ghost": true` = outline only; put at y ~2, z −1.6 behind a char) · `planet` (Earth with a face: `"w"`, `"expr"`, `"at"`+`"to_expr"`,
  `"move_to": [x,y,z]` flies with speed lines, `"spin"`, `"dark"`; w 1.7 at y −0.78 = a mini planet a char can stand on) · `beam` (light dots `"from"`→`"to"`, `"n"`, `"reach"`) ·
  `icecube` (see-through ice block around a char, `"w"`, `"h"`, `"at"` = pops in at that second).
  Shot option `"time_to": "night", "time_at": 1.2` = the light changes inside the shot (lights out).
- **chars**: `{"id": "bobbie", "kind": "human|dog|cat|bear", "view": "front|side", "look": {...}, "x":0, "z":0,
  "pose": "...", "expr": "normal|happy|sad|shock|tired", "walk_to": [x, z], "at": 1.0, "to_pose": "...",
  "to_expr": "...", "phase": 0.5, "scale": 1}` — keep the SAME `look` for a character in every shot.
  - human look: `skin, hair, hair_style (short|long|bun|curly), top, bottom, shoes, hat (none|cap|helmet|wide|bowler),
    hat_color, age (kid|adult|old), moustache, beard, dress, glasses`.
  - dog/cat/bear look: `fur, belly, ears (floppy|pointy|round), collar ("#hex" or null)`; bear can have `"hat": "cap"`.
  - poses: humans `idle, walk, run, limp, wave, salute, cheer, jump, point, hug, sad, shock, sit`;
    animals front view `idle, happy, jump, wave, salute, cheer, sad`; side view `idle, walk, run, limp, jump, sad, sit`.
  - **"You" = the series mascot** for buckets 2, 3, 5 (what if / everyday secrets / body & brain): always
    `{"id": "you", "kind": "human", "look": {"hair": "#3a2516", "top": "#e2643c", "bottom": "#2f3446"}}` (orange top).
  - `view: "side"` for an animal travelling (it faces the way it walks); `front` for faces and feelings.
  - `at` + `to_pose`/`to_expr` = change at that second of the shot (e.g. idle → shock on the reveal word).
- **cam**: `{"move": "push|pull|orbit|orbit_left|rise|drop|pan_left|pan_right|punch|reveal|static",
  "target": "char id" or [x, y, z], "target_y": 0.45, "dist": 3.7, "height": 0.6, "angle": 0.3, "lens": 34,
  "amount": 1, "shake_at": 1.0}` — the camera follows a char id while it walks.
  - Distances that frame well (tested): one front animal 3–3.5 · side-view walking dog 3.7–4 (height 0.6) · one
    human close 2.8–3 · 2–3 people 5.5–6 · 4 characters 6–6.5 with everyone within x −1…+0.7 · wide travel 6.5.
  - `reveal` = starts close, pulls back to show the character alone in a big place (sad/lonely beats).
  - `punch` on the hook or "But…" line; `shake_at` + `to_pose: "shock"` on the biggest surprise.
- Variety: ≥ 4 different moves, ≥ 3 different sets/times, one `black` and one `flash` per video.

## 4. Voice, check, render
```bash
cd $P && ELEVEN_API_KEY=... python3 $R/tools/credits.py --project $P   # exit 3/4 → no voice possible, tell Aizaz
ELEVEN_API_KEY=... python3 $T2/make2d.py --project $P --voice     # English Nixon (Mike/Jon fallback) + Hindi Bunty, word timings (~20 s)
#   exit 6 = Hindi voice failed: English is done, carry on (English-only video; TikTok gets English). Retry once later with --voice-hi.
python3 $T2/make2d.py --project $P --stills                       # ~15 s → $P/out/contact.jpg + prints the SYNC table
python3 $T2/make2d.py --project $P --stills-hi --only 1,4         # Hindi captions check → $P/out/contact_hi.jpg
```
LOOK at the contact sheet once. Fix only real problems (someone cut by the frame edge, a face hidden behind a
prop, a character too small, hero word covering a face) by changing `dist` / `x` / `z`, then re-check only those
shots with `--stills --only 2,4`. The stills step prints the SYNC table (each line's shot window and when the
English/Hindi words are spoken) and stops on `SYNC FAILED` — never work around it. If the video (spec.json
`duration`) is over 33 s, shorten the longest lines (often the Hindi ones) and re-run `--voice`.
```bash
nohup python3 $T2/make2d.py --project $P --render > $P/render.log 2>&1 &   # renders BOTH versions: 30 s ≈ 16–22 min
```
Wait with `sleep 300` calls and read only `tail -2 $P/render.log` until it says `both versions:` (or the last
`done:` when English only). Output `$P/out/short.mp4` (English, YouTube) + `$P/out/short_hi.mp4` (Hindi, TikTok) —
the same picture and length; `$P/out/sync_report.txt` ends with `SYNC OK` and the two final lengths.
(1080x1920, 30 fps, voice + music + real sound effects from earshot + yellow captions — the log says `earshot: N sound cues`;
`earshot failed` only means the simple built-in effects were used, the video is still fine). To redo only the sound
after a fix: `python3 $T2/make2d.py --project $P --remix` (~2 min, keeps the rendered picture). Check duration 15–31 s and 3 frames.
Thumbnail: `python3 $T2/make2d.py --project $P --clean-still 1.6` (a frame of shot 1 without captions → `$P/out/clean.png`),
then `python3 $R/tools/thumbnail.py --frame $P/out/clean.png --font $R/fonts/Poppins-ExtraBold.ttf --out $P/out/thumb.jpg
--line "2,551 MILES" --line "HOME" --hi HOME --tag "TRUE STORY"` (1–2 short lines, one highlighted word).

## 5–7. Publish, upload, post, log
Exactly as the 3D runbook steps 5–7 (branch `media-toon`, one YouTube `upload_video` with `short.mp4`, one Buffer
call to TikTok and one to Instagram, both with `short_hi.mp4` and the Hindi caption — Instagram details in the 3D runbook step 5–6). Differences: log `"shape": "2d3d"` and `"style": "mix2d3d"`; save `$P/story.json` as
`toon2d/stories/<date>-<slug>.json`.

**Upload links:** give Zapier/Buffer the COMMIT-pinned raw URLs — `https://raw.githubusercontent.com/aizaz6241/ezox-howitworks-shorts/<media-toon commit sha>/short.mp4` (and `/short_hi.mp4`, `/thumb.jpg`) — not the branch URL: the branch URL can serve the previous video for ~5 min after a push. Keep `short.mp4` under 100 MB (GitHub limit; make2d caps the bitrate at 8 Mbps).
