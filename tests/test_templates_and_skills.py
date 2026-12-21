"""Checks that the shipped example settings and the skills stay valid."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())


class ExampleSettingsTests(unittest.TestCase):
    def test_example_settings_deny_reading_env_and_keys(self) -> None:
        data = json.loads((ROOT / "agent-setup" / "claude-settings.example.json").read_text(encoding="utf-8"))
        deny = data["permissions"]["deny"]
        for rule in ("Read(./.env)", "Read(./.env.*)"):
            self.assertIn(rule, deny)
        self.assertFalse(any(r.startswith("Read") for r in data["permissions"].get("allow", [])))

    def test_adapters_doc_points_to_the_example_and_states_the_bash_limit(self) -> None:
        doc = (ROOT / "agent-setup" / "HARNESS-ADAPTERS.md").read_text(encoding="utf-8")
        self.assertIn("claude-settings.example.json", doc)
        self.assertIn("sandbox", doc.lower())


class SkillFileTests(unittest.TestCase):
    def test_every_skill_has_matching_name_and_description(self) -> None:
        self.assertGreaterEqual(len(SKILLS), 8)
        for d in SKILLS:
            text = (d / "SKILL.md").read_text(encoding="utf-8")
            m = re.match(r"---\n(.*?)\n---\n", text, re.S)
            self.assertIsNotNone(m, f"{d.name}: missing frontmatter")
            fields = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
            self.assertEqual(fields.get("name"), d.name, f"{d.name}: name differs from folder")
            self.assertTrue(fields.get("description", "").strip(), f"{d.name}: empty description")

    def test_secure_checklist_phases_all_have_a_done_when_check(self) -> None:
        text = (ROOT / "skills" / "secure-web-checklist" / "SKILL.md").read_text(encoding="utf-8")
        phases = re.split(r"^## Phase ", text, flags=re.M)[1:]
        self.assertGreaterEqual(len(phases), 9)
        for ph in phases:
            self.assertIn("**Done when:**", ph, f"phase without a Done when check: {ph.splitlines()[0]}")


if __name__ == "__main__":
    unittest.main()
