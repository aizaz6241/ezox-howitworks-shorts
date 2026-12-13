# EZOXIFY GROWTH PLAYBOOK — read before choosing today's story (≈5 min, keep it cheap)

Goal: every Short should be built to break out of the first test pool (we sit at ~1,000 views per video —
YouTube shows each Short to a small test group, then only pushes it further if people STOP swiping,
WATCH TO THE END / REWATCH, and LIKE/SHARE). Our job each day: learn from the last videos, then make the
next one sharper on exactly those three things.

## A. Learn (every run, before the topic)
1. ONE Zapier call (YouTube "Make API GET Request", tool_name `youtube_make_api_get_request`):
   url `https://youtubeanalytics.googleapis.com/v2/reports`, fail_on_errors `false`, querystring
   `{"ids":"channel==MINE","startDate":"<today − 45 days>","endDate":"<today>","dimensions":"video",
   "metrics":"views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained",
   "sort":"-views","maxResults":"50"}`. Save the whole result JSON to `$P/yt_report.json`.
   (If it fails: retry once, then skip this section and say so in the final message. Never block the video.)
2. `python3 $R/tools/yt_stats.py --report $P/yt_report.json --repo $R --today <YYYY-MM-DD>` → prints the
   report and writes `toon3d/performance.json`. Analytics lags 2–3 days: "too new" is normal.
   "⚠ MISSING" on an older video = YouTube never pushed it — mention it in the final message.
3. Read the last 15 lines of `toon3d/LEARNINGS.md`. Then APPEND 1–3 new lines (date, evidence with numbers,
   the lesson) — only real patterns, e.g. "cat-with-a-job 196% watched vs dog-loyalty 64% → more
   animal-with-a-human-job stories". Don't repeat a lesson; update it ("confirmed again: …").
4. **Results drive the video**: yt_stats prints a TEMPLATE = the best 3D video so far. Open that story file
   and build today's video on the same skeleton (same number of lines, same hook shape, reveal in the same
   place, same shot rhythm, looping last line) with a NEW true story of the best-performing topic type.
   Then improve the one thing the data says is weakest (few views → stronger hook + first shot;
   low % watched → cut words / faster middle; few likes → bigger feeling at the payoff).
5. Decide today's ONE experiment (change one thing vs the last videos: hook shape, length, first shot,
   topic type, title style) and write it in the log entry (`"experiment"`). Keep what wins, drop what loses.

## B. Pick the story — score 8 candidates, make the best
Write 8 TRUE candidate stories (not in `toon/log.json`), score each 1–5 on:
1. **Wait-what in 6 words** — the strangest fact fits in the first 6 spoken words.
2. **Cute hero on screen in second 1** — an animal or a kid we can show (our looks: dog, kid, man, woman,
   old, king, police, chef, scientist; cats/bears/birds are drawn as "dog" with style tweaks — prefer dogs, kids).
3. **Big feeling** — aww / wow / laugh. Sad endings only if the last line turns warm.
4. **Zero context needed** — a viewer anywhere in the world gets it without knowing history.
5. **Data fit** — matches what LEARNINGS.md says wins.
Make the highest total (ties → the one with a number in the hook). Facts: 2–3 web searches max.

Proven shapes (best first, update from data): **animal with a real human job** (Tama the station cat 196%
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

## D. Visuals (the 3D look is the brand — make shot 1 irresistible)
- **Shot 1** = the cute hero in CLOSE-UP (lens 60, fstop 1.6, dist 3.6–4.4 for one character or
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
