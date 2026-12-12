"""Propose two or three creative approaches for a topic. No model call, no API key, standard library only.

Examples (run from the project root):
  .venv/Scripts/python -I scripts/choose_approach.py --topic "what if the moon disappeared" --account ai-video
  .venv/Scripts/python -I scripts/choose_approach.py --topic "why a startup failed" --account personal-creator --no-camera
  .venv/Scripts/python -I scripts/choose_approach.py --topic "..." --account ... --blend investigative,hybrid-talking-head-broll

The library is knowledge/creative/approaches/*.md. Each file describes one approach across narrative structure,
tone, visual presentation, camera, editing and sound, with strengths and limitations. The chooser ranks them,
keeps the top picks different from each other, shows how they could combine, and prints a PROPOSAL.
Nothing is approved until the creator says so. The creator can exclude, prefer, force, blend, or bring their own idea.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import retrieve as R  # reuses video-type inference, keyword matching and card retrieval

ROOT = R.ROOT
APPROACH_DIR = ROOT / "knowledge" / "creative" / "approaches"
LOAD_ORDER = {"low": 0, "medium": 1, "high": 2}
DIMENSIONS = [("Structure", "Narrative structure"), ("Tone", "Tone and delivery"),
              ("Visual presentation", "Visual presentation"), ("Camera", "Camera treatment"),
              ("Editing", "Editing"), ("Sound", "Sound design")]
ACCOUNT_LABELS = {"ai-video": "ai-video", "personal-creator": "personal-creator"}


# ---------- loading ----------

def load_approach(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: no front matter")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    sections, cur = {}, None
    for line in m.group(2).splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            sections[cur] = []
        elif cur is not None:
            sections[cur].append(line)
    sections = {k: "\n".join(v).strip() for k, v in sections.items()}
    return {
        "id": fm["id"], "name": fm["name"], "family": fm["family"],
        "fit": {"ai-video": int(fm["account_fit_ai_video"]), "personal-creator": int(fm["account_fit_personal_creator"])},
        "video_types": R.parse_list(fm.get("video_types", "")),
        "keywords": R.parse_list(fm.get("keywords", "")),
        "needs": R.parse_list(fm.get("needs", "")),
        "load": fm.get("production_load", "medium"),
        "pairs_with": R.parse_list(fm.get("pairs_with", "")),
        "conflicts_with": R.parse_list(fm.get("conflicts_with", "")),
        "cards": R.parse_list(fm.get("cards", "")),
        "formats": R.parse_list(fm.get("formats", "")),
        "sections": sections, "path": str(path.relative_to(ROOT)).replace("\\", "/"),
    }


def load_approaches(directory=APPROACH_DIR):
    out = {}
    for p in sorted(Path(directory).glob("*.md")):
        a = load_approach(p)
        out[a["id"]] = a
    return out


def for_account(text, account):
    """Keep lines that apply to this account: unprefixed lines, 'both:' lines and this account's lines."""
    other = [k for k in ACCOUNT_LABELS if k != account]
    kept, saw_prefix = [], False
    for line in text.splitlines():
        m = re.match(r"- (ai-video|personal-creator|both):\s*(.*)", line)
        if not m:
            kept.append(line)
            continue
        saw_prefix = True
        if m.group(1) in (account, "both"):
            kept.append("- " + m.group(2))
    body = "\n".join(kept).strip()
    if saw_prefix and not body:
        body = f"(no guidance written for {account})"
    return body


# ---------- ranking ----------

def rank(topic, account, approaches, routing, video_type=None, exclude=(), prefer=(), force=(),
         no_camera=False, max_load=None, available=None, context=""):
    active, any_hit, type_why = R.infer_video_types(topic, routing, account, video_type, context)
    types = set(active) | set(any_hit)
    scored, excluded = [], []
    for a in approaches.values():
        why_not = None
        if a["id"] in exclude:
            why_not = "excluded by the creator"
        elif a["fit"][account] == 0 and a["id"] not in force:
            why_not = f"not suited to {account} (its profile assumes something this account does not have)"
        elif no_camera and "creator-camera" in a["needs"] and a["id"] not in force:
            why_not = "needs the creator on camera and --no-camera was given"
        elif max_load and LOAD_ORDER[a["load"]] > LOAD_ORDER[max_load] and a["id"] not in force:
            why_not = f"production load {a['load']} is above the allowed {max_load}"
        if why_not:
            excluded.append({"id": a["id"], "name": a["name"], "why": why_not})
            continue
        score, reasons = 0.0, []
        fit = a["fit"][account]
        score += 1.5 * fit
        reasons.append(f"account fit {fit}/3 for {account}")
        matched = sorted(set(a["video_types"]) & types)
        if matched:
            score += 3
            reasons.append("video type " + ", ".join(matched))
        hits = R.kw_hits(topic, a["keywords"])
        if hits:
            score += 2 * min(len(hits), 3)
            reasons.append("topic words: " + ", ".join(hits))
        if a["id"] in prefer:
            score += 20  # a creator preference always outranks computed fit
            reasons.append("preferred by the creator")
        if a["id"] in force and a["fit"][account] == 0:
            reasons.append("forced by the creator despite low account fit")
        weak = not matched and not hits
        scored.append({"approach": a, "score": round(score, 2), "reasons": reasons, "weak": weak})
    scored.sort(key=lambda s: (-s["score"], s["approach"]["id"]))
    return scored, excluded, active, type_why


def pick_top(scored, n=3):
    """Top n by score. A candidate from an already-picked visual family is skipped unless it is within
    1 point of that family's pick, so the options are real alternatives but a strong near-tie is not hidden."""
    picked, family_score = [], {}
    for s in scored:
        if len(picked) == n:
            break
        fam = s["approach"]["family"]
        if fam in family_score and s["score"] < family_score[fam] - 1.0:
            continue
        picked.append(s)
        family_score.setdefault(fam, s["score"])
    for s in scored:
        if len(picked) == n:
            break
        if s not in picked:
            picked.append(s)
    return sorted(picked, key=lambda s: (-s["score"], s["approach"]["id"]))


def combine_note(a, b):
    if b["id"] in a["conflicts_with"] or a["id"] in b["conflicts_with"]:
        return "conflict: these pull in different directions; choose one as the base"
    if b["id"] in a["pairs_with"] or a["id"] in b["pairs_with"]:
        return "combines well: take structure and tone from one, visual treatment from the other"
    return "possible but not a known pairing: try it only if the creator wants it (untested)"


def blend(approaches, ids, account):
    chosen = [approaches[i] for i in ids]
    notes = [f"{a['name']} + {b['name']}: {combine_note(a, b)}"
             for i, a in enumerate(chosen) for b in chosen[i + 1:]]
    return chosen, notes


def availability_notes(a, available):
    if not a["needs"]:
        return []
    if available is None:
        return [f"needs {', '.join(a['needs'])} (not confirmed with the creator)"]
    missing = [n for n in a["needs"] if n not in available]
    return [f"needs {', '.join(missing)}: not in the declared available setup"] if missing else []


# ---------- output ----------

def render_option(s, account, letter, available):
    a = s["approach"]
    out = [f"### Option {letter}: {a['name']} (`{a['id']}`)", "",
           f"**Why it suits this topic:** {'; '.join(s['reasons'])}."]
    if s["weak"]:
        out.append("**Weak match:** no video-type or topic-word signal. Chosen on account fit only. Consider your own idea.")
    out.append("")
    for key, label in DIMENSIONS:
        out += [f"**{label}**", for_account(a["sections"].get(key, "(not written)"), account), ""]
    out += ["**Strengths**", a["sections"].get("Strengths", ""), "",
            "**Limitations**", a["sections"].get("Limitations", ""), "",
            f"**Production load:** {a['load']}. " + " ".join(availability_notes(a, available)),
            f"**Evidence status:** {a['sections'].get('Evidence', '')}",
            f"**Related formats (library numbers):** {', '.join(a['formats'])} | **Cards:** {', '.join(a['cards'])}", ""]
    return out


def render(topic, account, top, excluded, active, type_why, approaches, retrieval, tone=None, available=None):
    out = [f"# Creative direction PROPOSAL", "",
           f"Topic: {topic}", f"Account: {account}",
           f"Video type: {', '.join(active)} ({type_why})",
           f"Tone override from creator: {tone}" if tone else "Tone: proposed per option below; the creator can replace it.",
           "", "**Status: PROPOSED. Not approved.** Every option below is a recommendation, not a measured winner. "
           "No approach is shown to cause views.", ""]
    for i, s in enumerate(top):
        out += render_option(s, account, "ABC"[i], available)
    if len(top) > 1:
        out += ["### How the options combine", ""]
        for i, s in enumerate(top):
            for t in top[i + 1:]:
                out.append(f"- {s['approach']['name']} + {t['approach']['name']}: {combine_note(s['approach'], t['approach'])}")
        out.append("")
    if excluded:
        out += ["### Not offered", ""] + [f"- {e['name']}: {e['why']}" for e in excluded] + [""]
    out += ["### Knowledge to load for the next stage (from retrieval, task `direction`)", "",
            ", ".join(f"{s['card']['id']}" + (" [gate]" if s["group"] != "ranked" else "") for s in retrieval["selected"]),
            ("Triggered conditional gates: " + ", ".join(retrieval["triggered_gate_ids"])) if retrieval["triggered_gate_ids"] else "Triggered conditional gates: none", "",
            "### Creator decision (nothing proceeds until this is filled in)", "",
            "- [ ] Approve option A / B / C as written",
            "- [ ] Blend: take ____ from one option and ____ from another",
            "- [ ] Change: tone ____ / visual treatment ____ / length ____",
            "- [ ] Use my own idea or footage: ____",
            "- [ ] None of these: propose again, excluding ____", ""]
    return "\n".join(out)


def to_json(topic, account, top, excluded, active, retrieval):
    return json.dumps({
        "topic": topic, "account": account, "video_types": active, "status": "PROPOSED, not approved",
        "options": [{"id": s["approach"]["id"], "score": s["score"], "reasons": s["reasons"], "weak": s["weak"],
                     "family": s["approach"]["family"], "load": s["approach"]["load"]} for s in top],
        "excluded": excluded, "card_ids": [x["card"]["id"] for x in retrieval["selected"]],
        "triggered_gates": retrieval["triggered_gate_ids"]}, indent=2)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Propose creative approaches for a topic and account (no API key).")
    ap.add_argument("--topic", required=True)
    ap.add_argument("--account", required=True, choices=["ai-video", "personal-creator"])
    ap.add_argument("--video-type", help="override the inferred type (comma-separated)")
    ap.add_argument("--context", default="", help="the creator's note about the Reel; also searched for video-type words")
    ap.add_argument("-n", type=int, default=3, help="number of options (2 or 3)")
    ap.add_argument("--exclude", action="append", default=[], metavar="ID")
    ap.add_argument("--prefer", action="append", default=[], metavar="ID")
    ap.add_argument("--force", action="append", default=[], metavar="ID", help="offer even if the account fit is 0")
    ap.add_argument("--no-camera", action="store_true", help="the creator cannot or will not be on camera")
    ap.add_argument("--max-load", choices=list(LOAD_ORDER))
    ap.add_argument("--available", help="comma-separated capabilities you have, e.g. creator-camera,graphics-tools")
    ap.add_argument("--tone", help="creator's own tone; shown as an override")
    ap.add_argument("--blend", help="two or three approach ids, comma-separated: show how they combine")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    approaches, routing = load_approaches(), R.load_routing()
    unknown = [i for i in a.exclude + a.prefer + a.force + (a.blend.split(",") if a.blend else []) if i not in approaches]
    if unknown:
        print(f"error: unknown approach id(s): {', '.join(unknown)}", file=sys.stderr)
        return 1
    available = [x.strip() for x in a.available.split(",")] if a.available else None
    try:
        retrieval = R.select(a.topic, a.account, "direction", R.load_cards(), routing, a.video_type, context=a.context)
    except R.GateError as e:
        print(str(e), file=sys.stderr)
        return 2
    scored, excluded, active, type_why = rank(a.topic, a.account, approaches, routing, a.video_type, a.exclude,
                                               a.prefer, a.force, a.no_camera, a.max_load, available, a.context)
    if not scored:
        print("No approach fits these constraints. Loosen --no-camera/--max-load/--exclude, or bring your own idea.", file=sys.stderr)
        return 3
    top = pick_top(scored, max(2, min(3, a.n)))
    if a.blend:
        chosen, notes = blend(approaches, a.blend.split(","), a.account)
        text = "\n".join([f"# Blend: {' + '.join(c['name'] for c in chosen)} ({a.account})", ""] + [f"- {n}" for n in notes] + [""]
                         + sum(([f"## {c['name']}"] + sum(([f"**{lbl}**", for_account(c['sections'].get(k, ''), a.account), ""]
                                                         for k, lbl in DIMENSIONS), []) for c in chosen), [])
                         + ["Status: PROPOSED. The creator chooses which dimension comes from which approach."])
    else:
        text = to_json(a.topic, a.account, top, excluded, active, retrieval) if a.json else \
            render(a.topic, a.account, top, excluded, active, type_why, approaches, retrieval, a.tone, available)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        print(f"wrote {a.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
