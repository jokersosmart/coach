"""Subprocess tests for the real structural gate, using disposable copies."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = "skills/coach/SKILL.md"
PLUGIN = ".claude-plugin/plugin.json"
MARKET = ".claude-plugin/marketplace.json"
CASES = "evals/cases.jsonl"


def snapshot(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and not p.is_symlink()}


class CheckTests(unittest.TestCase):
    def check(self, mutation, valid, diagnostic=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp) / "repo"
            root.mkdir()
            for rel in ("skills", ".claude-plugin", "evals", "scripts"):
                shutil.copytree(ROOT / rel, root / rel, ignore=shutil.ignore_patterns("__pycache__"))
            mutation(root)
            before = snapshot(root)
            result = subprocess.run([sys.executable, str(root / "scripts/check.py")],
                                    capture_output=True, text=True, cwd=tmp)
            self.assertEqual(before, snapshot(root))
            self.assertEqual(result.returncode, 0 if valid else 1,
                             result.stdout + result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            if diagnostic:
                self.assertIn(diagnostic, result.stdout)

    @staticmethod
    def edit(root, rel, edit):
        p = root / rel
        p.write_text(edit(p.read_text(encoding="utf-8")), encoding="utf-8")

    @staticmethod
    def json_edit(root, rel, edit):
        p = root / rel
        obj = json.loads(p.read_text(encoding="utf-8"))
        edit(obj)
        p.write_text(json.dumps(obj), encoding="utf-8")

    def test_control(self):
        self.check(lambda _: None, True)

    def test_frontmatter_controls(self):
        for desc in ('description: "A valid description" # note',
                     "description: >\n  A valid folded description.",
                     "description: |-\n  A valid literal description."):
            with self.subTest(desc=desc):
                self.check(lambda r: self.edit(r, SKILL, lambda t: t.replace(t.splitlines()[2], desc)), True)

    def test_frontmatter_rejections(self):
        for edit, diag in [
            (lambda t: t.replace("---", "---bad", 1), "opening frontmatter"),
            (lambda t: t.replace("\n---\n", "\n--\n", 1), "closing frontmatter"),
            (lambda t: t.replace("name: coach", "name: wrong"), "name must match"),
            (lambda t: t.replace("name: coach", "name: coach\nname: coach"), "duplicate frontmatter"),
            (lambda t: t.replace(t.splitlines()[2], 'description: ""'), "description must"),
            (lambda t: t.replace(t.splitlines()[2], "description: # empty"), "description must"),
            (lambda t: t.replace(t.splitlines()[2], "description: >"), "description must"),
            (lambda t: t.split("\n---\n")[0] + "\n---\n", "empty skill body"),
        ]:
            with self.subTest(diag=diag):
                self.check(lambda r: self.edit(r, SKILL, edit), False, diag)

    def test_manifest_rejections(self):
        for edit, diag in [
            (lambda x: x.update(skills=[]), "nonempty array"),
            (lambda x: x["skills"].pop(), "missing skill registration"),
            (lambda x: x["skills"].append(x["skills"][0]), "duplicate skill"),
            (lambda x: x["skills"].append("./skills/../skills/coach"), "invalid or unknown local"),
            (lambda x: x["skills"].append(None), "invalid or unknown local"),
            (lambda x: x.update(skills="skills/coach"), "nonempty array"),
        ]:
            with self.subTest(diag=diag):
                self.check(lambda r: self.json_edit(r, PLUGIN, edit), False, diag)

    def test_marketplace_mismatch(self):
        self.check(lambda r: self.json_edit(r, MARKET, lambda x: x["plugins"][0].update(name="wrong")),
                   False, "matching plugin.json name")

    def test_registry_and_cases_order_controls(self):
        def mutate(root):
            self.json_edit(root, PLUGIN, lambda x: x["skills"].reverse())
            self.edit(root, CASES, lambda t: "\n".join(reversed(t.splitlines())) + "\n")
        self.check(mutate, True)

    def test_unregistered_skill(self):
        def mutate(root):
            directory = root / "skills" / "extra"
            directory.mkdir()
            (directory / "SKILL.md").write_text("---\nname: extra\ndescription: extra skill\n---\nBody\n")
        self.check(mutate, False, "missing skill registration")

    def test_missing_skill_file(self):
        self.check(lambda r: (r / SKILL).unlink(), False, "expected a local file")

    def test_eval_rejections(self):
        base = dict(id="one", input="prompt", expect=["a"], fail=["b"])
        for update in [
            {"id": 1}, {"id": "  "}, {"input": ""}, {"input": None},
            {"expect": "a"}, {"expect": []}, {"expect": [1]}, {"expect": ["  "]},
            {"fail": "b"}, {"fail": []}, {"fail": [False]}, {"fail": [""]},
        ]:
            with self.subTest(update=update):
                self.check(lambda r: (r / CASES).write_text(json.dumps(base | update)), False)
        for text, diag in [
            ("", "no eval cases"), ("\n \n", "no eval cases"),
            ("[]", "must be a JSON object"), ("null", "must be a JSON object"),
            ('{"id": "broken"', "invalid JSON"),
            ('{"id":"old","id":"new","input":"x","expect":["a"],"fail":["b"]}', "duplicate JSON key"),
            (json.dumps(base) + "\n" + json.dumps(base), "duplicate id"),
            ('{"id":"one","input":"x","expect":["a"],"fail":["b"],"extra":NaN}', "non-JSON constant"),
        ]:
            with self.subTest(diag=diag):
                self.check(lambda r: (r / CASES).write_text(text), False, diag)
        self.check(lambda r: (r / CASES).unlink(), False, "cannot read")

    def test_malformed_manifest(self):
        for text in ("[]", '{"skills":', '{"skills":[],"skills":[]}'):
            with self.subTest(text=text):
                self.check(lambda r: (r / PLUGIN).write_text(text), False)
        self.check(lambda r: (r / PLUGIN).unlink(), False, "cannot read")


if __name__ == "__main__":
    unittest.main()
