#!/usr/bin/env python3
"""Buat catatan unik; tidak commit/push atau mengedit dokumen bersama."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import subprocess
import uuid

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--area", required=True, choices=("frontend", "backend", "qa", "pm"))
    parser.add_argument("--title", required=True)
    parser.add_argument("--code-ref", default="Belum ada; isi SHA/PR bila relevan")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    if not args.title.strip() or "\n" in args.title or "\r" in args.title:
        parser.error("Judul harus berupa satu baris yang tidak kosong.")
    if "\n" in args.code_ref or "\r" in args.code_ref:
        parser.error("Referensi kode harus satu baris.")
    result = subprocess.run(["git", "-C", str(root), "branch", "--show-current"],
                            text=True, capture_output=True)
    branch = result.stdout.strip()
    if result.returncode or not branch.startswith("memory/" + args.area + "/"):
        parser.error("Gunakan worktree/branch sendiri: memory/<area>/<id-unik>.")
    now = datetime.now(timezone.utc)
    slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")[:60] or "catatan"
    folder = root / "Memori" / args.area
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (now.strftime("%Y%m%dT%H%M%S%fZ") + "-" + uuid.uuid4().hex + "-" + slug + ".md")
    content = (
        "# " + args.title + "\n\n"
        + "- Waktu UTC: " + now.isoformat() + "\n"
        + "- Area: " + args.area + "\n"
        + "- Status: draft; jangan dianggap keputusan tim sebelum ditetapkan\n"
        + "- Branch: " + branch + "\n"
        + "- Referensi kode: " + args.code_ref + "\n"
        + "- Terkait: [[PRD]] · [[TRD]] · [[Coora - Memori Proyek]]\n\n"
        + "## Konteks dan perubahan\n\nIsi fakta, keputusan/usulan dan sumber.\n\n"
        + "## Verifikasi\n\nBelum dijalankan; isi perintah/hasil aktual.\n\n"
        + "## Keterbatasan dan handoff\n\nIsi tindak lanjut dan ketergantungan.\n"
    )
    with path.open("x", encoding="utf-8") as stream:
        stream.write(content)
    print(path.relative_to(root))

if __name__ == "__main__":
    main()
