"""Read-only local recording check. Requires ffmpeg and ffprobe."""
import json
import re
import subprocess
import sys
from pathlib import Path

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True, encoding="utf8", errors="replace", timeout=300)

def inspect(path):
    src = Path(path).resolve(strict=True)
    if not src.is_file() or src.suffix.lower() not in {".mov",".mp4",".mkv",".webm",".m4v"}:
        raise ValueError("Choose a local MOV, MP4, M4V, MKV or WebM file")
    base = ["-protocol_whitelist", "file", "-format_whitelist", "mov,matroska,webm"]
    data = json.loads(run(["ffprobe","-v","error",*base,"-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate:stream_side_data=rotation",
        "-of","json",str(src)]).stdout)
    if not any(s["codec_type"]=="video" for s in data["streams"]):
        raise ValueError("No video stream")
    data["review"] = "No audio track"
    if any(s["codec_type"]=="audio" for s in data["streams"]):
        log = run(["ffmpeg","-nostdin","-hide_banner",*base,"-i",str(src),"-map","0:a:0",
                   "-af","silencedetect=noise=-35dB:d=0.45,volumedetect","-f","null","-"]).stderr
        data["review"] = "First audio only. Inspect quiet spans by ear before cutting."
        data["quiet_seconds"] = [[float(a),float(b)] for a,b in re.findall(
            r"silence_start: ([-0-9.e+]+).*?silence_end: ([-0-9.e+]+)", log, re.S)]
        data["levels_dbfs"] = {k:float(v) for k,v in re.findall(r"(mean_volume|max_volume): ([-0-9.]+) dB",log)}
    return data

if __name__ == "__main__":
    if len(sys.argv)!=2:
        sys.exit("Usage: python inspect_take.py VIDEO")
    try:
        print(json.dumps(inspect(sys.argv[1]), indent=2))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit("Read failed. Check path, format and FFmpeg installation. " + str(exc)[:180])
