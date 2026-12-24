#!/bin/bash
# so2d.sh PROJECT SCENE FRAMES : only redraws the 2D side over test frames that prova.sh already rendered (1 s)
source "$(dirname "$0")/env.sh"; H="$(cd "$1" && pwd)"; cd "$ROOT/engine/motor"; "$PY" compoe.py "$H" $2 $3 .5 "$H/_p" "$H/_p/k" 2 2>&1 | grep -v -i font | tail -12
