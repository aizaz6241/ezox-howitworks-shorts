# EZOXIFY / Curiboo Toons: daily Short in the "2D characters in a 3D world" style

Owner's decision (Aizaz, 2026-12-23): every new video must look and feel like `projetos/lago` (video ywZbHtf_qNI, "One Pizza-Sized Hole Swallowed a Whole Lake"): the same world, characters, camera, object-passes-the-lens transitions, captions, voice, sound and ending. Do not change the engine (`engine/`), the line style, the caption style or the light. The daily work is the story, the places, the gestures, the camera and the sound.

Everything lives on branch `historias`. `engine/` is an adapted copy of "Histórias em código" by LABS (https://github.com/paullabs/historias-em-codigo): free to use, monetise and modify, never to be sold; keep `engine/LICENSE` and the credit in README.md.

## 0. Setup (3 min)
`git clone -b historias https://github.com/aizaz6241/ezox-howitworks-shorts /home/claude/hist && cd /home/claude/hist && bash tools/setup.sh`
Then read, before writing anything: this file, `LIBRARY.md`, `APRENDIZADOS.md`, and ALL files of `projetos/lago/` (the reference). For small details read `engine/motor/*.py`.

## 1. Topic (the story is most of the views)
- **True stories that sound fake.** The viewer must think "no way", understand it in one second, and want the answer. Not something everybody has seen in every other Short, not obscure trivia nobody cares about, nothing dry.
- Must have: ONE giant strange object or event that fills frame 1 (a giant object in frame 1 is the only thing that ever doubled views), stakes that grow, a funny human side, a surprising but satisfying end. Nobody famous and alive, no politics, religion or wars of today, no gore; pick stories where the ending is not a tragedy.
- Vary it: engineering, nature, inventions, animals, weird history, disasters without victims. Never the same kind twice in a row, never a title already in `log.json`.
- List 6 candidates, score 1-5 each: visible in frame 1 / "no way" factor / stakes and comedy / payoff with a number / can we show it beautifully with what is in LIBRARY.md plus a few new pieces. Make the highest.
- `temas_antigos.txt` lists even older topics: do not repeat those either.
- Ideas not used yet (verify first): the Pig War of 1859 (a sample was made, never posted; pieces ready in `biblioteca/porco2d.py`); the Dutch warship disguised as a tropical island (1942); beavers dropped by parachute in Idaho (1948); Chicago lifting whole hotels with the guests inside (1850s); the baboon who worked as a railway signalman; the exploding whale of Oregon (1970); 28,000 rubber ducks lost at sea; the inflatable tanks of the Ghost Army; moving the Cape Hatteras lighthouse; the day Sweden switched sides of the road (1967); the Arctic town where the sun is a mirror.
- Done already: Lake Peigneur (lago), the Loch Ness film monster (nessie).
- Research: 2-3 searches, then open the pages. Every fact and number must be in at least two sources; write them in `projetos/<slug>/fontes.md`. If sources differ, use the safe wording. Dialogue lines belong to unnamed cartoon characters.

## 2. Script: 40-60 s, 105-140 words, `projetos/<slug>/falas.json`
- **Line 1 is the whole story in under 3 s**, max 8 words, a statement, starting with a clear hard word ("One pizza-sized hole swallowed an entire lake."). No "A ..." opening (it was heard as "Behold").
- Then a **dopamine loop**: every 3-4 s a new place, number, twist or joke. Set the scene in a few dry funny words ("Ten feet deep. Very, very boring."), problem, "But right under that lake...", it grows, it gets absurd, the human question ("And the miners?"), one last surprise.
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
`tools/publica.sh projetos/<slug>` prints the two public links (both must show 200).

## 7. Log and learn
Mondays and Thursdays only: one YouTube Analytics read through Zapier (`youtube_make_api_get_request`, url https://youtubeanalytics.googleapis.com/v2/reports, querystring {"ids":"channel==MINE","startDate":"<today - 45 days>","endDate":"<today>","dimensions":"video","metrics":"views,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained","sort":"-views","maxResults":"50"}); save it as `yt_report_latest.json`, match the video ids with `log.json` (numbers lag 2-3 days). Data decides HOW (hook shape, pace, first picture, length), never narrows the topics. If it fails, go on without it.
The log date is the Asia/Karachi date on which the run STARTED, even when the upload happens after midnight.
Append to `log.json` (same fields as the last entry), add 1-3 honest lessons to `APRENDIZADOS.md`, add new pieces to LIBRARY.md, commit and push to `historias`.
