#!/usr/bin/env bash
# Checks this computer end to end:  bash tools/check.sh   (makes a 1-second test MP4 in a temp folder)
KIT="$(cd "$(dirname "$0")/.." && pwd)"; bad=0
miss() { echo "MISSING: $1"; bad=1; }
for c in git npm ffmpeg ffprobe; do command -v $c >/dev/null || miss $c; done
node -e "const [a,b]=process.versions.node.split('.').map(Number);process.exit(a>22||a==22&&b>=6?0:1)" 2>/dev/null || miss "Node 22.6 or newer"
PY=""; for c in python3 python; do $c -c "import sys;sys.exit(sys.version_info<(3,9))" >/dev/null 2>&1 && { PY=$c; break; }; done
if [ -z "$PY" ]; then miss "Python 3"; else $PY -c "import numpy, PIL" 2>/dev/null || miss "numpy and pillow ($PY -m pip install numpy pillow)"; fi
[ $bad = 0 ] || exit 1
set -e
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
bash "$KIT/tools/setup.sh" "$T/test"; cd "$T/test"
ffmpeg -v error -f lavfi -i "sine=frequency=220:duration=1" voice.mp3
$PY audio.py; $PY mix.py voice.mp3 music.wav sfx.wav
node render.mjs frames "0-2"
for f in 0000 0001 0002; do [ -s frames/f$f.jpg ]; done
for i in $(seq 3 29); do cp frames/f0002.jpg "frames/f$(printf %04d $i).jpg"; done
bash finish.sh check; [ -s out/check.mp4 ]
echo "ALL OK (python command: $PY)"
