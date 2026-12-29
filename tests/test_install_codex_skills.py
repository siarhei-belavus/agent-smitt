#!/usr/bin/env python3
from __future__ import annotations

import errno
import io
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "bin" / "install-codex-skills"
WINDOWS = os.name == "nt"
# Windows starts no program by its `#!` line. There Git Bash does it for the user.
INTERPRETER = [sys.executable] if WINDOWS else []


class InstallCodexSkillsTest(unittest.TestCase):
    def install(self, target: Path, **environment: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [*INTERPRETER, str(INSTALLER), "--target", str(target)],
            cwd=ROOT,
            env={**os.environ, **environment},
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def run_from_copy(self, skill_text: str) -> subprocess.CompletedProcess[str]:
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        repository = Path(temporary_directory.name) / "agent-smitt"
        shutil.copytree(ROOT, repository, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        skill_file = repository / "skills" / "engineering" / "deliver-ticket" / "SKILL.md"
        skill_file.write_text(skill_text, encoding="utf-8")
        return subprocess.run(
            [*INTERPRETER, str(repository / "bin" / "install-codex-skills"), "--target", str(repository / "target")],
            cwd=repository,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def test_installs_discoverable_links_with_complete_skill_contents(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory) / ".agents" / "skills"
            result = self.install(target)

            self.assertEqual(result.returncode, 0, result.stderr)
            for name in ("deliver-ticket", "deliver-spec"):
                self.assertTrue((target / name).is_symlink())
                self.assertTrue((target / name / "SKILL.md").is_file())
                self.assertTrue((target / name / "RECOVERY.md").is_file())
            self.assertTrue((target / "federated-workflow").is_symlink())
            self.assertTrue(
                (
                    target
                    / "federated-workflow"
                    / "WORK-TRACKER-CONTEXT-ASSEMBLY.md"
                ).is_file()
            )
            self.assertTrue((target / "implement" / "SKILL.md").is_file())
            self.assertTrue((target / "writing-for-agents" / "SKILL.md").is_file())
            self.assertTrue((target / "closeout" / "SKILL.md").is_file())
            skill_count = len(list((ROOT / "skills").rglob("SKILL.md")))
            self.assertIn(
                f"Installed {skill_count} Codex skill links and 1 shared resource link",
                result.stdout,
            )

    def test_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory) / "skills"

            first = self.install(target)
            second = self.install(target)

            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)

    def test_refuses_to_replace_an_existing_path(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory) / "skills"
            target.mkdir()
            conflict = target / "deliver-ticket"
            conflict.write_text("keep me", encoding="utf-8")

            result = self.install(target)

            self.assertEqual(result.returncode, 1)
            self.assertIn("Refusing to replace existing paths", result.stderr)
            self.assertEqual(conflict.read_text(encoding="utf-8"), "keep me")

    def test_a_path_outside_the_system_encoding_does_not_stop_the_output(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory) / "\u0410\u043d\u043d\u0430"
            legacy = {"PYTHONIOENCODING": "cp1252"}

            installed = self.install(target, **legacy)
            (target / "deliver-ticket").unlink()
            (target / "deliver-ticket").write_text("keep me", encoding="utf-8")
            refused = self.install(target, **legacy)

            self.assertEqual(installed.returncode, 0, installed.stderr)
            self.assertIn(target.name, installed.stdout)
            self.assertEqual(refused.returncode, 1)
            self.assertIn(target.name, refused.stderr)

    def test_uses_junctions_where_windows_refuses_symbolic_links(self) -> None:
        """Windows makes the real junction. Elsewhere a stand-in for `mklink` shows only that the installer asks for one."""
        refusal = OSError(errno.EINVAL, "A required privilege is not held by the client")
        refusal.winerror = 1314
        make_symlink = os.symlink

        def mklink(command: str, **_: object) -> subprocess.CompletedProcess[bytes]:
            link, source = re.search(r'mklink /J "([^"]+)" "([^"]+)"', command).groups()
            make_symlink(source, link, target_is_directory=True)
            return subprocess.CompletedProcess(command, 0)

        installer = runpy.run_path(str(INSTALLER))
        with tempfile.TemporaryDirectory() as temporary_directory, redirect_stdout(io.StringIO()), \
                mock.patch.object(Path, "symlink_to", side_effect=refusal):
            target = Path(temporary_directory) / "a & b" / "skills"
            elsewhere = Path(temporary_directory) / "elsewhere"
            elsewhere.mkdir()
            with mock.patch("subprocess.run", side_effect=None if WINDOWS else mklink,
                            wraps=subprocess.run if WINDOWS else None):
                self.assertEqual(installer["install"](target), 0)
                self.assertTrue((target / "deliver-ticket" / "SKILL.md").is_file())
                if WINDOWS:
                    self.assertFalse((target / "deliver-ticket").is_symlink())
                self.assertEqual(installer["install"](target), 0)

                (target / "deliver-ticket").unlink()
                installer["link_directory"](target / "deliver-ticket", elsewhere)
                with self.assertRaisesRegex(installer["InstallError"], "Refusing to replace"):
                    installer["install"](target)
                self.assertEqual((target / "deliver-ticket").resolve(), elsewhere.resolve())

    def test_reports_a_link_that_fails_for_another_reason(self) -> None:
        installer = runpy.run_path(str(INSTALLER))
        with tempfile.TemporaryDirectory() as temporary_directory, \
                mock.patch.object(Path, "symlink_to", side_effect=OSError(errno.ENOSPC, "No space left")):
            with self.assertRaisesRegex(OSError, "No space left"):
                installer["install"](Path(temporary_directory) / "skills")

    def test_executed_files_keep_unix_line_endings_in_a_windows_checkout(self) -> None:
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
        scripts = [
            name for name in tracked.stdout.decode("utf-8").split("\0")
            if name and (ROOT / name).is_file() and (ROOT / name).read_bytes().startswith(b"#!")
        ]
        self.assertIn("bin/install-codex-skills", scripts)
        attributes = subprocess.run(
            ["git", "check-attr", "eol", "--", *scripts], cwd=ROOT, capture_output=True, encoding="utf-8", check=True)
        self.assertEqual(attributes.stdout.splitlines(), [f"{name}: eol: lf" for name in scripts])
        self.assertEqual([name for name in scripts if b"\r\n" in (ROOT / name).read_bytes()], [])

    def test_rejects_name_outside_front_matter(self) -> None:
        result = self.run_from_copy("# Broken skill\n\nname: deliver-ticket\n")

        self.assertEqual(result.returncode, 1)
        self.assertIn("front matter", result.stderr)

    def test_rejects_multiple_names_in_front_matter(self) -> None:
        result = self.run_from_copy(
            "---\nname: deliver-ticket\nname: another-name\n---\n# Broken skill\n"
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn("exactly one name", result.stderr)

    def test_rejects_mismatched_name_quotes(self) -> None:
        for invalid_name in ("'deliver-ticket\"", "\"deliver-ticket'"):
            with self.subTest(invalid_name=invalid_name):
                result = self.run_from_copy(
                    f"---\nname: {invalid_name}\n---\n# Broken skill\n"
                )

                self.assertEqual(result.returncode, 1)
                self.assertIn("Invalid name", result.stderr)


if __name__ == "__main__":
    unittest.main()
