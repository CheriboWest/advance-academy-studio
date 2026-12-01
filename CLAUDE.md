# Advance Academy Video Studio

AI video editing studio for Advance Academy short-form videos (9:16 Reels, Vietnamese subtitles on English speech).

**Source of truth:** `docs/master-instructions.md`. Read it in full before editing any video. Do not ask the user to repeat anything it already covers.

## Status

Phase 1 pipeline built and tested on one video (`videos/2026-11-30_BA`). Run `/edit-video <folder>` (see `.claude/skills/edit-video/SKILL.md`).
Setup on a new machine: `python3 -m venv .venv && .venv/bin/pip install faster-whisper` (model small.en downloads on first run); needs ffmpeg with libass.
Not built yet: logo overlay (no logo file), animations, music, B-roll.

## Layout

```
docs/                 master instructions, kickoff prompt
brand/                brand.json (all brand + export settings), logo/, fonts/   ← read-only originals
tools/                shared pipeline scripts (probe, transcribe, render, subtitles, QA)
templates/            shared lower-third / CTA / subtitle styles
references/           reference clips and screenshots the user supplies
inbox/                drop new recordings here; /edit-video moves them into videos/<folder>/raw/
videos/<YYYY-MM-DD>_<Topic>/   one folder per video
    raw/              original footage (read-only, never overwrite)
    script.md         reference script (recording is the source of truth)
    note.md           per-video instructions (category, CTA keyword, music…)
    working/          transcript, edit decision list, translations
    output/           final MP4, VI SRT, EN transcript, editing summary
videos/_template/     copy this to start a new video
videos.csv            index of all videos and their status
```

This replaces the shared `input/ working/ output/` layout in section 22 of the master instructions: everything for one video stays in its own folder.

## Rules

- All brand, subtitle, safe-zone, audio and export settings come from `brand/brand.json`. Never hard-code them in scripts.
- Never modify anything in `brand/` originals or any `videos/*/raw/`. Never overwrite a previous `_vNN` output; bump the version.
- Deleting is allowed only inside this project folder, and only for files Claude created (superseded test renders, temp files in `working/`). Move them to the Trash (`gio trash` on Linux, `trash`/Finder on Mac, Recycle Bin on Windows), never `rm`. Never delete anything in `raw/`, `brand/`, or a version the user has reviewed.
- Footage stays on this machine. Ask before installing software, downloading models, or using paid APIs.
- After each video, update its row in `videos.csv`. When the user approves a version, commit and push it to GitHub without asking again (see the /edit-video skill, step 7).
- Don't claim something works until it has been run and the output checked.

## Learned preferences

Add the user's feedback here after each review round, so later videos apply it automatically.

Round 1 feedback (2026-12-01, BA video). Apply to every video:

- **Opening headline**: every video opens with a big headline card (first ~3 s) saying what the video is about, e.g. "Business Analyst Jobs in UK". Short, in English, ≤ 2 lines. Take it from `note.md` ("Headline"); if empty, propose one. → `headline` in edit_decisions.json.
- **Key points stand out**: when the speaker lists points ("5 core skills", "3 mistakes"…), show them as highlighted on-screen cards in a different colour (soft cyan card, "n/N" counter, list title above), switching as each point is spoken, influencer style. → `list` in edit_decisions.json. Graphics must never cover the face: keep them on the chest area just above the subtitles.
- **Bigger text**: subtitles and all graphics were too small. Sizes now live in `brand/brand.json` (subtitles 64 px, headline 112 px, CTA keyword 88 px…). Don't go smaller.
- **Don't end abruptly**: keep the sign-off ("See you in the next one") and ~2 s of tail after the last word, with the CTA card held to the end. Don't cut right after the CTA.
