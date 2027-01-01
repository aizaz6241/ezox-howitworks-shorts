---
name: destrincha-3d
description: Cria vídeos verticais (9:16, 30 a 40 s) que abrem um objeto comum e mostram por dentro como ele funciona, em 3D feito só com código (Three.js, sem Blender e sem IA de vídeo), com a marca de quem usa. Traz o motor de render, efeitos prontos (raio-X, esmagar, rasgar metal, líquido grosso, mergulho entre escalas), molde de roteiro, narração natural, legenda palavra a palavra, final em que o logo empurra o metal e uma régua que mede se o vídeo tem movimento suficiente. Use sempre que o pedido for "como funciona", "explica por dentro", "raio-X de um produto", "vídeo 3D em código", "anima esse objeto por dentro", "vídeo explicativo vertical da minha marca", ou para estudar um vídeo desses quadro a quadro. Não use para história com personagem, documentário, pessoa falando para a câmera nem mapa.
---

# Destrincha 3D

O produto é um vídeo de 30 a 40 s em que **um objeto comum é aberto e cada palavra vira uma ação física**. Tudo é geometria e fórmula: nada de vídeo gerado, nada de imagem baixada.

## Leia nesta ordem

1. `references/marca.md`: como vestir o vídeo com a marca da pessoa. **É o primeiro passo de todo projeto.**
2. `references/o-que-prende.md`: as 13 causas do interesse. É o critério de toda decisão.
3. `references/roteiro-molde.md`: o molde de tempo e a **tabela de batidas**.
4. `references/motor.md`: como o motor funciona e como montar uma cena.
5. `references/receitas.md`: receita de cada material, efeito e passagem, com o arquivo onde está o código.
6. `references/voz-e-som.md`: voz, legenda no tempo da palavra, efeitos e mistura.
7. `references/estudar-referencia.md`: só quando a pessoa trouxer um vídeo para estudar.

`motor/` já vem com um filme inteiro de exemplo (uma caneta por dentro, 8 cenas mais o final, um visual novo a cada segundo). **Copie e adapte a cena mais parecida; não comece do zero.** A ordem do filme fica em `motor/cenas.js`, o único arquivo do motor que muda quando entra uma cena.

## Processo

Os caminhos abaixo partem da pasta do projeto criada no passo 2. `SKILL` é a pasta deste arquivo.

1. **Marca.** Pergunte o que faltar: nome, arquivo do logo (SVG com fundo transparente), uma ou duas cores, fonte, palavra da chamada, voz. Não invente logo nem cor.
2. **Projeto.** `node SKILL/scripts/novo.mjs <pasta>` copia o motor, instala o que falta e testa a placa de vídeo. Preencha `motor/marca/marca.json` e troque `motor/marca/logo.svg`. Confira com `node render.mjs --url filme=assinatura --quadros 1.5,2.6 --n 16 --escala .4`.
3. **Tema e verdade.** Escolha o objeto, confira o mecanismo em fonte confiável e anote as fontes. Mostre o roteiro e a tabela de batidas e **espere o sim**.
4. **Tempo das palavras.** Ele manda em tudo. `python3 voz/provisoria.py frases.txt motor/legenda.json` dá um tempo estimado, de graça, para começar as cenas. Voz paga só com o sim da pessoa.
5. **Uma cena por vez.** Geometria, luz, material, ação, consequência, ambiente, nessa ordem. Teste com `node render.mjs --quadros 1.2,3.4 --n 20 --escala .4`.
6. **Olhe em tamanho real** pelo menos um quadro por cena: a miniatura esconde defeito.
7. **Prévia inteira:** `node inteiro.mjs --dur <segundos> --saida saida/previa.mp4 --escala .4 --n 8 --fps 30 --som ../mix.wav`. Depois a régua: `python3 SKILL/scripts/medir_video.py saida/previa.mp4`. "Vida própria" abaixo de 20 é o erro mais comum.
8. **Mostre a prévia e espere o sim** antes do render final (`--escala 1 --n 28 --fps 60`).

Quem monta não ouve o som: diga à pessoa que você só mediu e transcreveu, e peça que ela escute.

## Regras que não se negociam

- **Todo verbo do roteiro tem ação visível**, a no máximo 0,1 s da palavra.
- **A câmera viaja entre frases e para na palavra.** Nunca para de verdade: o motor já a faz respirar.
- **Três camadas de movimento** em cada cena: ação, consequência, ambiente. Se só há uma, a cena não está pronta.
- **Nenhum corte seco.** Troque de mundo dentro da matéria ou com `FUSOES`.
- **Um herói, uma cor.** Nada mais no vídeo usa a cor dele.
- **Muda a todo momento.** Um ângulo, escala ou lugar novo a cada 0,9 a 1,5 s, cravado numa palavra.
- **Nada liso.** Todo material tem risco, grão, gota ou variação.
- **Contraste sempre:** claro contra escuro, quente contra frio, uma cor para o que age e a oposta para o resto. Meça com `ferramentas/contraste.py`.
- **Metal fino tem receita própria** (alumínio em `receitas.md`). Não improvise.
- **Movimento com as curvas de `trilha.js`**, nunca linear entre duas paradas.
- **Logo só do arquivo oficial da pessoa.** Nunca redesenhe.
- **Referência é para estudo.** O que vai ao ar tem tema, roteiro, voz e marca próprios.
- **Voz só com permissão** de quem é o dono dela.
- **Chave de API nunca vai para arquivo do projeto.** Só na variável de ambiente.

## O que este método ainda não cobre

Personagem e rosto, tecido, fumaça volumétrica densa, água com simulação real (aqui ela é forma e fórmula), formato horizontal. Diga isso quando o pedido cair aqui.
