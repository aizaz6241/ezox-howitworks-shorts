# EZOXIFY GROWTH PLAYBOOK — read before choosing today's story (≈5 min, keep it cheap)

Goal: every Short should be built to break out of the first test pool (we sit at ~1,000 views per video —
YouTube shows each Short to a small test group, then only pushes it further if people STOP swiping,
WATCH TO THE END / REWATCH, and LIKE/SHARE). Our job each day: learn from the last videos, then make the
next one sharper on exactly those three things.

## A. Learn (every run, before the topic)
**Zapier budget (since 2026-12-16):** the free plan has 100 tasks a month and every run now posts 3 times
(YouTube + TikTok + Instagram). So the analytics read below runs ONLY on **Mondays and Thursdays** (Asia/Karachi),
and saves its result to `toon3d/yt_report_latest.json` (commit it). On the other days skip the Zapier call and
run step 2 on `toon3d/yt_report_latest.json` (it is 1–3 days old — fine, analytics lags anyway).
1. Mondays/Thursdays: ONE Zapier call (YouTube "Make API GET Request", tool_name `youtube_make_api_get_request`):
   url `https://youtubeanalytics.googleapis.com/v2/reports`, fail_on_errors `false`, querystring
   `{"ids":"channel==MINE","startDate":"<today − 45 days>","endDate":"<today>","dimensions":"video",
   "metrics":"views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained",
   "sort":"-views","maxResults":"50"}`. Save the whole result JSON to `$P/yt_report.json` AND copy it to
   `toon3d/yt_report_latest.json`. (Other days: `cp $R/toon3d/yt_report_latest.json $P/yt_report.json`; if that
   file is missing, use an empty `{}`.)
   (If it fails: retry once, then skip this section and say so in the final message. Never block the video.)
2. `python3 $R/tools/yt_stats.py --report $P/yt_report.json --repo $R --today <YYYY-MM-DD>` → prints the
   report and writes `toon3d/performance.json`. Analytics lags 2–3 days: "too new" is normal.
   "⚠ MISSING" on an older video = YouTube never pushed it — mention it in the final message.
3. Read the last 15 lines of `toon3d/LEARNINGS.md`. Then APPEND 1–3 new lines (date, evidence with numbers,
   the lesson) — only real patterns, e.g. "cat-with-a-job 196% watched vs dog-loyalty 64% → more
   animal-with-a-human-job stories". Don't repeat a lesson; update it ("confirmed again: …").
4. **Results drive HOW, the Curiosity Wheel drives WHAT** (owner's rule, 2026-12-13): data must never shrink the
   channel into one niche ("a pet video did well → only pets"). From the winners copy the SKELETON — hook shape,
   line count, where the reveal sits, shot rhythm, looping last line (yt_stats prints a TEMPLATE for this) — but
   the TOPIC comes from today's wheel slot (section B0). Then improve the one thing the data says is weakest
   (few views → stronger hook + first shot; low % watched → cut words / faster middle; few likes → bigger
   feeling at the payoff).
5. Decide today's ONE experiment (change one thing vs the last videos: hook shape, length, first shot,
   topic type, title style) and write it in the log entry (`"experiment"`). Keep what wins, drop what loses.

## B0. The Curiosity Wheel — pick today's TOPIC BUCKET first
Why: the strongest scroll-stopper on Shorts is the **curiosity gap** (Loewenstein's information-gap theory): the
first seconds open a question the viewer can't answer and can't skip, and the video closes it cleanly by the end
(open loop / Zeigarnik effect). Formats trend, single topics don't — so we rotate topics and keep the format.
Buckets (each one has a "you"/hero we can draw):
1. **Animal legends** — loyal, clever or working animals (Tama, Bobby, Bobbie, Wojtek…).
2. **What if…?** — "What if you never slept?", "What if the Moon vanished?", "What if you were frozen for 100
   years?" — told as YOU living it, real science answer at the end.
3. **Secret of everyday things** (how it works) — the hidden trick inside something people use daily: why plane
   windows are round, how a vending machine spots a fake coin, why pizza boxes are square.
4. **Weird but true history** — absurd real events (Great Emu War, the dancing plague, the man who sold a fake
   country) — only the funny/strange ones, no war gore.
5. **Your body & brain** — harmless "wait, why?" facts: why you can't tickle yourself, why yawns spread, why
   you forget why you walked into a room. Fun facts only — never medical advice, diets or illness.
6. **Kids who changed the world** — a kid/teen invention or act (Popsicle by an 11-year-old, Braille at 15…).
7. **Nature & space extremes** — a day on Venus is longer than its year, the jellyfish that can restart its life,
   trees that talk through fungus — wow facts told with a character.
**"You" mascot:** buckets 2, 3 and 5 are told to "you" — draw the viewer as the SAME character every time (orange
top, dark hair, dark trousers; Blender: `"look": "man"`/`"kid"` with `"style": {"top": "#e2643c", "hair": "#3a2516"}`;
2D+3D: see its runbook) so these become a recognisable series.
**Rule:** `tools/yt_stats.py` prints `TODAY'S BUCKET → n` — use it. (Its logic: the bucket used LEAST recently in
`toon/log.json`, `"bucket"` field; old entries are inferred.) If the analytics call failed, still run it on an empty
report (`echo '{}' > $P/yt_report.json`) — the bucket pick only needs the log. Never the same bucket two days in a row; at most 2 per bucket in
any 7 days. Data may only re-order ties: among equally-old buckets pick the one with the better median %
watched (yt_stats prints "BY BUCKET"). Every bucket keeps getting tried — that's how we find new winners.
Use 1 of today's web searches on fresh ideas for that bucket (e.g. "surprising facts about <bucket topic>").

## B. Pick the story inside today's bucket — score 6 candidates, make the best
Write 6 TRUE candidates in today's bucket (not in `toon/log.json`), score each 1–5 on:
1. **Curiosity gap in 6 words** — a question opens in the first 6 spoken words that the viewer CAN'T answer
   but WANTS to ("Your brain deletes this every night…"). Not too vague (clickbait), not too small (boring).
2. **A face on screen in second 1** — an animal, a kid, or "you" drawn as a person — something we can draw
   with today's style (check the set/look menu of today's runbook).
3. **Big feeling** — wow / aww / laugh / "no way". Sad endings only if the last line turns warm.
4. **Zero context needed** — anyone anywhere gets it without school knowledge.
5. **Clean payoff** — the answer is clear, true and satisfying by the last line (the gap really closes).
Make the highest total (ties → the one with a number or a "you" in the hook). Facts: 2–3 web searches max.
Log `"bucket": <1-7>` with the video.

Proven shapes inside bucket 1 (best first, update from data): **animal with a real human job** (Tama the station cat 196%
watched, 23 likes/1k) · **kid/teen who did something huge** (lighthouse girl 137%) · **animal loyalty with a
number** (Greyfriars Bobby 14 years) · unlikely friendship · tiny act → giant result · absurd-but-true history.
Idea pool (check facts, skip if done): Stubbs the cat, honorary mayor of Talkeetna for ~20 years · Cher Ami,
the pigeon credited with saving ~194 trapped soldiers (WWI) · Hachikō waiting at Shibuya station ~10 years ·
Sergeant Stubby the WWI dog · Simon the ship's cat (Dickin Medal) · Togo & Balto, the 1925 serum run dogs ·
the Great Emu War (Australia 1932) · Owen the baby hippo and Mzee the old tortoise · Jim the Wonder Dog ·
Bobbie the Wonder Dog who walked ~2,500 miles home (1924) · Unsinkable Sam ("sailors said") ·
Lin Wang the war elephant · Laika only if the ending is warm · Mary Anning, the girl who found sea dragons.

## C. Script (22–27 s, 58–72 words, 6–7 lines) — every line earns the next
- **Line 1 (0–3 s) = the hook**: ≤ 8 words, said in under 3 s (check with `tools/hookcheck/beats.py`), the
  strangest fact FIRST, place/year later in line 2. Our 6 hooks so far took 4–4.7 s — too slow. Formulas that work:
  "A cat once ran a real train station." · "This little dog waited … for fourteen years." ·
  "An army once lost a war… to birds." No "Did you know", no greetings, no date as the first word.
- Lines 2–3: the setup in plain words + an open loop ("But nobody expected what she did next…"). The "But…"
  line gets `"trans": "black"` (one dip to black = the turn) — taken from the Zack-D-style format.
- Lines 4–5: two surprising, concrete details (numbers, names, a funny detail) — escalation.
- Line 6: the emotional peak / payoff.
- **Last line echoes line 1's words** so the end flows straight back into the start (loop = rewatches —
  our best video was watched 196% because of this). Never end with "subscribe" or a question in the voice.
- Words a 10-year-old knows; "…" before every reveal; one idea per line.

## C2. Delivery = voice acting (Aizaz's rule, 2026-12-16): never one flat pace
A narrator on one speed and one pitch is boring; the reels that hook people speed up, slow down, whisper, get
excited and leave pauses. The voice (ElevenLabs Nixon, model eleven_v4) ACTS audio tags written in square brackets
— tested: tags are not spoken (`[whispers]` 0.06 s) and `[pause]` gives a real ~0.7 s pause. Put them ONLY in the
spoken text (`"say"` in toon2d, `"spoken"` in toon3d) — never in captions/`"text"`; the tools skip them for timing.
Run hookscore/beats on the lines WITHOUT tags.
- Every video: 4–6 tags, at most one per line, so the voice changes at least 4 times:
  - hook: `[excited]` (wow fact) or `[curious]` (question) or `[whispers]` (a secret: "[whispers] Your brain does this every night…")
  - setup / details: `[rushed]` on a fast list of facts (energy), plain on calm lines (contrast needs calm lines too)
  - before the twist: `[pause]` then the "But…" line with `[dramatic tone]`
  - the emotional beat: `[softly]` or `[sad]`; a funny beat: `[laughs]`
  - payoff: `[excited]` or `[warm]`; the loop line back to the hook: `[whispers]` works well
- Punctuation shapes pace too: "…" = a beat, "!" = lift, "?" = rising question, short sentences = speed.
- Other tags it acts: `[sighs]`, `[gasps]`, `[short pause]`, `[long pause]`, `[slows down]`, `[shouts]` (rarely).

## C3. Two languages, one picture (Aizaz's rule, 2026-12-16)
Every video has TWO voice versions of the same picture: **English (Nixon) → YouTube**, **Hindi (ElevenLabs
"Bunty — Reel Perfect Voice", FZkK3TvQ0pjyDmT8fzIW) → TikTok** (and Instagram once Aizaz connects it). Reason:
the English videos do not travel on TikTok; his TikTok audience is Hindi/Urdu speakers.
- Write the English line first, then its Hindi twin on the same line of the JSON:
  `say_hi` (toon2d) / `spoken_hi` (toon3d) = what Bunty SAYS, in **Devanagari**; simple everyday Hindustani that
  Urdu speakers understand too (कुत्ता, घर, लेकिन, बहुत — not heavy Sanskrit words); English loan words are fine
  (कार, पेट्रोल पंप). Numbers as words (उन्नीस सौ तेईस, not 1923). Same meaning and the same beat as the English
  line, at most ~20% more words (a long Hindi line is sped up max 1.12x; longer still makes the video longer).
  The SAME voice acting: one audio tag per line, in English brackets (`[whispers] लेकिन बॉबी ने हार नहीं मानी।`).
  The Hindi hook must also be under 3 s.
- `cap_hi` (toon2d) / `text_hi` (toon3d) = the caption, the same sentence in **Roman Hindi** ("Lekin Bobbie ne
  haar nahi maani.") — readable in both Pakistan and India. toon2d: `hi_hi` = Roman words to show yellow.
  Optional `"text_hi"` on a `hero`/`location` item; otherwise the English one is shown (numbers read fine).
- Sync is automatic and checked: each line gets one slot as long as the longer read; both voices start every
  line at the same moment, so the shot on screen always matches the line being spoken. The run STOPS if not
  (`out/sync_report.txt` for toon2d, `sync_report.txt` for toon3d). Never post a version that failed the check.
- If the Hindi voice fails (exit 6 / no `short_hi.mp4`), TikTok gets the English video as before; say so in the
  WhatsApp message.

## D. Visuals (the 3D look is the brand — make shot 1 irresistible)
- **D0 — SHOW IT (Aizaz's rule since 2026-12-14, both styles, overrides everything below):** every shot shows
  the exact thing its line says; the story must work with the sound OFF. The 12-14 Earth video failed this (only
  the kid on park/blue/road backdrops while the voice talked about tunnels, the core and the ocean) and Aizaz
  called it unacceptable. Missing a place/object/animal in the library is never a reason to skip it: build it
  (3D: `toon3d/PIECES.md`; 2D: add the new set/prop kind to the 2D engine), use it, keep it for next time.
  Big viral 3D Shorts (Zack D. Films style) show the IDEA happening — the cut-away, the inside view, the
  transformation — not a mascot talking. Max ONE plain-backdrop shot per video.
- **Shot 1** = the hook SITUATION with the hero big in it (the kid at the edge of a giant hole; the bear in
  uniform) — the strange thing must be visible in frame 1. Hero in CLOSE-UP (lens 60, fstop 1.6, dist 3.6–4.4 for one character or
  5.5–6 if two share the shot, `"mood": "cinema"`), already moving
  (happy/wave/run), cam `punch` or `push`. Never a wide establishing shot, never `studio` first.
- The hero keeps the SAME look/colours in every shot (viewers must recognise "the cat" instantly).
- Max 2 `studio` shots; alternate close/wide; the reveal line gets `punch` + a pose change (`shock`/`cheer`).
- The big number of the story appears as the `hero` word on screen (e.g. "14 YEARS").
- Last shot mirrors shot 1 (same set + framing) so the loop is seamless.
- Clean, premium look: warm light (day/sunset beats night unless the story needs night), long lens + blurred
  background on close/medium shots, `cinema` mood on the hook/emotion/reveal shots, 1–2
  characters per shot (a busy frame looks cheap), hero in the centre third, nothing cut by the frame edge.
- **Smooth transitions are automatic** (0.35 s cross-fade between shots; a white flash before every `punch`
  shot). Use `"trans"` on a shot to choose: `fade` (default), `dissolve`, `white` (flash, for reveals),
  `slide`, `slideup`, `circle`, `blur`, `cut`. Use `white` max 2×, `slide` for "meanwhile / then" moments.

- Experiment idea for later (one week, judged by data, not mixed into the story days): the "what if / you"
  format the big Zack-D-style channels use — "If you…" hook → "some people think…" → "But…" twist → 2–3
  examples that build → payoff that answers the hook.

- **STYLE A/B TEST (owner's decision, 2026-12-13 → 2026-12-27):** the daily Short alternates between the 2D+3D
  style (`toon2d/`, even days counted from 2026-12-13) and the Blender 3D style (`toon3d/`, odd days). Log `style`
  (`mix2d3d` / `blender3d`) on every video. In section A, compare the two styles (avg views, % watched, likes/1k)
  as well as topics; don't change the style schedule yourself — Aizaz picks the winner after the test.

## E. Packaging
- Title ≤ 50 chars + 1 emoji + `#shorts`, says the hook in different words ("This Cat Ran a Real Train Station 🐱").
- Description: 2 lines (no spoiler) + 1 easy question to get comments (we have 0 comments on every video):
  e.g. "Would you hire a cat as your boss? 🐱" — then the hashtags from the runbook.
- 8–12 tags: the hero (cat, dog…), the place, "true story", "cute", "animated story", "3d animation".

## F. Rules that protect the channel
- Every video = a different true story, original script, real facts (YouTube demonetises mass-produced
  look-alike content). No living private people, no gore/politics/religion.
- One experiment at a time; judge it only after 3+ days of data. Don't chase one lucky video.
