# EZOXIFY TOON STORIES — daily runbook (one 60–90 s hand-inked cartoon Short a day)

> **Since 2026-12-07 the daily Toon Story uses the 3D pipeline: follow `../toon3d/TOON3D_RUNBOOK.md` instead.** This 2D runbook is kept for reference.

One run = one new vertical Short (1080x1920, 30 fps, **60–90 s**): ONE true story with a twist, told as an old
hand-inked cartoon cel, drawn entirely in code (Python → SVG → rsvg-convert → Pillow/numpy → ffmpeg). No AI image
or video generators, no stock art, no photos. English voice (ElevenLabs "Nixon", Mike Mills / Jon fallback), English captions, English title.
Uploaded **public** to YouTube EZOXIFY and posted to TikTok. Owner's standing instruction: no approval, never stop
to ask, take the most reasonable choice and keep going.

Tools in this folder: `kit.py` (ink kit), `engine.py` (rig/camera/finish/captions/parallel render),
`example_lustig/` (a worked 10 s story: cast, sets, story.py — study it before drawing, never reuse its cast or set).
Shared with the How-it-works pipeline (../RUNBOOK.md): setup step 0, `tools/credits.py`, `tools/tts_eleven.py`,
the skill's `build_narration.py`, the `media` branch publish (step 8), YouTube upload (step 9), Buffer (step 9b).
Toon runs use their own media branch **`media-toon`** and their own log **`toon/log.json`**.

## 0. Setup
Same as ../RUNBOOK.md step 0 (clone into `$W/repo`, copy the cinematic skill for `build_narration.py`), plus:
```bash
pip install --break-system-packages -q matplotlib numpy pillow scipy
which rsvg-convert ffmpeg   # both must exist (apt-get install -y librsvg2-bin if rsvg-convert is missing)
T=$W/repo/toon; D=$W/toon/$(TZ=Asia/Karachi date +%F); mkdir -p $D
```

## 1. Resume / don't double-post
- `git -C repo show media-toon:pending.json` exists with `"stage":"rendered"` → upload that (step 8) and stop.
  `"stage":"voiced"` → reuse `media-toon:pending/` script + audio (no new voice credits).
- If `toon/log.json` already has an entry with a `video_id` for today's Asia/Karachi date → stop.

## 2. Story — ONE true story with a twist
Pick a shape that gets views (steal the shape, never the story or characters of any channel):
- Someone did something crazy for a reason nobody expected ("He paid to feed his killers").
- A whole town/crowd did something shocking. - An ordinary person became a hero/millionaire/legend.
- A huge result from a small act ("How 22 orphans saved millions of lives").
- A smart person's dumb mistake, or a creator destroyed by his own creation. - Con men, heists, inventors, odd laws.
Worldwide audience; history, science, business and true-crime-lite are all fine. No living private people, no
gore, no politics/religion bait, no medical/financial advice. **Historical figures may be drawn as caricatures;
never draw a real living person.** Don't repeat a story in `toon/log.json`; alternate shapes and eras.
**Check every fact with 3–5 web searches.** Where sources disagree, tell the version that is well supported
(e.g. Lustig *tried* to sell the tower a second time; the buyer went to the police). Put unconfirmed points in
`fact_notes` and leave them out of the script.

## 3. Script (English, spoken)
- Open in the middle of the worst or strangest moment, present tense, one line. Then: who this is, what they
  wanted, the turn, the twist, one closing line that lands the point (and calls back to line 1 so it loops).
- Short sentences, plain words a 12-year-old gets. **~3.5 words/s: 60 s ≈ 210 words, 90 s ≈ 310 words.**
  Aim **200–260 words (1,100–1,500 characters)** so credits last. Contractions, "…"/"—" before reveals.
- Every line must be actable on screen (who/what, expression, body action, camera move). If not, rewrite it.
- Title: "He [did X] for [Y]" / "How [someone] [outcome]" / "Why millions [react] to [thing]" /
  "The [superlative person]'s [opposite] mistake". Write 3, pick the strangest twist, ≤ 60 chars + 1 emoji + #shorts.
- Write `$P/script.json` in the pipeline's takes/lines format (see ../examples/story_script_en.json):
  10–16 lines, each `{"id","text","spoken","hero","typed":"","gap_after":0.15}` — `hero` = the shot for that line.

## 4. Voice (guarded — same rules as ../RUNBOOK.md step 5)
```bash
cd $W && python3 $S/new_project.py proj; P=$W/proj        # write $P/script.json
ELEVEN_API_KEY=... python3 repo/tools/credits.py --project $P      # 3/4 → skip the run and tell Aizaz; 5 → shorten
ELEVEN_API_KEY=... python3 repo/tools/tts_eleven.py --project $P   # Nixon, default — don't pass --voice
python3 $S/build_narration.py --project $P --lead 0.3 --tail 1.0
```
`audio/timing.json total_duration` must be 58–92 s. Right after voicing, push script.json + audio/ to
`media-toon:pending/` with `pending.json {"stage":"voiced"}` so a failure never costs credits twice.

## 5. Design — a brand-new cast and world (never reuse a cast or set from an earlier story)
Write `$D/cast.py`, `$D/sets.py`, `$D/story.py` (same interface as example_lustig/story.py). The style is fixed;
only story, cast, sets and palette change.
- LINE: always `kit.stroke/outline` (filled variable-width polygons, never SVG stroke). Leads 8 at 2x
  (≈4 px at 1080 wide), fine marks `FINE` (#4d140a) slightly see-through; ink `INK` #170b08. Never thick sticker outlines.
- COLOUR: pick 4–5 colours from the story's world and lock them at the top of cast.py (one blue: cobalt or
  periwinkle; one warm skin for the whole cast: hot pink, salmon or orange-red; one pale: cream or lilac;
  1–2 accents). Each colour gets one shade (and skin one light). Flat fills, no gradients on characters.
- CAST: caricature, not anatomy. Every character = one silhouette + one feature you'd recognise across a room.
  Big lumpy heads, small features crowded in the middle. Vary builds (one huge, one thin, one short). Leads full
  detail; extras same line, fewer marks, single drawing + breathing bob. Age/weight as structure (jowls, second
  chin, nose-to-jowl folds, stacked eye bags). Small hooded eyes, pale whites, thick lash line. Facial hair solid
  black or pale with barbed edges. **At least 2 leads** (a second character reacts on screen in ≥ 25 % of shots).
- EXPRESSIONS per lead (separate head drawings): neutral, blink, anger, smug/joy, shock (+ grief/fear if needed).
  Open mouths fully drawn (lip rim, dark interior, tongue, each tooth, gums on a grin); the jaw really drops.
  Shock = big pale discs with pinprick pupils; anger = small pupils, brows driven down, flared nostrils.
- HANDS: two separate hands, one lit, one in shade; padded joints, knuckle crease ticks, short dark nail that
  stops at the fingertip, a ring where it fits (see cast.hand_grip).
- TEXTURE: ticks and dots, never long hatching; dash rows for wool/fur; real patterns on cloth; stone = broken
  course lines + branching cracks; wood = grain ticks + plank seams.
- SETS (2–4 locations from the story): depth layers sky/back/mid/fg for parallax; light = two flat tones split
  by a hard diagonal. Night: lit = pink/salmon, shadow = cobalt, pale moon with soft halo. Day: pale blue sky,
  warm lit surfaces, blue-violet shadow. Interiors: one shaft of warm light on a cool room. One sparkle glint on
  a lamp/coin/blade. Blurred twin of far layers behind close-ups (`setup` + `put_layer(..., dof)`).
  Architecture/paper: `kit.SHARP[0]=True` while drawing (hard corners).
- PROPS: every noun in the script is drawn (money, letters, weapons, food, animals) — never left as words.
- RIG: per lead a jointed cut-out: body, each acting arm, one head per expression, extra drawn poses for any
  pose that changes the silhouette. Parts at 2x on padded transparent canvases with pivots; draw with
  `E.part_affine`. Fixed seeds per part so a part redraws identically every frame.

## 6. Shots, pace, acting (story.py)
- Shot list first (`$D/shots.json`): every clause → who/what, expression, body action, camera move, start word.
  Rhythm: close-up → wide → prop insert → reaction; never the same framing twice in a row.
- Time **everything to the voice**: `T.W(line_id, "word")` gives the second a word is spoken. Picture changes
  ~every 2.3 s, something new starts ~every second, something moves in ≥ 95 % of frames.
- Camera never still: push-ins, drifts, orbits, punch-ins (`E.spring`) on reveals; clamp to the set
  (`E.clamp_cam`). No hard cuts: between locations a 4–6 frame zoom-whip or `E.whip` blur-whip.
- Acting: pose changes snap in one frame and overshoot on a spring. Calm = slow breath + blink. Smug = chin up,
  head cocked, silent chuckle. Shock = head back, recoil, hands fly off what they hold. Anger = fist up, head
  forward, chest heaving. Grief = head down, shoulders drop, slow. Faces change every 0.3–0.8 s while on screen.
- Life behind the action always: smoke, embers, birds, water, flags, a crowd.
- Captions: the engine does them from the voice (bold yellow #ffe21a, dark outline, lower middle, 1–3 words,
  3 dim frames then full). Keep faces and hands out of y 1400–1560 when a caption is up.

## 7. Check, then render
```bash
python3 $T/engine.py --story $D --project $P --stills 1,8,16,24,32,40,48,56,64,72 --out $D/stills
```
LOOK at `$D/stills/contact.png` and 3 full-size stills. Gotchas: thick outlines = sticker art; normal face
proportions = generic cartoon; long hatching is wrong; two leads with the same silhouette; nails past fingertips
(claws); a moustache hiding a grin; tight close-ups hiding acting hands (pull wider); camera past a set edge;
shimmer between expressions (a part not reseeded); captions over faces. Fix, re-check, then:
```bash
python3 $T/engine.py --story $D --project $P --render --out $P/out/short.mp4 --audio $P/audio/narration.m4a --workers 2
```
(~1 s per frame per core: 90 s ≈ 17 min. Parts are resumable — rerun the same command after a crash.)
Sound effects: optional — if you add any, one per event (whoosh on a whip, sting on a shock, hit on an impact,
chime on a reveal), peak on the impact frame, ~8 per 10 s, mixed well under the voice; video stream copied.
Check: 58–92 s, 1080x1920, audio present, 4 frames from the mp4 look right; re-encode `-crf 22` if > 90 MB.
Thumbnail: a strong still without caption → `repo/tools/thumbnail.py` with ONE big word (e.g. `SOLD!`,
`NO MERCY`, `MILLIONAIRE`) over the main character's face.

## 8. Publish + post (same as ../RUNBOOK.md steps 8–9b, with these differences)
- Branch `media-toon` (force-pushed, holds only short.mp4, thumb.jpg, pending.json); raw URLs
  `https://raw.githubusercontent.com/aizaz6241/ezox-howitworks-shorts/media-toon/short.mp4` / `thumb.jpg`.
- YouTube: one `upload_video` call — title from step 3, description 2–3 lines (hook, no spoiler) + blank line +
  `#history #truestory #storytime #shorts #EZOXIFY`, category `24` (Entertainment), public, not for kids,
  tags 8–12, `default_language`/`default_audio_language` `en`.
- TikTok via Buffer (`buffer_add_to_queue`, channel from ../social.json, `share_now`, `scheduling_type: direct`):
  caption = title without #shorts + blank line + 1 curiosity line + `#truestory #history #storytime #fyp #EZOXIFY`.
- Since 2026-12-16 (Aizaz): YouTube gets the ENGLISH `short.mp4`; TikTok AND Instagram (both through Buffer) get
  the HINDI `short_hi.mp4` — or the English `short.mp4` when no Hindi file was made. Instagram channel lookup and
  Reel fields: toon3d/TOON3D_RUNBOOK.md step 5–6.
- Zapier budget: free plan = 100 tasks/month. Per video exactly one YouTube call, one Buffer call to TikTok, one
  Buffer call to Instagram; the analytics read only on Mondays/Thursdays (playbook A). Retry a failed call once only.

## 9. Log, save the story code, clean up
Append to `toon/log.json`: `{"date","story","shape","title","video_id","duration","tiktok","fact_notes"}`.
Copy `$D/{cast,sets,story}.py` + `shots.json` into `repo/toon/stories/<date>-<slug>/` (no assets/, no mp4).
Commit + push `main`; push `media-toon` with pending.json removed.
Final message to Aizaz in **simple Roman Urdu**, 3–4 lines: story, YouTube link, duration, TikTok ok/fail —
or exactly what failed and what he must fix (ElevenLabs credits, Zapier reconnect/limit).
Never write the API key into any file, commit, log or message.
