# Receitas (todas em `motor/`)

Para ver os efeitos sem tema: `node render.mjs --url filme=efeitos --de 0 --ate 5.2 --fps 30 --n 8 --escala .4 --saida saida/efeitos.mp4`.

## Materiais

| material | como | onde |
|---|---|---|
| Metal escovado | normal riscada por ruído fino + tremor por foto no sentido do risco (estica o reflexo) | `escovado()` em `cenas/pecas.js` |
| Metal colorido | metal com cor escura + verniz fino: o branco vem do verniz, a cor vem do metal | casca em `criaPistao()`, `cenas/efeitos.js` |
| Vidro | cor preta, transparência que cresce na borda | `pecas().vidro`, `vidroClaro()` |
| **Alumínio** (leia a seção abaixo) | dobra, laminado, almofada e repuxo + ambiente próprio | `ALUM` em `materiais.js`, `ambienteAluminio()` |
| Grãos | milhares de pedras de quina com cor por peça + miolo escuro atrás | `graos()`, `pedra()` |
| Tinta, líquido grosso | cor funda, verniz forte, relevo de duas escalas | `mTinta()` em `cenas/caneta.js` |
| Papel | creme com fibras curvas de verdade por cima e pauta por fórmula | `papelMat()`, `criaFibras()` |
| Bolha âmbar | miolo de ruído refratado, borda escura, arco claro embaixo, janela refletida | `fazBolhas()` |
| Pedra de bancada | ruído dobrado com veios e reflexo borrado | `mesaMat()` |

## Alumínio que parece alumínio

1. **Ambiente só dele** (`ambienteAluminio`): muitas caixas de luz pequenas, brancas, creme e azuis, **com preto entre elas**. Alumínio é o que ele reflete; com uma luz só, vira plástico cinza.
2. **Amassado = `amasso()`**, feito de `dobra()`: cada faceta é uma **barriga curva**, com vinco vivo entre elas, zonas mais e menos amassadas e ruga fina por cima. Onda triangular reta deixa cada faceta com um tom só e parece mosaico de vidro. **Nunca voronoi**: ele racha, não dobra. Escureça os vales.
3. **`laminado()`**: linhas finas do rolo, num sentido só. Esticou, elas aparecem mais.
4. **`almofada()`**: gofrado. O relevo varia dentro de cada quadradinho; se cada um tiver uma inclinação só, o brilho liga e desliga.
5. **`repuxo()`**: rugas de tensão que saem de onde algo empurra. Pouco: passou do ponto, vira capim.
6. **Borda que levanta** no rasgo, fina e com luz só na beirada. Alta demais, vira papel queimado.
7. Grão fino quase zero. Grão forte vira areia.

## Efeitos

| efeito | como | onde |
|---|---|---|
| **Raio-X** | duas versões da peça; uma linha `uX` desce: acima vira vidro, abaixo é metal, com anel de luz | `criaPistao()` |
| **Esmagar** | a camada de cima desce **em bloco**, a de baixo é que comprime; cada grão achata e alarga; a cor muda junto. **Tempo:** puxa um pouco para cima, bate em 2 quadros, **trava nítido**, aperta de novo ~0,3 s depois e segue devagar. Tremor curto: longo, ele borra a pancada | `criaPistao()`, `mG` |
| **Pano que assenta no molde** | altura = o maior entre o molde e um nível que afunda, com encontro macio | `pano()` em `criaFolha()` |
| **Esticar e rasgar** | dois puxões, ~0,4 s de nada, furo por fórmula (estrela) + borda que levanta + luz na borda + lascas | `furo()` em `criaFolha()` |
| **Tranco** | `tranco: [[segundo, força]]`: a lente treme e morre em 0,3 s. Força 0,5 a 2,5 | `nucleo.js` |
| **Raios de sol no ar** | lâminas compridas na direção do sol, sempre viradas para a lente | `raios()` |
| **Bola que rola na tinta** | a textura da bola gira; o filme de tinta **não**: fica parado no espaço, do canal até o papel | `bolaMat()` em `caneta.js` |
| **Fio grudento** | cilindro fino no meio que afina conforme abre; cada um arrebenta na sua hora e encolhe para os dois lados | `criaFios()` |
| **Carimbo visto por baixo** | a câmera passa para baixo do chão, o papel vira folha translúcida com brilho no ponto de contato | `criaGiro()` |
| **Líquido subindo na fibra** | uma frente anda pela cena; atrás dela tudo molha, na frente há uma borda acesa; depois seca e apaga o brilho | `criaFibras()` |
| **Sucção de ar** | 1.500 riscos esticados na direção do próprio movimento, em espiral até o furo | `criaFuro()` |
| **Travar** | movimento interno para, um tranco, a cor cai pela metade | `criaFuro()`, `look` no fim |
| **Linha que vira estrada** | o traço ampliado com faixa tracejada, objetos de referência dos lados e contador grande | `criaEstrada()` |
| **Logo que nasce no metal** | logo vira mapa de altura; cada peça sobe na sua hora, com dobras compridas saindo dela; depois a folha amassa, a cor aparece e lascas voam | `cenas/assinatura.js` |
| **Ambiente** | folhas balançando na janela, poeira | `janela().userData.vento`, `poeira()` |

## Passagens sem corte

| passagem | como |
|---|---|
| Ponto preto | aproxima de uma mancha escura; a cena seguinte começa escura |
| Textura | recua tão rápido que tudo vira borrão da mesma cor |
| Fenda | entra pela abertura iluminada |
| Bolhas | nascem na cena velha e cobrem a tela; a nova já começa coberta |
| Mergulho na cor | a câmera entra no líquido até a tela ser uma cor só; a cena seguinte começa nessa cor |
| Voo pelo meio | caminho livre reservado entre os obstáculos: cada peça é empurrada para fora do trajeto antes de ser criada |
| Jato | cortina de riscos cai na frente da lente e a câmera desce por ela |
| Volta ao começo | a última cena é a primeira, com o relógio adiantado: o vídeo repete sem corte |
| Apagar | a luz cai, o objeto fica, o cenário troca |
