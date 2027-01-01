"""Single entry. No generated files. Exercise real upgrade and rollback on fixtures."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import harness

sys.path.insert(0, harness.AIOS_DIR)
from aioslib import adapters, release
from aioslib.util import Refusal

ROOT = harness.REPO_ROOT
SEED_LINES = ["@.aios/operator_core/OPERATOR_CORE.md", "@00_AIOS/routing.md", "@docs/output-routing.md"]


def read(rel, root=ROOT):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def write(root, rel, text):
    with open(os.path.join(root, rel), "w", encoding="utf-8") as fh:
        fh.write(text)


class Shipped(unittest.TestCase):
    def test_no_replacements(self):
        self.assertFalse(os.path.lexists(os.path.join(ROOT,"00_AIOS","evergreen.json")))
        self.assertIn("funnel-futurist/ff-evergreen-intelligence",read("AGENTS.md"))
        self.assertNotIn("entitled_methods",read("SETUP.md"))
        self.assertFalse(json.loads(read("release/package_spec.json"))["seed_lines"])
        for path in ("CLAUDE.md","GEMINI.md",".aios/operator_core",".claude/skills",".agents/skills"):
            self.assertFalse(os.path.lexists(os.path.join(ROOT,path)))
        self.assertLess(len(read("AGENTS.md")), 2048)
        self.assertIn("Evergreen",read("AGENTS.md"))

    def test_removed_commands_never_mutate_local_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(tmp,"AGENTS.md","owned")
            for cmd in ("render-evergreen-skills","render-skills","adopt-entry"):
                p=subprocess.run([sys.executable,os.path.join(harness.AIOS_DIR,"aios.py"),"adapters",cmd,"--target",tmp],capture_output=True)
                self.assertNotEqual(p.returncode,0)
                self.assertEqual(os.listdir(tmp),["AGENTS.md"])
                self.assertEqual(read("AGENTS.md",tmp),"owned")

class Transition(harness.Sandbox):
    def setUp(self):
        super().setUp()
        from aioslib import install
        self.install=install
        spec=dict(harness.PACKAGE_SPEC,seed=harness.PACKAGE_SPEC["seed"]+["AGENTS.md"])
        r=harness.bump_source(self.source,{"AGENTS.md":SEED_LINES[0],"release/package_spec.json":json.dumps(spec)})
        old=harness.approve(harness.build_manifest(self.source,r,"1.0.0"))
        install.install(self.target,old,self.source,harness.config())
        self.spec=dict(harness.PACKAGE_SPEC,zero_skill_workspace=True,seed=harness.PACKAGE_SPEC["seed"]+["AGENTS.md"],exclude=harness.PACKAGE_SPEC["exclude"]+["CLAUDE.md",".claude/skills/**"])
        self.rev2=harness.bump_source(self.source,{"AGENTS.md":read("AGENTS.md"),"release/package_spec.json":json.dumps(self.spec)})
        self.next=harness.approve(harness.build_manifest(self.source,self.rev2,"1.1.0"))

    def test_owner_adoption_before_upgrade_and_full_recovery(self):
        owner=read("CLAUDE.md",self.target)
        k=".claude/skills/start-my-day/SKILL.md"
        before=read(k,self.target)
        with self.assertRaisesRegex(Refusal,"legacy owner"):
            self.install.upgrade(self.target,self.next,self.source)
        self.assertEqual(owner,read("CLAUDE.md",self.target))
        self.assertEqual(before,read(k,self.target))
        os.rename(os.path.join(self.target,"CLAUDE.md"),os.path.join(self.target,"owner-history.txt"))
        for imp in SEED_LINES + ["@00_AIOS/ref_skill_catalog.md", "[a](/00_AIOS/ref_skill_catalog.md)",
                                 "[instructions][flow]\n[flow]: docs/output-routing.md",
                                 "[flow]: <./docs/../00_AIOS/routing.md#old>", "[a](/docs/output-routing.md)",
                                 "[a](./docs/%6futput-routing.md)","@00_AIOS/evergreen.json", "[old](./00_AIOS/evergreen.json)",
                                 "[prior](00_system/routes.json#list)", "@00_system/ROUTING.md"]:
            write(self.target,"AGENTS.md",imp)
            with self.assertRaisesRegex(Refusal,"retired imports"):
                self.install.upgrade_plan(self.target,self.next,self.source)
            self.assertEqual(before,read(k,self.target))
            self.assertEqual(read("AGENTS.md",self.target),imp)
        write(self.target,"AGENTS.md",read("AGENTS.md")+" Retired 00_AIOS/evergreen.json. Owner rules.")
        self.install.upgrade(self.target,self.next,self.source)
        self.assertFalse(os.path.exists(os.path.join(self.target,k)))
        self.assertEqual(self.install.verify(self.target,source_repo=self.source)[0],[])
        self.assertTrue(read("AGENTS.md",self.target).endswith("Owner rules."))
        self.install.rollback(self.target)
        self.assertEqual(read(k,self.target),before)
        self.assertEqual(read("owner-history.txt",self.target),owner)
        self.assertTrue(read("AGENTS.md",self.target).endswith("Owner rules."))

    def test_nested_entries_and_disguised_skill_are_refused(self):
        for path in ("foo/SKILL.md","nested/AGENTS.md","other/Claude.md","foo/Gemini.md",
                     "00_AIOS/evergreen.json","00_system/routes.json","00_system/ROUTING.md", ".aios/operator_core/test.md"):
            rev=harness.bump_source(self.source,{path:"bad"})
            with self.assertRaisesRegex(Refusal,"Invalid single-entry") as ex:
                release.build(self.source,rev,"2.0.0")
            self.assertIn(path,str(ex.exception.details))

    def test_all_entry_points_refuse_a_stranded_owner(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True)
            os.mkdir(os.path.join(tmp, ".aios"))
            for text in ("[old](./CLAUDE.md)", "[old](.aios/operator_core/OPERATOR_CORE.md)",
                         "[old](docs/UNSTUCK_PROTOCOL.md)", "@./00_AIOS/routing.md"):
                write(tmp, "AGENTS.md", text)
                for action in (self.install.install, self.install.adopt, self.install.adopt_existing):
                    with self.subTest(text=text, action=action.__name__):
                        with self.assertRaisesRegex(Refusal, "retired imports"):
                            action(tmp, self.next, self.source, harness.config())
                        self.assertEqual(read("AGENTS.md", tmp), text)
                        self.assertEqual(sorted(os.listdir(tmp)), [".aios", ".git", "AGENTS.md"])
                        self.assertEqual(os.listdir(os.path.join(tmp, ".aios")), [])

    def test_owner_entry_is_never_managed_by_new_package(self):
        spec = dict(self.spec, seed=[p for p in self.spec["seed"] if p != "AGENTS.md"])
        rev = harness.bump_source(self.source, {"release/package_spec.json": json.dumps(spec)})
        with self.assertRaisesRegex(Refusal, "Invalid single-entry"):
            release.build(self.source, rev, "2.0.0")

    def test_missing_or_blank_previous_seed_stops_before_removing_anything(self):
        os.rename(os.path.join(self.target, "CLAUDE.md"), os.path.join(self.target, "owner-history.txt"))
        old = ".claude/skills/start-my-day/SKILL.md"
        original = read(old, self.target)
        entry = os.path.join(self.target, "AGENTS.md")
        os.unlink(entry)
        for value in (None, "", "   "):
            if value is not None:
                write(self.target, "AGENTS.md", value)
            for op in (self.install.upgrade_plan, self.install.upgrade):
                with self.assertRaisesRegex(Refusal, "AGENTS.md"):
                    op(self.target, self.next, self.source)
                self.assertEqual(original, read(old, self.target))
                self.assertEqual(os.path.lexists(entry), value is not None)

    def test_pinned_verification_catches_owner_entry_loss(self):
        os.rename(os.path.join(self.target, "CLAUDE.md"), os.path.join(self.target, "owner-history.txt"))
        write(self.target, "AGENTS.md", "Owner rules and approved Evergreen connection.")
        self.install.upgrade(self.target, self.next, self.source)
        os.unlink(os.path.join(self.target, "AGENTS.md"))
        problems, _ = self.install.verify(self.target, source_repo=self.source)
        self.assertTrue(any("AGENTS.md" in error for error in problems), problems)

    def test_new_release_rejects_blank_entry(self):
        rev = harness.bump_source(self.source, {"AGENTS.md": "  "})
        with self.assertRaisesRegex(Refusal, "empty AGENTS.md"):
            release.build(self.source, rev, "2.0.0")

    def test_custom_owner_wording_is_preserved(self):
        os.rename(os.path.join(self.target, "CLAUDE.md"), os.path.join(self.target, "owner-history.txt"))
        text = "Check Evergreen first through our approved connection. Retain the local access rules."
        write(self.target, "AGENTS.md", text)
        self.install.upgrade(self.target, self.next, self.source)
        self.assertEqual(read("AGENTS.md", self.target), text)
        self.install.rollback(self.target)
        self.assertEqual(read("AGENTS.md", self.target), text)


import test_adopt_existing_3_1 as adoption


class AdoptedTransition(adoption.Existing):
    def test_earlier_adoption_cannot_upgrade_without_an_owner_entry(self):
        self.write_plan(dict(adoption.PLAN, exclude=adoption.PLAN["exclude"] + ["AGENTS.md"]))
        self.commit("owner supplies the root entry")
        self.adopt()
        self.commit("record the earlier adoption")
        os.rename(os.path.join(self.target, "CLAUDE.md"), os.path.join(self.target, "owner-history.txt"))
        self.commit("preserve legacy instructions")
        spec = dict(harness.PACKAGE_SPEC, zero_skill_workspace=True,
                    seed=harness.PACKAGE_SPEC["seed"] + ["AGENTS.md"],
                    exclude=harness.PACKAGE_SPEC["exclude"] + ["CLAUDE.md", ".claude/skills/**"])
        rev = harness.bump_source(self.source, {"AGENTS.md": read("AGENTS.md"),
                                                "release/package_spec.json": json.dumps(spec)})
        incoming = harness.approve(harness.build_manifest(self.source, rev, "3.1.0"))
        for action in (adoption.install_mod.upgrade_plan, adoption.install_mod.upgrade):
            error = self.refuses_unchanged(action, self.target, incoming, self.source)
            self.assertIn("owner's AGENTS.md", str(error))
