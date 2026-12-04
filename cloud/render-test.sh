#!/usr/bin/env bash
set -euo pipefail

# Stage-gated, zero-key 15-30 second OpenMontage Remotion test.
# Run only after setup-cloud-render.sh succeeds.

python3 render_demo.py animated-reel-20s

TEST_MP4="projects/demos/renders/animated-reel-20s.mp4"
if [[ ! -f "$TEST_MP4" ]]; then
  echo "Missing rendered MP4: $TEST_MP4" >&2
  exit 1
fi

FFPROBE_JSON=$(mktemp)
ffprobe -v error -show_entries format=duration,size -show_entries stream=index,codec_type,codec_name,width,height,pix_fmt -of json "$TEST_MP4" > "$FFPROBE_JSON"
python3 - "$TEST_MP4" "$FFPROBE_JSON" <<'PY'
import json
import sys

mp4, probe_path = sys.argv[1:]
with open(probe_path, "r", encoding="utf-8") as handle:
    probe = json.load(handle)

streams = probe.get("streams", [])
video = [stream for stream in streams if stream.get("codec_type") == "video"]
audio = [stream for stream in streams if stream.get("codec_type") == "audio"]
duration = float(probe.get("format", {}).get("duration", 0))

if len(video) != 1:
    raise SystemExit(f"Expected exactly one video stream, found {len(video)}")
if video[0].get("codec_name") != "h264":
    raise SystemExit(f"Expected H.264 video, found {video[0].get('codec_name')}")
if video[0].get("width") != 1920 or video[0].get("height") != 1080:
    raise SystemExit("Expected 1920x1080 video")
if not 19.0 <= duration <= 22.0:
    raise SystemExit(f"Expected approximately 20 seconds (19-22s tolerance), found {duration:.3f}")

print(json.dumps({"mp4": mp4, "duration": duration, "video": video, "audio_stream_count": len(audio)}, indent=2))
PY
rm -f "$FFPROBE_JSON"

sha256sum "$TEST_MP4"
