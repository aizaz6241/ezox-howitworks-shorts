# EZOXIFY / Curiboo Toons: daily Short in the "2D characters in a 3D world" style

Owner's decision (Aizaz, 2026-12-23): every new video must look and feel like `projetos/lago` (video ywZbHtf_qNI, "One Pizza-Sized Hole Swallowed a Whole Lake"): the same world, characters, camera, object-passes-the-lens transitions, captions, voice, sound and ending. Do not change the engine (`engine/`), the line style, the caption style or the light. The daily work is the story, the places, the gestures, the camera and the sound.

**Since 2026-12-25 section 2 decides over `projetos/lago`, every older film and every older lesson for script, hook, speed, breaths, music level, number of places, words on the screen and ending** (Aizaz's order after comparing us with 8 viral Shorts). Look, characters, camera, transitions and captions stay exactly as in lago.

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
**First result of the lanes (public counters, 26 Dec 2026, 11 videos):** hidden_reason 24,577 / 21,517 / 16,162 (all three good); secret_place 31,922 / 1,815 / 1,669 / 1,452 / 1,332; dont_do_it 2,254 / 1,396 / 1,045. So until the numbers say something else: about every second video hidden_reason, the others secret_place, dont_do_it only with a very strong demand. Careful: the four secret_place videos with few views were uploaded within 10 minutes on 25 Dec, together with a dont_do_it one; that may have cost them views too (not proven).

**Bank (verify facts and demand first, cross out when used):**
secret_place: ~~the man who broke his basement wall and found a city for 20,000 people (Derinkuyu)~~ (used 2026-12-24, `galinha`); ~~the secret room on top of the Eiffel Tower~~ (used 2026-12-27, `torre`); the fake houses in London with nothing behind the doors (Leinster Gardens); the fake town built on the roof of a bomber factory (Boeing, Seattle); ~~the hidden room behind Lincoln's head (Mount Rushmore)~~ (used 2026-12-24); ~~the hotel wall that hides a 25-ton door~~ (used 2026-12-24, `hotel`); the station under New York that trains still pass but nobody may enter (old City Hall); ~~the crew's hidden bedroom on a plane~~ (used 2026-12-24).
dont_do_it: ~~your car goes into water~~ (used 2026-12-24); ~~the calm strip on the beach (rip current)~~ (used 2026-12-24); stuck elevator, do not climb out (6 of 8 rivals over 49,000 on 24 Dec); you fall through ice; pan on fire in the kitchen; ~~a power line falls on your car~~ (used 2026-12-24); you step in quicksand; your hair stands up in a storm.
hidden_reason: ~~why manhole covers are round~~ (used 2026-12-27, `tampa`); ~~the hole in the pen cap~~ (used 2026-12-25, `caneta`); ~~why planes still have ashtrays~~ (used 2026-12-28, `cinzeiro`); why elevators have mirrors (9 of 9 over 22,000, best 210,546); ~~the road to nowhere full of loose stones (runaway truck ramp)~~ (used 2026-12-27, `rampa`); ~~the tiny hole in every plane window~~ (used 2026-12-25, `dedo`); ~~why ships have a big nose under the water~~ (used 2026-12-24); why old castles hide a trap in the stairs (check, historians disagree); ~~why planes dim the lights before landing~~ (used 2026-12-26, `livro`); ~~escalator brushes~~ (used 2026-12-25, `escada`); why trains throw sand on the rails (on 26 Dec again 9 of 9 rivals over 35,000; 9 rivals over 28,000, best 514,181 on 24 Dec).

- List 6 candidates from at least two lanes, score 1-5: care in one second / secret or danger / demand found (write the numbers) / payoff you can use or repeat / can we show it beautifully. Make the highest; write the table in `projetos/<slug>/fontes.md`.
- Nobody famous and alive, no politics, religion or wars of today, no gore. Never a title already in `log.json` or a topic in `temas_antigos.txt`. Done in this style: lago, nessie, carro (sinking car), aviao (crew bedroom on a plane), nariz (ship with a nose), moeda (barber who shaved coins, lines on the edge), pato (rip current), elevador (elevator that falls up, hidden iron block), tunel (cowboy who vanishes, hidden floor under a theme park).
- Research: 2-3 searches, then open the pages. Every fact and number in at least two sources, in `fontes.md`. If sources differ, use the safe wording. Dialogue lines belong to unnamed cartoon characters.

## 2. Script: 18-25 sentences, 170-225 words, about 60 s, `projetos/<slug>/falas.json`
**Why these rules (measured 2026-12-25, 8 Shorts with 15-40 million views that Aizaz sent, against 12 of ours).** Aizaz: "our narrator is too fast, you forget what was said before, the story does not settle". The numbers agree. In the first 10 s they start 2.8 sentences, we started 6.8. Their sentence has 10.4 words, ours had 5.8. While speaking they do 228 words a minute, we did 264. Their voice falls at the end of 71 % of the sentences, ours of 45 %. Their narrator is 18 dB above music and effects, ours was 10. The total number of words is the same. So: not fewer words, but FEWER, FULLER SENTENCES, a natural speed and a breath after each. `tools/regras.py` checks this; a script that breaks a rule gets no voice and no render.

**One sentence = one line of falas.json** (the breath comes between lines). The rules:
- 18 to 25 sentences, 170 to 225 words, 8.5 to 12.5 words on average, never more than 22 in one. At most a quarter of them have 4 words or fewer: keep the short ones for a joke, a shock or a character line.
- **Join, do not chop.** A sentence carries one whole thought: who does what, and why, or what happens because of it. Join with because, so, but, until, and, when, except. Wrong: "He presses the button. Nothing. So he knocks. It's locked." Right: "He presses the call button, but nobody comes." / "So he knocks on the closet, and finds out it's locked with a secret code."
- **Line 1 is a small story, not a riddle:** 8 to 18 words with WHO, WHAT he does and the PROBLEM inside. Wrong: "This elevator is falling. Up." Right: "This man sails to work every day with a giant red nose on his ship, and everybody laughs." Starts with a clear hard word, no "A ..." opening (it was heard as "Behold"), no place names, dates or names in the first 5 s. Frame 1 shows exactly this problem.
- At most 4 sentences start in the first 10 s. By then the viewer knows the person, the wish and the obstacle.
- **One thread.** One person, one wish, one object that keeps coming back (the gap: a fist, two fingers, a matchstick). At most 6 places in the whole film, best 3 or 4: one world, seen again and again. A list of places, facts or numbers is thrown away, also when every fact is good.
- Read it aloud once: can somebody who heard it one time retell it in three sentences? If not, simplify the story, not only the words.

**We tell ONE small story about ONE person, not a list of facts.** Take the IDEAS from the hit scripts (how they open, hook, hold the suspense, end), never a line, a character or a plot. Model of our own: `exemplo_falas.json` (the crew bedroom told again under these rules; do not use the topic again). Choose the shape that fits, never the same twice in a row, and log it as `shape`:
- `on_purpose`: a person does a stupid-looking thing on purpose and is proved right.
- `trick_falls`: somebody's clever trick works better and better, until one small quiet thing ruins it.
- `you_are_there`: the viewer is inside the danger, second person, a clock is running, every instinct is wrong.
- `wrong_hero`: somebody saves everybody from a danger that is not one, and the mistake spreads to more and more people; the explanation makes his effort even sillier (first used in `dedo`).
- `mystery`: something strange keeps happening, everybody has a wrong explanation, the real one comes last.
- `snowball`: one small embarrassing thing (a sound, a drip) pulls in bigger and bigger things, he tries to hide it, and the reason turns the nuisance into what saved him (first used in `caneta`).
- `guilty_secret`: everybody hunts for the culprit, only the viewer knows that it is the hero, who helps with the search; his panic explains the reason (first used in `cinzeiro`).
- `chase`: one lost thing pulls the hero on (inside at most 6 places).
Guide for all: 1 the problem in one sentence; 2 what he wants and what is at stake; 3 people laugh or explain it wrongly; 4 the other side is winning, never explain here; 5 it gets worse in steps; 6 the worst moment, one clear picture; 7 only now the reason, two or three sentences, with one thing the viewer has felt with his own body ("Ever ...?"); 8 the joke comes back as the last laugh.
Checks before the voice: does every sentence follow from the one before, or could two be swapped? If they can be swapped, it is a list: rewrite. Is the answer given away before beat 6? Is every line something a person does, says or sees?
**Truth.** The rule of nature or the trick must be real, with two sources. The little story around it may be invented when the characters are unnamed: then never say it really happened, never write "invented by" or a year, no "TRUE STORY" tag on the thumbnail, and the description says "The story is made up. The science is real." A real event keeps its real facts.
- 2 very short character lines (2-4 words, comic timing, own voice and lip-sync).
- Simple English a 12-year-old knows. Every sentence must be drawable.

**Ending: a test, clean against loop** (Aizaz, 2026-12-25: "some clean, some loop, later we look which one gets the better response"). Run `$PY tools/regras.py fim`: it says which one this video gets, so that both get the same number. BOTH finish the story first: the question is answered and the last laugh has landed.
- `clean`: the last line is a full sentence, the punchline, and the last picture is its picture. narra.py leaves half a second after it.
- `loop`: after the punchline ONE short open line that ends with "..." and that line 1 completes; the last picture matches the first one. It must make sense with line 1 behind it.
Write it in log.json as `ending` ("clean" or "loop"). Compare only when both have at least 10 videos with numbers in Analytics (averageViewPercentage, engagedViews/views, likes and subscribers per 1,000 views), inside the same lane where possible, then tell Aizaz; he decides.

**Voice.** `export ELEVEN_API_KEY=...` (environment only, never in a file, commit or message). `$PY tools/regras.py texto projetos/<slug>`, then `$PY tools/voz.py projetos/<slug>`, then `$PY tools/narra.py projetos/<slug>`: gives NQ (total frames, 30 fps) and the frame of every word, and ends with RULES OK or the problem. Those numbers drive EVERYTHING, so fix the voice before drawing anything.
- Leave `vel` out: the default is a natural speed. Never above 1.0 for the narrator.
- `pausa` = breath after the line. Leave it out for a normal sentence (.22 gives about .3 s of real silence). .36 to .46 after a joke, a shock, the worst moment and right before the reveal: that silence lets it sink in, and the picture should hold or react there. .16 before an answer that must come fast. `max` = longest pause inside a line.
- voz.py speaks a line again (up to 3 takes) when its last word does not come down, worst lines first, and only with credits the daily videos of the month do not need. An emphasised last word stays high: end sentences on a plain noun.
- `tts` = spelling for hard names (same number of words). If ElevenLabs refuses: `--kokoro`.
  ($PY = ~/rt/venv/bin/python)

## 3. Scenes: 11-16 of them, 3-6 s each, in at most 6 places. Write in this order, copying the structure of `projetos/lago`
1. `plano.py`: NQ, LUGARES = {scene: place name} (at most 6 different names, checked before the render), CORTES (cut frames in the gaps between lines), CLIPES (camera keys with `mov.chave`), EMENDAS (a different object each time, moving the way the camera moves), shared motion functions used by both 3D and 2D.
2. `mundo.py`: `from pecas3d import *`, one function per scene. Reuse LIBRARY.md; BUILD what is missing properly (real shapes, texture, wear), never a grey box or "make do". A new reusable piece goes into `biblioteca/pecas3d.py` + a line in LIBRARY.md. Scene letters are function names: do not name helpers with them (F and S from the engine are drawing helpers: use `cheio(...)` for fills).
3. `cena2d.py`: `from elenco2d import *`, one function per scene.
4. `som/cena.py`: effects on the exact frame where the picture shows them, music that follows the story, silence in the breath before the biggest moment, first word of the video clean (no music in the first ~25 frames).
Every sentence must be SHOWN while it is said, by what the people and things DO. **One thing at a time on the screen (2026-12-25):** the caption plus at most ONE extra (one big word, or one arrow, or one thought bubble), never two together, and none in most scenes; the viral Shorts mostly have only a small caption. Use a big word only for a number or a turn of the story. A scene now lasts as long as its sentence (3 to 6 s): let the camera and the acting carry it, no extra cuts to fill it.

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
- `$PY engine/motor/continua.py projetos/<slug>`: the camera never stops. `$PY engine/historia.py som projetos/<slug>`: the voice must be 15 dB or more above music and effects in every line (som.py lowers the background by itself; loud effects belong into the breaths between the sentences).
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
Mondays and Thursdays only: one YouTube Analytics read through Zapier (`youtube_make_api_get_request`, url https://youtubeanalytics.googleapis.com/v2/reports, querystring {"ids":"channel==MINE","startDate":"<today - 45 days>","endDate":"<today>","dimensions":"video","metrics":"views,engagedViews,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained","sort":"-views","maxResults":"50"}); save it as `yt_report_latest.json`, match the video ids with `log.json` (numbers lag 2-3 days). Compare the videos with an `ending` field in log.json (new rules) with the ones before them, clean with loop (section 2, Ending), and the three lanes, by engagedViews/views (about 50 % now; aim for 65 %+) and by views. After 9 videos in the new lanes: drop the worst lane, double the best one, and write it here. If it fails, go on without it.
The log date is the Asia/Karachi date on which the run STARTED, even when the upload happens after midnight.
Append to `log.json` (same fields as the last entry), add 1-3 honest lessons to `APRENDIZADOS.md`, add new pieces to LIBRARY.md, commit and push to `historias`.
