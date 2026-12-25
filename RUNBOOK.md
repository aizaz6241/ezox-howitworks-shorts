# EZOXIFY / Curiboo Toons: daily Short in the "2D characters in a 3D world" style

Owner's decision (Aizaz, 2026-12-23): every new video must look and feel like `projetos/lago` (video ywZbHtf_qNI, "One Pizza-Sized Hole Swallowed a Whole Lake"): the same world, characters, camera, object-passes-the-lens transitions, captions, voice, sound and ending. Do not change the engine (`engine/`), the line style, the caption style or the light. The daily work is the story, the places, the gestures, the camera and the sound.

Everything lives on branch `historias`. `engine/` is an adapted copy of "Histórias em código" by LABS (https://github.com/paullabs/historias-em-codigo): free to use, monetise and modify, never to be sold; keep `engine/LICENSE` and the credit in README.md.

## 0. Setup (3 min)
`git clone -b historias https://github.com/aizaz6241/ezox-howitworks-shorts /home/claude/hist && cd /home/claude/hist && bash tools/setup.sh`
Then read, before writing anything: this file, `LIBRARY.md`, `APRENDIZADOS.md`, and ALL files of `projetos/lago/` (the reference). For small details read `engine/motor/*.py`.

## 1. Topic (this decides the views. Owner, 2026-12-24: the style is good, the topics were boring and useless: "I would not watch it myself")
**What the numbers say (24 Dec 2026, read `topicos_dados.md`).** 22 of our Shorts: median 1,042 views, none over 2,469. Channels with the SAME look and the SAME kind of topic ("a strange thing that happened once to someone") have the same ceiling: median 1,333 and 1,462; one of them made our lake story and got 1,402. Channels with a similar look but topics that concern the viewer or open a secret get 30,000 to millions, also when they are weeks old. So "true story that sounds fake" is NOT enough.

**The test. A topic must pass all four, or it is thrown away:**
1. **"Why should I care?"** in one second, for someone who knows nothing about it. It is about YOU (your car, house, body, dog, plane seat), or it opens something SECRET (a hidden place, a hidden trick, a reason nobody told you). A curiosity about a dead stranger, an old film, a lake or an experiment fails.
2. **An open question in the title** that cannot be guessed, and a payoff the viewer can repeat to a friend or use one day.
3. **Frame 1 shows a person in trouble or a door that is opening**, not only a big object.
4. **Proven demand.** `youtube_make_api_get_request` on https://www.googleapis.com/youtube/v3/search (part snippet, type video, videoDuration short, order viewCount, publishedAfter = today - 60 days, relevanceLanguage en, regionCode US, maxResults 12, q = the topic), then /youtube/v3/videos (part statistics,snippet) for the views. Pass = at least 3 different small channels over 20,000 on that topic or the same shape of topic. Everything under 5,000 = drop it. If the topic is crowded, keep the shape and change the subject. Never copy a script, title or picture of another video. These reads are free of Zapier tasks; use at most 8 searches a run.

**Three lanes, take turns (write the lane in log.json as `bucket`):**
- `secret_place`: a hidden door, room, tunnel, city, a building that is not what it looks like. True places only.
- `dont_do_it`: "If X happens, DON'T do Y": the thing everybody does by instinct is wrong, here is why and what works. Only official safety advice (government, fire service, aviation, Red Cross), two sources; nothing medical that needs a doctor; the correct action must be said clearly before the loop line.
- `hidden_reason`: why an everyday or old thing is made in that strange way, with a trick or a trap inside it.
A one-off old story is allowed only if it sits inside one of these lanes.

**Bank (verify facts and demand first, cross out when used):**
secret_place: ~~the man who broke his basement wall and found a city for 20,000 people (Derinkuyu)~~ (used 2026-12-24, `galinha`); the fake houses in London with nothing behind the doors (Leinster Gardens); the fake town built on the roof of a bomber factory (Boeing, Seattle); ~~the hidden room behind Lincoln's head (Mount Rushmore)~~ (used 2026-12-24); ~~the hotel wall that hides a 25-ton door~~ (used 2026-12-24, `hotel`); the station under New York that trains still pass but nobody may enter (old City Hall); ~~the crew's hidden bedroom on a plane~~ (used 2026-12-24).
dont_do_it: ~~your car goes into water~~ (used 2026-12-24); ~~the calm strip on the beach (rip current)~~ (used 2026-12-24); stuck elevator, do not climb out (6 of 8 rivals over 49,000 on 24 Dec); you fall through ice; pan on fire in the kitchen; ~~a power line falls on your car~~ (used 2026-12-24); you step in quicksand; your hair stands up in a storm.
hidden_reason: the tiny hole in every plane window; ~~why ships have a big nose under the water~~ (used 2026-12-24); why old castles hide a trap in the stairs (check, historians disagree); why trains throw sand on the rails (9 rivals over 28,000, best 514,181 on 24 Dec).

- List 6 candidates from at least two lanes, score 1-5: care in one second / secret or danger / demand found (write the numbers) / payoff you can use or repeat / can we show it beautifully. Make the highest; write the table in `projetos/<slug>/fontes.md`.
- Nobody famous and alive, no politics, religion or wars of today, no gore. Never a title already in `log.json` or a topic in `temas_antigos.txt`. Done in this style: lago, nessie, carro (sinking car), aviao (crew bedroom on a plane), nariz (ship with a nose), moeda (barber who shaved coins, lines on the edge), pato (rip current), elevador (elevator that falls up, hidden iron block), tunel (cowboy who vanishes, hidden floor under a theme park).
- Research: 2-3 searches, then open the pages. Every fact and number in at least two sources, in `fontes.md`. If sources differ, use the safe wording. Dialogue lines belong to unnamed cartoon characters.

## 2. Script: 50-60 s, 160-195 words, `projetos/<slug>/falas.json`
Rebuilt 2026-12-24 from seven scripts of Shorts with millions of views that Aizaz sent (measured: 149-251 words, sentences of 7-14 words; ours had 141-143 words and 5-6 word sentences that sounded like a list of headlines). Learn the shape, never copy a line, a character or a plot. Model of our own: `exemplo_roteiro.md`.

**We tell ONE small story about ONE person, not a list of facts.** Aizaz (2026-12-24): take the IDEAS from the hit scripts (how they open, hook, hold the suspense, end), do not write the same kind of script every day. Choose the shape that fits the topic, never the same shape twice in a row, and write it in log.json as `shape`:
- `on_purpose`: a person does a stupid-looking thing on purpose and is proved right (the eight beats below).
- `trick_falls`: somebody's clever trick works better and better, until one small quiet thing ruins it.
- `you_are_there`: the viewer is inside the danger, second person, a clock is running, every instinct is wrong.
- `mystery`: something strange keeps happening, everybody has a wrong explanation, the real one comes last.
What stays the same in all of them: an open question in line 1, a person who wants something, each sentence caused by the one before, it gets worse before it gets better, the reason only near the end, a last laugh, the loop. The eight beats, as a guide for `on_purpose`:
1. **A person does something that looks stupid, on purpose** (or something is going wrong right now). One sentence with the contradiction inside it, under 3 s.
2. **"You see, ..."** what is at stake, in one or two sentences: a race, a job, a last night. There is a rival who does it the normal, "right" way.
3. **People laugh.** A boss, a mayor, a town. A joke or a nickname that will come back at the end.
4. **The rival is winning.** Our person looks wrong and does not explain. Never explain here.
5. **It gets worse in threes** (day one, day two, day three; each step shorter and worse).
6. **Disaster**, the worst moment, one clear picture.
7. **The stupid thing saves everybody. Only now the reason**, two or three sentences at most, with one thing the viewer has felt with their own body ("Ever ...?").
8. **The joke comes back** as the last laugh, then the open loop line.
Checks before the voice: does every sentence follow from the one before (but, so, then, meanwhile), or could two be swapped? If they can be swapped, it is a list: rewrite. Is the answer given away before beat 6? (Nessie told that the floats were in the humps BEFORE she sank: no suspense left.) Does the viewer know what the person wants by second 8? Is every line something a person does, says or sees?
**Truth.** The rule of nature or the trick must be real, with two sources. The little story around it may be invented when the characters are unnamed: then never say it really happened, never write "invented by" or a year, no "TRUE STORY" tag on the thumbnail, and the description says "The story is made up. The science is real." A real event keeps its real facts.
- **Line 1** max 12 words, starts with a clear hard word. 46 % of viewers swipe away in the first seconds (Studio, Dec 2026): rewrite line 1 and frame 1 until a stranger would stop. No place names, dates or names in the first 5 s. No "A ..." opening (it was heard as "Behold").
- Mix short and long sentences, spoken English, a new picture every 3-4 s.
- 2 very short character lines (2-4 words, comic timing, own voice and lip-sync).
- **Ending loops**: the last line is an open phrase that line 1 completes ("All because of..." -> "One pizza-sized hole..."), and the last picture matches the first one. Aizaz loves this; keep it every time.
- Simple English a 12-year-old knows. Every sentence must be drawable.
- `tts` = spelling for hard names (same number of words). `pausa` = gap after the line (.06-.20 s), `max` = longest pause inside it.
- `export ELEVEN_API_KEY=...` (environment only, never in a file, commit or message). `$PY tools/voz.py projetos/<slug>` then `$PY tools/narra.py projetos/<slug>`: gives NQ (total frames, 30 fps) and the frame of every word. Those numbers drive EVERYTHING. If ElevenLabs refuses: `--kokoro`.
  ($PY = ~/rt/venv/bin/python)

## 3. Scenes: 11-14 of them, 2.5-5 s each. Write in this order, copying the structure of `projetos/lago`
1. `plano.py`: NQ, CORTES (cut frames in the gaps between lines), CLIPES (camera keys with `mov.chave`), EMENDAS (a different object each time, moving the way the camera moves), shared motion functions used by both 3D and 2D.
2. `mundo.py`: `from pecas3d import *`, one function per scene. Reuse LIBRARY.md; BUILD what is missing properly (real shapes, texture, wear), never a grey box or "make do". A new reusable piece goes into `biblioteca/pecas3d.py` + a line in LIBRARY.md. Scene letters are function names: do not name helpers with them (F and S from the engine are drawing helpers: use `cheio(...)` for fills).
3. `cena2d.py`: `from elenco2d import *`, one function per scene.
4. `som/cena.py`: effects on the exact frame where the picture shows them, music that follows the story, silence before the biggest moment, first word of the video clean (no music in the first ~25 frames).
Every sentence must be SHOWN while it is said: numbers as big yellow words or a measuring line, counts that pop up one by one, cutaways for what is hidden.

### Framing rules (learned)
- Captions sit at 72 % of the height. Keep heads and the action above that; aim the camera target low so the action moves up. Keep the right edge below the middle free (app buttons).
- Characters 2.5-4.5 m from the lens, big events 20-40 m behind them. Always something near the lens, something in the middle, something far, something alive.
- The hero prop must never cover a face. Two people must not hide the event: put them at the sides (x about -.9 and +1.4).
- Lattices, posts and trees must not cross faces. Seen from a bluff, ground under a whirlpool or pit must be lowered or it pokes through.
- `ab` 3-5 for wide views (all sharp), default for close scenes. Lamps in closed rooms: 70-90 W.
- Titles 110-250 px at y about 330; `titulo(..., P=...)` keeps the text inside the screen; labels on 3D boards need `escrito`.
- One label per thing: numbers over moving objects disappear after ~30 frames.

## 4. Check cheaply before the full render
- `tools/prova.sh projetos/<slug> A 0,30,60` then `$PY tools/folha.py projetos/<slug> /tmp/f.jpg A,B 6` and LOOK at the picture. 3-4 frames per scene first; fix; then a movement check of every scene with `0-90:9`.
- `$PY engine/motor/continua.py projetos/<slug>`: the camera never stops. `$PY engine/historia.py som projetos/<slug>`: the voice must be 8 dB or more above the background in every line.
- Ask of each frame: can I tell what is happening without sound, on a phone? Is a hand, foot or face wrong? Is anything cut, floating, inside something, or jagged (ground shadows on water)?

## 5. Full render on GitHub (20 machines, 40-75 min)
`tools/envia.sh projetos/<slug>` then call `$PY tools/espera.py projetos/<slug>` again and again until it prints DONE (each call waits up to 9 min; run it in the foreground with a 10-minute timeout). FAILED tells how to rerun. To redo one scene: `tools/envia.sh projetos/<slug> H`.
If GitHub does not work at all: render here with `ESC` 45, 6 samples through `engine/motor/cena3.py` + `compoe.py` scene by scene (4-5 hours).

## 6. Final
`tools/final.sh projetos/<slug>` must end with REVIEW OK (it takes ~8 min, run it with a 10-minute timeout). Then LOOK at `_final/folha.jpg` and `_final/trocas.jpg`, and at 3 full-size frames. A visible fault: fix and redo that scene only. Never post a video that failed the review.
Thumbnail: `$PY tools/thumbnail.py --frame <best clean frame from _k> --font engine/motor/fontes/ArchivoBlack-Regular.ttf --out projetos/<slug>/_final/thumb.jpg --line "THIS HOLE" --line "ATE A LAKE" --hi LAKE --tag "TRUE STORY" --shift 260` (3-6 words, not the title). Look at it.
**Cover frames.** On the YouTube home shelf our custom thumbnail was not shown: YouTube took a frame from the middle ("FLOATS / the humps.") that means nothing to a stranger (Aizaz's screenshot, 24 Dec). So: every big word on screen must make sense alone and raise a question ("6 IN", "NO DRIVER!"), at most 3 words, and it must not give the answer. Check it on `_final/folha.jpg`: would a stranger stop at any of these frames?
**Title.** Write 10, keep one. 4-8 words, 45 characters at most, no emoji, no hashtag. It holds a contradiction or an open question and NOT the answer. Test: after reading only the title, does a stranger ask "why?" or "how?", and is he unable to guess it? If he can say "ok" and scroll on, throw it away ("This Robot Really Found the Loch Ness Monster" gave the answer itself). Shapes: Why + a thing that looks wrong ("Why Perfect Railroads Don't Work"); The + person or thing + impossible verb ("The Train That Drank at 60 MPH"); Never / Don't + the instinct. The video must really answer it. Titles of other channels are examples only, never reuse them.
**Description.** Line 1: the situation, open, no answer. Line 2: the stakes or the strangest detail, as a question. Then one easy question to answer in a comment, then "The story is made up. The science is real." when that is so, then 3-5 hashtags with #shorts. Never the ending. It matters little for views (the biggest channel of this look only repeats the title there), so do not lose time on it; 97 % of our views come from the Shorts feed, where line 1 and the first frame decide. Same teasing first line for TikTok and Instagram.
`tools/publica.sh projetos/<slug>` prints the two public links (both must show 200).

## 7. Log and learn
Mondays and Thursdays only: one YouTube Analytics read through Zapier (`youtube_make_api_get_request`, url https://youtubeanalytics.googleapis.com/v2/reports, querystring {"ids":"channel==MINE","startDate":"<today - 45 days>","endDate":"<today>","dimensions":"video","metrics":"views,engagedViews,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained","sort":"-views","maxResults":"50"}); save it as `yt_report_latest.json`, match the video ids with `log.json` (numbers lag 2-3 days). Compare the three lanes by engagedViews/views (about 50 % now; aim for 65 %+) and by views. After 9 videos in the new lanes: drop the worst lane, double the best one, and write it here. If it fails, go on without it.
The log date is the Asia/Karachi date on which the run STARTED, even when the upload happens after midnight.
Append to `log.json` (same fields as the last entry), add 1-3 honest lessons to `APRENDIZADOS.md`, add new pieces to LIBRARY.md, commit and push to `historias`.
