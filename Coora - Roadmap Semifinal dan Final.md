# Coora — Roadmap Semifinal dan Final

19 November 2026 · Dasar [[Coora - Sumber Acuan]] · [[PRD]] · [[TRD]].
Status lolos semifinal dilaporkan Andika; lolos Top 10/Final belum diklaim.
Tanggal dari handbook lokal, perubahan kanal resmi belum diperiksa pada sesi ini.
Seluruh deadline handbook pukul 23.59 WIB (UTC+7); jangan mengonversi menjadi 23.59 WITA.

## Semifinal — target submission 30 November 2026

1. Andika mengatur repo, akses, toolchain, environment dan roadmap; Anggra/Art memastikan kontrak.
2. Bangun dan uji workspace, invitations, chat, calendar dan Kanban sesuai abstrak.
   Buktikan ulang voice dan edit Google di produk terintegrasi; catat yang belum selesai.
3. Abi mulai dari acceptance criteria, lalu uji dua pengguna dan isolasi workspace,
   persistensi, error, jaringan, UX, serta klaim proposal/video.
4. Lakukan validasi awal atau tulis rencana yang jujur; ukur jadwal rapat dan pencarian
   pemilik/deadline/follow-up sesuai abstrak. Jangan menciptakan hasil uji.
5. Siapkan proposal PDF Inggris, maksimum **10 halaman isi** di luar cover,
   references dan signed originality declaration. Tidak ada template wajib.
   Saran handbook: A4, 11–12 pt, spasi 1.15, margin 2.5 cm.
6. Isi proposal: identitas/peran, masalah/pengguna/bukti/alternatif, solusi dan journey,
   arsitektur/teknologi/data, milestone/progres/kontribusi/tugas final, validasi/impact/
   risiko/privasi/sustainability, sumber/bantuan AI material dan deklarasi bertanda tangan.
7. Buat satu video maksimum **2 menit**, minimal **1080p**, audio jelas,
   narasi atau subtitle Inggris; kenalkan tim, masalah, solusi, user flow/early prototype,
   yang selesai dan yang belum. Finished product belum diwajibkan.
8. Bekukan snapshot submission, cek izin file, simpan bukti pengumpulan dan salinan persis.

Usulan pembagian waktu internal: 19–21 Nov fondasi/kontrak; 22–26 Nov integrasi inti;
27–28 Nov QA/validasi; 29 Nov finalisasi materi; 30 Nov pemeriksaan dan submission.
Ini rekomendasi, bukan jadwal tim yang sudah disepakati.

## Setelah semifinal

Handbook mencantumkan pengumuman Top 10 pada **7 Desember 2026** dan product
improvement **7–16 Desember 2026**. Bila lolos, stabilkan functional starting point,
siapkan setup, demo access, local fallback, daftar selesai/belum dan kontribusi.
Sisakan **2–3 pekerjaan substantif** yang benar-benar belum dikerjakan untuk Final Day.
Tidak ada persentase wajib selesai yang ditetapkan dalam catatan ini.

## Kandidat tiga pekerjaan Final Day — belum dikunci tim

| ID | Paket | Calon pelaksana | Penerimaan yang diusulkan |
| --- | --- | --- | --- |
| FD-01 | Integrasi audio voice → Gemini, ringkasan/usulan terstruktur, consent, kuota dan cleanup buffer | Art; dukungan Anggra | Input uji menghasilkan draf; jalur sukses/gagal dan lifecycle diverifikasi |
| FD-02 | UI review/edit/accept/reject usulan, pemilik dan deadline | Anggra | Anggota bisa memperbaiki dan menolak; tidak otomatis menambah tugas |
| FD-03 | Integrasi approval → persistensi Kanban, retry/deduplikasi dan sinkronisasi | Art + Anggra; QA Abi | Usulan disetujui menjadi satu tugas yang bertahan reload; ditolak tidak masuk |

Desain/kontrak/rencana tes boleh disiapkan sebelumnya. Fixture harus dilabeli simulasi.
FD-02 dapat dikerjakan dengan fixture sambil FD-01 dibangun; FD-03 mengintegrasikannya.
Sesuaikan dengan durasi build resmi yang belum tercantum di sumber ini.
Jangan sengaja menunda keamanan dasar atau menyamarkan fitur jadi sebagai pekerjaan tersisa.

## Final Day — handbook mencantumkan 16 Desember 2026

- Catat SHA awal FE/BE dan versi vault; tunjukkan fitur dan completion plan saat check-in.
- Kerjakan paket yang dinyatakan dan siapkan penjelasan kontribusi setiap anggota.
- Pada cutoff catat SHA akhir, perubahan dan kontribusi di README; berhenti mengubah versi penilaian.
- Serahkan working prototype dengan setidaknya satu core flow lengkap, repo/source archive,
  dependencies/setup/supported environment, demo access, sumber dan bantuan AI material,
  known limitations/simulasi/unfinished functionality, starting/final versions dan kontribusi.
- Web harus punya deployment terjangkau atau setup lokal andal.
- Deck PDF maksimum **15 slide isi**, di luar cover dan appendix.
  Bahas tim/case/masalah/bukti/pengguna/solusi/demo/teknis/validasi/impact/perubahan Final Day/next steps.
- Alokasi pitching yang diusulkan handbook: 10 menit presentasi+demo dan 10 menit tanya jawab.
- Rencana offline Bandung masih tentatif dalam handbook; cek pengumuman panitia.

Rubrik dan checklist: [[Coora - Penilaian Proyek]].
