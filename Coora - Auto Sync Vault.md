# Coora — Auto Sync Vault

20 November 2026 · [[Coora - Protokol Memori Bersama]] · [[Coora - Environment Build dan Kolaborasi]].

Atas permintaan Andika, tersedia tools/auto_sync.py untuk mengambil pembaruan
coora-knowledge secara berkala. Ini bukan Obsidian Sync dan tidak memerlukan langganan.
Tidak mengubah AGENTS.md, PRD/TRD, pengaturan Git global, atau layanan startup laptop.

## Cara kerjanya

1. Jalankan satu proses pada clone utama coora-knowledge, branch main.
2. Skrip memeriksa keadaan checkout dan mengambil main dari origin.
3. Jika main bersih dan riwayatnya hanya tertinggal, lakukan fast-forward ke commit remote.
4. Jika ada perubahan lokal, branch lain, operasi Git, atau riwayat bercabang, tunda.
5. Tunggu 60 detik lalu periksa lagi; saat error jaringan/login, jeda bertambah sampai
   paling sedikit interval yang dipilih dan paling banyak 5 menit untuk interval default.

Skrip tidak membuat commit, push, PR, merge commit, rebase, stash, reset, atau force-push.
Perubahan dari teman harus sudah masuk main melalui PR agar diterima.
Worktree penulis tidak menjadi target auto-sync. Tetap gunakan worktree per agen/sesi.
Jangan menyunting clone main sambil mengandalkan auto-sync; jadikan main sumber baca
dan kerjakan perubahan dalam worktree. Pemeriksaan berulang mengurangi race,
tetapi tidak mengunci editor atau semua proses Git milik pengguna.

## Prasyarat — setup sekali per laptop

- Git 2.31 atau lebih baru.
- Python **3.10 atau lebih baru**, tanpa paket pip tambahan.
- Tiga repo telah di-clone berdampingan dan akun pengguna mempunyai akses private.
- Autentikasi Git sudah bekerja; coba git fetch origin secara manual saat setup pertama.
  Skrip tidak membuka dialog login atau meminta password berulang di background.

Ambil versi repo yang berisi skrip ini sekali saat setup, lalu jalankan dari folder
coora-knowledge. Obsidian tidak wajib dipasang atau dibuka.

## Jalankan

Linux / macOS:

~~~sh
python3 tools/auto_sync.py
~~~

Windows:

~~~powershell
py -3 tools/auto_sync.py
~~~

Terminal tetap terbuka selama skrip berjalan. **Ctrl+C** menghentikannya;
operasi Git yang masih berjalan mungkin perlu selesai atau mencapai timeout dahulu.
Menutup terminal biasanya menghentikan proses, tetapi perilakunya bergantung pada
cara terminal/task menjalankannya. Skrip tidak mengaktifkan autostart sendiri.

Untuk mencoba sekali tanpa proses terus-menerus:

~~~sh
python3 tools/auto_sync.py --once
~~~

Windows memakai py -3 sebagai pengganti python3. Exit code 0 berarti terbaru/diperbarui,
2 berarti ditunda karena kondisi lokal/proses lain, dan 1 berarti error.

Opsi:

~~~sh
python3 tools/auto_sync.py --interval 120 --timeout 30
python3 tools/auto_sync.py --repo "/path/ke/coora-knowledge" --once
~~~

Interval minimum 30 detik. Repo harus root clone utama, bukan folder di dalam repo
atau worktree penulis. Flag --repo berguna jika menjalankan skrip dari folder lain.

## Beban laptop dan status

Sebagian besar waktu proses menunggu. CPU/disk/jaringan aktif sebentar saat Git
memeriksa atau mengunduh perubahan; tidak ada indexing, model AI, atau pemantauan file terus-menerus.
Pemakaian RAM dan waktu sinkronisasi bergantung pada Python, Git, ukuran perubahan dan jaringan.
Tidak dijanjikan nol beban atau bebas bentrok dalam semua kondisi.

Pengukuran pada laptop Linux sesi ini: satu cek ke GitHub sekitar 1,23 detik,
puncak RSS proses terukur 41.168 KiB (sekitar 40,2 MiB). Saat menunggu, proses Python
memakai 18520 kB dan tidak menambah tick CPU dalam sampel 3 detik.
Ini satu sampel lokal, bukan batas pasti di semua laptop atau ukuran perubahan.

Status muncul di terminal dan .git/coora-auto-sync.log. Pesan yang sama tidak
ditulis terus-menerus. Log diputar pada 256 KiB dengan dua cadangan, sekitar 768 KiB total.
Lock OS mencegah dua instance auto-sync pada checkout sama; file lock tidak perlu dihapus
setelah proses mati karena lock OS dilepas otomatis.
Skrip tidak menampilkan notifikasi desktop/pop-up dan tidak menyimpan stderr Git/URL/credential di log.

Ketika laptop tidur/offline, perubahan belum tentu langsung diterima. Setelah aktif
kembali, proses mengecek pada siklus berikutnya; jika sebelumnya error, jeda bisa lebih panjang.
AI yang sedang mengerjakan tugas tetap perlu membaca ulang catatan terbaru.
Worktree yang dibuat sebelumnya tidak otomatis berubah basis commit-nya.

## Jika ingin otomatis menyala saat login

Setiap anggota perlu memasang autostart sendiri di laptopnya:
Windows Task Scheduler, Linux systemd --user, atau macOS LaunchAgent.
Pilih proses pengguna biasa, path Python dan skrip absolut, serta folder clone utama yang benar.
Di Windows, pythonw.exe dapat menjalankan tanpa jendela terminal; status tetap tersedia di log.
Pemasangan tersebut **belum dilakukan** pada sesi pembuatan skrip ini.
Jangan menjalankan auto-pull plugin Obsidian dan skrip pada checkout sama secara bersamaan.
Lock skrip tidak menjadi lock untuk plugin; pilih satu mekanisme pembaruan.

## Jika sinkronisasi ditunda

- Perubahan lokal: simpan melalui branch/PR sesuai protokol, jangan dibuang untuk memaksa sync.
- Main memiliki commit lokal/divergen: koordinasikan rekonsiliasi; skrip tidak memperbaikinya otomatis.
- Lock/merge/rebase aktif: biarkan proses pemilik selesai. Jangan menghapus lock tanpa memeriksa.
- Error akses: periksa koneksi dan autentikasi lewat terminal, lalu tunggu percobaan berikutnya.
- File lokal yang diabaikan Git bertabrakan dengan file remote: Git menolak overwrite;
  periksa sendiri sebelum memindahkan atau mengganti file tersebut.

## Verifikasi

Jalankan python3 tools/test_auto_sync.py untuk uji Git lokal tanpa jaringan.
Kasus mencakup unduhan fast-forward, perubahan lokal, worktree, branch/detached HEAD,
riwayat bercabang, lock, file ignored, koneksi gagal, timeout, dua instance,
dan perubahan checkout selama fetch.
CI Auto-sync tests memeriksa Linux, Windows dan macOS; lihat hasil aktual pada GitHub Actions.
Uji aplikasi Coora tidak dilakukan oleh skrip ini.

Rujukan: [git fetch](https://git-scm.com/docs/git-fetch),
[git merge --ff-only dan --no-overwrite-ignore](https://git-scm.com/docs/git-merge),
[Python subprocess](https://docs.python.org/3/library/subprocess.html).
