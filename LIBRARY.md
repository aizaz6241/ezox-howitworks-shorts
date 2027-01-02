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

## biblioteca/carro3d.py (cars, church-side story) - `from carro3d import *` also gives all of loch3d and pecas3d
| Piece | What it is |
|---|---|
| `carro(p, rot, cor, cor2, fita)` | red 1950s car you can see into: opening doors, cranks, dashboard, radio, seats, chrome, wedding ribbon. x = front, y = left (driver), z = 0 under the wheels. Returns root + dict(porta, portd, man, rodas, volante) |
| `porta_c`, `roda_c`, `paralama`, `anda_rodas` | single car door with crank, whitewall wheel, fender, wheel spin |
| `bombeiro` | fire engine with blinking beacons, ladder, lockers |
| `telefone` | phone on a dashboard mount (screen drawn in 2D with `tela_fone`) |
`carro_medidas.JAN` = window corners, `carro2d_num.no_carro(pose, p)` = car coordinates to world (also in 2D).
Scene ideas in `projetos/carro/mundo.py`: lake with a hole for a cabin `lago_furo`, shore seen from the water `margem`, wood road `estrada`, lake cut open `tanque` (above and below the water in one picture), door in a water wall (K), house cut open in a storm (L, `ceu_cinza`), church `igreja` with pews, coloured windows and carpet.
## biblioteca/carro2d.py: `noivo`, `padrinho`, `noiva` (with `veu`, `noivinha`, `buque`), `bombeiro`; `vidro_c` window glass that winds down, `crono` countdown, `agua2d` tint for the cut water, `empurra` pushing arrow, `tela_fone` / `fone_mao` phone with a face, `motor_rx` x-ray engine, `pinga` drips, `poca` puddle, `camada_z` drawing hidden by nearer things, `lugar` seat inside a moving car (give the actor `extra=dict(pernas=[])`). `lista` (tick list) is in `projetos/carro/cena2d.py`.

## biblioteca/aviao3d.py (big twin-aisle plane, inside and outside) - `from aviao3d import *` also gives all of carro3d, loch3d, pecas3d. Numbers in `aviao_medidas.py`
| Piece | What it is |
|---|---|
| `cabine(filas, y0, sem_meio, sem_esq, sem_alca, aberta, corte)` | whole cabin: carpet, oval windows with dusk, seats, curved bins with handles, reading lamps, ceiling lights. `sem_meio` / `sem_esq` = rows left out so the lens can stand there; `sem_alca` = bins without handle; `aberta(q)` opens that bin |
| `parede_fundo(abre)` | back wall with the closet door (opens with `abre(q)`), coats inside, keypad `teclado` |
| `assento`, `janela`, `porta_bin`, `corpo_bin`, `psu`, `carrinho`, `cobertor`, `cabides` | single seat, window, bin door and box, lamp panel, food trolley, folded blanket, coats on a rail |
| `sotao`, `escada`, `porao` | hidden bedroom with eight beds and a trapdoor, steep stairs, hold full of suitcases |
| `fuselagem(yj, xc, tampa)`, `asas` | whole white and coral plane; `yj` cuts a hole in the side, `tampa(q)` slides the two skin panels away; `yj=None` = closed plane |
| `nuvens(list, vel)`, `ceu_por`, `clona`, `almof` | drifting 3D clouds, sunset sky, copy a piece with shared meshes (cheap), soft box |
Scene ideas in `projetos/aviao/mundo.py`: `aviao_cortado` = the plane cut open with cabin, bedroom, stairs and hold in one picture (L1, M1, N1).
## biblioteca/aviao2d.py: `eu` (yellow hoodie), `vizinho`, crew `aero1..3` `com1` `com2`, `pij` (pajamas), `senh`, `guri`, `corr`; `Ator` that knows its face (`s.p`); `senta(name, x, y, ...)` sits somebody in a seat with legs; `mascara_o` sleeping mask, `manta` blanket up to the chest, `balao` thought cloud with a drawing inside (`vaso`, `cob_ic`, `monstro`), `paraquedas`, `zzz`, `dorme2d` sleeping head from the side, `tique` tick or cross, `frio` shiver lines. Arm targets with three numbers are (out, forward, UP from the neck): crossed arms need a negative last number.

## biblioteca/navio3d.py (steamships, sea, harbour) - `from navio3d import *` also gives aviao3d, carro3d, loch3d, pecas3d. Numbers in `navio_medidas.py` (hull shape `meia`, `proa`, `conves`)
| Piece | What it is |
|---|---|
| `navio_v(p, rot, tipo, rosto)` | whole 40 m steamship from any side, keel to funnels: `'faca'` = black, sharp bow, two funnels; `'nariz'` = teal, big red nose, striped funnel, `rosto` = clown face painted on the right side |
| `casca(..., x0, x1)`, `nariz_v`, `decal` | hull skin (whole or cut), red steel bulb with seams and rivets, painted patch that follows the hull |
| `cargueiro` | giant container ship with the same nose |
| `mar(q0, q1, vel, amp, navios=((ship, foam),))` | sea with real moving waves; foam lines follow each ship |
| `onda_proa(v, h, cresce=)` | wall of water round a bow; `balanco` = ship that rolls (people on deck: `pose_b`, `pe` at the end of projetos/nariz/plano.py) |
| `corte_mar(yc, q0, q1, vel, h)` | sea cut open with a surface that changes shape: h(x, q); tint with `agua_c` |
| `doca(c, giro, tipo, rosto)`, `obra` | dry dock with the ship on blocks, scaffold |
| `cais(q0, q1, giro, z=)` | stone harbour quay with bollards, tyres, lighthouse; `armazem`, `guindaste`, `farol_t` |
| `caldeiras(q0, q1, carvao)` | boiler room with two furnaces, coal heap that gets smaller |
| `sucata` | ship breaking beach: half a ship with its ribs out |
Thick fog: `nublado` + `neblina_` in projetos/nariz/mundo.py (fog inside the materials; the clip key `ar` leaves white rims round far things).
## biblioteca/navio2d.py: `heroi` (goggles on a cap), `patrao` (bowler), `capk` (white captain's hat), stokers `fog1` `fog2`, `pintor`; `solda` welding light with sparks, `tocha`, `travesseiro` hugged pillow, `pa_c` shovel, `lenco`, `fones` headphones, `fumaca` funnel smoke with wind, `gaivota`, `corda2` rope, `agua_c` cut water, `curva_m` fat wave line, `seta_v` up / down arrow with a word, `ruido_o` noise waves, `brilho_m` glint. Three-number arm targets count OUTWARDS for both hands (left hand too).

## biblioteca/elevador3d.py (elevator, tall building cut open, machine room, lobby, playground) - `from elevador3d import *` also gives navio3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `elevador_medidas.py`
| Piece | What it is |
|---|---|
| `cabine_e(q0, q1, pos, frente, abre, cabo, aceso)` | elevator car, front cut away: walnut and brass, checker floor, doors with windows (`abre(q)` opens them), button panel with a big G (`aceso(q)` lights it), number display, steel frame and ropes outside. `pos(q)` = place in the world |
| `predio_e(ks, q0, q1, desce, salas, abre)` | floors ks of the cut-open building: shaft with hall doors, rails, lamps, and furnished rooms on both sides (`sala`: living, bedroom, kitchen, library, bathroom, music). `desce(q)` moves the whole building past a car that stands still (best way to show speed); `abre=(floor, f)` opens the hall doors |
| `peso_e(q0, q1, pos)` | the iron block (counterweight) in its frame; `cabos_e` steel ropes |
| `maquina(q0, q1, gira, freio, mola_voa, garra)` | machine room: 2 m rope wheel, brake 1 (drum, two shoes, spring that can fly off), brake 2 (red jaws on the ropes) |
| `topo_e` | roof: slab with hazard stripes, machine house, water tank, antenna; `cidade_e` dusk city round it |
| `saguao(dial=)` | art deco lobby with brass doors and a floor dial; `bexiga` balloon, `presente` gift box |
| `parque`, `gangorra(ang)` | sunny playground, seesaw that tilts |
| `listrado`, `ferro_velho`, `molinha` | hazard stripes, old cast iron, coil spring |
Scene ideas in `projetos/elevador/mundo.py`: car stands still and the building runs (A1, E1), camera goes through the wall to the iron (H1), camera rides with the iron (I1), whole building with one yellow rope (I2), both side by side (J1, K2), hall behind the open doors (P1, `corredor_e`).
## biblioteca/elevador2d.py: `papa` (cardigan, bow tie, party hat), `menina` `amiga` `amigo` `tia` party guests, `halt` weightlifter (`barra` barbell on the shoulders, `barra_ponta` seen from its end), `paizao`, `filho`; hats `festa` `festa2` `tiara`; `bolo` cake (`mao_bolo` in both hands, `bolo_teto` on the ceiling, `bolo_cabeca` on a head), thought icons `fantasma` `moleque` `botao_mau`; `visor` red floor number, `andar_pintado` number on a wall, `faiscas` sparks, `linhas_v` speed lines, `cone_luz` glow, `grito_t` sound word that stays on the screen (use it instead of `exclama(txt=...)`: `exclama` spaces words of more than one letter badly).
`tools/so2d.sh PROJECT SCENE FRAMES` redraws only the 2D side of test frames in 1 second.

## biblioteca/praia3d.py (sunny beach, breaking waves, rip current, bathroom) - `from praia3d import *` also gives navio3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `praia_medidas.py` (y < 0 sand, y > 0 sea, the calm strip runs along x = 0; `chao(x, y)` = height of the sand)
| Piece | What it is |
|---|---|
| `Ondas(lam, vel, f0, y0, amp, faixa, perto, cheio)` | the surf: one object shared by the 3D sea and the 2D people (`altura(x, y, q)`). `f0`, `y0` = a crest is at y0 in frame f0, so a wave can hit somebody on a word; `faixa=False` = no calm strip |
| `mar_praia(O, q0, q1, foco, alc)` | sea with real moving breakers, white lips (`rolo`), foam lace, dark calm strip with streaks that run out |
| `areia`, `ceu_p`, `fundo_praia` | sand (dry and wet), light, what is behind the beach: striped huts, palms, green hills |
| `guardasol`, `toalha`, `caixa_t`, `bola_p`, `castelo_a`, `palmeira`, `cabana`, `posto`, `boia_s`, `boia_m` | umbrella, towel, cooler, beach ball, sandcastle, palm, hut, lifeguard chair (platform 2.34 m up), life ring, swimming buoy |
| `pato(p, rot, s)` | giant inflatable duck with sunglasses, head towards +x; s = .088 = bath toy |
| `banheiro(q0, q1, abre)` | tiled bathroom, claw-foot tub, water that starts to whirl with `abre(q)`; `louca` clean enamel, `branco_t` white painted wood |
Scene ideas in `projetos/pato/mundo.py`: looking out to sea (`base_p(c)`), looking back to the beach (`tras=True`, use the clip key sol=SOLB), from above (`vista`), giant plug on a chain (K2). If the lens looks along the shore (+x) use `morro=False`, the far hills end there.
## biblioteca/praia2d.py: `banh` (striped swimsuit hero, `creme` on the nose), `salva` lifeguard, `olimp` swimmer with cap and `medalha_o`, `ban0..ban9` `guri2` bathers; `nadador` + `pinta_nado` = front crawl with foam and splashes, `banhista` + `na_agua` bathers in the waves, `na_areia` people on the sand, `monta` rider in the duck, `boiando` floating on the back, `anel_agua` foam ring, `respingo` splash that does not hide the face, `cartao` postcard frame round a piece of the world, `pato_ic` duck drawing, `medida_h` measuring line with the word above, `bolha_z` foam hat, `tampinha` bath plug on a chain.

## biblioteca/moeda3d.py (coins, barber shop, bakery, king, old street, mint) - `from moeda3d import *` also gives carro3d, loch3d, pecas3d
| Piece | What it is |
|---|---|
| `moeda(p, rot, s, R, linhas, rosto)` | big detailed coin facing -y: `rosto` 'rei' (king with ears) or 'aguia' (modern, 25); `R` < 1 = shaved; `linhas` True = lines round the edge, 'liso' = smooth edge, both in 24 arcs that `some` can hide one by one |
| `prata`, `PRATA`, `PRATA2`, `PRATA3` | cartoon silver with bright band and tarnish (normal, dark field, fresh cut) |
| `pilha`, `monte_m`, `aparas`, `suporte` | stack of coins, heap of coins, heap of silver curls, brass stand |
| `barbearia`, `cadeira_b`, `poste_b`, `capa_b`, `espuma_b`, `frasco`, `bancada` | barber shop, chair, turning pole, striped cape, lather, bottles, work bench for close-ups |
| `padaria`, `pao` | bakery with counter, shelves, brick oven; four kinds of bread |
| `sala`, `janela_r`, `casa_b` | plain room with floor, walls, cornice; daylight window; rich living room (`cor` = damask wall) |
| `banheira`, `privada` | silver claw-foot bathtub, silver high-tank toilet (`claro` = light parts, for dark rooms) |
| `trono`, `coroa3` | throne room with carpet and banners, gold crown |
| `sobrado`, `rua` | half-timbered house, cobbled old street |
| `oficina`, `prensa`, `cadinho` | mint hall with furnace, screw press that turns, pot of melted silver on a fire |
| `cofre`, `mesa_cafe` | dark museum room with red alarm lamps, modern cafe table in a city |
## biblioteca/moeda2d.py: `barb` barber, `reiz` king (with `orelhas` ears), `pade` baker, `moca` mint girl with goggles, `barbudo` + `barbao` huge beard, `ladrao` + `mascara_l` burglar; `navalha` razor, `rei_m` / `mao_moeda` coin in 2D and in the hand, `colher` giant spoon, `jornal` newspaper; `raspas` falling silver curls, `polegar` giant hand with thumb, `fantasma` ghost, `fedor` stink lines, `raios` holy rays. `lamina` (razor on an edge with its hand) and `_roda` (wheel tool) are in projetos/moeda/cena2d.py.

## biblioteca/cidade3d.py (stone basement, farm yard with fairy chimneys, tunnel, stairs, rolling stone door, underground city cut open, old village) - `from cidade3d import *` also gives moeda3d, carro3d, loch3d, pecas3d. Numbers in `cidade_medidas.py` (`zp(k)` = ground of floor k, `celas(k)` = rooms of a floor, `POCO` = air shaft, `furo` = hole in the basement wall)
| Piece | What it is |
|---|---|
| `rocha(nome, cores, ...)` | chiselled soft rock in world coordinates (`cam` = layers, `emi` = glows a little); `PAREDE`, `GRUTA`, `PISO_M` ready made |
| `muro(...)` | wall of real blocks with a hole and missing stones; returns every block, so stones can fly out (G1) or swell as if the wall breathes (F3). `racha` = jagged crack |
| `porao_c(q0, q1, hora, furo_)` | basement at day, night or dawn: beams, shelf with jars, work table, plaster patch; two missing stones above the hole give the wall a FACE |
| `patio`, `vale`, `chamine`, `casa_t`, `muro_s`, `galinheiro` | farm yard, dry valley, fairy chimney, flat-roofed stone house, dry stone wall, hen house |
| `vila_a`, `tigela`, `mesa_p`, `banquinho` | old village street, bowl of soup, table, stool |
| `tubo_r(nome, L_, ...)` | rock-cut passage or vaulted room along any path; `pedra_roda(rolar=)` giant stone door that really rolls; `tocha_p` oil lamp in a niche |
| `cidade_c(q0, q1, pisos, luzes=)` | the city: 18 floors x 9 rooms with furniture (`mobilia`: kitchen, stable, church, school, jars, beds, press, grain, table, wine), air shaft, yard on top. `luzes(k, q)` = lamps go out floor by floor; `muitas=False` = 5 rooms a floor for close shots |
| `jarro`, `feno`, `tandoor`, `saco_g`, `vela` | clay jars, hay, bread oven, grain sack, candle |
Scene ideas in `projetos/galinha/mundo.py`: room seen from inside the broken wall (G2), zigzag stairs cut open (G5, path in `mundo_y.py`), stone door (I3), hens' hall (K1).
## biblioteca/cidade2d.py: `galinha(Q, q, P, vista=)` hen from the side (walks, pecks, sits, flaps), front and back, colours `CORES`; `vaca` cow (`so_tras` = stuck head down), `raposa` fox head; cast `dono` farmer, `esposa`, `vizin` neighbour, raiders `rai..rai3`, villagers `ald0..ald4`, `prof`, `cri1` `cri2`; `candeia` hand lamp whose flame bends, `marreta`, `coxa` drumstick, `escudo`, `lanca`, `trouxa`; `sopro` stream of air, `pedregulho` flying stones, `penas` feathers, `vapor`, `icone_x` crossed-out badge. In projetos/galinha/cena2d.py: `pinta2` (people and animals sorted by distance), `anda_h` (path of a hen), `gente` (hundreds of tiny people for far views), `_apaga` (dark rooms).
## biblioteca/rua3d.py (quiet street at sunset, fallen power line, glowing rings, birthday garden, pond) - `from rua3d import *` also gives elevador3d, navio3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `rua_num.py`
| Piece | What it is |
|---|---|
| `rua_t(giro, casas, tras, quebrado)` | whole street along y: wet asphalt, yellow lines, kerbs, pavements, eight houses, trees, mailboxes, hydrant, power poles with wires. `tras=True` = also houses and trees for a lens that looks towards -y or -x; `casas` = which houses |
| `ceu_t` | pink and orange sunset sky with warm sun |
| `casa_s(p, rot, cor, tel, ven, seed, lado)` | suburban house: siding, gable wing, porch with lamp, lit windows with curtains and shutters, chimney, bushes; `janela_c` one window |
| `poste_l`, `isol`, `fio` | wooden power pole (transformer can), place of an insulator, hanging wire |
| `cabo_vivo(f)` | cable that moves: f(q) gives its points in every frame (rebuilt per frame through `PC3.EXTRA`); `suaviza` smooth curve |
| `fio_c` | the fallen wire on the car (path `CAIDO`), `carro_t` = the 1950s car in teal |
| `aneis(q0, q1, raio, forca, fase, faixa, alterna)` | glowing rings in the ground: `raio(q)` how far they have come, `fase(q)` rings that travel outwards, `alterna` = two colours in turn for close-ups. Use for sound, heat, radio, shock waves |
| `jardim`, `seis` | birthday garden with string lights, flags, table, presents, balloons; big foil number 6 |
| `lagoa(q0, q1, t0)` | pond with real rings that run out after a stone falls in frame t0 |
Scene ideas in `projetos/coelho/mundo.py`: flickering light of a fire (`fogo_luz`), wire that snaps and falls on a car (C2), rings close up from the side (K1).
## biblioteca/coelho2d.py: `Coelho` = dad in a pink bunny suit (class: `pulos` real two-feet hops, ears that lag behind, `orelhas` by hand, `modo` = cartoon x-ray shock with white bones), neighbours `viz1..viz8` with `povo`, `cen` man with a carrot (`cenoura`, `mao_cen` with bites), `lili` girl with pigtails (`marias`), `celular` phone that films, `tela_911` / `fone911` emergency call with `atend` the dispatcher, `fogo` cartoon flames with smoke, `arco_e` electric arc, `chispa` zap star, `pulso_fio` light running along a wire, `proibido` red no-sign with a drawing inside (`ic_pe`, `ic_carro`). `corrente_p` (current through the legs), `pata` (big paw at the edge) and `pinta` that sorts hopping people are in projetos/coelho/cena2d.py.

## biblioteca/lixeira3d.py (theme park, tunnel street under it, golf cart, trash pipes, crusher, garbage truck, park cut open, space land) - `from lixeira3d import *` also gives moeda3d, carro3d, loch3d, pecas3d and the materials of elevador3d. Numbers in `lixeira_medidas.py`
| Piece | What it is |
|---|---|
| `lixeira(p, rot, s)` | trash can shaped like a dragon with an open mouth (front = +x, `lix(...)` in lixeira_medidas gives points of it); `boca_dentro` = the lens inside its mouth, looking out between the teeth |
| `praca(q0, q1, giro, cast, roda, lojas, baloes)` | park main street: shops both sides, bunting, lamps, topiary, balloons, castle, turning big wheel, roller coaster |
| `castelo_p`, `torre`, `roda_g`, `montanha`, `loja` (6 colour sets `LOJAS`), `toldo`, `poste_p`, `canteiro`, `topiaria`, `balao_m` | single pieces of it (own design, no real park) |
| `muro_s(abre)` | brick wall with a door that cannot be seen until it opens, passage behind it. `tijolo_m` has the flag `ref` so that no piece gets its own tint |
| `tunel(q0, q1)`, `corredor(q0, q1, cor)` | the street under the park, seen along +y or from the side: colour-coded walls, pipes, steel trash pipe, tube lamps, doors; `porta_t`, `cartaz`, `arara` rack of costumes, `lampada_t`, `cano_l` flanged pipe, `escotilha` trash hatch, `cozinha` serving window, `mesa_r`, `banco_r` |
| `carrinho_g` | golf cart with striped roof, two rows (seats `CART`); far-side people must be moved in x or the near ones hide them |
| `escadaria` | concrete stairs that come down to the lens |
| `saco3`, `lixo` | shiny trash bag, heap of trash |
| `prensa_l(q0, q1, desce)` | crusher hall: striped plate on two pistons, pipe mouth |
| `dentro_cano(q0, q1, vel)` | flying inside a pipe with light rings (use a weak `EMENDAS` push, .010, or the lens leaves the pipe) |
| `terra_corte`, `salas_t`, `aterro`, `mini_parque(sobe=)` | meadow cut open with ground water, two tunnel rooms, earth round and over them, small park on the roof that can pop up piece by piece |
| `cano_aberto`, `trem_lixo` | pipe open to the front, endless line of flying trash in it |
| `caminhao_lixo` | dirty green garbage truck with bags on top |
| `terra_e` | space land at dusk: white rocket, domes, planets on masts, light rings (not used in the film, tested) |
## biblioteca/lixeira2d.py: `turi` dad with a propeller cap, `zel` janitor, `prin` princess (`oculos_p`), `drag` man in a dragon suit (`capuz_t(juba)` mane long or cut + `capuz_f` hood), `pira` pirate (`pirata_f` patch and beard, `gancho` hook hand that can hold keys or a noodle, `braco_g` only the arm), `cowb` cowboy with `cavalinho` hobby horse, `astr` astronaut with `bolha_a` helmet; `copo` soda cup, `chaves2` car keys (`mao_chaves`, `chaves_m` in the world), `saco2` trash bag, `tigela` soup, `tesoura`, `sorvete`, `casca_b` banana peel, `capa_c` barber cloth, `tufos_q` cut hair, `buraco` dug hole, `jato2` water jet.
## biblioteca/rosto3d.py + rostos.npz (giant heads carved in stone) - numpy only
Four finished heads (`washington`, `jefferson`, `roosevelt`, `lincoln`), 1 unit from chin to hair, face towards -y: `malha_rosto(name)` gives vertices and faces in a moment from `rostos.npz`. A new head = one function made of balls and capsules (`_face(P, larg, queixo, nariz, ...)` + hair with `_mechas`, beard, glasses) added to `QUEM`; the first run takes 30 s a head, then add it to the npz.
## biblioteca/monte3d.py (granite mountain, hidden canyon, tunnel, buried boxes, ranger's porch, attic) - `from monte3d import *` also gives carro3d, loch3d, pecas3d
| Piece | What it is |
|---|---|
| `monte(giro)` | the whole mountain with the four heads (18 m each), rubble, pine forest, and the canyon with the doorway behind the last head. `CAB` = place and turn of each head; `nc(name, point)` in projetos/bode/plano.py gives the world point of a nose, a mustache, hair |
| `granito(name, colours, esc, racha=)`, `folha_r(name, f, us, vs, mat, amp, fr)` | granite with grain, stains and thin cracks; ANY rock wall: a sheet f(U, V) pushed out by broken-rock noise `quebra`; `mask` cuts holes |
| `pinheiros(P, h)`, `pinhal(area, n, seed)` | fir trees, hundreds in one mesh |
| `porta_r(q0, q1, tampa=, laje_=)` | canyon wall with an 18-foot doorway; `tampa(q)` = rock plug that vanishes at the blast; `tunel` = 70-foot rough tunnel with dynamite holes |
| `laje`, `cofre_t(lid, tit, teca, sobe)` | granite lid; ground cut open with a titanium box, a wooden box and white plates, each cover opens with its own function |
| `varanda(mesa_)` | log porch with checked tablecloth, forest and the small mountain far away |
| `sotao_f` | attic with beams, round window, trunk |
Scene ideas in `projetos/bode/mundo.py`: seesaw with the stone lid (G1), days racing over the stone (H1), glass platform of the far future with a ringed planet (H2), hanging scaffold (I2), box lowered on ropes (J2).
## biblioteca/bode2d.py: `bode` / `Bode` goat (runs, sits, jumps, `junta` = feet together on a peak, chews, thing in the mouth `itens`, hat with bites `chapeus`), `cabeca_b` its head, `vaca` cow; `guar` ranger (`guar_c` with hat, `guar_m` half hat), `escul` sculptor, `fut1..fut3` people with antennas, `neta`; things: `mapa_d` map, `bota_d` boot, `chapeu_m` ranger hat with n bites, `pernas_ar` legs in the air. In projetos/bode/cena2d.py: `moita` bush disguise, `tocha` torch, `foto` old photo that turns round, `detonador`, `luto` shovel with hat and scarf, `nave` flying saucer.

## biblioteca/parque3d.py (theme park: space land, wild west, fairy street, castle, hidden city under it) - `from parque3d import *` also gives elevador3d, navio3d, aviao3d, carro3d, loch3d, pecas3d
| Piece | What it is |
|---|---|
| `espaco(q0, q1, giro, foco, livre=)` | whole space land: star tiles, big retro rocket (returned, can be animated), domes with neon, saucer towers, planets on poles; single pieces `foguete`, `domo_e`, `torre_e`, `planeta`, `lampada_e`, `arco_e` |
| `faroeste()` | western street with mesas, cacti, saloon; single pieces `fachada_w` (sign centre in the docstring), `cacto`, `mesa_r`, `terra_w` ground |
| `castelo_f(p, s, obra_=)` | our own fairy castle, 16 m, cream walls, coral and teal roofs; `obra_=True` = half built |
| `rua_f()`, `loja`, `toldo`, `poda`, `baloes`, `pipoqueira` | pastel shopping street to the castle, shop, striped awning, ball tree in a pot, balloon bunch, popcorn stand |
| `parede_ch(abre, ..., escada_, xp)` | dull wall with a dull door that opens (`abre(q)`), stairs going down behind it; `fundos(c)` in projetos/tunel/mundo.py = the whole place |
| `corredor(...)` | underground street: colour bands, route lines with arrows on the floor, pipes, bulbs, shop fronts, costume racks (`arara`) |
| `cantina`, `descanso(q0, q1, porta_)` | staff cafeteria with soup, tiny break room whose door slams in front of the lens |
| `carrinho_g` | golf cart (seat and wheel positions in the docstring) |
| `corte_p` | park cut open: west, castle and space on top (z = `ZT`), one long corridor below, real ground under it |
| `obra_p` | building site: the park stands on concrete pillars, crane, ladder, bricks |
| `ilha(q0, q1, abre)` | whole park as a round island seen from above; `abre(q)` lifts it like a lid and shows the coloured corridors. `roda_gig` Ferris wheel, `tenda` circus tent |
| `piso_m(name, a, b, line, e, star)` | two-tone paving for any ground |
## biblioteca/parque2d.py: `caub` cowboy (`stetson` hat), `kid` with a turning propeller cap, `mae`, `chefao` boss with top hat, `astro` (+ `bolha_c` helmet), `alien` (+ `alien_c(tira)` head that comes off), `princ` princess, `drag` dragon suit (+ `asas_d`), `cav1` `cav2` front and back half of a horse (+ `cauda_c`), modern visitors `vm0..3` `vf0..2` `mini1` `mini2`; `sanduba` sandwich, `sorvete` ice cream that can fall, `bandeja_a` lunch tray, `planta_b` blueprint, `colher_s` spoon; things on two boots: `arbusto` bush, `caixa_p` box, `cavalo_p` pantomime horse; `laco` lasso (projetos/tunel/cena2d.py), `pontilhado` dotted route that draws itself, `espalha` magic stars, `vapor2` steam.

## biblioteca/hotel3d.py (1960s luxury hotel and the bunker behind it) - `from hotel3d import *` also gives elevador3d, navio3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `hotel_medidas.py` (`leaf(u, v, z, a)` = a point of the secret door in the world, for 3D and 2D)
| Piece | What it is |
|---|---|
| `corredor(q0, q1, abre, vasos, beco_)` | pink hotel corridor, lens looks to +y, dead end with loud flower wallpaper at y = 0; `abre(q)` = opening of the secret door in radians |
| `porta_sec`, `beco`, `tunel` | 62 cm thick steel door with wallpaper on it, bolts, red wheel; its wall; concrete tunnel behind |
| `papel(x0, x1, z0, z1, y, nome)` | wallpaper that runs on over neighbouring pieces: `floral` (loud, dark green) or `floral2` (pale). Drawn by `tools/feitos/faz_floral.py` |
| `quarto`, `tv_v(tela=)`, `chuvisco` | guest room; 1960s television with moving static (or any material on the screen) |
| `saguao_h` | lobby: checker floor, front desk with key rack and bell, columns, chandelier (`lustre`) |
| `salao(tipo)` | huge hall: 'cafe' = yellow breakfast room with `mesas`, 'baile' = ballroom |
| `banheiro_h(n)` | men's room with 2 n urinals running to the horizon |
| `patio`, `caixote_c`, `fachada_h` | delivery yard at night with a truck full of crates; white grand hotel, 4 floors |
| `dormitorio`, `beliche`, `catre` | dormitory without end, bunk bed, single cot |
| `salas_b(cozinha=)`, `paisagem_f`, `estante` | hospital and cafeteria side by side with the wall cut open; painted fake window; shelf of cans |
| `gabinete` | government office with red alarm lamp, desk you can hide behind, white dome outside |
| `morro` + `sala_c` | green hill cut open under the hotel; rooms of the bunker (furnished in `bunker()`, projetos/hotel/mundo.py) |
| `planta`, `betao`, `aco_v`, `azulejo` | potted palm to hide behind; concrete, vault steel, glazed tiles |
## biblioteca/hotel2d.py: `hosp` guest in a bathrobe (with `MASC`), `tec` TV repairman (with `oculos` sunglasses), `tec_v` the same with a white beard, `camar` maid, `mens` bellboy, `cozi` chef; `junta(...)` = several front props at once; `mao_tv` + `SEG_TV` television in both hands, `maleta` toolbox, `espanador`, `concha`, `pilha_latas`, `lencol` bed sheet between two people, `chef_fome` thought icon, `moldura_v` red frame that draws itself round a rectangle in the world. `par_danca` (dancing couple) and `pipoca` are in projetos/hotel/cena2d.py.

## biblioteca/escada3d.py (escalator with moving steps and brushes, two-storey shopping mall, shoe shine stand, poster, inside of the machine) - `from escada3d import *` also gives hotel3d, elevador3d, navio3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `escada_medidas.py` (`zl(y)` = height of the step line, `ponto(i, s, x, dy)` = tread of step i after s metres; runs along +y, up away from the lens)
| Piece | What it is |
|---|---|
| `escada(q0, q1, anda, escova_=, folga=, h=, comp=, aperta=)` | whole escalator: grooved steps with yellow edges that ride from comb to comb, skirt, two rows of real bristles, glass, handrail, comb plates, red stop buttons. `anda(q)` = metres moved; `escova_=.0042` dense bristles for close-ups; `folga` = wider gap between steps and wall |
| `degraus`, `lados`, `pentes`, `botao_s` | its parts alone; `botao_s` = yellow box with a red mushroom button that can be pressed |
| `predio_m(tras, plantas, luzes)` | sunny mall hall under a glass roof: ten + ten shops, gallery with brass railings, columns, neon lines, tiles, plants, benches |
| `loja_m(p, w, h, rot, cor, nome, tipo)` | one shop front with awning, solid letters and goods (`chapeu`, `donut`, `bola`, `lamp`, `caixa`, `sapato`); `texto3` = solid 3D letters for any sign |
| `estande`, `cavalete(cai=)`, `cartaz_p` | old shoe shine throne with brass foot rests; cardboard sign on an easel that can drop into place; yellow WARNING poster |
| `barriga(q0, q1)` | under the steps: undersides ride by, bright gap, gears |
| `piso_x(..., furo=)`, `vidro` | tiled floor with a hole; clear glass that does not hide 2D people |
Scene ideas in `projetos/escada/mundo.py` + `plano.py`: lens rides with a step (`segue=seg(i)` + 2D people with `base=NO(i)`), brush close-ups (C1, H2, I1), poster whose picture is the first frame of the film and swallows the lens (`cartaz` in cena2d.py, picture `quadro0.jpg` = finished frame 0): the best loop so far.
## biblioteca/escada2d.py: `Vend` = salesman in a yellow jacket with big readable shoes (`calcado(q)` = 'sujo' 'limpo' 'meia' None per foot, `calcas(q)` False = heart boxers, `preso(q)` = point where the machine holds the right foot, `quem=` another person with these shoes), `engra` old shoe shiner, `banda..banda4` marching band with `tuba`, `bumbo_b`, `trompete`, `pratos`; close-up shoes `sapatao` (mud, shine, lace), `bota_g`, `salto_g` drawn with `grande`; `fita_c` shoelace, `aranha` spider, `notas` / `mao_notas` fan of money, `calca_v` empty jeans, `coracao`, `nota_m` music notes, `cintila` glints, `lama_v` flying mud, `botao_v` drawn stop button. In projetos/escada/cena2d.py: `seta_c` arrow on the floor, `cadeado` padlock, `lampada` idea bulb, `teia` cobweb, `pingos` sweat, `mordida` bristles over a caught shoe. Remember: E and D arm targets both count OUTWARDS, also the left one.
## biblioteca/dedo3d.py (single-aisle plane by day with big real windows, outside skin, giant cut window, grand piano, cockpit) - `from dedo3d import *` also gives aviao3d, carro3d, loch3d, pecas3d. Numbers in `dedo_medidas.py` (`FIL(k)` seat row, `JY(k)` its window, `FURO(k, s)` the tiny hole, s = -1 left / +1 right)
| Piece | What it is |
|---|---|
| `ceu_d(sobe=)`, `nuvens_d`, `tapete_nuvens` | bright day sky (lifted, so windows show blue and clouds, not white haze), white clouds, carpet of clouds under the plane |
| `cabine_d(filas, sem, sem_dir, y0, y1, luzes, so_jan)` | whole cabin with holes in the walls: the sky and the clouds are really outside. `sem` / `sem_dir` = rows without seats (left / right) for the lens, `so_jan` = only window seats on the left, `luzes=.55` for long views. `painel_j` = one metre of wall, `fundo_d` = end wall with curtain and toilet door |
| `pele_fora(ks)` | close outside view of the left side with rivets and windows; people behind them = `AtorJ` in 2D |
| `aviao_day(..., f)` | the whole plane of aviao3d as one flying piece |
| `parede_gig()` + `vidraca_g(i, furo)` | giant plane wall cut open with the three window panes (0 outside, 1 middle with the hole, 2 cover); places `VX`, `VZ`, `VF` |
| `piano_c(tampa)`, `pneu`, `cockpit` | black grand piano with keys and strings, car tire, flight deck with breakers, sheepskin seats, side windows |
| `vidro_m` | see-through glass (mark objects with `['semz'] = 1`, or people behind it disappear) |
## biblioteca/dedo2d.py: `tur` tourist (orange flower shirt, neck pillow `travess`), `calvo` ginger beard, `comte` captain, modern passengers `pas0..3`, the old cast without hats `s_barba` `s_verm` ...; `passag(name, row, side, ...)` passenger with a finger on his window, `dedo_em(P)` big pointing hand whose tip lies on an exact world point (arm end = `lig(P)`), `pe_dedo` bare leg and foot with the big toe on a point, `furo_d` tiny hole with frost, `reflexo` light streaks, `AtorJ` + `borda_fora` people cut by a window seen from outside, `cara_v` faces on glass panes, `corrente_ar` stream of air with arrow heads along any path, `rachadura` crack, `ordem` far-to-near drawing with moving bases, `bule` coffee pot, `micro` cockpit microphone, `placa_t` lit sign. In projetos/dedo/cena2d.py: `lanche` burger, `baba` drool, `pipocas` popcorn in the air, `notas` music notes, `grude` finger marks, `ponta` finger tip on glass from outside.

## biblioteca/livro3d.py (airplane cabin at NIGHT with light that goes out row by row, reading lamps, big open book, dimmer, dark garden with a bright door, plane over a city at night) - `from livro3d import *` also gives aviao3d, carro3d, loch3d, pecas3d. Numbers in `livro_medidas.py` (`YH` hero row, `pag(u, v)` = point of the open book)
| Piece | What it is |
|---|---|
| `cabine_n(c, nivel, guia, sem_meio, sem_esq, y0, filas, fill)` | the cabin of aviao3d at night; `nivel(row, q)` = 0 dark .. 1 lights on for every row, `guia(q)` = glowing lines in the floor. Windows show blue night, green EXIT sign on the back wall |
| `luz_v(p, e, cor)`, `emis(nome, cor, f)`, `ambiente(f)` | lamp, glowing material and light from everywhere that follow a function of the frame (through `PC3.EXTRA`): use them for ANY light that flickers, blinks or dies |
| `feixe_l(P, f)` | reading lamp: glowing disc and a cone of light |
| `livro_g()` | big open book seen by its reader, pages from `tools/feitos/faz_livro.py` |
| `painel_l(p, f)`, `saida_p` | wall panel with a turning light dimmer, EXIT sign |
| `jardim_n(q0, q1, porta, olhos)` | house front with a bright doorway that falls shut, dark garden; `olhos(q)` = how much the eyes see of the night |
| `aviao_noite(f)`, `cidade_n()` | whole plane at night (dark windows), carpet of city lights |
## biblioteca/livro2d.py: LIGHT ON PEOPLE: `pinta_luz(Q, q, actors, f)` draws them far to near, each tinted by f(actor) = `tom(level, brilho=(r, g, b))` (0 = night blue, 1 = lights on); `olhos_escuro` white eyes shining in the dark, `halo` glow at a world point. Cast: `leit` reader (mustard cardigan, bow tie; `oculos_l` round glasses), `pirat` boy pirate (`tapa_o(sobe, lado, raio_x)` eye patch that flips up and can turn see-through), `vovo` grandma in a sweater whose bulbs blink (`casaco_ab(abre)` coat that opens; needs `plano.pisca(q, i)`), `mord` butler. Things: `espada_b(ang, luz_)` toy sword that lights up + `brilho_lam`, `livro_m(so='E'/'D')` mystery novel held in both or one hand (use as `meio=`), `fone_l` phone lamp, `bastao` glow stick (+ `brilho_mao`), `espiral` hypnotised eyes. Three-number arm targets: BOTH hands count outwards (a negative E crosses the arms).

## biblioteca/torre3d.py (Eiffel Tower and Paris) - `from torre3d import *` also gives hotel3d, aviao3d and all below. Numbers in `torre_medidas.py`
| Piece | What it is |
|---|---|
| `torre_v(p, s, z0, z1, fino, topo_=)` | the whole tower as fine iron lattice, 0 to 300 m, or only a part of it; `s=.0052` = model on a table; `topo_=(4., True)` = one lit window |
| `cidade_t(noite=)`, `ceu_t2('por'/'noite'/'dia')`, `alto(hora, giro, torre)` | Paris from above: blocks with courtyards, zinc roofs, river, park, street lamps, lit windows; `alto` = all of it far below the top gallery |
| `escada_f`, `beiral`, `corrimao` | open iron stairs outside the tower (feet: `degrau(y)`), edge of the gallery, hand rail |
| `espiral_t(a0, a1)`, `poco` | spiral stairs with lamps and the iron shaft round it; people on it with `helice(angle)`, lens with `_cam_h` in projetos/torre/plano.py |
| `topo_t(q0, q1, hora, abre=, aba=, elev=)` | top gallery: green iron cabin, little red door that opens, hatch, round window, elevator gate, view over Paris |
| `lab_t` | secret lab: coils, gauges, turning wind meters, test shapes on strings, blueprint, telescope |
| `sala_t`, `piano_c`, `sofa_t`, `cozinha_t` | room for the keyhole view: couch, grand piano, kitchen, empty corner |
| `pe_t(T, hora, vira)` | park under the tower with lamp posts and trees |
| `globo_t`, `sobe_t(s)` | small planet with radio rings (not used yet), walnut elevator car with the iron running past |
## biblioteca/torre2d.py: `garc` waiter, `velho_t` old engineer, `rica` rich lady, `mart1..4` + `chefe_m` men with hammers; `tem_sopa` tray with hot or frozen soup, `fenda` angry eyes in a hatch with a spoon arm, `fechadura` keyhole mask, `cama_pont` dashed outline of a missing thing, `licenca` paper that tears, `mala_d` suitcase of money, `jornal_q` newspaper, `luneta_m`, `vento2` gusts, `ondas2` radio rings, `raio_e` sparks. In projetos/torre/cena2d.py: `_sinal` phone with signal bars, golden light that runs down the tower (K2).
## biblioteca/rampa3d.py (cab-over truck you can see into, birthday cake that can be cut, mountain road, runaway truck ramp, stones cut open, camper) - `from rampa3d import *` also gives rua3d, elevador3d, carro3d, loch3d, pecas3d and from monte3d granito, pinheiros. Numbers in `rampa_medidas.py` (`alt(y)` = height of the mountain road, `hr(y)` = height of the stone road, `pose_v`, `pose_r` = pose of a truck on them, `MOT` driver, `BOLO` cake, `VOL` wheel)
| Piece | What it is |
|---|---|
| `caminhao_b(cor, pos=, brasa=, gira=, vira=, porta=, teto=, tras=, carreta=, bolo_pos=, idade=)` | 40-ton truck, 'verm' or 'azul', no glass in the windows: seats, dashboard, radio, steering wheel, cake on the passenger side. `pos(q)` = pose, `brasa(q)` = red-hot brakes, `porta=False` shows the driver whole, `teto=False, tras=False` = look over his shoulder at the road |
| `roda_g` | one big truck wheel (can glow) |
| `bolo_b(p, idade=, abre=)` | two-tier cake with strawberries and a number candle, `abre(q)` moves eight cut slices apart |
| `serra_t(giro, dirs=, ya=)` | whole mountain side: road down along +y, rock wall, guard rail, valley, pines. Let the truck really drive (40 to 150 m) and the lens ride with it (`segue=seg(pos)` + `dentro(pos, keys)` in projetos/rampa/plano.py) |
| `rampa_t(giro, sulco=, m=, vx=, dirs=)` | fork: highway goes on down, a bed of stones climbs and ends in the air. `sulco(q)` = how far the wheels have dug two deep ruts; `m=asfalto_m()` = hard bed; `placa_n` green town sign (words with `nowhere` in cena2d.py) |
| `pedrinha_m`, `leito`, `soltas`, `voam(...)` | material of small round stones, the bed alone, single loose stones, stones thrown by wheels (own speed and gravity, `ymax` keeps them out of a face) |
| `placa_l`, `trailer_c`, `asfalto_m`, `capim_m`, `fita` | yellow steep-road sign, holiday camper, asphalt, mountain grass, strip that follows a road |
Scene ideas in `projetos/rampa/mundo.py` + `plano.py`: ground cut open with 150 single stones that make room for a wheel (`empurra`, `corte_s`, L1) or pack together with mortar (N1), years that run by with two dark blinks and a beard that gets white (H1, `dia_H`), rake that falls over (`ancinho3`), police car that catches up (D1).
## biblioteca/rampa2d.py: `cami` trucker (cap, mustache, green checked shirt), old man `velho1_` `velho2_` `velho3` (brown, grey, white beard), `polic` police officer and `polic_f` with a party hat; `ancinho(Q, q, T, G, maos=)` rake between two world points with white hands on it, `velho_r` (in projetos/rampa/cena2d.py) = somebody who really rakes, `megaf('E' or 'D')` megaphone to either side, `bici` bicycle that sinks and tips, `cara_p` faces on round stones, `motorista` (cena2d.py) driver whose hands stay on the turning wheel. `E` is the hand on the +x side for somebody who faces +y.

## biblioteca/caneta3d.py (exam hall, school grounds with football field and street, taxi, hospital room, inside of a windpipe, giant pen cap) - `from caneta3d import *` also gives rua3d, elevador3d, carro3d, loch3d, pecas3d. Numbers in `caneta_medidas.py` (`mesa(i, j)` desk, `cad(i, j)` seat behind it, `tela(u, v)` point of the hospital screen)
| Piece | What it is |
|---|---|
| `salao_x(q0, q1, abre, filas, colunas, sem, aberta, frente_, fundo)` | the whole hall: 25 desks with papers, real windows with garden and sun on the left, bookshelves, lamps, back wall with clock, SILENCE and a double door that opens (`abre(q)` 0..1), front wall with blackboard. `sem` = desks left out, `aberta` = windows that stand open |
| `carteira`, `janelao`, `relogio_p`, `porta_dupla`, `luminaria`, `estante_l`, `mesa_prof`, `moldura_f` | its single pieces: school desk with chair, tall window, wall clock, door, lamp, book shelf, teacher's desk with globe, picture frame that faces +y |
| `fora(q0, q1, gol, tufo, longa)`, `escola`, `campo`, `rua_x` | school with clock tower, football field with goal, street; `longa=True` adds houses and a big HOSPITAL road sign for a driving shot |
| `taxi(pose, q0, q1, onde)` | yellow cab with roof sign and checker band; `onde(q)` = (place, turn), the wheels turn by themselves |
| `quarto_h(q0, q1, cama_, coberta_, monitor_)`, `cama_h`, `coberta_h`, `monitor_h`, `soro`, `vaso_f` | sunny hospital room: bed, thick blanket, screen on an arm (draw on it with `na_tela`), drip, flowers |
| `tampa_c`, `traqueia(q0, q1)` | giant blue pen cap with the hole and bite marks; clean cartoon windpipe that breathes |
## biblioteca/caneta2d.py: ELEVEN DOGS: `cao(Q, q, place, i, 'senta' / 'vem' / 'lado', U, ...)` (i = 0..10 from the table `CAES`; `ang` head tilt, `lingua` tongue, `lapis` pencil in the mouth, `papel='A+'`, `chap` graduation cap, `olho_='feliz'`, `pulo` 0..1 stretched jump, `alt` height), `cara_cao` only the head. Cast: `alun` pupil (`topete` cowlick), `pijh` the same in pajamas, `profa` teacher (`oculos_v`), `dout` doctor (`espelho_m`), `jog0..5` footballers, `juizf` referee. `AtorC(roxo=f)` = head that fills with purple, `bochecha(f)` puffed cheeks, `peito_rx` see-through chest with the pen cap, `ondas_b` / `ondas` sound waves at a mouth / a point, `rajada` blast of breath, `caneta_m` pen, `capelo` graduation cap, `passaro` bird, `bola` football, `canudo` straw, `na_tela` drawing on the hospital screen, `batida` heartbeat line, `aluno(name, i, j, ...)` somebody behind a desk, `escreve` keys of a writing hand, `ordena` far-to-near drawing of actors and functions together. In projetos/caneta/cena2d.py: `apito_m` referee's whistle, `mastiga` pen between the teeth, `papeis` flying papers, `visao` camera picture, `cartaz` picture with the lens flying into it. In som/cena.py: `fiu` whistle, `late` bark, `ofega` panting, `buzina` car horn.

## biblioteca/tampa3d.py (small-town main street with REAL holes in the paving, square and round manhole lids, bronze statue, chain, brick tunnel under the street, street cut open, kitchen) - `from tampa3d import *` also gives lixeira3d (garbage truck, shops), moeda3d, elevador3d, carro3d, loch3d, pecas3d. Numbers in `tampa_medidas.py` (`YC[i]` = places of the holes, `ZT` = floor of the tunnel, `R3e(euler)` = blender turn for the 2D side)
| Piece | What it is |
|---|---|
| `rua_t(hora, y0, y1, ys, redondas, bandeiras)` | the whole street along +y, `hora` = 'dia' 'tarde' 'noite' 'manha' (needs SOL, SOLT, SOLN, SOLM in plano.py): cobbles with an open shaft at every `ys`, pavements, shops with lit windows, lamps, flags, trees. Put lids on it yourself |
| `tampa_q`, `tampa_r` | square blue lid and round red lid with golden rim; move them with `solta(v, f, q0, q1)`, f(q) = (place, turn). The square one really fits through its hole on the diagonal, the round one never |
| `poco`, `pavimento`, `corte_rua(hora)` | one shaft with iron frame; any paving with square openings; the street cut open in front with earth layers and one shaft down to -4.55 m |
| `estatua(p, rot, corpo=, sapatos=)` | bronze statue of the mayor on a plinth; `corpo=False` = only his shoes are left |
| `corrente(P)`, `corda_c`, `cadeado3`, `lanterna3`, `bola_v` | chain along points, hanging line, golden padlock, lantern, beach ball |
| `tunel_t(ys)` | brick tunnel right under the street with a shaft of daylight under every hole (`feixe_v`) |
| `cozinha`, `panela`, `tampa_p` | yellow kitchen with a table, red pot, its lid |
Scene ideas in `projetos/tampa/mundo.py` + `plano.py`: a truck that hides the trick while it passes the lens (E1), lid that jumps, turns and falls with the man hanging in the air (I1), nights that run by (`dia_B`).
## biblioteca/tampa2d.py: `pref` the mayor (AtorP; square top hat `cubo`, square glasses `oculos_q`, golden sash; hides his hat with `semchapeu`), `Forte` strongman with huge legs and thin arms, `polic2`, `pizz` pizza boy; `mao_caixa` / `caixa_z` square pizza box that opens (`extra=dict(zE=-1, zD=-1)`), `algema` handcuffs, `xic` steaming cup, `lanterna_m` flashlight, `quepe_chao` cap on the ground, `cubo_cai` the hat alone in the air, `linha_gira` turning width arrow. In projetos/tampa/cena2d.py: `senta_ch` + `sentado` = somebody who sits on the ground, `linha_ab` arrow that grows between two world points, `noite` tint for people at night.

## biblioteca/cinzeiro3d.py (airplane bathroom from outside and inside, trash bin cut open, airfield, cabin that stands on the ground) - `from cinzeiro3d import *` also gives dedo3d, aviao3d, carro3d, loch3d, pecas3d and `emis`, `luz_v`. Numbers in `cinzeiro_medidas.py` (`CIN` ashtray on the door, `SIN` sign, `ABA` flap of the trash, `BIN` the bin)
| Piece | What it is |
|---|---|
| `porta_lav(q0, q1, cinz=, abre=, noite=)` | bathroom door in a teal cabin wall with lockers, jump seat, lit sign, ceiling: `cinz(q)` True = the ashtray hangs there, else you see the pale patch with four screw holes. The lens stands at y < 0; room for five people. World light with `ambiente_b` (projetos/cinzeiro/mundo.py) |
| `cinz3`, `sinal`, `marca` | steel ashtray with a flip lid, round no smoking sign, the empty place |
| `lavabo(q0, q1, corte, brasa, fundo)` + `luz_lav` | the whole little bathroom without its front wall: toilet, sink, mirror, cabinet. `corte=True` = the trash bin cut open and full of paper towels (`papelada`), `brasa(q)` = fire light in it |
| `jato(p, rot)`, `trem_pouso` | the big jet standing on its wheels |
| `terminal`, `patio_a`, `concreto` | airport terminal with tower, concrete apron with yellow lines |
| `cab_solo(c, hora='dia'/'tarde'/'noite', voa=)` | single-aisle cabin with the airport outside the windows (or clouds); no lamp panel over the couple, so a top hat fits |
Scene ideas in `projetos/cinzeiro/mundo.py` + `plano.py`: nine hours in three seconds (sun, sky and window light follow one function, O1), ashtray that flies in and slams on the door (`cinz_N`), plane that trails smoke and dips (`voo_M`).
## biblioteca/cinzeiro2d.py: PEOPLE WHO CRAWL: `engat(Q, q, P, U, name, steps, l, face, chap=, tras=)` anybody of the cast on hands and knees from the side (`veu_eng` = veil over the back). `AtorN` / `senta_n` = actor whose hat moves: `chap(q)` gives (dx, dy, turn, lift), so a hat can be lifted, tilted, worn too high; `por_cima` (projetos/cinzeiro/cena2d.py) draws the hat again over a thing on the head. Cast: `gnv` groom (black top hat `cart_n`), `noi2` bride (`veu2`, `flores`, white sleeves), `gordo` loud man, `fumo` smoker, `sin0` `sin1` ground man with paddles (`raquetes`, `fones_o`) without and with a long beard. Things: `cinz2` / `mao_cinz` steel ashtray with ash, `cig2` / `mao_cig` cigarette, `almofada_c` red cushion, `bloco_cinza` block of ash on the hair, `aviao_ic` plane without a wing for a thought cloud, `relogio_p` watch, `rastro_f` smoke behind a flying plane; `cinto` (cena2d.py) ashtray with its seat belt on.

## biblioteca/vaca3d.py (foggy moor, sunset road with a bus, farm yard with a red barn, inside of the barn, stomach cut open next to a heart) - `from vaca3d import *` also gives tampa3d, lixeira3d, moeda3d, rampa3d, elevador3d, carro3d, loch3d, pecas3d and `emis`, `luz_v`. Numbers in `vaca_medidas.py` (`colina` hills, `CB` / `CC` middle of stomach / heart, `CHAO_B` its floor, `YR` + `crista(x)` = the ridge)
| Piece | What it is |
|---|---|
| `charneca(seed, nev, livre, muro_)` | whole moor in the fog: grass, purple heather, rocks, pines, dry stone wall. `nev=(near, far)` = how thick, `livre` = circles kept free for people. Costs 4 s a test frame |
| `neblina_(FOG(near, far, colour))` | thick fog inside all materials (call it last) |
| `estrada(onibus_=True)`, `onibus`, `ponto_` | road at sunset; red country bus with lit windows; bus stop sign |
| `crista_t()` | dark ridge with a huge low sun: put people on `(x, YR, crista(x))` and the clip key `tons=CONTRA` (amb dark) for silhouettes |
| `fazenda('tarde' / 'noite')`, `celeiro`, `silo`, `fardo` | farm yard; red barn with white trims, open doors and light inside; silo; round straw bale |
| `estabulo(cocho_=, baias=)`, `cocho`, `feno(p, raio, alt)` | barn inside with sun through the planks, stalls (animals stand at y = 2), trough, real loose straw in one mesh |
| `bucho(q0, q1, bate=)`, `coracao_v` | front of a belly cut open: stomach with honeycomb wall and a beating heart in its own room (face on it with `cara_cor`, projetos/vaca/cena2d.py) |
| `prego`, `arame`, `ima3` | nail, rusty wire, red and blue cow magnet with N and S |
Scene ideas in `projetos/vaca/plano.py`: nails that fall, lie and jump to a magnet with one function (`prego_q`, `ima_R`), lens that walks into somebody (`lente_C`), chase with the lens between the two (`meio_G`).
## biblioteca/vaca2d.py: THE GINGER COW: `vaca(Q, q, P, modo='lado' / 'frente' / 'cara', lado=-1 / 1, ...)`: `f` = step phase (`fase(P)`), `gal` gallop, `cab=(dx, dy)` moves the head (up to .45: she takes things from people), `ang`, `mast` chewing, `boca_`, `ling` tongue, `item` thing in the mouth, `rx` round window into the belly (`janela_v`), `cor` = GIN, NATA, PRETA, LOIRA. `pelo(points)` = shaggy outline for any furry thing. Compass: `mao_bus(point)` in a hand and `bus_tela` in front of the lens, the red end really points at a world point (`giro` = swing). Cast: `mim(...)` hiker `cami_h` with bobble hat, backpack and sandwich (`sand`), `caca` treasure hunter with `detector(point)`, `esc0..esc8` scouts, `fazen` farmer with a ginger beard. Things: `sandu` sandwich, `ima` / `mao_ima` magnet, `mapa_p(mord)` paper map that gets eaten, `prego2`, `arame2`, `voa` (thing that flies from point to point), `cheiro` smell line, `bipe` alarm rings. In som/cena.py: `muu` moo, `sino_v` cow bell, `mastiga` chewing, `casco_` hoof, `rasga` paper.

## biblioteca/trem3d.py (steam engines, coach with open rear deck, tracks, railway on a mountain, station, playground at night, grasshoppers, slime, sand) - `from trem3d import *` also gives rampa3d, rua3d, elevador3d, carro3d, loch3d, pecas3d and from monte3d granito, pinheiros. Numbers in `trem_medidas.py` (train coordinates: x = front, y = left, z = 0 on the rails; `subida(x)` = height of the mountain line with a round top at `XT`, `pose_t(x)` / `pose_v(x)` = pose of a train on it, `no_t(pose, p)` = train point to world)
| Piece | What it is |
|---|---|
| `loco('velha' / 'nova', q0, q1, pos=, gira=, hump=, abre=, cortada=, lever=, farol=)` | whole steam engine with tender, moving rods, cab you can see into (fire door, gauges, little handle). 'velha' = green, black, red; 'nova' = polished red, cream, gold. `gira(q)` = metres the wheels have rolled, may differ from the way (slipping). `hump` = copper sand dome (True, or function (dz, turn) to lower it), `abre(q)` = lid angle, `cortada` = front half open (put sand inside yourself, see N1 in projetos/areia) |
| `roda_t`, `bielas`, `corcova` | spoked wheel, crank pins and rods of one side, the dome alone |
| `vagao_l(pos=, gira=, so_deck=)` | red coach with rear deck, railing, velvet armchair; `so_deck=True` = only the deck for a lens that looks over it. Coordinates run on behind 'nova', so give both the same pose |
| `via(x0, x1, fz)` | rails, sleepers, gravel along any height function |
| `montanha(xc, giro, 'dia' / 'tarde')` | railway on a mountain side: meadow, rock, pines, valley, flowers. 5 s a test frame |
| `estacao(giro, 'dia' / 'tarde', plat=, predio=)`, `fachada_t`, `PR_bandeiras` | station with platform, brick building with clock, green canopy, flags |
| `parquinho(q0, q1, furo=)` | playground at night beside the line: sandbox (`areia_f` = height of the sand), slide, swing, picket fence, lamp |
| `gafanhotos3(P, ang, size)` | hundreds of grasshoppers in one mesh |
| `gosma(x0, x1, y, fz)`, `gosma_m` | shiny green slime on a rail |
| `areia_m`, `jato_a`, `monte_a`, `balde3` | sand material (can fall), stream that starts and stops, heap that grows, red toy bucket |
Scene ideas in `projetos/areia/mundo.py` + `plano.py`: `pico` big snowy mountain with the line on its flank (a far train rides on `linha_p`), rain of insects (`_enxame`), rail that turns from insects to slime when the wheel has passed (`_trilho_I`, `mostra(object, f)`), wheel on ice (Q1), `dentro(x0, keys)` = lens keys in train coordinates on a slope.
## biblioteca/trem2d.py: `maqn` driver (striped cap, overalls, ginger mustache), `riv` rival (white racing jacket, red cap with goggles), `dono(...)` rich boss (yellow coat, top hat, monocle; `semchapeu=lambda q: True` bald), `guria` little girl in pajamas (use `tras=marias`). In hands: `mao_balde` red bucket with sand, `chapeu_areia` top hat full of sand, `bilhete` ticket, `demissao` pink slip FIRED, `pano` cloth, `chave_b` wrench. `areia_voa` grains thrown from A to B (keep `tam` at .02 or below, bigger looks like popcorn), `gafa` / `gafa_w` cartoon grasshopper, `respinga` fat drops of slime or water, `vapor_t` steam, `tenis` sneaker, `faiscas` sparks. REMEMBER: with `base=` the hand targets `liE` / `liD` are counted from the base: give world point MINUS base(q). In som/cena.py: `trem` chuffing engine, `patina` slipping wheels, `areia_s` sand, `asas` swarm, `splosh`.

## biblioteca/prisao3d.py (prison yard with a wall of real concrete blocks, concrete mixer, sugar and cement sacks, watchtower, cell, warden's office, cement grains from very near) - `from prisao3d import *` also gives tampa3d, lixeira3d, moeda3d, hotel3d pieces, `emis`, `luz_v`; import `_blocos` by name. Numbers in `prisao_medidas.py` (inside of the yard = y < 0, the wall runs along x, freedom = y > ESPM; `DX0`, `DX1`, `DZT` = the soft piece, `MAC` = place of the handle, `MIXB` = mouth of the mixer)
| Piece | What it is |
|---|---|
| `patio_p(hora, n, porta=, buraco=, corta=, arame=, predio=)` | the whole yard ('dia', 'tarde', 'noite'; needs SOL, SOLT, SOLN, SOLM): cracked ground, wall, meadow with a winding road behind it. `n` = courses of blocks or a function n(x) for a wall in progress; `porta=True` returns the door-shaped piece as its own object (turning point = outer bottom edge); `corta(x, i)` leaves blocks out |
| `muro_p`, `fiadas`, `_blocos`, `arame_f` | only the wall; list of blocks; one mesh from such a list (every block has its own tint); razor wire |
| `betoneira(q0, q1, vel)` | orange concrete mixer that turns round its own axis, wet cement inside, mouth towards the lens |
| `obra`, `saco_p(tipo='SUGAR' / 'CEMENT')`, `carriola('massa' / 'blocos')`, `palete`, `pa_t` | building site: sand, sacks with real letters, wheelbarrow, pallet of blocks, shovel |
| `torre_vig(noite=)`, `predio_p`, `fora_p` | watchtower with search light, brick cell block with barred windows, the free world outside |
| `cela(q0, q1, cama=, pote=, aberta=)` | cell with painted blocks, barred window with a beam of sun, cot that can walk away (`cama(q)` = pose), tally marks, toilet, table with a sugar jar (`pote(q)` = how full); `aberta=True` = no right wall |
| `escrit(bolo=, porta_mac=, abajur=)` | warden's office: door with a brass handle (`porta_mac(q)` False = gone), desk, window, empty portrait frame (picture on it in 2D: `CARTAZ` in projetos/acucar/cena2d.py) |
| `bolo_f`, `macaneta`, `pote_v`, `acucar_m` | pink cake on a stand with a piece missing; door handle (returns root and turning part); glass jar; white sugar |
| `dentro_c`, `grao`, `cubos` | blue water, lumpy grain of cement, shell of sugar crystals round a grain (see `_graos` in projetos/acucar/mundo.py: grains lock together with stone needles, or stay loose) |
Scene ideas in `projetos/acucar/mundo.py` + `plano.py`: a gap that closes course by course (C2, `FECHA`), piece of wall that tips outwards and slams on the grass (N1, `queda_N`), look from outside through the hole (P1), last picture = first picture with other people in the same clothes (R1 = A1).
## biblioteca/prisao2d.py: `preso` prisoner 347 (striped suit; `nu=True` or a function = barefoot, `roxo` = purple head that holds its breath), `diret` warden with a big black mustache, `dirpre` the same man in stripes, `novo` thin blond warden, inmates `pr1..pr4`, police `polz` `guardaz` (all through `Pessoa`, which knows its face). `creme` cream on the mustache, `mao_saco(deita=True)` sugar sack in both hands with a word that can be read while it pours + `acucar_voa` white grains, `colher` spoon, `pote2` / `mao_pote` jar, `cobertor` folded blanket, `mao_botas` shoes, `macan` / `mao_mac` door handle, `mao_marr(angle, quebrada=)` sledge hammer that can break + `cabeca_m` its flying head + `bate_m(Q, q, actor, frame)` star and sparks exactly at the hammer head, `recibo` receipt, `pudim` pudding with a spoon, `canudo` straw, `gota_a` drop. In projetos/acucar/cena2d.py: `riso` belly laugh keys, `_golpes` + `_angm` hammer blows, `_suor` sweat. In som/cena.py: `betoneira` mixer, `chupa` straw, `splosh` wet mortar, `rangido` creak.

## biblioteca/varas3d.py (space station of the 70s outside and inside, umbrella whose ribs are fishing rods, space with a cartoon Earth, capsule, mission control, workshop with a sewing machine, robot, thermometer) - `from varas3d import *` also gives prisao3d and everything below; import `_liso, _mm, _tec` by name. Numbers in `varas_medidas.py` (`RE` radius of the station, its axis = x, sunny side = +z; `HAT` the little hatch; `costela(ab, i)` = path of rod i for 3D and 2D)
| Piece | What it is |
|---|---|
| `espaco_v(sol_=)` | dark blue space, 520 stars, big cartoon Earth with moving-looking clouds under everything (own light only, so nothing throws a shadow on it). Use `chao=None` in the clip and a roll of 8 to 20 degrees |
| `estacao_v(quente)` | white station without its sun shield: bare golden skin that turns red-hot with `quente(q)`, torn edges, little red hatch, telescope with four blue sails, big wing |
| `guarda_v(pai, abre, mastro, q0, q1, z0)` | umbrella that comes out of the hatch: `mastro(q)` metres of mast, `abre(q)` 0 folded .. 1 open (may overshoot, it swings like a spring); cloth, four bending rods, reels and bobbers are rebuilt in every frame |
| `viva(name, faces, mat, fn)` | ANY mesh whose points are fn(q); `segue_p(obj, fn)` = object that sits on a moving path |
| `capsula_v`, `caixa_f` | silver capsule (flame and window in 2D: H2 of projetos/varas), long thin box with straps |
| `controle_v(q0, q1, pictures, qd, nivel, alarme=)` | mission control: big glowing screen with real pictures (render them with `TELAS=1 tools/prova.sh projetos/varas T1 240 60 12`, see plano.py), consoles with lamps, empty rod rack with a stuffed fish, red alarm light; `console_v`, `suporte_v` alone |
| `termo_v(p, s, nivel)` | wall thermometer, `nivel(q)` 0..1 |
| `oficina_v(mesa=, varas_=)` | workshop at night: pegboard with tools, moon in the window, table, hanging lamp |
| `maq_cost`, `pano_v(f)` | black sewing machine that runs; river of orange cloth that grows with f(q) |
| `robo_v(p, braco)`, `parede_mock` | huge yellow robot that pushes its fist forward; piece of station wall with a tiny hatch |
| `dentro_v(quente, nivel, furo, sacos_)` | inside the station: lockers, rails, hatch in the ceiling with a beam of sun; `quente(q)` 1 = red-hot light .. 0 = cool blue; sleeping bags on the wall |
| `vara3`, `carretel`, `boia3` | fishing rod, reel, bobber |
## biblioteca/varas2d.py: `inv` quiet engineer (round glasses, messy red hair, measuring tape), `che` boss with a fishing hat and a big grey mustache, astronauts `as1..as3`, mission control `en1..en3`; `feixe_varas` rods on a shoulder or behind a back, `sol_w` cartoon sun ('ri', 'susto', chef's hat and fork that arrive with a number 0..1), `raio_sol` straight sun ray between two screen points, `coxa_f` roast chicken leg for anything that is cooked, `vestido_l` cloth held up as a dress, `trouxa_l` bunch of cloth, `choco` + `bolha_ch` chocolate bar that melts into floating balls, `leque` fan, `cracha` JOB badge, `lupa_m` magnifier with a huge eye, `dorme_f` sleeping head with a pacifier (`acorda=` awake and sweating before), `choro` fountains of tears, `umbrela` open umbrella (+ `_umb` in projetos/varas/cena2d.py = it is used as a fishing rod), `demitido` FIRED slip, `janela_cap` round window with squeezed faces. `_branca(name)` keeps light sleeves white. REMEMBER: arm targets with THREE numbers count outwards for both hands (left hand too), with two numbers they are screen coordinates; something far outside the body needs a wider `box=` in the actor or it is cut off.

## biblioteca/macieira3d.py (apple orchard in autumn and in snow, brown farmhouse, bedroom at night, neighbor's orchard with barn and fence, sky from day to night) - `from macieira3d import *` also gives varas3d, prisao3d and everything below, plus celeiro, janela_c, clona, pinheiros. Numbers in `macieira_medidas.py` (`FT` her favorite tree, `HT` the tree he paints, `HC` house front, `FILA` / `VIZ` / `NOS` rows of trees, `raio_t(z)` radius of a trunk)
| Piece | What it is |
|---|---|
| `macieira(p, seed, s, pint=, neve=, folhas=, racha=, quente=, gelo=)` | apple tree made of two halves that fit like a broken cookie: `racha` = opening in radians (number or function) splits it with raw wood inside; `pint` = height of white paint (number or function, it grows with the brush); `folhas` autumn leaves and apples, `neve` snow on everything that looks up; `quente(q)` glowing bark, `gelo(q)` frost. Scale 2.1 = close-up with a face on it |
| `pomar(places, seeds, ...)` | many trees cheaply: three real ones, the rest share their meshes |
| `toco`, `ramos`, `casca_m`, `lenho_m`, `neve_m`, `esferas` | sawn stump, many branches in one mesh, bark / split wood / snow materials, many balls in one mesh |
| `jardim_m('outono' / 'inverno' / 'noite')`, `casa_m(neve, acesa, porta_aberta)` | the whole place; farmhouse of single brown boards with porch, icicles, lit window |
| `ceu_misto(f)`, `sol_v` | sky picture and light that go from day (1) to night (0) with a function: days that run by, a sudden night |
| `quarto_m(q0, q1, treme, flash)`, `cama_m`, `colcha` | lilac bedroom whose pictures and window shake with treme(q); iron bed, patchwork quilt (`lados=False` = only the top) |
| `fazenda_v(hora, racha=)` | neighbor's dark trees on the left, fence, white trees on the right, red barn with snow |
| `lata_t`, `mala_m`, `banco_m`, `laco3` | paint can with a house on the label, suitcase, bench (not used yet), red bow round a trunk |
The lens must never start a scene inside a tree: leave out the near ones (`heroi=None`).
## biblioteca/macieira2d.py: `genro` painter (folded newspaper hat, white overalls; `genro_n` in pajamas with a nightcap), `sogra` mother-in-law (lilac bun with knitting needles, purple dress; `sogra_n` curlers and nightgown, `sogra_p` soup pot on her head that follows `plano.pote_dy(q)`, `sogra_b` painted white up to `plano.tinta_S(q)`), neighbor `viz_n` (red long johns) and `viz_d` (green coat, fur hat). In hands: `mao_broxa` wall brush, `mao_lata` paint can, `mao_frig` frying pan, `graveto` twig; `cachecol` scarf. Effects: `farpas` splinters, `neve_cai` lumps of snow, `cara_t` face on a trunk (with `oculos_sol` sunglasses, `abre` / `gira` = the face splits in two), `pernas_s` legs in slippers up in the air, `traseiro` somebody who bends over and rips his pants. In projetos/macieira/cena2d.py: `vapor_boca` breath in the cold, `_frente` actor who stays in front of leaves. In som/cena.py: `bang_` frost crack (near or far; its middle frequencies stay free for the narrator), `rasgo` ripping cloth, `dentes` chattering teeth, `pincelada` brush, `neve_p` step in snow.
Voice `sogra` (Matilda) is in tools/voz.py.
