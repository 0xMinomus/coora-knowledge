# Coora — Flowchart Aplikasi

Induk: [[PRD]] · Terkait: [[Coora - Kebutuhan Produk]] · [[Coora - Arsitektur dan Integrasi]] · [[Coora - Rencana dan Validasi]] · [[Coora - Limitasi dan Risiko]] · [[Coora - Memori Proyek]]

> Catatan status: Seluruh alur di bawah adalah **rancangan sistem (PRD v0.2)**, bukan bukti bahwa fitur sudah diimplementasikan atau teruji. Titik yang ditandai **(Perlu Uji)** dan **(Keputusan Terbuka)** merujuk pada daftar risiko dan pertanyaan terbuka di [[Coora - Rencana dan Validasi]].

---

## 1. Flowchart Utama Aplikasi (End-to-End User Journey)

```mermaid
flowchart TD
    Start(["Buka Web App Coora (React + TS + Vite)"]) --> HasAcc{"Sudah punya akun?"}
    HasAcc -- "Tidak" --> Reg["Registrasi Akun (FR-01)"]
    HasAcc -- "Ya" --> Login["Login ke Akun (FR-01)"]
    Reg --> AuthDB["Verifikasi via Backend Go dan Supabase PostgreSQL"]
    Login --> AuthDB

    AuthDB --> HasInvite{"Masuk lewat undangan?"}
    HasInvite -- "Tidak" --> CreateWS["Buat Workspace Proyek sebagai Owner (FR-02)"]
    CreateWS --> GenInvite["Buat Tautan atau Kode Undangan (FR-03)"]
    GenInvite --> InviteMem["Undang Anggota Kelompok"]
    HasInvite -- "Ya" --> JoinWS["Gabung Workspace via Kode atau Tautan (FR-03)"]

    InviteMem --> Dashboard["Dashboard Workspace Kelompok"]
    JoinWS --> Dashboard

    Dashboard --> ModKanban["Papan Kanban dan Tugas (FR-04 s.d. FR-10)"]
    Dashboard --> ModChat["Chat Teks Workspace (FR-11)"]
    Dashboard --> ModDocs["Akses Dokumen Google Workspace (FR-17)"]
    Dashboard --> ModVoice["Voice Room Milik Coora (FR-12)"]
    Dashboard --> ModCal["Kalender, Pengingat, dan Progres (FR-16, FR-18)"]

    ModKanban --> TaskOps["Buat, Edit, Atur Assignee dan Deadline, Tambah Lampiran"]
    TaskOps --> StatusMove["Ubah Status: Not Started -> In Progress -> Completed"]
    StatusMove --> AutoSync["Auto-Save dan Sinkronisasi Real-Time (FR-08, FR-09)"]
    AutoSync --> ModCal

    ModVoice --> VoiceAI{"Aktifkan Asisten AI? (FR-14)"}
    VoiceAI -- "Tidak" --> NormalCall["Diskusi Suara Normal Tanpa AI"]
    VoiceAI -- "Ya" --> AIReview["Ringkasan Diskusi dan Usulan Tugas Ditinjau Anggota (FR-15)"]
    AIReview -- "Disetujui" --> AutoSync
    AIReview -- "Ditolak atau Diabaikan" --> ModVoice

    ModDocs --> DocsFlow["Alur OAuth dan Uji Editor Google Docs, Sheets, Slides"]
```

---

## 2. Alur Detail: Voice Room, Gemini AI, Limit Harian, & Human Review

```mermaid
flowchart TD
    VStart(["Anggota Masuk Voice Room Coora (FR-12)"]) --> AIBtn["Anggota Menekan Tombol Aktifkan AI (FR-14)"]
    AIBtn --> Consent["Tampilkan Pemberitahuan Penangkapan Audio (Keputusan Terbuka: Mekanisme Izin dan Retensi)"]
    Consent --> Capture["Tangkap Audio Segmen Diskusi (FR-13)"]
    Capture --> StopBtn["Anggota Menekan Tombol Hentikan AI"]
    StopBtn --> CheckLimit{"Backend Go: Cek Kuota Harian Gemini"}

    CheckLimit -- "Limit Tercapai" --> LimitErr["Tampilkan Notifikasi Kuota Habis (Tugas Tetap Bisa Dibuat Manual di Kanban)"]
    CheckLimit -- "Tersedia" --> SendGemini["Backend Go Kirim Audio dengan API Key Tim Coora ke Gemini API"]

    SendGemini --> GenOut["Gemini Hasilkan Ringkasan Diskusi dan Daftar Usulan Tugas"]
    GenOut --> AudioPolicy["Hapus atau Tangani Audio Sementara Sesuai Kebijakan Privasi (Perlu Diputuskan)"]
    GenOut --> ReviewScreen["Tampilkan Layar Peninjauan Usulan Tugas (FR-15)"]

    ReviewScreen --> EditCheck{"Perlu Revisi Usulan?"}
    EditCheck -- "Ya" --> EditFields["Anggota Edit Judul, Penanggung Jawab, dan Deadline"]
    EditCheck -- "Tidak" --> ApproveCheck{"Disetujui untuk Masuk Board? (Aturan Peran Terbuka)"}
    EditFields --> ApproveCheck

    ApproveCheck -- "Setujui" --> InsertKanban["Tambahkan ke Kolom Not Started pada Kanban Board"]
    ApproveCheck -- "Tolak" --> DiscardTask["Abaikan Usulan Tugas"]
    InsertKanban --> SyncBoard["Simpan ke Supabase PostgreSQL dan Sinkron ke Kalender serta Progres"]
```

---

## 3. Alur Detail: Integrasi Google Workspace & Uji Kelayakan Editor

```mermaid
flowchart TD
    GStart(["Anggota Pilih Fitur Dokumen di Workspace (FR-17)"]) --> HasOAuth{"Akun Google Sudah Terhubung?"}
    HasOAuth -- "Belum" --> OAuth["OAuth Login Akun Google Pengguna (Terpisah dari Gemini API Key)"]
    OAuth --> PickFile["Pilih File Docs, Sheets, atau Slides dan Beri Izin Drive Scopes"]
    HasOAuth -- "Sudah" --> PickFile

    PickFile --> EmbedTest{"Apakah Editor Lengkap Berhasil Disematkan di Dalam Coora? (Perlu Uji)"}
    EmbedTest -- "Berhasil per Jenis File" --> InAppEdit["Tampil dan Edit Langsung di Dalam Coora Tanpa Tab Baru"]
    InAppEdit --> CollabSync["Perubahan Tersimpan Langsung pada File Google Sesuai Izin Akses"]

    EmbedTest -- "Terbatas Iframe, Login Browser, atau Izin" --> Fallback["Opsi Cadangan: Buka File di Tab Google (Belum Disetujui sebagai Arah Utama)"]
```

---

## 4. Alur Arsitektur Sistem & Pemisahan Tanggung Jawab

```mermaid
flowchart LR
    Client["Web Client: React, TypeScript, Vite (Rencana Hosting: Vercel)"]
    GoAPI["Backend Server: Go (Auth, Workspace, Kanban, WebRTC/Realtime, AI Proxy, Rate Limit)"]
    DB[("Supabase PostgreSQL (Diakses via Backend Go, Bukan Data API Langsung)")]
    Gemini["Gemini API (API Key Dikelola Tim Coora di Backend)"]
    GWS["Google Workspace APIs (OAuth Akun Pengguna: Drive, Docs, Sheets, Slides)"]

    Client <-- "REST / WebSocket / WebRTC (Perlu Uji)" --> GoAPI
    Client <-- "OAuth dan Uji Embed Editor (Perlu Uji)" --> GWS
    GoAPI <--> DB
    GoAPI <-- "Audio / Ringkasan dengan Batas Harian" --> Gemini
    GoAPI <-- "Token / Akses File Berizin" --> GWS
```

---

## Ringkasan Titik Kritis pada Flowchart

| Bagian | Status saat ini | Catatan dari dokumentasi proyek |
| --- | --- | --- |
| **Autentikasi, Workspace, Kanban (`FR-01`–`FR-08`)** | Rencana fondasi web | Cakupan MVP final dan dukungan >1 penanggung jawab per tugas belum disepakati tim. |
| **Real-Time Sync & Voice Room (`FR-09`, `FR-12`)** | Perlu uji teknis | Pilihan WebRTC/SFU, transport real-time, penanganan konflik, dan kecocokan hosting Vercel belum divalidasi. |
| **Editor Google Workspace (`FR-17`)** | Perlu uji per jenis file | Kemampuan menyematkan editor penuh Docs, Sheets, dan Slides tanpa tab baru belum terbukti. |
| **Audio & AI Gemini (`FR-13`–`FR-15`)** | Perlu keputusan privasi & biaya | Besaran kuota harian (per user/workspace), penyimpanan/penghapusan audio, mekanisme persetujuan peserta, dan aturan peran penyetuju usulan belum ditetapkan. |
