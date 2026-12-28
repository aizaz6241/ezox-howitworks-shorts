# LIBRARY_DOODLIX.md : pieces built for Doodlix (files biblioteca/dx_*). Everything in LIBRARY.md may be used too.

## biblioteca/dx_chai3d.py (trains and a little night station) - `from dx_chai3d import *` also gives livro3d, aviao3d, carro3d, loch3d, pecas3d. Numbers in `dx_chai_medidas.py` (track along y, middle x = 0, rails z = 0, platform top `ZP`, `cauda(n)` = rear wall of the last of n coaches behind the nose)
| Piece | What it is |
|---|---|
| `trem(pos, q0, q1, n, fim, cor, cl, nome, roda, loco_, desde)` | whole train that drives along +y: `fim` = 'x' (big yellow X + blinking red lamp), 'solto' (torn off: open bellows, hanging hook, waving curtain), 'meio'; colours 'azul' 'verm' 'verde', locomotive 'lar' 'verd' 'verm'; `nome` = solid letters on the nose |
| `vagao_p`, `loco`, `engate`, `truque` | single coach with barred lit windows and people inside, locomotive with cab window, coupling, bogie |
| `estacao(...)` | platform with yellow line, tin canopy with wooden teeth, pillars, enamel lamps, building with arches, benches, luggage, tea stall, far-side town; `cidade=False` when the lens does not see the other side |
| `tenda_cha`, `chaleira`, `copo_v`, `banco_e`, `mala3`, `planta_v`, `relogio_e`, `nome_e(p, txt)`, `lampada_e`, `coluna_f`, `predio_e_` | its single pieces |
| `via`, `campo`, `vila`, `casa_n`, `cerca_f`, `morros`, `linha_t` | track with ballast, fields, flat-roofed town houses with water tanks, fence, hills, telegraph line |
| `semaforo(p, braco, luzv)`, `alavancas(p, puxa)` | semaphore signal whose arm and light change; lever frame with one moving lever (grip = `ponta_alav`) |
| `leito_v(q0, q1, luzf)` | sleeping coach cut open: 2 x 3 berths, window with bars and lantern light behind it, turning fan, slippers |
| `noite(c, fog=)`, `nevoeiro((colour, near, far, most), vivo)` | moon night; thick fog in all materials, `vivo(q)` lets it roll in or open; `emis` lamps shine through |
## biblioteca/dx_chai2d.py: `chacha` signal man (orange knitted vest, khaki cap, big moustache; `cachecol()` muffler that flies, use as meio=), `chaiw` tea man (`gamcha` towel), `smast` station master, `motor` train driver, passengers `pk1..3` (kurta), `mu1` `mu2` (headscarf), `mu3`, `rap` `rap2`, `mino`; `tem_copo` tea glass with steam (`frio_` = cold), `copo_c`, `chaleira_d` kettle (s.bico = spout), `lanterna` railway hand lamp, `no_mundo` drawing at a world point, `neblina_g` fog over people, `fiapos` wisps, `farol_g` headlamp in fog. In projetos/dx_chai/cena2d.py: `copo_ar` thrown glass, `caco` glass that breaks, `AtorS` somebody who leans out of a window, dashed missing X (H1), `dama` lady in a train window.

## biblioteca/dx_cylinder3d.py (gas cylinder, home kitchen, cinema, hotel doors, alley at night, test workshop) - `from dx_cylinder3d import *` also gives hotel3d and all below; `_liso`, `almof`, `clona` come from aviao3d. Numbers in `dx_cylinder_medidas.py`
| Piece | What it is |
|---|---|
| `cilindro(p, rot, cod)` | red gas cylinder, .82 m, with a white code plate towards -y ("C-25" = any text), brass valve, foot ring with holes |
| `rasoi(q0, q1, fogo, foto)` | home kitchen: teal and white tiles, black counter with an empty bay, stove whose flame follows `fogo(q)`, tawa with roti, steel rack, clay pot, barred window, ceiling fan (`ventilador`), door to a sunny yard; `foto=True` = golden picture frame on the wall (picture drawn in 2D) |
| `fogao`, `tawa`, `cooker`, `rack_t`, `mangueira` | its single pieces |
| `cinema(q0, q1, tela, filas)` | full hall seen from the screen, stepped rows of red seats, number plates in row one, light that flickers with `tela(q)`; `assento_c` one seat |
| `quartos_h(q0, q1, abre)` | hotel wall with three numbered doors, the middle one opens |
| `gali(q0, q1, abre, luzc, tras)` | old narrow alley at night, both directions (`tras=True` for a lens that looks back), house at the end with number plate, lamp `luzc(q)`, bell and a double door `abre(q)`; `janela_g`, `sacada`, `porta_g`, `bicicleta` |
| `galpao(q0, q1, cheio, tralha)` | brick workshop with shelves full of cylinders, tin roof, drums, tool board (`tambor`, `ferramentas`, `baldes`, `tijolo_p`) |
| `bancada4(codes)`, `tanque_c(desce)`, `mostrador(p, f)`, `calendario()` | bench with four cylinders, glass water tank with two cylinders, big round gauge, board of a wall calendar |
## biblioteca/dx_cylinder2d.py: cast `hir` (quiff, yellow checked shirt), `biwi` (pink kurta, bun with flower, `roti_m`, `belan` rolling pin), `baba` / `baba_j` (white / dark beard, wool cap, use with `oculos_l`), `pehel` wrestler with a bath cap, `gaswala` delivery man; `AtorH(so=lambda q: '')` + `abraco(code)` = somebody who hugs the cylinder with both arms (`abraco_t` from behind, `na_cabeca` on the head), `cil2` the cylinder alone, `lupa_t` magnifying glass that shows a text, `bau_t` treasure chest and `folha_t` calendar leaf for `balao`, `olho_roxo` black eye, `espuma2` soap foam, `capacete_v` cooking pot as a helmet, `bengala` pointing stick, `martelinho`, `gorro` cap maker. In projetos/dx_cylinder/cena2d.py: `pagina` calendar page (tear-off pages in N1), `_balde` popcorn bucket, `_pip` popcorn, `cartaz` photo with the first frame of the film (exact loop).
