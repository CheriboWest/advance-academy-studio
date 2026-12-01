# Advance Academy Video Studio

AI video editing for Advance Academy Reels. You record a talking-head video in English, and Claude Code turns it into a 9:16 Reel with Vietnamese subtitles, a headline, key-point cards, a lower-third and a CTA card.

**Status (1 Dec 2026):** the pipeline works and has produced one video. The latest version, with your round-1 feedback applied, is
[`AA_BusinessAnalyst_5Skills_VI_Final_v05.mp4`](videos/2026-11-30_BA/output/AA_BusinessAnalyst_5Skills_VI_Final_v05.mp4).

---

## 1. Review a video

Each video has its own folder: `videos/<date>_<Topic>/output/`.

| File | What it is |
|---|---|
| `AA_..._VI_Final_vNN.mp4` | The edited video. The highest `vNN` is the newest. |
| `AA_..._VI_Subtitles.srt` | The Vietnamese subtitles as a separate file. |
| `AA_..._EN_Transcript.txt` | What is said in the final cut. |
| `editing_summary.md` | What was cut and changed, plus **questions that need your approval**. Please read this first. |

On GitHub, click the `.mp4` file and then **View raw** to download or play it.

### Waiting for your answer (BA video)
1. The speech recogniser hears *"learn business analytics role"*. We assumed you said **"land a business analyst role"** and translated it that way. Is that correct?
2. *"I've had international students land business analyst roles in the UK within two months."* Is this claim accurate as stated?
3. The CTA card says **COMMENT "BA"** and *"Nhận framework làm mini-project thực tế"*. Is that OK?

## 2. Give feedback

Write your notes with timestamps, as you did in round 1, for example *"0:16 make the 5 skills stand out"*. Send them to the editor (or open a GitHub issue).

- Notes about **one video only** are applied to that video as a new version (`v06`, `v07`, …). Old versions are never overwritten.
- Notes that apply to **every video** are saved as rules in [`CLAUDE.md`](CLAUDE.md) under *Learned preferences*, and in [`brand/brand.json`](brand/brand.json) for sizes and colours. Every future video follows them automatically.

Rules saved from round 1:
- A big headline card for the first ~3 s.
- Listed points (for example "5 core skills") appear as highlighted cards, one per point, timed to the speech and never covering the face.
- Bigger text everywhere (subtitles are 64 px).
- No abrupt ending: the sign-off is kept, plus about 2 s after it.

## 3. Start a new video

1. Copy `videos/_template/` to `videos/<YYYY-MM-DD>_<Topic>/`.
2. Put the original recording in `raw/`. It is never modified.
3. Fill in `note.md`:
   - **Headline** (the big opening text)
   - **Category**
   - **CTA keyword** (for example BA, SPONSOR)
   - any special instructions
4. Optional: paste the script into `script.md`. It helps fix words the speech recogniser mishears.
5. Tell the editor, or in Claude Code run `/edit-video videos/<folder>`.

About 2 minutes later the new `output/` files are ready, and the video gets a row in [`videos.csv`](videos.csv).

## 4. What it does and doesn't do

**Does:**
- Cuts pauses, false starts and repeated sentences, and opens on the hook.
- Reframes to 1080×1920 with gentle zooms on the cuts.
- Cleans up the audio and normalises loudness to −15 LUFS.
- Adds Vietnamese subtitles (career terms stay in English), a headline, key-point cards, a lower-third ("UK Career Coach / Founder, Advance Academy") and a CTA card that appears when the CTA is spoken.
- Runs automatic quality checks.

**Not yet:**
- The logo. Please add `brand/logo/logo-original.png`.
- Background music, B-roll and advanced animation.

**Never:**
- Changes what you said.
- Invents claims.
- Posts anything online.

Your raw footage stays on the editing computer and is not uploaded to GitHub. Only the final deliverables are.

## 5. For the editor: setup on a new machine

```bash
python3 -m venv .venv && .venv/bin/pip install faster-whisper
```

You also need ffmpeg (with libass). The speech model (small.en) downloads on first use. Full rules: [`CLAUDE.md`](CLAUDE.md). Style and editorial bible: [`docs/master-instructions.md`](docs/master-instructions.md). Pipeline steps: [`.claude/skills/edit-video/SKILL.md`](.claude/skills/edit-video/SKILL.md).
