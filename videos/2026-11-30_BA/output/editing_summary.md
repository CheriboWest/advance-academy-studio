# Editing summary – AA_BusinessAnalyst_5Skills_VI_Final_v05

**Final file:** `AA_BusinessAnalyst_5Skills_VI_Final_v05.mp4` (v04 = first review version)

| | |
|---|---|
| Original duration | 54.5 s (4K HEVC, portrait, ~29.8 fps VFR) |
| Final duration | 43.3 s (1080×1920, H.264 CRF 20, 30 fps, AAC 192k) |
| Loudness | −15.0 LUFS, true peak −1.0 dBTP (source was −26.4 LUFS) |

## v05 changes (review round 1)
- Opening headline card **Business Analyst Jobs in UK** (first 3 s).
- The 5 core skills now appear as highlighted soft-cyan cards ("1/5 Đặt đúng câu hỏi" … "5/5 Kết nối các team") under a "5 KỸ NĂNG CỐT LÕI" title, switching as each skill is spoken.
- All text bigger: subtitles 54 → 64 px, lower-third, CTA and graphics enlarged.
- Ending no longer abrupt: kept "See you in the next one" + ~1.8 s tail (40.5 s → 43.3 s), CTA card held to the end.

## Cuts
- Opening "Hey guys," removed → video opens straight on the hook *"If you want to land a business analyst role in the UK… you don't need to master Power BI, SQL or Python first."*
- First take of "And the last one is…" removed (it was said twice).
- False start "So if you want to build your own business…" (≈4 s) removed.
- 16 pauses longer than 0.3 s tightened to ~0.2 s. Alternating 1.03× / 1.075× punch-in on each cut to hide jump cuts.

## Subtitles
Vietnamese, phrase by phrase, Be Vietnam Pro SemiBold 54 px, white with dark outline, soft-cyan highlights only on key items (Business Analyst, "không cần", 2 tháng, the five list numbers, CTA keyword). Career terms kept in English (Business Analyst, career coach, portfolio, framework, mini-project, team). SRT exported separately.

## Graphics
- Lower-third at "As a career coach": **UK Career Coach / Founder, Advance Academy** (deep teal, 3.5 s, slide-in + fade).
- CTA card **COMMENT "BA"** + "Nhận framework làm mini-project thực tế" (dark ocean, keyword soft cyan), shown exactly from the spoken "comment" to the end.
- No logo (no logo file in `brand/logo/` yet).

## Audio
High-pass 80 Hz, light FFT denoise, two-pass loudness normalisation, 20 ms fades on every cut.

## Please check / approve
1. **"learn" vs "land"**: the speech recognition hears *"learn business analytics role"*. We read it as **"land a business analyst role"** (get a BA job) and translated it that way. Please confirm.
2. **Claim**: *"I've had international students land business analyst roles in the UK within two months."* Kept as spoken, translated "trong 2 tháng". Please confirm it is accurate.
3. Speaker said "business **analytics** portfolio". Subtitle says "portfolio Business Analysis". Change if you prefer "BA portfolio".
4. Lower-third title and role text come from `brand.json` defaults.

## Limitations
- No logo, no animations beyond fades/slide, no music or B-roll (out of Phase 1 scope).
- Colour correction is a mild global contrast/saturation tweak, no per-shot grading.
- Subtitles sit over the hands/microphone area (inside the safe zone). Move them up if that looks busy.
