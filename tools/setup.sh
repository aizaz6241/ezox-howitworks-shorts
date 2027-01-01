#!/bin/bash
# setup.sh : Python + Node libraries on a fresh machine (about 3 minutes). Safe to run again.
source "$(dirname "$0")/env.sh"; set -e; mkdir -p "$(dirname "$(dirname "$PY")")"; [ -x "$PY" ] || python3 -m venv "$(dirname "$(dirname "$PY")")"
"$PY" -m pip install -q numpy scipy soundfile pillow opencv-python-headless praat-parselmouth faster-whisper sherpa-onnx 2>&1 | grep -iv notice || true
cd "$ROOT/motor"; npm i --silent --no-audit --no-fund; node -e "import('./ferramentas/navegador.mjs').then(m=>console.log('browser',m.acharNavegador()))" || npx playwright-core install chromium
"$PY" -c "import cv2,scipy,soundfile,PIL,parselmouth;print('python ok')"; which ffmpeg gh git node
