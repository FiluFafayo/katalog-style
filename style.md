# Style Guide — talkingheadreel

Pakem teknis katalog style/motion/efek video talking-head vertikal:
01-34. Semua nilai di bawah adalah spesifikasi
produksi katalog ini. Mapping kode ada di `CATALOG.md`; resep per kode
ada di `blueprints/<nomor>.md`. Kalau ada konflik, pakem di file ini yang
menang.

## Workflow gate (talking-head edits)
- Match each segment to its blueprint as a still first; render/animation only after the owner approves the stills.
- Approved still traits must not regress in later previews or renders.
- Every resend uses a distinct filename; verify the hash/frames of the actual file being sent, not an earlier version.
- Verify like a viewer before claiming done: watch/listen, check side angles, highlights really visible, SFX/BGM really audible. If a check cannot tell good from bad, hold and fix.
- SFX audit one by one before sending: every SFX starts on the frame its item appears, is not heard after that item is gone, and is not late. A track that is only clicks, or where only the checklist ding is audible, fails the audit.
- All on-screen text uses normal text rendering; never hand-draw text letter by letter.

## Canvas & Export
- Canvas: 1080×1920, 30 fps, H.264, yuv420p
- Export: CRF 18, preset slow, AAC 160 kbps, loudness −14.0 LUFS integrated, true peak −1.0 dBTP
- Safe zones: keep faces above y=300; keep subtitles between y=1280 and y=1600; keep all text at least 64 px from left/right edges
- Bottom safe area everywhere: raise insets/subtitles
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
- Basic bottom subtitles are karaoke-style: active word in brand orange #C2452D (segment 30 keeps its gold #FFE27A active word)
- Chunking: 2–4 words per caption block, segmented by sentence context, never splitting a phrase mid-thought; a long line may appear in two parts instead of all at once
- Timing: block appears on the first word's start time, leaves on the last word's end time; minimum display 0.45 s
- Font: bold sans, 58 px at 1080×1920, line height 1.15, max 2 lines, max 22 characters per line
- Colors: white #FFFFFF text, black outline 6 px; exactly one keyword per block in brand orange #C2452D. No drop shadows
- Keyword emphasis: accent word scales 100% → 108% over 4 frames as it is spoken
- Position: centered, baseline block centered at y=1420; never cover the speaker's mouth or hands; do not duplicate big on-screen text with subtitles
- Numbers and units always written as digits (e.g. "5 juta", "30 hari")

## Graphics & Diagrams
- Base accent: brand orange #C2452D, plus white and black. Gold #FFE27A is not a brand colour; keep it only inside segments that already use it (30 karaoke highlight)
- Text stays off the face unless the approved segment explicitly places it there
- Diagrams build one element per spoken noun: line draws in 8 frames, node pops with 4-frame overshoot (scale 0 → 110% → 100%)
- Cards: white card, 24 px corner radius, black text 44 px; card slides up 40 px over 6 frames. Generator-made fake cards carry relevant content only
- Price/number cards: when narration names a price or quantity, show the item alone on a clean background with the number at 120 px above it; hold 1.4–1.8 s per item, hard cut between items
- Section cards: full-screen black, section title in brand orange #C2452D 96 px, hold 1.6 s, then hard cut back to speaker
- When a diagram needs the full frame, shrink speaker to a rounded-corner inset 360×640 at bottom-right, 48 px margin
- Every graphic must be informative and readable: real labels, correct spelling, no decorative filler text

## Spesifikasi style 25–33
- 25: Neue Soviet big text + Libre Caslon Condensed Italic small serif, centered, stronger glow
- 26: Overused Grotesk Light lowercase, five lines, randomized positions, face clear, lines 4+ below face; narration complete; video pop-in animation at the start; typing SFX clear and full, not thin; the five lines type character-by-character with a cursor
- 27: full collage, generated chroma-keyed assets, square 1:1 talking-head box centered, smaller oval grid mask with wide blurred edge on white; subtitle in two parts; yellow spike stays random with long legs (seeded, not a regular star); each icon element around the inset gets its SFX on its own popup frame
- 28: Overused Grotesk SemiBold giant #C2452D text behind person, tight line height, square JPG word memes inline with text lines, background unblurred, front layer registered over background; text and meme appear together per line only (never memes bunched at the end), with a mouse click on each line's appearance frame
- 29: no black-and-white slow-motion and no sticker memes; subtitle-only effect split into two phrases left and right of the speaker — left "tinggal diem aja", right "tiap waktu" (not a 3-words/1-word split) — in plain Overused Grotesk Light with no background pill
- 30: notes window made directly with the web generator (Brainrot Fake Notes); relevant content only, smaller/raised for bottom safe area, checkmark animation synced to karaoke with gold active word; the checklist SFX sounds exactly on the frame the checkmark appears
- 31: split two scenes — white bg fitted #C2452D text above/below landscape inset; then full text #C2452D/white flipped, no inset; mouse click on each text appearance
- 32: white bg stacked #C2452D "KARENA APA?", tight spacing/line height, P–A manually tucked (renderer kerning only); mouse click on each text appearance; inset is playing video in a fixed position — anteng, not shifting and not frozen
- 33: white bg black text top-left, tight line height, tighter face crop; inset is playing video in a fixed position — anteng, not shifting and not frozen

## Color & Camera
- Low-saturation grade: saturation −15%, contrast +8%, highlights protected; skin tones stay natural
- Backgrounds: clean dark or clean light, never busy; one practical light source visible max
- Speaker framing: chest-up, eyes at upper-third line (y≈640), slight headroom 120 px
- B-roll inserts: 0.8–2.0 s each, always matched to the exact spoken word they illustrate

## Audio
- Voice first: isolate the voice (spectral gating), filter 70 Hz–12 kHz, lift presence slightly, loudnorm to ≈−14.5 LUFS, true peak −1.0 dBTP; measure pause-noise reduction before sending (pause noise ≈ −37 dB RMS after isolation). Fallback light chain: highpass 80 Hz, afftdn nf=-42/nr=6; no aggressive denoise that eats the quiet voice
- Speech rate target after cuts: 3.2–3.8 words/second; speech coverage ≥ 92% of runtime (no dead air)
- Music bed: instrumental only, −32 LUFS under voice, duck −4 dB while speaking, fade out over last 1.0 s. No bubble/pop bed that reads as background music
- SFX throughout, each really audible and varied by role — never a click-only track and never sparse at transitions/appearances: fuller typing, mouse click per text-line appearance (28/31/32), ding exactly on checkmark frames (30), whoosh on scene transitions.
- SFX library (free CC sources — EditClips + TikTokSFX, free for commercial use): impact = impact-tiktok.mp3, ding = ding-tiktok.mp3, riser = riser-editclips.wav, pop = pop-editclips.wav, typing = typing-editclips.wav, whoosh = whoosh-tiktok.mp3, click = button-press.mp3. Do not substitute synthesized parameter-matched guesses for this library; matching duration/spectrum/level does not establish that a sound is right.
- SFX levels/placement: ding ≈4 dB below impacts in peak, trimmed to a ~0.3 s decay so it ends with its visual; whoosh peak on the cut (or 2–3 frames before); riser peak lands on the cut, not before it; final mix true peak ≤ −1.0 dBTP, loudness ≈ −15.5 LUFS before final loudnorm. Typing, whoosh, impact, riser, and button-press must be raised until clearly audible. Check every cue's volume individually before sending — a stem-level "none inaudible" check does not establish perceived balance; perceived balance is validated by listening, not by measurements alone.
- Extra clip sources: film/TV clips searchable by spoken phrase — yarn.co, playphrase.me, clip.cafe. Meme sounds — myinstants.com.

## Structure
1. Hook claim (0–3 s)
2. Proof or story beats, one idea per 6–10 s, each beat ends on a visual payoff (diagram state, number, or B-roll)
3. Recap line restating the hook in new words
4. CTA in final 4 s: one action only (comment keyword or save), shown as brand-orange #C2452D text block

## Pola umum
Hooks state the whole claim inside 3 s; graphics build step-by-step with the narration instead of appearing finished; one accent color per video; keyword-highlighted word-level captions; speech never leaves dead air; section cards reset attention every 10–15 s.

## Katalog 01–34 — mapping kode di `CATALOG.md`, resep per kode di `blueprints/<nomor>.md`, label kode di GIF katalog: bar hitam di atas tiap sel, teks kode putih.
- Aturan motion: semua keyframe ease in-out; teks layar persis narasi kata dan urutannya, sinkron suara/mulut dari footage mentah; ikon hanya membesar saat highlight lalu mengecil, tanpa animasi lain, boleh overlap giliran; teks tanpa outline; orang natural menyatu background, jangan glitch, jangan gepengkan video (yang berubah cropping-nya); breakdown = perjalanan gerakan yang mata lihat, bahasa awam.
- 34: dunia putih diagram tukar posisi + balik speaker keyword raksasa, konten dua segmen sinkron suara/mulut; script `code/style-34.py`. Spesifikasi: teks & inset rata kiri 60px (lebar 720), inset sudut siku tanpa drop shadow, safe area atas/bawah ditambah; ikon Flaticon dilihat pakai mata (bukan dari nama), accent orange brand #C2452D, ukuran kecil tidak tumpang tindih, muncul pas kata kuncinya; di bawah dua ikon "nggak perlu kerja keras" (briefcase + dorong bola naik), pindah ke atas fade out berganti dua ikon "nggak perlu upgrade diri" (growth + buku) fade in dari bawah, scene selesai ikon di atas; scene pertama full frame overlay gradient gelap bawah; font pakem (Overused Grotesk SemiBold / Libre Caslon Condensed BoldItalic orange, tanpa outline), line spacing rapat. Ikon Flaticon gratis wajib atribusi ke Magnific bila dipublish (lihat `ATTRIBUTION.md`).
