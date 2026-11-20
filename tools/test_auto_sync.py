"""Uji integrasi Git nyata, tanpa jaringan atau credential, untuk auto_sync."""

from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from auto_sync import InstanceLock, SyncError, VaultSync


SCRIPT = Path(__file__).with_name("auto_sync.py")


class AutoSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="coora auto sync ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.isolation = patch.dict(os.environ, {
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
        })
        self.isolation.start()
        self.addCleanup(self.isolation.stop)
        self.remote = self.root / "remote.git"
        self.git(self.root, "init", "--bare", "--initial-branch=main", str(self.remote))
        self.writer = self.root / "writer"
        self.git(self.root, "init", "-b", "main", str(self.writer))
        self.identity(self.writer)
        for name in ("AGENTS.md", "PRD.md", "TRD.md"):
            (self.writer / name).write_text("# " + name + "\n", encoding="utf-8")
        (self.writer / ".gitignore").write_text(".local-settings\n", encoding="utf-8")
        self.commit(self.writer, "seed")
        self.git(self.writer, "remote", "add", "origin", str(self.remote))
        self.git(self.writer, "push", "-u", "origin", "main")
        self.reader = self.root / "reader with spaces"
        self.git(self.root, "clone", str(self.remote), str(self.reader))
        self.identity(self.reader)
        self.sync = VaultSync(self.reader)

    def git(self, cwd, *args, check=True):
        result = subprocess.run(
            ["git", "-C", str(cwd), *args], text=True, encoding="utf-8",
            capture_output=True,
        )
        if check and result.returncode:
            self.fail(repr(args) + "\n" + result.stdout + result.stderr)
        return result

    def identity(self, repo):
        self.git(repo, "config", "user.name", "Coora Verification")
        self.git(repo, "config", "user.email", "verification@example.invalid")
        self.git(repo, "config", "core.autocrlf", "false")

    def commit(self, repo, message):
        self.git(repo, "add", "--all")
        self.git(repo, "commit", "-m", message)

    def head(self, repo):
        return self.git(repo, "rev-parse", "HEAD").stdout.strip()

    def publish(self, name="new-note.md", content="# New note\n"):
        (self.writer / name).write_text(content, encoding="utf-8")
        self.commit(self.writer, "remote update")
        self.git(self.writer, "push", "origin", "main")

    def test_current_does_not_create_a_commit(self):
        before = self.head(self.reader)
        self.assertEqual(self.sync.sync_once().state, "current")
        self.assertEqual(self.head(self.reader), before)
        self.assertEqual(self.git(self.reader, "status", "--porcelain").stdout, "")

    def test_fast_forward_downloads_remote_note_without_push(self):
        self.publish()
        expected = self.head(self.writer)
        self.assertEqual(self.sync.sync_once().state, "updated")
        self.assertEqual(self.head(self.reader), expected)
        self.assertEqual((self.reader / "new-note.md").read_text(), "# New note\n")
        self.assertEqual(self.git(self.remote, "rev-parse", "main").stdout.strip(), expected)

    def test_modified_note_is_preserved_and_fetch_is_skipped(self):
        self.publish()
        before = self.head(self.reader)
        (self.reader / "PRD.md").write_text("Unsaved team edit\n", encoding="utf-8")
        with patch.object(self.sync, "git", wraps=self.sync.git) as commands:
            result = self.sync.sync_once()
        self.assertEqual(result.state, "paused")
        self.assertFalse(any(call.args[0] == "fetch" for call in commands.call_args_list))
        self.assertEqual(self.head(self.reader), before)
        self.assertEqual((self.reader / "PRD.md").read_text(), "Unsaved team edit\n")

    def test_untracked_note_is_preserved(self):
        self.publish()
        (self.reader / "draft.md").write_text("Local draft\n", encoding="utf-8")
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertFalse((self.reader / "new-note.md").exists())
        self.assertEqual((self.reader / "draft.md").read_text(), "Local draft\n")

    def test_other_branch_is_not_changed(self):
        self.git(self.reader, "switch", "-c", "memory/frontend/example")
        before = self.head(self.reader)
        self.publish()
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(self.head(self.reader), before)
        self.assertEqual(
            self.git(self.reader, "branch", "--show-current").stdout.strip(),
            "memory/frontend/example",
        )

    def test_detached_head_is_not_changed(self):
        self.git(self.reader, "checkout", "--detach")
        before = self.head(self.reader)
        self.publish()
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(self.head(self.reader), before)

    def test_linked_writer_worktree_is_rejected(self):
        writer_worktree = self.root / "linked writer"
        self.git(
            self.reader, "worktree", "add", str(writer_worktree),
            "-b", "memory/backend/example", "main",
        )
        with self.assertRaisesRegex(SyncError, "Worktree penulis"):
            VaultSync(writer_worktree)

    def test_local_commit_is_not_pushed_or_rebased(self):
        (self.reader / "local.md").write_text("Local commit\n", encoding="utf-8")
        self.commit(self.reader, "unpublished")
        before = self.head(self.reader)
        remote_before = self.git(self.remote, "rev-parse", "main").stdout.strip()
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(self.head(self.reader), before)
        self.assertEqual(self.git(self.remote, "rev-parse", "main").stdout.strip(), remote_before)

    def test_divergence_preserves_both_histories(self):
        (self.reader / "local.md").write_text("Local\n", encoding="utf-8")
        self.commit(self.reader, "local")
        before = self.head(self.reader)
        self.publish()
        remote_before = self.head(self.writer)
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(self.head(self.reader), before)
        self.assertEqual(self.git(self.remote, "rev-parse", "main").stdout.strip(), remote_before)

    def test_git_lock_is_not_deleted(self):
        lock = self.sync.git_dir / "index.lock"
        lock.write_text("another process", encoding="utf-8")
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(lock.read_text(), "another process")

    def test_in_progress_operation_is_not_touched(self):
        marker = self.sync.git_dir / "rebase-merge"
        marker.mkdir()
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertTrue(marker.is_dir())

    def test_ignored_local_file_is_not_overwritten_by_remote(self):
        local = self.reader / ".local-settings"
        local.write_text("Personal local data\n", encoding="utf-8")
        (self.writer / ".local-settings").write_text("Remote tracked data\n", encoding="utf-8")
        self.git(self.writer, "add", "-f", ".local-settings")
        self.git(self.writer, "commit", "-m", "test ignored collision")
        self.git(self.writer, "push", "origin", "main")
        before = self.head(self.reader)
        self.assertEqual(self.sync.sync_once().state, "paused")
        self.assertEqual(local.read_text(), "Personal local data\n")
        self.assertEqual(self.head(self.reader), before)

    def test_connection_failure_is_reported_without_destructive_fallback(self):
        self.git(self.reader, "remote", "set-url", "origin", str(self.root / "missing remote.git"))
        before = self.head(self.reader)
        result = self.sync.sync_once()
        self.assertEqual(result.state, "error")
        self.assertNotIn("missing remote", result.message)
        self.assertEqual(self.head(self.reader), before)

    def test_branch_changed_during_fetch_is_not_merged(self):
        self.publish()
        original = self.sync.git

        def competing_action(*args, **kwargs):
            result = original(*args, **kwargs)
            if args[0] == "fetch":
                self.git(self.reader, "switch", "-c", "memory/qa/competing")
            return result

        with patch.object(self.sync, "git", side_effect=competing_action):
            result = self.sync.sync_once()
        self.assertEqual(result.state, "paused")
        self.assertFalse((self.reader / "new-note.md").exists())

    def test_dirty_edit_during_fetch_is_not_overwritten(self):
        self.publish("PRD.md", "# Remote PRD\n")
        original = self.sync.git

        def competing_edit(*args, **kwargs):
            result = original(*args, **kwargs)
            if args[0] == "fetch":
                (self.reader / "PRD.md").write_text("New local edit\n", encoding="utf-8")
            return result

        with patch.object(self.sync, "git", side_effect=competing_edit):
            result = self.sync.sync_once()
        self.assertEqual(result.state, "paused")
        self.assertEqual((self.reader / "PRD.md").read_text(), "New local edit\n")

    def test_network_timeout_is_bounded(self):
        original = self.sync.git

        def timeout_fetch(*args, **kwargs):
            if args[0] == "fetch":
                with patch("auto_sync.subprocess.run", side_effect=subprocess.TimeoutExpired("git", 20)):
                    return original(*args, **kwargs)
            return original(*args, **kwargs)

        with patch.object(self.sync, "git", side_effect=timeout_fetch):
            result = self.sync.sync_once()
        self.assertEqual(result.state, "error")
        self.assertIn("batas waktu", result.message)

    def test_second_process_cannot_run_for_same_checkout(self):
        with InstanceLock(self.sync.git_dir / "coora-auto-sync.lock"):
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--repo", str(self.reader), "--once"],
                capture_output=True, text=True, encoding="utf-8", timeout=20,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Auto-sync lain", result.stderr)
        with InstanceLock(self.sync.git_dir / "coora-auto-sync.lock"):
            pass

    def test_cli_once_and_source_instructions_unchanged(self):
        before = (self.reader / "AGENTS.md").read_bytes()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(self.reader), "--once"],
            capture_output=True, text=True, encoding="utf-8", timeout=20,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.sync.git_dir / "coora-auto-sync.log").is_file())
        self.assertEqual((self.reader / "AGENTS.md").read_bytes(), before)
        self.assertEqual(self.git(self.reader, "status", "--porcelain").stdout, "")

    def test_unrelated_repo_is_rejected(self):
        unrelated = self.root / "unrelated"
        self.git(self.root, "init", "-b", "main", str(unrelated))
        with self.assertRaisesRegex(SyncError, "bukan vault Coora"):
            VaultSync(unrelated)


if __name__ == "__main__":
    unittest.main(verbosity=2)
