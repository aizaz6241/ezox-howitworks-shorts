# O motor

## A ideia central

Cada quadro final é a **média de 16 a 32 fotos** da cena. De uma para outra mudam um pouco: o ponto da lente, o pixel, o instante e a direção da luz. Só com isso aparecem, sem filtro: foco raso, borrão de movimento de tudo, sombra suave, luz de céu com cantos escuros, reflexo borrado e bordas lisas. É por isso que não "parece Three.js".

Custo medido num Apple M5 Pro: 0,03 a 0,15 s por quadro na prévia (escala 0,4, 8 a 12 fotos).

| arquivo | o que faz |
|---|---|
| `marca.js` | lê `marca/marca.json` e o logo |
| `cenas.js` | ordem das cenas e fusões |
| `nucleo.js` | acumulação, câmera de lente fina, espelho da bancada, brilho, curva de filme, ambiente por caixas de luz |
| `materiais.js` | `mat()` = material físico + fórmula (cor, relevo, corte, brilho próprio); `torno()`; `pedra()`; `sorteio()` com semente |
| `trilha.js` | `trilha()` = gráfico de chaves com curvas prontas; `orbita()` = câmera em volta de um alvo |
| `legenda.js` | legenda palavra a palavra, caixa de destaque, rótulo preso a um ponto do 3D |
| `cenas/pecas.js` | ambientes, metais, vidro, bancada, janela, raios, poeira, grãos, blocos, bolhas |
| `cenas/efeitos.js` | raio-X, esmagar, esticar e rasgar, sem tema |
| `cenas/assinatura.js` | final com o logo |
| `render.mjs` | quadros soltos ou trecho de vídeo |
| `inteiro.mjs` | filme em partes paralelas + som |
| `legendar.mjs` | põe a legenda sobre um vídeo já renderizado sem texto |

`--url` passa opções ao filme: `legenda=0`, `filme=efeitos`, `filme=assinatura`, `leg=outro` (usa `outro.json`).

## Uma cena

```js
export function criaCena(M) {
  const env = M.ambiente([[az, el, meiaLargura, meiaAltura, [r,g,b], borda], ...], (az, el) => [r,g,b]);
  const C = novaCena(env);
  C.add(malha(torno([[raio, y], ...]), mat({ color, metalness, roughness }, { altura: '...', cor: '...' })));
  return { quadro(t) {          // t em segundos do FILME, não da cena
    // posição de tudo como função de t: nunca acumule estado de um quadro para o outro
    return { cena: C, camera: { p, a, fov, foco, ab }, sol: { dir, cor, forca, disco, raio }, ceu: { cor, forca, raio }, amb: .3, look: { exp, brilho, vin } };
  } };
}
```

- `ab` é o raio da lente na unidade da cena. Objeto de 3 cm visto a 17 cm: 0,25 a 0,30. Macro: 0,02 a 0,05. Acima disso aparecem riscos no fundo; aumente `--n` ou diminua `ab`.
- `disco` é o tamanho do sol: 0,013 dá sombra de janela com borda macia.
- `espelho: { y, objeto, uniforms, rug }` liga o reflexo da bancada (`mesaMat({ esp: 1 })`).
- `rotulos: [{ txt, p, dx, dy, de, ate }]` prende texto a um ponto do 3D; com `fixo: [x, y]` e `tam`, prende à tela (contador, número grande).
- `tranco: [[segundo, força]]` faz a lente tremer na pancada.
- `FUSOES` em `cenas.js`: no intervalo, parte das fotos vem da cena seguinte. Fusão sem custo.
- `look.sombra` (0,30 de fábrica) escurece atrás da legenda. Em fundo claro ou laranja, use 0,50.
- `janela()` só faz sombra; ela não aparece na imagem.
- `ferramentas/folha.py` junta quadros soltos numa folha para conferir muitos de uma vez.

## Contraste

Em `look`: `contraste` (0,16 a 0,42), `sat`, `frio` (cor somada nas sombras) e `quente` (cor somada nas luzes).

- **Luz:** o preto da cena perto de 5, o branco acima de 180 (escala 0 a 255). `ferramentas/contraste.py` mede trecho por trecho.
- **Cor:** escolha um par de opostos por vídeo e dê um a cada papel. Na caneta: tinta azul (o que se move) × corpo laranja (o que segura) × fundo verde-escuro.
- **Matéria:** o que se transforma muda de claridade, não só de tom. Seco claro × molhado quase preto.
- **Informação:** número importante aparece preso ao objeto e fora dos 15 % de baixo da tela.

## A régua e o exemplo

O exemplo da caneta passa em tudo na régua, menos em "% do tempo viajando" (53 %, contra 18 a 45 %). É de propósito: ele foi feito para mudar a todo momento. Se o seu vídeo cansar, é aí que você segura.

## Armadilhas encontradas

| sintoma | causa | conserto |
|---|---|---|
| Vidro ou bolha branca e opaca | cor clara recebe luz do sol | cor quase preta; só o reflexo aparece |
| Peça do torno invisível ou pelo avesso | lado de fora virado para dentro | `torno(..., { dentro: true })` |
| Reflexo no lugar errado do metal | caixa de luz no azimute errado | num cilindro, a faixa aparece na metade do azimute da caixa |
| Mancha leitosa na tela | algo colado na lente | tire objetos a menos de 1 unidade da câmera |
| Tudo com névoa | brilho alto | `look.brilho` entre 0,02 e 0,03 |
| Pontinhos em forma de floco | poeira clara e desfocada | escureça a poeira |
| Metal estourado ao girar | encara a caixa forte | baixe `env` só naquele trecho |
| Líquido parece plástico | fora de foco e liso | foco nele, relevo de duas escalas, miolo escuro e dois brilhos pequenos |
| Cena de dentro vira sopa marrom | névoa demais e tudo da mesma cor | névoa abaixo de 0,06, um plano claro no fundo e formas escuras em volta fazendo moldura |
| Chão desenhado por fórmula não bate com os objetos | o chão foi movido com `position`, e a fórmula lê a posição do objeto | mova a geometria com `translate`, deixe `position` em zero |
| Céu some no meio do caminho | a câmera andou além da esfera do céu | leve o céu e as luzes junto com a câmera |
| Partícula vira polígono branco na tela | passou colada na lente | suma com as que estão a menos de 1,5 da câmera |
| Tela vazia esperando o objeto | a cena entra antes da ação | o objeto já aparece no primeiro quadro, em movimento |
| Grão atravessa o vidro | raio perto demais da parede | folga maior que o tamanho do grão |
