# 3D piece library — `toon3d/pieces/*.py`

**Owner's rule (Aizaz, 2026-12-14):** every thing the voice talks about must be SEEN on screen. If the library
has it → use it. If it doesn't → BUILD it here first, use it in the video, and commit it so later videos can
reuse it. Never replace the topic visual with a generic set ("the kid standing in a park") because a piece
was missing. Full production quality, every shot related to the words.

## What is already in the library
Built-in sets: park, street, station, graveyard, village, sea (beach), room_day, room_night, classroom, kitchen,
lab, studio. Built-in props: table, chair, laptop, book, letter, coins, money, gift, crate, tree, pine, bush,
flower, lamp, streetlamp, bench, house, car, phone, trophy, sign, bowl, bed, train, boat, rock, candle, board,
heart, flask, collar, gravestone, statue.

Pieces (each file's docstring lists its options):
| file | sets | props |
|---|---|---|
| `earth_space.py` | `space` (stars + nebula), `tunnel` (falling through the planet: crust → mantle → glowing core, walls rush past) | `earth` (realistic planet, clouds, glow), `earth_cut` (cut-away layers + tunnel + falling 'you' dot) |
| `sea_life.py` | `underwater` (sea floor, light rays, seaweed, sparkles, bubbles) | `jellyfish` (cute, pulsing, moods, shrink/appear), `jelly_blob`, `polyp` (grows, buds baby jellyfish), `fish`, `tank` (aquarium) |
| `ground_water.py` | `ocean` (open sea to the horizon) | `hole` (real pit cut into any ground), `splash` (droplets + ripples), `stopwatch` (time passing) |
| `kitchen_science.py` | `molecules` (inside your food: cute water molecules twisting, `heat` speeds them up + orange glow) | `microwave` (hollow, see-through door, bowl, `xray` + `waves`, `door_open`, `steam`), `choc_bar` (`melt`, `upright` for a pocket), `radar` (1940s magnetron rig), `popcorn` (kernels pop out), `egg_boom` (egg bursts, `splat` onto a face), `molecule`, `waves` |
| `frozen_treats.py` | `porch` (old wooden porch + clapboard house; day/sunset/cold blue night, `frost` creeps over the boards, `sparkle` ice glints) | `soda_cup` (glass of soda + stirring stick: `stir`, `freeze` window, `frozen`, `empty`), `popsicle` (`shape` cup/bar, sparkle), `pop_pile` (heap of colourful pops, `pop_in`), `thermometer` (`drop` to freezing) |
| `octopus_oracle.py` | `stadium` (football pitch, stands full of fans in team colours, floodlights, `confetti`) | `octopus` (cute, 8 waving arms, moods, `crown`, `hug`), `flag_box` (Paul's clear box: `flag` germany/spain/england/…, `open`, `lower`, `pop`, `tick`, `glow`), `soccer_ball`, `frying_pan` |
| `wood_frog.py` | `snow_forest` (northern forest clearing: `season` winter = deep snow + snowy pines + `snowfall`, spring = moss, melting snow, flowers; `time` day/sunset/night) | `frog` (cute wood frog with robber mask: `xray` see-through with `heart` still/beat + `heart_start`, `liver_glow`, `sugar` sparks, `brain_at`; `frozen`, `freeze`/`thaw` ice crust, `sleep`/`wake_at`/`sleep_at`, `hop_from`+`hop`, `kick_at`), `ice_block` (clear ice with cracks + glints: `grow`, `shatter_at` = flying shards) |

Read a file's docstring before using it (it is short). Add a row here for every new file.
Worked example of a SHOW-IT video: `toon3d/stories/2026-12-14-what-if-fell-through-earth-v2-showit.json`.
Render cost: `tunnel` shots ~35–50 s/frame (2 CPUs), other sets ~16 s/frame — a 27 s video took ~2 h.

## Motion for any prop / piece — `"anim"`
`{"spin": 360, "spin_axis": "z", "move_to": [x, y, z], "scale_from": 0.01, "scale_to": 1, "bob": 0.05,
"ease": "inout|in|out|linear", "from": 0.0, "until": 1.0}` (from/until = 0–1 window of the shot;
`scale_from` = springy pop-in).

## Characters in the air
`"z": 1.2` (start height), `"fly_to": [x, y, z]` (+ `fly_ease`, `fly_from`, `fly_until`), or
`"path": [[u, x, y, z], …]` waypoints (u = 0–1 of the shot) for hops, pop-outs, fall-and-return;
`"hover": 0.05` (bob), `"tilt"` / `"tumble"` / `"roll"` (degrees), `"spin"` (deg around z over the shot).
Air poses: `fall` (flailing drop), `float` (weightless), `dive` (superman), `jump` (knees tucked).
Below a `hole` or under the `ocean` surface a character is hidden — use that for "pop out" moments.

## Writing a new piece (≈ 5–15 min, worth it)
Create `toon3d/pieces/<topic>.py` (one file per topic family: animals_sea.py, body.py, machines.py, …):
```python
"""<what it adds + options>  (sets: … / props: …)"""
def register(H):
    def my_prop(root, o):            # build everything parented to root (local coords, metres, z up, camera at -Y)
        H.ball((0, 0, 0.5), 0.5, H.M("#ff9a3a", 0.5), parent=root)
        return root
    def my_set(spec):                # a whole place: ground/sky/lights; spec = the shot dict (your options)
        H.outdoor_light(); H.ground("#88aa66")
    return {"props": {"my_prop": my_prop}, "sets": {"my_set": my_set}}
```
Helpers on `H`: `box(loc,size,mat,bevel,rot,parent)`, `ball(loc,r,mat,scale,parent,seg)`,
`cyl(loc,r,depth,mat,rot,parent,verts,r2)`, `empty(name,loc,parent)`, `light(kind,loc,energy,color,size,rot,aim)`,
`M(hex, rough, metal, emit, alpha)`, `world(hex, strength)`, `sky_dome(top,horizon)`, `outdoor_light()`,
`ground(hex)`, `prop(kind,…)` (reuse any prop), `nodemat(name)` / `principled` / `tex_obj` / `ramp` (procedural
node materials: noise, waves, gradients), `emit_mat(hex, strength)`, `cut_ground(cutter)` (boolean holes),
`key_every_frame(obj, fn(u, t))` (animate anything per frame), plus `bpy`, `math`, `Vector`, `NF`, `FPS`, `rnd`,
`spec`, `time`. Copy patterns from `earth_space.py` / `ground_water.py`.
Quality bar: real proportions where it matters (Earth's layers, an animal's shape), readable silhouette at phone
size, procedural textures instead of flat colour for big surfaces, glow/emission kept ≤ ~2 so AgX doesn't wash
it out to white. Test: `python3 toon3d/make3d.py --project $P --stills --only N` (add `"still_at": 0.8` to a
shot to check a later moment). Fix, then render.
