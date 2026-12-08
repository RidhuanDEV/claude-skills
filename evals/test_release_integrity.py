"""A published version must describe itself correctly and credit what it borrows."""

from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
SKILLS = sorted(path.parent.name for path in ROOT.glob("*/SKILL.md"))


class ReleaseIntegrityTests(unittest.TestCase):
    def test_version_is_the_same_everywhere(self):
        self.assertRegex(VERSION, r"^\d+\.\d+\.\d+$")
        self.assertIn(f"shadow-monarch v{VERSION}", (ROOT / "shadow-monarch" / "GLOBAL.md").read_text(encoding="utf-8"))
        self.assertIn(f"## {VERSION}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
        self.assertIn(f"version `{VERSION}`", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_readme_states_the_real_skill_count(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for count in re.findall(r"`(\d+)` skills|currently (\d+)\)|With (\d+) skills", readme):
            self.assertEqual(int(next(item for item in count if item)), len(SKILLS))

    def test_every_borrowed_repository_is_credited_and_ships_a_licence(self):
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        for lock in ROOT.glob("*/UPSTREAM_PROVENANCE.json"):
            for name, pack in json.loads(lock.read_text(encoding="utf-8"))["vendored_packs"].items():
                url = str(pack.get("upstream_url", ""))
                if not url.startswith("http"):
                    continue
                with self.subTest(skill=lock.parent.name, pack=name):
                    self.assertIn(url.removesuffix(".git").removeprefix("https://github.com/"), notices)
                    folder = lock.parent / "references" / "external-upstreams" / name
                    self.assertTrue(any(folder.glob("LICENSE*")), "borrowed pack has no licence file")


if __name__ == "__main__":
    unittest.main()
