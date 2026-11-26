# Hasil QA 2-User Live (`QA-01`–`QA-10`): 10/10 PASS

- Waktu UTC: 2026-11-26T15:31:00Z
- Area: qa
- Status: 10/10 PASS (100%) terverifikasi live pada `https://coora.tech` & `https://20-205-4-142.sslip.io`
- Branch: memory/qa/qa-2user-live-20261126
- Referensi kode: coora-frontend@75cc4be, coora-backend@4ee4e13
- Terkait: [[PRD]] · [[TRD]] · [[Coora - Rencana dan Validasi]] · [[Coora - Memori Proyek]] · [[Coora - Roadmap Semifinal dan Final]]

## Konteks dan perubahan

Eksekusi matriks uji end-to-end 2 pengguna × 2 workspace (`WS-1` & `WS-2`) dilakukan oleh **Kadek Sabda Abilian** (User A, Owner) dan **I Komang Andika Putra** (User B, Member) pada **26 November 2026** menggunakan akun serta workspace dummy (tanpa data kuliah/pribadi nyata).

- **Lingkungan uji:** `https://coora.tech` (FE `75cc4be`) terhubung live ke Azure VM `https://20-205-4-142.sslip.io` (BE `4ee4e13`).
- **Platform & browser teruji:** **macOS, Linux, dan Windows** pada **Safari dan Chrome**.
- **Bukti screenshot lengkap (10/10):** [`Coora_QA_and_Public_Testing_2026` (`QA_2User_Matrix`)](https://docs.google.com/spreadsheets/d/1y-TBDJ3jktmKYRJ3drRd7oOPcBsDioP-0gcoWA2aeSQ/edit).

## Ringkasan hasil uji (`QA-01`–`QA-10`)

| ID | Modul | Hasil Observasi Aktual | Status | Severity |
| --- | --- | --- | --- | --- |
| QA-01 | Auth & Profile | Login Google PKCE, display name, `@username` (`@0xandika`, `@abilian...`), dan avatar crop bertahan setelah `F5` di Chrome/Safari; `POST /api/v1/auth/login` mengembalikan `HTTP/2 403` lewat Caddy. | PASS | None |
| QA-02 | Workspace & RBAC | `WS-1` & `WS-2` dibuat; preview/join undangan sebagai member berhasil; akses `WS-2` & aksi owner oleh member ditolak (`403`); tautan dicabut menampilkan layar *Invitation revoked*. | PASS | None |
| QA-03 | Kanban & Conflict (`409`) | Tugas `Laporan Alpro` sinkron real-time dan bertahan reload; edit serentak memicu error merah `task version conflict; refresh and retry` (`409`) tanpa menimpa diam-diam. | PASS | None |
| QA-04 | Check-in & Blockers | Check-in tugas `Laporan Lapirin` (progres `10%` / blocker) langsung muncul; balasan koordinator (`Coordinator: aight i'll hlp u`) bertahan setelah reload. | PASS | None |
| QA-05 | Chat, Media & Reconnect | Pesan teks, mention `@username`, lampiran, dan voice note sinkron antar 2 anggota online; pesan saat offline pulih otomatis setelah WebSocket reconnect. | PASS | None |
| QA-06 | Google Drive Keep-Alive | Google Docs, Sheets, dan Slides terbuka di dalam tab Coora tanpa error `COOP`/`COEP`; `Offstage` menjaga sesi saat pindah tab; prompt sesi/izin dicabut ditangani aman dengan fallback `Open in Google`. | PASS | None |
| QA-07 | LiveKit Voice & Music Jam | 2 peserta bergabung di voice room LiveKit `WS-1` dengan audio 2 arah jernih; YouTube Music Jam menyinkronkan pemutaran DJ & antrean; `End/Leave` dan penolakan izin mic tertangani tanpa crash. | PASS | None |
| QA-08 | Schedule, FR-19 & Timezone | Tab `Meeting availability` (`FR-19`) menampilkan chip `Central Indonesia Time`, saran waktu sepakat, dan slot anggota lintas macOS Safari & Linux Chrome; warna dan timezone bertahan reload. | PASS | None |
| QA-09 | Web Push & Isolation | Notifikasi OS Web Push (`Mention in WS-2`) tampil dari `www.coora.tech`; status terbaca bertahan reload dan notifikasi tidak bocor antar workspace. | PASS | None |
| QA-10 | Sole-Owner Guard & Delete | Penghapusan akun sole-owner ditolak dengan toast `transfer ownership or delete your workspaces before deleting your account` (`409 sole_owner`); hapus akun uji setelah syarat terpenuhi berjalan bersih. | PASS | None |

## Verifikasi

- Seluruh **10 dari 10 kasus uji (`100%`)** berstatus `PASS` dengan `0` defect terbuka (`Severity: None`) dan dilampiri bukti tangkapan layar pada tab `QA_2User_Matrix`.
- Validasi vault `python3 tools/check_vault.py` lulus sebelum merge/push.

## Keterbatasan dan handoff

- Uji ini membuktikan kestabilan fungsional, isolasi peran, dan lintas platform (`macOS`, `Linux`, `Windows` · `Safari & Chrome`) pada 2 pengguna; **belum** menggantikan uji usability komparatif publik (`n >= 5–15`) yang dijadwalkan **27 November 2026**.
- Audit ulang skor Lighthouse Mobile dijadwalkan setelah polesan branding, logo, dan landing page `https://coora.tech` oleh Anggra.
