# Voz, legenda e som

Tudo em `voz/` (cópia de `scripts/voz/`). Há três caminhos para a voz; todos terminam em `legenda.json`, com o segundo de cada palavra.

| caminho | custo | comando |
|---|---|---|
| **Provisória**, para montar as cenas | nada | `python3 voz/provisoria.py frases.txt motor/legenda.json` |
| **A pessoa grava** a própria voz | nada | `python3 voz/alinhar.py voz.wav frases.txt motor/legenda.json` |
| **ElevenLabs** | créditos da conta dela | seção abaixo. **Só com o sim da pessoa** |

`frases.txt` tem uma tela por linha; `/` quebra a linha e `*` marca a palavra-chave. As palavras precisam ser iguais às do roteiro, com a mesma pontuação. O exemplo está em `voz/exemplo/`.

## Narração natural com voz sintética

Frase gerada separada e esticada para caber soa como locutor de propaganda. O que funciona:

1. **Uma tomada contínua** com o roteiro inteiro: `python3 voz/tomada.py roteiro.txt tomadas/ "0.5:22:1.0:calm, low relaxed voice, explaining to a friend"`. A entonação passa de uma frase para a outra.
2. **Direção de fala em inglês**, no quarto campo. Sem ela, a voz tende a sair mais aguda e mais "vendida" que a da pessoa.
3. **Escolha pela medida:** grave 30 s da pessoa falando normalmente e rode `python3 voz/natural.py "voz_real.wav:0:30" tomadas/*.mp3`. Fique com a tomada mais perto dela em tom, ritmo e variação.
4. **Nunca estique.** Se não cabe, encurte o texto. `python3 voz/blocos.py tomada.mp3 blocos.json frases.txt DURAÇÃO voz.wav motor/legenda.json` corta só nas pausas e desloca cada bloco até a palavra cair na ação. Pausa entre blocos: 0,13 a 0,45 s.
5. **Texto falado:** "que nem" em vez de "como um", "esse" em vez de "este".
6. **Confira por transcrição:** as palavras precisam voltar iguais, e a direção de fala não pode ser lida em voz alta.

Preparar: copie `voz/voz.exemplo.json` para `voz.json` na pasta do projeto, preencha `voz_id` com uma voz própria ou autorizada, e ponha a chave na variável `ELEVENLABS_API_KEY`. Nunca escreva a chave num arquivo nem mostre na conversa.

## Trocar voz ou texto sem renderizar de novo

Renderize uma vez com `--url legenda=0` e aplique o texto por cima:

```bash
node legendar.mjs --limpo saida/limpo.mp4 --saida saida/legendado.mp4 --de 0 --ate 31.9
```

Os rótulos (número preso ao 3D, contador, rodapé) voltam junto com a legenda. O vídeo sai sem som; junte a mistura com `ffmpeg -i saida/legendado.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k final.mp4`.

## Efeitos e mistura

- `python3 voz/sfx.py voz/exemplo/sfx.json sfx/` gera os efeitos na ElevenLabs. Efeitos próprios ou de banco livre também servem: basta um `.mp3` por nome. Peça sempre "no voice, no music".
- `python3 voz/mixa.py voz.wav DURAÇÃO mix.wav --efeitos sfx/ cues.json --fundo trilha.wav -30`
- **Cada efeito vem com um volume diferente.** `mixa.py` mede e corrige. Níveis que funcionaram: fundo contínuo -25 a -28, passagem -22 a -24, batida -17 a -21.
- **Efeito só onde a imagem mostra a ação**, começando 0,03 a 0,10 s antes dela.
- **Conferência:** transcreva a mistura pronta e compare com o roteiro. Volume perto de -14 LUFS, pico até -1 dB.

## O que aprendemos

- **Vídeo novo: voz antes da imagem final.** Cada cena é desenhada em cima do segundo da palavra. Em vídeo pronto é o contrário: a palavra é que vai até a ação.
- A provisória erra: quando a voz de verdade chegar, confira cada ação contra o segundo novo da palavra e mova as chaves da `trilha`.
