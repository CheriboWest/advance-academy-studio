"""Transcribe a video folder's raw footage locally with faster-whisper.

Usage: .venv/bin/python tools/transcribe.py videos/<folder> [--model small.en]
         writes working/transcript.json (word timestamps) and working/transcript.txt
       .venv/bin/python tools/transcribe.py videos/<folder> --final output/<final>.mp4
         transcribes the rendered cut, applies edit_decisions.json "en_fixes", writes output/..._EN_Transcript.txt
         (doubles as a check that the cut has no leftover repeats or false starts)
"""
import argparse, json, subprocess, sys
from pathlib import Path


def raw_video(folder: Path) -> Path:
    vids = [p for p in sorted((folder / "raw").iterdir()) if p.suffix.lower() in {".mp4", ".mov", ".m4v", ".mkv"}]
    if len(vids) != 1:
        sys.exit(f"expected exactly one video in {folder}/raw, found {len(vids)}")  # ponytail: multi-clip edits later
    return vids[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--model", default="small.en")
    ap.add_argument("--final", type=Path)
    a = ap.parse_args()
    work = a.folder / "working"
    work.mkdir(exist_ok=True)
    wav = work / ("final16k.wav" if a.final else "audio16k.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a.final or raw_video(a.folder)), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)

    import wave, numpy as np
    from faster_whisper import WhisperModel
    with wave.open(str(wav)) as f:  # ponytail: own decode, PyAV in the venv breaks faster-whisper's decode_audio
        audio = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segs, info = model.transcribe(audio, language="en", word_timestamps=True, beam_size=5)
    if a.final:
        text = " ".join(s.text.strip() for s in segs)
        dec = json.loads((work / "edit_decisions.json").read_text())
        for old, new in dec.get("en_fixes", []):
            text = text.replace(old, new)
        brand = json.loads((Path(__file__).resolve().parent.parent / "brand/brand.json").read_text())
        name = brand["naming"]["transcript"].replace("{Topic}", dec["topic"]).replace("{Detail}", dec["detail"])
        (a.folder / "output" / name).write_text(text + "\n")
        print(text)
        return
    out = []
    for s in segs:
        out.append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
                    "words": [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 2)} for w in s.words]})
    (work / "transcript.json").write_text(json.dumps({"model": a.model, "duration": info.duration, "segments": out}, indent=1, ensure_ascii=False))
    lines = [f"[{s['start']:6.2f}-{s['end']:6.2f}] " + " ".join(f"{w['w']}" + ("(?)" if w["p"] < 0.5 else "") for w in s["words"]) for s in out]
    (work / "transcript.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
