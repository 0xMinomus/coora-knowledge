# Audit frontend, kelengkapan UI Figcraft, empty state, dan optimasi Lighthouse

- Waktu UTC: 2026-11-23T09:06:00.483906+00:00
- Area: frontend
- Status: selesai di branch PR frontend; belum di-merge ke main kode
- Branch: memory/frontend/figcraft-lh-20261123
- Referensi kode: https://github.com/0xMinomus/coora-frontend/pull/3 (646d32d)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]]

## Konteks dan perubahan

Audit codebase `coora-frontend` terhadap file desain `Coora - User Flow dan Wireframe Beranda (1).figcraft`, perbaikan bug, penambahan UI yang belum lengkap + empty state untuk mode demo/kosong, serta optimasi Lighthouse pada build web Wasm (`COORA_DEMO=true` lokal di `http://localhost:8080`).

### Perbaikan bug & perilaku inti
- `lib/features/home/home_page.dart`: memperbaiki akses `d.workspaces.first.myRole` ke `firstOrNull?.myRole`.
- `lib/core/demo_api.dart`: mengganti delay `120 ms` ke `Future.microtask`, memperbaiki `markRead` & persistensi notifikasi, memperbaiki hitungan `unread` pada `home()`, menambahkan `color` jadwal, serta menambahkan `resetDemo(empty: ...)` agar kondisi kosong dapat diuji langsung.
- `lib/features/auth/auth_form.dart`: menambahkan `Semantics` label dan `hintText` pada kolom username, nama, dan sandi sehingga `<input id="current-password">` lolos audit label aksesibilitas.

### Kelengkapan UI Figcraft & empty state
- **Shell & Profil** (`lib/shared/shell.dart`): tombol pencarian `Cari di Coora` + pintasan `Ctrl K` / `Cmd K` dengan modal pencarian lintas workspace/tugas/jadwal/halaman; menu profil (`F-22`) dengan header identitas, dialog `Ubah nama tampilan`, `Pengaturan`, dan `Keluar`.
- **Beranda & Ringkasan** (`home_page.dart`, `overview_page.dart`): kartu pratinjau `Nanti beranda ini berisi` (`F-02`), strip kalender 7 hari `WeekStrip` (`Kalender saya` / `Minggu ini`), panel `Butuh perhatian` beserta empty state tenang, dan CTA empty state tugas/file/jadwal.
- **Tugas & Dialog** (`dialogs.dart`, `board_page.dart`, `task_panel.dart`): pemilih durasi link undangan (`1/3/7/30 hari`) + tombol `Bagikan ke WhatsApp`, dropdown pemilik ber-avatar + pemilih jam deadline, empty state kolom Kanban, chip cepat progres `0%-100%`, dan kotak riwayat check-in kosong.
- **Chat, File, Voice, Notifikasi** (`chat_page.dart`, `files_page.dart`, `voice_page.dart`, `notifications_page.dart`): panel kanan desktop (`Voice room` + `Anggota`) & starter chips `S-10`; daftar file `240 px`, keluar layar penuh via `Esc`, CTA `S-13`, dan pratinjau simulasi di mode demo; tombol kontrol `Kamera` & `Bagikan layar` nonaktif + CTA ke chat saat voice belum dikonfigurasi; pengelompokan tanggal notifikasi & CTA `S-12`.
- **Kalender** (`calendar_page.dart`, `models.dart`, `api.dart`, `theme.dart`): toggle `Minggu`/`Bulan` (`_MonthGrid`), 5 palet warna jadwal (`ScheduleColors`), overlay `S-11` saat minggu kosong, dan filter workspace + empty state `S-15` di `MyCalendarPage`.
- **Pengaturan & Login** (`workspace_settings_page.dart`, `account_page.dart`, `login_page.dart`): `Atur link`, ringkasan `Apa beda perannya?`, konfirmasi hapus workspace (`Batal` + indikator cocok), info username/zona waktu, preferensi notifikasi lokal (`SharedPreferences`), tombol `Kosongkan data uji` / `Reset ke data contoh`, dan badge kartu pratinjau `_QA`.

### Optimasi Web & Lighthouse
- Bundel lokal `InstrumentSans` (`400` & `500`) di `assets/fonts/` dan hapus fetch runtime `google_fonts` di `theme.dart`.
- Lazy-load `livekit_client` via `lib/features/voice/livekit_bridge.dart` (`deferred as bridge`).
- Menunda `SemanticsBinding.instance.ensureSemantics()` ke post-frame pertama di `lib/main.dart`.
- Menambahkan `web/index.html` (`viewport`, preload `skwasm.wasm` & `main.dart.wasm`, shell HTML FCP/LCP serasi `LoginPage`), `web/flutter_bootstrap.js` (shim `Intl.v8BreakIterator` berbasis `Intl.Segmenter` agar nol deprecation dan nol console error), `web/manifest.json`, `web/robots.txt`, serta header cache + COOP/COEP (`credentialless`) di `web/vercel.json`.

## Verifikasi

- `flutter analyze`: `No issues found!`
- `flutter test` (`test/color_transition_test.dart`): `3/3` lulus (termasuk uji default warna `Schedule` dan `DemoApi.resetDemo(empty: true)`).
- Build release `--wasm --no-web-resources-cdn --tree-shake-icons`: lulus untuk mode `COORA_DEMO=true` maupun `COORA_DEMO=false`.
- Audit Lighthouse pada server lokal gzip (`http://127.0.0.1:8080/`):
  - **Desktop**: Performance `100` (FCP `0.2 s`, LCP `0.2 s`, TBT `50 ms`, CLS `0`, Speed Index `1.1 s`), Accessibility `100`, Best Practices `100` (`errors-in-console`: 0, `deprecations`: 0), SEO `100`.
  - **Mobile**: Performance `83` (FCP `0.7 s`, LCP `0.7 s`, CLS `0`, TBT `580 ms`, Speed Index `4.5 s`), Accessibility `100`, Best Practices `100`, SEO `100`.

## Keterbatasan dan handoff

- Skor Performance Lighthouse Mobile berada di `83` karena inisialisasi runtime Dart/SkWasm (`skwasm.wasm` + `main.dart.wasm`) di bawah throttling CPU 4x dan jaringan Slow 4G. Pengguna memilih membiarkan kondisi saat ini (Desktop `100/100/100/100`, Mobile `83/100/100/100`).
- Perubahan kode frontend berada di PR `https://github.com/0xMinomus/coora-frontend/pull/3` (`feat/figcraft-ui-lighthouse-20261123`, commit `646d32d`) dan menunggu merge ke `main`.
- Field warna jadwal (`color`) belum dikirim ke endpoint backend (`HttpApi` tetap memakai payload lama) hingga kontrak API warna jadwal disepakati dengan backend.
