# Rangkuman EAS Realitas X / Extended Reality (Kuis 4–5 + W14)

Bahan belajar EAS mata kuliah Extended Reality (course GIGA-XR, minggu 9–14).
Materinya disusun **per kuis**, bukan per minggu. Setiap PDF berisi materi yang dibutuhkan
untuk kuis itu, lalu semua soal Kahoot-nya beserta pembahasan.

Versi online: **<https://fatihkuliah.github.io/xr_materi_eas/>** (latihan Kahoot dan semua PDF).

Sumber: halaman course <https://giga-xr.github.io/course/> (W09–W14), slide dari kelas, dan hasil
Kahoot Quiz 4 dan Quiz 5.

## Cara menjalankan web latihan (ala Kahoot) di laptop

Butuh Python 3.

```sh
cd latihan-kahoot
python3 -m http.server 8000
```

Lalu buka **<http://localhost:8000>**, pilih kuis, dan klik **Mulai**. Matikan server dengan `Ctrl+C`.

> Di Windows, pakai `python` atau `py` kalau `python3` tidak dikenali.
> Kalau `index.html` dibuka langsung (double-click), daftar kuis tidak muncul otomatis. Pilih file
> `latihan-kahoot/soal/*.json` lewat tombol file di halaman awal.

## Mulai dari sini

| File | Materi | Kuis | Rata-rata kelas |
|---|---|---|---|
| [`kuis4.pdf`](rangkuman/pdf/kuis4.pdf) | Camera tracking (feature, RANSAC, SLAM, IMU), six capture rules, Capture Plan, frame budget, mesh vs NeRF vs Gaussian splat, generated asset, licence & provenance, decimate vs retopology | Quiz 4 (W09–W11) | 72,7% |
| [`kuis5.pdf`](rangkuman/pdf/kuis5.pdf) | Render budget di headset, OVR Metrics Tool, CPU vs GPU bound, worst view, foveation, empat lever, split/cloud rendering, tiga cue telinga, HRTF, world/head-locked/ambisonic, voice loop, turn budget, Voice Spec | Quiz 5 (W12–W13) | 65,1% |
| [`tambahan-w14.pdf`](rangkuman/pdf/tambahan-w14.pdf) | Empat drawer (who, task, measure, compared with), tiga kasus nyata, SUS, IPQ, SSQ, within vs between, pilot, task card, pelaporan | belum ada kuis | – |

Isi setiap PDF kuis:

1. **Kotak inti**: ide utama dalam 2–3 kalimat.
2. **Materi**: urut dari konsep dasar ke yang dipakai di soal, dengan tabel dan contoh dari kuliah.
3. **Ringkas sebelum ujian**: poin-poin untuk dibaca ulang terakhir.
4. **Soal kuis + pembahasan**: pilihan ditulis polos. Kunci ada di kotak abu-abu di bawah soal, berisi
   alasan dan, untuk soal yang sering salah, kenapa pilihan populer itu salah. Label merah = kurang dari
   75% kelas menjawab benar.

### Cara belajar yang disarankan

1. Kuis 5 dulu (rata-rata paling rendah). Perhatikan soal multi-select: lever yang menghemat frame time,
   distance cue, dan bukti angka di laporan.
2. Kuis 4: fokus ke RANSAC, loop closing, IMU vs kamera, frame time per Hz, viewing region, dan ratio.
3. W14 terakhir, karena belum pernah keluar di kuis (hafalkan cara hitung SUS, IPQ, SSQ).
4. Latihan di web Kahoot. Pakai filter "sering salah" untuk soal asli yang di bawah 75%.

## Latihan ala Kahoot

Folder [`latihan-kahoot/`](latihan-kahoot/) berisi simulasi Kahoot dengan **196 soal** (50 asli + 146 latihan
baru). Fiturnya: timer 30 detik, pause, skip, pilih soal, pembahasan, dan musik. Detailnya ada di
[README-nya](latihan-kahoot/README.md).

| File | Kahoot asli | Latihan baru | Total |
|---|---|---|---|
| `soal/kuis4.json` | 25 | 56 | 81 |
| `soal/kuis5.json` | 25 | 50 | 75 |
| `soal/w14.json` | – | 40 | 40 |

## Struktur folder

```
EAS_XR/
├── README.md
├── index.html               halaman depan GitHub Pages
├── latihan-kahoot/          simulasi Kahoot (index.html + soal/*.json)
├── rangkuman/
│   ├── pdf/                 hasil jadi, baca ini
│   └── tex/                 source LaTeX (gaya.sty, kuis4.tex, kuis5.tex, tambahan-w14.tex, soal/)
├── kuis/data/               ringkasan-kuis.json (hasil ekstraksi Kahoot, tanpa nama pemain)
├── materi/
│   ├── web/                 halaman course W09–W14 hasil scraping (Markdown)
│   └── slide/               slide dari kelas
└── scripts/                 scraping, ekstraksi, dan generator soal LaTeX
```

## Build ulang

```sh
# 1. (opsional) generate ulang soal LaTeX dari data + pembahasan di scripts/alasan.py
python3 scripts/gen_tex.py

# 2. compile PDF (butuh TeX Live: XCharter, sourcesanspro, tcolorbox, tikz, hyphenat)
cd rangkuman/tex
for f in kuis4 kuis5 tambahan-w14; do latexmk -pdf -interaction=nonstopmode -outdir=build $f.tex; done
cp build/*.pdf ../pdf/

# 3. (opsional) generate ulang soal web
cd ../../latihan-kahoot && python3 buat_soal.py && python3 cek_soal.py soal/*.json
```

| Script | Fungsi |
|---|---|
| `scripts/extract.py` | baca `*Results.xlsx` Kahoot → `kuis/data/ringkasan-kuis.json` (butuh `openpyxl`) |
| `scripts/gen_tex.py` | JSON + `alasan.py` → `rangkuman/tex/soal/*.tex` |
| `scripts/scrape.mjs` | scraping halaman course dengan headless Chrome (`puppeteer-core`, `turndown`): `node scripts/scrape.mjs materi/web w09-where-is-the-camera` |

## Catatan

- **Hanya ada Quiz 4 dan Quiz 5** untuk materi W09–W14. Quiz 4 dimainkan di W12 (materi W09–11), Quiz 5
  di W14 (materi W12–13). W14 belum dikuiskan.
- **File Excel tidak di-upload.** Hasil Kahoot (`*.xlsx`) berisi nama pemain dan file nilai berisi
  NRP/nama, jadi dua-duanya ada di `.gitignore`. Yang di-upload hanya `ringkasan-kuis.json` (angka saja).
- **Kuis 4 no. 12** (header PLY `element vertex`) tidak dibahas di halaman web maupun slide. Pembahasannya
  diambil dari kunci Kahoot.
- **Slide 14a menulis SUS "0 to 100%"**, padahal web menegaskan SUS bukan persen. Rangkuman mengikuti web.
- Angka Team X, Hijau Keputih, Tirta, dan klaim "4.3 out of 5" adalah contoh **fiktif** dari kuliah.
- Bahasa: Indonesia, istilah teknis tetap bahasa Inggris seperti di kuliah. Soal web memakai bahasa Inggris,
  pembahasannya bahasa Indonesia.
