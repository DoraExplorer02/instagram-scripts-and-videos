"""Pick the knowledge cards that matter for one task. No model call, no API key, standard library only.

Examples (run from the project root):
  .venv/Scripts/python -I scripts/retrieve.py --topic "what if the moon disappeared" --account ai-video --task hooks
  .venv/Scripts/python -I scripts/retrieve.py --topic "how Uber prices rides" --account personal-creator --task script --list
  add --json for machine output, --add ID to force a card in, --max N to change the cap, --out FILE to save.

How it works (rules live in knowledge/routing.json, cards in knowledge/cards/):
  1. Always-on ethics cards (ETH-01..06) are always included.
  2. The video type is inferred from topic words (or given with --video-type).
  3. A conditional ethics gate (e.g. IDEA-05) fires when its video type is detected OR its keywords appear in the topic.
     Triggered gates bypass ranking and the cap. If one is missing at the end, the run FAILS (exit code 2).
  4. Other cards must match the task's stages, and the video type (or be tagged "all"). They are ranked, then cut at the cap.
  5. The output says why each card was picked, and lists near-misses.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS_DIR = ROOT / "knowledge" / "cards"
ROUTING = ROOT / "knowledge" / "routing.json"

EVIDENCE_TIER = {  # tiebreak only; stronger observed/experimental evidence ranks a little higher
    "rule": 0.5, "observed-in-5-videos": 0.5, "reported-study": 0.45, "experimental": 0.45,
    "observed-in-3-4-videos": 0.4, "correlational": 0.35, "reviewed-evidence": 0.35,
    "framework-supported": 0.3, "single-video": 0.2, "authors-anecdote": 0.15,
    "proposal-untested": 0.1, "untested": 0.1,
}


class GateError(Exception):
    """A triggered or required ethics gate is missing from the selection."""


# ---------- loading ----------

def parse_list(value):
    value = value.strip()
    if not (value.startswith("[") and value.endswith("]")):
        return []
    return [x.strip().strip("\"'") for x in value[1:-1].split(",") if x.strip()]


def load_card(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: no front matter")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    card = {
        "id": fm.get("id", path.stem),
        "title": fm.get("title", ""),
        "type": fm.get("type", ""),
        "status": fm.get("status", ""),
        "evidence": fm.get("evidence_strength", ""),
        "stage": parse_list(fm.get("stage", "")),
        "video_types": parse_list(fm.get("video_types", "")),
        "topic_areas": parse_list(fm.get("topic_areas", "")),
        "always_on": fm.get("always_on", "false") == "true",
        "keywords": parse_list(fm.get("keywords", "")),
        "body": m.group(2).strip(),
        "path": str(path.relative_to(ROOT)).replace("\\", "/"),
    }
    card["words"] = len(card["body"].split())
    return card


def load_cards(cards_dir=CARDS_DIR):
    cards = {}
    for p in sorted(Path(cards_dir).glob("*.md")):
        if p.name == "INDEX.md":
            continue
        c = load_card(p)
        cards[c["id"]] = c
    return cards


def load_routing(path=ROUTING):
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ---------- matching ----------

def kw_hits(text, keywords):
    """Keywords found in text. Whole-word match, optional plural, case-insensitive."""
    text = text.lower()
    found = []
    for kw in keywords:
        k = kw.lower()
        suffixes = "s|es|ed|ing" + ("|d" if k.endswith("e") else "")  # collapse -> collapsed
        pat = r"(?<![a-z0-9])" + re.escape(k) + r"(?:" + suffixes + r")?(?![a-z0-9])"
        if re.search(pat, text):
            found.append(kw)
    return found


def classify(topic, routing, account, override=None, context=""):
    """Classify the video type. Several types can be plausible; the account default is used only as a last resort.

    Returns a dict: active (plausible types, best first), any_hit (every type with a hit), confidence
    ('given' | 'high' | 'medium' | 'low'), reason (plain text). `context` is the creator's own note about the
    Reel (e.g. "business case study") and is searched too. The topic alone feeds the card keywords."""
    if override:
        types = [t.strip() for t in override.split(",") if t.strip()]
        return {"active": types, "any_hit": list(types), "confidence": "given",
                "reason": f"given by the creator: {', '.join(types)}"}
    text = f"{topic} {context}".strip()
    hits = {t: list(h) for t, kws in routing["video_type_keywords"].items() if (h := kw_hits(text, kws))}
    # entity cue: a likely proper noun plus a "why / how did" style cue suggests a named company, person or event
    cues = kw_hits(topic, routing.get("entity_cue_words", []))
    words = topic.split()
    proper = [w for w in words[1:] if w[:1].isupper() and w.lower() not in {"i", "ai"}]
    if cues and proper:
        for t in ("business-case-study", "story-narrative"):
            hits.setdefault(t, []).append(f"named subject {proper[0]} with cue '{cues[0]}'")
    if not hits:
        default = routing["accounts"][account]["default_video_type"]
        return {"active": [default], "any_hit": [], "confidence": "low",
                "reason": f"no video-type signal in the topic or context; account default {default} used. "
                          f"Low confidence: other types may fit better, override with --video-type"}
    ranked = sorted(hits, key=lambda t: (-len(hits[t]), t))
    top = len(hits[ranked[0]])
    active = [t for t in ranked if len(hits[t]) >= max(1, top - 1)]
    detail = "; ".join(f"{t} ({', '.join(hits[t])})" for t in ranked)
    conf = "high" if len(active) == 1 and top >= 2 else ("medium" if len(active) <= 2 else "low")
    note = "" if len(active) == 1 else f" Several types are plausible ({', '.join(active)}); none is forced. Override with --video-type."
    return {"active": active, "any_hit": sorted(hits), "confidence": conf,
            "reason": "inferred from topic words: " + detail + "." + note}


def infer_video_types(topic, routing, account, override=None, context=""):
    """Return (active_types, any_hit_types, explanation). Wrapper kept for older callers."""
    c = classify(topic, routing, account, override, context)
    return c["active"], c["any_hit"], c["reason"]


def gate_trigger(card, topic, active_types, any_hit_types):
    """Why a conditional ethics gate fires, or None."""
    vt = set(card["video_types"]) - {"all"}
    matched = vt & (set(active_types) | set(any_hit_types))
    if matched:
        return "video type " + ", ".join(sorted(matched))
    kws = kw_hits(topic, card["keywords"])
    if kws:
        return "topic words: " + ", ".join(kws)
    return None


def score_card(card, topic, task_stages, active_types, preferred):
    """Return (score, reasons) or (None, why-not)."""
    stage_hit = [s for s in card["stage"] if s in task_stages]
    if not stage_hit:
        return None, "stage does not match this task"
    specific = [t for t in card["video_types"] if t != "all" and t in active_types]
    if not specific and "all" not in card["video_types"]:
        return None, "video type does not match (" + ", ".join(card["video_types"]) + ")"
    score, reasons = 0.0, []
    if specific:
        score += 3
        reasons.append("video type " + ", ".join(specific))
        if any(t in preferred for t in specific):
            score += 1
    else:
        score += 1
        reasons.append("applies to all video types")
    hits = kw_hits(topic, card["keywords"])
    if hits:
        score += 2 * min(len(hits), 3)
        reasons.append("topic words: " + ", ".join(hits))
    if card["stage"] and card["stage"][0] in task_stages:
        score += 1
    reasons.append("stage " + ", ".join(stage_hit))
    score += EVIDENCE_TIER.get(card["evidence"], 0)
    return score, reasons


# ---------- selection ----------

def select(topic, account, task, cards, routing, video_type=None, add=(), max_cards=None, context=""):
    if account not in routing["accounts"]:
        raise ValueError(f"unknown account '{account}'. Choose from: {', '.join(routing['accounts'])}")
    if task not in routing["tasks"]:
        raise ValueError(f"unknown task '{task}'. Choose from: {', '.join(routing['tasks'])}")
    cap = routing["max_cards_default"] if max_cards is None else max_cards
    task_stages = routing["tasks"][task]["stages"]
    preferred = routing["accounts"][account]["preferred_video_types"]
    active, any_hit, type_why = infer_video_types(topic, routing, account, video_type, context)
    classification = classify(topic, routing, account, video_type, context)

    selected = []  # dicts: card, group, reasons
    chosen_ids = set()

    # 1. always-on (and required list must all exist)
    missing_required = [i for i in routing["required_always_on"] if i not in cards]
    always = sorted((c for c in cards.values() if c["always_on"]), key=lambda x: x["id"])
    for c in always:
        selected.append({"card": c, "group": "always-on", "reasons": ["always-on ethics gate"]})
        chosen_ids.add(c["id"])

    # 2. triggered conditional gates
    triggered, not_triggered = [], []
    for c in sorted(cards.values(), key=lambda x: x["id"]):
        if c["type"] == "ethics-gate" and not c["always_on"]:
            why = gate_trigger(c, topic, active, any_hit)
            (triggered if why else not_triggered).append((c, why))
    for c, why in triggered:
        selected.append({"card": c, "group": "triggered-gate", "reasons": ["TRIGGERED: " + why]})
        chosen_ids.add(c["id"])

    # 3. ranked cards
    ranked, rejected = [], []
    for c in cards.values():
        if c["id"] in chosen_ids or c["type"] == "ethics-gate":
            continue
        s, r = score_card(c, topic, task_stages, active, preferred)
        if s is None:
            rejected.append((c, r))
        else:
            ranked.append((s, c, r))
    ranked.sort(key=lambda x: (-x[0], x[1]["id"]))
    for s, c, r in ranked[:cap]:
        selected.append({"card": c, "group": "ranked", "reasons": r, "score": round(s, 2)})
        chosen_ids.add(c["id"])
    near = [{"id": c["id"], "title": c["title"], "score": round(s, 2), "reasons": r} for s, c, r in ranked[cap:cap + 5]]

    # 4. manual adds
    for cid in add:
        if cid not in cards:
            raise ValueError(f"--add {cid}: no such card")
        if cid not in chosen_ids:
            selected.append({"card": cards[cid], "group": "manual", "reasons": ["added manually with --add"]})
            chosen_ids.add(cid)

    result = {
        "topic": topic, "account": account, "task": task,
        "role": routing["tasks"][task]["role"], "stages": task_stages,
        "video_types": active, "video_type_reason": type_why, "confidence": classification["confidence"], "cap": cap,
        "selected": selected, "near_misses": near,
        "gates_not_triggered": [{"id": c["id"], "title": c["title"]} for c, _ in not_triggered],
        "triggered_gate_ids": [c["id"] for c, _ in triggered],
        "missing_required": missing_required,
    }
    verify_gates(result)
    return result


def verify_gates(result):
    """Fail loudly if any required or triggered gate is not in the final selection."""
    ids = {s["card"]["id"] for s in result["selected"]}
    problems = [f"required always-on card {i} does not exist" for i in result["missing_required"]]
    problems += [f"triggered gate {i} is not in the selection" for i in result["triggered_gate_ids"] if i not in ids]
    if problems:
        raise GateError("ETHICS GATE CHECK FAILED: " + "; ".join(problems))


# ---------- output ----------

def render(result, bodies=True):
    n_ranked = sum(1 for s in result["selected"] if s["group"] == "ranked")
    words = sum(s["card"]["words"] for s in result["selected"])
    out = [f"# Retrieval: {result['task']} ({result['role']}) | account {result['account']}",
           f"Topic: {result['topic']}",
           f"Video type: {', '.join(result['video_types'])} | {result['video_type_reason']}",
           f"Stages searched: {', '.join(result['stages'])} | ranked-card cap: {result['cap']}",
           f"Selected {len(result['selected'])} cards ({n_ranked} ranked, {words} words). Gate check: passed.", ""]
    for s in result["selected"]:
        c = s["card"]
        out.append(f"- {c['id']} [{s['group']}] {c['title']} ({c['evidence']}, {c['words']} words) because: {'; '.join(s['reasons'])}")
    if result["gates_not_triggered"]:
        out += ["", "Conditional gates not triggered: " + ", ".join(g["id"] for g in result["gates_not_triggered"])]
    if result["near_misses"]:
        out += ["", "Near misses (ranked just below the cap; use --add ID to include):"]
        out += [f"- {n['id']} {n['title']} (score {n['score']})" for n in result["near_misses"]]
    if bodies:
        for s in result["selected"]:
            c = s["card"]
            out += ["", "---", f"## {c['id']}: {c['title']}", f"Status: {c['status']} | Evidence: {c['evidence']}", "", c["body"]]
    return "\n".join(out) + "\n"


def to_json(result):
    r = dict(result)
    r["selected"] = [{"id": s["card"]["id"], "title": s["card"]["title"], "group": s["group"], "reasons": s["reasons"],
                      "words": s["card"]["words"], "path": s["card"]["path"]} for s in result["selected"]]
    return json.dumps(r, indent=2, ensure_ascii=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Select knowledge cards for a task (keyword-based, no API key).")
    ap.add_argument("--topic", required=True)
    ap.add_argument("--account", required=True, help="ai-video or personal-creator")
    ap.add_argument("--task", required=True, help="strategy, direction, hooks, script, visuals or critique")
    ap.add_argument("--video-type", help="override the inferred type (comma-separated)")
    ap.add_argument("--context", default="", help="the creator's note about the Reel; also searched for video-type words")
    ap.add_argument("--add", action="append", default=[], metavar="ID", help="force a card in (repeatable)")
    ap.add_argument("--max", type=int, help="cap on ranked cards (gates ignore it)")
    ap.add_argument("--list", action="store_true", help="dry run: list the selection without card text")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out", help="write the output to this file")
    a = ap.parse_args(argv)
    try:
        res = select(a.topic, a.account, a.task, load_cards(), load_routing(), a.video_type, a.add, a.max, a.context)
    except GateError as e:
        print(str(e), file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    text = to_json(res) if a.json else render(res, bodies=not a.list)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        print(f"wrote {a.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
