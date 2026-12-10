# Latihan Kuis ala Kahoot

Simulasi Kahoot untuk latihan Kuis 4, Kuis 5, dan materi W14 (Extended Reality): timer 30 detik, skor dan streak dihitung seperti Kahoot,
lalu pembahasan muncul setelah setiap soal.

## Cara pakai

```sh
cd latihan-kahoot
python3 -m http.server 8000
```

Lalu buka <http://localhost:8000>. Kalau `index.html` dibuka langsung tanpa server, browser tidak bisa
memuat daftar kuis otomatis. Pilih file JSON lewat tombol file di halaman awal.

| Tombol | Fungsi |
|---|---|
| `1`–`4` atau klik | jawab |
| `Space` / ❚❚ | pause (timer berhenti) |
| `S` / Skip | lewati soal |
| `G` / ☰ | daftar soal, lompat ke nomor mana saja |
| `Enter` | lanjut ke soal berikutnya |
| `M` / 🔊 | musik on/off |

Pilihan di menu awal: tampilkan semua soal, hanya soal Kahoot asli, hanya soal latihan baru, atau yang
sering salah (< 75% kelas). Ada juga opsi acak urutan dan lanjut otomatis. Di layar hasil tersedia tombol
**Ulangi yang salah**.

Skor mengikuti Kahoot: `1000 × (1 − waktu jawab ÷ batas waktu ÷ 2)`, ditambah bonus streak +100 per jawaban
benar beruntun (maksimal +500). Multi-select hanya dianggap benar kalau semua pilihan yang tepat dipilih.

## Musik

Pilih lagu di menu awal. Defaultnya "KAHOOT IT (Vylet Trap Remix)", dan pilihan terakhir diingat browser.
Musik hanya diputar saat soal berjalan dan berhenti saat pause. Untuk menambah lagu, taruh file `.mp3` di
`song/`, lalu tambahkan namanya ke daftar `SONGS` di bagian atas `<script>` di `index.html`.

## Isi soal

| File | Kahoot asli | Latihan baru | Total |
|---|---|---|---|
| `soal/kuis4.json` | 25 | 56 | 81 |
| `soal/kuis5.json` | 25 | 50 | 75 |
| `soal/w14.json` | – | 40 | 40 |

Soal dan pilihan ditulis dalam bahasa Inggris, pembahasannya dalam bahasa Indonesia. Soal Kahoot asli
juga menampilkan persen kelas yang menjawab benar.

## Format JSON

```json
{
  "id": "kuis4",
  "title": "Kuis 4 · W09–W11 Tracking, scan & generated asset",
  "timeLimit": 30,
  "questions": [
    {
      "id": "k4-lat-01",
      "type": "quiz",
      "question": "Which Capture Plan slot fixes turned, not moved?",
      "options": ["SUBJECT", "PATH", "CONDITIONS", "CHECK"],
      "answer": [1],
      "explanation": "PATH: walk around the object.",
      "wrongWhy": "SUBJECT mengatur apa yang masuk foto.",
      "time": 20,
      "points": "standard",
      "origin": "latihan",
      "classPct": 54.3
    }
  ]
}
```

| Field | Wajib | Isi |
|---|---|---|
| `id`, `title` | ya | identitas kuis (id harus unik antar file) |
| `timeLimit` | tidak | detik per soal, default 30 |
| `questions[].id` | ya | unik dalam satu file |
| `type` | ya | `quiz` (2–4 opsi), `truefalse` (opsi harus `["True","False"]`), `multi` (3–4 opsi, ≥ 2 jawaban) |
| `question`, `options` | ya | teks soal dan pilihan |
| `answer` | ya | **list index** jawaban benar, mulai dari 0. Contoh `[1]` atau `[0,2]` |
| `explanation` | ya | kenapa jawabannya benar |
| `wrongWhy` | tidak | kenapa pilihan lain (yang sering dipilih) salah |
| `time` | tidak | override timer untuk soal ini (5–240) |
| `points` | tidak | `standard` (default), `double`, atau `none` |
| `origin` | tidak | `kahoot` atau `latihan`, dipakai filter |
| `classPct` | tidak | persen kelas yang benar, dipakai filter "sering salah" |

Warna dan bentuk mengikuti Kahoot. Opsi 1–4 berurutan ▲ merah, ◆ biru, ● kuning, ■ hijau. Untuk
True/False, True memakai ◆ biru dan False memakai ▲ merah.

## Menambah atau mengubah soal

- **Paling mudah:** edit file JSON langsung, lalu cek dengan `python3 cek_soal.py soal/*.json`.
- **Pakai generator:** edit daftar `N[...]` di `buat_soal.py`, lalu jalankan `python3 buat_soal.py`.
  Catatan: generator menimpa semua file `soal/*.json`, jadi jangan campur dengan edit manual.
- **File kuis baru:** taruh di `soal/`, lalu tambahkan namanya ke `soal/daftar.json`.
