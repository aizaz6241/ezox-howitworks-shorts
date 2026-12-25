#!/bin/bash
# setup.sh : Blender 5.2 + Python libraries on a fresh machine (about 3 minutes). Safe to run again.
source "$(dirname "$0")/env.sh"; set -e; mkdir -p "$RT"
V=blender-5.2.6-linux-x64; if [ ! -x "$BLENDER" ]; then mkdir -p "$RT/blender"; curl -sSL --retry 4 https://download.blender.org/release/Blender5.2/$V.tar.xz -o "$RT/b.tar.xz"; echo "cb46b4a3f2cb033e4a1813d024ca5b184bd8738194e5aca8e6d313cd8a4cde4e  $RT/b.tar.xz" | sha256sum -c - >/dev/null; tar xf "$RT/b.tar.xz" -C "$RT/blender" --strip-components=1; fi
[ -x "$PY" ] || python3 -m venv "$RT/venv"; "$PY" -m pip install -q skia-python numpy scipy opencv-python-headless soundfile pillow praat-parselmouth faster-whisper kokoro-onnx 2>&1 | grep -iv notice || true
"$BLENDER" --version | head -1; "$PY" -c "import skia,cv2,scipy,soundfile,PIL;print('python ok')"; which ffmpeg gh git
