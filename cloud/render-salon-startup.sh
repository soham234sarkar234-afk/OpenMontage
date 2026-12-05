#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
OUT="$ROOT/projects/salon-startup/renders"
PUB="$ROOT/remotion-composer/public"
mkdir -p "$OUT" "$PUB"
blender -b -P "$ROOT/cloud/generate-salon-3d-assets.py"
python -m pip install --upgrade edge-tts
python cloud/generate-salon-audio.py
# Original low-volume ambient bed, synthesized locally (no stock music).
ffmpeg -hide_banner -loglevel error -y \
  -f lavfi -i "aevalsrc=0.20*sin(2*PI*110*t)+0.13*sin(2*PI*164.81*t)+0.10*sin(2*PI*220*t)+0.05*sin(2*PI*329.63*t):s=44100:d=540" \
  -af "lowpass=f=900,afade=t=in:st=0:d=4,afade=t=out:st=530:d=10,volume=0.12" \
  -c:a libmp3lame -b:a 96k "$PUB/salon-ambient.mp3"
cd "$ROOT/remotion-composer"
npx remotion render src/index.tsx SalonStartup "$OUT/smart-salon-business-full.mp4" --codec h264 --crf 19 --concurrency 2
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of json "$OUT/smart-salon-business-full.mp4" > "$OUT/render-report.json"
python - "$OUT/render-report.json" <<'PY'
import json,sys
p=json.load(open(sys.argv[1],encoding="utf-8"))
v=[s for s in p["streams"] if s["codec_type"]=="video"]
a=[s for s in p["streams"] if s["codec_type"]=="audio"]
d=float(p["format"]["duration"])
assert len(v)==1 and v[0]["codec_name"]=="h264" and (v[0]["width"],v[0]["height"])==(1920,1080)
assert len(a)>=1, f"Expected a mixed narration/music audio stream, found {len(a)}"
assert 538<=d<=542, f"Expected 9-minute full narration render, got {d}"
print(json.dumps({"duration":d,"resolution":"1920x1080","audio_streams":len(a),"bytes":p["format"]["size"]},indent=2))
PY
sha256sum "$OUT/smart-salon-business-full.mp4"
