# Library: what already exists. Look here first, then build what is missing and add it

## biblioteca/mov.py (motion): `lisa`, `quica` (spring), `funil` (whirlpool profile), `chave` (camera key)
## biblioteca/pecas3d.py (3D world)
| Piece | What it is |
|---|---|
| `ceu(giro)`, `longe(z)`, `mata(radius, n, z)` | sky and sun, far hills, far tree line |
| `terreno(f, foco=)` | ground from a height function f(X,Y); steep faces turn to mud. `barranco` = bluff over a wide lake |
| `lago(p, D, r0, forca, gira, fundo=)` | lake; with D it has a turning whirlpool that can open over time |
| `jorro_mat` | falling or running water material (see scenes F and I of lago for a waterfall and a canal) |
| `corte(...)` | the ground cut open: water, mud, clay, salt, mine with pillars, rails, lamps, drill |
| `sal`, `camada`, `No` | salt rock, soil layers, node helper for new materials |
| `sonda`, `trelica`, `vagao` | oil rig, lattice tower, mine cart |
| `barcaca(i)`, `rebocador`, `bote`, `casco`, `navio` | cargo barge (5 looks), tugboat, rowboat, hull maker, three-masted warship |
| `placa` | wooden sign (text on it with `escrito` in 2D) |
| `tufos`, `seixos`, `cerca`, `batatas`, `monte` | grass, pebbles, rail fence, potatoes, heaps |
Scene ideas inside `projetos/lago/mundo.py`: pier and calm shore (`margem_baixa`), high bluff (`margem_alta`), rig deck (C), mine hall (E), mine entrance building (J).
Engine pieces (`engine/motor`): `natureza` arvore trigo cerca casa cata caixote caminhao metralha; `joias` lampiao binoculo cantil chapeu relogio chave cadeado engrenagem rolo_corda flor frente lupa moedas camera_antiga; `interior` galeria porta banco cama bau; `industria` palacio elevador palco barril predio; `paris`; skies ceu4_dia, ceu4_por, ceu4_noite, ceu4_ny, ceu4_paris.

## biblioteca/elenco2d.py (characters and drawn effects)
Cast added to the engine's 37: `pesc` fisherman, `chefe_s` foreman, `oper` `oper2` workers, `min1..min4` miners, `capit` captain, `us1` `us2` soldiers. New hats: `capacete(colour, lamp)`; vests: `colete(colour)`.
Props: `pizza`, `mao_pizza`, `vara` (fishing rod). Effects: `espirro` splash, `medida` measuring line with label, `numero` popping number on a 3D point, `escrito` text on a board, plus the engine's `titulo`, `exclama`, `poeira`, `confete`.
## biblioteca/porco2d.py: `porco` (pig: eats, falls, ghost with halo) and `bandeira` (waving US and UK flags)
