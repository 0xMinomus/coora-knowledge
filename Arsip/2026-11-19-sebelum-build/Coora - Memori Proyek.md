# Coora Student Space — Memori Proyek

## Status terbaru — 19 November 2026, lolos Semifinal

- **Laporan pengguna:** tim 0xAlpha lolos Semifinal dan mulai fase build. Riwayat Preliminary di bawah tetap arsip, bukan fokus kerja saat ini.
- **Peran:** Andika project lead/PM (stack, roadmap, repo/environment, akses AI, kebutuhan dan pertemuan tim); Abilian QA (perspektif juri dan pengguna, pengujian end-to-end dan UX); Anggra UI/UX + frontend; Art backend + database.
- **Keputusan pengguna:** dua repository kode terpisah (frontend/backend) dan **satu repository vault bersama**. Pengguna menyetujui repo ketiga khusus vault. Nama `coora-frontend`, `coora-backend`, `coora-knowledge` dan clone berdampingan adalah rekomendasi.
- **Penegasan lanjutan 19 November:** repo direncanakan berada di akun Andika; anggota mendapat akses kerja tanpa menunggu approval Andika untuk pekerjaan rutin. `AGENTS.md` pengarah frontend/backend ditetapkan tidak boleh dihapus/diedit anggota atau AI tanpa instruksi eksplisit pengguna. Belum ada permission atau proteksi teknis yang dikonfigurasi. Draf pengguna menyebut nama bertitik; disarankan repo vault bernama `coora-knowledge` agar tidak tertukar dengan folder konfigurasi `.obsidian`. Klaim AI “tidak akan lupa” tidak dijadikan jaminan; konsistensi tetap memerlukan pembacaan dan sinkronisasi vault.
- **Batas sesi:** pengguna meminta saran saja. Belum membuat repo, mengundang anggota, menyediakan layanan, atau mengubah kode produk. Catatan lokal diperbarui.
- Stack acuan tetap **Flutter/Dart, Go, Supabase PostgreSQL** dari abstrak terakhir. Auth, library, versi toolchain dan hosting belum dikunci lewat sesi ini.
- Keluaran semifinal: proposal Inggris (maksimal 10 halaman isi, dengan pengecualian sesuai handbook), video maksimal 2 menit; perlu membedakan yang selesai dan belum. Bobot 25/25/20/20/10 terkonfirmasi dari handbook lokal. Tidak ada nilai semifinal baru.
- Pengguna menegaskan masih harus ada pekerjaan substantif untuk Final Day. Tiga kandidat paket dalam [[Coora - Environment Build dan Kolaborasi]] mengikuti arah abstrak: pipeline audio/Gemini, UI peninjauan usulan, integrasi usulan disetujui ke Kanban. **Belum menjadi daftar tugas final yang disepakati tim.**
- Satu vault menjadi acuan dokumentasi bersama; chat AI tidak otomatis berbagi ingatan. Repo kode perlu instruksi eksplisit untuk membaca vault dan tim perlu menyinkronkan versi. Kontrak API berversi diperlukan agar frontend/backend dapat berjalan paralel.

Rincian rekomendasi setup, workflow, tanggung jawab, dan batas klaim: [[Coora - Environment Build dan Kolaborasi]]. Data survei/abstrak tidak diubah atau dibaca ulang dari layanan live pada sesi ini.

## Status terbaru — 10 November 2026, 40 respons

**Target 40 terverifikasi tercapai.** Google Docs kini memakai angka **24/23/30/35/12**, serta **26** pemilih gabungan chat/voice bersama board. Profil 39 D3/D4/S1 + 1 D1. Periode 7–10 November 2026, timestamp terakhir 10/11/2026 14:10:25 (Sheet UTC+7). Total teks setelah pembaruan data dan risiko singkat **492 kata**; catatan word count sudah dihapus. Struktur/pemindahan teks pengguna dipertahankan; stack live **Flutter/Dart, Golang dan Supabase PostgreSQL**. Sumber [2] n=40, 12 hyperlink tetap sama. PDF QA dua halaman A4 diperiksa. **Ketua I Komang Andika Putra sudah ditandai (team leader)** sesuai konfirmasi pengguna. Rincian [[Coora - Pemeriksaan Rules Final]] dan [[Coora - Draf Abstrak]]. Semua snapshot n=34/39 di bawah adalah riwayat, bukan keadaan terkini. Tidak ada penilaian skor baru.

## Pembaruan terbaru — 10 November 2026, 39 respons terverifikasi

Pengguna melaporkan 40 responden. Pembacaan Sheet menunjukkan **39 baris respons**, yaitu baris 2–40; baris 1 adalah header. Rentang A35:R140 memastikan tidak ada respons pada baris 41–140. Tidak diasumsikan bahwa jumlah baris sama dengan jumlah responden. Timestamp terakhir 10/11/2026 12:11:15 (timezone Sheet UTC+7). Profil: 38 Mahasiswa D3/D4/S1 + 1 D1. Respons ke-40 belum tercakup pada Sheet yang terbaca.

| Temuan | Jumlah / 39 | Persentase |
| --- | ---: | ---: |
| Sulit mencari jadwal bersama | 24 | 61,5% |
| Memantau anggota pasif | 22 | 56,4% |
| Mencatat tugas di chat | 30 | 76,9% |
| Menggunakan Docs/Sheets/Slides | 34 | 87,2% |
| Kesepakatan suara lupa dicatat | 11 | 28,2% |
| Memilih gabungan chat/voice bersama board | 26 | 66,7% |

Bagian 3 dan sumber [2] Google Docs telah disinkronkan ke **n=39**, periode **7–10 November 2026**, total Bagian 1–7 tetap **491 kata**. Sebelum penyuntingan, n=40 sudah tertulis live tetapi angka temuannya masih n=34; kini denominator dan numerator sama-sama sesuai data yang dapat diverifikasi. 12 hyperlink dipertahankan. Skor 86 tetap evaluasi versi sebelumnya; tidak dinilai ulang pada pembaruan data ini. Lihat [[Coora - Draf Abstrak]]. Snapshot arsip: `outputs/survei-20261110/Survei - snapshot 39 respons.csv`. Catatan n=34 di bawah adalah riwayat.

## Snapshot terkini — sesudah koreksi terbatas 9 November 2026

- Abstrak Google Docs telah direvisi menyeluruh, **491 kata** termasuk nomor/judul/sitasi; referensi di luar hitungan. Pemeriksaan alternatif pemisahan tanda hubung/dash: 500.
- **34 respons Sheets** (33 D3/D4/S1 + 1 D1). Angka jadwal/anggota pasif/chat/Google/keputusan suara **20/19/26/29/9**; 22 memilih opsi gabungan chat/voice bersama board. Seluruh angka serta Source Acknowledgments [2] sudah sinkron n=34.
- **Inti produk:** workspace, Google Docs/Sheets/Slides, voice room, chat room, kalender/jadwal/pengingat, dan Kanban. **AI opsional**, dengan persetujuan peserta dan peninjauan usulan. Fitur dasar dapat dipakai tanpa AI.
- Uji editor Google dan voice telah dilaporkan berhasil; produk penuh serta manfaat belum diklaim selesai/terbukti.
- Rencana Semifinal 30 November: lengkapi dan uji workspace inti. Bila lolos Final Day 16 Desember: integrasikan ringkasan audio opsional dan hubungkan usulan tugas yang ditinjau ke Kanban. Evaluasi waktu dan kesalahan menemukan pemilik tugas, deadline dan tindak lanjut dibanding alur kerja sekarang; belum ada hasil uji manfaat.
- **Target 40 respons pada 10 November 2026**, bukan hasil yang sudah dicapai. Jika snapshot berubah, seluruh angka dan sumber harus dihitung ulang, bukan hanya ukuran sampel.
- PDF QA dua halaman A4 diperiksa; 12 hyperlink serta identitas dipertahankan. Footer Current word count: 491 words harus dihapus sebelum ekspor submission final. Belum ada submission atau skor baru.
- Lihat [[Coora - Draf Abstrak]] dan [[Coora - Laporan Revisi Abstrak]]. Paragraf dan log versi lama di bawah adalah riwayat, bukan status terkini.

Terakhir diperiksa pada 9 November 2026 sekitar 20.12 WITA; lihat snapshot terbaru di atas.

## Tautan dan dokumen utama

- [[PRD]] — PRD versi 0.2, diperbarui berdasarkan keputusan terbaru; menjadi pusat tautan dokumen produk.
- [[AGENTS]] — panduan konteks wajib baca dan aturan kerja asisten AI di workspace ini.
- [[Coora - Draf Abstrak]] — salinan lokal teks abstrak Google Docs terkini dan rincian jumlah kata per bagian.
- [[Coora - Survei Mahasiswa]] — checklist 8 perbaikan Google Form survei dan rekap bukti responden nyata.
- [[Coora - Produk dan Pengguna]] · [[Coora - Kebutuhan Produk]] · [[Coora - Arsitektur dan Integrasi]] · [[Coora - Flowchart Aplikasi]] · [[Coora - Rencana dan Validasi]] · [[Coora - Limitasi dan Risiko]] — rincian PRD, alur sistem, dan tracker risiko yang saling terhubung.
- [[Coora - Audit Laporan Claude]] — pemeriksaan kritik Claude, prompt, data survei live, dan hitungan kata terbaru.
- [[Coora - Penilaian Proyek]] — catatan khusus riwayat penilaian simulasi, audit rubrik handbook, dan checklist pra-submission.
- [[Handbook STACK 2026.pdf]] — handbook lomba yang digunakan dalam percakapan.
- [Draft abstrak Coora di Google Docs](https://docs.google.com/document/d/1H6B-nWIKqCgIVRTQubHWkpY2UTS-3kum3HW9H_QZ9Ws/edit?tab=t.0).
- [Form survei kerja kelompok](https://docs.google.com/forms/d/e/1FAIpQLSf2DV4EtdEwuh2TheTeOXbcg0qJ7tDEmnDgEhVT6r2KFdWEBQ/viewform?usp=dialog).

## Identitas tim dan kompetisi

- Nama tim **0xAlpha**.
- Nama proyek **Coora Student Space** (tabel pada draft Google Docs juga sudah memakai **Coora Student Space**).
- Case yang dipilih **Case 1: Smarter Campus and Learning**.
- Anggota yang tercantum dan telah dikonfirmasi pengguna: I Komang Andika Putra, A.A. Anggra Krishna Dananjaya, Kadek Sabda Abilian, dan Art Darrell Ridel Rumagit.
- Pengguna menyampaikan pada 8 November 2026 bahwa urusan administrasi pendaftaran dan kelengkapan promosi sudah diselesaikan, sehingga tinggal menyelesaikan dan mengumpulkan abstrak (ketua tim dikonfirmasi 10 November 2026: I Komang Andika Putra).

## Gambaran produk

Coora direncanakan sebagai ruang kerja kelompok bagi mahasiswa yang mengerjakan tugas kuliah atau proyek bersama. Tujuan utamanya adalah menggabungkan komunikasi, akses dokumen, dan pengelolaan tugas dalam satu aplikasi, sehingga anggota lebih mudah menemukan informasi dan mengikuti progres pekerjaan.

Masalah ini berasal dari pengalaman dan pengamatan awal pengguna. Kelompok dapat memakai aplikasi berbeda untuk chat, panggilan suara, dokumen, dan tugas. Informasi yang tersebar dapat membuat penanggung jawab dan status tugas sulit dipantau, sehingga pekerjaan kelompok terhambat. Survei eksploratif kini mencakup 34 respons; tidak membuktikan prevalensi seluruh mahasiswa.

Target awal yang ditegaskan pengguna adalah **mahasiswa** yang mengerjakan tugas kelompok atau proyek. PRD juga menyebut pelajar; cakupan tersebut belum menjadi fokus utama yang terakhir disampaikan. Tim dapat berasal dari kelompok kelas, sedangkan cakupan organisasi atau kepanitiaan sebagai target awal belum diputuskan secara khusus.

### Alur produk yang direncanakan

1. Seorang pengguna membuat workspace proyek dan mengundang anggota kelompok.
2. Kelompok membuat tugas pada Kanban board, mengatur penanggung jawab dan deadline, lalu memperbarui status untuk menunjukkan progres.
3. Anggota berkomunikasi melalui chat dan **voice room milik Coora**.
4. Dokumen kelompok diharapkan dapat diakses dan diedit di dalam Coora melalui integrasi Google Workspace. Uji editor telah dikonfirmasi berhasil oleh tim 8–9 November 2026; produksi penuh tetap perlu validasi.
5. Dalam voice room, anggota dapat mengaktifkan fitur AI dengan tombol. Ketika fitur dihentikan, AI direncanakan merangkum diskusi dan mengusulkan tugas.
6. Anggota meninjau dan dapat memperbaiki penanggung jawab serta deadline usulan sebelum tugas ditambahkan ke board.

Alur produk penuh masih rancangan; uji editor Google dan voice/realtime telah dikonfirmasi tim. AI opsional, bukan fitur utama.

### Fitur lain dalam PRD dan sketsa

- Login, workspace kelompok, undangan lewat tautan atau kode, serta peran pemilik dan anggota.
- Status Kanban **Not Started**, **In Progress**, dan **Completed**, dengan detail tugas dan kemungkinan lampiran.
- Auto-save, sinkronisasi perubahan, kalender, pengingat deadline, dan tampilan progres anggota.
- Integrasi dokumen dan kalender Google, chat teks, voice room, serta fitur AI untuk hasil diskusi.
- Prioritas dan kemampuan setiap fitur pada versi pertama masih perlu disepakati bersama tim. Daftar PRD bukan bukti bahwa fitur sudah dibuat.

## Keputusan teknis terbaru

- **Tahap awal:** aplikasi web. Frontend pada abstrak live kini **Flutter/Dart** (perubahan pengguna, 10 November 2026); rencana React/TypeScript/Vite sebelumnya menjadi riwayat.
- **Backend dan data:** Go dan Supabase PostgreSQL sebagaimana tercantum dalam PRD. PRD merencanakan akses database melalui backend tradisional.
- **Voice room & sinkronisasi real-time:** **telah diuji & berhasil** oleh tim (8–9 Nov 2026).
- **Integrasi Google Workspace:** **telah diuji & berhasil** oleh tim (8–9 Nov 2026) untuk penyematan editor interaktif Google Docs, Sheets, dan Slides di web Coora.
- **Gemini API:** tim Coora menyediakan dan mengelola API key di backend serta menanggung pemakaian yang timbul. Pengguna telah menyetujui penetapan batas penggunaan harian (rekomendasi kuota: 5 sesi atau akumulasi 60 menit per workspace per hari, max 3 pemicuan per user, dengan graceful fallback ke manual).
- **Google Workspace OAuth:** pengguna menghubungkan akun Google mereka sendiri dan memberikan izin untuk file yang dipilih melalui Drive scopes dan Docs, Sheets, Slides APIs.
- **Hosting:** Vercel (frontend) + server backend Go/realtime.

### Integrasi Google Workspace (Tervalidasi 8–9 Nov 2026)

Pengguna ingin Google Docs, Sheets, dan Slides tampil serta dapat diedit langsung di dalam Coora tanpa membuka tab baru. Pada 8–9 November 2026, tim telah melakukan pengujian langsung dan mengonfirmasi bahwa penyematan dan pengeditan Docs, Sheets, dan Slides di dalam web Coora dapat berjalan dengan baik. Pengguna menghubungkan akun Google mereka via OAuth untuk memberikan izin akses file.

Dokumentasi yang dirujuk mencakup [Google Docs API](https://developers.google.com/workspace/docs/api/concepts/request-response), [Google Sheets API](https://developers.google.com/workspace/sheets/api/guides/values), [Google Slides API](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/batchUpdate), dan [izin Google Drive](https://developers.google.com/workspace/drive/api/guides/api-specific-auth).

### AI, biaya, dan kebijakan privasi audio

- **Limit harian AI (Disetujui 9 Nov 2026):** API key dikelola aman di backend. Tim menetapkan limit harian (kuota 5 sesi / 60 menit per workspace per hari; batas pemicuan 3 kali per anggota) guna mencegah lonjakan biaya, dengan pesan ramah saat kuota habis tanpa mengganggu fitur non-AI.
- **Kebijakan privasi audio (Disetujui resmi tim pada 9 Nov 2026):**
  1. *Zero Permanent Storage (Ephemeral Processing):* Coora tidak menyimpan rekaman audio permanen. Audio hanya ditampung sementara di in-memory buffer backend saat tombol AI ditekan, lalu dihapus otomatis seketika (*instant purge*) setelah ringkasan dan draf tugas diterima dari Gemini. Hanya teks ringkasan dan tugas yang disetujui anggota yang disimpan ke database.
  2. *Live Consent & Transparansi:* Indikator visual merah mencolok (`● AI Assistant Active`) tampil pada antarmuka semua peserta voice room disertai bunyi notifikasi singkat (*audio chime*). Peserta bebas membisukan mikrofon (*mute*) atau meminta AI dihentikan jika rapat beralih ke hal rahasia.
  3. *Sanitasi PII & Data Sintetis untuk Lomba:* Prompt sistem backend diarahkan menyaring data pribadi sensitif. Seluruh materi video demo Semifinal dan presentasi Final Day STACK 2026 wajib menggunakan data sintetis (skenario tugas fiktif) demi mematuhi Gemini API Terms dan integritas kompetisi.
- Rujukan: [Gemini Audio Understanding](https://ai.google.dev/gemini-api/docs/audio), [keamanan API key Gemini](https://ai.google.dev/gemini-api/docs/api-key), dan [Gemini API Terms](https://ai.google.dev/gemini-api/terms).

## Perubahan dari PRD versi 0.1

PRD versi 0.2 telah diperbarui berdasarkan keputusan terbaru pengguna. Perubahan penting dari versi 0.1 adalah:

- Frontend web direncanakan dengan React, TypeScript, dan Vite; versi 0.1 menyebut Flutter sebagai frontend bersama.
- API key Gemini disediakan dan dikelola tim Coora; versi 0.1 menyebut pengguna memasukkan API key masing-masing.
- AI menghasilkan **usulan** tugas yang ditinjau anggota sebelum masuk board. Versi 0.1 menyebut pembagian tugas otomatis dan peninjauan oleh ketua; aturan persetujuan peran belum dirinci lebih lanjut.
- Sasaran utama yang ditegaskan adalah mahasiswa; versi 0.1 juga menyebut pelajar.

Dokumen ini mencatat riwayat dan progres; gunakan [[PRD]] serta catatan turunannya untuk spesifikasi produk terkini.

## Status abstrak

Lihat snapshot terkini di awal catatan dan [[Coora - Draf Abstrak]]: **492 kata, 40 respons terverifikasi**, AI opsional.

## Penilaian abstrak terbaru

**86/100**, simulasi Preliminary pada versi n=34 dan 484 kata. Rincian rubrik serta syarat finalisasi di [[Coora - Penilaian Proyek]]. Bukan nilai resmi atau jaminan lolos.

## Penilaian abstrak historis (sebelum survei selesai)

Simulasi penilaian terhadap rubrik [[Handbook STACK 2026.pdf]] (bukan nilai resmi atau prediksi kelulusan). Setelah pengujian integrasi Google Workspace dan voice room berhasil (8–9 November 2026), skor historis Feasibility meningkat dari 12 ke **14/15**, menaikkan total skor dari **74/100** menjadi **76/100** (**60/70** di luar Bagian 3). Rincian lengkap dan riwayat tiap revisi dicatat di [[Coora - Penilaian Proyek]].

| Kriteria preliminary | Bobot | Simulasi terakhir | Catatan |
| --- | ---: | ---: | --- |
| Problem Clarity | 30 | 16 | Ada riset eksternal [1], tetapi bukti langsung Coora dan Bagian 3 masih placeholder fiktif *StudyNook*. |
| Fit to the Selected Case | 20 | 18 | Masalah, pengguna, dan target evaluasi Case 1 pada Bagian 7 sudah jelas dan selaras. |
| Value and Originality | 25 | 20 | Pain point alur terpisah dan pembeda Coora di Bagian 5 sudah tajam; tetap perlu validasi lanjutan. |
| Feasibility | 15 | **14** | **Naik (+2)**: embedding Google Docs/Sheets/Slides dan voice room mandiri telah berhasil diuji langsung oleh tim. |
| Abstract Clarity | 10 | 8 | Sitasi [1]–[11] rapi & terverifikasi semua; tinggal mengganti Bagian 3 dan menghapus baris footer word count. |
| **Total** | **100** | **76** | Proyeksi **87–91 / 100** setelah Bagian 3 diisi bukti nyata dan baris word count dihapus. |

## Survei: status dan hasil tinjauan

Pengguna menyampaikan pada 9 November 2026 bahwa kuesioner Google Form sudah menerima respons nyata dari mahasiswa dan datanya sedang diolah oleh rekan tim. Hasil rekapitulasi data nyata akan digunakan untuk menyusun Bagian 3 abstrak secara proporsional. Checklist perbaikan dan tempat pencatatan data nyata tersedia di [[Coora - Survei Mahasiswa]].

Perbaikan yang disarankan sebelum distribusi:

1. **Nomor 15** masih menanyakan pengguna memasukkan API key sendiri dan menyebut fitur tanpa biaya langganan. Ini bertentangan dengan keputusan terbaru bahwa tim Coora mengelola key. Ganti dengan pertanyaan netral tentang minat memakai ringkasan diskusi dan usulan tugas yang dapat ditinjau.
2. **Nomor 2** belum menyediakan pilihan tidak pernah dan mencampur satuan per semester, per bulan, serta frekuensi rapat. Gunakan satu ukuran yang konsisten.
3. **Nomor 5 dan 8** perlu menyelaraskan kata “paling sering” atau “biasanya” dengan apakah responden boleh memilih satu atau beberapa aplikasi.
4. **Nomor 9–12** perlu mengurangi pertanyaan yang menggabungkan beberapa hal. Nomor 12 mengasumsikan semua kelompok memakai papan tugas; berikan opsi tidak berlaku bila diperlukan.
5. **Nomor 13** perlu opsi kesulitan mengetahui penanggung jawab atau status tugas dan opsi lainnya. Pilihan “tidak ada kendala” perlu diperlakukan terpisah dari pilihan masalah lain. Hindari menganggap penyebab lupa deadline pasti karena tidak ada pengingat.
6. **Nomor 14** dapat membatasi jumlah fitur terpenting dan memisahkan chat dari voice room serta file dari kalender. Deskripsi AI perlu menyatakan tugas berupa usulan yang ditinjau.
7. **Nomor 16** dapat dibuat netral dengan membolehkan jawaban bahwa responden tidak mengalami kendala.
8. Form mencakup siswa sekolah dan mahasiswa. Jika keduanya tetap menjadi responden, pisahkan hasil mahasiswa saat menggunakannya untuk target awal Coora.

Saat ada respons nyata, catat jumlah responden dan jawaban yang benar-benar diterima. Gunakan hasil tersebut secara proporsional dan jangan menggambarkan sampel kecil sebagai bukti seluruh mahasiswa.

## Aturan preliminary yang relevan

Menurut handbook yang diunggah:

- Abstrak harus berbahasa Inggris, berisi **300–500 kata**, diserahkan sebagai PDF tanpa cover terpisah, dan mencantumkan nama tim, judul proyek, case, serta anggota.
- Jelaskan masalah, pengguna, pengamatan atau bukti, solusi dan alur, teknologi yang direncanakan, manfaat, serta rencana pengembangan yang layak. Survei tidak disebut sebagai bentuk bukti yang wajib; pengamatan yang nyata dapat digunakan.
- Preliminary meminta satu abstrak dan bukti twibbon setiap anggota. Gabungkan bukti seluruh anggota dalam satu PDF yang memuat nama, akun Instagram, URL postingan, dan screenshot postingan serta identitas akun. Postingan harus tetap dapat diverifikasi.
- Sebagai persyaratan pendaftaran, setiap anggota juga diminta mengunggah poster resmi, membagikan pesan broadcast resmi ke tiga grup chat berbeda, dan mengikuti Instagram @gdgocitb. Pengguna menyampaikan pada 8 November 2026 bahwa urusan administrasi ini sudah diselesaikan.
- Prototipe, proposal, video, deck, dan deklarasi orisinalitas bertanda tangan belum menjadi syarat preliminary.
- Hasil riset dan progres harus dilaporkan akurat. Fitur yang direncanakan tidak boleh ditampilkan sebagai sudah selesai.
- Bantuan AI yang bersifat material harus diungkapkan dalam proposal dan README produk, termasuk alat serta perannya, sesuai tahap yang berlaku. Tim tetap bertanggung jawab memahami dan mengoreksi pekerjaannya.
- Jika masuk Final Day, finalis membawa prototipe yang sudah sebagian dikembangkan dan menyisakan 2–3 tugas substantif untuk sesi build. Rencana spesifik tim masih perlu disepakati.
- Pendaftaran awal dan preliminary gratis. Tim yang lolos ke semifinal perlu membayar biaya per tim; jumlah dan tenggatnya diumumkan bersama pengumuman semifinal. Handbook mencantumkan total hadiah sekitar Rp5.000.000.

### Jadwal dari handbook

Handbook menyatakan jadwal dapat berubah melalui pengumuman resmi. Waktu deadline yang tercantum adalah 23.59 WIB pada tanggal terkait.

| Tahap | Tanggal di handbook |
| --- | --- |
| Pendaftaran awal | 20 Oktober–7 November 2026 |
| Submission preliminary | 10 November 2026, 23.59 WIB / 11 November 2026, 00.59 WITA |
| Pengumuman semifinal | 18 November 2026 |
| Submission semifinal | 30 November 2026 |
| Pengumuman Top 10 | 7 Desember 2026 |
| Pengembangan produk | 7–16 Desember 2026 |
| Final Day | 16 Desember 2026 |

## Langkah berikutnya

1. Kumpulkan respons menuju target 40 pada 10 November 2026; hitung ulang seluruh angka bila snapshot berubah.
2. Dokumentasikan pembagian peran dan implementasi inti, dengan AI opsional.
3. Hapus footer hitungan sebelum PDF final, periksa sumber/izin akses serta kata, lalu submit sebelum 10 November 2026 23.59 WIB (11 November 00.59 WITA).

## Preferensi kerja pengguna

- Gunakan bahasa Indonesia saat berdiskusi.
- Untuk abstrak, gunakan bahasa Inggris yang alami, jelas, dan sesuai handbook.
- Tulis langsung pada Google Docs saat pengguna memintanya.
- **Selalu perbarui file Markdown Obsidian di vault proyek setiap kali ada perubahan dokumen, keputusan, atau progres baru**, dan catat riwayat penilaian di [[Coora - Penilaian Proyek]].
- Pisahkan fakta, hasil riset eksternal, pengamatan tim, rencana, dan hal yang belum diuji. Jangan mengarang hasil survei.
- Bagian 3 sebelumnya diminta untuk dibiarkan sampai data tersedia; baca instruksi terbaru sebelum mengubahnya.

- **9 November 2026 — Pembaruan survei:** Pengguna melaporkan 29 responden dan menunggu 1 tambahan menuju 30. Data jawaban belum tersedia untuk diperiksa melalui workspace/Drive terhubung; jumlah mahasiswa dan temuan belum diverifikasi. Analisis diminta dalam bentuk tabel. Lihat [[Coora - Survei Mahasiswa]].

- **9 November 2026 — Jumlah respons terbaru:** Pengguna mengonfirmasi 30 responden. Jumlah ini berdasarkan laporan pengguna; data jawaban belum diterima untuk verifikasi, segmentasi mahasiswa, dan penghitungan tabel analisis. Lihat [[Coora - Survei Mahasiswa]].

- **9 November 2026 — Analisis CSV survei:** Data mentah diberikan pengguna dan berisi **29 respons**, meskipun form live dilaporkan 30. Profil: 28 Mahasiswa D3/D4/S1 + 1 D1. Jadwal bersama 17/29; anggota pasif 15/29; catatan tugas di chat 22/29; pengguna Docs/Sheets/Slides 25/29; skor minat AI 4–5 sebanyak 25/29. Lihat [[Coora - Analisis Survei]] dan [[Coora - Survei Mahasiswa]] untuk metode dan batas interpretasi. Bagian 3 Google Docs belum diubah dan skor simulasi belum dihitung ulang. Respons ke-30 menunggu ekspor baru.

- **9 November 2026, 17.31 WITA — Bagian 3 disinkronkan:** Atas instruksi eksplisit pengguna, Bagian 3 Google Docs tab `t.0` diisi survei nyata n=29 (17 kendala jadwal, 15 memantau anggota, 22 mencatat di chat, 25 memakai Google Docs/Sheets/Slides), dengan batas generalisasi sampel. Hitungan terprogram Bagian 1–7 termasuk nomor/judul/sitasi = **468 kata**; Bagian 3 = **73 kata** (koreksi perkiraan 80). Catatan live `Current word count: 500 words`. Google Sans, heading biru, dan 11 hyperlink dipertahankan. [[Coora - Draf Abstrak]] tersinkron. Skor simulasi belum dihitung ulang; PDF final belum diekspor. Respons ke-30 menunggu ekspor baru.

- **9 November 2026, 17.34 WITA — Referensi survei & 490 kata:** Survei tim ditambahkan pada Source Acknowledgments sebagai **[2] 0xAlpha (2026)**, data internal belum dipublikasikan, periode 7–9 November 2026, n=29 dari CSV yang diberikan; judul ditautkan ke Google Form. Referensi lama [2]–[11] menjadi [3]–[12] dan sitasi di teks disesuaikan agar urutan kemunculan tetap konsisten. Bagian 3 ditambah bukti 7/29 responden tentang kesepakatan suara yang lupa dicatat dan relevansinya pada peninjauan hasil diskusi. **Total Bagian 1–7 490 kata; Bagian 3 95 kata** (termasuk nomor/judul/sitasi, tidak termasuk referensi). Footer live menjadi `Current word count: 490 words`; 12 hyperlink, Google Sans, dan heading biru dipertahankan. PDF belum diekspor; skor simulasi tidak dihitung ulang. Lihat [[Coora - Draf Abstrak]] dan [[Coora - Analisis Survei]].

- **9 November 2026 — Tautan sumber survei diperbarui:** Atas instruksi pengguna, hyperlink judul survei pada Source Acknowledgments [2] Google Docs diganti ke [Google Sheets jawaban](https://docs.google.com/spreadsheets/d/116CQpVaWIxlZ8a8_f8EYem-Nl437PP4PCIQR-O4KDOg/edit?gid=1035106661#gid=1035106661). Metadata mengonfirmasi tab Form Responses 1 (`gid=1035106661`). Data live tidak dihitung ulang pada perubahan tautan ini; basis abstrak tetap 29 respons CSV, total Bagian 1–7 tetap **490 kata**. Lihat [[Coora - Draf Abstrak]] dan [[Coora - Survei Mahasiswa]].

- **9 November 2026 — Terjemahan kalimat tambahan Bagian 3:** “Most respondents want multiple features combined within a single application.” Tepat **10 kata**; ditulis granular pada Google Docs, total Bagian 1–7 kini **500 kata**, footer diperbarui dan [[Coora - Draf Abstrak]] disinkronkan. Dokumen live juga menunjukkan ukuran sampel telah diubah pengguna menjadi 30; dipertahankan tanpa mengklaim sudah memverifikasi respons ke-30. Basis analisis CSV tetap 29 sampai data terbaru diperiksa.

- **9 November 2026 sekitar 20.00 WITA — Audit laporan Claude:** [[Coora - Audit Laporan Claude]] dibuat dari dua halaman PDF, prompt pengguna, Docs live, PRD, LR, handbook, Sheets, dan sumber primer eksternal. Tidak ada write ke Google Docs. Live kini **501 kata** (50/31/105/97/70/73/75), footer masih 500; Bagian 7 menyebut Semifinal stage. Sheets berisi **34 respons**. Jika memakai 30 pertama, angka jadwal/anggota pasif/catatan chat/Google/keputusan suara adalah **18/16/23/26/8**, bukan 17/15/22/25/7 hasil CSV n=29. Nama anggota terpisah empat paragraf. Kritik Claude tentang Notion dan presisi sumber berguna; kontradiksi planned vs tested, AI sebagai fitur utama, dan larangan merencanakan Final Day tidak didukung konteks. Skor Claude **73/100** dicatat sebagai penilaian eksternal parsial, bukan nilai baru yang disahkan; simulasi internal belum dihitung ulang. Prompt lanjutan pada screenshot menyebut target survei 40 tetapi sementara memakai 30.

- **9 November 2026 sekitar 20.12 WITA — Revisi menyeluruh:** Google Docs diperbarui ke 34 respons Sheets dan 484 kata; angka bukti 20/19/26/29/9 serta opsi gabungan 22. Workspace, chat/voice, Google Docs/Sheets/Slides, kalender dan Kanban menjadi fokus; AI opsional. Target 40 besok belum diklaim tercapai. Sumber [2], 12 hyperlink, tujuh bagian, identitas dan PDF QA diperiksa. Rincian [[Coora - Laporan Revisi Abstrak]]. Skor belum dihitung ulang.

- **9 November 2026 — Penilaian versi n=34, 484 kata:** Setelah membaca ulang Google Docs, simulasi Preliminary terbaru **86/100**: Problem 26/30, Case 19/20, Value 19/25, Feasibility 13/15, Clarity 9/10. Secara isi layak untuk Preliminary; sebelum submission tetapkan snapshot, hapus footer hitungan dan ekspor/cek PDF final serta akses bukti. Target 40 bukan syarat handbook. Keterbatasan utama: diferensiasi/manfaat belum diuji, sampel eksploratif, scope MVP luas, dan kalender deadline tidak otomatis mencari jadwal bersama. Rincian [[Coora - Penilaian Proyek]]. Google Docs tidak diubah pada penilaian ini.

- **9 November 2026 — Audit ambiguitas lanjutan:** Ada frasa yang masih perlu diperjelas (simulated task vs study; jadwal rapat vs kalender deadline; batas penghapusan buffer Coora; manual collaboration; editor integration; kekonkretan pekerjaan Final Day). AI tetap opsional. Docs belum diubah dan skor tidak dihitung ulang; lihat [[Coora - Laporan Revisi Abstrak]].

- **9 November 2026 — Koreksi terbatas sesuai instruksi pengguna:** Frasa studi diperjelas menjadi studi dengan tugas menulis asinkron yang disimulasikan. Manual collaboration diganti menjadi core workspace yang tetap dapat digunakan tanpa AI. Tim kembali mengonfirmasi Google Docs/Sheets/Slides dapat diedit **real-time di dalam Coora tanpa tab baru**; keterangan ini dimasukkan di Bagian 6. Bagian 7 kini menyebut dua pekerjaan Final Day dari rencana yang sudah tercatat: integrasi ringkasan audio **opsional** dan penghubungan usulan tugas yang telah ditinjau ke Kanban; workspace inti tetap fokus Semifinal. Pengguna menegaskan bagian jadwal dan kebijakan tidak menyimpan audio percakapan sudah sesuai; kedua bagian dipertahankan. **Total 491 kata** (51/32/80/116/58/69/85), atau 500 jika kata bertanda hubung/dash dipisah. Footer live 491; n=34 dan 12 hyperlink tetap sama. Skor 86 adalah evaluasi versi sebelumnya, tidak dihitung ulang pada koreksi ini. Lihat [[Coora - Draf Abstrak]] dan [[Coora - Laporan Revisi Abstrak]].

- **9 November 2026 — Pembeda disetujui pengguna:** Coora diposisikan sebagai workspace untuk tugas kelompok mahasiswa yang menyatukan komunikasi, file Google yang sudah digunakan, serta pelacakan tugas/jadwal. AI opsional. Bagian 5 Google Docs diselaraskan tanpa klaim manfaat yang sudah terbukti; total **488 kata**, n=34, footer 488. Persetujuan pembagian/rencana pengembangan diakui sudah diberikan pengguna. Tidak ada skor baru. Lihat [[Coora - Draf Abstrak]].

- **9 November 2026 — Penilaian final internal versi 488 kata/n=34:** **86/100**, rincian Problem 26/30, Case 19/20, Value 19/25, Feasibility 13/15, Clarity 9/10. Rencana/pembeda sudah disetujui pengguna; tidak ada skor untuk target 40 yang belum tercapai. Skor ini bukan nilai resmi atau prediksi lolos. Lihat [[Coora - Penilaian Proyek]].

- **9 November 2026 — Koreksi dosen sastra Inggris:** Pengguna menyampaikan koreksi tanda baca sebelum and, kapitalisasi singkatan, dan rujukan subjek/artikel Bagian 7. Readback live Bagian 5 sudah berbunyi “tasks [4], and AI meeting notes”; tidak ditemukan titik sebelum and, sehingga koma dipertahankan. Semua AI/API pada teks sudah kapital dan dipertahankan; penulisan baku OAuth tidak diubah. Bagian 7 diubah menjadi “For the Semifinal (30 November), the team plans to complete and test…” serta “If selected for the Final Day (16 December), it would…”. **Total 491 kata**, Bagian 7 88 kata; n=34 dan 12 hyperlink sama. Footer 491 serta [[Coora - Draf Abstrak]] disinkronkan. Penilaian 86/100 tetap penilaian sebelumnya; tidak ada penilaian baru pada koreksi bahasa ini. PDF QA lama belum diekspor ulang pada perubahan terbatas ini.

- **10 November 2026 — Ketua tim dikonfirmasi:** Pengguna menyatakan ketua tim adalah **I Komang Andika Putra**. Penanda **(team leader)** ditambahkan pada namanya di blok identitas Google Docs dan diverifikasi melalui readback. Jumlah kata Bagian 1–7 tetap **492** karena blok identitas terpisah. Susunan teks pengguna dan n=40 dipertahankan. Detail penanda ketua pada [[Coora - Pemeriksaan Rules Final]] selesai. PDF QA sebelumnya belum memuat penanda ketua ini dan perlu diekspor ulang untuk submission final.
