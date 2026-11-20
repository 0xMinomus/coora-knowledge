# Usulan prioritas build semifinal dan bukti demo

- Waktu UTC: 2026-11-20T06:04:21.619215+00:00
- Area: pm
- Status: rekomendasi kepada Andika; belum menjadi keputusan scope/jadwal tim
- Branch: memory/pm/semifinal-priorities-20261120
- Referensi kode: Acuan PRD v0.3, TRD v0.1, abstrak final dan roadmap; belum mengubah kode produk
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menanyakan apa yang sebaiknya dibangun untuk semifinal.
Rekomendasi mengikuti [[Coora - Draf Abstrak]], [[PRD]], [[TRD]],
[[Coora - Roadmap Semifinal dan Final]] dan [[Coora - Penilaian Proyek]].
Tidak mengubah komitmen abstrak, roadmap inti atau mengunci FD-01–FD-03.

Target: satu alur kolaborasi dua pengguna yang nyata dan persisten, tetap berguna tanpa AI.
Login → buat workspace → undang anggota → diskusi → hubungkan file Google berizin →
buat tugas dengan pemilik/deadline → ubah status → sepakati jadwal → lihat pengingat.

Prioritas build dan bukti selesai yang diusulkan:
- Login/workspace/undangan: dua akun bisa bergabung; nonanggota ditolak.
- Kanban: tugas dengan pemilik, deadline, tiga status; perubahan bertahan reload.
- Chat: dua pengguna bertukar pesan dan riwayat tersimpan, reconnect jelas.
- Jadwal/pengingat: buat jadwal bersama dan tampilkan deadline serta pengingat sederhana;
  ukur proses menyepakati jam rapat. Availability/polling sederhana masih usulan opsi,
  bukan penetapan mekanisme atau integrasi Google Calendar penuh.
- Voice: buktikan eksperimen lama pada Flutter web terintegrasi, join/leave/mute
  dengan dua pengguna; tidak memproses audio AI pada semifinal.
- File Google: uji ulang Docs/Sheets/Slides berizin dan editing di Coora sesuai klaim
  abstrak; laporkan keterbatasan aktual bila ada. Tautan file saja bukan bukti editor.
- Demo: data sintetis, flow error/loading, penyimpanan nyata; deployment yang dapat
  diuji disarankan, bukan klaim kewajiban tambahan kompetisi.

Mulai dengan integrasi voice/editor Google untuk menemukan risiko, sambil merakit
alur inti login-workspace-undangan-Kanban-chat-kalender secara bertahap.
Hak file Google tetap mengikuti OAuth dan izin file. Google mendokumentasikan akses
file terpilih melalui drive.file/Picker; tidak dianggap sebagai bukti editor visual:
https://developers.google.com/workspace/drive/api/guides/api-specific-auth

Kandidat pekerjaan Final Day mengikuti roadmap yang belum dikunci tim:
FD-01 audio atas consent → Gemini → draf ringkasan/usulan, kuota dan cleanup;
FD-02 UI review/edit/accept/reject usulan; FD-03 approval → Kanban persisten,
idempotensi/retry dan sinkronisasi. Rancang kontrak, UX dan tes sebelumnya,
tetapi sisakan implementasi substantif yang benar-benar belum selesai.
Nilai kelayakan ketiga paket terhadap durasi resmi build sebelum dikunci.

Usulan peran: Anggra UI/UX dan frontend flow inti; Art auth/otorisasi/API/database
serta integrasi; Abi pengujian dua akun, isolasi workspace, UX dan pilot pengguna;
Andika koordinasi scope/kontrak, deployment, bukti masalah, proposal/video dan final-day plan.

Usulan jadwal internal (bukan komitmen baru): 20–22 Nov fondasi dan risiko integrasi;
23–26 Nov alur inti; 27–28 Nov QA/pilot; 29 Nov proposal/video; 30 Nov cek/submission
sesuai deadline pada handbook lokal 23:59 WIB. Materi proposal dimulai paralel.
Pilot kecil dua–tiga kelompok merupakan usulan eksploratif, bukan bukti efektivitas
atau sampel representatif. Bandingkan waktu sepakat jadwal dan waktu/ketepatan mencari
pemilik/deadline/follow-up memakai tugas sebanding, lalu laporkan ukuran dan keterbatasannya.

Rubrik masalah+desain 50%; siapkan bukti masalah, alternatif, journey, arsitektur,
progres dan validasi bersama build. Submission tetap proposal Inggris <=10 halaman isi
dengan pengecualian handbook dan video Inggris <=2 menit, >=1080p, selesai/belum jelas.

## Verifikasi

Fetch origin/main dilakukan sebelum catatan dibuat; sumber terakhir f41c81c.
Rekomendasi dibandingkan dengan transkripsi abstrak final, PRD/TRD dan rubrik lokal.
Tidak menguji produk, melakukan pilot, memilih library atau menyatakan fitur sudah selesai.
Validasi catatan: tools/check_vault.py dan git diff --check, hasil pada PR sesi ini.
Tidak memeriksa pengumuman panitia terbaru; tanggal bersumber dari handbook tersimpan.

## Keterbatasan dan handoff

Andika/tim perlu menyepakati batas scope, pilihan auth/availability/pengingat,
kontrak frontend/backend dan paket Final Day setelah mengetahui durasi build resmi.
Catatan rekomendasi ini bukan instruksi kepada agen untuk memulai implementasi atau
mengubah PRD/TRD/roadmap secara sepihak. Prioritaskan bukti flow nyata daripada
fitur tambahan seperti analytics/monetisasi atau AI terintegrasi sebelum Final Day.
