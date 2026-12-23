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

## biblioteca/loch3d.py (deep water, Scotland, film set) - `from loch3d import *` also gives all of pecas3d
| Piece | What it is |
|---|---|
| `nessie(p, rot, s, gibas=, velha=, boca=, so_pescoco=)` | 30-foot sea-monster film prop; humps are separate objects, `velha` = 47 years under water, `so_pescoco` = only head and neck; returns root, humps, head, jaw |
| `cabeca`, `domo`, `pele` | monster head with teeth and bulging eyes, hump shell (whole or half), painted / rusty skin |
| `robo`, `farol`, `subzinho` | yellow survey robot (torpedo), spot lamp, 1960s mini submarine |
| `fundao(cor)` | deep dark lake bed. Needs clip keys `tons=AGUA, ar=(colour, near, far, .95), chao=None`; draw lamp beams with `feixe2d` in 2D |
| `loch(giro, praia, castelo_=)`, `encosta`, `mat_loch`, `castelo`, `pier`, `barco_pesq` | Highland loch with heather hills and pines, castle ruin, pier, survey boat |
| `cinecam`, `refletor`, `cadeira` | film camera on tripod, film lamp, director's chair |
| `varrido`, `catm`, `esfera`, `tomba`, `fundo_cor` | sweep an ellipse along a curve (animals, necks), smooth curve, ball, animate by function, flat background |
Scene ideas in `projetos/nessie/mundo.py`: water cut face `face_agua` + `tampo` (B, H, L), boat cabin with monitor (D), theatre stage with curtains (E), studio with painted backdrop and glass tank (K), submarine cut open (L).
2D pieces added to elenco2d: `cient`, `cient2` scientists, `diretor`; `peixe`/`nada` cartoon fish; `feixe2d` beam, `neve` drifting specks, `bolhas`, `circulo` red ring, `seta` arrow, `pelicula` film strip, `clarao` flash; hand props `megafone`, `claquete`, `maquina`, `pincel`, `martelo_m`, `prancheta`, `tem_caneca`; `letra_m` for text at small scales.
