# Optimasi performa Android-desktop scroll, caching, dan animasi ScrollReveal landing

- Waktu UTC: 2026-11-29T11:04:25.108047+00:00
- Area: frontend
- Status: selesai; merged ke `main` `coora-frontend` & live di `https://www.coora.tech`
- Branch: memory/frontend/20261129-perf
- Referensi kode: coora-frontend PR #7 (50ad5b4), PR #8 (f4ff552), PR #9 (09f3adf)
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Indeks Memori]]

## Konteks dan perubahan

Sesi ini menindaklanjuti keluhan performa/drop FPS di Android dan desktop pada `coora-frontend` tanpa mengubah tampilan visual, palet warna, tipografi, maupun kompresi aset `.webp`.

1. **PR #7 (`50ad5b4`) — Performa rendering Android, landing lazy slivers, dan cache HTTP/WASM**:
   - `lib/main.dart`: `_scheduleDeferredSemantics()` membatalkan timer semantik 6500 ms dan melepas `pointerRoute` saat `PointerDeviceKind.touch`, sehingga scroll sentuh Android tidak memicu pohon DOM `<flt-semantics>`. Keyboard dan timer pasif untuk Lighthouse Accessibility tetap aktif.
   - `lib/features/landing/landing_page.dart` & `landing_motion.dart`: mengganti `SingleChildScrollView` menjadi `CustomScrollView` + `SliverList` (`SliverChildBuilderDelegate`) dengan `RepaintBoundary` per section; `ScrollLitWords` caching `split(' ')` dan update via `ValueNotifier`; `FloatCard` dan `_ProductShot` dibungkus `RepaintBoundary` dengan `cacheWidth` adaptif DPR.
   - `lib/shared/ui.dart` & `landing_page.dart`: mengganti `Opacity` (`saveLayer`) pada `_Hero._enter`, `PageEnter`, dan `Reveal` menjadi `FadeTransition` + cache `CurvedAnimation`; `_buildAvatarPhoto` memakai `cacheWidth`/`cacheHeight` sesuai DPR.
   - `lib/features/chat/chat_page.dart` & `lib/shared/shell.dart`: daftar pesan memakai `ListView.builder` (`_ChatListItem`) + `cacheWidth`/`cacheHeight` thumbnail 38×38; `_voiceSyncTimer` 20 detik dilewati saat `!isPageForeground()`.
   - `web/vercel.json`: mengubah `no-cache, no-store, must-revalidate` menjadi `public, max-age=0, must-revalidate` (halaman publik, JS/WASM, vendor) dan `private, no-cache, must-revalidate` (rute app terautentikasi), mempertahankan COOP/COEP tamu dan CSP.
2. **PR #8 (`f4ff552`) — Smooth desktop wheel scroll, deduplikasi `HomeStore`, sliver in-app, dan cache progres**:
   - `lib/features/landing/landing_motion.dart` & `landing_page.dart`: `SmoothWheelState` memakai satu `Ticker` interpolasi eksponensial (ganti `animateTo` berulang) dan bypass otomatis delta kecil/pecahan untuk touchpad/smooth-wheel; `scrollCacheExtent` `950px` di desktop agar layout `IntrinsicHeight` selesai lebih awal di luar layar.
   - `lib/main.dart`: pembatalan timer semantik 6500 ms diperluas ke `PointerDownEvent` dan `PointerScrollEvent` desktop nyata.
   - `lib/core/home_store.dart`: `HomeStore.refresh()` membandingkan seluruh field `HomeData` (`_sameHomeData`) dan melewati `notifyListeners()` bila data tidak berubah.
   - `lib/features/home/home_page.dart`, `workspace/overview_page.dart`, `notifications/notifications_page.dart`, `calendar/calendar_page.dart`: beralih ke `CustomScrollView`/`SliverList` + `RepaintBoundary` per section/kartu/grid.
   - `lib/core/page_cache.dart`, `workspace/board_page.dart`, `workspace/overview_page.dart`: `fetchTaskProgressBatch` dengan cache bersama per workspace (`progress-<workspaceId>`) dan batas konkurensi maks 4 request paralel, otomatis invalidasi melalui `invalidateWorkspaceCache`.
3. **PR #9 (`09f3adf`) — Animasi `ScrollReveal` GPU-composited pada landing page**:
   - `lib/features/landing/landing_motion.dart` & `landing_page.dart`: menambah `ScrollReveal` (`FadeTransition` + `Transform.translate` + `RepaintBoundary`, `420ms`, `kEaseOut`, menghormati `disableAnimationsOf`, melepas listener setelah tampil, dan menyimpan `revealed` set) pada `_FeatureSection`, `_TogetherSection`, `_StepsSection`, `_FaqSection`, dan `_CloseSection`.
4. **Keputusan cakupan**: Andika memilih **tidak** memisahkan `/` menjadi `landing.html` statis murni untuk menghindari duplikasi kode landing; seluruh aplikasi tetap Flutter Web.

## Verifikasi

- `flutter analyze` (pada `coora-frontend` setelah PR #9): `No issues found!`.
- `flutter test -r compact` (termasuk `test/perf_rendering_test.dart`): `+101: All tests passed!`.
- `flutter build web --release --wasm --no-web-resources-cdn --tree-shake-icons --pwa-strategy=none`: `✓ Built build/web` (`67.0s`).
- Deploy produksi Vercel: `https://coora-workspace-anovhinjs-aether-fex.vercel.app` -> aliased ke `https://www.coora.tech` (`Ready in 9s`).
- Verifikasi `curl -sI https://www.coora.tech/`: tamu `HTTP/2 200`, `cache-control: public, max-age=0, must-revalidate`, `cross-origin-opener-policy: same-origin`, `cross-origin-embedder-policy: credentialless`. Dengan `Cookie: coora_auth=1`: `HTTP/2 200` tanpa COOP/COEP.
- PageSpeed Insights (dilaporkan Andika pada sesi ini):
  - Setelah PR #7: Desktop `92 / 100 / 100 / 100` (FCP `0.2s`, LCP `0.2s`, TBT `80ms`, CLS `0`); Mobile `91 / 100 / 100 / 100` (FCP `0.8s`, LCP `0.8s`, TBT `40ms`, CLS `0`).
  - Sesaat setelah PR #8 (cold CDN): Desktop `87` (TBT `180ms`, SI `3.7s`), Mobile `90` (TBT `110ms`, SI `11.1s`), Accessibility/Best Practices/SEO tetap `100 / 100 / 100`.
- PageSpeed Insights pasca-PR #9 dan uji langsung pada perangkat Android fisik belum dijalankan di sesi ini.

## Keterbatasan dan handoff

- Skor Speed Index pada cold load `/` dibatasi ukuran unduhan awal `main.dart.wasm` (`3.4 MB`) + `skwasm.wasm` (`3.4 MB`) selama `/` dijalankan oleh Flutter Web.
- N+1 `GET /checkins` baru dimitigasi di frontend (cache bersama + maks 4 request paralel); penghapusan N+1 sepenuhnya masih memerlukan field progres terbaru di endpoint tasks `coora-backend`.
- Lingkungan lokal: GitHub CLI aktif sebagai `NeffexRa` (dengan `0xMinomus` tersedia di keyring), Vercel CLI aktif sebagai `neffexra` (`aether-fex/coora-workspace`), Flutter `3.50.1` terpasang di `~/.local/opt/flutter` (masuk `$PATH` via `~/.bashrc` dan `~/.local/bin`), serta folder deploy staging di `~/.local/share/coora-vercel-deploy`.
