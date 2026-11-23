# Web app Coora, login username, dan versi statis Vercel

- Waktu UTC: 2026-11-23T07:38:05.980858+00:00
- Area: frontend
- Status: implementasi di PR frontend, belum merge. Login username dan versi statis adalah keputusan Anggra untuk user testing dan belum ditetapkan tim.
- Branch: memory/frontend/web-app-20261123
- Referensi kode: https://github.com/0xMinomus/coora-frontend/pull/2 (branch `feat/core-flow-20261123`, head 777c732)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]

## Konteks dan perubahan

- Aplikasi Flutter web dibangun dari desain F-01 sampai F-24 memakai Flutter 3.50.1.
- Fitur: daftar dan masuk, Beranda, workspace, undangan, papan tugas, detail tugas, check-in, hambatan, chat, kalender kelompok, Kalender saya, file Google, voice LiveKit, notifikasi, pengaturan workspace, dan pengaturan akun.
- Interaksi: progres check-in di kartu tugas, drag jadwal dengan snap 15 menit dan Urungkan, transisi menu, serta hover yang stabil.
- Login: Anggra meminta login Google diganti sementara. Dipilih username + sandi lewat `/auth/register` dan `/auth/login`, dengan username dipetakan ke `<username>@coora.invalid`. Username tanpa sandi ditolak karena akun bisa diambil alih.
- Ini berbeda dari kebijakan backend Google-only (`ALLOW_PASSWORD_AUTH=false`), jadi perlu kesepakatan Art dan Andika sebelum mode backend dipakai.
- Versi statis: Anggra meminta website tetap bisa dites sebelum VM diubah. Build `--dart-define=COORA_DEMO=true` live di https://coora-workspace.vercel.app, data tersimpan per browser, tanpa panggilan API.
- Vercel menolak deploy dari repo karena penulis commit bukan anggota tim `aether-fex`. Atas izin Anggra, deploy memakai salinan `build/web` di luar repo tanpa `.env.local`.

## Verifikasi

- `dart format`, `flutter analyze`, `flutter test`, dan `flutter build web --release`: lolos pada 23 November 2026.
- Klik alur utama di mode statis: desktop dan lebar HP.
- API live: `GET /health` 200, `POST /auth/login` 403 `auth_method_disabled`, dan origin Vercel belum mendapat header CORS.
- Belum diuji terhadap backend live: daftar, login, tugas, chat realtime, WebSocket, file Google, voice, dua pengguna, dan konflik versi 409.
- Belum diuji: auto-scroll saat drag kalender dan drag di layar sentuh.

## Keterbatasan dan handoff

- Versi statis tidak bisa membuktikan kolaborasi karena tester tidak berbagi data. Sandinya juga tidak diperiksa, jadi tester diminta tidak memakai sandi asli.
- Untuk mode backend, Art atau Andika perlu mengubah `C:\coora\.env`: tambah `https://coora-workspace.vercel.app` ke `CORS_ALLOWED_ORIGINS`, set `ALLOW_PASSWORD_AUTH=true`, set `GOOGLE_OAUTH_SUCCESS_REDIRECT=https://coora-workspace.vercel.app/`, lalu restart task `CooraAPI`.
- Setelah itu build tanpa `COORA_DEMO`, deploy ulang, dan uji dua akun.
- Belum ada reset sandi, kamera, berbagi layar, serta halaman Ketentuan layanan dan Kebijakan privasi.
