"""First week begins with a single entry and explicit access."""
import importlib.util
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ROUTES = "docs/output-routing.md"
CONTRACTS = (
    "03_RevOps/customer_journey/client_call_prep/README.md",
    "02_Team_Ops/routines/meeting_notes/README.md",
    "01_Creation/outputs/short_email/README.md",
    "03_RevOps/reports/README.md",
)
# Repositories an outside company cannot open. A link to one is a dead end for the person reading.
PRIVATE_LINK = re.compile(r"\]\(https://github\.com/funnel-futurist/")


def read(rel):
    with open(os.path.join(ROOT, *rel.split("/")), encoding="utf-8") as fh:
        return fh.read()


def version(name):
    return tuple(int(n) for n in name.split("-")[1].split("."))


class SetupGuide(unittest.TestCase):
    def test_install_requires_approved_release_and_verification(self):
        guide = read("GETTING_STARTED.md")
        self.assertIn("--release APPROVED_MANIFEST", guide)
        self.assertIn("verify --target", guide)
        self.assertNotIn("Use this template", guide)

class FirstWeekJobs(unittest.TestCase):
    def test_results_use_the_entry(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, ROUTES)))
        for k in CONTRACTS:
            text=read(k)
            link=re.search(r"\[AGENTS.md\]\(([^)]+)\)",text)
            self.assertEqual(os.path.normpath(os.path.join(os.path.dirname(k), link[1])), "AGENTS.md")
            self.assertIn("Check Evergreen first", text)
            self.assertNotIn("## Process",text)
        self.assertIn("stop the dependent work",read("AGENTS.md"))

    def test_shipped_pages_do_not_link_a_private_ff_repository(self):
        skip = ("evidence", "releases", "release", "tests", ".git", "00-standards")
        for folder, dirs, files in os.walk(ROOT):
            if folder == ROOT:
                dirs[:] = [d for d in dirs if d not in skip]
            for name in files:
                if name.endswith(".md"):
                    rel = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
                    self.assertIsNone(PRIVATE_LINK.search(read(rel)), rel)


class TrackerAdvice(unittest.TestCase):
    def test_a_task_filed_as_the_page_says_is_accepted_by_the_status_page(self):
        path = os.path.join(ROOT, "scripts", "aios", "learner_status_export.py")
        spec = importlib.util.spec_from_file_location("learner_status_export", path)
        export = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(export)
        text = read("03_RevOps/customer_journey/task_tracker.md")
        blank = "| | | High / Medium / Low | |"
        self.assertEqual(text.count(blank), 1)
        rows = export.parse_tracker(text.replace(blank, "| Send reports | Unassigned | | Due 2026-12-28 |"))
        self.assertEqual([(r[1], r[2]["Depends On"]) for r in rows], [("Up Next", "Due 2026-12-28")])


if __name__ == "__main__":
    unittest.main()
