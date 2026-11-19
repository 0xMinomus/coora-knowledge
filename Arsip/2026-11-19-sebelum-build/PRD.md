# PRD — Coora Student Space

> Product Requirements Document · Versi 0.2 · Draft · 8 November 2026
>
> Dokumen ini menggabungkan keputusan terbaru dengan rancangan awal. Fitur dan teknologi yang belum diuji bukan klaim bahwa produk sudah tersedia.

> **Pembaruan fase 19 November 2026:** pengguna melaporkan lolos Semifinal dan mulai build. Dua repo kode + satu repo vault bersama telah dipilih. Pembagian peran dan rekomendasi environment ada di [[Coora - Environment Build dan Kolaborasi]]; scope rinci dan kandidat Final Day di sana masih usulan. Isi abstrak tidak diubah dalam sesi ini.

## 1. Ringkasan produk

**Coora Student Space** direncanakan sebagai aplikasi yang membantu mahasiswa mengerjakan tugas kelompok dan proyek bersama. Coora menyatukan workspace, komunikasi, akses dokumen, dan pengelolaan tugas agar anggota lebih mudah melihat tanggung jawab, deadline, dan progres tanpa terus berpindah aplikasi.

| Aspek | Arah saat ini |
| --- | --- |
| Pengguna utama | Mahasiswa yang mengerjakan tugas kelompok atau proyek |
| Masalah | Informasi dan aktivitas tersebar di beberapa aplikasi; tugas, penanggung jawab, dan progres dapat sulit dilacak |
| Platform awal | Web |
| Arah lanjutan | Aplikasi mobile dan versi desktop; platform dan waktunya belum ditetapkan |
| Status | Produk penuh masih dikembangkan; uji editor Google dan voice/realtime dilaporkan berhasil 8–9 Nov 2026 |
| Fokus kerja saat ini | Build Semifinal, environment tim, proposal dan video; lihat [[Coora - Environment Build dan Kolaborasi]] |

## 2. Tujuan dan nilai produk

1. Menyediakan workspace kelompok untuk komunikasi, dokumen, dan tugas dalam satu pengalaman.
2. Memudahkan anggota mengetahui siapa mengerjakan apa, kapan tenggatnya, dan bagaimana progresnya.
3. Membantu kelompok menindaklanjuti diskusi dengan ringkasan dan usulan tugas yang ditinjau anggota.
4. Mengurangi perpindahan konteks antar aplikasi sejauh integrasi yang tersedia memungkinkan.

**Penegasan pengguna 9 November 2026:** fokus inti adalah workspace, Google Docs/Sheets/Slides, voice room, chat room, kalender/jadwal/pengingat, dan Kanban. **AI opsional**, bukan fitur unggulan utama dan bukan syarat memakai kolaborasi dasar.

Coora menggabungkan kemampuan yang biasa digunakan melalui Discord, Notion, dan Google Workspace untuk alur tugas kelompok mahasiswa. Fitur-fitur tersebut tidak diklaim unik secara individual; nilai gabungannya masih perlu divalidasi. Lihat [[Coora - Produk dan Pengguna]].

## 3. Alur utama

1. Pengguna membuat workspace dan mengundang anggota kelompok.
2. Anggota membuat tugas di Kanban, menetapkan penanggung jawab dan deadline, lalu memperbarui status progres.
3. Kelompok berdiskusi melalui chat atau **voice room milik Coora** dan mengakses dokumen yang relevan.
4. Dalam voice room, anggota dapat mengaktifkan AI melalui tombol. Setelah fitur dihentikan, sistem direncanakan membuat ringkasan dan usulan tugas.
5. Anggota memeriksa dan dapat mengubah usulan, termasuk penanggung jawab dan deadline, sebelum tugas ditambahkan ke board.

## 4. Ruang lingkup

Rancangan mencakup akun, workspace dan undangan, Kanban, chat dan voice room, akses dokumen, kalender/pengingat, serta AI opsional untuk hasil diskusi. Web adalah fokus pengembangan awal. Batas fitur MVP dan jadwal tiap fitur **belum disepakati**; prioritas lama dipertahankan sebagai usulan di [[Coora - Kebutuhan Produk]].

- **Google Workspace:** membuka dan mengedit Google Docs, Sheets, dan Slides di dalam Coora tanpa tab baru **telah berhasil diuji oleh tim** (8–9 Nov 2026). Pengguna menghubungkan akun Google mereka via OAuth; akses mengikuti izin file Google Drive.
- **AI & Voice Room:** infrastruktur voice room milik Coora telah berhasil diuji. Tim Coora mengelola Gemini API key di backend dengan batas harian terukur (kuota workspace & pengguna). Audio diproses secara *ephemeral* (in-memory buffer, auto-purge tanpa penyimpanan permanen) dengan indikator notifikasi live. Usulan tugas ditinjau anggota (*human-reviewed*) sebelum masuk ke Kanban board.
- **Di luar fokus awal:** integrasi AI di seluruh produk dan rilis awal mobile/desktop. Monetisasi belum direncanakan pada rilis awal. Coora tidak berupaya menggantikan seluruh fungsi Discord atau Google Workspace.

## 5. Teknologi dan validasi

Frontend pada abstrak live kini **Flutter/Dart**, dipertahankan sesuai perubahan pengguna 10 November 2026. Rencana React/TypeScript/Vite sebelumnya menjadi riwayat. Rancangan awal memakai **Go** untuk backend dan **Supabase PostgreSQL** untuk database; Vercel tercatat sebagai opsi hosting. Uji voice/realtime telah dilaporkan berhasil; skala dan konfigurasi deployment produksi tetap perlu validasi. Detail, risiko, privasi, dan batas integrasi: [[Coora - Arsitektur dan Integrasi]].

Manfaat produk masih berupa hipotesis; survei dan pengujian diperlukan. Target kuantitatif PRD awal belum disetujui sebagai sasaran resmi dan dicatat di [[Coora - Produk dan Pengguna]]. Tahapan dan pertanyaan terbuka ada di [[Coora - Rencana dan Validasi]].

## Peta dokumen

- [[Coora - Environment Build dan Kolaborasi]] — dua repo kode + satu vault, peran tim, workflow AI, setup dan usulan scope semifinal/Final Day.
- [[Coora - Produk dan Pengguna]] — masalah, sasaran, nilai, dan asumsi.
- [[Coora - Kebutuhan Produk]] — fitur, kebutuhan fungsional dan nonfungsional, serta usulan prioritas.
- [[Coora - Arsitektur dan Integrasi]] — stack, AI, Google Workspace, privasi, dan risiko teknis.
- [[Coora - Flowchart Aplikasi]] — diagram alur end-to-end, voice AI, integrasi Google Workspace, dan arsitektur sistem.
- [[Coora - Rencana dan Validasi]] — tahapan awal, pengujian, dan keputusan terbuka.
- [[Coora - Limitasi dan Risiko]] — tracker limitasi teknis, risiko, dan keputusan terbuka (`LR-01` s.d. `LR-09`).
- [[Coora - Draf Abstrak]] — salinan lokal teks abstrak Google Docs terkini dan rincian kata per bagian.
- [[Coora - Survei Mahasiswa]] — checklist revisi kuesioner dan rekap bukti responden nyata.
- [[Coora - Memori Proyek]] — konteks percakapan, survei, abstrak, dan kompetisi.
- [[Coora - Penilaian Proyek]] — riwayat penilaian simulasi, audit rubrik handbook, dan checklist pra-submission.
- [[AGENTS]] — panduan konteks dan aturan kerja asisten AI di workspace ini.
- [[Handbook STACK 2026.pdf]] — sumber resmi persyaratan lomba.

- **9 November 2026 sekitar 20.12 WITA — Revisi menyeluruh:** Google Docs diperbarui ke 34 respons Sheets dan 484 kata; angka bukti 20/19/26/29/9 serta opsi gabungan 22. Workspace, chat/voice, Google Docs/Sheets/Slides, kalender dan Kanban menjadi fokus; AI opsional. Target 40 besok belum diklaim tercapai. Sumber [2], 12 hyperlink, tujuh bagian, identitas dan PDF QA diperiksa. Rincian [[Coora - Laporan Revisi Abstrak]]. Skor belum dihitung ulang.

- **9 November 2026 — Pembeda disetujui pengguna:** Coora diposisikan sebagai workspace untuk tugas kelompok mahasiswa yang menyatukan komunikasi, file Google yang sudah digunakan, serta pelacakan tugas/jadwal. AI opsional. Bagian 5 Google Docs diselaraskan tanpa klaim manfaat yang sudah terbukti; total **488 kata**, n=34, footer 488. Persetujuan pembagian/rencana pengembangan diakui sudah diberikan pengguna. Tidak ada skor baru. Lihat [[Coora - Draf Abstrak]].

- **10 November 2026:** Snapshot 40 respons terverifikasi; abstrak 492 kata, stack live Flutter/Dart. Pemindahan teks pengguna dipertahankan. Menunggu identitas ketua untuk melengkapi template; [[Coora - Pemeriksaan Rules Final]].
