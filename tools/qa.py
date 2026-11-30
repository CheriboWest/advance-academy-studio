"""Automated QA for a rendered video (master instructions §8, §22 phase 8, §25).

Usage: python3 tools/qa.py <video.mp4> [time_s ...]
Checks container/codec/size/audio/loudness against brand/brand.json, then saves a contact sheet of frames
(at the given times, or 6 evenly spaced) next to the video's folder in working/qa_<name>.jpg for visual review.
Exit code 1 if any check fails.
"""
import json, re, subprocess, sys
from pathlib import Path

BRAND = json.loads((Path(__file__).resolve().parent.parent / "brand/brand.json").read_text())


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    f = Path(sys.argv[1])
    X, A, W, H = BRAND["export"], BRAND["audio"], BRAND["canvas"]["width"], BRAND["canvas"]["height"]
    p = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)]))
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    dur = float(p["format"]["duration"])
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    summary = err[err.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
    decode_ok = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "null", "-"], capture_output=True, text=True).stderr.strip() == ""
    lo, hi = X["target_duration_s"]
    checks = [
        ("decodes without errors", decode_ok, ""),
        ("resolution", (v["width"], v["height"]) == (W, H), f"{v['width']}x{v['height']}"),
        ("video codec", v["codec_name"] == X["video_codec"].replace("lib", "").replace("x264", "h264"), v["codec_name"]),
        ("pixel format", v["pix_fmt"] == X["pix_fmt"], v["pix_fmt"]),
        ("audio stream", a is not None and a["codec_name"] == X["audio_codec"], a and a["codec_name"]),
        ("sample rate", a is not None and int(a["sample_rate"]) == A["sample_rate"], a and a["sample_rate"]),
        ("a/v duration match", a is not None and abs(float(v["duration"]) - float(a["duration"])) < 0.1, f"v {float(v['duration']):.2f}s / a {float(a['duration']):.2f}s" if a else ""),
        ("loudness", abs(lufs - A["integrated_lufs"]) <= 1, f"{lufs} LUFS (target {A['integrated_lufs']})"),
        ("true peak", tp <= A["true_peak_db"] + 0.2, f"{tp} dBTP (max {A['true_peak_db']})"),
        ("target duration (advisory)", lo <= dur <= hi, f"{dur:.1f}s (target {lo}-{hi}s)"),
    ]
    for name, ok, info in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name:28s} {info}")

    times = [float(t) for t in sys.argv[2:]] or [dur * (i + 0.5) / 6 for i in range(6)]
    sheet = f.parent.parent / "working" / f"qa_{f.stem}.jpg"
    inputs = sum([["-ss", f"{t:.2f}", "-i", str(f)] for t in times], [])
    tiles = "".join(f"[{i}:v]scale=360:-2,drawtext=text='{t:.1f}s':x=8:y=8:fontsize=28:fontcolor=yellow:box=1:boxcolor=black[t{i}];" for i, t in enumerate(times))
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                    tiles + "".join(f"[t{i}]" for i in range(len(times))) + f"hstack=inputs={len(times)}", "-frames:v", "1", str(sheet)], check=True)
    print("contact sheet:", sheet)
    sys.exit(0 if all(ok for name, ok, _ in checks if "advisory" not in name) else 1)


if __name__ == "__main__":
    main()
