#!/usr/bin/env python3
"""Ambil pembaruan vault main tanpa commit, push, stash, reset, atau rebase."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import threading


class SyncError(Exception):
    """Pesan publik tidak memuat URL, credential, atau stderr Git."""


class AlreadyRunning(SyncError):
    pass


@dataclass(frozen=True)
class Result:
    state: str
    message: str

    @property
    def exit_code(self) -> int:
        return {"current": 0, "updated": 0, "paused": 2, "error": 1}[self.state]


class InstanceLock:
    """Lock OS dilepas saat proses berakhir, termasuk bila proses crash."""

    def __init__(self, path: Path):
        self.path = path
        self.stream = None

    def __enter__(self):
        stream = self.path.open("a+b")
        self.stream = stream
        stream.seek(0, os.SEEK_END)
        if stream.tell() == 0:
            stream.write(b"\0")
            stream.flush()
        stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            stream.close()
            self.stream = None
            raise AlreadyRunning("Auto-sync lain masih berjalan untuk checkout ini.") from None
        return self

    def __exit__(self, *args):
        if self.stream is not None:
            try:
                self.stream.seek(0)
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(self.stream.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self.stream.fileno(), fcntl.LOCK_UN)
            finally:
                self.stream.close()
                self.stream = None


class VaultSync:
    REMOTE_REF = "refs/remotes/origin/main"
    BUSY_MARKERS = (
        "index.lock", "HEAD.lock", "MERGE_HEAD", "CHERRY_PICK_HEAD",
        "REVERT_HEAD", "rebase-apply", "rebase-merge", "BISECT_LOG",
    )

    def __init__(self, repo: Path, timeout: int = 20):
        self.repo = repo.expanduser().resolve()
        self.timeout = timeout
        self.git_binary = shutil.which("git")
        if self.git_binary is None:
            raise SyncError("Git tidak ditemukan. Pasang Git dan pastikan tersedia di PATH.")
        self.env = os.environ.copy()
        # Target selalu --repo, bukan override Git yang diwariskan terminal/agen.
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
            self.env.pop(key, None)
        self.env.update({
            "GIT_TERMINAL_PROMPT": "0",
            "GCM_INTERACTIVE": "never",
            "GIT_OPTIONAL_LOCKS": "0",
        })
        self.env.setdefault(
            "GIT_SSH_COMMAND", "ssh -o BatchMode=yes -o ConnectTimeout=10"
        )
        try:
            top = Path(self.git("rev-parse", "--show-toplevel").stdout.strip()).resolve()
            self.git_dir = Path(
                self.git("rev-parse", "--absolute-git-dir").stdout.strip()
            ).resolve()
            common = Path(self.git("rev-parse", "--git-common-dir").stdout.strip())
            common = (self.repo / common).resolve() if not common.is_absolute() else common.resolve()
            if top != self.repo:
                raise SyncError("--repo harus menunjuk root checkout coora-knowledge.")
            if self.git_dir != common:
                raise SyncError("Worktree penulis tidak boleh menjadi target auto-sync. Pilih clone utama.")
            if not all((top / name).is_file() for name in ("AGENTS.md", "PRD.md", "TRD.md")):
                raise SyncError("Target bukan vault Coora: AGENTS.md, PRD.md, atau TRD.md tidak ditemukan.")
            self.git("remote", "get-url", "origin")
        except OSError:
            raise SyncError("Folder repo tidak dapat diakses.") from None

    def git(self, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        try:
            result = subprocess.run(
                [self.git_binary, "-C", str(self.repo), *args],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=self.env,
                stdin=subprocess.DEVNULL,
                timeout=self.timeout,
            )
        except subprocess.TimeoutExpired:
            raise SyncError("Operasi Git melewati batas waktu; akan dicoba lagi.") from None
        except OSError:
            raise SyncError("Git tidak dapat dijalankan untuk folder ini.") from None
        if check and result.returncode:
            raise SyncError(f"Git gagal (kode {result.returncode}); periksa koneksi, login, dan status repo.")
        return result

    def snapshot(self) -> str | Result:
        if any((self.git_dir / marker).exists() for marker in self.BUSY_MARKERS):
            return Result("paused", "Ditunda: ada operasi atau lock Git. Tidak menghapus lock.")
        branch = self.git("symbolic-ref", "--quiet", "--short", "HEAD", check=False)
        if branch.returncode or branch.stdout.strip() != "main":
            return Result("paused", "Ditunda: checkout bukan branch main. Branch tidak akan diganti.")
        if self.git("status", "--porcelain=v1", "-z", "--untracked-files=all").stdout:
            return Result("paused", "Ditunda: ada perubahan lokal. Simpan lewat branch/PR; tidak di-stash/reset.")
        return self.git("rev-parse", "--verify", "HEAD").stdout.strip()

    def sync_once(self) -> Result:
        try:
            before = self.snapshot()
            if isinstance(before, Result):
                return before
            # Jangan gunakan FETCH_HEAD: file itu dapat dipakai fetch di worktree lain.
            self.git(
                "fetch", "--no-tags", "--no-recurse-submodules", "--no-write-fetch-head",
                "origin", f"refs/heads/main:{self.REMOTE_REF}",
            )
            after_fetch = self.snapshot()
            if isinstance(after_fetch, Result):
                return after_fetch
            if after_fetch != before:
                return Result("paused", "Ditunda: HEAD berubah selama pengecekan. Akan dicek ulang.")
            target = self.git("rev-parse", "--verify", self.REMOTE_REF + "^{commit}").stdout.strip()
            if target == before:
                return Result("current", "Vault sudah terbaru.")
            ancestry = self.git("merge-base", "--is-ancestor", before, target, check=False)
            if ancestry.returncode == 1:
                return Result(
                    "paused",
                    "Ditunda: main memiliki commit lokal atau riwayat bercabang. Selesaikan melalui PR.",
                )
            if ancestry.returncode:
                return Result("error", "Tidak dapat memeriksa riwayat Git; tidak memperbarui file.")
            # Periksa lagi sedekat mungkin sebelum checkout fast-forward.
            before_merge = self.snapshot()
            if isinstance(before_merge, Result):
                return before_merge
            if before_merge != before:
                return Result("paused", "Ditunda: HEAD berubah sebelum pembaruan. Akan dicek ulang.")
            merged = self.git(
                "merge", "--ff-only", "--no-edit", "--no-autostash",
                "--no-overwrite-ignore", "--", target, check=False,
            )
            if merged.returncode:
                return Result(
                    "paused",
                    "Git menolak pembaruan. Periksa status repo; tidak melakukan reset/stash otomatis.",
                )
            return Result("updated", f"Vault diperbarui ke {target[:12]}. AI perlu membaca catatan baru.")
        except SyncError as error:
            return Result("error", str(error))


def make_logger(git_dir: Path) -> logging.Logger:
    logger = logging.getLogger("coora-auto-sync")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    # Maksimum sekitar 768 KiB: satu log aktif + dua backup 256 KiB.
    file_handler = RotatingFileHandler(
        git_dir / "coora-auto-sync.log", maxBytes=256 * 1024, backupCount=2, encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    if sys.stdout is not None:
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)
    return logger


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--interval", type=int, default=60, help="Jeda normal dalam detik, minimum 30.")
    parser.add_argument("--timeout", type=int, default=20, help="Batas waktu setiap perintah Git, detik.")
    parser.add_argument("--once", action="store_true", help="Satu pengecekan lalu keluar.")
    args = parser.parse_args(argv)
    if args.interval < 30 or not 1 <= args.timeout <= 120:
        parser.error("Interval minimum 30 detik; timeout harus 1–120 detik.")
    stop = threading.Event()
    previous_handlers = {}

    def request_stop(*_):
        stop.set()

    try:
        sync = VaultSync(args.repo, args.timeout)
        # Instance kedua tidak membuka/memutar log sebelum memperoleh lock.
        with InstanceLock(sync.git_dir / "coora-auto-sync.lock"):
            logger = make_logger(sync.git_dir)
            logger.info("Auto-sync Coora dimulai; interval %s detik. Tidak ada commit/push otomatis.", args.interval)
            for sig in (signal.SIGINT, signal.SIGTERM):
                previous_handlers[sig] = signal.signal(sig, request_stop)
            previous_result = None
            failures = 0
            while not stop.is_set():
                result = sync.sync_once()
                if result != previous_result:
                    log = logger.warning if result.state in ("paused", "error") else logger.info
                    log(result.message)
                    previous_result = result
                if args.once:
                    return result.exit_code
                failures = failures + 1 if result.state == "error" else 0
                # Offline/login gagal tidak memicu loop cepat; maksimum jeda 5 menit.
                delay = max(args.interval, min(300, args.interval * 2 ** min(failures, 3)))
                stop.wait(delay)
            logger.info("Auto-sync dihentikan.")
            return 0
    except AlreadyRunning as error:
        print(str(error), file=sys.stderr)
        return 2
    except (SyncError, OSError) as error:
        message = str(error) if isinstance(error, SyncError) else "Tidak dapat membuka repo atau log auto-sync."
        print(message, file=sys.stderr)
        return 1
    finally:
        for sig, handler in previous_handlers.items():
            signal.signal(sig, handler)


if __name__ == "__main__":
    raise SystemExit(main())
