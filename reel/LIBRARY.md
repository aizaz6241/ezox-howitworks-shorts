# EZOXIFY reel LIBRARY — everything the engine can already show (check here BEFORE building)

Rule (Aizaz, 2026-12-22): when the scene plan needs something that is not here, BUILD it properly — real proportions,
PBR textures (Poly Haven via `fetch_assets.py`), bevels/details, good materials — never a quick placeholder. Then
ADD it here: a `buildXxx()` / prop in `engine/engine.js`, one reference still in `library/<name>.jpg`, and a line below
(name, how to use, coordinates). The next video reuses it.

## Sets (`"set"` in a shot)
| set | what | key coordinates | still |
|---|---|---|---|
| `city` | real-scale city (instanced blocks, roads, plaza with trees/lamps/benches), Taipei 101 at the origin; `fx.clean` turns every other building white so the hero pops | plaza "stage" for characters around angle 2.16 rad, e.g. [-27.7,0,41.6]; podium box x −15…95, z −30…50 (don't put the camera inside) | library/city_tower.jpg, library/measure_clean.jpg |
| `xray` | city + the tower's top segments fade to glass (`fx.xray.fade`), inner floors + the golden damper appear | tower top ~380 m, ball ~360 m | library/xray_clean.jpg |
| `office` | top-floor office 430 m up (city below the windows): desk (top y 0.79, z −2.4), lamp, notepads, plant, chair, hanging lamp (`fx.office_sway`), coffee cup (`fx.spill`), blueprint on the desk | windows at z −6; floor y 0 | library/office_blueprint.jpg |
| `damper` | 5-storey atrium with the 660-t tuned mass damper: 41 gold plates, 92 cables, 8 red hydraulic dampers, bumper ring, viewing balcony | ball centre 0; balcony floor y −1 (−z side, r 8.2–12.4); room floor y −7 | library/damper_ball.jpg |
| `studio` | clean seamless light-grey cyclorama — any topic's cut-away explanations | floor y 0, wall curves up behind z −20 | — |

| `pisa` | the Leaning Tower at real scale (8 storeys, 180 gallery columns, arches, belfry + bells, door), lawn, stone path, 46 Tuscan houses, cypresses; it leans to +x (LOW side), −x = HIGH side. `clean` = blue-grey world, marble pops. Code: `engine/pisa.js` | face-on camera from +z (tower 55 m high: r ≈ 105–115, fov 42); close-ups at z 90 on the path ("whole tower behind the character"); drills / lead on the −x side need `"sunDir":[-.55,.6,.5]` | library/pisa_tower.jpg, pisa_lead.jpg, pisa_door.jpg |
| `pisa_cut` | the same tower on a block of soil with an open front face: grass, sand, blue soft clay, foundation slab, 3 screw drills with holes, anchors — env `diorama` (plain light-blue background) | block x ±25, y 0…−22, front face z 10; look at [−8,−1,10] for the digging | library/pisa_cut.jpg |

## Props / effects (`fx`)
`clean` (highlight mode) · `xray: {fade:[t0,t1]}` · `measure: {x,z,top,grow:[t0,t1],unit}` (growing line + live counter,
always kept inside the frame) · `sway` (tower) · `ball` (damper swing) · `build` (41 plates stack up) · `marks` (1 m
marker) · `beams` / `beams_drop` (steel I-beams fall into a pile) · `rain`, `wind`, `quake`, `shake` · `office_sway`,
`spill`, `nolamp`. In-world text: `label()` in engine.js (signs, numbers on objects). Trees: the engine's stylised
tree() (never Poly Haven trees — 1.6 M triangles each).

Any set: `hmeasure: {from,to,value,unit,grow,w,at}` = HORIZONTAL measuring bar with a live counter, or `{screen:[x,y],value,unit,pre,grow}` =
a floating counter ("0 → 14,500 tons"); shot key `sunDir` turns the sun for one shot; env `night` (moon + stars), env `diorama`.
Pisa only: `lean: [from°,to°,t0,t1]` (default 5.5), `creak`, `lead: [t0,t1]` (60 ingots drop on the high side), `tubes` (41 drills),
`lock: t` (chains + padlock snap on the door), `plumb: [t0,t1]` (line from the top edge), `ghost: deg` (yellow outline of the old
position, only the gap shows), `heap: [t0,t1]` (real-size 70 t soil heap at [−24,0,14]), `bath: [t0,t1]` (claw-foot tub fills with soil, same place);
cut-away: `clay`, `high` ("HIGH SIDE" arrow), `drill`, `dig`, `close`, `pile`, `anchor` — all [t0,t1]. Negative times = already done.

## Characters (`chars`, flat 2D, reel style) — library/characters.jpg
`eng` (yellow hard hat, round glasses, blue shirt, badge, belt) · `boss` (bald, moustache, grey suit, red tie) ·
`worker` (ponytail, green blouse) · `kid` (red cap, orange tee, backpack) · `you` (orange top). New looks go in
`LOOKS` (hair, hat, glasses, top kind, accent, vest, badge, belt, backpack). Poses: idle point wave cheer shrug hold
present scared hips phone think talk push (left arm up, "holding the tower"). Expressions: normal happy smug shock worried sick closed angry. Lines with
`"speaker"` get the character's own voice + lip-sync automatically.

## Camera
`from/to/look/look_to/fov` · `orbit` · `keys` (several points, each segment eased — climb, then pull back) · `dof` ·
`roll` · handheld wobble automatic. Transitions: `zoom`, `dip`, `flash`, cut.

## Poly Haven assets already used (fetch line in RUNBOOK.md §0)
HDRI: kloofendal_48d_partly_cloudy_puresky, entrance_hall, qwantani_moonrise_puresky (night) · textures: clean_asphalt, concrete_floor_02,
brushed_concrete, laminate_floor_02, metal_plate, concrete_pavement, rectangular_facade_tiles, marble_01, leafy_grass, clay_roof_tiles_02, brown_mud_dry, dirt, excavated_soil_wall, clay_floor_001 (Pisa) · models:
metal_office_desk, desk_lamp_arm_01, office_notepads, potted_plant_01, hanging_industrial_lamp, street_lamp_01,
modular_street_seating, modern_arm_chair_01. Browse more: `curl -s "https://api.polyhaven.com/assets?t=models"`.
Poly Haven has no vehicles/aircraft/people — build those from primitives + PBR materials with care (bevelled
edges, panel lines, windows, decals) and add them here.
