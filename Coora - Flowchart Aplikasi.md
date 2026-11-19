# Coora — Flowchart Aplikasi

19 November 2026 · Rancangan, bukan bukti implementasi · [[PRD]] · [[TRD]].

~~~mermaid
flowchart TD
  A["Masuk web Flutter/Dart"] --> B["Buat atau join workspace"]
  B --> C["Undang anggota dan cek hak akses"]
  C --> D["Tugas: pemilik, deadline, status"]
  C --> E["Chat dan voice"]
  C --> F["File Google berizin: Docs, Sheets, Slides"]
  C --> G["Jadwal bersama dan pengingat"]
  D --> H["Kanban dan progres persisten"]
  E --> I{"AI diminta dan peserta setuju?"}
  I -->|"tidak"| E
  I -->|"ya; target Final Day"| J["Cek kuota; proses audio sementara dengan Gemini"]
  J --> K["Hapus buffer Coora setelah pemrosesan"]
  K --> L["Review dan edit usulan"]
  L -->|"disetujui"| H
  L -->|"ditolak"| E
~~~

Detail error, consent, timeout dan pembersihan ada di TRD. Jalur diagram disederhanakan.
