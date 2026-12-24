---
name: talkingheadreel
description: Katalog style/motion/efek video talking-head vertikal (01-34) dengan blueprint per kode dan script render. Pakai saat diminta mengedit video talking-head memakai kode style dari katalog ini, menerapkan style dari katalog, atau memilih style untuk segmen narasi.
---

# talkingheadreel

Katalog style/motion/efek untuk video talking-head vertikal 720x1280:
01-34.

## Kapan skill ini dipakai

- Pemilik meminta edit video talking-head dengan menyebut kode
  katalog (mis. "pakai 24", "edit pakai styleku").
- Agent perlu memilih style untuk satu segmen narasi dari katalog ini.
- Agent perlu menjalankan script render kode katalog.

Di luar itu (video bukan talking-head, style di luar katalog), skill ini
tidak mengatur; jangan paksakan kode katalog ke konteks lain.

## Urutan baca (wajib, berurutan)

1. `README.md` — isi repo, mapping kode ke script, dependency.
2. `AGENTS.md` — aturan kerja yang tidak boleh dilanggar.
3. `blueprints/README.md` — indeks 34 kode dan cara memilih blueprint.
4. `blueprints/<nomor>.md` — blueprint kode yang dipilih: dunia visual,
   layout/posisi/ukuran, teks+font+warna, urutan animasi/movement/
   timing/easing, asset, audio/SFX, aturan jangan, script render.
5. `style.md` — pakem lengkap. Kalau ada konflik, pakem di `style.md`
   yang menang atas blueprint.

Jangan mulai render sebelum kelimanya dibaca untuk kode yang dikerjakan.
Bagian blueprint yang tertulis "belum ditentukan" memang belum
ditetapkan — jangan karang angka atau detail pengganti; tanya pemilik.

## Cara memilih kode

- Satu kode per pengerjaan/segmen. Jangan campur dua kode dalam satu
  segmen kecuali pemilik yang meminta penggabungan (34 sendiri
  menggabungkan dua segmen dalam satu kode).
- Pilih kode karena memperkuat narasi segmen itu, bukan asal keren atau
  asal beda. Tiap segmen ganti kode/dunia visual, satu ide bersih per
  segmen, jangan terasa slide/PPT, jangan ulang satu layout teks+inset.
- Lihat GIF katalog `KATALOG-RAPI-small.gif` (label kode: bar hitam di
  atas tiap sel, teks kode putih — jangan ganti format label itu), lalu
  baca blueprint kode kandidat sebelum memutuskan.
- Pakem kode katalog tidak diubah kecuali pemilik yang mengubah.

## Cara menjalankan script render

Script tersedia di `code/` untuk 17-24 dan 34 (tabel lengkap di
`README.md`). 01-15, 16, dan 25-33 belum punya script di repo ini;
untuk kode itu blueprint adalah resepnya, render dibangun mengikuti
blueprint + `style.md`.

- Dependency: Python 3, Pillow, NumPy (`pip install -r requirements.txt`);
  ffmpeg hanya untuk `code/style-18.py`.
- Semua script memakai path repo-relatif dari lokasi file script-nya
  (`assets/`, `fonts/`, hasil ke `output/`), jadi bisa langsung
  dijalankan dari clone baru, misalnya `python3 code/style-20.py`.
  Root repo bisa dioverride dengan env `TALKINGHEADREEL_REPO`.
- Input render (asset dan font) sudah disertakan di `assets/` dan
  `fonts/`. Font: Overused Grotesk, Libre Caslon Condensed BoldItalic,
  Neue Soviet.
- Jangan ubah logika motion script tanpa diminta pemilik.
- Ikon animated Flaticon wajib atribusi ke Magnific bila hasil render
  dipublish; lihat `ATTRIBUTION.md`.

## Gerbang cek sebelum kirim (aturan tetap)

Tiap render sebelum dikirim ke pemilik wajib lolos cek otomatis ini.
Gagal satu saja = jangan kirim, perbaiki dulu:

1. File benar-benar berubah dari versi sebelumnya (hash beda).
2. Audio tidak pelan.
3. Tidak ada jeda diam panjang.
4. Tidak ada frame hitam.
5. Resolusi vertikal 9:16.

Di atas gerbang itu, verifikasi seperti mata penonton: tonton visualnya
utuh, dengar audionya, cek teks terbaca dan ejaannya benar, bandingkan hasil render dengan GIF contoh kode itu di `examples/`
kedua-duanya benar-benar bergerak. Jangan klaim "selesai", "maksimal", atau "sinkron" tanpa bukti
visual dan verdict pemilik. "Ok" pemilik atas still bukan berarti
setuju; dia menilai dari render.

## Aturan jangan ngide di luar koridor

- Ikuti format pakem persis apa adanya. Jangan
  ganti warna, bentuk, posisi, atau styling dengan alasan apa pun
  ("biar..."). Kalau ragu formatnya seperti apa, cek blueprint dan
  contoh visual di repo dulu, jangan karang.
- Breakdown movement harus detail: perjalanan animasi/motion/camera,
  bukan cuma posisi akhir. Semua keyframe ease in-out.
- Teks di layar = narasi persis kata dan urutannya, sinkron dengan suara
  dan gerakan mulut, dari footage mentah — bukan dari video yang sudah
  diedit. Jangan karang label pengganti.
- Jangan gepengkan video orang demi muat kartu; yang berubah
  cropping-nya, proporsi badan tetap natural, ukuran natural menyatu
  background.
- Asset dari sumber yang disebut (mis. animated icon Flaticon) harus
  asset aslinya dari sumber itu, background dibuang sampai transparan —
  bukan gambar ulang mirip-mirip. Ikon dipilih dengan mata sesuai
  narasi, bukan dari nama file; ikon berfungsi memperkuat narasi, bukan
  bikin bingung.
- Brand orange #C2452D; font hanya Overused Grotesk, Libre Caslon,
  Neue Soviet sesuai pakem di `style.md`. Tanpa outline dan tanpa drop
  shadow kecuali blueprint/pakem kode itu menyebut sebaliknya.

## Dari clone sampai hasil (agent baru, tanpa konteks lain)

1. Clone repo ini, masuk foldernya, `pip install -r requirements.txt`
   (Python 3 + Pillow + NumPy; ffmpeg bila script kode terpilih membutuhkannya).
2. Baca berurutan: `README.md`, `AGENTS.md`, file ini,
   `blueprints/README.md`, blueprint kode terpilih, `style.md`.
3. Lihat contoh visual kode terpilih di `examples/<nomor>.gif`
   (katalog utuh: `examples/katalog.gif`).
4. Siapkan input: footage talking-head vertikal + narasi/teks persis
   kata per kata. Asset dan font bawaan ada di `assets/` dan `fonts/`.
5. Render: jalankan script di `code/` untuk kode yang punya script
   (17-24, 34), atau bangun render mengikuti blueprint + `style.md`
   untuk kode tanpa script (01-15, 16, 25-33). Hasil ke `output/`.
6. Cek hasil: gerbang cek sebelum kirim di atas + bandingkan visual
   dengan `examples/<nomor>.gif` dan blueprint (layout, movement,
   timing, teks terbaca). Perbaiki sampai lolos, baru serahkan.

## Ruang improvisasi yang diizinkan

Tujuan katalog ini: agent yang memakainya boleh menghasilkan eksekusi
yang lebih oke dari contoh, selama pakemnya utuh.

Boleh diimprovisasi (eksekusi):
- Kualitas render: resolusi/fps lebih tinggi, anti-aliasing, encoding
  lebih bersih, selama rasio 9:16 dan proporsi natural terjaga.
- Kehalusan movement: easing in-out yang lebih halus, timing yang
  lebih sinkron ke suara/mulut, transisi yang lebih rapi.
- Pilihan asset pendukung yang lebih sesuai narasi (ikon/figur),
  dilihat dengan mata, dari sumber aslinya, atribusi dipenuhi.
- Perbaikan cacat contoh (audio pelan, jeda diam, teks tak terbaca)
  tanpa mengubah desainnya.
- Kode tanpa script: bangun implementasi sendiri mengikuti blueprint;
  boleh lebih rapi/cepat dari contoh selama hasil visualnya setia.

Tidak boleh diubah tanpa izin pemilik (pakem):
- Format katalog dan label kode (bar hitam + teks kode putih, grid
  seragam), penamaan kode 01-15/16-24/25-33/34.
- Dunia visual, layout, posisi/ukuran relatif, font, dan warna brand
  #C2452D per blueprint + `style.md`.
- Teks narasi persis kata dan urutannya; jangan karang label.
- Menggabung/mencampur dua kode dalam satu segmen, atau menambah
  elemen dekoratif di luar blueprint, tanpa diminta pemilik.
- Bagian blueprint bertuliskan "belum ditentukan": jangan karang
  angka; pakai contoh visual `examples/` sebagai acuan gerak, dan
  tandai pilihanmu sebagai keputusan eksekusi, bukan pakem.
