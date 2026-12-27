#!/bin/bash
# sincroniza.sh : brings Curiboo's newest engine, library, films, runbook and lessons (branch historias) into this branch. Run once at the start, before anything is written.
# Not touched: tools/, exemplo_falas.json, log.json, DOODLIX.md, LIBRARY_DOODLIX.md, biblioteca/dx_*, projetos/dx_*
source "$(dirname "$0")/env.sh"; cd "$ROOT"; [ -z "$(git status --porcelain)" ] || { echo "STOP: uncommitted changes, sync only at the very start"; exit 1; }
git fetch -q --depth 1 origin historias || exit 1; S=$(git rev-parse FETCH_HEAD)
git checkout -q "$S" -- engine biblioteca projetos LIBRARY.md RUNBOOK.md APRENDIZADOS.md topicos_dados.md temas_antigos.txt exemplo_roteiro.md || exit 1
git show "$S:log.json" > log_curiboo.json; git add -A
git diff --cached --quiet || git -c user.name=aizaz6241 -c user.email=aizaz6241@users.noreply.github.com commit -qm "sync from Curiboo (historias ${S:0:7})"
echo "SYNC OK ${S:0:7}"; git diff --stat "$S" -- tools | tail -1
