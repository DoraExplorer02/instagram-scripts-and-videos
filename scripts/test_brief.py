"""Tests for scripts/new_brief.py, scripts/check_brief.py and the classification fixes (video-type inference)."""
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief as K
import choose_approach as CA
import new_brief as N
import retrieve as R

ROOT = R.ROOT
HDR = "| ID | Title | Publisher | URL or file | Published | Accessed | Access | Via | Type | Origin |\n|---|---|---|---|---|---|---|---|---|---|\n"
SRC_TABLE = HDR + """| S1 | Agency page | AgencyA | https://example.org/a | 2020-01-01 | 2026-12-05 | opened-partial | extract | primary | agency-a |
| S2 | News piece | PaperB | https://example.org/b | 2021-02-02 | 2026-12-05 | opened-partial | extract | secondary | paper-b |
| S3 | Blog | BlogC | https://example.org/c | undated | 2026-12-05 | snippet-only | snippet | tertiary | blog-c |
| S4 | Abstract | JournalD | https://example.org/d | 2019-05-05 | 2026-12-05 | opened-partial | extract | primary-limited | journal-d |
| S5 | Second news piece | PaperE | https://example.org/e | 2022-03-03 | 2026-12-05 | opened-partial | extract | secondary | paper-e |
| S6 | Copy of piece B | PaperF | https://example.org/f | 2021-02-03 | 2026-12-05 | opened-partial | extract | secondary | paper-b |
| S7 | Original paper | JournalG | https://example.org/g | 1999-01-01 | 2026-12-05 | not-opened | none | primary | journal-g |
"""


def brief(claims, status="RESEARCHED", extra="", sources=SRC_TABLE, gates="none", coverage="- not researched", f4a="C1, C2"):
    return f"""# Research brief: t

Status: {status}

## 0. Context
- Triggered gates: {gates}
- Researcher and tools: a model with web search
- Not accessed: paywalled pages
## 1. Knowledge loaded
- ETH-01
## 2. Central question and research questions
Central question: Why does X happen?
## 3. Claims table
| ID | Claim | Class | Sources | Status | Notes |
|---|---|---|---|---|---|
{claims}
## 4. Findings by evidence class
### 4a. Facts
- {f4a}
### 4b. Interpretations
- C3
### 4c. Hypotheses (creative or untested)
- C4
### 4d. Source-opinions
- C5
## 5. Angles
- A1. First (C1)
- A2. Second (C2)
- A3. Third (C3)
## 6. Counterarguments and complications
- Someone disagrees.
## 7. Knowledge gaps
- Unknown thing.
## 8. Existing coverage
{coverage}
## 9. Sources
{sources}
## 10. Handoff
- ok
## 11. Creator approval
- [ ] approved
{extra}"""


GOOD_CLAIMS = """| C1 | The thing is 5 km wide | fact | S1:direct, S2:secondary | verified | |
| C2 | It happened in 2020 | fact | S2:secondary, S5:secondary | verified | |
| C3 | So it implies Y | interpretation | S1:basis, S2:basis | reasoned | ours |
| C4 | Viewers may prefer Z | hypothesis |  | untested | |
| C5 | Expert says Q | source-opinion | S2:secondary | single-source | |"""


def errs(claims, **kw):
    return K.check(brief(claims, **kw))[0]


def swap(claims, old, new):
    assert old in claims, old
    return claims.replace(old, new, 1)


class Checker(unittest.TestCase):
    def test_good_brief_has_no_errors(self):
        self.assertEqual(errs(GOOD_CLAIMS), [])

    # ---- access labels
    def test_extract_can_never_be_opened_full(self):
        e = errs(GOOD_CLAIMS, sources=SRC_TABLE.replace("opened-partial | extract | primary |", "opened-full | extract | primary |", 1))
        self.assertTrue(any("opened-full requires the complete original read raw" in x for x in e))

    def test_opened_full_raw_is_allowed_and_inconsistent_via_rejected(self):
        ok = SRC_TABLE.replace("opened-partial | extract | primary |", "opened-full | raw | primary |", 1)
        self.assertEqual(errs(GOOD_CLAIMS, sources=ok), [])
        bad = SRC_TABLE.replace("snippet-only | snippet", "snippet-only | extract")
        self.assertTrue(any("snippet-only must have via snippet" in x for x in errs(GOOD_CLAIMS, sources=bad)))
        bad = SRC_TABLE.replace("not-opened | none", "not-opened | raw")
        self.assertTrue(any("not-opened must have via none" in x for x in errs(GOOD_CLAIMS, sources=bad)))

    def test_old_eight_column_sources_table_rejected_with_explanation(self):
        old = "| ID | Title | Publisher | URL or file | Published | Accessed | Access | Type |\n|---|---|---|---|---|---|---|---|\n| S1 | t | p | https://x.org | 2020-01-01 | 2026-12-05 | opened-partial | primary |\n"
        e = errs(GOOD_CLAIMS, sources=old)
        self.assertTrue(any("older 8-column" in x for x in e))

    def test_verified_on_extract_only_is_reported_as_warning(self):
        _, w = K.check(brief(GOOD_CLAIMS))
        self.assertTrue(any("model-generated extract" in x for x in w))

    # ---- the specific failures from the correction pass
    def test_part_supported_claim_cannot_be_verified(self):
        """Kodak C18: launch year from a secondary source and growth figure from the filing, one claim, marked verified."""
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S1:direct-part, S2:secondary-part | verified")
        e = errs(c)
        self.assertTrue(any("part-supported" in x and "split" in x for x in e))

    def test_split_components_can_each_have_their_own_status(self):
        c = swap(GOOD_CLAIMS, "| C1 | The thing is 5 km wide | fact | S1:direct, S2:secondary | verified | |",
                 "| C1 | It was launched in 2007 | fact | S2:secondary | single-source | |\n| C1b | Shipments grew 35% | fact | S1:direct | verified | |")
        self.assertEqual(errs(c, f4a="C1, C1b, C2"), [])

    def test_two_secondaries_repeating_one_account_do_not_verify(self):
        """Kodak C8: two secondary sources that both draw on one person's account."""
        c = swap(GOOD_CLAIMS, "| C2 | It happened in 2020 | fact | S2:secondary, S5:secondary | verified |",
                 "| C2 | It happened in 2020 | fact | S2:secondary@one-account, S5:secondary@one-account | verified |")
        e = errs(c)
        self.assertTrue(any("C2" in x and "share one underlying origin" in x for x in e))

    def test_two_copies_of_one_article_count_once_by_source_origin(self):
        c = swap(GOOD_CLAIMS, "S2:secondary, S5:secondary | verified", "S2:secondary, S6:secondary | verified")  # S2 and S6 share origin paper-b
        self.assertTrue(any("share one underlying origin" in x for x in errs(c)))

    def test_two_independent_secondaries_do_verify(self):
        self.assertEqual(errs(GOOD_CLAIMS), [])  # C2 uses S2 and S5, different origins

    def test_preliminary_abstract_cannot_verify(self):
        """Moon C8: a conference abstract (primary-limited) as the only direct source."""
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S4:direct | verified")
        e = errs(c)
        self.assertTrue(any("primary-limited" in x for x in e))
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S4:direct | single-source")
        self.assertEqual(errs(c), [])

    def test_indirect_evidence_never_verifies(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S1:indirect, S2:indirect | verified")
        self.assertTrue(any("indirect reports do not verify" in x for x in errs(c)))

    def test_unread_original_cannot_support_and_cannot_be_direct(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S7:direct | verified")
        self.assertTrue(any("was not opened" in x for x in errs(c)))
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S7:unread | single-source")
        self.assertTrue(any("single-source needs at least one opened source" in x for x in errs(c)))
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S7:unread, S2:indirect | single-source")
        self.assertEqual(errs(c), [])

    def test_direct_role_needs_a_primary_source(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S2:direct, S5:secondary | verified")
        self.assertTrue(any("needs a primary source" in x for x in errs(c)))

    def test_single_secondary_cannot_verify(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S2:secondary | verified")
        self.assertTrue(any("'verified' needs" in x for x in errs(c)))

    def test_tertiary_source_never_counts_toward_verification(self):
        t = SRC_TABLE.replace("| snippet-only | snippet | tertiary |", "| opened-partial | extract | tertiary |")
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S2:secondary, S3:secondary | verified")
        self.assertTrue(any("'verified' needs" in x for x in errs(c, sources=t)))

    # ---- other rules kept from before
    def test_fact_without_source_must_say_needs_source(self):
        c = swap(GOOD_CLAIMS, "S2:secondary, S5:secondary | verified", " | single-source")
        self.assertTrue(any("no source" in x for x in errs(c)))

    def test_hypothesis_and_interpretation_roles_and_statuses(self):
        c = swap(GOOD_CLAIMS, "| hypothesis |  | untested", "| hypothesis |  | verified")
        self.assertTrue(any("cannot have status" in x for x in errs(c)))
        c = swap(GOOD_CLAIMS, "S1:basis, S2:basis", "S1:direct, S2:secondary")
        self.assertTrue(any("must have role 'basis'" in x for x in errs(c)))
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S1:basis | verified")
        self.assertTrue(any("'basis' is for interpretations" in x for x in errs(c)))

    def test_disputed_needs_two_sources(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S1:direct | disputed")
        self.assertTrue(any("'disputed' needs at least two" in x for x in errs(c)))

    def test_bad_entry_syntax_unknown_source_unknown_role(self):
        for bad, frag in (("S1", "must look like"), ("S9:direct", "unknown source"), ("S1:magic", "role 'magic'")):
            c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", f"{bad} | single-source")
            self.assertTrue(any(frag in x for x in errs(c)), bad)

    def test_misfiled_claim_ids_and_4d(self):
        e = errs(GOOD_CLAIMS, f4a="C1, C2, C5")
        self.assertTrue(any("class is source-opinion" in x for x in e))

    def test_bad_url_and_missing_dates_and_origin(self):
        self.assertTrue(any("location must be" in x for x in errs(GOOD_CLAIMS, sources=SRC_TABLE.replace("https://example.org/a", "example"))))
        self.assertTrue(any("accessed date" in x for x in errs(GOOD_CLAIMS, sources=SRC_TABLE.replace("2026-12-05 | opened-partial | extract | primary |", "today | opened-partial | extract | primary |", 1))))
        self.assertTrue(any("origin must be" in x for x in errs(GOOD_CLAIMS, sources=SRC_TABLE.replace("| agency-a |", "| Agency A |"))))

    def test_script_notation_rejected(self):
        self.assertTrue(any("script notation" in x for x in errs(GOOD_CLAIMS, extra="\nLINE: Imagine the sky.\nVISUAL: moon fades\n")))

    def test_view_counts_need_source_or_unverified(self):
        self.assertTrue(any("view/follower" in x for x in errs(GOOD_CLAIMS, coverage="- A reel got 5 million views")))
        self.assertEqual(errs(GOOD_CLAIMS, coverage="- A reel got 5 million views (unverified)"), [])
        self.assertEqual(errs(GOOD_CLAIMS, coverage="- A reel got 5 million views [S2]"), [])

    def test_researched_minimums_idea05_approved_status(self):
        self.assertTrue(any("at least 5 claims" in x for x in errs(GOOD_CLAIMS.splitlines()[0])))
        e = errs(GOOD_CLAIMS, gates="IDEA-05")
        self.assertTrue(any("publication date" in x for x in e) and any("as of" in x for x in e))
        self.assertTrue(any("not ticked" in x for x in errs(GOOD_CLAIMS, status="APPROVED")))
        self.assertTrue(any("Status must be" in x for x in errs(GOOD_CLAIMS, status="DONE")))

    def test_angle_without_verified_fact_warns(self):
        c = swap(GOOD_CLAIMS, "S1:direct, S2:secondary | verified", "S2:secondary | single-source")
        _, w = K.check(brief(c))
        self.assertTrue(any("A1 has no verified fact" in x for x in w))


class RealBriefs(unittest.TestCase):
    """Regression: the two real briefs, as corrected on 2026-12-06."""
    MOON = ROOT / "outputs/briefs/2026-12-05_what-if-the-moon-disappeared/research_brief.md"
    KODAK = ROOT / "outputs/briefs/2026-12-05_why-kodak-collapsed/research_brief.md"

    def claims(self, path):
        text = path.read_text(encoding="utf-8")
        body = K.section(text, "## 3. Claims table")
        return {r[0]: r for r in K.table_rows(body, 6)}, text

    def test_both_pass_the_checker_with_no_errors(self):
        for p in (self.MOON, self.KODAK):
            self.assertEqual(K.check(p.read_text(encoding="utf-8"))[0], [], p.name)

    def test_no_source_is_opened_full_in_either_brief(self):
        for p in (self.MOON, self.KODAK):
            text = p.read_text(encoding="utf-8")
            access = [r[6] for r in K.table_rows(K.section(text, "## 9. Sources"), 10)]
            self.assertNotIn("opened-full", access)
            self.assertTrue(access)

    def test_kodak_s6_to_s12_downgraded(self):
        text = self.KODAK.read_text(encoding="utf-8")
        rows = {r[0]: r for r in K.table_rows(K.section(text, "## 9. Sources"), 10)}
        for i in range(6, 13):
            self.assertEqual(rows[f"S{i}"][6], "opened-partial")
            self.assertEqual(rows[f"S{i}"][7], "extract")

    def test_kodak_c8_c18_corrections(self):
        c, _ = self.claims(self.KODAK)
        self.assertEqual(c["C8"][4], "single-source")           # two secondaries, one origin
        self.assertIn("@sasson-account", c["C8"][3])
        self.assertEqual(c["C8b"][4], "single-source")          # patent not opened
        self.assertEqual(c["C18"][4], "single-source")          # launch year: secondary only
        self.assertEqual(c["C18b"][4], "verified")              # growth figure: the filing
        self.assertEqual(c["C6"][2], "interpretation")
        self.assertEqual((c["C6a"][4], c["C6b"][4]), ("verified", "verified"))

    def test_moon_c8_reflects_preliminary_abstract(self):
        c, text = self.claims(self.MOON)
        self.assertEqual(c["C8"][4], "single-source")
        rows = {r[0]: r for r in K.table_rows(K.section(text, "## 9. Sources"), 10)}
        self.assertEqual(rows["S11"][8], "primary-limited")
        self.assertEqual(rows["S7"][9], rows["S8"][9])          # same article, one origin

    def test_original_claims_and_sources_preserved(self):
        k, _ = self.claims(self.KODAK)
        m, _ = self.claims(self.MOON)
        self.assertTrue({f"C{i}" for i in range(1, 29)} <= set(k))
        self.assertTrue({f"C{i}" for i in range(1, 19)} <= set(m))
        for p, n in ((self.KODAK, 16), (self.MOON, 20)):
            rows = K.table_rows(K.section(p.read_text(encoding="utf-8"), "## 9. Sources"), 10)
            self.assertEqual(len(rows), n)


class Classification(unittest.TestCase):
    ROUTING = R.load_routing()

    def test_kodak_is_no_longer_defaulted_to_explainer(self):
        c = R.classify("why Kodak collapsed", self.ROUTING, "personal-creator")
        self.assertNotEqual(c["active"], ["explainer-how-it-works"])
        self.assertIn("business-case-study", c["active"])
        self.assertIn("story-narrative", c["active"])
        self.assertNotEqual(c["confidence"], "low")

    def test_several_plausible_types_are_kept_not_forced(self):
        c = R.classify("the rise and fall of Nokia", self.ROUTING, "personal-creator")
        self.assertGreaterEqual(len(c["active"]), 2)
        self.assertIn("Several types are plausible", c["reason"])

    def test_no_signal_is_flagged_low_confidence_with_override_hint(self):
        c = R.classify("tardigrades", self.ROUTING, "personal-creator")
        self.assertEqual(c["confidence"], "low")
        self.assertIn("--video-type", c["reason"])

    def test_creator_override_wins(self):
        c = R.classify("why Kodak collapsed", self.ROUTING, "personal-creator", override="myth-bust, explainer-how-it-works")
        self.assertEqual(c["active"], ["myth-bust", "explainer-how-it-works"])
        self.assertEqual(c["confidence"], "given")

    def test_creator_context_is_searched(self):
        c = R.classify("tardigrades", self.ROUTING, "personal-creator", context="a business case study")
        self.assertEqual(c["active"], ["business-case-study"])

    def test_inflected_keywords_and_no_false_substring_matches(self):
        self.assertEqual(R.kw_hits("Kodak collapsed", ["collapse"]), ["collapse"])
        self.assertEqual(R.kw_hits("they used it", ["use"]), ["use"])
        self.assertEqual(R.kw_hits("he gave aid", ["ai"]), [])

    def test_existing_classifications_unchanged(self):
        r = self.ROUTING
        self.assertEqual(R.classify("what if the moon disappeared", r, "ai-video")["active"], ["what-if-hypothetical"])
        self.assertEqual(R.classify("OpenAI announced a new model this week", r, "personal-creator")["active"], ["news-reaction"])

    def test_chooser_receives_corrected_classification(self):
        scored, excluded, active, why = CA.rank("why Kodak collapsed", "personal-creator", CA.load_approaches(), self.ROUTING)
        self.assertIn("business-case-study", active)
        self.assertEqual(scored[0]["approach"]["id"], "investigative")
        top = [s["approach"]["id"] for s in CA.pick_top(scored)]
        self.assertNotIn("demonstration-led", top)   # was offered when the topic defaulted to explainer
        for s in scored[:3]:
            self.assertTrue(any(t in s["reasons"][1] for t in ("business-case-study", "story-narrative")), s["reasons"])

    def test_chooser_and_retrieval_accept_override_and_context_on_the_command_line(self):
        out = Path(tempfile.mkdtemp()) / "o.json"
        rc = CA.main(["--topic", "why Kodak collapsed", "--account", "personal-creator", "--video-type", "myth-bust", "--json", "--out", str(out)])
        self.assertEqual(rc, 0)
        self.assertIn('"myth-bust"', out.read_text(encoding="utf-8"))
        self.assertEqual(R.main(["--topic", "x", "--account", "ai-video", "--task", "hooks", "--list", "--context", "hypothetical"]), 0)


class Scaffold(unittest.TestCase):
    def make(self, topic, account, **kw):
        tmp = tempfile.mkdtemp()
        rc = N.main(["--topic", topic, "--account", account, "--date", "2026-12-05", "--out-root", tmp] +
                    sum(([f"--{k}", v] for k, v in kw.items()), []))
        return rc, list(Path(tmp).glob("*/research_brief.md")), tmp

    def test_scaffold_passes_structure_check_and_is_draft(self):
        for topic, acct in (("what if the moon disappeared", "ai-video"), ("why Kodak collapsed", "personal-creator"),
                            ("how the brain forms a memory", "personal-creator")):
            rc, files, _ = self.make(topic, acct)
            self.assertEqual(rc, 0)
            text = files[0].read_text(encoding="utf-8")
            self.assertIn("Status: DRAFT", text)
            self.assertEqual(K.check(text)[0], [], topic)

    def test_scaffold_uses_the_new_source_and_claim_formats(self):
        _, files, _ = self.make("why Kodak collapsed", "personal-creator")
        text = files[0].read_text(encoding="utf-8")
        self.assertIn("| Access | Via | Type | Origin |", text)
        self.assertIn("S5:secondary@origin", text)
        self.assertIn("never opened-full", text)

    def test_kodak_scaffold_has_corrected_type_and_approaches(self):
        _, files, _ = self.make("why Kodak collapsed", "personal-creator")
        text = files[0].read_text(encoding="utf-8")
        self.assertIn("Video type: business-case-study, story-narrative", text)
        self.assertIn("(`investigative`)", text)

    def test_scaffold_override_and_context(self):
        _, files, _ = self.make("tardigrades", "personal-creator", **{"video-type": "myth-bust"})
        self.assertIn("Video type: myth-bust (confidence given", files[0].read_text(encoding="utf-8"))
        _, files, _ = self.make("tardigrades", "personal-creator", context="a business case study")
        self.assertIn("Video type: business-case-study", files[0].read_text(encoding="utf-8"))

    def test_scaffold_lists_cards_gates_and_candidate_approaches_for_news(self):
        _, files, _ = self.make("OpenAI announced a new model this week", "personal-creator")
        text = files[0].read_text(encoding="utf-8")
        self.assertIn("Triggered gates: IDEA-05", text)
        self.assertIn("IDEA-05 (triggered-gate)", text)
        self.assertIn("ETH-04 (always-on)", text)
        self.assertIn("candidates only, not chosen", text)
        self.assertIn("(`commentary`)", text)

    def test_news_scaffold_fails_researched_checks_until_dated(self):
        _, files, _ = self.make("OpenAI announced a new model this week", "personal-creator")
        text = files[0].read_text(encoding="utf-8").replace("Status: DRAFT", "Status: RESEARCHED")
        self.assertTrue(K.check(text)[0])

    def test_never_overwrites_and_slug(self):
        rc, _, tmp = self.make("same topic", "ai-video")
        rc2 = N.main(["--topic", "same topic", "--account", "ai-video", "--date", "2026-12-05", "--out-root", tmp])
        self.assertEqual((rc, rc2), (0, 1))
        self.assertEqual(N.slugify("Why Kodak collapsed?!"), "why-kodak-collapsed")


if __name__ == "__main__":
    unittest.main()
