# NEXORA Studio — konten Reels otomatis

Repo ini menyimpan naskah dan mesin video Reels untuk Instagram **@nexora_website**.

## Alur tiap posting

1. Tulis `posts/YYYY-MM-DD/script.json` (lihat contoh di `posts/2026-12-14/`).
2. Render: `python3 engine/render.py posts/YYYY-MM-DD/script.json`
   → menghasilkan `video.mp4` (1080×1920, 30 fps) dan `cover.jpg`.
3. Commit `script.json` + `cover.jpg` (video tidak di-commit, lihat `.gitignore`) lalu push ke `main`.
4. Kirim `video.mp4` dan caption ke pemilik akun. Ia memposting manual dari aplikasi
   Instagram sambil menambahkan lagu yang sedang tren.

## Aturan konten

- Bahasa Indonesia santai, singkat, untuk pemilik UMKM.
- Pilar bergantian: tips website UMKM · tools AI untuk bisnis · behind-the-scenes NEXORA · mitos vs fakta website · studi kasus bisnis fiktif (jelas fiktif).
- Ide boleh terinspirasi tren, tapi naskah, contoh, dan visual dibuat ulang sendiri. Jangan menyalin konten kreator lain.
- Jangan menyebut nama klien tanpa izin. Contoh bisnis memakai nama umum (mis. "bisnismu.id").
- Tidak ada testimoni palsu, angka hasil palsu, atau klaim yang tidak bisa dibuktikan.
- Penutup selalu ajakan komen (mis. "Komen WEBSITE") dan handle @nexora_website.

## Format `script.json`

```json
{
  "title": "...", "pillar": "...", "post_at": "YYYY-MM-DDT19:00:00",
  "caption": "caption Instagram lengkap dengan hashtag",
  "scenes": [ { "type": "...", "dur": 4.0, "caption": "teks bawah, *kata emas*", ... } ]
}
```

Field opsional `cover_at` (detik) menentukan frame untuk `cover.jpg` (default: detik 1,8 scene pertama).

Durasi total 20–30 detik, 5–7 scene. Tipe scene (field tambahan):

| type | field |
| --- | --- |
| `hook` | `text` (judul besar, `*kata*` = emas), `kicker`, `sub` (opsional) |
| `urlhook` | `url` (alamat panjang yang diketik cepat sampai meluber), `text` (judul, `*kata*` = emas, ≤ 40 karakter), `limit` (penghitung jadi merah di atas angka ini, default 20), `stamp` (default "KEPANJANGAN"), `countLabel` (default "KARAKTER") — pembuka yang langsung bergerak: ketik, cap + getar, judul masuk per kata. Pakai `cover_at` ≈ 3 |
| `chat` | `messages: [{text, me?}]`, `badge: {from, to, label}` (opsional) |
| `compare` | `before`, `after`, `beforeLabel`/`afterLabel` (opsional) |
| `search` | `query`, `results: [{url, title}]`, `highlight` (indeks) |
| `list` | `title` (opsional), `items: [...]` (maks. 4) |
| `counter` | `from`, `to`, `label`, `prefix`/`suffix`/`decimals` (opsional; `decimals: 1` → "36,8") |
| `order` | `title`, `rows: [[kiri, kanan], ...]`, `total` |
| `myth` | `myth` (teks mitos), `fact` (`*kata*` = emas), `num` (mis. "01"), `stamp`/`mythLabel`/`factLabel` (opsional) |
| `hub` | `center` (mis. "bisnismu.id"), `centerLabel` (opsional), `nodes: [...]` (maks. 4, mengarah ke tengah) |
| `prompt` | `prompt` (diketik di kolom input, ≤ 70 karakter), `reply` (jawaban AI muncul per kata, ≤ 110 karakter), `label` (opsional, default "CONTOH PROMPT") |
| `build` | `url` (opsional), `blocks: [{kind, label, ...}]` (maks. 4) — mockup HP: blok muncul sebagai rangka putus-putus lalu terisi. `kind`: `hero` (`kicker`, `text`), `cards` (`items`, maks. 3), `rows` (`rows: [[kiri, kanan]]`, maks. 3), `btn` (`text`, tombol hijau). `wireLabel`/`doneLabel` opsional |
| `qa` | `title` (opsional), `items: [...]` (maks. 4, ≤ 26 karakter supaya 1 baris), `okLabel` (opsional) — checklist yang berubah dari "CEK..." ke "✓ OK" |
| `profile` | `name`, `initials`/`tag` (opsional), `rows: [[label, nilai], ...]` (maks. 4, nilai ≤ 26 karakter), `stamp` (default "FIKTIF") — kartu "berkas kasus" untuk studi kasus bisnis fiktif |
| `slots` | `title` (opsional), `rows: [{label, fill, status?}]` (maks. 4; `fill` 0–1, `fill: 1` berubah jadi chip merah "PENUH"), `fullLabel`/`openLabel` (opsional) — papan kuota/slot yang terisi |
| `calendar` | `from` (tanggal Senin, "YYYY-MM-DD"), `weeks` (maks. 4, default 3), `marks: [{date, color?}]` (default emas, `color: "red"` = merah; menyala satu per satu sesuai urutan), `title`/`today` (tanggal sebelumnya diredupkan)/`legend: [{text, color?}]` (opsional, maks. 2) |
| `meter` | `items: [...]` (maks. 4, ≤ 28 karakter), `lowLabel`/`midLabel`/`highLabel` (opsional, default "CURIGA"/"MASIH RAGU"/"YAKIN"), `start` (detik item pertama, default 1) — jarum pengukur kepercayaan yang naik tiap item tercentang |
| `scan` | `title`, `rows: [[label, isi], ...]` (maks. 4, isi ≤ 26 karakter), `mode: "miss"` (merah/silang, info tidak ketemu; tanpa `mode` = emas/centang), `gap` (opsional, detik per baris), `icon: "search"` (ikon kaca pembesar, mis. pembeli yang mencari; default ikon AI) — AI "membaca" info toko dengan garis pindai |
| `race` | `slow: {label}`, `fast: {label}`, `title` (default "SINYAL LEMOT"), `item`/`price`/`button`/`note`/`ready` (opsional) — dua HP di sinyal yang sama: kiri masih muter, kanan sudah siap pesan (berlabel ILUSTRASI) |
| `story` | `handle`, `text` (`*kata*` = emas, ≤ 20 karakter), `sub` (opsional, ≤ 32), `initials`/`from`/`to` (jam, default 1→24)/`goneAt` (detik)/`goneLabel` (default "HILANG")/`goneText` (opsional) — story IG di HP: jam berjalan sampai 24, lalu story hilang |
| `scroll` | `url`, `kicker`/`title` (hero halaman), `button` (default "Pesan"), `swipes` (default 4), `stamp` (default "BARU KETEMU") — HP dengan halaman panjang yang di-scroll berkali-kali (penghitung "SCROLL 1x…"), tombol pesan baru ketemu kecil di paling bawah lalu ditandai merah |
| `rules` | `items: [{tag, text, kind?}]` (maks. 4, `text` ≤ 26 karakter; `kind`: `yes` = chip emas (default), `no` = chip merah, `pass` = chip outline), `title`/`start` (opsional) — kartu "aturan main" (mis. BOLEH / JANGAN / OPER) yang muncul baris per baris |
| `cta` | `button` (mis. "Komen WEBSITE"), `handle` (opsional) |

Setiap scene diberi field `part` (`hook`, `masalah`, `solusi`, `penjelasan`, `cta`) sesuai format 5 bagian: Hook → Masalah & penyebab → Tips/solusi → Penjelasan lebih dalam → CTA (bagian penjelasan boleh dua scene).

Setiap scene juga boleh punya field `vo`: naskah voiceover pria, santai, kira-kira 2,5 kata per detik
(scene 4 detik ≈ 10 kata). Mesin render mengabaikan field ini; naskahnya dikirim ke pemilik untuk direkam
(fitur Voiceover IG atau suara AI cowok di CapCut), atau dijadikan audio kalau ada TTS suara pria yang natural
(mis. connector Speko, suara Cartesia "Andi - Dynamic Presenter"). Audio VO (`vo.*`) tidak di-commit.

Hindari emoji di dalam scene (font video tidak punya emoji); emoji boleh di caption Instagram.
