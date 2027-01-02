"""Offline profile contract and scheduled generation regression tests."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ProfileTests(unittest.TestCase):
    def test_navigation_and_archive(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        intro, rest = source.split("## Featured work")
        self.assertEqual(re.findall(r"\[([^]]+)\]\(", intro.split("**The site")[0]),
                         ["Portfolio", "Resume", "LinkedIn", "Contact"])
        featured, rest = rest.split("## On the job")
        self.assertEqual(re.findall(r"^\*\*\[([^]]+)\]", featured, re.M),
                         ["Kitefold", "SOC Detection Lab", "IT Automation Toolkit",
                          "Network Infrastructure Lab", "F1 Race Intelligence"])
        self.assertIn("[Kitefold](https://kitefold.pages.dev/)", featured)
        self.assertIn("(work/kitefold.md)", featured)
        self.assertEqual(source.count("<details>"), 1)
        self.assertEqual(source.count("</details>"), 1)
        archive = intro.split("<details>")[1].split("</details>")[0]
        results = rest
        self.assertIn("## Why did the same report say 70.2% and 77.2%?", results)
        for term in ("NXDOMAIN", "Stale address", "Negative cache"):
            self.assertIn(term, archive.split("```mermaid")[0])
        self.assertNotRegex(source, r"<!--\s*(weekly|activity|profile-graphics):|This week|· pushed|contributions.*\.svg")
        self.assertIn('(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/console-still.svg"', intro)
        self.assertIn('src="https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/console.svg" alt="Vivek Patel', intro)
        self.assertNotRegex((ROOT / "assets/studio/console-still.svg").read_text(),
                            r"@keyframes|animation:|<animate")

    def test_generators_preserve_reviewed_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("scripts", "assets", "docs"):
                shutil.copytree(ROOT / folder, root / folder)
            shutil.copy(ROOT / "README.md", root)
            def outputs():
                return {p.relative_to(root): p.read_bytes() for p in
                        [root / "README.md", *(root / "assets").rglob("*")] if p.is_file()}
            expected = outputs()
            for event in ("schedule", "workflow_dispatch"):
                for script in ("render_repository_dashboard", "render_lab_notebook", "embed_graphics"):
                    subprocess.run([sys.executable, "-B", f"scripts/{script}.py"], cwd=root,
                                   env=dict(os.environ, GITHUB_EVENT_NAME=event), check=True)
                self.assertEqual(outputs(), expected)
