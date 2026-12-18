#!/usr/bin/env bash
# Encode frames + mix -> mp4, then QA.   bash finish.sh "Title Of Short"
set -e; T="${1:-short}"; F="out/${T// /-}.mp4"; mkdir -p out
lufs() { ffmpeg -hide_banner -nostats -i "$1" -map 0:a:0 -af ebur128 -f null - 2>&1 | awk '$1=="I:"{v=$2} END{print v}'; }
# one linear gain to -14 LUFS, then a -1 dBFS peak limiter (no loudnorm: it would change the voice/music ratio)
G="$(awk -v i="$(lufs mix_raw.wav)" 'BEGIN{printf "%.2f", -14-i}')"; echo "gain: $G dB"
ffmpeg -v error -y -i mix_raw.wav -af "volume=${G}dB,alimiter=limit=0.891:level=false:latency=true" -ar 48000 -ac 2 mix.wav
ffmpeg -v error -y -framerate 30 -i frames/f%04d.jpg -i mix.wav -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$F"
ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate -of compact "$F"
echo "--- QA (empty = no black/frozen spans)"; ffmpeg -i "$F" -vf "freezedetect=n=0.0005:d=0.4,blackdetect=d=0.05" -an -f null - 2>&1 | grep -E "freeze_start|black_start" || true
echo "loudness: $(lufs "$F") LUFS"
ffmpeg -v error -y -i "$F" -vf "fps=2,scale=180:-1,tile=10x4" -frames:v 1 -update 1 out/qa_sheet.jpg; echo "$F"
