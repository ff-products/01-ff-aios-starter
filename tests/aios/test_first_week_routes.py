"""The written route a beginner follows: a current setup guide, and five jobs that work without Evergreen.

Each check pins a defect found by installing 3.10.0 from its own guide: the guide still installed 3.9.0,
four first-week jobs had no result page, a page linked a private repository, and a task saved the obvious
way was refused by the status page.
"""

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
    def test_the_commands_name_one_release_no_older_than_the_newest_approved(self):
        approved = []
        for name in os.listdir(os.path.join(ROOT, "releases")):
            if re.match(r"^starter-\d+\.\d+\.\d+\.json$", name):
                record = json.loads(read("releases/" + name))
                if record["status"] == "approved":
                    approved.append(record["release_id"])
        named = set(re.findall(r"starter-\d+\.\d+\.\d+(?!\d)", read("GETTING_STARTED.md")))
        self.assertEqual(len(named), 1, "the guide mixes releases: %s" % sorted(named))
        self.assertGreaterEqual(version(named.pop()), max(version(r) for r in approved))


class FirstWeekJobs(unittest.TestCase):
    def test_the_managed_route_opens_every_result_page(self):
        text = read(ROUTES)
        for rel in CONTRACTS + (".claude/skills/intake/SKILL.md",):
            self.assertIn("](../%s)" % rel, text)

    def test_each_result_page_has_inputs_steps_output_receiver_and_check(self):
        for rel in CONTRACTS:
            headings = re.findall(r"(?m)^## (.+)$", read(rel))
            self.assertEqual(headings, ["Inputs", "Process", "Outputs", "Who receives it", "Check"], rel)

    def test_outputs_that_need_evergreen_say_so_before_anything_else(self):
        for name in ("competitor_report", "draft_clarity_review"):
            first = read("01_Creation/outputs/%s/README.md" % name).split("\n\n")[1]
            self.assertTrue(first.startswith("> **Needs Evergreen access**"), name)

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
