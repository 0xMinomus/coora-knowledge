# PRD — Coora Student Space

Versi **0.3** · 19 November 2026 · Draft implementasi internal.
Dasar: [[Coora - Sumber Acuan]] · Teknis [[TRD]] · Tahapan [[Coora - Roadmap Semifinal dan Final]].
Seluruh kebutuhan di bawah adalah target/rancangan sampai ada bukti implementasi dan QA.

## Masalah, pengguna dan nilai

Mahasiswa memakai alat terpisah untuk diskusi, file dan tugas, sehingga tanggung jawab,
progres, jadwal rapat dan tindak lanjut dapat sulit diikuti. Pengguna utama adalah
mahasiswa yang mengerjakan tugas/proyek kelompok; koordinator mengatur pekerjaan,
anggota mengakses diskusi, dokumen, jadwal dan tugas.
Survei eksploratif n=40 mendukung investigasi kebutuhan, bukan bukti efektivitas atau prevalensi.
Rincian [[Coora - Survei Mahasiswa]].

Nilai yang ditawarkan: bertemu melalui voice, mengedit file Google yang sudah dipakai,
menyepakati jadwal dan melacak tugas dalam satu workspace.
Discord, Notion dan Google Workspace memiliki fungsi yang tumpang tindih;
Coora tidak mengklaim setiap fitur unik atau manfaatnya sudah terukur.

## Prinsip

- Fokus web Flutter/Dart. Go dan Supabase PostgreSQL sesuai abstrak.
- Kolaborasi inti tetap berguna tanpa AI.
- File Google mengikuti OAuth/izin file pengguna, tidak mengubahnya menjadi akses publik.
- AI memberi usulan yang ditinjau manusia, tidak menugaskan otomatis.
- Bedakan eksperimen, mock, fitur terintegrasi, dan hasil uji.

## Journey inti

1. Pengguna masuk, membuat workspace, dan mengundang anggota.
2. Anggota bergabung; akses dibatasi pada workspace yang diizinkan.
3. Kelompok menghubungkan file Google berizin dan mengedit Docs/Sheets/Slides dalam Coora.
4. Anggota membuat tugas, pemilik dan deadline, lalu memperbarui status di Kanban.
5. Kelompok berdiskusi melalui chat/voice, melihat jadwal bersama dan pengingat deadline.
6. Kemudian, bila peserta setuju, anggota meminta ringkasan/usulan AI.
7. Anggota meninjau dan mengedit usulan; hanya yang disetujui menjadi tugas.

## Kebutuhan dan penerimaan

| ID | Kebutuhan | Bukti penerimaan minimum yang direncanakan |
| --- | --- | --- |
| FR-01 | Akun dan sesi pengguna | Pengguna sah masuk/keluar; token invalid/expired ditolak |
| FR-02 | Workspace | Buat dan buka workspace; pengguna lain yang bukan anggota ditolak |
| FR-03 | Undangan | Penerima sah bisa bergabung; undangan invalid/expired diperlakukan jelas |
| FR-04 | Kelola tugas | Buat/baca/edit/hapus sesuai izin; hasil bertahan setelah reload |
| FR-05 | Status tugas | Not Started, In Progress, Completed; status invalid ditolak |
| FR-06 | Pemilik dan deadline | Pemilik anggota workspace; tanggal dan timezone ditampilkan konsisten |
| FR-07 | Kanban | Perubahan status terlihat pada board dan tersimpan |
| FR-08 | Penyimpanan | UI membedakan tersimpan/gagal; tidak mengklaim sukses sebelum konfirmasi |
| FR-09 | Sinkronisasi | Dua pengguna melihat perubahan yang didukung; reconnect mengambil state terbaru |
| FR-10 | Lampiran | Opsi lanjutan, bukan komitmen eksplisit abstrak; jangan menghambat scope inti |
| FR-11 | Chat | Pesan diterima anggota yang berizin dan tidak bocor lintas workspace |
| FR-12 | Voice room | Anggota bisa join/leave/mute; izin mikrofon dan kegagalan koneksi ditangani |
| FR-13 | Audio AI atas persetujuan | Tanpa persetujuan tidak menangkap audio untuk AI; buffer Coora dibersihkan setelah pemrosesan |
| FR-14 | Ringkasan opsional | Key di server, batas harian, timeout/error jelas; inti tetap berjalan bila AI gagal |
| FR-15 | Usulan ditinjau | Edit/terima/tolak; hanya usulan disetujui masuk Kanban, retry tidak membuat duplikasi |
| FR-16 | Jadwal dan pengingat | Lihat jadwal/deadline bersama dan pengingat; metode pengiriman belum dikunci |
| FR-17 | Google Workspace | OAuth file terpilih; uji edit Docs/Sheets/Slides dan kolaborasi sesuai izin |
| FR-18 | Progres | Pemilik, deadline dan status mudah ditemukan; dashboard khusus masih opsi |
| FR-19 | Koordinasi waktu rapat | Skenario mencapai jadwal bersama dapat dijalankan dan diukur; mekanisme polling/availability belum dipilih |

FR-19 menurunkan kebutuhan evaluasi pada abstrak final, bukan janji sistem optimasi jadwal otomatis.
Integrasi Google Calendar dua arah tidak otomatis menjadi komitmen hanya karena ada kalender bersama.

## Usulan setelah semifinal — belum disepakati tim

Usulan Anggra (UI/UX + frontend), 22 November 2026, sebagai perluasan FR-12.
Status: **pending**, belum disetujui Andika/Art. Ini bukan komitmen PDF abstrak final;
jangan dikerjakan sebelum semifinal dan jangan menggeser pembuktian ulang voice audio (FR-12).

| ID | Kebutuhan | Bukti penerimaan minimum yang diusulkan |
| --- | --- | --- |
| FR-20 | Kamera di voice room | Peserta voice bisa menyalakan/mematikan kamera; kamera mati saat bergabung; video peserta lain tampil; izin kamera ditolak atau kamera tidak ada ditangani tanpa memutus audio |
| FR-21 | Berbagi layar di voice room | Peserta bisa membagikan layar/jendela/tab lalu menghentikannya; peserta lain melihat siapa yang berbagi; di peramban yang tidak mendukung berbagi layar, tombolnya dinonaktifkan dengan keterangan |

Dasar: analisis survei lama di Arsip hanya memuat tema kualitatif "kenyamanan voice/screen share"
dari jawaban terbuka, tanpa klaim frekuensi; ini bukan bukti kebutuhan terukur.
Catatan teknis: backend voice memakai LiveKit (`internal/realtime/livekit.go`, coora-backend
origin/main `57aba8f`). Token memberi `canPublish: true` tanpa `canPublishSources`, jadi dari sisi
token jenis track belum dibatasi. Belum diuji: kredensial LiveKit masih kosong dan frontend voice belum dibuat.
Seperti audio, video dan layar tidak direkam atau disimpan. FR-13 tetap hanya audio atas persetujuan;
video dan layar tidak dikirim ke AI.
Keputusan terbuka: jumlah kamera/berbagi layar bersamaan, kualitas video dan kuota LiveKit,
audio sistem saat berbagi layar, serta apakah masuk paket Final Day atau dikerjakan setelah lomba.

## Pembagian fase

Semifinal: target abstrak adalah menyelesaikan/menguji workspace inti, undangan, chat,
kalender dan Kanban. Voice dan editor Google harus dibuktikan kembali dalam alur terintegrasi.
Tampilkan kondisi aktual jika ada komitmen yang belum tercapai.
Final Day bila lolos: integrasi ringkasan audio opsional dan usulan ditinjau menuju Kanban.
Tiga kandidat paket ada pada roadmap; daftar final dan durasi harus ditetapkan tim.

## Nonfungsional

Otorisasi server-side dan isolasi workspace wajib; secret tidak masuk browser/repo.
Uji retry, jaringan putus, perubahan bersamaan, error OAuth, dan izin file.
Sediakan loading/empty/error state, keyboard dasar, label dan kontras.
Ukur performa dengan skenario/alat nyata; tidak menetapkan angka performa yang belum disepakati.
Gunakan data demo sintetis; batasi log sensitif dan pembersihan audio pada jalur sukses/gagal.

## Validasi

Bandingkan Coora dengan workflow kelompok sekarang memakai skenario sebanding.
Ukur waktu hingga kelompok menyepakati jadwal; waktu dan ketepatan menemukan pemilik,
deadline dan follow-up; catat keberhasilan tugas, bantuan moderator dan umpan balik UX.
Laporkan ukuran sampel, kondisi, dan keterbatasan. Belum ada hasil manfaat terukur.

## Di luar komitmen tahap ini

Mobile/desktop, monetisasi, dashboard analitik mendalam, lampiran kompleks,
AI di seluruh produk, optimasi rapat otomatis dan integrasi Calendar penuh belum dijanjikan.
Ekspor laporan proyek (PDF/CSV), yang sebelumnya menjadi Final 3 pada
[[20261120T062445047245Z-0beb5da012ce4fee9ae4f5b00b9d168c-scope-semifinal-dan-tiga-paket-final-disetujui-andika|keputusan PM 20 November]],
diminta Anggra dihapus dari scope pada 22 November 2026. Status: **pending**, menunggu konfirmasi Andika.
Rancangan alurnya (lane N, layar F-33) sudah dihapus dari file desain.

## Keputusan yang masih diperlukan

Penyedia login; izin owner/member dan reviewer AI; undangan; satu/multi-assignee;
library frontend/backend; voice/realtime teruji; hosting; metode pengingat;
format availability; batas kuota tepat; persetujuan late-joiner; kegagalan pembersihan audio.
Rancangan teknis yang disarankan tidak otomatis menjadi keputusan pengguna.

## Peta dokumen

[[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Draf Abstrak]] ·
[[Coora - Sumber Acuan]] · [[Coora - Roadmap Semifinal dan Final]] ·
[[Coora - Kebutuhan Produk]] · [[Coora - Arsitektur dan Integrasi]] ·
[[Coora - Flowchart Aplikasi]] · [[Coora - Rencana dan Validasi]] ·
[[Coora - Limitasi dan Risiko]] · [[Coora - Penilaian Proyek]] ·
[[Coora - Protokol Memori Bersama]] · [[Coora - Indeks Memori]].
