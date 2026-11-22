# Ganti foto profil di pengaturan akun, tidak lagi wajib mengikuti foto Google

- Waktu UTC: 2026-11-22T12:32:24.490549+00:00
- Area: frontend
- Status: desain selesai di file Anggra; unggah foto belum didukung backend
- Branch: memory/frontend/ganti-foto-20261122
- Referensi kode: file desain lokal Anggra; backend origin/main 78a3988 (dibaca, tidak diubah)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T122541484665Z-562c61d3788c4f438e91fee2a7e12063-revisi-desain-anggra-hapus-akun-link-permanen-warna-jadwal-t|catatan revisi Anggra sebelumnya]]

## Konteks dan perubahan

Anggra meminta pengguna bisa mengganti foto profil sendiri di Pengaturan akun (22 November 2026).
Sebelumnya foto profil selalu mengikuti foto akun Google.
Perubahan ada di `Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra).

- **F-23 Pengaturan akun.** Baris "Foto profil" di kartu Profil mendapat tombol "Ganti foto".
  Keterangannya kini "Saat ini mengikuti foto akun Google-mu." F-23b (latar modal hapus akun)
  ikut diperbarui.
- **F-23c (baru, x9240 y5600).** Menunjukkan state setelah pengguna mengunggah foto sendiri:
  - Avatar menampilkan foto (placeholder gradien dan siluet). Avatar profil di sidebar ikut berubah.
  - Keterangannya "Foto unggahanmu. Tidak berubah saat kamu masuk lagi dengan Google."
  - Ada tautan "Pakai foto Google lagi" untuk kembali ke foto Google.
- Dialog pilih file milik peramban atau OS tidak digambar.
- **Page 01.** Tabel peta layar jadi 39 baris (tambah F-23c), dan catatan F-23 diperbarui. Kartu celah backend
  dapat poin 8.

## Verifikasi

- Screenshot FigCraft F-23 dan F-23c dicek. Keterangan di F-23c awalnya terpotong, lalu teksnya dibuat
  wrap.
- Backend dibaca dari coora-backend origin/main `78a3988`:
  - `PATCH /auth/me` menerima `display_name` dan `avatar_url` (`internal/auth/handler.go`).
  - Saat login Google, `UpsertGoogleUser` hanya mengisi `avatar_url` jika masih kosong
    (`internal/auth/repository.go`), jadi foto pilihan pengguna tidak tertimpa.
  - Tidak ada endpoint unggah file atau storage (`git grep` storage/upload/multipart kosong).
  - Tidak ada kolom terpisah untuk foto Google.
- PNG diekspor ulang (1x): F-23, F-23b, F-23c baru, dan User flow 04 di `coora-workspace/ekspor/`.
- Tidak ada kode Flutter atau uji pengguna.

## Keterbatasan dan handoff

- Backend butuh dua hal:
  - Tempat menyimpan file foto, misalnya Supabase Storage atau endpoint unggah, yang menghasilkan
    `avatar_url`.
  - Penyimpanan foto Google terpisah, kalau tautan "Pakai foto Google lagi" dipertahankan.
- Format dan batas ukuran file belum ditentukan, jadi tidak ditulis di desain.
- Langkah potong (crop) foto belum didesain.
