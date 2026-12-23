#!/bin/bash
# prova.sh PROJECT SCENE FRAMES [SIZE%=22] [SAMPLES=3] : quick test frames (about 6 s each). FRAMES like 10,40,70 or 0-90:9
source "$(dirname "$0")/env.sh"; H="$(cd "$1" && pwd)"; O="$H/_p"; "$PY" "$ROOT/tools/limpa.py" "$H" _p "$2"; export ESCZ=${4:-22}; cd "$ROOT/engine/motor"
"$BLENDER" -b --factory-startup -P cena3.py -- "$H" $2 "$O/$2" ${4:-22} ${5:-3} $3 > "$O/$2.log" 2>&1; grep -E "^RENDER|^[A-Za-z]*Error|File .*(mundo|pecas3d|plano)" "$O/$2.log" | tail -6
"$PY" compoe.py "$H" $2 $3 .5 "$O" "$O/k" 2 2>&1 | grep -v -i font | tail -12
