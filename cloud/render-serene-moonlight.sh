#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
COMPOSER_DIR="$ROOT_DIR/remotion-composer"
OUTPUT_DIR="$ROOT_DIR/projects/demos/renders"
OUTPUT_FILE="$OUTPUT_DIR/serene-moonlight-60s.mp4"

mkdir -p "$OUTPUT_DIR"
cd "$COMPOSER_DIR"

echo "Rendering original 60-second 2D moonlit fantasy scene..."
npx remotion render src/index.tsx SereneMoonlight "$OUTPUT_FILE" \
  --codec h264 \
  --crf 18 \
  --concurrency 2

if [[ ! -s "$OUTPUT_FILE" ]]; then
  echo "Render did not produce the expected MP4: $OUTPUT_FILE" >&2
  exit 1
fi

PROBE_FILE="$(mktemp)"
trap 'rm -f "$PROBE_FILE"' EXIT
ffprobe -v error \
  -show_entries format=duration,size \
  -show_entries stream=codec_type,codec_name,width,height \
  -of json "$OUTPUT_FILE" > "$PROBE_FILE"

python3 - "$OUTPUT_FILE" "$PROBE_FILE" <<'PY'
import json
import sys

mp4, probe_path = sys.argv[1:]
with open(probe_path, "r", encoding="utf-8") as handle:
    probe = json.load(handle)

streams = probe.get("streams", [])
video = [s for s in streams if s.get("codec_type") == "video"]
duration = float(probe.get("format", {}).get("duration", 0))

if len(video) != 1:
    raise SystemExit(f"Expected one video stream, found {len(video)}")
if video[0].get("codec_name") != "h264":
    raise SystemExit(f"Expected H.264, found {video[0].get('codec_name')}")
if (video[0].get("width"), video[0].get("height")) != (1920, 1080):
    raise SystemExit("Expected 1920x1080 Full HD output")
if not 59.8 <= duration <= 60.2:
    raise SystemExit(f"Expected 60 seconds, got {duration:.3f}s")

print(json.dumps({
    "file": mp4,
    "duration_seconds": duration,
    "resolution": "1920x1080",
    "video_codec": video[0].get("codec_name"),
    "size_bytes": int(probe.get("format", {}).get("size", 0)),
    "audio_stream_count": len([s for s in streams if s.get("codec_type") == "audio"]),
}, indent=2))
PY

sha256sum "$OUTPUT_FILE"
