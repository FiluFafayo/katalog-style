# Blueprint talkingheadreel

Resep lengkap per kode katalog, supaya agent lain bisa menerapkan style
tanpa nebak: dunia visual, layout/posisi/ukuran, teks+font+warna,
urutan animasi/movement/timing/easing, asset, audio/SFX, aturan jangan,
dan script render bila ada.

## Cara pakai untuk agent lain

1. Baca `../SKILL.md` dulu (pintu masuk), lalu `../README.md`,
   `../AGENTS.md`.
2. Pilih kode dari GIF katalog `../KATALOG-RAPI-small.gif` — satu kode
   per segmen, dipilih karena memperkuat narasi segmen itu.
3. Baca blueprint kode yang dipilih di folder ini, lalu `../style.md`
   (pakem; kalau konflik, isi style.md yang menang).
4. Jalankan script render di `../code/` bila kode itu punya script
   (17-24, 34). Kode tanpa script dibangun mengikuti blueprint + style.md.
5. Loloskan gerbang cek sebelum kirim (lihat `../SKILL.md`) dan
   bandingkan visualnya dengan GIF contoh di examples/ sebelum menyebut selesai.

Bagian blueprint yang tertulis "belum ditentukan" memang belum
ditetapkan. Jangan karang angka/detail pengganti; tanya pemilik.
Jangan ngide di luar koridor: ikuti format pakem
persis, label katalog tetap bar hitam + teks nomor putih.

## Indeks 34 kode

### 01–15 (belum ada script di repo)

01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 —
file `01.md` s.d. `15.md`.

### 16–24

16 (belum ada script di repo), 17, 18, 19, 20, 21, 22, 23, 24 — file
`16.md` s.d. `24.md`. Script 17-24 ada di `../code/`.

### 25–33 (belum ada script di repo)

25, 26, 27, 28, 29, 30, 31, 32, 33 — file `25.md` s.d. `33.md`.

### 34

34 (script `../code/style-34.py`) — file `34.md`.

## Mandiri untuk agent baru

Repo ini dirancang diberikan ke agent yang belum punya konteks apa pun:
mulai dari `../SKILL.md` (langkah clone sampai render dan cek hasil),
contoh visual tiap kode ada di `../examples/<KODE>.gif`. Eksekusi boleh
lebih oke dari contoh (render lebih bersih, movement lebih halus,
sinkronisasi lebih tepat, asset pendukung lebih sesuai narasi);
pakem format, layout, font, warna, dan teks narasi tidak diubah tanpa
izin pemilik. Rincian batas improvisasi ada di `../SKILL.md`.
