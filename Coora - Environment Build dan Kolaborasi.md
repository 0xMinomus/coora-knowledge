# Coora — Environment Build dan Kolaborasi

19 November 2026 · [[Coora - Status Repository]] · [[Coora - Protokol Memori Bersama]].
Keputusan: dua repo kode dan satu repo vault, private di akun 0xMinomus.
AGENTS.md repo kode mengarahkan AI membaca vault; bukan sinkronisasi chat AI otomatis.
Sangat boleh membuat Markdown baru yang saling terhubung.

~~~text
coora-workspace/
  coora-frontend/     Anggra; Flutter/Dart
  coora-backend/      Art; Go, database, integrasi
  coora-knowledge/    vault bersama; PRD, TRD, PDF dan memori
~~~

Clone berdampingan tanpa submodule/symlink. Buka coora-knowledge sebagai vault.
Setiap sesi agen penulis memakai worktree knowledge terpisah; baca status main terbaru
serta catatan belum merge yang diberitahukan tim, lalu tulis di area sendiri.
Instruksi lengkap pada protokol. Worktree harus dapat diakses sandbox AI.

Kode produk belum di-scaffold: versi toolchain, auth, hosting, transport voice/realtime,
kontrak dan secret perlu disepakati/dikonfigurasi saat build, mengikuti [[TRD]].
README kode tidak mengklaim aplikasi dapat dijalankan sebelum ada implementasi.
Andika mengelola akses; pengguna akan mengundang anggota sendiri nanti.
CODEOWNERS/aturan instruksi bukan jaminan penguncian file; status proteksi aktual dicatat.
