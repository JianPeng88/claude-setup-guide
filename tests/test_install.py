import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("skill_install", REPO / "install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallerTests(unittest.TestCase):
    def setUp(self):
        temp_base = Path("G:/CodexTemp/claude-skill-tests") if os.name == "nt" and Path("G:/").is_dir() else None
        if temp_base:
            temp_base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=temp_base)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        (self.source / "SKILL.md").write_text("---\nname: claude-setup-guide\ndescription: test\n---\n", encoding="utf-8")
        (self.source / "version.txt").write_text("new", encoding="utf-8")
        self.target = self.root / "home" / "skills"

    def test_fresh_install_only_copies_skill(self):
        result = installer.install(self.source, self.target)
        self.assertEqual(result["status"], "installed")
        self.assertEqual((self.target / installer.NAME / "version.txt").read_text(), "new")
        self.assertTrue((self.source / "version.txt").exists())
        self.assertEqual([p.name for p in self.target.iterdir()], [installer.NAME])

    def test_repeat_without_update_preserves_existing(self):
        installer.install(self.source, self.target)
        old = self.target / installer.NAME / "version.txt"
        old.write_text("custom")
        with self.assertRaises(FileExistsError):
            installer.install(self.source, self.target)
        self.assertEqual(old.read_text(), "custom")

    def test_update_preserves_entire_old_skill_and_other_skills(self):
        installer.install(self.source, self.target)
        old = self.target / installer.NAME
        (old / "personal-note.txt").write_text("keep")
        other = self.target / "another-skill"
        other.mkdir()
        (other / "keep.txt").write_text("untouched")
        result = installer.install(self.source, self.target, update=True)
        backup = Path(result["backup"])
        self.assertEqual(result["status"], "updated")
        self.assertEqual((backup / "personal-note.txt").read_text(), "keep")
        self.assertFalse((old / "personal-note.txt").exists())
        self.assertEqual((other / "keep.txt").read_text(), "untouched")

    def test_failed_update_restores_previous_version(self):
        installer.install(self.source, self.target)
        old = self.target / installer.NAME / "version.txt"
        old.write_text("old")
        real_replace = installer.os.replace

        def fail_staged(src, dst):
            if Path(src).parent.name.startswith(f".{installer.NAME}-install-"):
                raise OSError("simulated install failure")
            return real_replace(src, dst)

        with patch.object(installer.os, "replace", side_effect=fail_staged):
            with self.assertRaises(OSError):
                installer.install(self.source, self.target, update=True)
        self.assertEqual(old.read_text(), "old")
        self.assertEqual([p.name for p in self.target.iterdir()], [installer.NAME])

    def make_dir_link(self, target, link):
        if os.name == "nt":
            # Isolated fixture paths only; no shell deletion/moving is used.
            result = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
            if result.returncode:
                self.skipTest("junction creation unavailable")
        else:
            link.symlink_to(target, target_is_directory=True)
        self.addCleanup(lambda: os.rmdir(link) if os.name == "nt" and link.exists() else link.unlink(missing_ok=True))

    def test_source_link_rejected(self):
        external = self.root / "external"
        external.mkdir()
        self.make_dir_link(external, self.source / "linked")
        with self.assertRaises(ValueError):
            installer.install(self.source, self.target)
        self.assertFalse(self.target.exists())

    def test_target_parent_link_rejected(self):
        external = self.root / "external"
        external.mkdir()
        linked = self.root / "linked-parent"
        self.make_dir_link(external, linked)
        with self.assertRaises(ValueError):
            installer.install(self.source, linked / "skills")
        self.assertEqual(list(external.iterdir()), [])

    def test_overlap_rejected(self):
        with self.assertRaises(ValueError):
            installer.install(self.source, self.source / "nested")

    def test_default_agent_roots(self):
        home = self.root / "home"
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(installer.default_root("codex", home), home / ".agents" / "skills")
            legacy = home / ".codex" / "skills"
            legacy.mkdir(parents=True)
            self.assertEqual(installer.default_root("codex", home), legacy)
            self.assertEqual(installer.default_root("claude-code", home), home / ".claude" / "skills")


if __name__ == "__main__":
    unittest.main()
