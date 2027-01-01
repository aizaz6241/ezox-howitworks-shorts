# destrincha-3d

Skill para o Claude Code que faz vídeos verticais do tipo **"como isso funciona por dentro"**, em 3D, só com código. Sem Blender, sem IA de vídeo, sem banco de imagem. Você entra com o tema e a sua marca.

![Trechos do filme de exemplo: a caneta por dentro e o logo empurrando o metal](docs/exemplo.jpg)

O filme de exemplo inteiro, em baixa resolução e sem som:

<img src="docs/exemplo.webp" width="270" alt="Filme de exemplo em movimento">

## O que vem dentro

- **Motor de render** em Three.js: foco raso, borrão de movimento, sombra suave e reflexo de verdade, quadro a quadro, em 1080×1920 a 60 fps.
- **Um filme completo de exemplo** (caneta por dentro, 8 cenas mais o final, 32 s) para copiar e adaptar.
- **Efeitos prontos, sem tema:** raio-X, esmagar grãos, folha de alumínio que estica e rasga.
- **Final com qualquer logo:** cada peça do logo empurra uma folha de metal por trás, e a cor da marca aparece no estouro.
- **O método:** o que prende nesse formato, molde de roteiro, tabela de batidas, receitas de material e armadilhas já resolvidas.
- **Voz e legenda:** provisória de graça, gravada por você ou da ElevenLabs, sempre com a legenda no tempo de cada palavra.
- **Uma régua** que mede se o vídeo tem ritmo e movimento suficientes.

![Efeitos prontos: raio-X, esmagar, esticar e rasgar](docs/efeitos.jpg)

## Instalar

```bash
git clone https://github.com/99phx/destrincha-3d ~/.claude/skills/destrincha-3d
```

Você precisa de Node 20 ou mais novo, `ffmpeg`, Google Chrome e Python 3.9 ou mais novo. Para as medições:

```bash
pip install -r ~/.claude/skills/destrincha-3d/requirements.txt
```

## Usar

Abra o Claude Code numa pasta vazia e peça, por exemplo:

> Usa a destrincha-3d e faz um vídeo mostrando como funciona uma fechadura por dentro. Minha marca é essa: [logo em SVG], cor #0a8f4f, @minhaloja. A palavra da chamada é CHAVE.

O Claude mostra o roteiro antes de desenhar e a prévia antes do render final. Para mexer sem o Claude:

```bash
node ~/.claude/skills/destrincha-3d/scripts/novo.mjs meu-video
cd meu-video/motor
node render.mjs --quadros 5.6,14.6,29.9 --n 16 --escala .4
node inteiro.mjs --dur 31.9 --saida saida/previa.mp4 --escala .4 --n 8 --fps 30
```

## Pôr a sua marca

Troque dois arquivos do seu projeto: `motor/marca/marca.json` (cores, fonte, @) e `motor/marca/logo.svg` (fundo transparente). Nenhuma cena tem marca escrita dentro. Detalhes em [references/marca.md](references/marca.md).

![O mesmo final com três logos diferentes](docs/marcas.jpg)

## Bom saber

- Testado num Mac com Apple M5 Pro: a prévia do exemplo leva uns 25 segundos. O código procura o Chrome no Windows e no Linux também, mas **ainda não foi testado lá**.
- Placa de vídeo faz diferença. Sem ela funciona, só que muito mais devagar.
- A ElevenLabs é opcional e gasta créditos da sua conta. A chave fica na variável `ELEVENLABS_API_KEY`, nunca em arquivo. Use só voz sua ou autorizada.
- Não faz personagem, rosto, tecido, fumaça densa nem vídeo horizontal.
- Confira os fatos do seu roteiro. O formato convence tanto que um erro passa por verdade.

## Licença

Uso livre, inclusive em vídeo monetizado e trabalho para cliente. Só não pode vender o pacote. Texto completo em [LICENSE](LICENSE).
