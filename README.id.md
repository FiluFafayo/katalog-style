<div align="center">

[English](README.md) | **Bahasa Indonesia**

<h1>talkingheadreel</h1>

<p><b>34 gaya edit talking-head. Satu katalog. Blueprint buat tiap gaya.<br>Kasih repo ini ke AI agent-mu, biar dia yang ngedit.</b></p>

<p>Gaya, motion, dan efek buat video vertikal 720×1280.<br>Tiap gaya ada blueprint tertulis dan contoh visualnya. Sembilan gaya punya script render yang langsung jalan.</p>

[![Stars](https://img.shields.io/github/stars/FiluFafayo/talkingheadreel?style=flat&color=C2452D)](https://github.com/FiluFafayo/talkingheadreel/stargazers)
[![Forks](https://img.shields.io/github/forks/FiluFafayo/talkingheadreel?style=flat&color=black)](https://github.com/FiluFafayo/talkingheadreel/forks)
[![Styles](https://img.shields.io/badge/styles-34-black?style=flat)](#katalog)
[![Blueprints](https://img.shields.io/badge/blueprints-34-C2452D?style=flat)](blueprints/README.md)
[![Python](https://img.shields.io/badge/python-3-black?style=flat&logo=python&logoColor=white)](requirements.txt)
[![FFmpeg](https://img.shields.io/badge/ffmpeg-required-black?style=flat&logo=ffmpeg&logoColor=white)](#kebutuhan)
[![Agent skill](https://img.shields.io/badge/agent-SKILL.md-black?style=flat)](SKILL.md)

<img src="KATALOG-RAPI-small.gif" width="100%" alt="Grid 34 gaya edit talking-head vertikal, nomor 01 sampai 34, semua sel bergerak, label bar hitam teks putih di atas tiap sel.">

<sub>Style 01–34. Label nomornya jangan diganti: bar hitam, teks putih.</sub>

</div>

## Kasih ke agent-mu

Repo ini dibuat buat dipakai agent lain, bukan buat arsip. Bilang saja ke agent-mu:

```text
pakai https://github.com/FiluFafayo/talkingheadreel
edit video ini pakai style 34
```

Agent membaca [`SKILL.md`](SKILL.md), memilih nomor dari katalog, membuka blueprint gaya itu di [`blueprints/`](blueprints/README.md), me-render, lalu mengecek hasilnya sebelum menyerahkan ke kamu. Blueprint-nya cukup rinci buat dieksekusi agent lain sendiri. Hasilnya bisa saja lebih oke.

## Isinya

| | |
|---|---|
| **34 gaya, satu pakem** | Semua nomor memakai font yang sama, oranye brand `#C2452D` yang sama, safe area dan easing yang sama. Gaya boleh berganti antar segmen, videonya tetap terasa satu. |
| **Blueprint, bukan tebakan** | Tiap gaya ditulis dunia visualnya, layout, posisi dan ukuran, teks dan font, urutan animasi dan movement, timing, easing, asset, audio, dan hal yang jangan dilakukan. Bagian yang belum ditentukan ditulis apa adanya, tidak dikarang. |
| **Contoh visual tiap gaya** | [`examples/`](examples/README.md) berisi GIF untuk 34 gaya. Agent membandingkan hasil render-nya dengan contoh, bukan mengira-ngira dari ingatan. |
| **Script yang benar-benar jalan** | Sembilan script render di [`code/`](code/), sudah diuji dari clone bersih. Asset dan font ikut di dalam repo. |
| **Dicek sebelum dikirim** | Hasil wajib lolos gerbang cek: file berubah, audio tidak pelan, tidak ada jeda diam panjang, tidak ada frame hitam, vertikal 9:16. Cacat ketangkap mesin, bukan matamu. |

## Katalog

Style bernomor 01–34, satu sistem. Indeks lengkapnya di [`CATALOG.md`](CATALOG.md), blueprint-nya di [`blueprints/`](blueprints/README.md), contohnya di [`examples/`](examples/README.md).

Style 17–24 dan 34 punya script render. Sisanya diimplementasikan agent dari blueprint-nya.

## Jalankan sendiri

```bash
git clone https://github.com/FiluFafayo/talkingheadreel
cd talkingheadreel
pip install -r requirements.txt
python3 code/style-34.py
```

Hasil render masuk ke `output/`. Script yang tersedia:

| Style | Script | Input di repo |
|---|---|---|
| 17 | `code/style-17.py` | `assets/style-17-people/`, `fonts/` |
| 18 | `code/style-18.py` | `assets/style-18/`, `fonts/` |
| 19 | `code/style-19.py` | `assets/style-19/`, `fonts/` |
| 20 | `code/style-20.py` | `assets/speaker-frames/`, `fonts/` |
| 21 | `code/style-21.py` | `assets/figure-masks/`, `fonts/` |
| 22 | `code/style-22.py` | `assets/speaker-frames/`, `fonts/` |
| 23 | `code/style-23.py` | `assets/figure-masks/`, `fonts/` |
| 24 | `code/style-24.py` | `assets/speaker-frames/`, `fonts/` |
| 34 | `code/style-34.py` | `assets/style-34-frames/`, `assets/icons/`, `fonts/` |

## Kebutuhan

| Tool | Buat |
|---|---|
| Python 3, Pillow, NumPy | Semua script render |
| FFmpeg | Ekstrak frame video dan cek hasil |

Font sudah ada di `fonts/`: Overused Grotesk, Libre Caslon Condensed BoldItalic, Neue Soviet.

## Struktur repo

```text
SKILL.md        titik mulai agent: urutan baca, cara pilih gaya, render, gerbang cek
CATALOG.md      indeks 34 gaya
blueprints/     satu file blueprint per gaya
examples/       satu contoh visual per gaya
code/           script render yang langsung jalan
assets/         frame, mask, ikon, video pendukung
fonts/          font pakem
style.md        pakem umum: warna, font, safe area, motion
AGENTS.md       aturan kerja buat agent
```

## Atribusi

Ikon animated-nya dari Flaticon gratis. Kalau hasil render dipublish, wajib atribusi ke Magnific. Lihat [`ATTRIBUTION.md`](ATTRIBUTION.md).
