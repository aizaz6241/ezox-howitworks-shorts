#!/bin/bash
# envia.sh FILM [PARTS] : full-quality render on GitHub, up to 20 machines. PARTS = 3,4 redoes only those parts (see trabalho.json). Commits and pushes branch bimble.
source "$(dirname "$0")/env.sh"; cd "$ROOT"; "$PY" tools/regras.py "$1" || exit 1; grep -rlE "sk_[0-9a-f]{20}" --exclude-dir=.git --exclude-dir=_voz --exclude-dir=node_modules . && { echo "STOP: a key is inside a file"; exit 1; }
python3 - "$1" "${2:-}" ${N:-14} ${ESC:-1} <<'P' || exit 1
import json,sys,os,shutil
f,so,n,e=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); d=round(json.load(open(f'filmes/{f}/som/tempo.json'))['dur']*30); K=max(8,min(40,round(d/40))); q=[round(d*i/K) for i in range(K+1)]; P=[f'{i:02d}_{q[i]}_{q[i+1]}' for i in range(K)]
D=f'filmes/{f}/_dl'; os.makedirs(D,exist_ok=True)
if so: P=[p for p in P if p.split('_')[0] in [x.zfill(2) for x in so.split(',')]]
else: shutil.rmtree(D); os.makedirs(D)
for p in P:
    if os.path.exists(f'{D}/{p}.mp4'): os.remove(f'{D}/{p}.mp4')
import time; json.dump(dict(filme=f,n=n,escala=e,partes=P,quando=int(time.time())),open('trabalho.json','w'),indent=1); print(len(P),'parts,',d,'frames')
P
G="git -c user.name=aizaz6241 -c user.email=aizaz6241@users.noreply.github.com"; git add -A; $G commit -qm "render: $1 ${2:-all}"; git ls-remote --exit-code origin $BRANCH >/dev/null && $G pull -q --rebase origin $BRANCH; git push -q origin HEAD:refs/heads/$BRANCH || exit 1; S=$(git rev-parse HEAD)
for i in $(seq 20); do sleep 6; ID=$(gh run list -R $REPO -b $BRANCH -L 5 --json databaseId,headSha -q ".[]|select(.headSha==\"$S\")|.databaseId" | head -1); [ -n "$ID" ] && break; done; echo "$ID" > "filmes/$1/_dl/id"; echo "run $ID"; [ -n "$ID" ]
