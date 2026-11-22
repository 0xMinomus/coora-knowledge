# Usulan kamera dan berbagi layar voice, hapus ekspor laporan dari desain

- Waktu UTC: 2026-11-22T06:29:05.975255+00:00
- Area: frontend
- Status: usulan Anggra, pending; belum disepakati Andika/Art
- Branch: memory/frontend/kamera-layar-20261122
- Referensi kode: branch docs/prd-kamera-layar-20261122 commit aaab517 (perubahan PRD, PR terpisah)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]]

## Konteks dan perubahan

Dua permintaan Anggra pada 22 November 2026.

**1. Kamera dan berbagi layar di voice room, fase setelah semifinal.**
Sebelum sesi ini, fitur tersebut tidak tertulis di vault aktif maupun repo kode.
FR-12 hanya mencakup join/leave/mute dan izin mikrofon. Jejak satu-satunya ada di analisis survei
lama di Arsip: tema kualitatif "kenyamanan voice/screen share" dari jawaban terbuka.
Usulan ditulis di PRD sebagai FR-20 (kamera) dan FR-21 (berbagi layar), bagian
"Usulan setelah semifinal — belum disepakati tim", di branch `docs/prd-kamera-layar-20261122`.
Karena PRD adalah dokumen inti, perubahan ini masuk PR khusus dan tidak digabung otomatis.

Temuan teknis yang mendasari usulan:
- Backend voice memakai LiveKit (`internal/realtime/livekit.go`, coora-backend origin/main `57aba8f`).
- Token LiveKit memberi `canPublish: true` tanpa `canPublishSources`, jadi dari sisi token jenis
  track belum dibatasi. Ini dibaca dari kode, belum diuji ke server LiveKit (kredensial masih kosong).
- coora-frontend origin/main (`fc969ce`) belum memuat referensi LiveKit/WebRTC di `lib/` maupun `pubspec.yaml`.

**2. Ekspor laporan proyek dihapus total.**
Fitur ini adalah Final 3 pada
[[20261120T062445047245Z-0beb5da012ce4fee9ae4f5b00b9d168c-scope-semifinal-dan-tiga-paket-final-disetujui-andika|keputusan PM 20 November]].
Catatan PM itu tidak diedit (milik sesi lain); penghapusan dicatat di PRD bagian
"Di luar komitmen tahap ini" dengan status pending sampai Andika mengonfirmasi.
Di file desain `Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra), page 01 User Flow:
- Lane N "Final 3 · Ekspor laporan" dihapus; section 03 dipendekkan dari 1300 ke 880.
- Baris F-33 di tabel section 04 dihapus (enam kolom dan satu latar baris); section 04 dinaikkan
  agar jarak antarsection tetap 100.
- Teks yang menyebut F-33 atau Final 1–3 diubah menjadi F-30 sampai F-32 dan "Final 1 dan 2"
  (subjudul section 03, kartu celah backend, kartu langkah desain berikutnya).
- PNG `ekspor/User flow 03 Paket Final Day.png` dan `User flow 04 Peta layar dan API.png` diekspor ulang.
Page 04 Final Design tidak punya layar F-33, jadi tidak ada yang dihapus di sana.

## Verifikasi

- Pencarian teks (node.find) "ekspor", "F-33", "Final 3", "laporan", "Final 1–3", "CSV" di page 01
  setelah penghapusan: 0 hasil. Page 02–04 sejak awal tidak memuat "ekspor".
- Screenshot section 03 dan 04 dicek setelah edit: lane L dan M utuh, tabel 25 baris dengan latar
  baris selang-seling tetap sejajar.
- Salinan file desain sebelum penghapusan disimpan sementara di scratchpad sesi (tidak permanen).
- `py -3 tools/check_vault.py` dan `git diff --check` lulus pada branch PRD dan branch catatan ini.
- Tidak ada kode Flutter, uji kamera/berbagi layar, atau uji LiveKit yang dijalankan.

## Keterbatasan dan handoff

- Andika: konfirmasi penghapusan Final 3. Tanpanya, catatan PM 20 November masih menjadi
  keputusan terbaru. Setelah dihapus, paket Final Day tersisa dua (AI ringkasan rapat, template proyek),
  masih dalam batas 2–3 pekerjaan substantif menurut AGENTS.
- Andika/Art: putuskan apakah FR-20/FR-21 menjadi kandidat paket Final Day atau dikerjakan setelah lomba,
  plus batas jumlah video/berbagi layar bersamaan dan kuota LiveKit.
- Desain kamera dan berbagi layar untuk F-16 voice room belum dibuat.
- Berbagi layar di peramban HP kemungkinan tidak tersedia; perlu dicek saat implementasi.
