# Revisi desain Anggra: hapus akun, link permanen, warna jadwal, tombol peran, email di sidebar

- Waktu UTC: 2026-11-22T12:25:41.484665+00:00
- Area: frontend
- Status: revisi desain selesai di file Anggra; tiga celah backend baru dicatat, belum dibahas tim backend
- Branch: memory/frontend/revisi-anggra-20261122
- Referensi kode: file desain lokal Anggra; backend origin/main 78a3988 (dibaca, tidak diubah)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T083233163200Z-5c3782c083974e7cbca6d9a8d024bdaa-revisi-desain-dari-komentar-andika-aksen-biru-kobalt-kalende|catatan revisi Andika]]

## Konteks dan perubahan

Setelah revisi dari komentar Andika, Anggra meminta enam revisi tambahan pada 22 November 2026.
Semua perubahan ada di `Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra);
PNG ada di `coora-workspace/ekspor/`.

1. **Email di profil sidebar.** Teks "Akun Google" di bawah nama pengguna diganti email
   (data sintetis: `dewi.a@kampus.ac.id`, `bayu.s@kampus.ac.id`) di 30 layar dan di menu profil F-22.
2. **Zona waktu dihapus dari F-23.** Menurut Anggra, website mengikuti zona waktu perangkat masing-masing,
   jadi kartu "Zona waktu" dihapus. Label "WITA" di kalender dan bantuan di F-18 tetap ada sebagai
   contoh tampilan zona perangkat.
3. **Hapus akun.** F-23 punya kartu zona bahaya "Hapus akun" (pola sama dengan hapus workspace di F-21).
   F-23b (baru) berisi modal konfirmasi: tombol hapus aktif setelah pengguna mengetik email akunnya.
   Koordinator diminta mengalihkan peran dulu.
4. **Link undangan permanen.** Panel atur link F-05b mendapat pilihan kelima "Permanen" (panel dilebarkan
   ke 420 px). F-05c (baru) menunjukkan state Permanen dipilih: "Link baru berlaku sampai kamu
   mencabutnya. Cabut kalau link tersebar di luar kelompok."
5. **Warna jadwal di kalender.** Ada token baru `jadwal/<warna>/isi|penanda|judul|meta` untuk lima
   warna: biru (bawaan), hijau, ungu, merah muda, abu. Ramp primitif baru: `ungu/100–900` dan
   `merah-muda/100–900` (masing-masing 100, 500, 700, 900). Oranye dan merah sengaja tidak dipakai
   karena sudah menjadi warna deadline dan error. Perubahan di layar:
   - F-17 dan latar F-18: blok jadwal diberi warna berbeda.
   - Legenda "Jadwal kelompok" diganti menjadi tiga titik warna.
   - F-18: field "Warna" di modal jadwal.
   - F-17b (baru): popover detail jadwal saat blok diklik, dengan pilihan warna dan tombol "Edit jadwal".
   - Design system section Warna: kartu "Warna jadwal (kalender)".
   - Asumsi desain: warna milik jadwal, jadi semua anggota melihat warna yang sama. Ini belum dibahas tim.
6. **Manajemen peran F-21.** Tautan "Atur peran" di tiap baris anggota dihapus. Gantinya satu tombol
   "Kelola anggota dan peran" di kartu Anggota, dengan prototype link ke F-21c. Latar F-21b ikut
   diperbarui.

**Page 01 User Flow:**
- Tabel peta layar jadi 38 baris (tambah F-05c, F-17b, F-23b). Catatan F-05b, F-17, F-18, F-21, F-23
  diperbarui.
- Node lane K untuk F-21c kini menyebut tombol, bukan tautan.
- Endpoint F-08 diganti `GET /invitations/preview?token=`, karena endpoint itu sudah ada di backend
  origin/main.

**Kartu celah backend.** Celah 1 dinyatakan tertutup, dan tiga celah baru ditambahkan:
- Undangan permanen: `expires_at` wajib (`NOT NULL`) dan `expires_in_hours` dibatasi 720 jam.
- Jadwal belum punya field warna.
- Belum ada endpoint hapus akun.

## Verifikasi

- Tiap layar yang berubah atau baru dicek lewat screenshot FigCraft:
  - Email di sidebar muat.
  - Opsi "Permanen" awalnya terpotong, lalu panel dilebarkan.
  - Popover F-17b awalnya ikut auto layout dan mendorong panel, lalu dijadikan absolut.
  - Kartu celah yang memanjang ditampung dengan section 04 yang ditinggikan menjadi 1710.
- Kontras teks blok jadwal dihitung dari nilai token: judul 10,7–15,1:1, meta 5,1–6,7:1 di atas warna isi.
- Celah backend dibaca dari coora-backend origin/main `78a3988`:
  - `internal/workspace/handler.go`: `expires_in_hours` hanya berlaku 1–720, default 72 jam.
  - `migrations/000001_init.up.sql`: `expires_at TIMESTAMPTZ NOT NULL`.
  - Hasil `git grep`: tidak ada "color" di kode dan migrasi, juga tidak ada endpoint hapus akun.
  - Rute `GET /invitations/preview` ada di handler dan tes.
- PNG diekspor ulang (1x) ke `coora-workspace/ekspor/`: F-01 sampai F-23b (termasuk F-05c, F-17b,
  F-23b yang baru), User flow 02 dan 04.
- Tidak ada kode Flutter atau uji pengguna.

## Keterbatasan dan handoff

- Backend:
  - Opsi link permanen butuh `expires_at` nullable atau nilai khusus, ditambah aturan pencabutan.
  - Warna jadwal butuh kolom warna (enum lima nilai) di schedules.
  - Hapus akun butuh endpoint dan aturan data: pesan atau tugas milik akun terhapus, serta koordinator terakhir.
- Perlu keputusan tim:
  - Warna jadwal berlaku bersama atau per pengguna.
  - Apakah link permanen aman untuk undangan kelompok.
- PRD belum menyebut hapus akun, link permanen, atau warna jadwal. Perubahan PRD butuh PR terpisah.
- Ekspor token warna ke Dart masih menunggu palet final.
