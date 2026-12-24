# Instruksi untuk agent yang memakai repo ini

Repo ini adalah katalog style/motion untuk video talking-head vertikal.
Tujuannya supaya agent lain bisa memilih kode style dan mengeksekusinya
tanpa menebak pakemnya.

## Urutan baca

1. `SKILL.md` — pintu masuk agent: kapan dipakai, cara memilih kode,
   menjalankan render, gerbang cek sebelum kirim.
2. `README.md` — isi repo dan mapping kode ke script.
3. `blueprints/README.md` + `blueprints/<nomor>.md` — resep lengkap per
   kode. Bagian "belum ditentukan" jangan dikarang.
4. `style.md` — pakem lengkap: font, warna brand orange #C2452D, aturan teks,
   motion, dan pakem per kode. Kalau ada konflik, pakem di style.md yang menang.
5. `CATALOG.md` — indeks 34 style bernomor 01-34.

## Aturan kerja (tidak boleh dilanggar)

- **Jangan ngide di luar koridor.** Ikuti format pakem persis apa adanya.
  Jangan ganti warna, bentuk, posisi, atau styling dengan alasan apa pun.
  Kalau ragu formatnya seperti apa, cek blueprint dan contoh visual di repo dulu.
  Label kode katalog tetap bar hitam + teks putih di atas tiap sel.
- Satu kode per pengerjaan. Bandingkan hasil render dengan GIF contoh
  kode itu di `examples/`, kedua-duanya benar-benar bergerak.
- Breakdown movement harus detail: perjalanan animasi/motion/camera,
  bukan cuma posisi akhir. Semua keyframe ease in-out.
- Teks di layar = narasi persis kata dan urutannya, sinkron dengan suara
  dan gerakan mulut, dari footage mentah — bukan dari video yang sudah
  diedit. Jangan karang label pengganti.
- Jangan gepengkan video orang demi muat kartu; yang berubah cropping-nya,
  proporsi badan tetap natural, ukuran natural menyatu background.
- Asset dari sumber yang disebut (mis. animated icon Flaticon) harus asset
  aslinya dari sumber itu, background dibuang sampai transparan — bukan
  gambar ulang mirip-mirip. Ikon dipilih dengan mata sesuai narasi,
  bukan dari nama file. Ikon gratis Flaticon wajib atribusi Magnific
  bila dipublish.
- Verifikasi seperti mata penonton sebelum mengirim: tonton visualnya,
  cek teks terbaca dan ejaannya benar, cek GIF benar-benar bergerak.
  Jangan klaim "selesai", "maksimal", atau "sinkron" tanpa bukti visual
  dan verdict pemilik.
- Script di `code/` memakai path repo-relatif (assets/, fonts/, output/); override root dengan env TALKINGHEADREEL_REPO.
  Jangan ubah logika motion-nya tanpa diminta.
