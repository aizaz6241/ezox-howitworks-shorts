# Doodlix (@doodlix_toons): the Hindi sister of Curiboo Toons. READ THIS FIRST
Owner's decision (Aizaz, 2026-12-27): everything exactly as for Curiboo Toons, from A to Z: style, animation, characters, camera, transitions, narrator voice, speed, pitch, breaths, sound, script method, endings. ONLY these differ:
1. **Topic:** a different film with its own topic every day, never the same as Curiboo.
2. **Spoken language:** Hindi, the simple everyday kind that people in India and Pakistan both understand.
3. **Captions on the screen:** Roman Urdu.
RUNBOOK.md is Curiboo's workflow and is followed section by section, with the changes below. Where the two differ, this file wins.

## Branch
Work ONLY on branch `doodlix`. Never push to `historias`, `main`, `media` or `media-toon`: those belong to Curiboo. `tools/envia.sh` and `tools/publica.sh` already use `doodlix` and `media-doodlix`; the render has its own queue, so the two channels never cancel each other.
Start every run with `bash tools/sincroniza.sh` (newest engine, library, films, runbook and lessons of Curiboo; its log arrives as `log_curiboo.json`). Do not edit the synced files, the next sync overwrites them. So:
- film folder `projetos/dx_<slug>`, new library files `biblioteca/dx_<slug>*.py`, listed in LIBRARY_DOODLIX.md. Need a change in a shared library file? Copy it to a dx_ file.
- log in `log.json` (Doodlix only), lessons at the end of this file.
- if the RUNBOOK or the rules of Curiboo change (tools/regras.py on historias), carry the same change over to the tools here, keeping the Hindi parts.

## Topic
Same test and same three lanes. Not a topic, a title or a hidden idea that is in `log_curiboo.json`, `log.json`, `temas_antigos.txt`, any folder of `projetos/`, or crossed out in the bank. Topics that are not crossed out in Curiboo's bank stay reserved for Curiboo: find your own, with things viewers in India and Pakistan see every day (trains, ceiling fans, pressure cookers, gas cylinders, lifts, rickshaws, bank notes, markets, old forts ...). Demand check as in the runbook, but relevanceLanguage hi, regionCode IN, and Hindi / Hinglish search words. Extra care: nothing about religion, politics, borders, caste or the India-Pakistan conflict. Neutral names of places; say "hamare yahan", never "in India" or "in Pakistan" as if the viewer lived there.

## Script and voice
`falas.json`: `say` = the caption in Roman Urdu (plain Latin letters), `tts` = the same sentence in Devanagari, WORD FOR WORD (same number of words, numbers written as words, no Latin letters). `exemplo_falas.json` is a model (do not use its topic). English words that everybody says (flight, button, seat, lift) stay, written in Devanagari in `tts`.
- Think and write in Hindi from the start, how a friend tells a story; do not translate from English. No bookish words (Sanskrit-heavy or Persian-heavy): "madad", not "sahayata" or "imdaad". Read it aloud.
- Limits (measured with the same narrator at the same speed): 16-22 sentences, 155-205 words, 8.5-12.5 words a sentence, 50-68 s. Hindi needs about 20 % more words than English for the same thought, so the story must be a little simpler. tools/regras.py checks it.
- Roman Urdu spelling, always the same: hai, hain, nahi, mein, ke, ki, ko, kyun, kya, ye, wo, aur, lekin, phir, wapas, apna, bohot, zyada, sirf, awaz, darwaza, paani, log.
- Voices: the same as Curiboo (already in tools/voz.py). No Kokoro: if ElevenLabs refuses, make no film, post nothing and tell Aizaz.
- After narra.py look at `som/legendas.tsv` once: no caption may be odd or misspelled.
- Big words on the screen and the thumbnail: Roman Urdu, 1-3 words (thumbnail 3-6).

## Final and publishing
The listening test in tools/revisa.py compares the finished film with the clean voice (Hindi). Title: Roman Urdu, same title rules as the runbook (at most 45 characters). Description and captions for TikTok and Instagram: Roman Urdu, same rules; made-up story line = "Kahani farzi hai, science asli hai."
**Accounts: the Zapier DEFAULT connections are Curiboo's.** Every upload must go through `execute_zapier_write_action` WITH `connection_id`. Never use the direct tools `youtube_upload_video` or `buffer_add_to_queue`: they would post on Curiboo.

## Lessons (newest last)
2026-12-27, setup: a 41 s Hindi sample with the same narrator: 217 words a minute inside sentences, breath .36 s, every sentence end falls. A Hindi script of 247 words would have lasted about 80 s, so 155-205 words.
2026-12-27, dx_chai (hidden_reason, `on_purpose`, ending clean; first film, all three channels 16:07 PKT, 2 h 20 min from start to post):
- **YouTube, read this before every upload:** the call came back as an ERROR ("doesn't have permissions to upload and set custom video thumbnails"), but the video WAS uploaded and public. Never answer this error with a second upload. Look at the uploads list first (playlistItems, playlistId UUhbwUP4rluG1XJWEEJSzIXA). Until Aizaz has verified his phone number for this channel (youtube.com/verify) leave the `thumbnail` parameter out; YouTube then picks a frame by itself. The `_zap_raw_request` read needs `method` GET and `fail_on_errors` false in params.
- Hindi length: 200 words = 64.3 s. The first draft had 266 words; cutting whole ideas (not words) brought it down. Voice of the whole film cost about 370 credits.
- One set library (station, trains, fog) gave all 16 scenes; look at the empty sets first (2 min), then people, then every 9th frame. 56 jobs, 79 minutes, no scene rendered twice. Fog must also cover the 2D people (`neblina_g`), and lamps must be `emis` materials or the fog paints them grey. Demand found: car brakes fail 11 of 11 over 448,000 and gas leak 7 of 7 over 513,000 (free, dont_do_it); holes under the gas cylinder only 5 of 11 over 20,000; yellow strip on the platform is dead.
2026-12-28, dx_cylinder (hidden_reason, first `chase`, first loop; all three channels 16:02 PKT, 2 h 16 min from start to post):
- **First number of the channel:** dx_chai had 123,285 views, 998 likes and 75 subscribers 24 hours after the upload (public counter, 28 Dec 16:02 PKT; Analytics is still empty). One film is no proof, but an everyday thing of the viewers with one hidden reason is the pattern to repeat first.
- **Check every topic for Pakistan too.** Nearly all rivals call the cylinder code an "expiry date"; Indian Oil says it is only the date of the next test, and OGRA says the code is not used in Pakistan at all (Geo fact check). A viral claim can be wrong in one of our two countries: search "fact check" + topic before the script, use the careful word in the film and put one line about the other country into the description.
- Demand on 28 Dec: cylinder code 10 of 12 over 20,000 (best 7,793,392); dead: fan with 3 blades 1 of 12, clay pot 1 of 12, clap in an old fort 2 of 12, secrets of old forts 1 of 12, lines on bank notes 0 of 3. Long search phrases find almost nothing: use 3 to 5 words.
- Uploading without the `thumbnail` parameter gave a clean answer on the first try. A person who carries a big thing the whole film: leave out his own arms and draw upper arm behind and forearm over the thing (`AtorH` + `abraco`). Look points of somebody seen from the side must lie on his own y, or he turns the back of his head to the lens. 55 jobs, 84 minutes, no scene rendered twice.
2026-12-29, dx_kheer (first dont_do_it, new shape `lucky_fear`, ending clean; all three channels 17:23 PKT, 3 h 37 min from start to post):
- **Public counters, 29 Dec 13:50 PKT:** dx_chai 373,027 views and 2,503 likes after two days, dx_cylinder only 1,343 after 22 hours. Same lane, same quality, demand checked for both: so one good film says nothing about the next one yet. Compare the kind of story (chai: danger and fog, cylinder: a man on a wrong track) when five or more films are out, not before.
- `lucky_fear`: a silly fear (one drop of kheer) forces the hero to do exactly the right thing (handbrake slowly), and the explanation is one sentence. Joke and safety advice are the same thing: look for this first in every dont_do_it topic. Official steps for brakes: pump, lower gears one by one, handbrake gradually; only the description says "do not switch off, do not drive on".
- Listening test: "after adjusting 15 dB" is NOT enough when an effect has the same pitch as the voice (tyres 90 to 900 Hz, stamps, a moo under a word). Keep engine and wind under 260 Hz, put loud effects into the breaths, `AMB = -4.5`. The test itself is random when Whisper falls back to a higher temperature, so read the mix three or four times (`transcribe` on som/mix.wav, 1 minute each) before the 8-minute final.sh.
- A close-up from the front seat showed the driver's seat EMPTY; the every-9th-frame check on plain plates cannot see it. For every close-up ask who else must be in the car. Redo of one scene with `TAM=12 tools/envia.sh PROJECT L1` = 8 small jobs, 11 minutes.
- Fast motion check: compose the 2D people on plain grey plates (all scenes, every 5th frame, 30 seconds) and use real 3D frames only for scenes where things move. The flyover needs 3.8 GB, so two tests at once are killed here. 55 jobs, 80 minutes.
- Demand on 29 Dec: petrol pump underground tanks 12 of 12 over 24,000 (best 1,801,289, free), hanging truck wheel 3 of 3 over 281,000 (free), stones between rails 12 of 12 over 39,000 but very crowded; dead: white paint on trees 0 of 7.
