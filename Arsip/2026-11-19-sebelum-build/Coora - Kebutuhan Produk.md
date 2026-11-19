# Coora — Kebutuhan Produk

Induk: [[PRD]] · Terkait: [[Coora - Produk dan Pengguna]] · [[Coora - Arsitektur dan Integrasi]] · [[Coora - Rencana dan Validasi]]

Semua kebutuhan adalah rancangan, bukan bukti implementasi. Prioritas P0/P1/P2 berasal dari PRD awal dan hanya **usulan**: tim belum menetapkan cakupan MVP akhir. P0 = kandidat inti; P1 = kandidat penting berikutnya; P2 = kandidat lanjutan. Urutan ini tidak menjanjikan tanggal atau rilis.

## Kebutuhan fungsional

| ID | Kebutuhan yang direncanakan | Usulan awal & status |
| --- | --- | --- |
| FR-01 | Pengguna mendaftar dan masuk. | P0 |
| FR-02 | Pengguna membuat workspace kelompok atau proyek. | P0 |
| FR-03 | Pengguna mengundang anggota; tautan atau kode adalah opsi yang perlu diputuskan. | P0 |
| FR-04 | Anggota membuat, melihat, mengubah, dan menghapus tugas sesuai izin. | P0 |
| FR-05 | Tugas memiliki status Not Started, In Progress, atau Completed. | P0 |
| FR-06 | Tugas memiliki penanggung jawab dan deadline; dukungan lebih dari satu penanggung jawab perlu diputuskan. | P0 |
| FR-07 | Anggota dapat memindahkan tugas antarstatus pada Kanban. | P0 |
| FR-08 | Perubahan yang didukung tersimpan otomatis. | P0 (Teruji tim) |
| FR-09 | Perubahan yang didukung tersinkron antaranggota secara real-time. | P1 (Teruji tim) |
| FR-10 | Anggota dapat menambah dan menghapus lampiran pada tugas sesuai izin. | P1 |
| FR-11 | Workspace menyediakan chat teks terkait pekerjaan kelompok. | P1 |
| FR-12 | Workspace menyediakan voice room milik Coora untuk diskusi langsung. | P1 (Teruji tim) |
| FR-13 | Penangkapan audio sementara (in-memory buffer, auto-purge tanpa rekaman permanen) dengan indikator visual dan notifikasi suara (*consent*). | P1 (Kebijakan ditetapkan) |
| FR-14 | Anggota dapat mengaktifkan AI dengan tombol; setelah dihentikan, sistem merangkum diskusi. Tim mengelola Gemini API key di backend dengan batas harian. | P2 (Limit disepakati) |
| FR-15 | AI mengusulkan tugas berdasarkan diskusi. Anggota meninjau dan dapat memperbaiki usulan, termasuk penanggung jawab dan deadline, sebelum tugas ditambahkan ke board. | P2 |
| FR-16 | Kalender menampilkan deadline dan informasi progres yang relevan; pengingat deadline direncanakan. | P1 |
| FR-17 | Pengguna menghubungkan akun Google dan mengakses file yang diizinkan. Editor Docs, Sheets, dan Slides dapat disematkan dan diedit langsung di dalam Coora. | P2 (Teruji tim) |
| FR-18 | Anggota dapat melihat progres pekerjaan; dashboard khusus per anggota masih berupa opsi rancangan. | P1 |

Peran owner dan anggota, detail tugas/deskripsi, serta pengelolaan file workspace termasuk rancangan awal; hak akses dan aturan perubahannya belum diputuskan.

## Alur yang perlu didukung

**Memulai:** masuk → membuat workspace → mengundang anggota → membuat dan menugaskan pekerjaan.

**Diskusi dengan AI:** anggota masuk voice room → mengaktifkan AI → menghentikannya → sistem mengusulkan ringkasan dan tugas → anggota meninjau/memperbaiki → tugas yang disetujui ditambahkan ke board. Bagaimana persetujuan dan penanganan audio dilakukan masih perlu dirancang.

**Melacak progres:** anggota memperbarui status → kelompok melihat tugas dan tenggat pada board, dengan tampilan kalender/progres jika tersedia.

## Kebutuhan nonfungsional awal

- **Keamanan:** autentikasi aman dan akses dibatasi sesuai keanggotaan dan izin; kunci Gemini dikelola di sisi server, bukan dimasukkan pengguna.
- **Privasi:** akses audio dan hasil diskusi dibatasi sesuai kebijakan yang akan dirancang; peserta perlu diberi tahu saat audio ditangkap. Persetujuan, retensi, penghapusan, dan hak akses perlu diputuskan.
- **Keandalan:** perubahan tidak seharusnya hilang; mekanisme penyimpanan, kegagalan jaringan, dan konflik edit perlu diuji.
- **Aksesibilitas:** kontras memadai dan penggunaan keyboard pada web.
- **Performa:** waktu muat board di bawah dua detik pada koneksi normal adalah target awal yang belum divalidasi; kondisi dan cara mengukurnya perlu ditetapkan.
- **Perangkat:** pengalaman web awal harus dapat digunakan dengan baik; mobile dan desktop merupakan rencana lanjutan, tanpa janji kesetaraan fitur atau tanggal.
