# Auto-sync ringan untuk checkout utama vault

- Waktu UTC: 2026-11-20T05:10:39.673704+00:00
- Area: pm
- Status: implementasi atas instruksi Andika; tidak memasang autostart
- Branch: memory/pm/auto-sync-20261120
- Referensi kode: https://github.com/0xMinomus/coora-knowledge/pull/4 (skrip commit 426b376)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Andika meminta skrip auto-sync dan menanyakan beban laptop.
Dibuat tools/auto_sync.py berbasis Python standard library, interval normal 60 detik,
untuk mengambil main coora-knowledge hanya saat clone utama bersih dan dapat fast-forward.
Skrip tidak commit/push, tidak mengubah branch, dan menolak target worktree penulis.
Status ada di terminal/log bergilir; dua instance untuk checkout sama ditolak memakai lock OS.
Tersedia mode --once, jeda/backoff saat error, timeout Git, dan penghentian Ctrl+C/SIGTERM.
Panduan [[Coora - Auto Sync Vault]] menjelaskan setup per laptop, batasan dan menjalankannya.
Tidak mengubah AGENTS.md, scope/stack produk, pengaturan global Git atau layanan startup.

## Verifikasi

19 uji Git lokal lulus: fast-forward, up-to-date, file lokal tracked/untracked/ignored,
branch/detached HEAD, worktree, commit lokal/divergensi, lock/operasi Git, koneksi gagal,
timeout, perubahan selama fetch, CLI dan proses kedua. Uji tidak mengakses jaringan.
Sekali cek nyata pada clone utama ke GitHub selesai sekitar 1,23 detik;
puncak RSS terukur 41.168 KiB. Sampel idle Python: VmRSS:	   18520 kB,
0 tambahan tick CPU selama 3 detik. Ini pengukuran lokal, bukan jaminan semua mesin.
Loop uji dihentikan sesudah pengukuran; tidak ada layanan terus-menerus yang dipasang.
CI pada commit skrip 426b376 lulus di ubuntu-latest, windows-latest dan macos-latest
(masing-masing 19 kasus); validasi vault juga lulus. Hasil aktual: PR #4 / GitHub Actions.
Pembaruan catatan ini tidak mengubah skrip yang diuji.

## Keterbatasan dan handoff

Pengiriman catatan tetap lewat branch/PR. Pembaruan lokal tidak memasukkan konteks otomatis
ke chat AI yang sudah berjalan dan tidak mengubah basis worktree yang sedang dipakai.
Main dipakai untuk membaca; jangan menyunting main bersama auto-sync.
Skrip tidak mengunci editor/plugin Git lain, sehingga pilih satu mekanisme auto-pull per checkout.
Anggra dan Art perlu Git, Python 3.10+, akses repo dan menjalankan skrip di laptop masing-masing.
Autostart memerlukan setup tersendiri sesuai OS dan belum diaktifkan.
Tidak ada perbaikan konflik otomatis atau janji tidak pernah bentrok.

Terkait: [[Coora - Protokol Memori Bersama]] · [[Coora - Auto Sync Vault]] · [[PRD]] · [[TRD]].
