# Kalender saya lintas workspace dan berbagi jam sibuk ke anggota untuk mencegah jadwal bentrok

- Waktu UTC: 2026-11-22T12:58:57.427708+00:00
- Area: frontend
- Status: desain final versi pertama. Anggra melaporkan fitur ini disetujui langsung oleh Andika dan dikerjakan sekarang, tanpa usulan PRD. Belum ada endpoint backend.
- Branch: memory/frontend/kalender-saya-20261122
- Referensi kode: file desain lokal Anggra; backend origin/main 78a3988 (dibaca, tidak diubah)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T122541484665Z-562c61d3788c4f438e91fee2a7e12063-revisi-desain-anggra-hapus-akun-link-permanen-warna-jadwal-t|catatan warna jadwal]]

## Konteks dan perubahan

Anggra meminta dua hal pada 22 November 2026:
1. Kalender global yang memuat seluruh jadwal pengguna dari semua workspace, ditaruh di Beranda.
2. Berbagi jadwal ke teman di workspace supaya jadwal tidak bentrok.

Pilihan Anggra lewat pertanyaan desain:
- Jadwal pribadi bisa diisi manual di Coora dan, sebagai opsi, ditarik dari Google Calendar.
- Anggota lain bawaannya hanya melihat "Sibuk". Pemilik bisa memilih menampilkan judul.
- Kalender muncul sebagai kartu di Beranda dan sebagai halaman penuh dengan menu di sidebar.
- Dikerjakan sekarang. Anggra menyatakan Andika sudah setuju langsung, jadi tidak perlu usulan PRD.

Perubahan di `Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra):

**Sidebar (34 layar).**
- Item nav baru "Kalender saya" (ikon calendar) di bawah Beranda, memakai komponen Item nav yang sama.
- Namanya dibedakan dari "Kalender" di submenu workspace.

**F-03 Beranda.**
- Kartu "Jadwal terdekat" diganti "Kalender saya". Isinya:
  - Strip 7 hari.
  - Voice aktif.
  - Jadwal pribadi "Kuliah Struktur Data".
  - Jadwal workspace.
  - Deadline.
  - Tautan "Buka kalender".

**Layar baru di baris y6700 page 04:**
- **F-24 Kalender saya** (x0): tampilan minggu gabungan.
  - Jadwal workspace memakai warna jadwalnya dan nama workspace di meta.
  - Jadwal pribadi berlatar putih dengan garis putus.
  - Blok dari Google Calendar hanya bertuliskan "Sibuk".
  - Jadwal yang bentrok ditumpuk dengan offset dan bergaris merah ("bentrok").
  - Toolbar berisi filter "Tampilkan: semua (4)" dan legenda Workspace/Deadline/Pribadi.
  - Header berisi tombol "Bagikan jadwal" dan "Jadwal pribadi".
- **F-24b Modal jadwal pribadi** (x1540):
  - Field judul, tanggal, jam, dan "Ulangi" (Tiap minggu / Sekali saja).
  - "Bagikan ke workspace": sakelar per workspace.
  - "Yang dilihat anggota": Sibuk saja / Judul jadwal.
- **F-24c Bagikan jadwal** (x3080):
  - Sumber jadwal: jadwal pribadi di Coora, dan Google Calendar yang terhubung dengan tombol "Putuskan".
  - Teks yang menyatakan Coora hanya membaca jam sibuk, tanpa judul atau isi acara.
  - Sakelar bawaan per workspace dan privasi bawaan.
- **F-17c Kalender workspace dengan jam sibuk anggota** (x4620):
  - Blok abu (`neutral/150`) bertuliskan "Raka sibuk" dan sejenisnya, ditaruh di belakang jadwal.
  - Jadwal kelompok yang bentrok dengan anggota bergaris merah ("Raka bentrok", "Bayu bentrok").
  - Legenda "Sibuk anggota".
- **F-18b Modal jadwal dengan peringatan bentrok** (x6160):
  - Kotak peringatan "Bayu sibuk 18.00–20.00 di jam ini · 3 dari 4 anggota bisa".
  - Saran jam kosong untuk semua anggota: Sab 20.00–22.00, Min 10.00–12.00, Min 13.00–15.00.
  - Tombol "Tetap simpan".

**Page 01 User Flow.**
- Lane G ditambah sub-alur "Kalender saya dan berbagi jam sibuk" (F-24 → F-24b/F-24c → F-17c → F-18b). Lane G kini 740 px; lane H–K dan section 03/04 digeser 360 px.
- Node usulan FR-19 "Isi ketersediaan anggota" sekarang menunjuk layar final F-17c.
- Tabel peta layar jadi 44 baris.
- Kartu celah backend dapat poin 9.

## Verifikasi

- Screenshot FigCraft dicek untuk F-03, F-24, F-24b, F-24c, F-17c, F-18b, lane G, tabel section 04, dan sidebar terpadat (F-16 dengan voice bar). Perbaikan yang dilakukan:
  - Tombol yang terpotong dipindah ke header.
  - Label legenda dipendekkan.
  - Blok bentrok di F-24 diubah menjadi tumpukan berjarak.
  - Error state jam di F-18b/F-24b dibersihkan.
  - Saran jam di F-18b disesuaikan supaya tidak bentrok dengan jadwal pribadi Dewi di F-24.
- Backend dibaca dari coora-backend origin/main `78a3988`:
  - Tabel `schedules` hanya per workspace; tidak ada jadwal pribadi.
  - Sudah ada `GET/POST/DELETE /workspaces/:id/availabilities` dengan status `available`, `maybe`, dan `unavailable` per pengguna per workspace.
  - `/home` mengembalikan `upcoming_schedules` lintas workspace, tetapi bukan kalender penuh.
  - Scope login Google hanya `openid email profile`.
- PNG diekspor ulang (1x) ke `coora-workspace/ekspor/`: semua layar yang punya sidebar, layar baru F-17c, F-18b, F-24, F-24b, F-24c, serta User flow 02 dan 04.
- Tidak ada kode Flutter, uji Google Calendar, atau uji pengguna.

## Keterbatasan dan handoff

- Backend belum punya:
  - Endpoint kalender lintas workspace.
  - Penyimpanan jadwal pribadi beserta aturan berulang.
  - Pengaturan berbagi per workspace dan privasi judul.
  - Cek bentrok dan saran jam kosong.
  - Integrasi Google Calendar. Ini butuh izin OAuth baru; scope yang tepat (mis. hanya baca jam sibuk) belum dicek ke dokumentasi Google.
- `/availabilities` bisa jadi dasar jam sibuk per workspace, tapi saat ini diisi manual per workspace, bukan dari jadwal pribadi.
- PRD belum mencatat fitur ini. Anggra menyatakan Andika sudah menyetujuinya langsung. Kalau tim ingin PRD tetap sinkron, perlu PR PRD terpisah.
- Belum didesain:
  - Tampilan bulan Kalender saya.
  - Versi HP.
  - State Google Calendar belum terhubung dan gagal sinkron.
  - Detail jadwal pribadi saat diklik.
