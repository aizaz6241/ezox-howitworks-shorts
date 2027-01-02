# BIMBLE (@bimble_toons): one 3D "how it works" Short a day, Hindi. READ THIS FIRST
Owner's order (Aizaz, 2027-01-01): videos like the 5-second charger clip, made with the destrincha-3d skill, about machines and everyday technology that ordinary people do not understand (charger, heater, aeroplane engine, aeroplane fuel ...), explained in easy words, script and voice in the way of Zack D. Films, Hindi audio with the ElevenLabs voice Aarush (PGnJCOJM679NpBwi71JI), top quality picture, sound and script, posted every day to YouTube, TikTok and Instagram of Bimble.
Work ONLY on branch `bimble`. Never push to historias, doodlix, main or a media branch other than media-bimble: they belong to Curiboo and Doodlix. This repo is public: never commit a key.

## 0. Setup (3 min)
`git clone -b bimble https://github.com/aizaz6241/ezox-howitworks-shorts /home/claude/bimble && cd /home/claude/bimble && bash tools/setup.sh`
Read fully: this file, ZACK.md, LIBRARY.md, filmes/charger/ (falas.json, cena.js, som.py, fontes.md, post.json = the model film), then skill/references/receitas.md and motor.md (Portuguese, engine recipes). Skip the approval steps of skill/SKILL.md: Aizaz wants no questions.

## 1. Topic
A machine or a piece of everyday technology with ONE hidden secret that makes you look at it differently. Fields, take turns: things at home (geyser, fridge, pressure cooker, microwave, gas lighter, lock, meter, fan, washing machine), aeroplanes (engine, fuel in the wings, black box, toilet, tyres, doors), cars and bikes (brakes, airbag, seat belt, ABS, petrol pump nozzle), phone and city (touchscreen, fingerprint sensor, ATM, lift brake, traffic camera, earthing).
Must pass all four:
1. A stranger sees or uses it (or sits in it) and does not know the secret. You can say the secret in one sentence of at most 12 words.
2. It has a real danger, limit or absurd number that belongs in the hook.
3. It can be SHOWN as energy, heat, pressure, force or a part that moves inside a cut-open object. No topic that needs faces or crowds.
4. Demand: YouTube search through Zapier (execute_zapier_read_action, selected_api YouTubeV4CLIAPI, action `_zap_raw_request`, tool_name `youtube_make_api_get_request`, params method GET, url, querystring, fail_on_errors false; url = https://www.googleapis.com/youtube/v3/search, part snippet, type video, videoDuration short, order viewCount, publishedAfter = today - 90 days, relevanceLanguage hi, regionCode IN, maxResults 12, then /videos for the counts). At least 3 small channels over 20,000 on the topic or its shape. At most 6 searches a run. No proof possible: take the topic with the strongest hook.
Write 6 candidates with their hook sentence and choose the best hook, not the best known machine. Never a topic in log.json. No weapons, drugs, medicine, politics, religion, borders; nothing that teaches a dangerous act. No brand names or logos on objects.
**Facts:** every number and the whole chain of parts from two sources that you opened; write them in filmes/<slug>/fontes.md (claim, link). If a number is different from model to model, say the careful word or take a number that is true for the normal case. Simplify, never lie.

## 2. Script -> filmes/<slug>/falas.json
ZACK.md is the law. 9-12 sentences, 100-160 words. Write the hook ten times, keep one. `*stars*` = key words (orange box). Numbers in tts as words joined by _ . Read it aloud: is there any sentence after which a person could scroll away? Then rewrite it. `$PY tools/regras.py <slug>` must say RULES OK. (`source tools/env.sh` gives $PY.)

## 3. Voice
`ELEVEN_API_KEY=... $PY tools/voz.py <slug>` : 1-3 takes (about 330 credits each; it decides by itself how many the month allows, three channels share the credits), measured against Zack, best one kept; prints the second of every word and writes the captions. Must end with VOICE OK.
**It must be Aarush himself (Aizaz, 2027-01-01: "this is not the voice I gave you").** The voice PGnJCOJM679NpBwi71JI is a trained professional voice and is only real on the models in its `high_quality_base_model_ids`: eleven_v4 (.88-.90 likeness to the official sample), eleven_multilingual_v2 (.80). On eleven_v3 the same ID gives ANOTHER PERSON (.53). tools/quem.py measures this for every take and for the finished voice; below .80 there is no film. Never change the model without this test. More takes: `--takes 5`; the same take again: `--so SEED`. Refused (401/402/quota) = no film today, post nothing, tell Aizaz exactly that.
Read the caption line by line once: no odd spelling.

## 4. Picture -> filmes/<slug>/cena.js
The quality bar is filmes/charger. Import from ./bimble.js (LIBRARY.md). Rules:
- **Every time comes from the narration:** em('C','jal'). A part moves, breaks or lights up in the frame in which its word starts.
- 2 to 4 places. `CENAS = [[second, scene], ...]`, scenes wrapped in `uma()` so that one place can come back. Cut .15-.25 s before the first word of the new sentence, FUSOES +-.05.
- New camera key about every 2 s: quick move (k 'freio', .3-.6 s), then slow drift (k 'suave'). In the 9:16 frame the width is only 56 % of the height: leave air left and right, labels and rulers must not be cut.
- Things to understand sit in the UPPER two thirds: captions are at 1430-1530 of 1920, and the buttons of the apps cover the right edge and the bottom. So aim the camera a little BELOW the subject.
- ORANGE = danger / input, BLUE = safe / result, dark teal world, one cream or metal object. One big label at a time (`fixo:[540,300], placa:1`), 1-3 words, only numbers or what the voice says.
- Build real machines: right number of parts, right order, screws, seams, wear, solder. Look up photos and cut-away drawings first. Never a grey box as a placeholder. If a part is missing in the library, build it well and add it.
- Show one disaster or "what if" scene before second 15 and one scene with a mass or a scale that surprises (400 chargers).
- First frame: already moving, the object big and whole. Last frame close to the first frame.
- Object movement: fall, stop, small bounce; `tranco` (camera shake) on hits; flashes die with exp().
Test again and again: `bash tools/prova.sh <slug> "0.1 1.2 3.4 ..."` and LOOK at _final/prova.jpg. All sentences, at least 50 frames in total, then `ESC=.5` single frames of the 4 most important moments. Typical faults: camera inside an object, label over white, subject under the caption, cut-off parts, things that should touch but float, particles that look like popcorn (too big or too bright), everything orange.

## 5. Sound -> filmes/<slug>/som.py
Model: filmes/charger/som.py with tools/fx.py. Something audible on every event of the picture, a whoosh on every fast camera move, a riser that stops dead just before a shock, a deep `sub` under the shock, quiet under the reveal. The voice always on top (it ducks by itself).

## 6. Render and final
Draft first: `N=5 ESC=.35 bash tools/envia.sh <slug>`, then `$PY tools/espera.py <slug>` in the foreground (10-minute timeout) until DONE, then `bash tools/final.sh <slug>` and look at _final/folha.jpg (one picture every half second) for faults in movement. Fix. Then the real one: `bash tools/envia.sh <slug>` (1080x1920, 14 sub-frames), wait, final. Parts that failed or changed: `bash tools/envia.sh <slug> 3,4`.
final.sh must end with REVIEW OK. Then look at folha.jpg and at 4 full-size frames. Never post a film that failed the review.

Times: 39 parts of 40 frames took 27 minutes on GitHub (1080p), the last parts need the longest. final.sh needs 6-8 minutes: start it alone, in the foreground, with a 10-minute timeout; if it is moved to the background, wait for it. Doodlix renders about 14:45-16:20 and Curiboo about 20:00-21:30 Pakistan time on the same machines: never cancel their runs.

## 7. Publish
`log.json` entry with `status: "ready"` = a finished, reviewed film that is not online yet (its link is in `media`, its texts in filmes/<slug>/post.json). Post it first, set status "posted", date, video_id, tiktok, instagram. New films: write post.json (title, description, tags, caption) the same way.
`bash tools/publica.sh <slug>` prints the public link of the film (must be 200). The accounts and the exact calls are in the scheduled task. YouTube's answer "doesn't have permissions to ... set custom video thumbnails" can come although the video IS online: never upload twice, look at the uploads list first. No `thumbnail` parameter until Aizaz has verified the phone number of the channel (youtube.com/verify).
Title: Roman Urdu / Hinglish, 4-8 words, at most 45 characters, no emoji, no hashtag, an open question or contradiction, NOT the answer. Description: 2 teasing lines, 1 easy question for the comments, 3-5 hashtags with #shorts. TikTok / Instagram text: one teasing line, one question, 5-6 hashtags.

## 8. Log and learn
Append to log.json (fields as in the first entry), put a lesson or two at the end of this file, add new pieces to LIBRARY.md, commit, `git pull --rebase`, push to bimble. Mondays and Thursdays: public view counts of our last 10 videos (YouTube /videos, part statistics, through Zapier) next to hook kind, field and length; write what works best under "Numbers". After 10 films: double the best field and hook kind, drop the worst.

## Lessons (newest last)
2027-01-01, posting: the first upload without the thumbnail parameter, and both Buffer calls, went through on the first try.
2027-01-01, charger (model film): the hook number (4 mm) had to be visible as a ruler; the coil that lifts out explains "not connected" better than any words; the last shot with the camera between 400 chargers ended inside one of them, always test the last second. One request for the whole script beats sentence-by-sentence voice. First version had the wrong person (eleven_v3) because only the melody was measured, not who speaks: Aizaz heard it at once. ElevenLabs word times can be .2 s off at sentence borders, so voz.py cuts at the real silence, else a piece of the next sentence stutters in.
2027-01-02, geyser: the last sentence can be the cause of the first one (people plug the drop -> "geyser and bomb"), so the film loops by itself. Emission colours with red above about 3 turn yellow on the screen: for orange-red use about (2.6, .30, .015). When an object flies fast, add the object's own height to the camera (see `dy` in the scene casa), or it leaves the picture. Keep the camera close until the word of the blast, then jump back. Draft at N=5 ESC=.35 needed only 5 minutes and showed the timing faults.
Topics already checked for demand on 2027-01-02 (Hindi Shorts of the last 90 days): geyser 1.1-4.4 million views; jet engine .24-3.6 million (secret: the blades sit in gas hotter than their own melting point and wear a coat of air from tiny holes: a strong next film); lift brake .03-3.6 million (many films already).
2027-01-02, posting: YouTube refused the upload twice with 429 (Too Many Requests) while TikTok and Instagram went through. A "ready" entry can therefore be missing on ONE platform only: read its `todo`, and post only where it is missing.
