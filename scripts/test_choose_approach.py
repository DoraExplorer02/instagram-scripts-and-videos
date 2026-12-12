"""Tests for scripts/choose_approach.py and scripts/check_reference.py."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import choose_approach as C
import check_reference as K
import retrieve as R

APPROACHES = C.load_approaches()
ROUTING = R.load_routing()
CARDS = R.load_cards()


def top(topic, account, **kw):
    scored, excluded, active, _ = C.rank(topic, account, APPROACHES, ROUTING, **kw)
    return [s["approach"]["id"] for s in C.pick_top(scored)], excluded, scored


class Library(unittest.TestCase):
    def test_ten_approaches_with_all_six_dimensions(self):
        self.assertEqual(len(APPROACHES), 10)
        for a in APPROACHES.values():
            for key, _ in C.DIMENSIONS:
                self.assertTrue(a["sections"].get(key), (a["id"], key))
            for key in ("Strengths", "Limitations", "Evidence"):
                self.assertTrue(a["sections"].get(key), (a["id"], key))

    def test_cross_references_resolve(self):
        for a in APPROACHES.values():
            for other in a["pairs_with"] + a["conflicts_with"]:
                self.assertIn(other, APPROACHES, (a["id"], other))
            for cid in a["cards"]:
                self.assertIn(cid, CARDS, (a["id"], cid))
            for vt in a["video_types"]:
                self.assertIn(vt, ROUTING["video_type_keywords"])

    def test_every_approach_has_text_for_at_least_one_account(self):
        for a in APPROACHES.values():
            self.assertTrue(any(v > 0 for v in a["fit"].values()), a["id"])

    def test_account_filter_keeps_only_that_account(self):
        text = APPROACHES["cinematic-documentary"]["sections"]["Camera"]
        self.assertIn("virtual camera", C.for_account(text, "ai-video"))
        self.assertNotIn("virtual camera", C.for_account(text, "personal-creator"))
        self.assertIn("no guidance", C.for_account("- ai-video: x", "personal-creator"))


class Chooser(unittest.TestCase):
    def test_returns_three_distinct_options_for_every_sample_topic(self):
        samples = [("what if the moon disappeared", "ai-video"), ("the unsolved mystery of a lost city", "ai-video"),
                   ("how the brain forms a memory", "personal-creator"), ("why a famous startup collapsed", "personal-creator"),
                   ("OpenAI announced a new model this week", "personal-creator")]
        for topic, acct in samples:
            ids, _, _ = top(topic, acct)
            self.assertEqual(len(ids), 3, topic)
            self.assertEqual(len(set(ids)), 3)

    def test_what_if_ai_video_leads_with_ai_cinematic(self):
        self.assertEqual(top("what if the moon disappeared", "ai-video")[0][0], "ai-cinematic-narrative")

    def test_ai_video_never_offered_presenter_approaches(self):
        for topic in ("how the brain forms a memory", "how Uber prices rides", "OpenAI announced a new model this week"):
            ids, excluded, _ = top(topic, "ai-video")
            self.assertFalse({"presenter-led-explainer", "hybrid-talking-head-broll", "commentary"} & set(ids))
            self.assertTrue({"presenter-led-explainer", "commentary"} <= {e["id"] for e in excluded})

    def test_news_topic_leads_with_commentary_for_personal_account(self):
        self.assertEqual(top("OpenAI announced a new model this week", "personal-creator")[0][0], "commentary")

    def test_no_camera_removes_creator_on_camera_approaches(self):
        ids, excluded, scored = top("how the brain forms a memory", "personal-creator", no_camera=True)
        self.assertFalse({"presenter-led-explainer", "hybrid-talking-head-broll", "investigative", "commentary",
                          "demonstration-led"} & {s["approach"]["id"] for s in scored})

    def test_max_load_low(self):
        _, _, scored = top("how the brain forms a memory", "personal-creator", max_load="low")
        self.assertTrue(all(s["approach"]["load"] == "low" for s in scored))

    def test_creator_override_prefer_exclude_force(self):
        ids, _, _ = top("how the brain forms a memory", "personal-creator", prefer=["visual-essay"])
        self.assertEqual(ids[0], "visual-essay")
        ids, _, _ = top("how the brain forms a memory", "personal-creator", exclude=["presenter-led-explainer"])
        self.assertNotIn("presenter-led-explainer", ids)
        ids, excluded, scored = top("how the brain forms a memory", "ai-video", force=["presenter-led-explainer"])
        self.assertIn("presenter-led-explainer", {s["approach"]["id"] for s in scored})

    def test_all_excluded_gives_exit_code_3(self):
        args = ["--topic", "x", "--account", "ai-video"] + sum((["--exclude", i] for i in APPROACHES), [])
        self.assertEqual(C.main(args), 3)

    def test_unknown_id_exit_code_1(self):
        self.assertEqual(C.main(["--topic", "x", "--account", "ai-video", "--prefer", "nope"]), 1)

    def test_deterministic(self):
        a = top("how Uber prices rides", "personal-creator")[0]
        b = top("how Uber prices rides", "personal-creator")[0]
        self.assertEqual(a, b)

    def test_weak_match_is_flagged(self):
        _, _, scored = top("tardigrades", "personal-creator")
        self.assertTrue(any(s["weak"] for s in scored))

    def test_blend_notes(self):
        _, notes = C.blend(APPROACHES, ["investigative", "hybrid-talking-head-broll"], "personal-creator")
        self.assertIn("combines well", notes[0])
        _, notes = C.blend(APPROACHES, ["commentary", "visual-essay"], "personal-creator")
        self.assertIn("conflict", notes[0])

    def test_proposal_contains_approval_block_and_news_gate(self):
        retrieval = R.select("OpenAI announced a new model", "personal-creator", "direction", CARDS, ROUTING)
        scored, excl, active, why = C.rank("OpenAI announced a new model", "personal-creator", APPROACHES, ROUTING)
        text = C.render("OpenAI announced a new model", "personal-creator", C.pick_top(scored), excl, active, why,
                        APPROACHES, retrieval)
        self.assertIn("Status: PROPOSED. Not approved.", text)
        self.assertIn("Creator decision", text)
        self.assertIn("IDEA-05", text)
        for label in ("Narrative structure", "Tone and delivery", "Visual presentation", "Camera treatment", "Editing",
                      "Sound design", "Strengths", "Limitations"):
            self.assertIn(label, text)


GOOD = """# t
## 0. Source and access
- Link or file: knowledge/videos/01/video.mp4
- Access level: frames-and-audio-measured
- What was NOT accessed: live comments
- Performance: unverified
## 1. Beat map
| a |
## 2. Observations
- O1. First cut occurs at 6.0 s. [evidence: cuts.json] [structure]
- O2. A diagram builds one label at a time. [evidence: frame 12 s] [visual]
## 3. Hypotheses
- H1. The slow build may help readers follow. Alternative: the topic is simply easy. Test: compare with a static diagram. Confidence: low. [from: O2]
## 4. Reusable principles
none yet; test ideas only
## 5. Do not copy
x
## 6. Unobserved
x
## 7. Card candidates
x
"""


class ReferenceChecker(unittest.TestCase):
    def test_good_file_passes(self):
        e, w = K.check(GOOD)
        self.assertEqual(e, [])

    def test_blank_template_fails(self):
        t = (R.ROOT / "knowledge/creative/REFERENCE_ANALYSIS_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertTrue(K.check(t)[0])

    def test_visual_claim_with_transcript_only_is_an_error(self):
        t = GOOD.replace("frames-and-audio-measured", "transcript-only")
        e, _ = K.check(t)
        self.assertTrue(any("visual observation" in x for x in e))

    def test_hypothesis_needs_alternative_and_valid_link(self):
        e, _ = K.check(GOOD.replace("Alternative: the topic is simply easy. ", ""))
        self.assertTrue(any("Alternative" in x for x in e))
        e, _ = K.check(GOOD.replace("[from: O2]", "[from: O9]"))
        self.assertTrue(any("unknown observation" in x for x in e))

    def test_observation_without_evidence_fails(self):
        e, _ = K.check(GOOD.replace(" [evidence: cuts.json]", ""))
        self.assertTrue(any("evidence" in x for x in e))

    def test_why_language_in_observation_warns(self):
        _, w = K.check(GOOD.replace("First cut occurs at 6.0 s.", "First cut at 6.0 s works because it holds attention."))
        self.assertTrue(any("explanation language" in x for x in w))

    def test_pattern_from_two_videos_rejected_and_high_confidence_rejected(self):
        t = GOOD.replace("none yet; test ideas only", "- Slow builds help. seen in 2 videos")
        self.assertTrue(any("fewer than 3" in x for x in K.check(t)[0]))
        self.assertTrue(any("high" in x for x in K.check(GOOD.replace("Confidence: low", "Confidence: high"))[0]))

    def test_missing_access_level_rejected(self):
        self.assertTrue(any("access level" in x for x in K.check(GOOD.replace("frames-and-audio-measured", "watched-it"))[0]))


if __name__ == "__main__":
    unittest.main()
