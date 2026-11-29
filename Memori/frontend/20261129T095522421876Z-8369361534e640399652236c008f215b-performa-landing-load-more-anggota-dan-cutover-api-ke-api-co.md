# Performa landing, load more anggota, dan cutover API ke api.coora.tech

- Waktu UTC: 2026-11-29T09:55:22.421876+00:00
- Area: frontend
- Status: selesai, sudah di `main` coora-frontend dan live di https://www.coora.tech
- Branch: memory/frontend/perf-member-api-20261129
- Referensi kode: coora-frontend@747cf7f (commit 221c1a9, 3b8e7cd, eb7fa0f, cd8d561)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

Pekerjaan 27–28 Nov 2026 atas permintaan Anggra, dikerjakan dengan bantuan Claude (Claude Code).

1. **Performa landing (`221c1a9`).** PageSpeed live sebelumnya: mobile 71 (TBT 1.000 ms, Speed Index 7,8 s), desktop 69, Best Practices 81. Penyebab: tanpa cross-origin isolation, skwasm merender di main thread.
   - `web/vercel.json`: COOP `same-origin` dan COEP `credentialless` hanya untuk `/` dan `/welcome`, dan hanya bila browser **tidak** punya cookie `coora_auth` (tamu). Dokumen app tidak pernah terisolasi, jadi embed Google Docs tetap jalan.
   - `web/index.html`: cookie `coora_auth` disinkronkan dengan sesi tersimpan. Browser yang sudah login tapi kebetulan mendarat di dokumen terisolasi dimuat ulang sekali.
   - Landing: tombol CTA ke `/login` memakai muat ulang penuh saat terisolasi. Section di bawah hero baru dibangun setelah interaksi pertama (pointer, roda, keyboard, atau pembaca layar). Link navbar menunggu targetnya terbangun.
   - Dicoba dan dibatalkan karena tidak berpengaruh: shell loading berwarna biru seperti hero, serta animasi masuk hero dipendekkan atau dihapus.
2. **Load more anggota.** Satu grup sudah lebih dari 60 anggota, sehingga daftar anggota sangat panjang.
   - Kartu Group progress di Overview (`3b8e7cd`): 8 baris awal, tombol "Tampilkan N lagi (M tersisa)" menambah 10, lalu "Tampilkan lebih sedikit". Urutan: tugas aktif, lalu tugas selesai.
   - Panel Anggota di Manage (`eb7fa0f`): 10 baris awal, tambah 20 per klik. Owner, koordinator, dan pengguna sendiri selalu di atas; sisanya urutan asli.
3. **Cutover API ke `https://api.coora.tech` (`cd8d561`)**, sesuai handoff Art (backend) 28 Nov.
   - Tahap 1: A record `api` → `20.205.4.142` ditambahkan di DNS Vercel (`rec_5566a751eea61e70274430d6`). Wildcard `*` bawaan Vercel dibiarkan, karena record spesifik didahulukan. CAA mengizinkan Let's Encrypt.
   - Tahap 3: default `apiBase` di `lib/core/api.dart` diganti ke `https://api.coora.tech`. WebSocket ikut menjadi `wss://api.coora.tech` karena diturunkan dari `apiBase`.
   - Frontend live 21:13 WIB; Art mengganti `GOOGLE_REDIRECT_URL` di VM, aktif 21:21 WIB. Di antara dua waktu itu (±8 menit) login Google tidak bisa dipakai.

## Verifikasi

- Lighthouse lokal, build lama dan baru diukur bergantian di mesin yang sama: mobile 78–82 → 91–92 (TBT 550–730 → 230–310 ms), desktop dengan CPU 4× lebih lambat 78 → 95–97, Best Practices 81 → 100.
- PageSpeed live setelah deploy `221c1a9`: mobile 91 (TBT 60 ms), desktop 93 (TBT 70 ms), Best Practices 100, Accessibility dan SEO 100.
- Header live dicek dengan curl: tanpa cookie, `/` dan `/welcome` mengirim COOP/COEP; dengan cookie `coora_auth=1` dan di `/login`, keduanya tidak dikirim.
- Load more: dicek di build demo dengan batas sementara 2 (demo hanya punya 4 anggota). Tombol muncul, membuka sisa anggota, lalu menjadi "Tampilkan lebih sedikit". Batas dikembalikan ke 8/10 sebelum commit. **Belum** diuji langsung pada grup 60+ anggota di live.
- Cutover API: health `https://api.coora.tech/api/v1/health` 200 (db ok); sertifikat Let's Encrypt berlaku sampai 26 Feb 2027; CORS mengizinkan `https://www.coora.tech`; `/auth/google/start` mengarah ke callback `api.coora.tech` dan Google menampilkan halaman login tanpa `redirect_uri_mismatch`; handshake WebSocket tanpa token dijawab 401. Anggra mengonfirmasi login Google, chat realtime, dan hubungkan Google Drive berfungsi setelah cutover.
- `flutter analyze` bersih; `flutter test` 95 test lulus di setiap commit.

## Keterbatasan dan handoff

- Speed Index mobile di PageSpeed masih tinggi (7,8–9,3 s) karena engine Flutter sekitar 3 MB. Skor mobile bisa turun sedikit di bawah 90 di run lain.
- Header isolasi landing bergantung pada cookie `coora_auth`. Jangan memberi COOP/COEP ke route app, karena embed Google Docs akan diblokir.
- Host `20-205-4-142.sslip.io` masih aktif di Caddy dan masih terdaftar di Google Cloud Console. Penghapusan diserahkan ke Art setelah stabil, bersama pembaruan `ENDPOINT.md`, `PROGRESS.md`, `README.md`, `api/openapi.yaml`, dan penghapusan `HANDOFF.md` di repo backend.
- Deploy dilakukan manual dengan `vercel deploy --prod` dari salinan build di luar repo (project Vercel `coora-workspace`).
