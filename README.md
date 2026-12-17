# Katalog Style

Katalog style/motion/efek untuk video talking-head vertikal 720x1280:
A1-A15 (template lama), B1-B9 (@n8.shortcontent, semua lock),
C1-C9 (segmen draft), D1 (gabungan D4+D5 lama dari @andy_feb, lock).

![Katalog](KATALOG-RAPI-small.gif)

Label kode di katalog: bar hitam di atas tiap sel, teks kode putih.
Jangan ganti format label itu.

## Cara pakai untuk agent

1. Baca `AGENTS.md` dulu, lalu `style.md` (pakem), lalu `KODE-BARU.md` (mapping kode).
2. Pilih kode dari GIF katalog. Satu kode per pengerjaan, referensi di kiri, hasil di kanan.
3. Script render yang tersedia ada di `code/` (10 script, lihat tabel di bawah).
4. Input render (asset dan font) sudah disertakan di repo ini di `assets/`
   dan `fonts/`. Semua script memakai path repo-relatif dari lokasi file
   script-nya, jadi bisa langsung dijalankan dari clone baru, misalnya
   `python3 code/13a-lock-render.py`. Hasil render ditulis ke `output/`
   (folder ini diabaikan git, lihat `.gitignore`). Root repo bisa dioverride
   dengan env `KATALOG_REPO` bila perlu.
5. Verifikasi hasil secara visual (GIF side-by-side yang benar-benar bergerak)
   sebelum menyebutnya selesai atau lock. Lock hanya atas verdict pemilik.

## Script yang tersedia

Input di kolom ketiga sudah ada di repo ini (di `assets/` / `fonts/`),
kecuali yang disebut sebagai dependency luar.

| Kode katalog | Script | Input (di repo) + dependency luar |
| --- | --- | --- |
| B2 (=12B) | `code/12b-lock-render.py` | `assets/12b-7/person-1..7.png`, `assets/12b-ref/ref*.jpg`, `fonts/` |
| B3 (=12C) | `code/12c-lock-render.py` | `assets/12c/typing.mp4`, `reading.mp4`, `silhouette2.mp4`, `assets/12c-frames/f*.jpg`, `fonts/`; luar: ffmpeg |
| B4 (=12E) | `code/12e-lock-render.py` | `assets/12e/asset001..051.jpg`, `fonts/` |
| B5 (=13A) | `code/13a-lock-render.py` | `assets/13a-zframes/mov-clean/` + `assets/13a-zframes/masks/`, `fonts/` |
| B6 (=13B) | `code/13b-lock-render.py` | `assets/13b-masks3/a001..047.png`, `fonts/` |
| B7 (=14A) | `code/14a-lock-render.py` | `assets/13a-zframes/mov-clean/` + `assets/13a-zframes/masks/`, `fonts/` |
| B8 (=14B) | `code/14b-lock-render.py` | `assets/13b-masks3/a001..047.png`, `fonts/` |
| B9 (=14C) | `code/14c-lock-render.py` | `assets/13a-zframes/mov-clean/` + `assets/13a-zframes/masks/`, `fonts/` |
| D1 | `code/d1-render.py` | `assets/d1-frames/f*.jpg`, `assets/icons/*.gif`, `fonts/` |
| D1 (file lama D4) | `code/d4-lock-render.py` | sama persis dengan `code/d1-render.py` (file identik, nama lama sebelum kode katalog D1); input sama, output sama ke `output/d1/` |

A1-A15, B1 (=12A), dan C1-C9 belum punya script di repo ini; yang tersedia
baru katalog visual dan pakemnya di `style.md`.

## Dependency

- Python 3, Pillow, NumPy (`pip install -r requirements.txt`)
- ffmpeg (hanya untuk `code/12c-lock-render.py`, yang mengekstrak frame
  dari video di `assets/12c/`)
- Font disertakan di `fonts/`: Overused Grotesk (Bold, Medium, Roman,
  SemiBold, Light), Libre Caslon Condensed BoldItalic, Neue Soviet

## Atribusi

Ikon animated dari Flaticon (gratis) wajib atribusi ke Magnific bila hasil
render dipublish. Lihat `ATTRIBUTION.md`.
