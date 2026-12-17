# Instruksi untuk agent yang memakai repo ini

Repo ini adalah katalog style/motion untuk video talking-head vertikal.
Tujuannya supaya agent lain bisa memilih kode style dan mengeksekusinya
tanpa menebak pakemnya.

## Urutan baca

1. `README.md` — isi repo dan mapping kode ke script.
2. `style.md` — pakem lengkap: font, warna brand orange #C2452D, aturan teks,
   motion, dan lock per kode. Kalau ada konflik, lock di style.md yang menang.
3. `KODE-BARU.md` — mapping A/B/C/D ke kode asal.
4. `docs/BREAKDOWN.md` — breakdown movement bahan D.

## Aturan kerja (tidak boleh dilanggar)

- **Jangan ngide di luar koridor.** Ikuti format/referensi yang sudah pakem
  persis apa adanya. Jangan ganti warna, bentuk, posisi, atau styling dengan
  alasan apa pun. Kalau ragu format sebelumnya seperti apa, cek file lama dulu.
  Label kode katalog tetap bar hitam + teks putih di atas tiap sel.
- Satu kode per pengerjaan. Referensi di kiri, hasil recreate di kanan,
  dalam satu GIF side-by-side yang kedua sisinya benar-benar bergerak.
- Breakdown movement harus detail: perjalanan animasi/motion/camera,
  bukan cuma posisi akhir. Semua keyframe ease in-out.
- Teks di layar = narasi persis kata dan urutannya, sinkron dengan suara
  dan gerakan mulut, dari footage raw asli — bukan dari video yang sudah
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
  Jangan klaim "lock", "maksimal", atau "sinkron" tanpa bukti visual
  dan verdict pemilik.
- Script di `code/` memakai path repo-relatif (assets/, fonts/, output/); override root dengan env KATALOG_REPO.
  Jangan ubah logika motion-nya tanpa diminta.
