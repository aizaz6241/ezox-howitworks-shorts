#!/bin/bash
# envia.sh PROJECT [SCENES] : full render on GitHub (20 machines at once). With SCENES (A,C) only those are redone
source "$(dirname "$0")/env.sh"; H="$(cd "$1" && pwd)"; cd "$ROOT"; "$PY" tools/regras.py texto "$H" && "$PY" tools/regras.py voz "$H" && "$PY" -c "import sys,os;H=sys.argv[1];R=sys.argv[2];sys.dont_write_bytecode=True;sys.path[:0]=[R+'/engine/motor',H,R+'/biblioteca',R+'/tools'];import regras as RG
if RG.novo(H):
 import plano;P=RG.lugares(H,plano);print(*P,sep=chr(10));sys.exit(bool(P))" "$H" "$ROOT" || { echo "STOP: fix the script, the voice or the places first (tools/regras.py)"; exit 1; }
"$PY" tools/partes.py "$H" ${ESC:-60} ${AM:-12} $2 || exit 1
"$PY" tools/limpa.py "$H" _dl; "$PY" tools/limpa.py "$H" _k ${2//,/ }
grep -rlE "sk_[0-9a-f]{20}" --exclude-dir=.git --exclude-dir=_voz . && { echo "STOP: a key is inside a file"; exit 1; }
git add -A; git -c user.name=aizaz6241 -c user.email=aizaz6241@users.noreply.github.com commit -qm "render: $(basename "$H") ${2:-all}"; git -c user.name=aizaz6241 -c user.email=aizaz6241@users.noreply.github.com pull -q --rebase origin historias; git push -q origin HEAD:historias || exit 1; S=$(git rev-parse HEAD)
for i in $(seq 20); do sleep 6; ID=$(gh run list -R $REPO -w render -L 5 --json databaseId,headSha -q ".[]|select(.headSha==\"$S\")|.databaseId" | head -1); [ -n "$ID" ] && break; done; echo "$ID" > "$H/_dl/id"; echo "run $ID"; [ -n "$ID" ]
