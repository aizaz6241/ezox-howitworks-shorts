# Estudar um vídeo de referência

Serve para aprender ritmo, câmera e luz. O que for ao ar precisa de tema, roteiro, voz e marca próprios; não publique uma cópia do trabalho de outra pessoa.

1. **Medir:** `python3 SKILL/scripts/medir_video.py video.mp4` dá ritmo da câmera, vida própria da imagem e som.
2. **Folhas de quadros** a 20 por segundo, com o tempo escrito. Leia todas. Depois, 60 por segundo só nas passagens.
3. **Régua na imagem:** `ferramentas/regua.py` desenha linhas a cada 100 px sobre os quadros. Anote onde caem pontos cuja medida real você conhece.
4. **Achar a câmera:** `ferramentas/calibrar.py pontos.json` devolve ângulo, distância, alvo e giro. Erro abaixo de ~20 px já serve. Com `livre_fov`, descobre também a lente.
5. **Deduzir o que não foi medido** pela câmera achada: com ela, um pixel vira altura em centímetros.
6. **Cena, comparação, conserto:** `ferramentas/lado.py` ou `ferramentas/par.py` põem a referência em cima e o seu embaixo. Corrija nesta ordem: câmera, forma, luz, material, detalhe.
7. **Curva da câmera:** `medir_video.py referencia.mp4 seu.mp4`. Abaixo de ~0,7, o ritmo está diferente.

Faixa de luz: ache a caixa pelo reflexo. Num cilindro, se a faixa branca está a 26° do centro, a caixa está a 52°.
