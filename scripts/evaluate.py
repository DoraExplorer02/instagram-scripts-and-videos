"""Stage 4: critique a script against the rubric and log the scores to experiments/results.csv.

Examples:
  python scripts/evaluate.py outputs/final_scripts/2026-12-05_overthinking.md
  python scripts/evaluate.py outputs/final_scripts/x.md --from-json outputs/final_scripts/x.eval.json
"""
import argparse
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from common import (CRITERIA, ROOT, RUBRIC, ask_structured, doctrine, front_matter, now_iso,
                    read_results, rel, write_results)


class CriterionScore(BaseModel):
    score: int
    evidence: str
    fix: str


class Evaluation(BaseModel):
    hook: CriterionScore
    retention: CriterionScore
    pacing: CriterionScore
    originality: CriterionScore
    emotional_payoff: CriterionScore
    audience_relevance: CriterionScore
    rules_violations: list[str]
    unverified_claims: list[str]
    performance_direction_complete: bool
    verdict: Literal["ship", "revise", "reject"]
    top_fixes: list[str]


def critic_prompt(script_text):
    return f"""<rubric>
{RUBRIC.read_text(encoding="utf-8")}
</rubric>

<script>
{script_text}
</script>

Act as a demanding editor who wants this Reel to succeed. Score the script strictly against the
rubric's calibration, quoting the exact line behind every score. Check every rule in CONTENT_RULES.md
and every factual claim. Base the verdict on the rubric's verdict rules."""


def normalise(ev):
    for name in CRITERIA:
        crit = getattr(ev, name)
        crit.score = max(1, min(10, crit.score))
    overall = round(sum(getattr(ev, c).score for c in CRITERIA) / len(CRITERIA) * 10)
    lowest = min(getattr(ev, c).score for c in CRITERIA)
    if ev.verdict == "ship" and (ev.rules_violations or lowest < 6 or overall < 70
                                 or not ev.performance_direction_complete):
        ev.verdict = "revise"
    return overall


def render(script_path, ev, overall):
    out = [f"# Evaluation: {rel(script_path)}", "",
           f"- **Overall:** {overall}/100",
           f"- **Verdict:** {ev.verdict}",
           f"- **Rules:** {'pass' if not ev.rules_violations else 'FAIL'}",
           f"- **Performance direction complete:** {'yes' if ev.performance_direction_complete else 'no'}",
           f"- **Evaluated:** {now_iso()}", "",
           "| Criterion | Score | Evidence | Fix |", "|---|---|---|---|"]
    for name in CRITERIA:
        c = getattr(ev, name)
        cells = [x.replace("|", "/").replace("\n", " ") for x in (c.evidence, c.fix)]
        out.append(f"| {name.replace('_', ' ')} | {c.score} | {cells[0]} | {cells[1]} |")
    for title, items in (("Top fixes", ev.top_fixes), ("Rules violations", ev.rules_violations),
                         ("Claims to verify before filming", ev.unverified_claims)):
        out += ["", f"## {title}", ""] + ([f"- {i}" for i in items] or ["- None"])
    return "\n".join(out) + "\n"


def log(script_path, ev, overall):
    meta = front_matter(script_path)
    key = rel(script_path)
    rows = read_results()
    row = next((r for r in rows if r["script_file"] == key), None)
    if row is None:
        row = {"script_file": key, "created_at": now_iso()}
        rows.append(row)
    row.update({
        "topic": meta.get("topic", ""), "channel": meta.get("channel", ""),
        "formats": meta.get("formats", ""), "hook": meta.get("hook", ""),
        **{f"score_{c}": getattr(ev, c).score for c in CRITERIA},
        "overall": overall, "verdict": ev.verdict,
        "rules_pass": "yes" if not ev.rules_violations else "no",
    })
    write_results(rows)


def main():
    ap = argparse.ArgumentParser(description="Score a script and log it to experiments/results.csv.")
    ap.add_argument("script", help="path to a script .md")
    ap.add_argument("--from-json", help="log an evaluation already written in this JSON shape (no API call)")
    ap.add_argument("--no-log", action="store_true", help="don't write to experiments/results.csv")
    args = ap.parse_args()

    script_path = (ROOT / args.script) if not Path(args.script).is_absolute() else Path(args.script)
    if not script_path.is_file():
        raise SystemExit(f"Script not found: {args.script}")

    if args.from_json:
        ev = Evaluation.model_validate(json.loads(Path(args.from_json).read_text(encoding="utf-8")))
    else:
        ev = ask_structured(doctrine(), critic_prompt(script_path.read_text(encoding="utf-8")), Evaluation)

    overall = normalise(ev)
    report = script_path.with_suffix(".eval.md")
    report.write_text(render(script_path, ev, overall), encoding="utf-8")
    if not args.no_log:
        log(script_path, ev, overall)
    print(f"{overall}/100, {ev.verdict}. Report: {rel(report)}")


if __name__ == "__main__":
    main()
