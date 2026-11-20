# Voting jadwal ditolak dan usulan pengganti pengingat otomatis

- Waktu UTC: 2026-11-20T06:16:18.560969+00:00
- Area: pm
- Status: voting tidak dipilih Andika; pengganti masih rekomendasi
- Branch: memory/pm/replace-voting-20261120
- Referensi kode: Tindak lanjut rekomendasi PR 8; belum mengunci scope final
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika menyatakan “Voting jadwal kayaknya gaada deh, bisa ganti lain?”
Voting jadwal pada rekomendasi sebelumnya adalah usulan tambahan, bukan fitur eksplisit
abstrak. Jangan menganggap voting telah disetujui atau memulai implementasinya.
Catatan ini menggantikan kandidat voting pada rekomendasi sesi sebelumnya,
bukan mengubah FD-01–FD-03 di [[Coora - Roadmap Semifinal dan Final]].

Usulan pengganti: pengingat deadline otomatis dan pusat notifikasi.
Abstrak final Bagian 4 sudah menyebut deadline reminders; lihat [[Coora - Draf Abstrak]],
[[PRD]] FR-16 dan bagian jadwal/pengingat [[TRD]]. Pusat notifikasi adalah rancangan
penyajian yang diusulkan, bukan komitmen eksplisit abstrak.

Tiga kandidat final kini untuk dipertimbangkan:
1. Paket AI audio lengkap: consent, ringkasan/usulan, review/edit/terima/tolak,
   usulan diterima ke Kanban, kuota, cleanup dan pencegahan duplikasi.
2. Pengingat deadline otomatis dan pusat notifikasi: backend menjadwalkan pengingat
   untuk pemilik tugas, misalnya sebelum jatuh tempo dan ketika terlambat; waktu tepat
   belum dipilih. Simpan penerima, read/unread, tautan tugas; retry tidak menduplikasi.
   Deadline berubah harus menjadwalkan ulang, tugas selesai tidak diingatkan lagi,
   dan zona waktu diuji. Kanal awal disarankan in-app, bukan janji push/email eksternal.
3. Check-in progres dan penanganan hambatan: update progres/kendala/kebutuhan bantuan,
   daftar tugas bermasalah per pemilik, tindak lanjut dan penyelesaian hambatan.

Agar paket kedua substantif dan tidak tumpang tindih, usulan pembagian fase:
semifinal kalender, deadline dan penanda mendekati/terlambat; final implementasi nyata
mesin pengingat terjadwal beserta notifikasi tersimpan. Ini revisi rekomendasi fase,
belum keputusan tim dan tidak memindahkan fitur jadi dengan sekadar menonaktifkannya.
Notifikasi in-app yang dibuat saat browser tertutup bisa dibaca saat pengguna kembali;
tidak menjanjikan popup desktop saat aplikasi tertutup.

Opsi teknis yang sesuai stack untuk dievaluasi: scheduler Go atau Supabase Cron.
Dokumentasi resmi mengonfirmasi dukungan recurring jobs, bukan keputusan memilihnya:
https://supabase.com/docs/guides/cron

## Verifikasi

Fetch origin sebelum worktree; basis origin/main 7356ff6.
Transkripsi abstrak dan rekomendasi terdahulu dibaca ulang; tidak mengubah PDF,
PRD/TRD/roadmap atau AGENTS. Tidak mengimplementasikan atau menguji produk.
Validasi catatan: tools/check_vault.py dan git diff --check pada PR ini.

## Keterbatasan dan handoff

Andika/tim perlu memilih pengganti, batas semifinal/final, waktu pengingat dan kanal.
Durasi resmi Final Day tetap perlu dicocokkan dengan beban paket AI lengkap.
Tidak menganggap check-in/pusat notifikasi sebagai komitmen abstrak yang sudah ditetapkan.
Voting tidak menjadi rekomendasi aktif untuk paket final berdasarkan masukan terbaru.
