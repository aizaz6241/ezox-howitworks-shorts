#!/bin/bash
# prova.sh FILM "t1 t2 t3 ..." [SCALE .3] [OUT.jpg] : test frames in one sheet (8 per row). LOOK at the sheet.
source "$(dirname "$0")/env.sh"; mkdir -p "$ROOT/filmes/$1/_final"; bash "$ROOT/tools/usa.sh" "$1"; cd "$ROOT/motor"; rm -rf saida/q; node render.mjs --quadros "$(echo $2 | tr ' ' ,)" --n ${N:-8} --escala ${3:-.3} --fps 30 2>&1 | grep -v "M tri"; "$PY" ferramentas/folha.py "${4:-$ROOT/filmes/$1/_final/prova.jpg}" ${COL:-8} ${LARG:-245} saida/q $2
