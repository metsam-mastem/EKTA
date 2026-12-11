#!/usr/bin/env python3
"""Verify the encoded MP4 properties using ffprobe."""
import json, subprocess, sys
from pathlib import Path

video = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "dist" / "programming-language-trends-2020-2025.mp4"
cmd = [
    "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
    "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_read_frames",
    "-show_entries", "format=duration", "-of", "json", str(video)
]
data = json.loads(subprocess.check_output(cmd, text=True))
stream = data["streams"][0]
duration = float(data["format"]["duration"])
checks = {
    "codec_h264": stream.get("codec_name") == "h264",
    "resolution_1920x1080": (stream.get("width"), stream.get("height")) == (1920, 1080),
    "fps_30": stream.get("r_frame_rate") == "30/1",
    "frames_900": int(stream.get("nb_read_frames", 0)) == 900,
    "duration_30s": abs(duration - 30.0) < 0.02,
}
print(json.dumps({"file": str(video), "duration": duration, "stream": stream, "checks": checks}, indent=2))
if not all(checks.values()):
    raise SystemExit("FAIL: one or more render acceptance checks failed")
print("PASS: MP4 meets the 30-second render contract")
