# Style Guide — Z Video Editor

Original style built from studying 11 reference reels (frame sheets at 1 fps + measured cuts, loudness, color, and word-level transcripts). Inspiration only: no shots, text, logos, or brand elements are copied. All values below are our own production specs.

Updated 2026-12-03: added the approved locks from the first workspace talking-head edit (S1–S9 stills approved 2026-12-01, draft-v9 loved, draft-v10 praised, baru2 integrated in draft-v11, Earshot SFX pass in draft-v12), then revised the same day for Z's afternoon revision rounds (draft-v13 voice isolation, draft-v14/v15 per-scene changes). SFX timing/levels are NOT yet validated: Z judged draft-v15 SFX still late, sounding after items were gone, and click-only, so the SFX audit rule below gates any claim of fixed. Where a lock below conflicts with the reference-study base, the lock wins.

Updated 2026-12-04 (sound-design rounds): draft-v18 rejected — checklist ding far too loud, other SFX too quiet (measured: v18 ding RMS within 0.5 dB of the S4 impacts; final mix true peak +0.92 dBTP). The 3-options-per-SFX set was rejected too. Z approved building from the reels reference content directly (not web articles); draft-v19 was rejected because it still used the old library, and draft-v20 switched to the reference creator's pack (Moath Alherani SFX Pack, 12 sounds, free for commercial use, credit optional). Measured v20 audit (`analysis/v20-cue-audit-20261204.md`): ding ~4 dB below impacts in peak with a trimmed ~0.3 s decay, whoosh peaks on the cuts, mix −15.51 LUFS / −1.24 dBTP. Z's verdict arrived 2026-12-06: the whole Moath library was rejected as unlike the researched references, so draft-v20's SFX source is superseded.

Updated 2026-12-06 (draft-v22 LOCKED): the reference-measured rebuild set (`analysis/sfx-rebuild-20261206/`, synthesized to the measured duration/spectrum/level of the three reference reels) was rejected by Z on 2026-12-06 ("JELEK PARAH SEMUANYA") — measurements of duration/spectrum/level do not establish that SFX sound right, and synthesized guesses must not be sent as reference-matched. Z then directed Ayrin to free CC libraries from other creators; the audition set came from EditClips (156 SFX, free commercial use) and TikTokSFX (50 MP3, free), uploaded to Filebin bin dfe8d147b0f74636, files saved locally in `analysis/sfx-cc/selected/` (+ `analysis/sfx-cc/click-options-mp3/button-press.mp3`). Z picked: impact-tiktok, ding-tiktok, riser-editclips, pop-editclips, typing-editclips, whoosh-tiktok, and button-press for the click (click-editclips rejected as still bad). Draft-v21 built with those picks; Z reported typing, whoosh, impact, riser, and button-press inaudible, so draft-v22 raised those cues and fixed whoosh/riser peak placement — Z locked draft-v22 on 2026-12-06 ("Sipppp lock!"). Mix at that stage: `done/draft-v22.mp4`, SFX stem `analysis/v22-sfx.wav`. Style-code recap at that date (46 codes from the 11 reels): 12 fully used, 10 partial/mechanism-only, 24 not yet processed — visual contact sheets in `analysis/rekap-visual/` (dipakai.jpg / sebagian.jpg / belum.jpg). (That update was applied to style.md on 2026-12-07.)

Updated 2026-12-09 (draft-v24 LOCKED final + 24 remaining codes finished): Z locked draft-v24 on 2026-12-08 ~23:06 WIB as the final talking-head edit (`done/draft-v24.mp4`, 1080x1920, 30 fps, 29.8 s). It is draft-v23 (Adobe Podcast Enhance voice over the locked draft-v22 visuals/SFX) with only S2 changed: its five lines now type character-by-character with a cursor. All 24 previously unused style codes are finished: 15 locked (1A v4, 1F v2, 2D v5, 2L v5, 3E v8, 6E v7, 7D v3, 9E v8, 9H v4, 10C v1, 10D v1, 11B v4, 11C v2, 11D v1, 11F v3), 1 discarded (2I), 8 skipped (5B, 7E, 7H, 8C, 8K, 9B, 9F, 9G) — do not re-propose discarded/skipped codes unless Z reopens them. Index + visual recap: `analysis/template-library-20261209/TEMPLATE-LIBRARY.md` and `15-template-lock.jpg` in the same folder. Brand colour lock: orange #C2452D with white/black; gold #FFE27A is NOT a brand colour (Ayrin's earlier assumption, corrected by Z 2026-12-07) — below, gold survives only as the S6 active karaoke highlight.

## Workflow gate (talking-head edits)
- Match each segment to its reference as a still first; render/animation only after Z approves the stills.
- Approved still traits must not regress in later previews or renders.
- Every resend uses a distinct filename; verify the hash/frames of the actual file being sent, not an earlier version.
- Verify like a viewer before claiming done: watch/listen, check side angles, highlights really visible, SFX/BGM really audible. If a check cannot tell good from bad, hold and fix.
- SFX audit one by one before sending: every SFX starts on the frame its item appears, is not heard after that item is gone, and is not late. A track that is only clicks, or where only the checklist ding is audible, fails the audit.
- All on-screen text uses normal text rendering; never hand-draw text letter by letter.

## Canvas & Export
- Canvas: 1080×1920, 30 fps, H.264, yuv420p
- Export: CRF 18, preset slow, AAC 160 kbps, loudness −14.0 LUFS integrated, true peak −1.0 dBTP
- Safe zones: keep faces above y=300; keep subtitles between y=1280 and y=1600; keep all text at least 64 px from left/right edges
- Bottom safe area everywhere: raise insets/subtitles, modeled on the notes-checklist scene
- Target length: 45–90 s

## Hook (first 3 seconds)
- Frame 1 already shows the speaker mid-sentence; never start on a blank or logo frame
- First spoken line = one claim or question, fully delivered by 3.0 s (8–12 words)
- On-screen hook text builds word-by-word in sync with speech; the key noun/verb lands in brand orange #C2452D by 2.0 s
- One visual change before 1.5 s: punch-in, graphic pop, or B-roll insert
- No intro music sting; voice starts at 0.00 s

## Pacing & Cuts
- A visual change every 1.5–3.5 s: cut, punch-in, graphic build step, or B-roll insert
- Median shot length target: 2.0–3.0 s; no static talking-head stretch longer than 6 s without a graphic or scale change
- Punch-in: scale 100% → 112% over 6 frames on emphasis words; punch-out on sentence end
- Pause cuts: remove silences longer than 0.28 s, leaving 0.12 s of breath; remove stutters, repeated words, false starts, and trailing fragments. Never speed up the voice
- Transitions: hard cuts by default; 4-frame whip-blur only at section changes; no dissolves

## Subtitles (word-level, from faster-whisper)
- Basic bottom subtitles are karaoke-style: active word in brand orange #C2452D (S6 locked segment keeps its gold #FFE27A active word)
- Chunking: 2–4 words per caption block, segmented by sentence context, never splitting a phrase mid-thought; a long line may appear in two parts (e.g. the overthinking line) instead of all at once
- Timing: block appears on the first word's start time, leaves on the last word's end time; minimum display 0.45 s
- Font: bold sans, 58 px at 1080×1920, line height 1.15, max 2 lines, max 22 characters per line
- Colors: white #FFFFFF text, black outline 6 px; exactly one keyword per block in brand orange #C2452D. No drop shadows in this reference set
- Keyword emphasis: accent word scales 100% → 108% over 4 frames as it is spoken
- Position: centered, baseline block centered at y=1420; never cover the speaker's mouth or hands; do not duplicate big on-screen text with subtitles
- Numbers and units always written as digits (e.g. "5 juta", "30 hari")

## Graphics & Diagrams
- Base accent: brand orange #C2452D, plus white and black. Gold #FFE27A is not a brand colour (corrected 2026-12-07); keep it only inside locked segments that already use it
- Text stays off the face unless the approved segment explicitly places it there
- Diagrams build one element per spoken noun: line draws in 8 frames, node pops with 4-frame overshoot (scale 0 → 110% → 100%)
- Cards: white card, 24 px corner radius, black text 44 px; card slides up 40 px over 6 frames. Generator-made fake cards carry relevant content only
- Price/number cards: when narration names a price or quantity, show the item alone on a clean background with the number at 120 px above it; hold 1.4–1.8 s per item, hard cut between items
- Section cards: full-screen black, section title in brand orange #C2452D 96 px, hold 1.6 s, then hard cut back to speaker
- When a diagram needs the full frame, shrink speaker to a rounded-corner inset 360×640 at bottom-right, 48 px margin
- Every graphic must be informative and readable: real labels, correct spelling, no decorative filler text

## Approved segment locks — first workspace edit (order S2–S9, then S1 closing)
- S1 (closing): Neue Soviet big text + Libre Caslon Condensed Italic small serif, centered, stronger glow
- S2: Overused Grotesk Light lowercase, five lines, randomized positions, face clear, lines 4+ below face; narration complete; video pop-in animation at the start; typing SFX clear and full, not thin; in locked draft-v24 the five lines type character-by-character with a cursor
- S3: full collage, generated chroma-keyed assets, square 1:1 talking-head box centered, smaller oval grid mask with wide blurred edge on white; subtitle in two parts; yellow spike stays random with long legs (seeded, not a regular star); each icon element around the inset gets its SFX on its own popup frame
- S4: Overused Grotesk SemiBold giant #C2452D text behind person, tight line height, square JPG word memes inline with text lines, background unblurred, front layer registered over background; text and meme appear together per line only (never memes bunched at the end), with a mouse click on each line's appearance frame
- S5: no black-and-white slow-motion and no sticker memes; subtitle-only effect split into two phrases left and right of the speaker — left "tinggal diem aja", right "tiap waktu" (not a 3-words/1-word split) — in plain Overused Grotesk Light with no background pill
- S6: window made directly with the web generator Z provided (Brainrot Fake Notes), not a hand-made substitute; relevant content only, smaller/raised for bottom safe area, checkmark animation synced to karaoke with gold active word; the checklist SFX sounds exactly on the frame the checkmark appears
- S7: split two scenes — white bg fitted #C2452D text above/below landscape inset; then full text #C2452D/white flipped, no inset; mouse click on each text appearance
- S8: white bg stacked #C2452D "KARENA APA?", tight spacing/line height, P–A manually tucked (renderer kerning only); mouse click on each text appearance; inset is playing video in a fixed position — anteng, not shifting and not frozen
- S9: white bg black text top-left, tight line height, tighter face crop; inset is playing video in a fixed position — anteng, not shifting and not frozen

## Color & Camera
- Low-saturation grade: saturation −15%, contrast +8%, highlights protected; skin tones stay natural
- Backgrounds: clean dark or clean light, never busy; one practical light source visible max
- Speaker framing: chest-up, eyes at upper-third line (y≈640), slight headroom 120 px
- B-roll inserts: 0.8–2.0 s each, always matched to the exact spoken word they illustrate

## Audio
- Voice first: isolate the voice (spectral gating), filter 70 Hz–12 kHz, lift presence slightly, loudnorm to ≈−14.5 LUFS, true peak −1.0 dBTP; measure pause-noise reduction before sending (draft-v13: −26 → −37 dB RMS in pauses). Earlier light chain (highpass 80 Hz, afftdn nf=-42/nr=6) is the fallback; no aggressive denoise that eats the quiet voice
- Speech rate target after cuts: 3.2–3.8 words/second; speech coverage ≥ 92% of runtime (no dead air)
- Music bed: instrumental only, −32 LUFS under voice, duck −4 dB while speaking, fade out over last 1.0 s. No bubble/pop bed that reads as background music
- SFX throughout, each really audible and varied by role — never a click-only track and never sparse at transitions/appearances: fuller typing, mouse click per text-line appearance (S4/S7/S8), ding exactly on checkmark frames (S6), whoosh on scene transitions. LOCKED library (draft-v22, 2026-12-06, free CC sources — EditClips + TikTokSFX): impact = impact-tiktok.mp3, ding = ding-tiktok.mp3, riser = riser-editclips.wav, pop = pop-editclips.wav, typing = typing-editclips.wav, whoosh = whoosh-tiktok.mp3, click = button-press.mp3 (from `analysis/sfx-cc/click-options-mp3/`). Files saved in `analysis/sfx-cc/selected/`. Superseded sources — do NOT reuse: the Moath Alherani pack (rejected 2026-12-06 as unlike the references) and the synthesized reference-measured rebuild set in `analysis/sfx-rebuild-20261206/` (rejected 2026-12-06; parameter-matching does not prove a sound is right). Earshot (code-generated, MIT) and Openverse CC0 remain fallbacks only. Measured level targets from the v20 audit still hold for placement/levels: ding ≈4 dB below impacts in peak and trimmed so it ends with its visual, whoosh peak on the cut (or 2–3 frames before), final mix true peak ≤ −1.0 dBTP. v22 fix to carry forward: typing, whoosh, impact, riser, and button-press were inaudible in v21 and had to be raised, and whoosh/riser peaks had to land on the cut, not before it. Check every cue's volume individually before sending — a stem-level "none inaudible" check does not establish perceived balance (v18 failed exactly there). Perceived balance is validated only by Z's ear on the locked v22 mix, not by measurements. Short WAVs sent as direct chat attachments show as 0 seconds for Z — audition files go through Filebin links or padded MP3s instead.

- Extra clip sources (Z, 2026-12-10): film/TV clips searchable by spoken phrase — yarn.co, playphrase.me, clip.cafe. Meme sounds — myinstants.com.

## Structure
1. Hook claim (0–3 s)
2. Proof or story beats, one idea per 6–10 s, each beat ends on a visual payoff (diagram state, number, or B-roll)
3. Recap line restating the hook in new words
4. CTA in final 4 s: one action only (comment keyword or save), shown as brand-orange #C2452D text block

## Reference measurements (study evidence, 11 reels)
| Reel | Duration | Shots | Median shot | Loudness | Speech coverage | Speech rate |
|---|---|---|---|---|---|---|
| DdEPZQSOsx2 | 91.3 s | 4 | 31.8 s | −14.3 LUFS | 93.7% | 3.71 w/s |
| DdbqIkHRphq | 123.6 s | 89 | 0.71 s | −14.2 LUFS | 92.2% | 3.25 w/s |
| De2xBaBzcg5 | 79.6 s | 39 | 1.97 s | −14.9 LUFS | 97.5% | 3.26 w/s |
| DfbDvB3J9zw | 79.4 s | 8 | 7.8 s | −14.2 LUFS | 92.1% | 3.19 w/s |
| DfiMiRsx3pn | 86.4 s | 30 | 2.67 s | −14.2 LUFS | 95.3% | 4.28 w/s |
| DgK9Ek5RrE2 | 60.0 s | 15 | 2.6 s | −14.5 LUFS | 95.0% | 3.60 w/s |
| DgSPX65RTjm | 74.3 s | 15 | 4.57 s | −14.5 LUFS | 94.6% | 3.57 w/s |
| DgUM076zYBX | 58.8 s | 1 | 58.8 s | −14.2 LUFS | 99.4% | 2.70 w/s |
| DgVbVwjgVOE | 66.8 s | 19 | 2.92 s | −14.6 LUFS | 94.6% | 4.02 w/s |
| DgXfcMGu50K | 74.9 s | 2 | 67.3 s | −14.2 LUFS | 91.0% | 3.41 w/s |
| DgPw4wtBu1b | 51.9 s | 18 | 2.6 s | −14.2 LUFS | 86.9% | 3.55 w/s |

Patterns taken as inspiration (values above are ours): hooks that state the whole claim inside 3 s; graphics that build step-by-step with the narration instead of appearing finished; one accent color per video; keyword-highlighted word-level captions; speech that never leaves dead air; section cards that reset attention every 10–15 s.

## Katalog style/motion/efek (lock, rename 2026-12-13)
Satu GIF grid: `analysis/katalog-style/KATALOG-SEMUA-small.gif`. Pemetaan: `analysis/katalog-style/KODE-BARU.md`.
Z tinggal sebut kode di video baru; Ayrin pakai style/motion kode itu.
- A1–A15 = 15 template lama (1A, 1F, 2D, 2L, 3E, 6E, 7D, 9E, 9H, 10C, 10D, 11B, 11C, 11D, 11F)
- B1–B9 = 9 kode @n8.shortcontent (B1=12A, B2=12B, B3=12C, B4=12E, B5=13A, B6=13B, B7=14A, B8=14B, B9=14C), semua LOCK 2026-12-11 s/d 2026-12-13
- C1–C9 = segmen draft-v24 S1–S9
Aturan motion (Z 2026-12-13): semua keyframe ease in-out; teks layar persis narasi; ikon hanya membesar saat highlight lalu mengecil, tanpa animasi lain, boleh overlap giliran; teks tanpa outline; orang natural nyatu background, jangan glitch; breakdown = gerakan yang mata lihat, bahasa awam.
- D1–D9 = bahan belajar @andy_feb (2026-12-16); D1 (gabungan D4+D5 lama, konten S5+S6) LOCK 2026-12-17 v14 — lock: `analysis/d4-recreate/D4-LOCK.gif`, `D4-LOCK-preview.mp4`, `d4-lock-render.py`. Spesifikasi final D4: raw asli sinkron suara/mulut; teks & inset rata kiri 60px (lebar 720), inset sudut siku tanpa drop shadow, safe area atas/bawah ditambah; ikon Flaticon asli dilihat pakai mata (bukan dari nama), accent teal diganti orange brand #C2452D, ukuran kecil tidak tumpang tindih, muncul pas kata kuncinya; di bawah dua ikon "nggak perlu kerja keras" (briefcase + dorong bola naik), pindah ke atas fade out berganti dua ikon "nggak perlu upgrade diri" (growth + buku) fade in dari bawah, scene selesai ikon di atas; scene pertama full frame overlay gradient gelap bawah; font pakem (Overused Grotesk SemiBold / Libre Caslon Condensed BoldItalic orange, tanpa outline), line spacing rapat. Kode D lain belum direcreate; Z pilih berikutnya. Detail di analysis/katalog-style/KODE-BARU.md
