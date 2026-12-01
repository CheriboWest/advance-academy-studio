---
name: edit-video
description: Edit one Advance Academy video folder end to end (cut, 9:16, Vietnamese subtitles, lower-third, CTA, QA, deliverables). Use when the user says /edit-video <folder> or asks to edit a video in videos/.
---

# /edit-video <videos/YYYY-MM-DD_Topic | video file | inbox>

The user may be non-technical: explain progress in plain words, show the finished video (open its folder or the file), and ask before anything irreversible.

Scripts do the technical work; you do the judgement. Settings come only from `brand/brand.json`.
Read in `docs/master-instructions.md` only what you need: §11 hook, §12 pacing, §14 subtitles, §19 CTA, §20 category, §21 limits, §25 QA.
If the user gives a video file instead of a folder (a path, a dragged-in file, or "the video in inbox"): copy `videos/_template/` to `videos/<YYYY-MM-DD>_<Topic>/` and put the file into `raw/` (move it if it is in `inbox/`, otherwise copy, never move the user's own file), and fill `note.md` from what they said (headline, CTA keyword, category).
Read the folder's `note.md` and `script.md` first. Apply "Learned preferences" in CLAUDE.md.

1. **Transcribe**: `.venv/bin/python tools/transcribe.py <folder>` → read `working/transcript.txt`.
   Words marked `(?)` are low confidence: resolve with script.md, otherwise flag them. Whisper stretches words over pauses and can hide repeats, so don't trust word ends near pauses.
2. **Decide** → write `working/edit_decisions.json`:
   - `topic`, `detail` (file names), `keep` = coarse [start, end] source ranges. Open on the strongest hook; drop greetings, false starts, repeated takes, sign-offs after the CTA. Pauses longer than `max_pause_s` are tightened automatically.
   - `headline` {text, at}: big opening card, from note.md "Headline" (`*word*` = accent colour, `\n` = line break). Always present.
   - `list` {title, start, end, items: [{at, text}]}: whenever the speaker enumerates points; one card per item, switching at the moment each is spoken. Item text short (≤ 30 chars).
   - Ending: keep the sign-off and the silence after it (≈2 s); the last keep range should run to the end of the footage or ~2 s past the last word.
   - `lower_third.at` (source time, early, when the speaker introduces themself), `cta` {keyword, line, start, end} exactly when the CTA is spoken; omit if there is none. Never invent an offer.
   - `color` (ffmpeg eq), `crop_anchor_y`, `en_fixes` (ASR mistakes only, never rewrite speech).
3. **Translate** → `working/subs_vi.json`: [{start, end, text}] in source time, ≤38 chars/line, ≤2 lines (`\n`), `*word*` = highlight (sparingly: numbers, key terms, CTA keyword). Natural Vietnamese, keep career terms in English (§14), keep meaning and certainty.
4. **Render**: `python3 tools/render.py <folder>` → new `output/AA_..._VI_Final_vNN.mp4` + SRT. Never delete or overwrite older versions.
5. **Verify**:
   - `python3 tools/qa.py <final.mp4> <times…>` must PASS; pass output times for hook, lower-third, a list item and CTA (`render.mapper` over `working/segments.json` converts source→output). Look at the contact sheet and at least one full-res frame (diacritics, safe zone, graphics). Graphics must not cover the face.
   - `.venv/bin/python tools/transcribe.py <folder> --final <final.mp4>` writes the EN transcript. Read it: any repeat or false start left → fix `keep`, re-render as a new version.
6. **Deliver**: `output/editing_summary.md` (§24 deliverable 5: durations, cuts, hook, subtitles, graphics, audio, CTA, limitations, anything for the speaker to approve). Update the row in `videos.csv`. `--clean` renders a version without subtitles/graphics when asked.

7. **Save to GitHub when approved**: as soon as the user approves a version ("OK", "looks good", "approved"…), set its `videos.csv` status to `approved`, then `git add -A && git commit -m "<Topic>: approved vNN"` and `git push`. Don't ask again; the approval is the go-ahead. Don't push unapproved renders. Pushing to this private repo is the only upload allowed.

Never publish to social media or any other site. Report only what you ran and checked.
