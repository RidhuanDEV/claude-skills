from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import shadow_init as init  # noqa: E402


class ShadowInitTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "app"
        self.root.mkdir()

    def write(self, relative: str, body: str | bytes):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        return path

    def run_init(self, *extra: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = init.main([str(self.root), *extra])
        return code, out.getvalue()

    def test_creates_both_files_with_an_optional_block_for_the_detected_stack(self):
        self.write("package.json", json.dumps({"dependencies": {"react": "19", "@inertiajs/react": "2"}, "devDependencies": {"vitest": "3"}}))
        self.write("composer.json", json.dumps({"require": {"laravel/framework": "^12"}}))
        self.write("node_modules/express/package.json", json.dumps({"dependencies": {"express": "5"}}))
        self.assertEqual(self.run_init()[0], 0)
        for name in init.TARGETS:
            text = (self.root / name).read_text(encoding="utf-8")
            self.assertIn("applies only if your coding agent has the `shadow-monarch` skill", text)
            for expected in ("React", "Inertia", "Laravel", "Vitest", "`shadow-frontend`", "`lang-PHP-LARAVEL.md`", "`lang-TYPESCRIPT-NODE.md`"):
                self.assertIn(expected, text)
            self.assertNotIn("Express", text)
            self.assertNotIn(str(self.root), text)
            self.assertNotIn(str(Path.home()), text)

    def test_existing_text_is_preserved_byte_for_byte_and_rerun_adds_nothing(self):
        for original in (b"# Team rules\r\n\r\nUse tabs.\r\n", b"# Rules\nno final newline", b"\xef\xbb\xbf# BOM\n", b""):
            with self.subTest(original=original):
                path = self.write("AGENTS.md", original)
                self.run_init("--only", "AGENTS.md")
                first = path.read_bytes()
                self.assertTrue(first.startswith(original))
                self.assertIn(init.BEGIN.encode(), first)
                if b"\r\n" in original:
                    self.assertNotIn(b"\n", first.replace(b"\r\n", b""))
                code, output = self.run_init("--only", "AGENTS.md")
                self.assertEqual(path.read_bytes(), first)
                self.assertIn("block already present", output)

    def test_update_replaces_only_the_block_and_saves_a_copy(self):
        path = self.write("AGENTS.md", f"# Mine\n\n{init.BEGIN}\nold\n{init.END}\n\n## After\nkeep me\n")
        self.write("go.mod", "module x\n")
        self.run_init("--only", "AGENTS.md", "--update")
        text = path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Mine\n\n"))
        self.assertTrue(text.endswith("\n## After\nkeep me\n"))
        self.assertNotIn("\nold\n", text)
        self.assertIn("lang-GO.md", text)
        backups = list(self.root.glob("AGENTS.md.shadow-init-*.bak"))
        self.assertEqual(len(backups), 1)
        self.assertIn("\nold\n", backups[0].read_text(encoding="utf-8"))

    def test_damaged_markers_imports_binary_and_dry_run_change_nothing(self):
        cases = {
            "AGENTS.md": f"{init.BEGIN}\nno end\n".encode(),
            "CLAUDE.md": b"@AGENTS.md\n",
        }
        for name, body in cases.items():
            self.write(name, body)
        self.run_init("--update")
        for name, body in cases.items():
            self.assertEqual((self.root / name).read_bytes(), body)
        self.write("AGENTS.md", b"\xff\xfe\x00bad")
        self.run_init("--only", "AGENTS.md")
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), b"\xff\xfe\x00bad")
        (self.root / "AGENTS.md").write_bytes(b"x\n")
        code, output = self.run_init("--dry-run")
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), b"x\n")
        self.assertIn("would append: AGENTS.md", output)

    def test_refuses_home_drive_root_and_missing_folder(self):
        for target in (Path.home(), Path(Path.home().anchor), self.root / "missing"):
            with self.subTest(target=target):
                self.assertTrue(init.refuse_reason(target))
        self.assertEqual(init.refuse_reason(self.root), "")

    @unittest.skipUnless(hasattr(os, "symlink"), "no symlinks")
    def test_never_writes_through_a_link(self):
        outside = self.root.parent / "outside.md"
        outside.write_text("safe\n", encoding="utf-8")
        try:
            os.symlink(outside, self.root / "AGENTS.md")
        except OSError:
            self.skipTest("symlinks need a privilege on this Windows host")
        self.run_init("--only", "AGENTS.md")
        self.assertEqual(outside.read_text(encoding="utf-8"), "safe\n")


if __name__ == "__main__":
    unittest.main()
