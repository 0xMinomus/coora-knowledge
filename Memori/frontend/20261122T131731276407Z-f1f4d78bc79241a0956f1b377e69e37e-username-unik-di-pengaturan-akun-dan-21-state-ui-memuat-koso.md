# Username unik di pengaturan akun dan 21 state UI (memuat, kosong, error) dengan komponen Status halaman

- Waktu UTC: 2026-11-22T13:17:31.276407+00:00
- Area: frontend
- Status: desain selesai di file Anggra; username belum ada di backend
- Branch: memory/frontend/kalender-saya-20261122
- Referensi kode: file desain lokal Anggra; backend origin/main 78a3988 (dibaca, tidak diubah)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[20261122T125857427708Z-9c389f7807aa48d8b0196ccd9a122c2d-kalender-saya-lintas-workspace-dan-berbagi-jam-sibuk-ke-angg|catatan Kalender saya]]

## Konteks dan perubahan

Anggra meminta dua hal pada 22 November 2026:
1. Melengkapi semua state UI yang belum ada.
2. Menambah username di pengaturan akun. Alasannya, tiap pengguna perlu penanda unik; nama tampilan hanya untuk tampilan.

Semua perubahan ada di `Coora - User Flow dan Wireframe Beranda.figcraft` (lokal Anggra).

**Username**
- F-23, F-23b, dan F-23c punya field "Username" dengan awalan @ (contoh `@dewi.a`).
- Teks bantuannya: unik, huruf kecil, angka, titik, atau garis bawah, 3–20 karakter, dipakai untuk mention.
- Tombol "Simpan nama" jadi "Simpan profil".
- F-23d (baru, x10780 y5600) menampilkan state username sudah dipakai: kotak merah, pesan error, dan saran alternatif, sementara tombol simpan nonaktif.
- F-21c Anggota dan peran kini menampilkan @username di bawah nama anggota.
- Aturan format (3–20 karakter, karakter yang boleh) adalah usulan desain, belum keputusan tim.

**Komponen baru di design system: "Status halaman"**
- Ada di page 03, kartu Komunikasi dan umpan balik.
- Varian Kosong dan Error.
- Properti: Judul, Isi, Ikon (instance swap), Tampilkan aksi utama, Tampilkan aksi kedua.

**21 state di page 04** (baris y7800, y8900, y10000):
- Sistem:
  - S-01 Beranda memuat (kerangka abu).
  - S-02 Beranda gagal dimuat.
  - S-03 Koneksi terputus (banner di papan tugas).
  - S-04 Gagal menyimpan (toast gelap + Coba lagi).
  - S-05 Konflik versi tugas (409, modal "Muat versi terbaru").
  - S-06 Sesi berakhir (masuk lagi dengan Google).
  - S-07 Akses workspace ditolak.
  - S-08 Halaman tidak ditemukan.
- Kosong: S-09 papan tugas, S-10 chat, S-11 kalender workspace, S-12 notifikasi, S-13 file, S-14 modal tambah file Google (Docs, Sheets, atau Slides baru, atau pilih dari Drive), S-15 Kalender saya.
- Error fitur: S-16 mikrofon diblokir, S-17 voice menyambung ulang, S-18 berbagi layar tidak didukung (tombol redup + tooltip), S-19 file belum punya akses, S-20 Google Calendar gagal sinkron, S-21 unggah foto gagal.
- State yang sudah ada di layar utama dan tidak dibuat ulang: pesan chat gagal (F-15), kamera diblokir (F-16d), validasi jam (F-18), undangan tidak berlaku (F-09).

**Page 01**
- Tabel peta layar jadi 45 baris (tambah F-23d); catatan F-21c dan F-23 diperbarui.
- Kartu celah backend dapat poin 10 (username).
- Kartu "Langkah desain berikutnya" diperbarui.
- Kartu baru "State UI" berisi daftar S-01 sampai S-21.

## Verifikasi

- Screenshot FigCraft dicek untuk F-23 (username), F-23d, F-21c, komponen Status halaman, serta S-01, S-03, S-04, S-05, S-06, S-10, S-14, S-18, dan S-20. Perbaikan yang dilakukan:
  - Teks bantuan username yang terpotong dibuat wrap.
  - Saran username di F-23d tidak lagi memuat username Dewi sendiri.
  - Email di F-21c terpotong, jadi diganti @username saja.
  - Tooltip S-18 dipindah ke atas tombol layar.
- Backend dibaca dari coora-backend origin/main `78a3988`: tabel `users` hanya punya `id` UUID, `email` UNIQUE, `display_name`, dan `avatar_url`. Hasil `git grep username` kosong.
- PNG diekspor ulang (1x) ke `coora-workspace/ekspor/`: S-01 sampai S-21, F-21c, F-23 sampai F-23d, dan User flow 04.
- Tidak ada kode Flutter atau uji pengguna.

## Keterbatasan dan handoff

- Backend:
  - Username perlu kolom unik di `users`, endpoint cek ketersediaan, dan aturan isi awal (mis. dari bagian depan email saat login pertama).
  - Secara teknis basis data sudah punya penanda unik (`id` UUID dan `email`). Username terutama berguna untuk orang: mention, pencarian, dan undangan.
- Format file foto (JPG/PNG) di S-21 adalah asumsi desain; batas ukuran belum ditentukan.
- Belum didesain:
  - Pratinjau baca saja F-20.
  - Versi HP.
  - Tampilan bulan Kalender saya.
  - Langkah potong foto.
  - State Google Calendar belum terhubung di F-24c.
  - F-30 sampai F-32.
