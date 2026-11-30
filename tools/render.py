"""Render a video folder from its edit decisions. All brand/export settings come from brand/brand.json.

Usage: python3 tools/render.py videos/<folder> [--clean]

Reads   working/edit_decisions.json, working/subs_vi.json, working/transcript.json, working/audio16k.wav
Writes  output/AA_<Topic>_<Detail>_VI_Final_vNN.mp4 (new NN every run, never overwrites)
        output/..._VI_Subtitles.srt, working/subs.ass, working/segments.json
(EN transcript of the final cut: tools/transcribe.py <folder> --final <video>)
--clean renders AA_..._Clean_vNN.mp4 without subtitles/graphics.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = json.loads((ROOT / "brand/brand.json").read_text())


# ---------- timeline ----------
def silences(wav, db, min_len):
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(wav), "-af", f"silencedetect=n={db}dB:d={min_len}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(s, e))


def tighten(keep, sil, max_pause, pad):
    """Split each keep range, removing the middle of any silence longer than max_pause (leaving `pad` each side)."""
    out = []
    for a, b in keep:
        cur = a
        for s, e in sil:
            if e - s > max_pause and s + pad > cur and e - pad < b:
                out.append([cur, s + pad])
                cur = e - pad
        out.append([cur, b])
    return [[round(x, 3), round(y, 3)] for x, y in out if y - x > 0.05]


def mapper(segs):
    def to_out(t, snap_forward=True):
        acc = 0.0
        for a, b in segs:
            if t < a:  # inside a cut: snap to the neighbouring kept edge
                return acc if snap_forward else max(acc - 0.001, 0)
            if t <= b:
                return acc + t - a
            acc += b - a
        return acc
    return to_out


# ---------- ASS ----------
def ass_color(hexrgb, alpha=0):
    h = hexrgb.lstrip("#")
    return f"&H{alpha:02X}{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def ass_time(t):
    cs = round(max(t, 0) * 100)
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def build_ass(dec, subs, to_out, total):
    C, F, S = BRAND["colors"], BRAND["fonts"], BRAND["subtitles"]
    W, H = BRAND["canvas"]["width"], BRAND["canvas"]["height"]
    sz, an, lt, cta = BRAND["safe_zone"], BRAND["animation"], BRAND["lower_third"], BRAND["cta"]
    hl = ass_color(C[S["highlight"]])
    white = ass_color(C[S["color"]])
    dark = ass_color(C["charcoal"])
    fad = f"\\fad({an['in_ms']},{an['out_ms']})"
    styles = [
        # Name, Font, Size, Primary, Outline, Back, Bold, BorderStyle, Outline, Shadow, Align, ML, MR, MV
        ("Sub", F[S["font"]], S["size_px"], white, dark, ass_color(C["charcoal"], 0x60), 0, 1, S["outline_px"], S["shadow_px"], 2, sz["left"], sz["right"], sz["bottom"]),
        ("LTTitle", F["heading"], 46, ass_color(C[lt["text"]]), ass_color(C[lt["background"]]), ass_color(C[lt["background"]]), 0, 3, 18, 0, 7, 0, 0, 0),
        ("LTSub", F["support"], 34, ass_color(C[lt["accent"]]), ass_color(C[lt["background"]]), ass_color(C[lt["background"]]), 0, 3, 14, 0, 7, 0, 0, 0),
        ("CTAKey", F["heading"], 76, ass_color(C[cta["text"]]), ass_color(C[cta["background"]]), ass_color(C[cta["background"]]), 0, 3, 22, 0, 5, 0, 0, 0),
        ("CTASub", F["support"], 38, ass_color(C[cta["text"]]), ass_color(C[cta["background"]]), ass_color(C[cta["background"]]), 0, 3, 16, 0, 5, 0, 0, 0),
    ]
    lines = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
             "[V4+ Styles]",
             "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
             "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding"]
    for n, font, size, pri, out, back, bold, bs, ol, sh, al, ml, mr, mv in styles:
        lines.append(f"Style: {n},{font},{size},{pri},{pri},{out},{back},{bold},0,0,0,100,100,0,0,{bs},{ol},{sh},{al},{ml},{mr},{mv},1")
    lines += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ev = lambda st, en, style, text, layer=0: lines.append(f"Dialogue: {layer},{ass_time(st)},{ass_time(en)},{style},,0,0,0,,{text}")

    for s in subs:
        text = re.sub(r"\*(.+?)\*", lambda m: f"{{\\c{hl}}}{m.group(1)}{{\\c{white}}}", s["text"]).replace("\n", "\\N")
        ev(to_out(s["start"]), to_out(s["end"], False), "Sub", text)

    # Graphics sit above the subtitle block, inside the safe zone.
    gy = H - sz["bottom"] - 2 * S["size_px"] - 230
    if "lower_third" in dec:
        t0 = to_out(dec["lower_third"]["at"])
        x = sz["left"] + 18
        mv = f"\\move({x - 60},{gy},{x},{gy},0,{an['in_ms']})"
        ev(t0, t0 + lt["duration_s"], "LTTitle", f"{{{mv}{fad}}}{lt['title']}", 1)
        mv2 = f"\\move({x - 60},{gy + 84},{x},{gy + 84},0,{an['in_ms']})"
        ev(t0, t0 + lt["duration_s"], "LTSub", f"{{{mv2}{fad}}}{lt['subtitle']}", 1)
    if "cta" in dec:
        c = dec["cta"]
        t0, t1 = to_out(c["start"]), min(to_out(c["end"], False), total)
        cx = (sz["left"] + W - sz["right"]) // 2
        kw = f"COMMENT \"{{\\c{ass_color(C[cta['keyword_color']])}}}{c['keyword']}{{\\c{ass_color(C[cta['text']])}}}\""
        ev(t0, t1, "CTAKey", f"{{\\pos({cx},{gy})\\fscx90\\fscy90\\t(0,{an['in_ms']},\\fscx100\\fscy100){fad}}}{kw}", 1)
        ev(t0, t1, "CTASub", f"{{\\pos({cx},{gy + 100}){fad}}}{c['line']}", 1)
    return "\n".join(lines) + "\n"


def srt_time(t):
    ms = round(max(t, 0) * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


# ---------- ffmpeg ----------
def ffmpeg_cmd(raw, segs, dec, ass, out, loud):
    W, H = BRAND["canvas"]["width"], BRAND["canvas"]["height"]
    A, X = BRAND["audio"], BRAND["export"]
    zmin, zmax = BRAND["zoom"]["min"], BRAND["zoom"]["max"]
    zooms = dec.get("zooms") or [zmin if i % 2 == 0 else round((zmin + zmax) / 2, 3) for i in range(len(segs))]  # punch-in hides jump cuts
    anchor_y = dec.get("crop_anchor_y", 0.3)  # 0 = top, 0.5 = centre; keeps the face in frame when zooming
    fps = dec["fps"]
    xf = A["crossfade_ms"] / 1000
    n = len(segs)
    # Decode once onto a constant frame grid, then cut every segment from that same grid (frame-exact, no drift).
    cmd = ["-i", str(raw)]
    fc = [f"[0:v]fps={fps},split={n}" + "".join(f"[s{i}]" for i in range(n)),
          f"[0:a]aresample={A['sample_rate']},asplit={n}" + "".join(f"[r{i}]" for i in range(n))]
    for i, (a, b) in enumerate(segs):
        z = zooms[i]
        fc.append(f"[s{i}]trim=start={a:.4f}:end={b:.4f},setpts=PTS-STARTPTS,"
                  f"scale={round(W * z / 2) * 2}:{round(H * z / 2) * 2}:flags=lanczos:out_range=tv,"
                  f"crop={W}:{H}:(iw-{W})/2:(ih-{H})*{anchor_y},setsar=1[v{i}]")
        fc.append(f"[r{i}]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d={xf},afade=t=out:st={max(b - a - xf, 0):.3f}:d={xf}[a{i}]")
    fc.append("".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[vc][ac]")
    vf = dec.get("color", "null")
    if ass:
        vf += f",ass={ass}:fontsdir={ROOT / BRAND['fonts']['dir']}"
    fc.append(f"[vc]{vf},format={X['pix_fmt']}[vout]")
    ln = f"loudnorm=I={A['integrated_lufs']}:TP={A['true_peak_db']}:LRA=11"
    ln += (f":measured_I={loud['input_i']}:measured_TP={loud['input_tp']}:measured_LRA={loud['input_lra']}"
           f":measured_thresh={loud['input_thresh']}:offset={loud['target_offset']}:linear=true:print_format=summary") if loud else ":print_format=json"
    fc.append(f"[ac]highpass=f=80,afftdn=nf=-25,{ln},aresample={A['sample_rate']}[aout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]"]
    if out is None:  # loudness measuring pass
        return ["ffmpeg", "-nostats", "-v", "info"] + cmd + ["-f", "null", "-"]  # loudnorm json prints at info level
    cmd += ["-c:v", X["video_codec"], "-crf", str(X["crf"]), "-preset", "slow", "-pix_fmt", X["pix_fmt"],
            "-color_primaries", X["color"], "-color_trc", X["color"], "-colorspace", X["color"], "-color_range", "tv",
            "-c:a", X["audio_codec"], "-b:a", X["audio_bitrate"], "-ar", str(A["sample_rate"])]
    if X["faststart"]:
        cmd += ["-movflags", "+faststart"]
    return ["ffmpeg", "-v", "error", "-y"] + cmd + [str(out)]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder, clean = Path(sys.argv[1]), "--clean" in sys.argv
    work, outdir = folder / "working", folder / "output"
    dec = json.loads((work / "edit_decisions.json").read_text())
    subs = json.loads((work / "subs_vi.json").read_text())
    raw = next(p for p in sorted((folder / "raw").iterdir()) if p.suffix.lower() in {".mp4", ".mov", ".m4v", ".mkv"})

    sil = silences(work / "audio16k.wav", dec.get("silence_db", -32), 0.1)
    if not dec.get("fps"):  # brand export fps "source": nearest whole rate of the (often VFR) phone footage
        dec["fps"] = round(eval(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(raw)], text=True).strip()))
    fps = dec["fps"]
    # Snap cuts to the frame grid so video and audio of every segment have identical length (no drift through concat).
    segs = [[round(a * fps) / fps, round(b * fps) / fps] for a, b in tighten(dec["keep"], sil, dec.get("max_pause_s", 0.3), dec.get("pause_pad_s", 0.1))]
    to_out = mapper(segs)
    total = sum(b - a for a, b in segs)
    (work / "segments.json").write_text(json.dumps(segs))
    print(f"{len(segs)} segments, {total:.2f}s")

    n = BRAND["naming"]
    fill = lambda pat: pat.replace("{Topic}", dec["topic"]).replace("{Detail}", dec["detail"])
    stem = fill(n["final"]).replace("_VI_Final_v{NN}.mp4", "_Clean_v{NN}.mp4" if clean else "_VI_Final_v{NN}.mp4")
    rx = re.compile(re.escape(stem).replace(r"\{NN\}", r"(\d+)"))
    nn = max([int(m.group(1)) for p in outdir.iterdir() if (m := rx.fullmatch(p.name))], default=0) + 1
    out = outdir / stem.replace("{NN}", f"{nn:02d}")

    ass = None
    if not clean:
        ass = work / "subs.ass"
        ass.write_text(build_ass(dec, subs, to_out, total))
        srt = [f"{i}\n{srt_time(to_out(s['start']))} --> {srt_time(to_out(s['end'], False))}\n{s['text'].replace('*', '')}\n" for i, s in enumerate(subs, 1)]
        (outdir / fill(n["srt"])).write_text("\n".join(srt))

    m = subprocess.run(ffmpeg_cmd(raw, segs, dec, None, None, None), capture_output=True, text=True)
    loud = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
    print("measured", {k: loud[k] for k in ("input_i", "input_tp")})
    subprocess.run(ffmpeg_cmd(raw, segs, dec, ass, out, loud), check=True)
    print(out)


if __name__ == "__main__":
    main()
