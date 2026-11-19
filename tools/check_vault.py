#!/usr/bin/env python3
"""Validasi tautan aktif, checksum sumber, dan penanda konflik."""
import hashlib
from pathlib import Path
import re
import sys

def main():
    root = Path(__file__).resolve().parents[1]
    files = [p for p in root.rglob("*.md")
             if not any(part in {"Arsip", ".git", "coora-workspace"} for part in p.relative_to(root).parts)]
    names = {}
    for path in files:
        names.setdefault(path.stem, []).append(path)
    errors = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        if re.search(r"(?m)^(<<<<<<< |=======$|>>>>>>> )", text):
            errors.append(str(path.relative_to(root)) + ": penanda konflik")
        # Contoh kode tidak dianggap tautan aktif.
        clean = re.sub(r"(?ms)^~~~.*?^~~~\s*$", "", text)
        clean = re.sub(r"(?ms)^" + chr(96)*3 + r".*?^" + chr(96)*3 + r"\s*$", "", clean)
        for target in re.findall(r"\[\[([^\]]+)\]\]", clean):
            target = target.split("|")[0].split("#")[0]
            if not target:
                continue
            direct = root / target
            if direct.exists() or direct.with_suffix(".md").exists() or target in names:
                continue
            errors.append(str(path.relative_to(root)) + ": tautan hilang " + target)
    manifest = root / "references" / "SHA256SUMS"
    if not manifest.exists():
        errors.append("Manifest PDF hilang")
    else:
        for line in manifest.read_text().splitlines():
            digest, name = line.split("  ", 1)
            path = root / "references" / name
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                errors.append("Checksum tidak cocok: " + name)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("OK: tautan aktif, PDF sumber, dan penanda konflik.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
