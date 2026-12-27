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
