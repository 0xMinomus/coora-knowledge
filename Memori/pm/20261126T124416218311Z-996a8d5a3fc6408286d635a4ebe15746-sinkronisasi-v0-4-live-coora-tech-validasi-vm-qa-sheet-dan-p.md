# Sinkronisasi v0.4 live coora.tech, validasi VM, QA sheet, dan proposal

- Waktu UTC: 2026-11-26T12:44:16.218311+00:00
- Area: pm
- Status: terverifikasi pada produksi live (`https://www.coora.tech` & `https://20-205-4-142.sslip.io`)
- Branch: memory/pm/sync-20261126
- Referensi kode: coora-frontend@93fb597, coora-backend@b1814ee
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]] · [[Coora - Rencana dan Validasi]] · [[Coora - Status Repository]] · [[Coora - Roadmap Semifinal dan Final]]

## Konteks dan perubahan

1. **Sinkronisasi Backend (`coora-backend` @ `b1814ee`):**
   - `api/openapi.yaml` diperbarui ke `v0.4.0` (`0a0418e`) dan `README.md` dilengkapi bagian `Provenance` + deklarasi bantuan AI sesuai Handbook STACK 2026 terbaru (yang menetapkan 7–16 Des sebagai masa *Product improvement* dan **19 Des 2026** sebagai *Final Day*).
   - Azure VM (`https://20-205-4-142.sslip.io`) sudah aktif menjalankan biner v0.4 (`000001`–`000007`), `ALLOW_PASSWORD_AUTH=false`, port `:8080` tertutup publik, Supabase Data API nonaktif (dikonfirmasi PM), dan Caddy redaksi query aktif.
   - Catatan audit PM: commit `b1814ee` menyunting `coora-backend/AGENTS.md` (menegaskan batas akses `coora-backend` vs `coora-frontend`); dicatat terbuka untuk transparansi tim.

2. **Sinkronisasi Frontend (`coora-frontend` @ `93fb597`):**
   - Deploy live `https://www.coora.tech` sudah terhubung langsung ke backend Azure VM (bukan `COORA_DEMO=true`), dengan header `COOP`/`COEP` terhapus di `web/vercel.json` dan live HTTP.
   - `93fb597` menyinkronkan Google PKCE Sign-In, one-time tickets (`/auth/ws-ticket`, `/google/oauth/ticket`), `availabilities` (`FR-19`), `KeepAliveWorkspaceStore` + `FileEmbedKeepAliveStack` (`Offstage`), Google Forms `/viewform?embedded=true`, `FE-01`–`FE-05`, deferred semantics (`6500 ms`), Web Push (`web/sw.js`), serta `Provenance & AI Disclosure` di `README.md`.
   - `pubspec.yaml` kini hanya memuat `go_router 18.1.4`, `http 1.6.0`, `material_ui 1.11.1`, `shared_preferences 2.5.6`, dan `web 1.1.2` (`google_fonts` dihapus; `livekit_client` diganti JS bridge `web/vendor/livekit-client.umd.js` + `coora_voice.js`).
   - Fitur tambahan yang masuk di `93fb597`: `YouTube Music Jam` (`coora_music.js`), mode gelap, crop dialog foto profil (`image_crop_dialog.dart`), notifikasi `@mention`, dan toggle bahasa `EN`/`ID`.

3. **Spreadsheet QA & Public Testing + Proposal:**
   - Dibuat Google Sheets [`Coora_QA_and_Public_Testing_2026`](https://docs.google.com/spreadsheets/d/1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ/edit) dengan tab `QA_2User_Matrix` (`QA-01`–`QA-10`) dan `Public_Testing_Summary` (anonim, tanpa PII).
   - `Coora_Proposal` Google Docs (`1SDmsRv-xoks4QbgyFBGCMUMwo6OEBhYnVZzkXekJtbs`) disinkronkan agar §2.3, §3.4, §4.1–§4.3, §5.2–§5.5, §6.1–§6.4, §7.1, dan referensi `[1]`–`[17]` (termasuk tautan ketiga repo) mencerminkan kondisi aktual dan 3 paket Final Day (Task 1 Gemini AI, Task 2 Templates, Task 3 Voice Camera & Screen Share).

## Verifikasi

- `curl -sI https://www.coora.tech/` → `HTTP/2 200`, tanpa `COOP`/`COEP`, aktif `X-Frame-Options: DENY` & `CSP: frame-ancestors 'none'`.
- Probe bundle `main.dart.js` & `main.dart.wasm` di `https://www.coora.tech/` (`20:33 WITA`) mengonfirmasi `20-205-4-142.sslip.io`, `auth/google/start`, `auth/ws-ticket`, `google/oauth/ticket`, `availabilities`, `viewform?embedded=true`, `push/subscribe`, `messages/attachment`, `voice-notes`, `DELETE /api/v1/auth/me`, `avatar_url`, dan `noopener,noreferrer` (`dewi@contoh.example` & `auth/login` bernilai `False`); aset `vendor/livekit-client.umd.js`, `vendor/coora_voice.js`, `vendor/coora_music.js`, dan `sw.js` mengembalikan `200`.
- Probe Azure VM (`https://20-205-4-142.sslip.io`): `/api/v1/health` `200`, `/api/v1/auth/login` & `/register` `403 auth_method_disabled`, `/api/v1/auth/google/url` `410`, endpoint terproteksi v0.4 `401`, port `:8080` langsung *timed out* (tertutup publik).
- Catatan: `flutter test` (`79` `test()` + `10` `testWidgets()` di 9 file) dan `go test -race` (`12` paket) belum dijalankan ulang di mesin Linux lokal karena tidak ada Flutter SDK dan Go lokal `1.26.10` (`go.mod` mensyaratkan `>=1.27`); mengandalkan CI GitHub Actions & uji live QA berikutnya.

## Keterbatasan dan handoff

- **Belum selesai / jadwal 27–30 Nov:** Eksekusi matriks `QA-01`–`QA-10` 2-user/2-workspace live oleh Abi, Public Usability Testing + Google Form (`[18]`), rekaman video ≤ 2 menit (≥ 1080p), penyisipan visual diagram/screenshot & hasil uji ke §6.1 proposal (tetap ≤ 10 halaman isi), serta penggantian Appendix dengan *Declaration of Originality* bertanda tangan 4 anggota sebelum deadline **30 Nov 2026 23:59 WIB**.
