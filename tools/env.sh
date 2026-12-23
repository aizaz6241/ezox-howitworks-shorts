# source tools/env.sh : paths used by every tool
export ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" RT="${RT:-$HOME/rt}" CPU=1 LINGUA=en
export PY="$RT/venv/bin/python" BLENDER="$RT/blender/blender" REPO=aizaz6241/ezox-howitworks-shorts
