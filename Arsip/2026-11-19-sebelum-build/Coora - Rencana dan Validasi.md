# Coora — Rencana dan Validasi

## Prioritas terbaru — 19 November 2026, fase build Semifinal

Tim lolos Semifinal menurut laporan pengguna. Andika memimpin proyek dan menyediakan environment; Anggra menangani UI/UX + frontend; Art backend + database; Abilian QA sejak desain hingga pengujian end-to-end. Keputusan: **dua repo kode + satu repo vault bersama**. Pengguna meminta saran, belum meminta pembuatan repository.

Urutan yang disarankan: kickoff/kontrak/aturan akses → setup → satu alur tugas terintegrasi → perluasan inti → stabilisasi demo serta bukti uji proposal/video. Rincian di [[Coora - Environment Build dan Kolaborasi]]. Kandidat tiga paket Final Day: integrasi audio/Gemini, UI peninjauan usulan, penyimpanan usulan disetujui ke Kanban; belum daftar final tim. Tidak ada hasil uji manfaat atau implementasi produk baru yang diverifikasi sesi ini. Bagian preliminary di bawah adalah riwayat.

## Status terbaru — 10 November 2026, 40 respons

**Target 40 terverifikasi tercapai.** Google Docs kini memakai angka **24/23/30/35/12**, serta **26** pemilih gabungan chat/voice bersama board. Profil 39 D3/D4/S1 + 1 D1. Periode 7–10 November 2026, timestamp terakhir 10/11/2026 14:10:25 (Sheet UTC+7). Total teks setelah pembaruan data dan risiko singkat **492 kata**; catatan word count sudah dihapus. Struktur/pemindahan teks pengguna dipertahankan; stack live **Flutter/Dart, Golang dan Supabase PostgreSQL**. Sumber [2] n=40, 12 hyperlink tetap sama. PDF QA dua halaman A4 diperiksa. **Masih menunggu nama ketua tim** untuk penanda leader yang diminta template resmi. Rincian [[Coora - Pemeriksaan Rules Final]] dan [[Coora - Draf Abstrak]]. Semua snapshot n=34/39 di bawah adalah riwayat, bukan keadaan terkini. Tidak ada penilaian skor baru.

## Snapshot terkini — sesudah koreksi terbatas 9 November 2026

- Abstrak Google Docs telah direvisi menyeluruh, **491 kata** termasuk nomor/judul/sitasi; referensi di luar hitungan. Pemeriksaan alternatif pemisahan tanda hubung/dash: 500.
- **34 respons Sheets** (33 D3/D4/S1 + 1 D1). Angka jadwal/anggota pasif/chat/Google/keputusan suara **20/19/26/29/9**; 22 memilih opsi gabungan chat/voice bersama board. Seluruh angka serta Source Acknowledgments [2] sudah sinkron n=34.
- **Inti produk:** workspace, Google Docs/Sheets/Slides, voice room, chat room, kalender/jadwal/pengingat, dan Kanban. **AI opsional**, dengan persetujuan peserta dan peninjauan usulan. Fitur dasar dapat dipakai tanpa AI.
- Uji editor Google dan voice telah dilaporkan berhasil; produk penuh serta manfaat belum diklaim selesai/terbukti.
- Rencana Semifinal 30 November: lengkapi dan uji workspace inti. Bila lolos Final Day 16 Desember: integrasikan ringkasan audio opsional dan hubungkan usulan tugas yang ditinjau ke Kanban. Evaluasi waktu dan kesalahan menemukan pemilik tugas, deadline dan tindak lanjut dibanding alur kerja sekarang; belum ada hasil uji manfaat.
- **Target 40 respons pada 10 November 2026**, bukan hasil yang sudah dicapai. Jika snapshot berubah, seluruh angka dan sumber harus dihitung ulang, bukan hanya ukuran sampel.
- PDF QA dua halaman A4 diperiksa; 12 hyperlink serta identitas dipertahankan. Footer Current word count: 491 words harus dihapus sebelum ekspor submission final. Belum ada submission atau skor baru.
- Lihat [[Coora - Draf Abstrak]] dan [[Coora - Laporan Revisi Abstrak]]. Paragraf dan log versi lama di bawah adalah riwayat, bukan status terkini.

Induk: [[PRD]] · Terkait: [[Coora - Produk dan Pengguna]] · [[Coora - Kebutuhan Produk]] · [[Coora - Arsitektur dan Integrasi]] · [[Coora - Flowchart Aplikasi]] · [[Coora - Limitasi dan Risiko]] · [[Coora - Draf Abstrak]] · [[Coora - Survei Mahasiswa]] · [[Coora - Memori Proyek]] · [[Coora - Penilaian Proyek]]

## Prioritas saat ini: preliminary

1. Abstrak sudah 34 respons dan 484 kata; target 40 pada 10 November perlu rekap ulang bila tercapai.
2. Fokus workspace inti dengan chat, voice, Google Docs/Sheets/Slides, kalender dan Kanban; AI opsional.
3. Rencana abstrak untuk Semifinal: lengkapi/uji inti; sisakan 2–3 pekerjaan substantif Final Day jika lolos. Rincian peran dan implementasi voice perlu dicatat tim.
4. Hapus footer sebelum PDF final dan cek izin sumber, identitas, panjang teks serta layout; belum submission.

## Tahapan produk — usulan, perlu kesepakatan tim

| Tahap | Kandidat pekerjaan | Catatan |
| --- | --- | --- |
| Fondasi web | Akun, workspace, undangan, Kanban, penyimpanan tugas | Cakupan MVP dan urutannya belum disepakati. |
| Kolaborasi web | Chat, sinkronisasi, lampiran, kalender dan pengingat | Prioritas dan dependensi perlu ditentukan. |
| Voice dan AI | Voice room, penangkapan audio, ringkasan dan usulan tugas dengan peninjauan | Voice room mandiri teruji; privasi audio (ephemeral instant purge) & limit harian ditetapkan; AI summary opsional; prioritas mengikuti kesiapan workspace inti. |
| Google Workspace | Koneksi akun dan akses file; eksplorasi editor dalam Coora | **Telah teruji sukses** untuk Google Docs, Sheets, dan Slides di web Coora (8–9 Nov 2026). |
| Lintas perangkat | Aplikasi mobile dan versi desktop | Rencana lanjutan tanpa tanggal atau stack yang dipastikan. |

Tabel ini mengelompokkan pekerjaan, bukan jadwal baku: validasi integrasi dan desain teknis dapat dilakukan lebih awal. Prioritas P0/P1/P2 lama tersedia di [[Coora - Kebutuhan Produk]].

## Pengujian yang dibutuhkan

- **Masalah dan nilai:** survei serta, bila memungkinkan, wawancara mahasiswa tentang alat yang mereka gunakan, kesulitan koordinasi, dan kebutuhan terpenting. Hindari pertanyaan yang menggiring atau menyatakan asumsi sebagai fakta.
- **Google Workspace:** uji tampilan dan pengeditan Docs, Sheets, Slides, perubahan pada file asli, kolaborasi, login, izin, dan perilaku browser. Catat hasil serta batasannya per jenis file.
- **Voice dan AI:** uji penangkapan audio yang disetujui peserta, kualitas ringkasan, usulan tugas, peninjauan, biaya, dan batas harian. Gunakan data sintetis atau yang diizinkan.
- **Fondasi:** uji akses workspace, perubahan status, sinkronisasi, penyimpanan, dan penanganan gangguan jaringan sesuai implementasi aktual.

## Pertanyaan yang masih terbuka

1. Apa batas fitur dan urutan pengembangan MVP web yang disetujui tim?
2. Seberapa jauh Docs, Sheets, Slides, Drive, dan Calendar dapat dan perlu diintegrasikan? Apa alternatif yang diterima jika editor dalam aplikasi tidak layak?
3. Bagaimana audio ditangkap, siapa yang diberi tahu atau harus menyetujui, apakah disimpan, dan kapan dihapus?
4. Siapa yang berhak meninjau/menyetujui usulan AI, dan bagaimana menangani tugas tanpa penanggung jawab atau deadline yang jelas?
5. Berapa batas AI harian, berlaku per pengguna atau workspace, dan bagaimana biaya dikendalikan?
6. Apa batas anggota workspace, peran, dan hak akses? Apakah tugas dapat ditugaskan ke beberapa orang?
7. Teknologi dan hosting apa yang mendukung voice dan realtime secara layak? Bagaimana storage dan deployment ditangani?
8. Metrik dan target apa yang digunakan setelah ada baseline nyata? Kapan mobile dan desktop dikerjakan?

## Risiko utama

- **Cakupan terlalu luas:** pilih MVP berdasarkan kebutuhan dan kapasitas tim.
- **Editor Google dalam aplikasi & voice room:** *Terselesaikan*: pengujian tim telah membuktikan keduanya berhasil berjalan di web Coora.
- **Privasi dan biaya AI:** *Terselesaikan*: kebijakan zero permanent storage (instant purge), live consent banner, dan limit harian telah ditetapkan.
- **Kualitas hasil AI:** wajibkan peninjauan anggota sebelum usulan menjadi tugas.

- **9 November 2026 sekitar 20.12 WITA — Revisi menyeluruh:** Google Docs diperbarui ke 34 respons Sheets dan 484 kata; angka bukti 20/19/26/29/9 serta opsi gabungan 22. Workspace, chat/voice, Google Docs/Sheets/Slides, kalender dan Kanban menjadi fokus; AI opsional. Target 40 besok belum diklaim tercapai. Sumber [2], 12 hyperlink, tujuh bagian, identitas dan PDF QA diperiksa. Rincian [[Coora - Laporan Revisi Abstrak]]. Skor belum dihitung ulang.

- **9 November 2026 — Koreksi terbatas sesuai instruksi pengguna:** Frasa studi diperjelas menjadi studi dengan tugas menulis asinkron yang disimulasikan. Manual collaboration diganti menjadi core workspace yang tetap dapat digunakan tanpa AI. Tim kembali mengonfirmasi Google Docs/Sheets/Slides dapat diedit **real-time di dalam Coora tanpa tab baru**; keterangan ini dimasukkan di Bagian 6. Bagian 7 kini menyebut dua pekerjaan Final Day dari rencana yang sudah tercatat: integrasi ringkasan audio **opsional** dan penghubungan usulan tugas yang telah ditinjau ke Kanban; workspace inti tetap fokus Semifinal. Pengguna menegaskan bagian jadwal dan kebijakan tidak menyimpan audio percakapan sudah sesuai; kedua bagian dipertahankan. **Total 491 kata** (51/32/80/116/58/69/85), atau 500 jika kata bertanda hubung/dash dipisah. Footer live 491; n=34 dan 12 hyperlink tetap sama. Skor 86 adalah evaluasi versi sebelumnya, tidak dihitung ulang pada koreksi ini. Lihat [[Coora - Draf Abstrak]] dan [[Coora - Laporan Revisi Abstrak]].

- **9 November 2026 — Pembeda disetujui pengguna:** Coora diposisikan sebagai workspace untuk tugas kelompok mahasiswa yang menyatukan komunikasi, file Google yang sudah digunakan, serta pelacakan tugas/jadwal. AI opsional. Bagian 5 Google Docs diselaraskan tanpa klaim manfaat yang sudah terbukti; total **488 kata**, n=34, footer 488. Persetujuan pembagian/rencana pengembangan diakui sudah diberikan pengguna. Tidak ada skor baru. Lihat [[Coora - Draf Abstrak]].

- **9 November 2026 — Koreksi dosen sastra Inggris:** Pengguna menyampaikan koreksi tanda baca sebelum and, kapitalisasi singkatan, dan rujukan subjek/artikel Bagian 7. Readback live Bagian 5 sudah berbunyi “tasks [4], and AI meeting notes”; tidak ditemukan titik sebelum and, sehingga koma dipertahankan. Semua AI/API pada teks sudah kapital dan dipertahankan; penulisan baku OAuth tidak diubah. Bagian 7 diubah menjadi “For the Semifinal (30 November), the team plans to complete and test…” serta “If selected for the Final Day (16 December), it would…”. **Total 491 kata**, Bagian 7 88 kata; n=34 dan 12 hyperlink sama. Footer 491 serta [[Coora - Draf Abstrak]] disinkronkan. Penilaian 86/100 tetap penilaian sebelumnya; tidak ada penilaian baru pada koreksi bahasa ini. PDF QA lama belum diekspor ulang pada perubahan terbatas ini.
