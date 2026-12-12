"""Scaffold a research brief for a topic. No model call, standard library only.

  .venv/Scripts/python -I scripts/new_brief.py --topic "why Kodak collapsed" --account personal-creator [--context "notes"]

Creates outputs/briefs/<date>_<slug>/research_brief.md with: context, the knowledge cards retrieval selected (task
`strategy`, including triggered ethics gates), the creative approaches the chooser proposes (candidates, not chosen),
suggested research questions, and empty tables to fill. The research itself is done by the `researcher` agent following
knowledge/research/RESEARCH_PROTOCOL.md; then run scripts/check_brief.py on the result. It never overwrites a brief.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import retrieve as R
import choose_approach as C

ROOT = R.ROOT
BRIEFS = ROOT / "outputs" / "briefs"

QUESTIONS = {
    "explainer-how-it-works": ["What is the mechanism, step by step, in plain terms?", "What do most people get wrong about it?",
                               "Which numbers can be given a human-scale comparison, and where does each come from?", "What is still not understood?"],
    "what-if-hypothetical": ["What real physics, history or data governs the scenario?", "What happens first, and what follows from it? Who has modelled this?",
                             "Which parts of the story are established and which are imagination?", "What would experts dispute?"],
    "story-narrative": ["What actually happened, in order, with dates?", "Who were the people involved and what did each know at the time?",
                        "What do primary records say versus later retellings?", "What is disputed or unknown?"],
    "business-case-study": ["What are the verified numbers (revenue, dates, decisions), from filings or primary reports?", "What decision or mechanism explains the outcome, and who argues otherwise?",
                            "What would a fair critic say?", "What is the lesson, and what evidence limits it?"],
    "myth-bust": ["What exactly is the myth, and where did it come from?", "What does the best evidence say?", "Is there a kernel of truth?", "Who still defends the myth, and why?"],
    "news-reaction": ["What exactly was announced, by whom, on what date, in the original source?", "What do independent sources confirm or dispute?",
                      "What is not yet known?", "What claims in coverage trace back to a single origin?"],
    "data-reveal": ["What is the figure, from which dataset, for which period?", "How was it measured and what are its limits?", "What comparison makes it graspable?", "What would change the number?"],
    "tutorial": ["What are the steps, and do they work as stated (tested or documented)?", "What commonly goes wrong?", "What does the viewer need beforehand?", "What are the safety or accuracy caveats?"],
}


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "topic"


def build(topic, account, context, video_type, today):
    routing, cards, approaches = R.load_routing(), R.load_cards(), C.load_approaches()
    ret = R.select(topic, account, "strategy", cards, routing, video_type, context=context)
    scored, excluded, active, type_why = C.rank(topic, account, approaches, routing, video_type, context=context)
    cl = R.classify(topic, routing, account, video_type, context)
    top = C.pick_top(scored, 3)
    gates = ret["triggered_gate_ids"]
    qs = []
    for t in active:
        qs += QUESTIONS.get(t, [])
    qs = list(dict.fromkeys(qs))[:6]
    L = [f"# Research brief: {topic}", "",
         "Status: DRAFT", "",
         "*Status values: DRAFT (scaffold) → RESEARCHED (filled, checked) → APPROVED (creator signed off). Follow `knowledge/research/RESEARCH_PROTOCOL.md`. This is a research brief, not a script.*", "",
         "## 0. Context", "",
         f"- Topic: {topic}", f"- Account: {account}", f"- Video type: {', '.join(active)} (confidence {cl['confidence']}; {type_why}) Override with --video-type if wrong.",
         f"- Creative context from the creator: {context or 'none given'}",
         f"- Date scaffolded: {today}",
         f"- Triggered gates: {', '.join(gates) if gates else 'none'}",
         "- Researcher and tools: *(who or what researched this, and with which tools, e.g. web search and page fetch)*",
         "- Not accessed: *(paywalls, login walls, Instagram, anything the researcher could not open)*", "",
         "## 1. Knowledge loaded", "",
         "Selected by `retrieve.py` for task `strategy`. Read these cards before choosing an angle.", ""]
    for s in ret["selected"]:
        c = s["card"]
        L.append(f"- {c['id']} ({s['group']}): {c['title']} [{c['evidence']}]")
    L += ["", "Creative approaches the chooser proposes (**candidates only, not chosen**; the creator decides in Phase 5):", ""]
    for i, s in enumerate(top):
        a = s["approach"]
        L.append(f"- {a['name']} (`{a['id']}`): {'; '.join(s['reasons'])}{' [weak match]' if s['weak'] else ''}")
    L += ["", "## 2. Central question and research questions", "",
          "Central question: *(one sentence the Reel will answer)*", "", "Suggested starting questions (edit freely, aim for 3 to 8):", ""]
    L += [f"- RQ{i+1}. {q}" for i, q in enumerate(qs)]
    L += ["", "## 3. Claims table", "",
          "*Class: fact, interpretation, hypothesis, source-opinion. Sources: `S1:direct, S5:secondary@origin`, or `needs source`. Roles: direct (primary source covering the whole claim), secondary (a secondary report covering the whole claim), indirect (reports someone else's account or cites the original), basis (evidence an interpretation reasons from), unread (cited original that was not opened), and direct-part or secondary-part (covers only part: split the claim). `@origin` overrides a source's Origin when it repeats another's account. Status: verified, single-source, disputed, needs source, reasoned, untested. `verified` needs one opened direct primary source covering the whole claim, or two secondary sources with different origins; abstracts (primary-limited), indirect reports and repeated accounts never verify.*", "",
          "| ID | Claim | Class | Sources | Status | Notes |", "|---|---|---|---|---|---|", "",
          "## 4. Findings by evidence class", "", "*Claim IDs only; each must match its class in the table.*", "",
          "### 4a. Facts", "- ", "", "### 4b. Interpretations", "- ", "", "### 4c. Hypotheses (creative or untested)", "- ", "", "### 4d. Source-opinions (recorded as their holders' views, not our findings)", "- ", "",
          "## 5. Angles", "",
          "*At least three, our proposals. Each: name, what the viewer should understand or feel, claims it depends on (C-ids), why it is interesting, main risk.*", "",
          "- A1. ", "", "## 6. Counterarguments and complications", "",
          "*Strongest honest objection, common misconception, who disagrees. Source each, or write `needs source`. If none found, say what was checked.*", "", "- ", "",
          "## 7. Knowledge gaps", "", "*Unknown, disputed, or not checked, and what would resolve each.*", "", "- ", "",
          "## 8. Existing coverage", "",
          "*What already exists on this topic, labelled by what you accessed. No view or follower numbers unless sourced (add the S-id on the same line) or marked unverified. Write `not researched` if skipped.*", "", "- ", "",
          "## 9. Sources", "",
          "*Access: opened-full (the complete original read raw), opened-partial, snippet-only, not-opened. Via: raw, extract (a model-generated summary of the page: never opened-full), snippet, none. Type: primary, primary-limited (abstract, preprint, conference abstract, press release), secondary, tertiary. Origin: a short slug for the underlying account (two sources repeating one account share an Origin). Published: date, or `undated`.*", "",
          "| ID | Title | Publisher | URL or file | Published | Accessed | Access | Via | Type | Origin |", "|---|---|---|---|---|---|---|---|---|---|", "",
          "## 10. Handoff to the creative stage", "",
          "- Must-keep claims (C-ids): ", "- Claims to avoid and why: ", "- Decisions for the creator: ",
          "- Approaches that fit these findings, and why: *(from the candidates in section 1)*",
          "- Simplest production version that would still work: ", "",
          "## 11. Creator approval", "", "- [ ] Reviewed and approved by the creator (change Status to APPROVED). Notes:", ""]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Scaffold a research brief.")
    ap.add_argument("--topic", required=True)
    ap.add_argument("--account", required=True, choices=["ai-video", "personal-creator"])
    ap.add_argument("--context", default="")
    ap.add_argument("--video-type")
    ap.add_argument("--date", help="override the date (YYYY-MM-DD), for tests")
    ap.add_argument("--out-root", help="override outputs/briefs, for tests")
    a = ap.parse_args(argv)
    today = a.date or datetime.date.today().isoformat()
    folder = Path(a.out_root or BRIEFS) / f"{today}_{slugify(a.topic)}"
    target = folder / "research_brief.md"
    if target.exists():
        print(f"error: {target} already exists; not overwriting. Pick another topic wording or move the old brief.", file=sys.stderr)
        return 1
    try:
        text = build(a.topic, a.account, a.context, a.video_type, today)
    except R.GateError as e:
        print(str(e), file=sys.stderr)
        return 2
    folder.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
