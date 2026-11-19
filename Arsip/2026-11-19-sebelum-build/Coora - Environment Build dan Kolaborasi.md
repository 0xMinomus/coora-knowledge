# Coora — Environment Build dan Kolaborasi

Tanggal: **19 November 2026** · Fase: **Semifinal / build**

Induk: [[PRD]] · Konteks: [[Coora - Memori Proyek]] · Teknis: [[Coora - Arsitektur dan Integrasi]] · Validasi: [[Coora - Rencana dan Validasi]] · Risiko: [[Coora - Limitasi dan Risiko]] · Rubrik: [[Coora - Penilaian Proyek]]

## Keputusan dan batas pekerjaan sesi ini

- **Laporan pengguna:** tim 0xAlpha lolos Semifinal dan mulai fase build.
- **Keputusan pengguna:** dua repository kode terpisah untuk frontend dan backend, ditambah **satu repository vault bersama**. Persetujuan repo vault terpisah diberikan 19 November 2026.
- **Penegasan pengguna, 19 November 2026:** repo akan berada di akun pengguna; anggota direncanakan mendapat akses kerja penuh sehingga tidak perlu menunggu approval Andika untuk pekerjaan rutin. Level permission dan branch rules belum dikonfigurasi. Pengguna menetapkan `AGENTS.md` pengarah pada frontend/backend tidak boleh dihapus atau diedit oleh anggota/AI; pemeliharaan file tersebut memerlukan instruksi eksplisit pengguna. Ini aturan kerja, belum proteksi teknis.
- Nama `/.frontend`, `/.backend`, `/.obsidian` disebut dalam draf pesan pengguna sebagai gambaran struktur. Rekomendasi nama tetap tanpa titik di depan; `.obsidian` adalah folder konfigurasi di dalam vault, bukan nama yang disarankan untuk repo konteks proyek. Penamaan final belum dikunci.
- Pengguna meminta **saran**, belum meminta pembuatan repo atau provisioning layanan. Belum ada repository remote, akun organisasi, SDK, hosting, database, atau akses AI yang dibuat/dikonfigurasi dalam sesi ini.
- Nama repo, struktur lokal, workflow, jadwal, dan rincian tugas Final Day di bawah adalah **rekomendasi**, belum seluruhnya keputusan tim.
- Acuan stack tetap abstrak terakhir: **Flutter/Dart untuk web, Go untuk backend, Supabase PostgreSQL untuk database**. Versi SDK, library, layanan auth, voice, realtime, dan hosting perlu dipastikan bersama tim. Jangan mengembalikan frontend ke React berdasarkan catatan historis.

## Pembagian peran dari pengguna

| Anggota | Peran | Tanggung jawab |
| --- | --- | --- |
| Andika | Project lead / PM | Memastikan stack sesuai abstrak; roadmap; repo dan environment; akses AI; kebutuhan tim; jadwal dan tempat pertemuan; koordinasi proposal serta video. |
| Abilian / Abi | QA | Menilai dari sudut juri dan pengguna; menguji alur end-to-end, bug, UX, konsistensi klaim dan bukti. |
| Anggra | UI/UX + Frontend | Merancang pengalaman pengguna dan mengimplementasikan frontend, berkoordinasi langsung dengan Art. |
| Art | Backend + Database | API, skema dan migrasi data, integrasi serta implementasi hasil eksperimen; berkoordinasi dengan Anggra. |

Menggabungkan desain dan frontend dapat memperpendek serah terima. Risiko integrasi tetap ada; gunakan kontrak API dan pengujian bersama. QA dimulai saat desain dan kontrak, bukan menunggu seluruh aplikasi selesai. Syarat selesai adalah kriteria penerimaan terpenuhi dan keterbatasan tercatat, bukan janji tanpa bug.

## Struktur yang disarankan

```text
coora-workspace/                 # folder lokal biasa, bukan repo induk
├── coora-frontend/              # repo Flutter web, penanggung jawab Anggra
│   └── AGENTS.md
├── coora-backend/               # repo Go + migrasi, penanggung jawab Art
│   └── AGENTS.md
└── coora-knowledge/             # satu repo dokumentasi, dibuka sebagai vault
    ├── AGENTS.md
    ├── PRD.md
    ├── Coora - Memori Proyek.md
    └── Coora - ...md
```

Setiap anggota meng-clone tiga repo ini dengan nama folder yang sama dan membuka **coora-knowledge** sebagai vault Obsidian. Vault yang sekarang menjadi sumber awal; tidak perlu menyalin dokumen PRD ke masing-masing repo kode. Review isi yang akan dibagikan sebelum commit, terutama data respons survei mentah dan berkas keluaran.

Rekomendasi awal: clone berdampingan, tanpa submodule atau symlink. Submodule memang mempertahankan riwayat terpisah, tetapi repo induk menunjuk commit tertentu sehingga tetap perlu pembaruan pointer. Untuk empat anggota dan fase build singkat, clone biasa lebih mudah dioperasikan.

## Satu sumber konteks untuk AI

**Satu vault tidak berarti seluruh percakapan AI berbagi ingatan.** Keselarasan bergantung pada dokumen yang sudah diperbarui, versi yang sama, dan instruksi agar AI membacanya.

Setiap repo kode perlu `AGENTS.md` sendiri. Codex menemukan instruksi di jalur proyek; file di repo saudara tidak otomatis masuk konteks. Contoh isi pengarah yang dapat disesuaikan di kedua repo:

```markdown
# Konteks bersama Coora

- Vault tim berada di ../coora-knowledge/ dari root repo ini.
- Sebelum bekerja, baca AGENTS.md vault dan ikuti aturan proyek di sana,
  lalu baca PRD.md, Coora - Memori Proyek.md, serta
  Coora - Environment Build dan Kolaborasi.md.
- Untuk tugas teknis, baca catatan arsitektur dan risiko yang relevan.
- Bedakan keputusan tim, usulan, eksperimen, implementasi, dan hasil uji.
- Setelah perubahan bermakna, perbarui catatan terkait dengan tanggal,
  referensi commit/PR, dan hasil verifikasi yang benar-benar dijalankan.
- Fitur AI tetap opsional dan usulan tugas harus ditinjau manusia.
- Jangan mengerjakan kandidat Final Day yang sudah disepakati untuk
  ditahan tanpa perubahan scope yang dicatat oleh project lead.
```

Path tersebut dihitung dari root repo. Environment agen harus memberi akses baca ke vault dan akses tulis bila diminta memperbaruinya. Di lingkungan cloud/CI yang hanya checkout satu repo, vault tidak tersedia otomatis: checkout repository dokumentasi dengan akses yang tepat atau sediakan snapshot yang mencantumkan commit sumber. Jangan menyalin konteks tanpa mekanisme pembaruan. Bila vault belum tersedia, beri tahu keterbatasannya dan hindari keputusan produk yang memerlukan konteks tersebut.

Untuk alat AI selain Codex, gunakan mekanisme instruksi proyek yang didukung alat itu untuk mengarah ke vault yang sama. Nama `AGENTS.md` tidak dijamin dibaca otomatis oleh semua alat.

## Workflow dokumentasi dan kontrak

1. Sebelum sesi, selesaikan/commit perubahan lokal lalu ambil pembaruan vault dan repo terkait. Gunakan `git pull --ff-only` pada branch bersama; bila divergen, rekonsiliasi melalui PR tanpa force-push.
2. Baca status terbaru, keputusan, kontrak API, dan daftar pekerjaan yang ditahan untuk Final Day.
3. Kerjakan satu fitur pada branch, sambil mencatat issue/PR dan bukti uji. Implementasi belum menjadi hasil uji sampai benar-benar diuji.
4. Perubahan rutin tidak perlu menunggu approval Andika sesuai penegasan pengguna. Gunakan branch/PR agar perubahan dapat ditelusuri dan koordinasikan perubahan kontrak lintas repo antara Anggra dan Art. Keputusan produk atau scope dicatat jelas di vault dan dikoordinasikan dengan Andika sebagai PM. Review tim dianjurkan tanpa mewajibkan Andika sebagai gerbang merge. Hindari beberapa orang mengedit paragraf yang sama bersamaan.
5. Sebelum handoff, sinkronkan vault dan sebutkan commit kode + commit dokumentasi. Versi FE dan BE untuk demo dicatat berpasangan.

Pembagian sumber kebenaran:

| Informasi | Tempat utama yang disarankan |
| --- | --- |
| PRD, keputusan, scope, riset, status, rencana final | Vault `coora-knowledge` |
| Kontrak HTTP yang dapat divalidasi mesin | `api/openapi.yaml` di backend, ditautkan dari vault |
| Kontrak event realtime | Dokumen/skema berversi di backend; vault menunjuk path dan commit |
| Migrasi database | Repo backend |
| Komponen UI, design tokens, aset | Repo frontend |
| Bukti uji | Issue/PR/log terkait; ringkasan dan status di vault |

Kontrak mencakup metode/path, payload, bentuk error, autentikasi, izin workspace, format tanggal/waktu, serta event realtime. Anggra dapat memakai mock berdasarkan kontrak yang sama selama API Art belum siap; mock harus jelas dilabeli dan tetap diuji dengan backend nyata sebelum dinyatakan terintegrasi. Catat versi kontrak yang dipakai frontend. Jangan merawat dua spesifikasi API secara manual.

## Paket environment minimum yang disiapkan Andika

| Kebutuhan | Hasil yang harus tersedia | Pelaksana / pemeriksa |
| --- | --- | --- |
| Akses repo | Tim dapat clone dan bekerja tanpa menunggu approval Andika; branch/PR untuk ketertelusuran; level izin dan branch rules disesuaikan | Andika; semua anggota mencoba |
| Versi toolchain | Versi Flutter/Dart dan Go dipatok; dependency lock yang relevan; instruksi OS yang benar-benar dipakai | Anggra + Art |
| Setup lokal | README per repo, `.env.example` tanpa secret, perintah run dan satu demo data sintetis | Anggra + Art; Abi mencoba dari clone bersih |
| Database dev | Satu environment pengembangan tim; skema lewat migrasi; reset dan seed terdokumentasi | Art; Andika menyediakan akses |
| Konfigurasi integrasi | Base URL API, CORS, OAuth origin/callback, koneksi realtime, dan konfigurasi voice sesuai implementasi teruji | Art + Anggra |
| Akses AI | Akun/seat coding assistant per anggota sesuai penyedia; key Gemini aplikasi terpisah dan disimpan di backend | Andika + Art |
| CI minimum | FE: format/analyze/test relevan; BE: format/vet/test relevan; build keduanya saat pipeline tersedia | Pemilik repo |
| Demo dan fallback | URL preview yang disepakati, akun/data demo sintetis, panduan lokal bila deployment bermasalah | Anggra + Art; Abi menguji |

Jangan memasukkan key Gemini, service-role database, kredensial database, atau OAuth client secret ke frontend/vault. Nilai publik frontend dibedakan dari secret server. Akses data aplikasi direncanakan melalui backend Go; pilihan auth dan validasi token masih perlu diputuskan. Supabase Auth tidak diasumsikan sudah dipilih hanya karena database memakai Supabase.

Hosting frontend dan backend, transport voice/realtime, SDK, serta library harus dicocokkan dengan eksperimen tim yang berhasil. Jangan mengganti teknologi teruji tanpa alasan dan catatan keputusan. Vercel adalah opsi historis, belum deployment yang terverifikasi pada sesi ini.

## Cakupan semifinal dan Final Day — usulan

**Target semifinal:** satu alur kolaborasi manual dapat didemokan: masuk → buat/join workspace → buat tugas dengan pemilik dan deadline → anggota lain melihat/mengubah status. Lanjutkan chat, kalender, voice dan integrasi file sesuai komitmen abstrak. Jika ada bagian yang belum selesai, nyatakan dengan jujur dan revisi roadmap; jangan mengklaim seluruh inti selesai berdasarkan eksperimen terpisah.

Rencana abstrak sudah menempatkan ringkasan audio opsional serta usulan tugas yang ditinjau menuju Kanban pada Final Day. Kandidat pembagian menjadi tiga paket substantif:

| Kandidat | Pekerjaan yang benar-benar disisakan | Bukti selesai yang direncanakan |
| --- | --- | --- |
| FD-01 | Integrasi pipeline audio voice dengan Gemini untuk ringkasan dan usulan terstruktur, termasuk persetujuan, penanganan kegagalan, limit dan pembersihan buffer | Audio uji berizin/sintetis menghasilkan ringkasan/usulan; lifecycle dan kegagalan diuji |
| FD-02 | Implementasi UI untuk meninjau, mengedit, menerima dan menolak usulan dengan pemilik serta deadline | Pengguna dapat memperbaiki usulan; tindakan belum menambah tugas tanpa persetujuan |
| FD-03 | Integrasi hasil yang disetujui ke Kanban dan penyimpanannya, termasuk pencegahan duplikasi saat retry | Tugas disimpan sekali, muncul bagi anggota workspace, bertahan setelah reload, usulan ditolak tidak masuk board |

FD-02 dapat dikerjakan dengan fixture berlabel saat FD-01 berlangsung; FD-03 mengintegrasikan hasilnya. Ketiganya bergantung pada inti manual yang stabil. Lingkup perlu disesuaikan durasi build resmi dan kemampuan tim; **belum ditetapkan sebagai daftar final**. Desain, kontrak dan rencana uji boleh disiapkan sebelumnya. Implementasi yang sudah selesai wajib dilaporkan sebagai selesai; menonaktifkan fitur jadi tidak mengubahnya menjadi pekerjaan tersisa.

Sebelum Final Day, catat SHA awal **kedua repo kode** dan versi vault, daftar fitur selesai/belum, serta pemilik tugas. Setelah build, catat SHA akhir, perubahan nyata, hasil uji, dan kontribusi di README terkait. Jangan menunda autentikasi dasar, isolasi workspace, atau perbaikan bug inti sebagai pekerjaan sisa yang disengaja.

## Urutan kerja awal — rekomendasi

1. **Kickoff:** pastikan ulang metode eksperimen Art, stack, alur minimum, aturan akses, kontrak API, dan kandidat tugas final. Abi menulis kriteria penerimaan.
2. **Fondasi:** siapkan tiga repo dan akses, toolchain, environment contoh, migrasi awal, setup lokal, serta pemeriksaan CI dasar.
3. **Integrasi pertama:** Anggra dan Art membangun alur tugas bersama; Abi menguji dengan dua pengguna dan workspace berbeda. Hindari seluruh layar selesai dahulu sebelum mencoba satu integrasi nyata.
4. **Perluasan inti:** chat, kalender, voice dan akses file; catat hasil nyata per fitur dan lingkungan browser yang diuji.
5. **Menjelang submission:** stabilkan versi demo; kumpulkan bukti uji dan keterbatasan; susun proposal/video konsisten dengan versi tersebut. Handbook lokal mencantumkan submission semifinal 30 November 2026; perubahan jadwal panitia belum diperiksa dalam sesi ini.

## Bukti dan keluaran semifinal

Berdasarkan handbook lokal, bagian Semifinal dan Final Phase:

- Proposal berbahasa Inggris, PDF maksimal **10 halaman isi**, di luar cover, referensi, dan deklarasi orisinalitas bertanda tangan.
- Satu video maksimal **2 menit**, audio jelas, minimal **1080p**, narasi atau subtitle Inggris; tampilkan tim, masalah, solusi, user flow/prototipe, yang selesai dan yang belum.
- Bobot semifinal: Problem Understanding **25%**, Solution Design **25%**, Technical Feasibility **20%**, Execution and Validation **20%**, Communication **10%**.
- Final Day membutuhkan **2–3 tugas substantif** dan versi awal/akhir yang dapat ditelusuri. Tidak ada target persentase penyelesaian tertentu yang ditetapkan dalam catatan ini.

Abi sebaiknya merekam skenario, langkah, expected/actual, severity, commit, dan bukti untuk setiap bug penting. Ukur manfaat menemukan pemilik tugas/deadline/tindak lanjut dengan skenario yang sama dibanding alur lama. Catat peserta, metode, dan keterbatasan; jangan mengarang hasil atau menyatakan sampel survei eksploratif mewakili seluruh mahasiswa.

## Referensi teknis

- [Official OpenAI documentation — AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md): penemuan instruksi berbasis root dan jalur proyek; arahan eksplisit diperlukan untuk membaca vault saudara.
- [Obsidian — Sync your notes across devices](https://obsidian.md/help/sync-notes): vault berupa berkas lokal dan Git merupakan salah satu pilihan sinkronisasi. Gunakan satu alur sinkronisasi yang disepakati.
- [Git — gitsubmodules](https://git-scm.com/docs/gitsubmodules): submodule memiliki riwayat sendiri dan repo induk menyimpan referensi commit.
- [[Handbook STACK 2026.pdf]] — persyaratan kompetisi dari salinan lokal; bukan verifikasi pembaruan kanal panitia.
