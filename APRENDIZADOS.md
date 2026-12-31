# Lessons (newest last). Add 1-3 per video, with numbers when there are any
**READ FIRST (2026-12-25): lessons below that praise very short hooks, fragments, many places or many words on the screen are out of date. RUNBOOK section 2 and tools/regras.py win.** Why: against 8 viral Shorts our films started 6.8 sentences in the first 10 s (they 2.8), had 5.8 words a sentence (they 10.4), spoke 264 words a minute (they 228) and kept the voice only 10 dB above the music (they 18). Our two best films so far had the longest sentences of the six on YouTube that were measured (6.1 and 6.9 words; only a hint).
2026-12-29, comparison with 22 Shorts that Aizaz collected (18 hits of 0.9 to 40 million, 4 weak ones of one airplane channel). **READ FIRST: the shapes and hooks of older lessons are out of date where they differ from "The story engine" in RUNBOOK section 2.**
- We lose people in the middle, not at the start. Stayed to watch (engagedViews / views): our hits 51-58 %, our flops 47-60 %, the same. Watched to the end: hits 89-95 %, eight of nine flops 56-82 % (exception: tunel 92 % and still 1,848 views).
- Speed, sentence length and breaths are now like the hits (they: median 10 words a sentence, about 210 words a minute with the breaths). Leave them alone.
- Loop endings: 1 of the 18 hits has one. But our four best English films loop too, so this proves nothing; the test goes on.
- Same airplane channel, same look: "a nail becomes a rivet" 40.4 million (six problems, six fixes), "where does your dog sit" 1,862 after a day (only information, nothing goes wrong). One pair, and the second is very young, so only a hint.
- Not only the script: 11 films went up in two blocks (25 and 27 Dec), 10 of them stayed under 3,500. One upload a day.

From the older styles (Dec 2026, about 25 videos):
- Almost every Short stopped at 870-1,350 views whatever the topic or retention. The only one that broke out (Popsicle kid, 2,139) had a giant strange OBJECT filling frame 1.
- Statement hooks beat question hooks. Hooks under 3 s. A loop line gave the best retention (Tama 197 % watched).
- Showing exactly what is said: +24 points watched and +70 % likes against generic pictures. Laugh payoffs earn likes.
- About 70 % of viewers are in the US.
2026-12-23, lago (first video in this style):
- Aizaz approved everything: animation, characters, sound (normal, not dramatic), voice, script and above all the loop ending.
- "A hole..." sounded like "Behold": start line 1 with a hard clear word and no music under it.
- Render: 1,556 frames in 20 jobs of 60-100 frames took 75 min because four slow jobs came last; 40-frame jobs balance better.
2026-12-23, nessie (second video in this style):
- 40-frame jobs worked: 1,503 frames in 36 jobs took about 50 min (lago needed 75). No scene had to be rendered twice, because every scene was looked at in motion (every 9th frame) before the full render.
- Build the main object first and look at it alone. One strong 3D "actor" used in 11 of 13 scenes (old, new, without humps, only neck) carries the whole story and saves most of the building time.
- Under water: use the clip key `ar` for the murk and draw light beams in 2D (`feixe2d`); a 3D beam disappears behind the murk. Leave `ESP`-style small text to `letra_m`, tiny font sizes space the letters badly. In cena2d.py never use the drawing helper F when there is a scene F: use `cheio`.
2026-12-24, topics (owner: "the topics are useless, I would not watch it myself"; checked with data, he is right):
- Better animation did not lift the ceiling: lago 914, nessie 1,173 views after a day, same as the old styles. The kind of topic is the ceiling. Data in `topicos_dados.md`, new rules in RUNBOOK section 1.
- Mistake in the old scoring: it asked "is it surprising and can we show it", never "why should the viewer care". Both videos were about a stranger's problem 40-50 years ago.
- Scripts, 2026-12-24 (seven scripts of hits sent by Aizaz, compared with ours): theirs is one person who looks wrong, is laughed at, and is proved right by a disaster; the reason comes last. Ours were lists of facts with the answer in the middle. New shape in RUNBOOK section 2, model in `exemplo_roteiro.md`.
2026-12-24, carro (third video in this style, first in the new lanes):
- YouTube upload through Zapier was refused all morning with 429 (too many requests), while TikTok and Instagram took the same file at once. The log entry has no video_id on purpose. After a 429 look at the uploads list (channels mine=true, then playlistItems) before the one retry; if it fails again, stop and tell Aizaz with the file link. The file host is not the cause: opening an upload session on YouTube's own upload address (no file sent) got the same 429, while reading the channel worked. A scheduled run has no browser of Aizaz's, so do not offer to upload there from the same chat.
- One good hero prop (a car you can see into) carried 12 of 17 scenes. Give car, phone and window corners one shared pose function (`no_carro`) and the 2D people sit right in every scene. Actors who sit need `extra=dict(pernas=[])`, or their legs hang under the car.
- 17 scenes with 7 places work as well as 13 places; 48 render jobs took 80 minutes. The lake cut open (`tanque` + `agua2d`) shows above and below the water in one picture: use it again.
- Numbers of 24 Dec (45 days): best Popsicle kid 2,460 views (56 % stayed), best stay Sun 59 %, weakest of the finished ones He Sold a Country 204. Loop endings still give the longest watching (train cat 197 %, dog walk 131 %, Sun 130 %).
2026-12-24, aviao (fourth video in this style, first secret_place and first `mystery`):
- The YouTube upload through Zapier worked on the first try about 5 hours after the 429 of the carro run: it was a passing limit, not our file. The carro video is still missing on YouTube.
- One place built well (plane cabin) gave 13 of 16 scenes, and cutting the same place open gave the reveal: cabin, bedroom, stairs and hold in one picture. Copies that share meshes (`clona`) keep hundreds of seats and bins cheap (47 jobs, about 85 minutes, no scene rendered twice).
- Never let a queue of people walk between the lens and the hero: they came in from the side, so frame 1 keeps his scared face free. Clean plastic walls need their own material (`_liso`), the automatic dirt made the ceiling look rusty.
- Two actor traps: arms with three numbers count UP from the neck (crossed arms need a negative last number), and a standing head goes through low ceilings, so check base height + 1.55 m.
2026-12-24, nariz (fifth video in this style, first hidden_reason and first `on_purpose`):
- The eight-beat model (`exemplo_roteiro.md`) turned into a finished script with few changes; 204 words = 57.6 s, close to the limit of 60, so aim for 185. The demand check compared six topics with two `videos` calls: the ship nose won with 12 of 12 rivals over 26,000.
- Build the hero as one parametric model (ship hull from a formula) and it serves everywhere: bow in the dock, both ships in the race, half a wreck, a container ship, the cut-open sea. 21 scenes, 54 jobs, 60 minutes, no scene rendered twice; the whole run took about 2 hours.
- Fog: put it inside the materials (`neblina_`), not in the clip key `ar`, or far things get white rims; also turn off their reflection or the far sea shines. Three-number arm targets count outwards for BOTH hands (a negative left hand crosses the body).
- Numbers of 24 Dec (second read of the day): nothing new, lago, nessie, carro and aviao are not in Analytics yet (2-3 days late). Best is still Popsicle kid 2,460 views.
2026-12-24, pato (sixth video in this style, second dont_do_it, first `trick_falls`):
- Two runs can work at the same time (this one and `moeda`). Only ONE render queue exists: a push of trabalho.json CANCELS the other run's render. Before `envia.sh` look at `gh api repos/<repo>/actions/runs?per_page=3`; if another project is queued or running, wait or redo single frames locally (45 s a frame on 2 cores: only for 30 frames or fewer). `envia.sh` also goes on after a failed rebase and then notes the OTHER run's id: check that the printed run belongs to this project.
- To repair a few frames of a finished scene, take the good ones back from the artifacts of the own run (`gh run download <id> -n k_<part>`), they stay for 2 days. Words that are placed on a world point can slide off the screen when the lens moves: look at the LAST frames of every word, or clamp x.
- Demand: a topic can look perfect and be dead. "Secret cinema under Paris" had 11 of 11 Shorts under 2,000 views, all with the same title; the rip current had 10 of 10 over 23,000. The second search call (views) decides, not the idea.
- One beach built once (sea with real breakers + 2D people that read the same wave numbers) gave 21 of 22 scenes. A dolly zoom (lens gets wider while the camera comes closer) shows "the beach gets smaller" without moving anything.
- Keep music and cheers off short, soft words at the end of a phrase ("alive"): the listening test heard "fly" until the fanfare came one second later.
- Numbers of 24 Dec (third read): nothing new yet, still Popsicle kid 2,460 views and 56 % stayed; best stay Sun 59 %.

2026-12-24, moeda (first `trick_falls`, hidden_reason):
- Zoom is the cheapest quality gain: the first test frames had small people and too much floor. One table `ZOOM` in plano.py multiplied the lens of every scene by 1.2 to 1.6 after the first look. Aim for a head of about a quarter of the picture width.
- One macro set (`bancada` + coin on a stand + somebody behind) carried 6 of 29 scenes. Edge pieces that disappear one by one (`corta`, `some`) show shaving without any simulation. Check soft things inside a hull (foam in the tub) against the outer wall from outside: two balls poked through and had to be painted out of the finished frames.
- The queue rule above held again (pato, then elevador were rendering): waiting cost about 75 minutes. Look at finished frames early, so a redo can go in before another run starts. Never commit trabalho.json together with the log.
- Analytics of 24 Dec (third read of the day): no new numbers; the videos in this style are not in it yet.

2026-12-24, elevador (hidden_reason, second `mystery`):
- FIRST BREAKOUT of the channel: "The Closet That Ate Four Flight Attendants" (aviao, secret_place, mystery) had 10,872 views after 7 hours and 29,079 after 8.5 hours (public counter, 23:35 PKT); the best Short before it had 2,469. Same day, same style: nariz 2,790, carro 1,039 and pato 867 (3 hours old). One video is no proof, but a secret in a place everybody knows + a mystery + a strange verb in the title is the pattern to repeat first.
- A car that stands still while the whole building runs past it (`predio_e(desce=...)`) gives speed for free: camera, people and lamps stay simple. One set (car + cut-open building) carried 15 of 21 scenes; everything was seen in motion before the render and nothing was rendered twice.
- Check numbers that the story shows (floors, days, clocks) over the WHOLE film, not scene by scene: the floor display went 18, 12, 18, 11. Repaired in the finished frames without a new render: draw the 2D twice at full size over cheap 24 % plates (old and new `cena2d.py`) and add only the difference (`tools/remenda/`), 25 minutes on this machine.
- Waiting for another run's render cost about 45 minutes again; the render itself took 70 (58 jobs). Three runs were started close together on this day: one after the other is faster for all of them.

2026-12-24, tunel (secret_place, second `on_purpose`):
- Demand of a narrow topic can look weak while its shape is strong: "tunnels under a theme park" gave only 1 of 4 Shorts over 20,000, but "theme park secrets" 13 of 13 over 25,000. When the first search is mixed, search once for the wider shape before dropping the topic.
- Six small sets (space, west, fairy street, dull wall, corridor, park cut open) built in one file and looked at EMPTY first (12 scenes, one frame each, 5 minutes) showed the framing faults before any character was drawn. 57 jobs took about 75 minutes and no scene was rendered twice.
- Stairs that go down away from the lens need their yellow edges on the FAR side of each step, or they look like a flat floor. Somebody who stands in front of the hero's way hides the key moment (the vendor at the popcorn stand): check every "he walks behind it" scene in motion.
- YouTube upload throttled again (429) after six uploads in one day: TikTok and Instagram took the same file at once. The number of uploads a day may be the cause (not proven).
- Analytics of 24 Dec (45 days): the videos of 23 and 24 Dec are still not in it; best is Popsicle kid with 2,460 views (56 % stayed).

2026-12-24, galinha (secret_place, third `mystery`):
- A wall can be an actor: two missing stones above a hole make a face, and moving the single blocks (`muro` returns them) lets it breathe and break. One basement carried 11 of 29 scenes, one city cut open 5 more.
- Every transition object exists in ONE direction only: `tijolo` and `viga` are vertical, all others horizontal. A wrong pair passes every scene test and only stops `final.sh` at the end (792 of 1752 frames). Check the EMENDAS list before the render.
- Inside narrow places (tunnel, stairs) the normal sideways run at a cut pushes the lens through the rock: give the EMENDAS entry a sixth value of .004 to .012 and test the first frame of the clip.
- YouTube refused the upload again ("throttled") while TikTok and Instagram took the same file. Several manual runs at the same time also cost about 65 minutes of waiting for the render queue.

2026-12-24, coelho (dont_do_it, third `on_purpose`):
- Demand decides between good ideas: "power line on your car" gave 12 of 12 Shorts over 160,000 views (seven over a million), five other good topics between 2 and 11 of 12 over 20,000. A costume that fits the odd rule (bunny = hop) turned safety advice into a joke that a stranger understands in frame 1.
- One street + one garden built well gave 28 of 29 scenes. Test the hero alone on a plain background first (1 s a picture), then the empty sets, then every scene in motion. No scene was rendered twice (59 jobs, 65 minutes).
- `pinta` sorts people without their `base`: somebody who hops past others was drawn behind them. Use the version in projetos/coelho/cena2d.py. Sleeves: write the three tones into `B._tm`, or a light suit gets grey-purple arms.
- Three videos in a row (tunel, galinha, coelho) were throttled by YouTube after six uploads on 24 Dec, while TikTok and Instagram took them. Plan at most five or six uploads a day.
- Public counters on 25 Dec, 07:28 PKT: aviao 31,651, nariz 9,601, moeda 4,213, elevador 2,477, nessie 2,319, pato 1,954, carro 1,043, lago 925. Analytics itself still has none of the videos in this style.

2026-12-24, lixeira (secret_place, first `chase`; posted 25 Dec 08:36 PKT):
- FIRST BREAKOUT of the new lanes (YouTube counter, 25 Dec 08:37 PKT, 14 to 24 hours after upload): aviao 31,651 views (secret_place, `mystery`), nariz 10,283 (hidden_reason, `on_purpose`), elevador 5,065, moeda 4,439, nessie 2,380, pato 1,997, carro 1,043, lago 928. The old best in months was 2,468. So secret_place and hidden_reason beat dont_do_it here, and a hidden room behind an everyday thing is the strongest idea so far: make more of those. Stay-to-watch for them is not in Analytics yet.
- Several runs at once choose the SAME topic: `tunel` already had a park, a dragon with soup, a princess in a golf cart and a cowboy in space. Right after choosing the topic, and again before the voice, do `git fetch` and look at projetos/ and the queue commits of origin/historias; push an empty project note early ("topic taken"). This film was rewritten from second 35 on (trash instead of the tunnels), which cost about 40 minutes.
- Names in biblioteca/ collide too: two runs both made `parque3d.py`, and a rebase conflict was pushed for two minutes. Name library files after the project slug, and never chain `git push` after a rebase without checking `git status`.
- When only the script's end changes, tune `pausa` until the old lines start on their old frames: all finished scenes stay valid, only the last ones move by one constant.
- YouTube upload: six went through on 24 Dec (UTC), then every one was refused. Six is also what the normal daily API allowance pays for, and that starts again at midnight Pacific time = 13:00 PKT (guess, not proven). So: not more than six uploads a day, retries after 13:00 PKT.

2026-12-24, bode (secret_place, `mystery`; posted 25 Dec 10:52 PKT):
- REVIEW OK is not enough: it let a giant shirt sweep over the lens for six frames, right on the reveal of the doorway. The every-9th-frame check jumped over it too. When the camera flies past somebody, look at EVERY frame of that second, and stop drawing him before he is behind the lens. Repair: render only those plates here (`cena3.py ... 60 12 622-633`, 75 s a frame, in the background with nohup, a call dies after 10 minutes) and swap them in `_k`.
- Search the exact story, not only the place: the chickens and the hidden city looked perfect on paper, but 8 of 10 Shorts were under 20,000 and all "chickens" titles near 2,600. Lincoln's room had 6 of 8 over 33,000.
- Real faces in stone are possible with formulas (balls and capsules joined softly, `rosto3d.py`): four heads in one evening, used in 13 of 26 scenes from nose close-up to far view. Keep them in one npz, or every render job waits 2 minutes.
- YouTube refused this upload at 11:59 PKT and also at 13:09 PKT on 25 Dec, so the guess "it opens again at 13:00 PKT" is wrong or not the whole story (on 24 Dec the first upload that worked came at 14:57 PKT).
- Queue: six runs on one evening made this one wait about 5 hours for its 75-minute render. A push of trabalho.json after another run always clashes in the rebase: keep your own version (run `partes.py` again), then check the run id.

2026-12-24, hotel (secret_place, `mystery`; TikTok and Instagram 25 Dec 11:26 PKT):
- Drawing one picture yourself can carry the film: a loud flower wallpaper (tile painted with skia in one minute, `tools/feitos/faz_floral.py`) made a plain steel door the strongest first frame so far. `papel` puts world coordinates into the pattern, so the seam of a hidden door cannot be seen.
- One group of identical people (15 repairmen with sunglasses) is cheaper and funnier than many different ones: the same actor with a shifted position function, in step because the distance is one stride. Somebody who must be recognised stands in FRONT of the row, not behind it.
- Look at all empty sets first (18 scenes, one frame each, 9 minutes), then the people, then every 9th frame at 14 % size (about 2.5 s a frame): the whole film was checked in motion in 15 minutes and no scene was rendered twice (50 jobs, 77 minutes).
- Identical boxes in the same place (walls shared by two rooms) turn black: draw a shared wall once.
- Five manual runs at the same time have one render queue: this one waited about nine hours. Start the next run by hand only when the last one has posted.
- Public counters, 25 Dec 11:30 PKT: aviao 31,772, nariz 12,448, elevador 5,930, moeda 4,842, pato 2,131, carro 1,046, lago 930. Analytics still shows none of the videos in this style; best older one is Popsicle kid (2,468 views, 56 % stayed).

2026-12-25, why YouTube says "throttled" (Zapier help page "Common Problems with YouTube"):
- A free or trial Zapier plan uploads at most 5 videos to YouTube in 24 hours, counted from each upload (13:02 PKT, just after YouTube's own daily reset, was still refused). On 24 Dec exactly five went through Zapier: 14:57, 17:36, 20:49, 22:01 and 23:31 PKT. A new place opens 24 hours after each of them. Before uploading, list the uploads of the last 24 hours; with five or more, wait for the oldest one instead of trying again.
- Confirmed: refused at 12:51 and 13:02 PKT, accepted at 16:21 PKT, after the oldest of the five uploads was more than 24 hours old.

2026-12-25, galinha on YouTube: the upload went through at 16:26 PKT with five uploads inside the last 24 hours (one of them 5 minutes old). So the Zapier limit does not count exactly like the publish times on the channel: one try costs nothing, look at the uploads list first and then just try.

2026-12-25, bode, YouTube limit once more: at 16:32 PKT the sixth upload of the day was refused, right after five went through (16:21 to 16:30 PKT). Both days fit one rule: five uploads in a block of 24 hours that starts with the FIRST of the five, then all five places open together (24 Dec 14:57 -> 25 Dec 14:57; next block opens 26 Dec about 16:21 PKT). Two days only, not proven. At most five uploads a day.

2026-12-25, dedo (hidden_reason, first `wrong_hero`; TikTok and Instagram 25 Dec 16:43 PKT):
- Several people doing one wrong thing together is a joke that needs no words: one `passag()` function (person + finger on his own window) filled the plane from inside and from outside. Faces on the three glass panes (straining, asleep, bouncer) made the dry part, 18 seconds of explanation, as readable as the story.
- A hand that must touch an exact point: draw your own big finger from the wrist to the projected point and hide the small hand under it (`dedo_em`, `lig`). First versions left a second small hand beside it, and a bare toe drawn from the side did not look like a foot: show the sole with five toes.
- Real holes in the cabin wall with the sky and clouds outside look far better than a painted window, but the sky texture is white at the horizon: lift it (`ceu_d(sobe=.26)`). A lens looking ALONG the wall hides every window; look across the cabin and take away the aisle seats.
- 26 scenes, 56 jobs, no scene rendered twice; about 70 minutes from the first set to the start of the render, about 75 minutes of render.
- Demand: the plane window beat five other topics (11 of 11 over 30,000). The fake London houses looked good on paper but only 4 of 14 were over 20,000.
- Public counters, 25 Dec 16:44 PKT: aviao 31,927, nariz 13,277, elevador 6,722, moeda 5,524, nessie 2,643, pato 2,224, carro 1,046, lago 930; the four uploaded today have 200 to 244 after 15 minutes. hidden_reason holds places 2, 3 and 4; both older dont_do_it videos are near the bottom.

2026-12-26, livro (hidden_reason, third `trick_falls`, first film POSTED under the rules of 25 Dec; ending clean):
- Light can be the main actor: lamps, strips and the world light follow one function of the frame (`luz_v`, `emis`, `ambiente` in livro3d.py) and the 2D people get the same light with `pinta_luz` + `tom`. One dark cabin gave 14 of 16 scenes and nothing looked the same twice. Night must stay readable on a phone: test at 170 px width and lift the blue until faces and hands are clear.
- Somebody who looks at a neighbour can turn his head so far that the lens sees the back of it for a few frames (5 here); the every-9th-frame check jumped over it. In scenes with `olhar` to the side give the actor extra=dict(costas=None, nuca=None), or look at every 3rd frame there. Repair took 6 minutes (5 plates here, swapped in `_k`).
- Sets first (empty, every scene one frame), people second, motion third: from the voice to the start of the render about one hour, 56 jobs, 100 minutes of render, no scene rendered twice. Start only ONE background test at a time: two of them wrote into the same folder and cost 10 minutes.
- Public counters, 26 Dec 18:58 PKT: aviao 31,922, nariz 24,577, moeda 21,517, elevador 16,162, nessie 2,766, pato 2,254, tunel 1,815, galinha 1,669, lixeira 1,452, coelho 1,396, hotel 1,332, carro 1,045, lago 934. hidden_reason is the only lane where every posted film did well; the five uploaded together on 25 Dec all stopped below 2,000.

2026-12-27, bode, two different refusals of the YouTube upload: "throttled without retry" = the Zapier limit (five uploads are in); "The server returned 429 (Too Many Requests)" = YouTube itself, with only one upload in the last 24 hours. The second one came on the mornings of 24 and 27 Dec (PKT) and was gone on the afternoon of the 24th, so upload after 13:00 PKT (likely reason: the daily allowance that Zapier's customers share is used up until midnight Pacific; not proven). Buffer has no YouTube channel connected yet; if Aizaz connects it, Shorts can go there the way TikTok does.

2026-12-25, escada (hidden_reason, `trick_falls`, ending loop; TikTok and Instagram 27 Dec 07:09 PKT):
- An exact loop without a trick cut: render frame 0 first, put that finished picture on a poster inside the last scene, and fly in until the four corners of the picture lie on the four corners of the screen. Check the corners as numbers (`projetos/escada/plano.py`, Q1), not by eye.
- One good set carries a film: the escalator mall with a new lens place and other people gave almost all of the 29 scenes. When the voice changed after the film was built, a scene-by-scene map old frame -> new frame saved everything, but things that follow a step (shoes, lace) must be tied to the step again and looked at once more: three scenes had lost their shoes.
- Actor3 left arm: with three numbers the target counts OUTWARDS from the body, a minus sign crosses it.
- The session stopped while the render ran and the finished film lay two days without being posted. Cloud files are deleted after 2 days, so wake yourself with a reminder instead of only waiting.

2026-12-27, torre (secret_place, `mystery`; TikTok and Instagram 27 Dec 08:48 PKT):
- A film that stopped before its render on 25 Dec was finished instead of thrown away: new script under the rules of 25 Dec, new voice, all 20 scenes moved to the new word times (6 places instead of 26 short scenes). From the start to the render about 30 minutes, because sets, people and research were there. Look for finished sets without a post (projetos/ without an entry in log.json) before building a new world.
- The demand is split: three Shorts over 90,000 (291,414 best), nine under 7,000, nearly all with the same title "Secret Apartment". The place works, the copied title does not; ours asks about the soup.
- A hero that runs on spiral stairs with something at his mouth height hides his own face when he looks up: move the hand outwards (E=(.80, .16, -.02)) while he looks. When the night comes between two scenes at the same door, give both the same `tons` and `hora`, or the sky jumps.
- The listening test of final.sh was skipped (the download of the speech model got 429) and REVIEW OK came anyway. Run it by hand then: read a.wav with soundfile, make it 16 kHz mono and give the array to WhisperModel (a file path fails with the installed `av`).
- YouTube refused with 429 again in the morning (08:48 PKT), the third day with this in the morning: plan uploads for the afternoon.
- Public counters, 27 Dec 07:45 PKT: aviao 31,970, nariz 25,496, moeda 21,914, elevador 17,410, livro 4,026 after 10 hours.

2026-12-27, rampa (hidden_reason, `on_purpose`, ending loop; TikTok and Instagram 27 Dec 10:21 PKT):
- Demand can be found outside the bank: runaway truck ramps gave 12 of 12 Shorts over 77,000 (best 4,507,780, six over 750,000), far above every topic checked so far. Give one or two of the searches of every run to a brand-new idea. Dead ones: trap in castle stairs (0 of 6 over 4,000), hidden vault (0 of 2 over 5,000).
- Let the vehicle really drive through a big world and let the lens ride with it (`segue` + keys in truck coordinates, `chao=None` when the road goes below z = 0): speed, smoke and passing trees come for free, and the last frame of the loop is exactly frame 1. One truck, one road and one stone bed gave 13 of 18 scenes; from the voice to the end of the test pictures about 45 minutes, no scene rendered twice.
- Look at the first picture of every flying object at real size: the first stones thrown by the wheels were 4 pixels wide and nobody saw them, the next ones flew over the old man's face. Size .06 to .17 m and a border (`ymax`) solved it.
- Render: 57 jobs took 93 minutes, 25 of them for one slow machine (job of 42 frames, 50 minutes instead of 20). The queue cost another 55 minutes because torre was rendering.
- YouTube through Zapier: 'throttled without retry' at 10:21 PKT, although only one upload was inside the last 24 hours. Failed tries of other runs on the same morning may count too (not proven).
- Public counters, 27 Dec 07:05 PKT: aviao 31,967, nariz 25,497, moeda 21,914, elevador 17,407, livro 3,257 after 9 hours.

2026-12-27, YouTube upload refusals, looked up again at Aizaz's request (help pages + one empty upload session at 11:05 PKT, no file sent):
- Reading is not the cause. YouTube counts uploads in their own daily bucket (default 100 a day for the whole app, not for our channel), separate from searches and all other reads; it opens again at midnight Pacific = 13:00 PKT. https://developers.google.com/youtube/v3/determine_quota_cost . At 11:05 PKT the uploads list answered normally while an upload session got 429 in the same minute.
- 429 came only before 13:00 PKT (24 and 27 Dec); every upload that went through Zapier with a known time was between 13:00 PKT and midnight. Likely reason: the app of Zapier, shared by all its customers, has no uploads left (the full error text is hidden by Zapier, so not proven).
- FAILED upload tries very likely use up the 5 places of a free Zapier plan: livro 1 + bode 2 + dedo 1 + torre 1 = 5 calls since 26 Dec 21:48, only one of them a real upload, and the sixth call (rampa, 27 Dec 10:21) was 'throttled without retry'. So: never call youtube_upload_video before 13:00 PKT, and never try again soon after a refusal.
- Lasting way out: YouTube connected in Buffer (own app, no Zapier upload limit). A paid Zapier plan removes only the 5 a day, not the 429.

2026-12-25, caneta (hidden_reason, first `snowball`, ending loop; TikTok and Instagram 27 Dec 12:00 PKT):
- Small things in everybody's hand have the strongest demand after the truck ramps: the hole in the pen cap gave 8 of 8 Shorts over 44,000 (best 9,941,360), the ashtray in the plane toilet 10 of 10 over 54,000 (13,887,358, still free), mirrors in elevators 9 of 9 over 22,000. "Store built like a maze" and "casinos without clocks" are dead (2 of 10 over 20,000 each).
- Let the gag and the science be the same thing: the whistle that causes every problem is the air that keeps him alive, so the explanation is the turn of the story and not a lecture after it. Look for this first in every hidden_reason topic.
- One family of animals drawn from a table (colours, ears, patches, size) gives eleven different dogs for the price of one, with four poses (sits, comes, walks, jumps). One list of whistle frames (`APITO`) drives mouth, waves, head tilts and sound together.
- People behind desks: the engine hides their feet in the floor, a front panel on the desk solves it for all. Look points (`olhar`) of somebody inside a moving car (`base=`) are counted from his seat, not from the world.
- The session stopped twice and the queue had two films before this one: 57 minutes of building and testing became more than five hours. The finished sets stayed on disk; commit them before waiting.
- 13:10 PKT, bode: 'throttled without retry' again, with only one real upload in the last 24 hours. This fits "failed tries count too": the five calls were 26 Dec 21:48 and 27 Dec 06:46, 06:49, 06:55 and 08:48 PKT. If so, one place opens today at about 21:50 PKT and the other four on 28 Dec before 09:00, usable from 13:00 PKT. Tries this afternoon (escada 14:15, dedo 15:30, torre 16:37) would very likely be refused.

2026-12-27, tampa (hidden_reason, `mystery`, ending clean; TikTok and Instagram 27 Dec 21:00 PKT):
- Upload rhythm may matter more than the topic (public counters, 27 Dec 21:00 PKT). Uploaded alone: aviao 31,987, nariz 25,595, moeda 21,940, elevador 17,463, livro 11,734. Uploaded in one block: five on 25 Dec inside 10 minutes 1,837 / 1,714 / 1,451 / 1,407 / 1,331, six on 27 Dec inside 55 minutes 1,738 / 1,586 / 1,404 / 1,368 / 1,207 / 1,166 (after 7 hours). Eleven of eleven stopped under 2,000, although the lanes were mixed. Not proven (three single uploads were weak too: pato, carro, lago), but do not put several films on YouTube at the same hour; leave some hours, better a day, between them.
- Let the cause of the mystery drive through the picture in the middle of the film: the garbage truck passes the lens, hides the swap (lid there / lid gone) and is the answer at the end. Cheap (one object, one frame of `some_em`) and fair to the viewer.
- Physics as an actor: lid, man and hat are three functions of the frame (`tampa_I`, `pref_I`, `chap_I`), the man hangs in the air until the lid is gone. Look at such a moment every 3rd frame. One street with real holes gave 18 of 21 scenes; from the topic to the start of the render about 55 minutes, 60 jobs in 75 minutes, no scene rendered twice.
- The narrator says "guard" so that the listening test hears "god" (three times). Avoid a key word that ends on -ard / -ord with this voice, or test it in the voice before the film is built.
- Demand: manhole covers 12 of 12 over 30,000 (best 1,606,090); padlock hole and elevator mirrors only 4 of 12 over 20,000 now; crew decks of cruise ships dead (1 of 12); closed City Hall station two winners, ten under 10,000. Trains and sand still 12 of 12 over 29,000 (free).
- YouTube through Zapier worked on the first try at 21:54 PKT. The run waited 55 minutes on purpose, because the sum "failed tries count too, a place opens again 24 hours after each call" (caneta, bode) said 21:48. It fits; keep counting this way before every upload.

2026-12-28, cinzeiro (hidden_reason, first `guilty_secret`, ending clean; TikTok and Instagram 28 Dec 21:15 PKT):
- Let the hero have the same fault as the reason: he panics and hides the ashtray, the smoker panics and hides the cigarette. The explanation (six sentences) then stays inside the story, and one object is in almost every scene (hand, hat, seat with a belt, door, cushion).
- A thing on the head under a hat: draw the hat once more over it (`por_cima`) with the SAME squash as the head (`p.reb[3]`), or there are two hats for two or three frames whenever the face changes. REVIEW OK does not see it; look at every frame round a change of face in close-ups. Repair here: 7 frames with cena3.py + compoe.py, 5 minutes.
- Empty sets first (17 pictures, 5 minutes), then people, then every 9th frame: from the topic to the start of the render about 95 minutes, 57 jobs in about 85 minutes. Two people at the edges must leave the middle free: the first test hid exactly the empty place on the door that the sentence was about.
- Demand: ashtrays 12 of 12 over 38,000 again; torch of the Statue of Liberty 3 of 11 over 20,000, orange balls on power lines 7 of 12, gaps in toilet stalls 6 of 12, jail and morgue of cruise ships dead (0 of 8 over 1,100).
- Analytics of 28 Dec (45 days): stayed to watch (engagedViews / views) moeda 58 %, nariz 54 %, aviao and elevador 51 to 52 %, carro 47 %; watched 95 %, 91 %, 89 % and 91 % of the length. The films under the new rules are not in it yet. Public counters, 28 Dec 19:00 PKT: aviao 32,008, nariz 25,705, moeda 21,962, elevador 17,519, livro 15,227, dedo 7,378, caneta 3,321. All three plane films are among the best six.
- YouTube through Zapier: 429 (Too Many Requests) at 21:15 PKT with NO upload in the last 23 hours, so the 429 is not only a morning thing. One retry is planned for 29 Dec 13:20 PKT, after the daily reset.
- Retry on 29 Dec 13:21 PKT, 20 minutes after YouTube's daily reset: accepted at once. After a 429 plan the one retry for shortly after 13:00 PKT, not for the same evening (one more case that fits the daily bucket, still not proven).

2026-12-29, vaca (hidden_reason, second `snowball`, ending clean; TikTok and Instagram 29 Dec 21:21 PKT):
- In a crowded topic look for the strangest TRUE side effect and start there. All rivals open with "why farmers feed cows magnets", which gives the answer away; the small fact that farmers check with a compass became the whole story (needle, detector, scouts) and keeps the magnet hidden until second 42. Verify such a small fact first (here only 1 of 6 vet pages had it, five more pages after a second search).
- One animal drawn with full care (three views, a head that moves up to half a metre, things in the mouth) carried 17 scenes; people and places stayed simple. When something is taken away (sandwich, map), show it in the mouth of the thief, otherwise nobody sees where it went.
- Sets, people and all scenes in motion were ready 50 minutes after the topic; the render took 85 minutes (58 jobs), no scene rendered twice. Sprites are cut at their box: with a long neck the horn was cut off, so widen `box` when a head moves.
- YouTube through Zapier: 429 at 21:20 PKT with only one upload in the last 24 hours, the same as on 28 Dec at 21:15 PKT; the retry of 29 Dec at 13:21 PKT went through at once. Three evenings now: 27 Dec 21:54 ok, 28 and 29 Dec refused. An upload shortly after 13:00 PKT is the safe time.
- Buffer through Zapier: `attachment` now takes only the word "video" (the link goes into dynamic_properties.video); a link there is refused before anything is sent.
- Public counters, 29 Dec 18:55 PKT: tampa 1,207 after two days, cinzeiro 1,216 after 5.5 hours. Both were uploaded alone, so a single upload is no guarantee either.
- Retry of vaca on 30 Dec 13:21 PKT: accepted at once, the second day in a row that the evening try got 429 and the try 20 minutes after 13:00 PKT worked. Best plan for now: finish and post to TikTok and Instagram in the evening, upload to YouTube the next day at 13:20 PKT.

2026-12-30, areia (hidden_reason, `on_purpose`, FIRST film with the story engine of 29 Dec, ending clean; YouTube, TikTok and Instagram 30 Dec 22:28 PKT):
- Put the doubter INTO the losing side: the boss buys a seat on the shiny train, so the disaster hits him and the laughed-at thing saves him. One character then carries doubt, danger and punchline, and the reason needs one sentence (7 % of the words).
- Search the odd true detail for the disaster, not only for the reason: "crushed grasshoppers formed an oily, soapy substance, the wheels spun" stands in a university encyclopedia and is stranger than wet leaves, which the rivals use.
- LOOK AT THE HERO AT FULL SIZE BEFORE THE FULL RENDER: my extra stripes stuck out above the driver's cap. The small test pictures did not show it, REVIEW OK did not either, and nine scenes were rendered a second time (31 jobs, 54 minutes). One 60 % frame of every main character costs one minute.
- A hand on a thing inside a moving vehicle: with `base=` the targets `liE` / `liD` are counted from the base, so give world point minus base(q); otherwise the hand flies off beside the handle.
- Length: this voice needs about 3.2 words a second with all breaths; 220 words were 71.8 s, 207 words 65.6 s. Plan 200 to 207 words.
- Demand: fake town on the Boeing roof 4 of 12 over 20,000 (best 221,204), leaning houses of Amsterdam 3 of 12 (best 140,373). Both unused.
- YouTube through Zapier: accepted on the first try at 22:28 PKT, 9 hours after the last upload. Evenings now: 27 and 30 Dec ok, 28 and 29 Dec 429. Try once in the evening; after a 429 retry shortly after 13:00 PKT.
