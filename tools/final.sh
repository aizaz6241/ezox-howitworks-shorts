#!/bin/bash
# final.sh PROJECT : sound + captions + transitions -> _final/short.mp4 (under 95 MB), then the automatic review
source "$(dirname "$0")/env.sh"; H="$(cd "$1" && pwd)"; mkdir -p "$H/_final"; "$PY" "$ROOT/engine/historia.py" som "$H" | tail -2; cd "$ROOT/engine/motor"; "$PY" monta.py "$H" "$H/_k" "$H/_final/mestre.mp4" --esc 1 --crf 18 2>&1 | grep -iE "error|assert"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$H/_final/mestre.mp4"); B=$(python3 -c "print(int(min(12500,82*8*1000/$D)))"); ffmpeg -v error -y -i "$H/_final/mestre.mp4" -c:v libx264 -preset medium -b:v ${B}k -maxrate $((B*3/2))k -bufsize $((B*2))k -pix_fmt yuv420p -movflags +faststart -c:a copy "$H/_final/short.mp4"; "$PY" "$ROOT/tools/revisa.py" "$H"
