"""Tests for scripts/retrieve.py. Run: .venv/Scripts/python -I -m unittest discover -s scripts -p "test_*.py" """
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import retrieve as R

CARDS = R.load_cards()
ROUTING = R.load_routing()
ALWAYS = {"ETH-01", "ETH-02", "ETH-03", "ETH-04", "ETH-05", "ETH-06"}


def run(topic, account="personal-creator", task="script", **kw):
    return R.select(topic, account, task, kw.pop("cards", CARDS), kw.pop("routing", ROUTING), **kw)


def ids(res, group=None):
    return {s["card"]["id"] for s in res["selected"] if group is None or s["group"] == group}


class CardLoading(unittest.TestCase):
    def test_all_57_cards_parse_with_required_fields(self):
        self.assertEqual(len(CARDS), 57)
        for c in CARDS.values():
            self.assertTrue(c["stage"], c["id"])
            self.assertTrue(c["video_types"], c["id"])
            self.assertGreater(c["words"], 20, c["id"])

    def test_always_on_cards_are_exactly_eth_01_to_06(self):
        self.assertEqual({i for i, c in CARDS.items() if c["always_on"]}, ALWAYS)

    def test_routing_references_valid_stages_and_types(self):
        stages = {s for c in CARDS.values() for s in c["stage"]}
        for t in ROUTING["tasks"].values():
            self.assertLessEqual(set(t["stages"]), stages)
        types = {v for c in CARDS.values() for v in c["video_types"]} - {"all"}
        self.assertLessEqual(set(ROUTING["video_type_keywords"]), types)
        for a in ROUTING["accounts"].values():
            self.assertTrue((R.ROOT / a["profile"]).exists())


class Selection(unittest.TestCase):
    def test_always_on_present_for_every_task_and_account(self):
        for account in ROUTING["accounts"]:
            for task in ROUTING["tasks"]:
                self.assertTrue(ALWAYS <= ids(run("how bridges work", account, task)), (account, task))

    def test_news_topic_triggers_idea_05(self):
        res = run("OpenAI announced a new model this week", task="strategy")
        self.assertIn("IDEA-05", ids(res, "triggered-gate"))

    def test_idea_05_fires_on_keyword_even_with_explicit_other_type(self):
        res = run("breaking: a new battery", video_type="explainer-how-it-works")
        self.assertIn("IDEA-05", ids(res, "triggered-gate"))

    def test_non_news_topic_does_not_trigger_idea_05(self):
        self.assertNotIn("IDEA-05", ids(run("how a bridge carries weight")))

    def test_what_if_topic_infers_type_and_pulls_story_cards(self):
        res = run("what if the moon disappeared", "ai-video", "hooks")
        self.assertEqual(res["video_types"], ["what-if-hypothetical"])
        self.assertTrue({"TRA-03", "TRA-04"} <= ids(res, "ranked"))

    def test_business_topic_infers_business_case_study(self):
        res = run("how a startup built its pricing model", task="script")
        self.assertIn("business-case-study", res["video_types"])

    def test_account_default_used_when_no_type_words(self):
        self.assertEqual(run("tardigrades", "ai-video")["video_types"], ["what-if-hypothetical"])
        self.assertEqual(run("tardigrades", "personal-creator")["video_types"], ["explainer-how-it-works"])

    def test_cap_limits_ranked_cards_only(self):
        res = run("how bridges work", max_cards=3)
        self.assertEqual(len(ids(res, "ranked")), 3)
        self.assertTrue(ALWAYS <= ids(res))

    def test_cap_zero_still_includes_triggered_gate(self):
        res = run("breaking news about a rocket launch", max_cards=0, task="strategy")
        self.assertEqual(ids(res, "ranked"), set())
        self.assertIn("IDEA-05", ids(res))

    def test_manual_add(self):
        res = run("how bridges work", add=["IDEA-06"])
        self.assertIn("IDEA-06", ids(res, "manual"))

    def test_unknown_add_account_task_raise(self):
        for kwargs in ({"add": ["NOPE-99"]}, {"account": "x"}, {"task": "x"}):
            with self.assertRaises(ValueError):
                run("t", **kwargs)

    def test_deterministic(self):
        a = R.to_json(run("what if the sun went out", "ai-video", "script"))
        b = R.to_json(run("what if the sun went out", "ai-video", "script"))
        self.assertEqual(a, b)

    def test_word_budget_reasonable(self):
        res = run("how bridges work")
        non_gate = sum(s["card"]["words"] for s in res["selected"] if s["group"] == "ranked")
        self.assertLessEqual(non_gate, 8 * 175)

    def test_plain_word_match_does_not_fire_on_substrings(self):
        self.assertEqual(R.kw_hits("a news-free airline", ["ai"]), [])
        self.assertEqual(R.kw_hits("new AI models", ["ai", "model"]), ["ai", "model"])


class GateFailure(unittest.TestCase):
    def test_missing_always_on_card_fails_loudly(self):
        cards = {i: c for i, c in CARDS.items() if i != "ETH-04"}
        with self.assertRaises(R.GateError) as cm:
            run("how bridges work", cards=cards)
        self.assertIn("ETH-04", str(cm.exception))

    def test_verify_gates_catches_dropped_triggered_gate(self):
        res = run("breaking news about a launch", task="strategy")
        res["selected"] = [s for s in res["selected"] if s["card"]["id"] != "IDEA-05"]
        with self.assertRaises(R.GateError):
            R.verify_gates(res)

    def test_cli_exit_code_2_when_gate_missing(self):
        orig = R.load_cards
        R.load_cards = lambda *a, **k: {i: c for i, c in CARDS.items() if i != "ETH-01"}
        try:
            self.assertEqual(R.main(["--topic", "x", "--account", "ai-video", "--task", "hooks", "--list"]), 2)
        finally:
            R.load_cards = orig

    def test_cli_exit_code_1_for_bad_account(self):
        self.assertEqual(R.main(["--topic", "x", "--account", "nope", "--task", "hooks"]), 1)


if __name__ == "__main__":
    unittest.main()
