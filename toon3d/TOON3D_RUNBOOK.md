# EZOXIFY 3D TOON STORIES — daily runbook (one 15–30 s cute 3D Short a day)

Since 2026-12-07 the daily Toon Story is a **cute 3D Short** (chibi clay characters, dot eyes, cinematic long-lens
light with blurred backgrounds, a camera that never stops), rendered free in Blender from a small JSON file. Owner's standing instruction:
no approval, never stop to ask, take the most reasonable choice and keep going.

**SHOW-IT RULE (Aizaz, 2026-12-14 — beats every credit-saving rule):** whatever the voice says must be SEEN.
"What if you fell through the Earth" must show the hole, the planet cut open, the fall through rock, the
glowing core, the splash on the other side — NOT the kid standing in a park. If the library lacks a place or
object, BUILD it as a library piece (`toon3d/PIECES.md`), use it, commit it for next time. Never "make do".
**Save credits where it doesn't cost quality:** don't read `scene3d.py`/`make3d.py` (this file + `PIECES.md`
cover them), wait for renders with long sleeps.

## 0. Setup (fresh machine)
```bash
W=/home/claude/run; mkdir -p $W && cd $W
git clone -q --depth 1 https://github.com/aizaz6241/ezox-howitworks-shorts.git repo   # after add_repo (push)
git -C repo fetch -q --depth 1 origin media-toon:media-toon 2>/dev/null || true
R=$W/repo; S=$R/vendor/cinematic-skill/skills/cinematic-film/scripts; T=$R/toon3d
pip install --break-system-packages -q bpy numpy pillow     # bpy = Blender 5.x as a Python module (~2 min)
mkdir -p $R/fonts && curl -sL -o $R/fonts/Poppins-ExtraBold.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-ExtraBold.ttf
P=$W/proj; mkdir -p $P/audio $P/out
```

## 1. Resume / don't double-post
- `git -C $R show media-toon:pending.json` with `"stage":"rendered"` → go to step 6 (upload) and stop after it.
  `"stage":"voiced"` → restore `media-toon:pending/` (script.json + audio/) into `$P` and skip steps 2–3.
- `toon/log.json` already has an entry with a `video_id` for today's Asia/Karachi date → stop.

## 1b. Learn from the last videos FIRST (every run) → `toon3d/GROWTH_PLAYBOOK.md`
Read `toon3d/GROWTH_PLAYBOOK.md` (whole file, it's short) and do its section A: ONE Zapier YouTube Analytics
call on Mondays/Thursdays only (other days: the saved `toon3d/yt_report_latest.json`) → `tools/yt_stats.py` → append 1–3 lessons to `toon3d/LEARNINGS.md` → pick today's one experiment.
Then choose the story with its section B (8 candidates, scored), write the script with C, plan shots with D,
title/description with E. Where the playbook is stricter than steps 2–3 below, the playbook wins.

## 2. Story — cute, warm, surprising, TRUE (15–30 s)
Shapes that work: a loyal/clever animal; a kind stranger; a kid who did something huge; an unlikely friendship;
a tiny act with a giant result; a funny moment in history; a "wait, that really happened?" fact.
Examples of the level: Greyfriars Bobby (done), Wojtek the soldier bear, the cat who ran a railway station
(Tama), the boy who kept a lighthouse lit, the dog who rode the train alone every day (Owney the postal dog).
Dead historical people and animals only — no living private people, no gore/politics/religion.
Don't repeat anything in `toon/log.json`. **Check facts with 2–3 web searches max** (keep notes short).

## 3. Script + shots → `$P/script.json`, then voice
- **6–8 lines, 60–80 words total** (≈ 22–29 s). Line 1 = the hook (the strangest/cutest moment, one line).
  Last line calls back to line 1 so it loops. Short words a 10-year-old gets. "…" before a reveal.
- **Hook + timing check (offline, free, once):** line 1 spoken ≤ 8 words and said in < 3 s — the strange part
  FIRST, cut the setup ("In World War Two, one soldier in the Polish army… was a bear" took 4.7 s → "This
  soldier… was a bear."). Write 3 different line-1 options and rank them:
  `printf '%s\n' "opt1" "opt2" "opt3" > /tmp/h.txt && python3 $R/tools/hookcheck/hookscore.py /tmp/h.txt`
  The 3-second rule WINS over the score: the scorer likes numbers/names, so it rates long hooks higher — never
  pick a hook past 3 s for its score. Use the score only between short options, and try to fit one concrete
  number or name into the 8 words. Then put all
  spoken lines (one per line) in /tmp/s.txt and run `python3 $R/tools/hookcheck/beats.py /tmp/s.txt --target 27`.
  Fix "hook past 3s" and any line over 4 s (split it, or give it two shots). Don't loop on it.
- Title ≤ 60 chars + 1 emoji + `#shorts`. Format (exactly):
```json
{"title": "...", "description": "2 lines, no spoiler", "tags": ["8-12 tags"],
 "takes": [{"take": "T01", "lines": [
   {"id": 1, "text": "...", "spoken": "...", "text_hi": "Roman Hindi caption", "spoken_hi": "[tag] देवनागरी में हिंदी",
    "hero": "...", "typed": "", "gap_after": 0.2,
    "shot": { ...see menu... }} ]}]}
```
`"spoken"` may hold ONE audio tag per line for voice acting (`[whispers]`, `[excited]`, `[pause]`… — playbook C2);
never put tags in `"text"` (the caption). `"spoken_hi"`/`"text_hi"` = the Hindi twin of every line (playbook C3).
- Voice (guarded, ElevenLabs "Nixon" default (since 2026-12-16; Mike Mills / Jon fallback) — don't pass --voice):
```bash
cd $P && ELEVEN_API_KEY=... python3 $R/tools/credits.py --project $P   # exit 3/4 → captions-only video, tell Aizaz
ELEVEN_API_KEY=... python3 $R/tools/tts_eleven.py --project $P
ELEVEN_API_KEY=... python3 $R/tools/tts_eleven.py --project $P --lang hi    # Hindi "Bunty" → $P/hi/audio (exit 6 = failed: English only)
python3 $R/tools/dual_sync.py --project $P --lead 0.3 --tail 0.7    # both narrations on ONE timeline + proof (sync_report.txt)
#   (replaces build_narration.py; English-only it just builds English. No --target: keep the script ≤ 30 s instead)
```
  Right after voicing push `script.json` + `audio/` + `hi/` + `sync_report.txt` to `media-toon:pending/` with `pending.json {"stage":"voiced"}`.

### 3a. Storyboard FIRST (before any JSON) — the mute test
For every line write one sentence: "the viewer SEES …". The thing the line names (the hole, the planet, the
core, the ocean, the bear in the army camp, the heart pumping…) must be the subject of that shot. With the sound
off, a viewer must still follow the story. At most ONE shot per video may be "hero on a plain backdrop".
Then list the objects/places the storyboard needs → tick the ones in `toon3d/PIECES.md` → build the missing ones
in `toon3d/pieces/<topic>.py` (5–15 min each), check them with `--stills --only N` (+ `"still_at"`), and commit
them with the video. A shot's action must happen IN the shot (falls, pops out, splashes, spins) — use
`path` / `fly_to` / `anim`, not just a pose change.

### Shot menu (one `"shot"` per line)
```json
{"set": "park", "time": "day",
 "chars": [{"look": "kid", "pos": [x, y], "face": 0, "pose": "stand", "to_pose": "cheer", "at": 0.5,
            "walk_to": [x2, y2], "style": {"top": "#hex"}, "scale": 1.0}],
 "props": [{"type": "bench", "pos": [x, y, z], "rot": 0, "scale": 1, "color": "#hex"}],
 "cam": {"target": [x, y, z], "dist": 3, "height": 1.1, "angle": 15, "move": "push", "amount": 1, "lens": 32}}
```
- **Coordinates:** metres. Ground z = 0, x = left/right, **y = depth (bigger y = further from camera)**.
  Characters are ~1.1 m tall (kid 0.8). A dog is ~0.5 m.
- **face** (degrees): `0` = looks at camera, `90` = looks to screen-right (+x), `-90` = screen-left,
  `180` = back to camera. **Two characters facing each other: the left one gets +60…+90, the right one −60…−90.**
- **sets** (`time` = day | sunset | night for outdoor sets):
  - `park` — grass, path along y≈1.2, trees, flowers. Act around x −2…2, y 0…2.
  - `street` — road at y≈0, sidewalk y≈2.0–3.8 (stand at **y≈2.6**), houses behind. night = street lamps.
  - `station` — platform top z = 0 for y ≥ −0.4 (stand at y 0.5–3), tracks in front, bench, sign.
  - `graveyard` — graves at y 1.8 and 3.6 (x −3.2…3.1), old kirk behind, iron fence at y −2.2.
  - `village` — houses at y ≥ 6, dirt road y≈1.  `sea` — sand y < 1, water behind, boat, rocks.
  - `room_night` / `room_day` — room x −2.6…4, back wall y = 2.2, window with blinds on the left wall.
  - `classroom`, `kitchen`, `lab` — rooms (same walls) with desks / counter / glowing flasks at y≈1.6–1.8.
  - `studio` + `"bg": "#hex"` — clean coloured backdrop for dramatic/abstract moments (laws, numbers, "BUT…").
  - **library sets** (see `PIECES.md`): `space`, `tunnel` (falling through the planet), `ocean` (open sea) — and any
    set you add. Extra keys of the shot dict are the set's options (e.g. `"depth": 62, "speed": [16, 3]`).
- **looks:** man, woman, kid, old (beard), hacker (hood), police, chef, king, scientist (glasses), dog.
  `style` overrides: skin, top, bottom, hair, hairstyle (short|long|messy|bald|hood|cap|chef|crown), beard: true,
  glasses: true, hat: "#hex" (top hat), eyes: false. Dog style: fur, ears.
- **poses:** stand, happy (bounces), wave, cheer (both arms up, bounces), point, think, sad, shock, hold, give,
  hug, facepalm, angry, sit (on a chair/bench seat ≈0.45 m: put the char ON the prop's x,y), sit_type, sit_sad,
  kneel, lie, walk, run (with `walk_to`). Dog: sit, sit_sad, happy (tail wags fast), walk, run, stand.
  `to_pose` + `at` (0–1) = pose change during the shot (e.g. stand → shock on the reveal word).
- **props:** table, chair, laptop, book, letter, coins, money, gift, crate, tree, pine, bush, flower, lamp,
  streetlamp, bench, house, car, phone, trophy, sign, bowl, bed, train, boat, rock, candle, board, heart, flask,
  collar, gravestone, statue. Props on a table: z = 0.755. Library props (`PIECES.md`): `earth`, `earth_cut`, `hole`, `splash`,
  `stopwatch` + any you add; extra keys on the prop = its options; `"anim"` moves/spins/pops any prop.
- **air moves:** `"z"`, `"fly_to"`, `"path": [[u,x,y,z],…]`, `"hover"`, `"tilt"`, `"tumble"`; poses `fall`, `float`,
  `dive`, `jump` (see `PIECES.md`).
- **cam moves:** push (slow in), pull (slow out), orbit / orbit_left, rise, drop, pan_left / pan_right, punch
  (fast spring in — use on reveals), follow (tracks the FIRST char while it walks). `angle` = orbit position
  (0 = straight in front, + = camera moves to the right). `target` z ≈ 0.6 for adults' chests, 0.4 for dogs/kids.
- **Lens = the cinematic look (since 2026-12-13).** Close and medium shots use a LONG lens with a wide aperture:
  `"lens": 60, "fstop": 1.6` → big characters, soft blurred background (tested: clearly better than lens 32).
  Distances at lens 60 (= old lens-32 distance × 1.7): ONE character close-up dist 3.6–4.4; two characters
  or medium 5.5–6.5 (dist 4.3 on a two-character shot cut the soldier's head off in the test). Wide/establishing shots only: `"lens": 32,
  "fstop": 2.8`, dist 4.5–6. Keep the head inside the frame with a little air above it.
- **Mood:** `"mood": "cinema"` on a shot = darker surroundings + warm rim light behind the subject + soft key,
  so the characters pop off the background (the Zack-D-style look). Use it on shot 1, the emotional line and
  the reveal (2–4 shots a video); keep the happy/funny shots normal so light changes with the story.
- **Director rules (from lemo-opuscar DIRECTOR.md):** at least 4 different cam moves per video; one
  signature shot people remember (an `orbit` around the hero or a `rise` reveal); at key moments the hero
  fills ≥ ⅓ of the frame height; vary transitions by meaning (`cut` on fast beats, `white` on the reveal,
  `dissolve` for time passing, `slide` for "then/meanwhile") — not fade every time; one "breath": a slower held
  shot (`push`, `amount` 0.5) right before the last line; never green-on-green or brown-on-brown (hero colour
  must differ from the set behind it).
- **Rhythm:** never the same set + framing twice in a row; alternate close / wide; every shot has movement.
- **trans** (optional, on the shot the transition goes INTO): fade (default, 0.35 s cross-fade), dissolve,
  white (flash — auto on `punch` shots), black (dip to black — use ONCE, on the "But…" twist line), slide,
  slideup, circle, blur, cut.
- **Impact shake** (from the zach-d-films skill): `"cam": {..., "shake": 1, "shake_at": 0.3}` = a short camera hit
  that dies out in ~0.4 s, at that point of the shot (0–1). Use on the 1–2 biggest moments (a crash, a jump, the
  reveal word), with the hero's `to_pose` change at the same `at`. Strength 0.5–1. Voice sync is unaffected.
  The video starts on frame 1 of shot 1 (no fade from black) — shot 1 must already look great.

## 4. Check (once), then render
```bash
python3 $T/make3d.py --project $P --stills        # ~2 min → $P/out3d/contact.png
```
LOOK at the contact sheet (stills are mid-shot; add `"still_at": 0.8` to see a later moment). First check the
SHOW-IT rule: does every frame show what its line says? If not, fix that before anything else. Then fix real problems (character off-frame or cut by the edge, head cut by the
top, hero too small or far at a key moment, too dark to read, hero same colour as the background, two
characters facing away from each other, a prop floating, a face hidden). Re-check single shots with `--stills --only 3,5`.
```bash
nohup python3 $T/make3d.py --project $P --render --font $R/fonts/Poppins-ExtraBold.ttf > $P/render.log 2>&1 &
```
Render ≈ 2.2 min per second of video (30 s ≈ 65 min, incl. the extra transition frames; street/park ~16 s per frame, rooms ~8 s). **Wait with `sleep 540` calls** (cheap) and read only
the last line of render.log. Resumable: rerun the same command after a crash. Output `$P/out/short.mp4`
(1080x1920, 30 fps, voice + yellow word captions) and `$P/out/short_hi.mp4` (same picture, Hindi voice + Roman Hindi
captions; the log says `done (hindi)`). Check: duration 15–33 s, audio present, 3 frames look right — in both.
Thumbnail: `python3 $R/tools/thumbnail.py --tag "TRUE STORY"` on a strong frame with ONE big word (e.g. `LOYAL`,
`14 YEARS`). Never leave the old default tag ("HOW IT WORKS" — wrong for these stories).

## 5–6. Publish, upload, post — same as toon/TOON_RUNBOOK.md step 8 (branch `media-toon`, one YouTube
`upload_video` call with `short.mp4` (English), one Buffer call to TikTok and one to Instagram, both with
`short_hi.mp4` (Hindi; English `short.mp4` if there is no Hindi file), Zapier free plan: retry a failed call once only).
**Instagram (Buffer, channel `curiboo_toons`, id `6b21c1bdb77058c040d9f997`, same organization
`6b063f43eae0fc1b09bd1e73` as TikTok):** one `buffer_add_to_queue` call with `method` `share_now`, `attachment`
`video`, and `dynamic_properties` `{"ig_post_type": "reels", "video": "<short_hi.mp4 raw URL>", "ig_share_to_feed":
"true", "scheduling_type": "direct"}`. If that id ever fails, look the id up for free (no task) with
`inspect_zapier_actions` → tool_name `buffer_add_to_queue`, `enum_property` `channelId`, params
`{"organizationId": "6b063f43eae0fc1b09bd1e73"}` (label "… Instagram Professional Account").
Instagram caption: the same Roman-Hindi lines as TikTok, hashtags `#reels #truestory #kahani #hindi #storytime #EZOXIFY`.
TikTok caption (Hindi version): 1 Roman-Hindi hook line (e.g. "Ek kutta 2,551 meel chal kar ghar wapas aaya 🐶")
+ blank line + 1 curiosity question in Roman Hindi + `#truestory #kahani #hindi #storytime #fyp #EZOXIFY`.
YouTube: category `24`, public, not for kids, `default_language`/`default_audio_language` `en`, description =
the 2 lines + 1 easy question for comments + blank line + `#truestory #cute #history #storytime #shorts #EZOXIFY`.

**Upload links:** give Zapier/Buffer the COMMIT-pinned raw URLs — `https://raw.githubusercontent.com/aizaz6241/ezox-howitworks-shorts/<media-toon commit sha>/short.mp4` (and `/short_hi.mp4`, `/thumb.jpg`) — not the branch URL: the branch URL can serve the previous video for ~5 min after a push. Keep `short.mp4` under 100 MB (GitHub limit; make2d caps the bitrate at 8 Mbps).

## 7. Log + save
Append to `toon/log.json`: `{"date","story","shape":"3d","style":"blender3d","title","video_id","duration","tiktok","fact_notes",
"topic_type","hook","experiment","score","tiktok_lang"}` (tiktok_lang = "hi" or "en") (topic_type = the playbook shape, hook = line 1, score = section-B total).
Also commit `toon3d/performance.json` and `toon3d/LEARNINGS.md`.
Copy `$P/script.json` to `toon3d/stories/<date>-<slug>.json`. Commit + push `main` (git -c user.name="aizaz6241"
-c user.email="aizaz6241@users.noreply.github.com"); push `media-toon` with pending.json removed.
Never write the API key into any file, commit, log or message.
