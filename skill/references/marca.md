# A marca

Tudo que é da marca fica em dois arquivos do projeto: `motor/marca/marca.json` e o logo. Nenhuma cena tem nome, cor de marca ou logo escrito dentro dela, então trocar de cliente é trocar esses dois arquivos.

| campo | para que serve |
|---|---|
| `nome` | nome da marca, para consulta |
| `logo` | caminho do arquivo, dentro de `motor/`. SVG de preferência; PNG grande também serve |
| `cor1`, `cor2` | degradê do logo no final, da esquerda para a direita. Uma cor só: repita o valor |
| `cor_destaque` | caixa em volta da palavra-chave da legenda |
| `cor_legenda`, `cor_ditas` | palavra atual e palavras já ditas |
| `fonte` | nomes em ordem de preferência, já instalados no computador |
| `arquivo_fonte` | opcional: `.woff2`, `.ttf` ou `.otf` dentro de `motor/`, por exemplo `marca/fonte.woff2`. Confira a licença antes |
| `rodape` | texto pequeno embaixo do logo, como o @ do perfil. Vazio não aparece |

## O logo

- Precisa ter **fundo transparente**. Com fundo pintado, o motor para e avisa.
- A cor do arquivo não importa: ele vira relevo no metal e depois recebe `cor1` e `cor2`.
- No SVG, **converta texto em curvas** antes de exportar. Texto vivo depende da fonte instalada.
- O motor corta a margem vazia, encaixa o logo no disco e acha sozinho onde uma letra acaba e a outra começa. Cada peça empurra o metal na sua vez, até oito. Símbolo inteiro ou letra cursiva sobe de uma vez.
- Traço muito fino some no relevo. Se acontecer, use a versão grossa ou só o símbolo.

## O final

`cenas/assinatura.js` dura cerca de 4 s: o disco cai girando, as peças do logo empurram a folha, ela amassa e a cor da marca aparece. Em `cenas.js`:

```js
[27.86, M => criaAssinatura(M, { t0: 27.86 })]
```

A cor aparece `ESTOURO` segundos depois de `t0` (1,80 s num logo de cinco letras). **Crave aí a palavra da marca na narração.** Para ver só esse pedaço: `--url filme=assinatura`.

Prefere um vídeo que repete sem fim? Termine com a primeira cena, com o relógio adiantado, no lugar da assinatura (`criaEscrita` já aceita isso: use-a em 27,86 e termine o filme em 29,15).

## Cor de marca e cor do vídeo

A paleta do objeto não precisa ser a da marca. Se a caixa da legenda sumir em cima do fundo, troque `cor_destaque` pela segunda cor da marca. Escolha para o tema um par de cores opostas e deixe a cor da marca aparecer cheia só no final e na caixa da legenda. Se a marca usar a cor do herói, troque a cor do herói.
