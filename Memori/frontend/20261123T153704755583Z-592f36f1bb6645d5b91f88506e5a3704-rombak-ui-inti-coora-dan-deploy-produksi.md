# Rombak UI inti Coora dan deploy produksi

- Waktu UTC: 2026-11-23T15:37:04.755583+00:00
- Area: frontend
- Status: live di Vercel produksi dari commit `30b7aa7`; PR kode masih terbuka dan belum merged ke `main`
- Branch: memory/frontend/ui-core-20261123
- Referensi kode: `coora-frontend` commit `3b49fd7` dan `30b7aa7`, PR [#4](https://github.com/0xMinomus/coora-frontend/pull/4)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Anggra memilih menaikkan kualitas UI dengan menu, kobalt, Instrument Sans, dan mode terang tetap. Prioritasnya alur inti, lalu Kalender dan Chat. Referensi layout dari Behance dipakai sebagai inspirasi prinsip, bukan disalin.

- Beranda menonjolkan satu tugas yang perlu dikerjakan dulu.
- Ringkasan workspace memuat kartu tugas berwarna per pemilik, linimasa minggu dengan garis waktu sekarang, progres kelompok, dan beban tiap anggota.
- Papan tugas memakai kolom lebih ringan, kartu lebih padat, dan tab filter dengan penanda bergeser.
- Panel detail memakai pemilih status satu klik dan linimasa check-in.
- Kalender memakai blok solid, penanda waktu, dan langsung membuka area dekat jadwal pertama minggu itu.
- Chat memakai kepala percakapan, pemisah tanggal, bubble baru, dan kolom pesan baru.
- Token netral digeser ke tint dingin agar selaras dengan kobalt.

Produksi kini lebih baru daripada `main`. Deploy dari `main` sebelum PR #4 masuk akan menimpa versi live.

## Verifikasi

Commit `30b7aa7`:

- `flutter analyze`: tidak ada masalah.
- `flutter test`: 3 tes lolos.
- `flutter build web --release --wasm --no-wasm-dry-run --dart-define=COORA_DEMO=true --no-web-resources-cdn --tree-shake-icons`: sukses.
- Deploy produksi ke `https://coora-workspace.vercel.app` dari salinan build tanpa `.env.local`: sukses.

Lighthouse halaman login di produksi, dijalankan dari laptop Anggra:

| Perangkat | Performance | Accessibility | Best Practices | SEO |
|---|---|---|---|---|
| Desktop | 96 | 100 | 100 | 100 |
| Mobile | 92, 91, 91 | 100 | 100 | 100 |

Satu run mobile tambahan gagal dengan `NO_NAVSTART`. Tidak ada request ke `gstatic` pada run mobile yang valid.

Interaksi yang lolos: Ctrl+K pada build lokal, drag kartu tugas, dan drag jadwal yang tersimpan. Smoke test layar utama di URL produksi tidak menghasilkan error console.

## Keterbatasan dan handoff

- PR #4 belum di-merge.
- Skor belum diukur lewat situs PageSpeed dan belum mencakup halaman setelah login.
- Form check-in dan panel detail tugas di HP belum diuji.
- Login, File, Voice, Pengaturan, dan Notifikasi baru mengikuti token warna baru, belum dirombak.
