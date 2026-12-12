# NEXORA Studio — konten Reels otomatis

Repo ini menyimpan naskah dan video Reels untuk Instagram **@nexora_website**.
File di sini publik, karena Metricool mengambil video dari link publik.

## Alur tiap posting

1. Tulis `posts/YYYY-MM-DD/script.json` (lihat contoh di `posts/2026-12-14/`).
2. Render: `python3 engine/render.py posts/YYYY-MM-DD/script.json`
   → menghasilkan `video.mp4` (1080×1920, 30 fps) dan `cover.jpg`.
3. Commit + push ke `main`.
4. Link publik video:
   `https://raw.githubusercontent.com/rickpheeby/nexora-konten/main/posts/YYYY-MM-DD/video.mp4`
5. Buat **draft** di Metricool (Instagram, tipe REEL, `draft: true`, `autoPublish: false`)
   dengan caption dari `script.json`. Pemilik akun mengecek draft, lalu memposting dari
   aplikasi Instagram sambil menambahkan lagu yang sedang tren.

## Aturan konten

- Bahasa Indonesia santai, singkat, untuk pemilik UMKM.
- Pilar bergantian: tips website UMKM · tools AI untuk bisnis · behind-the-scenes NEXORA.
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

Durasi total 20–30 detik, 5–7 scene. Tipe scene (field tambahan):

| type | field |
| --- | --- |
| `hook` | `text` (judul besar, `*kata*` = emas), `kicker`, `sub` (opsional) |
| `chat` | `messages: [{text, me?}]`, `badge: {from, to, label}` (opsional) |
| `compare` | `before`, `after`, `beforeLabel`/`afterLabel` (opsional) |
| `search` | `query`, `results: [{url, title}]`, `highlight` (indeks) |
| `list` | `title` (opsional), `items: [...]` (maks. 4) |
| `counter` | `from`, `to`, `label`, `prefix`/`suffix` (opsional) |
| `order` | `title`, `rows: [[kiri, kanan], ...]`, `total` |
| `cta` | `button` (mis. "Komen WEBSITE"), `handle` (opsional) |

Hindari emoji di dalam scene (font video tidak punya emoji); emoji boleh di caption Instagram.
