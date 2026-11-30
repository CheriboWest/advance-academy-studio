# Kickoff prompt (Phase 1 build)

Paste the block below into Claude Code, opened in this folder, once the logo is in `brand/logo/` and the first video is in `videos/<date>_<Topic>/raw/`.

```text
Read CLAUDE.md and docs/master-instructions.md in full. The master instructions are the source of truth for brand, style, subtitles, editorial rules and deliverables. The folder layout in CLAUDE.md (one folder per video under videos/) replaces the layout in section 22.

Goal of this session: build a reliable minimum viable workflow (Phase 1 only), then test it on the first video folder under videos/.

Phase 1 scope:
- Cut pauses, filler words, false starts and repeated takes; open with the strongest hook
- Reframe to 9:16 1080x1920; basic colour and exposure correction
- Audio cleanup and loudness normalisation per brand.json
- Vietnamese subtitles burned in, in brand style, plus a separate SRT
- One lower-third and a CTA card that appears exactly when the CTA is spoken
- Export plus automated QA checks (sections 8, 24, 25)
Out of scope for now: Remotion animations, background music, B-roll.

Architecture rules:
1. Technical work lives in small deterministic scripts in tools/ (Python + FFmpeg): probe, transcribe, render, subtitle burn-in, QA. Your job per video is the judgement: write working/edit_decisions.json and the Vietnamese subtitles. The scripts turn those into the video, so results are consistent.
2. Every setting is read from brand/brand.json. Nothing hard-coded.
3. Transcription runs locally (faster-whisper, word-level timestamps). Footage never leaves this computer.
4. brand/ originals and videos/*/raw/ are read-only. Never overwrite a previous output version.
5. Use the simplest tool that works. No extra frameworks unless Phase 1 needs them.

Steps:
1. Inspect the environment (OS, CPU/GPU, ffmpeg/ffprobe, Python, fonts, whisper). Report what is missing and ask me before installing anything or downloading models.
2. Put Be Vietnam Pro and Inter in brand/fonts/ (ask first) and check that Vietnamese diacritics render correctly.
3. Build the scripts in tools/ and a project skill /edit-video <video folder>, so one command runs the whole pipeline on a folder.
4. Run it on the first video folder. Extract frames from the result and inspect them for subtitles, framing, lower-third and CTA. Fix issues, then deliver the section 24 files into that folder's output/.
5. Update videos.csv and CLAUDE.md status.
6. Finish with a short report: what works and was tested, what doesn't yet, what you need from me.

Do not claim anything works until you have run it and checked the output.
```
