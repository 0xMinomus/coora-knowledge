# TRD — Coora Student Space

Technical Requirements Document **v0.1** · 19 November 2026.
Rancangan internal berdasarkan [[PRD]] dan [[Coora - Sumber Acuan]], bukan sistem yang sudah dibangun.
Label “usulan” berarti perlu disepakati pemilik teknis; tidak menambah klaim abstrak.

## Arsitektur

~~~mermaid
flowchart LR
  FE["Flutter / Dart web"] -->|"HTTPS API"| BE["Go backend"]
  FE <-->|"event dan voice: implementasi teruji tim"| RT["Realtime / voice"]
  BE --> DB[("Supabase PostgreSQL")]
  FE -->|"UI editor dengan izin pengguna"| GW["Google Workspace"]
  BE -->|"OAuth dan API file terpilih"| GW
  BE -->|"audio sementara, key server-side, opsional"| AI["Gemini"]
~~~

Pemilihan library dan topologi RT/voice belum dikunci. Jangan menganggap WebSocket
sebagai transport media suara atau otomatis menganggap Go adalah media server/SFU.
Ambil implementasi eksperimen tim sebagai masukan, lalu dokumentasikan hasil uji.
API Google dipakai untuk operasi dokumen, bukan penyedia komponen editor lengkap.
Mekanisme editor web yang telah diuji tim perlu dicatat dan diuji ulang pada Flutter web/deployment.

## Batas repository

- coora-frontend: Flutter/Dart, UI/UX, state, API client, rendering file/voice sesuai integrasi aktual.
- coora-backend: Go, otorisasi, API, migrasi PostgreSQL, kontrak, integrasi Google/Gemini.
- coora-knowledge: dokumen aktif, PDF acuan, keputusan, validasi, catatan memori.
- PRD/TRD hanya diedit di knowledge. Kontrak HTTP mesin disarankan di api/openapi.yaml
  backend; kontrak event berversi disimpan bersama backend dan ditautkan dari vault.
- Kontrak belum diimplementasikan saat bootstrap; frontend boleh memakai mock berlabel.
  Catat SHA kontrak yang digunakan, dan uji dengan backend nyata sebelum klaim integrasi.

## Struktur kode

Frontend: `lib/app`, `lib/core`, `lib/features`, `lib/shared`; `test/` untuk pengujian.
Backend: `cmd/api`, `internal/auth`, `internal/workspace`, `internal/task`, `internal/chat`,
`internal/schedule`, `internal/google`, `internal/ai`; `migrations` dan `api`.
Jangan menambah framework/dependency sebelum versi dan alasan pemilihannya dicatat.

## Identitas dan otorisasi

Penyedia auth masih terbuka. Memakai PostgreSQL Supabase tidak berarti Supabase Auth dipilih.
Go memverifikasi identitas/token dan keanggotaan workspace untuk semua endpoint/event.
Jangan percaya workspace_id/user_id dari client tanpa pemeriksaan server.
Matriks owner/member dan reviewer AI perlu diputuskan sebelum fitur terkait.
Database diakses backend sesuai arah proyek; jangan memberi kredensial DB/service-role ke client.
Mekanisme RLS dan role database harus sesuai jalur koneksi aktual, bukan diasumsikan aktif otomatis.

## Model data konseptual — usulan

| Entitas | Isi minimum | Invarian |
| --- | --- | --- |
| users | id, identitas provider, nama tampilan | Identitas stabil; minimalkan data pribadi |
| workspaces | id, nama, creator, waktu | Pemilik sah |
| workspace_members | workspace, user, role | Unik per pasangan; aturan role ditegakkan server |
| invitations | workspace, token_hash, expiry, status | Token tidak ditebak, tidak disimpan/log sebagai plaintext |
| tasks | workspace, judul, status, pemilik, due_at, version | Assignee anggota; status valid; isolasi workspace |
| messages | workspace/channel, pengirim, isi, waktu | Pengirim anggota; urutan/pagination terdokumentasi |
| schedules | workspace, judul, starts_at, ends_at, creator | ends_at setelah starts_at; tampil timezone benar |
| reminders | target, due_at, delivery_status | Pengiriman idempoten; kanal masih keputusan terbuka |
| google_file_links | workspace, file_id, tipe, nama | Tidak menyiratkan semua anggota punya izin file Google |
| voice_sessions | workspace, status, metadata minimum | Tidak menyimpan media audio permanen |
| ai_sessions | workspace, pemicu, status, usage, summary | Kuota server-side; ringkasan sesuai kebijakan retensi |
| task_suggestions | ai_session, draf, status, approved_task_id | Peninjauan wajib; persetujuan hanya satu kali |
| oauth_connections | user, token terenkripsi, scope | Server-only, revoke dan expiry ditangani |

Detail FK/index, satu/multi-assignee, TTL dan penghapusan akun belum difinalkan.
Jangan menerapkan tabel token atau audio hanya berdasarkan tabel konseptual ini tanpa threat review ringan.
Semua perubahan skema memakai migrasi berversi; seed demo sintetis dapat diulang.

## Kontrak API — kelompok usulan

Prefix yang disarankan /api/v1, belum kontrak resmi:
sesi/auth; workspaces dan invitations; members; tasks; chat/messages;
schedules/reminders; google connections/files; voice-session metadata;
ai sessions, summaries, suggestions dan approval.
Art dan Anggra menyepakati method/path, request/response, pagination, error,
idempotency dan aturan izin sebelum implementasi masing-masing.
Untuk error: gunakan kode mesin stabil, pesan aman, field errors bila perlu dan request id.
Bedakan unauthenticated, forbidden, not found, validation, conflict, limit dan upstream failure.
Timestamp pertukaran dalam ISO 8601 UTC; simpan tipe PostgreSQL yang sesuai zona waktu.
Deadline date-only perlu model tersendiri bila dipilih; jangan diam-diam menggeser tanggal.

## Realtime dan konflik produk

Pilih transport sesuai eksperimen; autentikasi subscription/room dan authorize tiap workspace.
Event harus punya id/version agar client dapat menangani duplikasi dan reconnect.
Setelah reconnect, ambil state persisten terkini.
Usulan task update memakai optimistic concurrency/version; konflik ditampilkan atau di-refresh,
bukan overwrite diam-diam. Rincian harus dibuktikan lewat uji dua pengguna.

## Google Workspace

OAuth file terpilih dengan scope sekecil yang dibutuhkan dan callback/origin terdokumentasi.
Pilih mekanisme browser OAuth yang benar untuk client terpilih; validasi state/PKCE bila relevan.
Secret dan refresh token disimpan server-side dengan proteksi yang sesuai.
Uji Docs, Sheets dan Slides secara terpisah: login, edit, kolaborasi, izin dicabut,
file tidak dibagikan, sesi browser, dan lingkungan deployment.
Jangan menjanjikan iframe/editor generik untuk semua kondisi berdasarkan satu eksperimen.

## Jadwal dan pengingat

Kalender bersama mendukung jadwal kelompok dan deadline tugas.
Evaluasi wajib mencakup waktu menyepakati meeting time sesuai abstrak final.
Availability/polling adalah opsi rancangan yang belum dipilih; kalender deadline saja
belum membuktikan persoalan mencari waktu bersama selesai.
Pengingat boleh dimulai dengan mekanisme sederhana yang disepakati; deduplikasi,
timezone, retry dan kondisi browser tertutup harus dijelaskan sesuai implementasi nyata.

## AI opsional — target Final Day

Consent peserta → mulai capture terbatas → backend cek/menahan kuota →
pemrosesan Gemini → validasi output → hapus buffer sementara Coora →
tampilkan draf → review/edit → simpan usulan disetujui sebagai tugas.
Diagram ini rancangan; consent untuk peserta baru, penghentian sesi dan aturan reviewer masih terbuka.
Banner/chime memberi transparansi; keduanya saja tidak membuktikan persetujuan semua peserta.
Batasi ukuran/durasi audio dan memori; cleanup pada sukses, timeout, error, pembatalan
dan disconnect. Verifikasi lifecycle; jangan mengklaim penghapusan RAM forensik seketika.
Key Gemini hanya di backend. Terapkan rate limit dan pencatatan usage tanpa audio/log sensitif.
Konfigurasi lama 5 sesi/60 menit per workspace dan 3 pemicuan per user/hari
adalah rancangan kebijakan tim, bukan angka tertulis abstrak; rincian agregasi/reset perlu dikonfirmasi.
Bila limit/AI error, kolaborasi manual tetap tersedia.
Output draf memerlukan validasi skema; jangan mengarang assignee/deadline yang ambigu.
Approval memakai transaksi dan kunci unik/idempotency: satu usulan paling banyak satu tugas;
usulan ditolak tidak masuk board; user tidak boleh menyetujui lintas workspace.
Penghapusan buffer Coora tidak menjamin retensi di penyedia eksternal; kebijakannya perlu diverifikasi.

## Environment dan operasi

Versi Flutter/Dart/Go dipatok saat bootstrap aplikasi, bukan dipilih diam-diam sesi ini.
README kode berisi prasyarat, setup, run, test dan known limitations ketika kode tersedia.
Contoh konfigurasi tidak berisi kredensial. Backend memerlukan pengaturan port/origin/database,
auth dan integrasi sesuai library terpilih; frontend hanya nilai publik seperti base URL.
Hosting belum ditetapkan; pastikan TLS, callback, realtime dan kebutuhan voice sesuai.
Pisahkan data demo dari data nyata; siapkan local fallback dan akses juri sesuai kebutuhan.

## Pengujian dan Definition of Done

Uji dua pengguna, dua workspace, undangan invalid/expired, akses ilegal, persistensi reload,
update bersamaan, reconnect chat, izin mikrofon, file Google dicabut, timezone dan pengingat.
Final Day menambah consent/limit/AI error/cleanup dan approval retry tanpa duplikasi.
Setiap fitur selesai memerlukan bukti sesuai acceptance PRD, referensi commit, dan known limitations.
FE: format/analyze/test/build relevan setelah aplikasi ada.
BE: gofmt/vet/test/build relevan setelah modul ada.
Bootstrap ini hanya memverifikasi dokumentasi, PDF, workflow memori dan repository.

## Rekam keputusan

[[Coora - Protokol Memori Bersama]] mengatur catatan baru dan koordinasi dokumen inti.
Jangan mengubah scope atau menyelesaikan pekerjaan final yang telah ditahan tanpa keputusan PM.
