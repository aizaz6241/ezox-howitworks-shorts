#!/bin/bash
# publica.sh PROJECT : puts _final/short.mp4 + _final/thumb.jpg on the media-doodlix branch and prints the two public links for Zapier
source "$(dirname "$0")/env.sh"; H="$(cd "$1" && pwd)"; M=$(mktemp -d); cp "$H/_final/short.mp4" "$H/_final/thumb.jpg" "$M/" || exit 1; cd "$M" || exit 1; git init -q -b media-doodlix .; git add short.mp4 thumb.jpg; git -c user.name=aizaz6241 -c user.email=aizaz6241@users.noreply.github.com commit -qm "media: $(basename "$H")"; git push -qf https://github.com/$REPO HEAD:media-doodlix 2>&1 | grep -iE "error|reject"; S=$(git rev-parse HEAD)
for f in short.mp4 thumb.jpg; do U=https://raw.githubusercontent.com/$REPO/$S/$f; echo "$U $(curl -sSIL $U | grep -i '^HTTP/2' | tail -1)"; done
