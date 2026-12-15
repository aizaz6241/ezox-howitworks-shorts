# Tools kept ready for later (use ONLY when Aizaz asks)

## video-shotcraft — product promo videos (chosen by Aizaz 2026-12-16)
- Repo: https://github.com/Vincentwei1021/video-shotcraft (Apache-2.0). A Claude skill: captures real pages of a
  website/app, picks from 124 motion "shot cards" (150 shots), storyboards, animates with Remotion, beat-syncs, adds
  sound design, checks frames → finished MP4 (+ CapCut/JianYing draft, browser editor "Motion Workbench").
- For: promos of Aizaz's own products/clients (EZOX gym manager, hostel software, portfolio, Fiverr gig videos) —
  NOT for the EZOXIFY cartoon Shorts.
- Use it: `git clone --depth 1 https://github.com/Vincentwei1021/video-shotcraft.git ~/.claude/skills/video-shotcraft`
  (≈57 MB, mostly demos + BGM), then read its `SKILL.md`. Needs Node 18+, ffmpeg, Chromium (pre-installed in the cloud box).
  Its SFX search uses Freesound (needs a free Freesound API key from Aizaz).

## earshot — real sound effects (in use since 2026-12-16 in toon2d/make2d.py)
- https://github.com/Leonxlnx/earshot (MIT): `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`.
