"""Tests for scripts/direction.py (Phase 5: creative direction and approval).

Real briefs are only read, never approved. Approval-flow tests use temp copies.
"""
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import direction as D

ROOT = Path(__file__).resolve().parent.parent
MOON = ROOT / "outputs/briefs/2026-12-05_what-if-the-moon-disappeared/research_brief.md"
KODAK = ROOT / "outputs/briefs/2026-12-05_why-kodak-collapsed/research_brief.md"


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = D.main([str(a) for a in argv])
    return code, out.getvalue(), err.getvalue()


def load(folder):
    return json.loads((Path(folder) / "direction.json").read_text(encoding="utf-8"))


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def propose(self, brief, name, *extra, approved_brief=False):
        bdir = self.tmp / name
        bdir.mkdir()
        bp = bdir / "research_brief.md"
        text = brief.read_text(encoding="utf-8")
        if approved_brief:
            text = re.sub(r"(?m)^(\**Status:?\**:?\s*)\S+", r"\1APPROVED", text, count=1)
            text = text.replace("- [ ] Reviewed and approved", "- [x] Reviewed and approved")
        bp.write_text(text, encoding="utf-8")
        code, out, err = run("propose", "--brief", bp, "--allow-unapproved-brief", *extra)
        self.assertEqual(code, 0, err)
        return bdir

    def decide(self, folder, *a, ok=True):
        code, out, err = run("decide", folder, *a)
        if ok:
            self.assertEqual(code, 0, err)
        return code, out, err

    def fields(self, folder):
        _, _, _, _, F, _, status, _ = D.evaluate(folder)
        return F, status


class Proposals(Base):
    def test_all_thirteen_fields_labelled_and_traceable(self):
        for brief, name in ((MOON, "moon"), (KODAK, "kodak")):
            folder = self.propose(brief, name)
            F, status = self.fields(folder)
            self.assertEqual(status, "PROPOSED")
            for k in D.MAJOR_FIELDS:
                self.assertIn(k, F)
                self.assertIn(F[k]["label"], D.LABELS)
                self.assertTrue(F[k]["why"], k)
            self.assertEqual(run("check", folder)[0], 0)
            self.assertEqual(run("gate", folder)[0], 2)

    def test_accounts_stay_distinct(self):
        fm, _ = self.fields(self.propose(MOON, "moon"))
        fk, _ = self.fields(self.propose(KODAK, "kodak"))
        mreq = json.dumps(fm["requirements"]["value"])
        kreq = json.dumps(fk["requirements"]["value"])
        self.assertIn("NOT assumed", mreq)
        self.assertIn("No on-camera presenter", mreq)
        self.assertIn("You on camera", kreq)

    def test_alternatives_and_no_auto_approval(self):
        folder = self.propose(MOON, "moon")
        state = load(folder)
        self.assertEqual(state["decisions"], [])
        md = (folder / "direction.md").read_text(encoding="utf-8")
        alt = md.split("### Alternative angles worth considering")[1].split("\n## ")[0]
        self.assertGreaterEqual(len(re.findall(r"(?m)^- \*\*A\d", alt)), 2)

    def test_recommend_angle_override_is_labelled_and_needs_reason(self):
        self.assertEqual(run("propose", "--brief", MOON, "--recommend-angle", "A2")[0], 1)
        folder = self.propose(MOON, "moon", "--recommend-angle", "A2", "--angle-reason", "answers the title question")
        F, _ = self.fields(folder)
        self.assertEqual(F["angle"]["value"]["id"], "A2")
        self.assertIn("answers the title question", F["angle"]["why"])

    def test_propose_refuses_overwrite_and_archives_on_new_revision(self):
        folder = self.propose(MOON, "moon")
        bp = folder / "research_brief.md"
        self.assertEqual(run("propose", "--brief", bp, "--allow-unapproved-brief")[0], 1)
        self.decide(folder, "note", "keep this")
        self.assertEqual(run("propose", "--brief", bp, "--allow-unapproved-brief", "--new-revision")[0], 0)
        self.assertTrue((folder / "direction_rev1.json").exists())
        self.assertEqual(load(folder)["decisions"], [])
        self.assertEqual(len(json.loads((folder / "direction_rev1.json").read_text(encoding="utf-8"))["decisions"]), 1)

    def test_unapproved_brief_blocks_proposal_without_flag(self):
        bdir = self.tmp / "x"
        bdir.mkdir()
        shutil.copy(MOON, bdir / "research_brief.md")
        self.assertEqual(run("propose", "--brief", bdir / "research_brief.md")[0], 3)

    def test_unknown_ids_rejected(self):
        self.assertEqual(run("propose", "--brief", MOON, "--allow-unapproved-brief", "--out-dir", self.tmp / "o", "--approach", "nope")[0], 1)

    def test_no_script_notation_and_no_popularity_proof(self):
        for brief, name in ((MOON, "moon"), (KODAK, "kodak")):
            folder = self.propose(brief, name)
            text = (folder / "direction.md").read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"^(LINE|VISUAL|ACTION|ON-SCREEN TEXT|TRANSITION)\s*:", text, re.M))
            self.assertIsNone(D.POPULARITY_AS_PROOF.search(text))

    def test_complexity_not_always_elaborate(self):
        levels = set()
        for brief, name in ((MOON, "moon"), (KODAK, "kodak")):
            levels.add(self.fields(self.propose(brief, name))[0]["complexity"]["value"]["level"])
        self.assertNotIn("elaborate", levels)


class Overrides(Base):
    def setUp(self):
        super().setUp()
        self.folder = self.propose(MOON, "moon")

    def test_set_angle_from_brief_and_custom(self):
        self.decide(self.folder, "set-angle", "A1")
        self.assertEqual(self.fields(self.folder)[0]["angle"]["value"]["id"], "A1")
        self.decide(self.folder, "set-angle", "My own angle about tides", "--claims", "C4,C5")
        F, _ = self.fields(self.folder)
        self.assertIn("My own angle", json.dumps(F["angle"]["value"]))
        self.assertEqual(F["angle"]["label"], "creator-decision")
        self.assertEqual(self.decide(self.folder, "set-angle", "x", "--claims", "C999", ok=False)[0], 1)

    def test_set_approach_blend_and_original(self):
        self.decide(self.folder, "set-approach", "visual-essay")
        F, _ = self.fields(self.folder)
        self.assertIn("Visual essay", json.dumps(F["approach"]["value"]))
        self.assertEqual(F["approach"]["label"], "creator-decision")
        self.decide(self.folder, "blend-approaches", "motion-graphics-explainer,ai-cinematic-narrative")
        self.assertIn("Motion", json.dumps(self.fields(self.folder)[0]["approach"]["value"]))
        self.decide(self.folder, "original-treatment", "Two clocks: a split-screen clock race")
        self.assertIn("Two clocks", json.dumps(self.fields(self.folder)[0]["approach"]["value"]))
        self.assertEqual(self.decide(self.folder, "set-approach", "bogus", ok=False)[0], 1)

    def test_tone_visual_structure_narration_duration(self):
        for act, v in (("set-tone", "playful"), ("set-visual", "all diagrams"), ("set-structure", "question then answer"),
                       ("set-narration", "creator voice-over"), ("set-duration", "20-30 s")):
            self.decide(self.folder, act, v)
        F, _ = self.fields(self.folder)
        for k, v in (("tone", "playful"), ("visual", "all diagrams"), ("structure", "question then answer"),
                     ("narration", "creator voice-over"), ("duration", "20-30 s")):
            self.assertIn(v, json.dumps(F[k]["value"]), k)
            self.assertEqual(F[k]["label"], "creator-decision", k)

    def test_platform_changes_duration_notes_and_also(self):
        base = self.fields(self.folder)[0]
        self.decide(self.folder, "set-platform", "youtube-long", "--also", "instagram-reels")
        F, _ = self.fields(self.folder)
        self.assertEqual(F["platform"]["value"]["primary"], "youtube-long")
        self.assertEqual(F["platform"]["value"]["also"], ["instagram-reels"])
        self.assertNotEqual(F["duration"]["value"], base["duration"]["value"])
        self.assertEqual(run("decide", self.folder, "set-platform", "tiktok")[0], 1)
        self.assertEqual(run("decide", self.folder, "set-platform", "youtube-shorts", "--also", "youtube-shorts")[0], 1)

    def test_default_platform_assumes_no_other(self):
        self.assertEqual(self.fields(self.folder)[0]["platform"]["value"]["also"], [])

    def test_simpler_and_more_elaborate_are_bounded(self):
        self.decide(self.folder, "set-complexity", "moderate")
        self.decide(self.folder, "more-elaborate")
        self.assertEqual(self.fields(self.folder)[0]["complexity"]["value"]["level"], "elaborate")
        self.decide(self.folder, "more-elaborate")
        self.assertEqual(self.fields(self.folder)[0]["complexity"]["value"]["level"], "elaborate")
        for _ in range(4):
            self.decide(self.folder, "simpler")
        self.assertEqual(self.fields(self.folder)[0]["complexity"]["value"]["level"], "minimal")
        self.assertEqual(self.decide(self.folder, "set-complexity", "huge", ok=False)[0], 1)

    def test_add_idea_and_note_preserved(self):
        self.decide(self.folder, "add-idea", "open on a tide chart")
        self.assertIn("open on a tide chart", (self.folder / "direction.md").read_text(encoding="utf-8"))
        self.assertEqual(run("decide", self.folder, "add-idea")[0], 1)

    def test_unknown_action_rejected(self):
        self.assertEqual(self.decide(self.folder, "frobnicate", ok=False)[0], 1)

    def test_decisions_preserved_in_order_and_proposal_unchanged(self):
        before = load(self.folder)["proposal_selections"]
        seq = [("set-tone", "dry"), ("set-complexity", "moderate"), ("set-duration", "45 s")]
        for a, v in seq:
            self.decide(self.folder, a, v)
        state = load(self.folder)
        self.assertEqual([(d["action"], d["value"]) for d in state["decisions"]], seq)
        self.assertEqual(state["proposal_selections"], before)


class Approval(Base):
    def setUp(self):
        super().setUp()
        self.folder = self.propose(KODAK, "kodak", approved_brief=True)

    def approve(self, *extra, ok=True):
        return self.decide(self.folder, "approve", *extra, ok=ok)

    def test_cautions_need_acknowledgement(self):
        self.decide(self.folder, "set-platform", "youtube-shorts")  # unresearched platform rules raise a caution
        code, _, err = self.approve(ok=False)
        self.assertEqual(code, 4, err)
        self.assertNotEqual(self.fields(self.folder)[1], "APPROVED")
        self.assertEqual(self.approve("--acknowledge")[0], 0)
        self.assertEqual(self.fields(self.folder)[1], "APPROVED")

    def _approved(self):
        code, _, _ = self.approve(ok=False)
        if code == 4:
            self.approve("--acknowledge")
        self.assertEqual(self.fields(self.folder)[1], "APPROVED")

    def test_approve_then_gate_open_then_change_voids(self):
        self._approved()
        self.assertEqual(run("gate", self.folder)[0], 0)
        self.decide(self.folder, "set-tone", "warmer")
        F, status = self.fields(self.folder)
        self.assertEqual(status, "CHANGED-SINCE-APPROVAL")
        self.assertEqual(run("gate", self.folder)[0], 2)
        self._approved()
        self.assertEqual(run("gate", self.folder)[0], 0)

    def test_every_major_change_voids_approval(self):
        for act, v in (("set-platform", "youtube-shorts"), ("set-complexity", "moderate"), ("set-duration", "30 s"),
                       ("set-approach", "commentary"), ("set-visual", "plain"), ("add-idea", "an idea")):
            self._approved()
            self.decide(self.folder, act, v)
            self.assertEqual(self.fields(self.folder)[1], "CHANGED-SINCE-APPROVAL", act)

    def test_note_does_not_void_approval(self):
        self._approved()
        self.decide(self.folder, "note", "just a comment")
        self.assertEqual(self.fields(self.folder)[1], "APPROVED")

    def test_revoke(self):
        self._approved()
        self.decide(self.folder, "revoke-approval")
        self.assertEqual(self.fields(self.folder)[1], "REVISED-NOT-APPROVED")
        self.assertEqual(run("gate", self.folder)[0], 2)

    def test_reload_from_disk_identical(self):
        self._approved()
        a = D.evaluate(self.folder)[6:]
        b = D.evaluate(self.folder)[6:]
        self.assertEqual(a, b)
        self.assertEqual(a[0], "APPROVED")

    def test_never_approved_gate_closed_and_revised_state(self):
        self.assertEqual(run("gate", self.folder)[0], 2)
        self.decide(self.folder, "set-tone", "calm")
        self.assertEqual(self.fields(self.folder)[1], "REVISED-NOT-APPROVED")
        self.assertEqual(run("gate", self.folder)[0], 2)


class UnapprovedBrief(Base):
    def test_blocked_until_accepted_by_creator(self):
        folder = self.propose(KODAK, "kodak")
        code, _, err = self.decide(folder, "approve", ok=False)
        self.assertEqual(code, 3, err)
        self.assertEqual(self.fields(folder)[1], "PROPOSED")
        self.decide(folder, "accept-unapproved-brief", "--note", "creator accepts")
        code, _, _ = self.decide(folder, "approve", ok=False)
        if code == 4:
            code = self.decide(folder, "approve", "--acknowledge")[0]
        self.assertEqual(code, 0)
        self.assertEqual(self.fields(folder)[1], "APPROVED")
        self.assertEqual(run("gate", folder)[0], 0)
        self.assertEqual(run("check", folder)[0], 0)


class RealOutputs(unittest.TestCase):
    """The shipped direction files for the two real briefs must stay valid and unapproved."""

    def test_real_directions_valid_and_not_approved(self):
        for brief in (MOON, KODAK):
            folder = brief.parent
            if not (folder / "direction.json").exists():
                self.skipTest("direction not generated")
            self.assertEqual(run("check", folder)[0], 0)
            self.assertEqual(run("gate", folder)[0], 2)
            self.assertEqual(load(folder)["decisions"], [])


if __name__ == "__main__":
    unittest.main()
