#!/bin/bash
# usa.sh FILM : makes this film the current one of the engine (scene, word times, captions)
source "$(dirname "$0")/env.sh"; H="$ROOT/filmes/$1"; cp "$H/cena.js" "$ROOT/motor/cenas/atual.js" && cp "$H/som/tempo.json" "$ROOT/motor/tempo.json" && cp "$H/legenda.json" "$ROOT/motor/legenda.json"; for f in "$H"/lib_*.js; do [ -e "$f" ] && cp "$f" "$ROOT/motor/cenas/"; done; exit 0
