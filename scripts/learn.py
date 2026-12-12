"""Stage 5: performance learning. Log real Reel results, then distill what works for this audience.

Examples:
  python scripts/learn.py record outputs/final_scripts/2026-12-05_overthinking.md \
      --url https://www.instagram.com/reel/XXXX/ --views 48200 --likes 3100 --comments 140 --shares 920 --saves 1400
  python scripts/learn.py distill
"""
import argparse
import json
import shutil
from collections import defaultdict
from pathlib import Path
from statistics import mean

from pydantic import BaseModel

from common import (CRITERIA, DATASETS, INSIGHTS, ROOT, ask_structured, doctrine, front_matter,
                    now_iso, read_results, rel, slugify, write_results)

METRIC_FIELDS = ("posted_url", "posted_at", "views", "likes", "comments", "shares", "saves",
                 "avg_watch_time_s", "followers_gained")
MIN_REELS = 3


class Insights(BaseModel):
    summary: str
    what_works: list[str]
    what_doesnt: list[str]
    critic_calibration: str
    rules_for_next_scripts: list[str]
    experiments_to_try: list[str]
    confidence: str


def number(value):
    try:
        return float(str(value).replace(",", "").strip())
    except ValueError:
        return None


def ranks(values):
    order = sorted(range(len(values)), key=values.__getitem__)
    result = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            result[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return result


def spearman(xs, ys):
    if len(xs) < 3:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = mean(rx), mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 2) if den else None


def record(args):
    script = ROOT / args.script if not Path(args.script).is_absolute() else Path(args.script)
    if not script.is_file():
        raise SystemExit(f"Script not found: {args.script}")
    key = rel(script)
    rows = read_results()
    row = next((r for r in rows if r["script_file"] == key), None)
    if row is None:
        meta = front_matter(script)
        row = {"script_file": key, "created_at": now_iso(), "topic": meta.get("topic", ""),
               "channel": meta.get("channel", ""), "formats": meta.get("formats", ""), "hook": meta.get("hook", "")}
        rows.append(row)
        print("note: this script was never evaluated, so learn.py can't compare its predicted score.")
    given = {f: getattr(args, f) for f in METRIC_FIELDS if getattr(args, f) is not None}
    row.update(given, metrics_collected_at=now_iso())
    write_results(rows)

    record_dir = DATASETS / "own_content" / slugify(script.stem)
    record_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(script, record_dir / "script.md")
    (record_dir / "metrics.json").write_text(json.dumps({**given, "collected_at": row["metrics_collected_at"]}, indent=2),
                                             encoding="utf-8")
    print(f"Logged results for {key} and saved a copy to {rel(record_dir)}")


def stats(rows):
    views = [number(r["views"]) for r in rows]
    lines = ["| Script | Format(s) | Predicted | Views | Share rate | Save rate | Comment rate |",
             "|---|---|---|---|---|---|---|"]
    for r, v in zip(rows, views):
        rate = lambda field: f"{number(r[field]) / v:.2%}" if v and number(r[field]) is not None else "n/a"
        lines.append(f"| {r['script_file']} | {r['formats'] or 'n/a'} | {r['overall'] or 'n/a'} | {int(v):,} | "
                     f"{rate('shares')} | {rate('saves')} | {rate('comments')} |")

    scored = [(number(r["overall"]), v) for r, v in zip(rows, views) if number(r["overall"]) is not None]
    rho = spearman([s for s, _ in scored], [v for _, v in scored])
    lines += ["", f"Rank correlation between the critic's overall score and views: "
                  f"{rho if rho is not None else 'not enough scored Reels'} (n={len(scored)})."]
    for crit in CRITERIA:
        pairs = [(number(r[f'score_{crit}']), v) for r, v in zip(rows, views) if number(r[f'score_{crit}']) is not None]
        rho = spearman([s for s, _ in pairs], [v for _, v in pairs])
        if rho is not None:
            lines.append(f"- {crit.replace('_', ' ')} vs views: {rho}")

    by_format = defaultdict(list)
    for r, v in zip(rows, views):
        for f in filter(None, (x.strip() for x in r["formats"].split(","))):
            by_format[f].append(v)
    if by_format:
        lines += ["", "| Format | Reels | Mean views |", "|---|---|---|"]
        lines += [f"| {f} | {len(vs)} | {int(mean(vs)):,} |"
                  for f, vs in sorted(by_format.items(), key=lambda kv: -mean(kv[1]))]
    return "\n".join(lines)


def distill(args):
    rows = [r for r in read_results() if number(r.get("views")) is not None]
    if len(rows) < args.min:
        raise SystemExit(f"Only {len(rows)} Reel(s) have real views logged. Record at least {args.min} "
                         f"with `learn.py record` before distilling.")
    rows.sort(key=lambda r: -number(r["views"]))
    table = stats(rows)
    picks = rows[:3] + [r for r in rows[-3:] if r not in rows[:3]]
    scripts = "\n\n".join(f'<script file="{r["script_file"]}" views="{r["views"]}">\n'
                          f'{(ROOT / r["script_file"]).read_text(encoding="utf-8")}\n</script>'
                          for r in picks if (ROOT / r["script_file"]).exists())
    previous = INSIGHTS.read_text(encoding="utf-8") if INSIGHTS.exists() else "None yet."

    prompt = f"""<results_table>
{table}
</results_table>

<top_and_bottom_scripts>
{scripts}
</top_and_bottom_scripts>

<previous_insights>
{previous}
</previous_insights>

These are the creator's own posted Reels with their real results. Work out what is working for this
audience and what isn't: hooks, formats, topics, pacing, payoffs. Compare the critic's predicted scores
with the real results and say where the critic is miscalibrated. Turn that into concrete rules for the
next scripts and a few experiments worth running. Use only numbers that appear in the results table.
With n={len(rows)}, treat patterns as tentative and say how confident each one is. Keep earlier
insights that still hold, and drop any the new data contradicts."""

    ins = ask_structured(doctrine(), prompt, Insights)
    bullets = lambda items: [f"- {i}" for i in items] or ["- None"]
    text = "\n".join([
        "# Performance insights", "",
        f"Distilled {now_iso()} from {len(rows)} posted Reels by `scripts/learn.py distill`. "
        "Every generation and evaluation reads this file.", "",
        "## Summary", "", ins.summary, "",
        "## What works for this audience", "", *bullets(ins.what_works), "",
        "## What doesn't", "", *bullets(ins.what_doesnt), "",
        "## Rules for the next scripts", "", *bullets(ins.rules_for_next_scripts), "",
        "## Experiments to try", "", *bullets(ins.experiments_to_try), "",
        "## Critic calibration", "", ins.critic_calibration, "",
        "## Confidence", "", ins.confidence, "",
        "## Data", "", table, ""])
    INSIGHTS.write_text(text, encoding="utf-8")
    print(f"Updated {rel(INSIGHTS)}")


def main():
    ap = argparse.ArgumentParser(description="Log real Reel results and learn from them.")
    sub = ap.add_subparsers(dest="command", required=True)

    rec = sub.add_parser("record", help="log a posted Reel's real numbers")
    rec.add_argument("script", help="the script .md the Reel was filmed from")
    rec.add_argument("--url", dest="posted_url")
    for f in METRIC_FIELDS[1:]:
        rec.add_argument(f"--{f.replace('_', '-')}", dest=f)

    dis = sub.add_parser("distill", help="update knowledge_base/performance_insights.md from logged results")
    dis.add_argument("--min", type=int, default=MIN_REELS, help=f"minimum Reels with views (default {MIN_REELS})")

    args = ap.parse_args()
    if args.command == "record":
        record(args)
    else:
        distill(args)


if __name__ == "__main__":
    main()
