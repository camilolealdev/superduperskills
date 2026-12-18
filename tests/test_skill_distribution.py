import json
import os
import tempfile
import unittest
from pathlib import Path

from scripts import superduper_cli as cli


class SkillDistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.skills = self.root / "skills"
        skill_dir = self.skills / "demo-skill"
        skill_dir.mkdir(parents=True)
        (skill_dir / "SKILL.md").write_text(
            "---\nname: demo-skill\ndescription: A deterministic demo skill\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        (self.root / "skills-catalog.json").write_text(
            json.dumps({"demo-skill": ["TESTING_QA", "A deterministic demo skill"]}),
            encoding="utf-8",
        )
        (self.root / "skills-catalog.metadata.json").write_text(
            json.dumps({"skills": {"demo-skill": {"agents": {"declared": ["codex"]}, "providers": {"declared": ["local"]}}}}),
            encoding="utf-8",
        )
        self.workspace = self.root / "workspace"
        self.workspace.mkdir()
        self.agents = self.workspace / ".agents"
        self.old = {name: getattr(cli, name) for name in ("REPO_ROOT", "SKILLS_DIR", "WORKSPACE_DIR", "AGENTS_DIR", "SKILLS_LOCK")}
        cli.REPO_ROOT = str(self.root)
        cli.SKILLS_DIR = str(self.skills)
        cli.WORKSPACE_DIR = str(self.workspace)
        cli.AGENTS_DIR = str(self.agents)
        cli.SKILLS_LOCK = str(self.agents / "SKILLS-LOCK.json")
        cli.AGENT_TARGET_ROOTS = {"codex": str(self.workspace / ".agents" / "skills")}

    def tearDown(self):
        for name, value in self.old.items():
            setattr(cli, name, value)
        cli.AGENT_TARGET_ROOTS = {
            "cursor": os.path.join(cli.WORKSPACE_DIR, ".cursor", "skills"),
            "claude": os.path.join(cli.WORKSPACE_DIR, ".claude", "skills"),
            "codex": os.path.join(cli.WORKSPACE_DIR, ".agents", "skills"),
            "gemini": os.path.join(cli.WORKSPACE_DIR, ".gemini", "skills"),
            "opencode": os.path.join(cli.WORKSPACE_DIR, ".config", "opencode", "skills"),
        }
        self.temp.cleanup()

    def test_find_use_add_and_check(self):
        found = cli.SkillDistribution.find("deterministic", agent="codex")
        self.assertEqual([item["name"] for item in found], ["demo-skill"])
        used = cli.SkillDistribution.use("demo-skill")
        self.assertEqual(used["status"], "READY")
        added = cli.SkillDistribution.add("demo-skill", ["codex"])
        self.assertEqual(added["status"], "ADDED")
        self.assertTrue((self.workspace / ".agents" / "skills" / "demo-skill" / "SKILL.md").is_file())
        checked = cli.SkillDistribution.check()
        self.assertEqual(checked["status"], "PASSED")

    def test_existing_modified_install_is_not_silently_relocked(self):
        cli.SkillDistribution.add("demo-skill", ["codex"])
        installed = self.agents / "skills" / "demo-skill" / "SKILL.md"
        installed.write_text("local edits", encoding="utf-8")
        result = cli.SkillDistribution.add("demo-skill", ["codex"])
        self.assertEqual(result["status"], "CONFLICT")
        self.assertEqual(installed.read_text(), "local edits")
        self.assertEqual(cli.SkillDistribution.check()["status"], "DRIFT")
        self.assertEqual(cli.SkillDistribution.add("demo-skill", ["codex"], force=True)["status"], "ADDED")
        self.assertEqual(cli.SkillDistribution.check()["status"], "PASSED")

    def test_add_preserves_previously_tracked_targets_and_rejects_traversal(self):
        cli.AGENT_TARGET_ROOTS["cursor"] = str(self.workspace / ".cursor" / "skills")
        cli.SkillDistribution.add("demo-skill", ["codex"])
        cli.SkillDistribution.add("demo-skill", ["cursor"])
        entry = cli.SkillDistribution._load_lock()["skills"]["demo-skill"]
        self.assertEqual(set(entry["agents"]), {"codex", "cursor"})
        self.assertEqual(len(entry["paths"]), 2)
        self.assertEqual(cli.SkillDistribution.use("../skills/demo-skill")["status"], "UNAVAILABLE")


if __name__ == "__main__":
    unittest.main()
