"""Creative direction and approval workflow (Phase 5). Standard library only, no model call.

  python -I scripts/direction.py propose --brief <research_brief.md | its folder> [--allow-unapproved-brief]
  python -I scripts/direction.py show   <folder>
  python -I scripts/direction.py decide <folder> <action> [value] [--note "..."]
  python -I scripts/direction.py check  <folder>
  python -I scripts/direction.py gate   <folder>       # exit 0 only if the CURRENT direction is approved

Actions for `decide` (every one is recorded verbatim, in order, and never overwritten):
  set-angle A2 | set-angle "your own angle" [--claims C1,C4]     set-approach investigative,hybrid-talking-head-broll
  blend-approaches a,b      original-treatment "name: what it is"  set-tone "..."   set-visual "..."
  set-structure "..."       set-narration "..."                    set-platform instagram-reels|youtube-shorts|youtube-long [--also ...]
  set-duration "45-60 s"    set-complexity minimal|moderate|elaborate   simpler   more-elaborate
  add-idea "your idea"      accept-unapproved-brief                approve [--acknowledge]   revoke-approval   note "..."

State lives in <folder>/direction.json (the decisions log is the source of truth); direction.md is rendered from it.
The effective direction is always derived from: the research brief + the proposal's starting selections + your decisions.
Approval is valid only for the exact direction you approved: any later change voids it, and `gate` fails.
Nothing here writes a script. Recommendations are not rules, and an evidence label never says a technique caused views.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief as K
import choose_approach as C
import retrieve as R

ROOT = R.ROOT
PLATFORMS = ["instagram-reels", "youtube-shorts", "youtube-long"]
LEVELS = ["minimal", "moderate", "elaborate"]
LOAD_TO_LEVEL = {"low": 0, "medium": 1, "high": 2}
LABELS = {"evidence-backed", "creative-hypothesis", "our-reasoning", "creator-decision"}
MAJOR_FIELDS = ["angle", "audience", "takeaway", "approach", "structure", "tone", "narration", "visual", "requirements",
                "platform", "duration", "complexity", "why_appropriate"]
FIELD_STAGES = {"angle": ["ideation"], "audience": ["ideation"], "takeaway": ["ideation"], "approach": ["structure", "explanation"],
                "structure": ["structure", "explanation"], "tone": ["delivery", "ethics"], "narration": ["delivery"],
                "visual": ["visual", "explanation"], "requirements": ["visual", "delivery"], "platform": ["ideation"],
                "duration": ["ideation", "structure"], "complexity": ["visual", "ideation"], "why_appropriate": ["ideation", "ethics"]}
SUPPORT_VALUE = {("fact", "verified"): 3, ("fact", "single-source"): 1, ("fact", "disputed"): -1, ("fact", "needs source"): -3,
                 ("interpretation", "reasoned"): 1, ("interpretation", "disputed"): -1, ("interpretation", "single-source"): 1,
                 ("source-opinion", "single-source"): 1, ("source-opinion", "disputed"): -1, ("hypothesis", "untested"): 0}
POPULARITY_AS_PROOF = re.compile(r"(went viral because|viral because|proven to (work|go viral)|views? (prove|show|confirm)s? that|"
                                 r"because (it|they|the video) (got|had|hit) [\d,.]+ ?(k|m|million)? ?(views|likes)|guarantees? (views|virality))", re.I)
NOTICE = ("Evidence labels describe where an idea comes from. None of them says a technique caused views or success. "
          "Views and popularity are never used here as proof of a creative technique.")

PLATFORM_NOTES = {
    "instagram-reels": "Vertical 9:16. The home platform of both accounts. Short form: one idea, a fast reason to keep watching.",
    "youtube-shorts": ("Vertical 9:16. The Reels master may be reusable, but captions and safe areas, music or sound licensing, credits and the "
                       "AI-content disclosure must be checked for YouTube separately (needs source: current YouTube rules were not researched)."),
    "youtube-long": ("Horizontal 16:9. Room for sections, longer document close-ups and comparing disputed explanations; needs a stronger "
                     "standalone opening and chapters. Audience expectations differ from Reels (our hypothesis). No long-form channel is "
                     "documented in the account profiles, so this is an option, not an assumption."),
}
DURATION_BANDS = {  # planning heuristic: claims carried by the chosen angle -> range. Untested, not a platform rule.
    "short": [(4, "30-45 s"), (7, "45-60 s"), (99, "60-90 s")],
    "long": [(4, "3-5 min"), (8, "5-8 min"), (99, "8-12 min")],
}
REQ_TEXT = {
    "personal-creator": {
        "presenter": {"minimal": "You on camera in one setup, with two framings (medium and closer); documents or screens shown full-screen while you keep talking.",
                      "moderate": "You on camera in two or three setups or locations, so no frame lasts the whole Reel; footage replaces you when it proves a point.",
                      "elaborate": "You on camera across several planned locations and setups, with deliberate camera movement and performance direction."},
        "voiceover": {"minimal": "Your own voice, live on camera and as voice-over where a document or visual takes the screen.",
                      "moderate": "Your own voice live and as voice-over over selected footage; one clean recording pass.",
                      "elaborate": "Your voice live and as voice-over, with planned retakes and sound design."},
        "footage": {"minimal": "Only what you shoot plus screenshots or document pages (credit every source on screen).",
                    "moderate": "Your footage plus selected sourced B-roll and screen captures; rights and credits checked.",
                    "elaborate": "A planned shoot plus sourced footage, archival material and screen recordings, all rights checked."},
        "animation": {"minimal": "None needed. Simple builds inside the editing app are enough.",
                      "moderate": "A few simple animations: a diagram that builds, a number that counts.",
                      "elaborate": "Custom animation for key moments."},
        "graphics": {"minimal": "On-screen labels and source captions.",
                     "moderate": "A diagram, chart or map where a number or comparison needs it, plus source captions.",
                     "elaborate": "Designed motion graphics and typography."},
    },
    "ai-video": {
        "presenter": {"minimal": "No on-camera presenter assumed (account profile).", "moderate": "No on-camera presenter assumed (account profile).",
                      "elaborate": "No on-camera presenter assumed (account profile)."},
        "voiceover": {"minimal": "Narration is NOT assumed: synthetic voice, your recorded voice, another human voice, or captions with music only. Decide before production. Write lines any narrator can read; no 'I' claims.",
                      "moderate": "Narration is NOT assumed (synthetic, recorded or none). Decide before production; the narrator choice may change the pacing plan.",
                      "elaborate": "Narration is NOT assumed. If a voice is used, plan direction for it and a sound-design pass."},
        "footage": {"minimal": "A small set of AI-generated stills or short clips in one consistent look (3 to 6 is a starting guess, untested), plus a simple diagram. AI-content disclosure applies.",
                    "moderate": "A larger set of AI-generated scenes with consistent characters and look, plus diagrams and maps. Disclosure applies.",
                    "elaborate": "A full set of AI-generated cinematic scenes with continuity planning. Disclosure applies."},
        "animation": {"minimal": "None beyond simple builds on the diagram.", "moderate": "Simple motion on diagrams and slow camera moves on stills.",
                      "elaborate": "Animated scenes and designed transitions."},
        "graphics": {"minimal": "On-screen labels, an 'imagined scenario' label and source captions.",
                     "moderate": "Labels, diagrams and maps, the scenario label and source captions.",
                     "elaborate": "Designed motion graphics and typography, the scenario label and source captions."},
    },
}
SIMPLER = {0: "Already the simplest level. Simplify further by cutting claims, not by cutting honesty labels or sources.",
           1: "Drop B-roll and extra setups; keep one setup or one consistent visual style and the labels and sources that carry the claims.",
           2: "Drop planned shoots, custom animation and sound design; keep selected visuals and clean labels."}
ELABORATE = {0: "Add selected B-roll or scenes, a diagram that builds, and a second setup or visual style.",
             1: "Add a planned shoot or a larger scene set, custom animation for key moments and a sound-design pass.",
             2: "Already the most elaborate level. More effects would need a reason tied to the story."}


# ---------------------------------------------------------------- brief context

def find_brief(arg):
    p = Path(arg)
    if p.is_dir():
        p = p / "research_brief.md"
    if not p.exists():
        raise FileNotFoundError(f"research brief not found: {arg}")
    return p


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(Path(p).resolve())


def parse_brief(path):
    text = Path(path).read_text(encoding="utf-8")
    errors, _ = K.check(text)
    status = (re.search(r"^Status:\s*(\S+)", text, re.M) or [None, ""])[1]
    errs = []
    sources = K.parse_sources(text, errs)
    claims = {}
    for r in K.table_rows(K.section(text, "## 3. Claims table"), 6):
        claims[r[0]] = {"claim": r[1], "class": r[2], "sources": r[3], "status": r[4]}
    angles = {}
    for line in K.section(text, "## 5. Angles").splitlines():
        m = re.match(r"-\s+(A\d+)\.\s+(.*)", line.strip())
        if not m:
            continue
        body = m.group(2)
        name = re.split(r"(?<=[a-z\)])\.\s", body, maxsplit=1)[0].strip().rstrip(".")
        deps_part = re.search(r"Depends on ([^.]*)\.", body)
        deps = re.findall(rf"\b{K.CID}\b", deps_part.group(1)) if deps_part else re.findall(rf"\b{K.CID}\b", body)
        why = re.search(r"Interesting because (.*?)(?: Main risk:|$)", body)
        risk = re.search(r"Main risk:\s*(.*)", body)
        take = re.search(r"((?:The )?[Vv]iewer should [^.]*\.)", body)
        angles[m.group(1)] = {"id": m.group(1), "name": name, "text": body, "claims": [c for c in deps if c in claims],
                              "why": (why.group(1).strip() if why else ""), "risk": (risk.group(1).strip() if risk else ""),
                              "takeaway": (take.group(1).strip() if take else "")}
    ctx = K.section(text, "## 0. Context")
    topic = (re.search(r"- Topic:\s*(.*)", ctx) or [None, ""])[1].strip()
    account = (re.search(r"- Account:\s*(\S+)", ctx) or [None, ""])[1].strip()
    vt = (re.search(r"- Video type:\s*([a-z\-, ]+?)\s*\(", ctx) or [None, ""])[1]
    types = [t.strip() for t in vt.split(",") if t.strip()]
    central = (re.search(r"^Central question:\s*(.*)", K.section(text, "## 2. Central question"), re.M) or [None, ""])[1].strip()
    handoff = K.section(text, "## 10. Handoff")
    ticked = "- [x]" in text.lower()
    return {"path": rel(path), "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "status": status,
            "approved": status == "APPROVED" and ticked, "topic": topic, "account": account, "types": types,
            "central": central, "claims": claims, "angles": angles, "sources": sources, "handoff": handoff,
            "checker_errors": errors, "text": text,
            "simplest_version": bool(re.search(r"Simplest production version[^\n]*:\s*\S", handoff)),
            "avoid": (re.search(r"- Claims to avoid and why:\s*(.*)", handoff) or [None, ""])[1].strip()}


def angle_support(angle, claims):
    vals = [SUPPORT_VALUE.get((claims[c]["class"], claims[c]["status"]), 0) for c in angle["claims"] if c in claims]
    facts = [c for c in angle["claims"] if claims[c]["class"] == "fact"]
    return {"score": round(sum(vals) / len(vals), 2) if vals else 0.0, "n_claims": len(vals),
            "verified": [c for c in facts if claims[c]["status"] == "verified"],
            "weak": [c for c in angle["claims"] if claims[c]["status"] in ("needs source", "disputed")]}


def card_label(card):
    """Label a card as backing: evidence-backed in its source context (still untested on Reels) or a creative hypothesis."""
    strong = card["evidence"] in {"observed-in-5-videos", "observed-in-3-4-videos", "reported-study", "experimental", "rule"}
    if card["status"] in ("research-finding", "observation") and strong:
        return "evidence-backed"
    return "creative-hypothesis"


def card_pool(ctx, cards, routing):
    types = ",".join(ctx["types"]) or None
    pool, seen = [], set()
    for task in ("direction", "visuals", "script"):
        sel = R.select(ctx["topic"], ctx["account"], task, cards, routing, types, max_cards=12)
        for s in sel["selected"]:
            if s["card"]["id"] not in seen:
                seen.add(s["card"]["id"])
                pool.append(s["card"])
    return pool


def pick_cards(field, pool, extra_ids=(), cards=None, limit=3):
    stages = set(FIELD_STAGES[field])
    chosen = [c for i in extra_ids if cards and (c := cards.get(i))]
    for c in pool:
        if len(chosen) >= limit:
            break
        if c["type"] != "ethics-gate" and set(c["stage"]) & stages and c not in chosen:
            chosen.append(c)
    return chosen[:max(limit, len(list(extra_ids)))]


def field_label(cards_used, claims_used, claims):
    if claims_used and any(claims[c]["status"] == "verified" for c in claims_used if c in claims):
        return "evidence-backed"
    if any(card_label(c) == "evidence-backed" for c in cards_used):
        return "evidence-backed"
    return "creative-hypothesis" if cards_used else "our-reasoning"


# ---------------------------------------------------------------- derivation

def fresh_selection(ctx, approaches, routing, recommend_angle=None, angle_reason="", approach_ids=None, approach_reason="",
                    original=None, platform="instagram-reels", complexity=None):
    ranked = sorted(ctx["angles"].values(), key=lambda a: (-angle_support(a, ctx["claims"])["score"], a["id"]))
    computed = ranked[0]["id"] if ranked else None
    chosen = recommend_angle or computed
    basis = "assistant creative judgment (overrides the evidence ranking)" if recommend_angle and recommend_angle != computed else "highest average evidence support among the brief's angles"
    sel = {"angle": {"kind": "brief", "id": chosen, "basis": basis, "reason": angle_reason, "computed_top": computed},
           "approach": {"ids": [], "custom": original, "basis": "", "reason": approach_reason},
           "platform": {"primary": platform, "also": []}, "complexity": complexity, "overrides": {}, "ideas": [],
           "accepted_unapproved_brief": False}
    if approach_ids is not None:
        sel["approach"]["ids"] = approach_ids
        sel["approach"]["basis"] = "assistant creative judgment"
    else:
        ang = ctx["angles"].get(chosen)
        topic_text = f"{ctx['topic']}. {ang['name'] if ang else ''}"
        scored, _, _, _ = C.rank(topic_text, ctx["account"], approaches, routing, ",".join(ctx["types"]) or None)
        top = C.pick_top(scored, 3)
        lead = top[0]["approach"] if top else None
        ids = [lead["id"]] if lead else []
        for s in top[1:]:
            a = s["approach"]
            if lead and (a["id"] in lead["pairs_with"] or lead["id"] in a["pairs_with"]) and s["score"] >= top[0]["score"] - 3:
                ids.append(a["id"])
                break
        sel["approach"]["ids"] = ids
        sel["approach"]["basis"] = "chooser ranking for this angle, with a partner only if the two are a known pairing"
    return sel


def default_complexity(ctx, approach_ids, approaches):
    loads = [LOAD_TO_LEVEL[approaches[i]["load"]] for i in approach_ids if i in approaches]
    base = max(loads) if loads else 1
    if ctx["simplest_version"] and base > 0:
        return base - 1, f"approach load suggests {LEVELS[base]}; the brief names a simpler version that still works, so one step lower"
    return base, f"set from the approaches' production load ({LEVELS[base]})"


def derive(ctx, sel, state_ctx):
    """Pure function: (brief, selections) -> effective fields. Every field: value, why, claims, cards, label, source."""
    approaches, cards, routing, pool = state_ctx["approaches"], state_ctx["cards"], state_ctx["routing"], state_ctx["pool"]
    account, claims = ctx["account"], ctx["claims"]
    ov = sel["overrides"]
    proposal_sel = state_ctx.get("proposal_sel") or sel
    F = {}

    def put(name, value, why, claim_ids=(), cards_used=(), label=None, source="proposed", note=None):
        claim_ids = [c for c in claim_ids if c in claims]
        F[name] = {"value": value, "why": why, "claims": list(claim_ids), "cards": [c["id"] if isinstance(c, dict) else c for c in cards_used],
                   "label": label or field_label([cards[c] if isinstance(c, str) else c for c in cards_used], claim_ids, claims),
                   "source": source}
        if note:
            F[name]["note"] = note

    def creator(name, value, note=""):
        F[name] = {"value": value, "why": "The creator's decision" + (f": {note}" if note else "") + ". Not evidence-checked.",
                   "claims": [], "cards": [], "label": "creator-decision", "source": "creator",
                   "proposed_value": (F.get(name) or {}).get("value")}

    # --- angle
    a = sel["angle"]
    if a["kind"] == "brief" and a["id"] in ctx["angles"]:
        ang = ctx["angles"][a["id"]]
        sup = angle_support(ang, claims)
        why = ang["why"] or "The brief proposes this angle."
        if a.get("reason"):
            why += f" Chosen over the evidence ranking because: {a['reason']}"
        put("angle", {"id": ang["id"], "name": ang["name"], "risk": ang["risk"], "support": sup}, why, ang["claims"],
            pick_cards("angle", pool, cards=cards), source="proposed" if a["id"] == proposal_sel["angle"].get("id") else "creator")
        if a["id"] != proposal_sel["angle"].get("id"):
            F["angle"]["label"] = "creator-decision"
            F["angle"]["why"] = "The creator chose this angle from the brief. " + why
        take = ang["takeaway"] or "State, in one sentence, what the viewer should understand when it ends."
    else:
        custom_claims = [c for c in a.get("claims", []) if c in claims]
        ang = {"id": "CUSTOM", "name": a.get("text", "creator's own angle"), "claims": custom_claims, "risk": "", "why": "", "takeaway": ""}
        put("angle", {"id": "CUSTOM", "name": ang["name"], "risk": "Not drawn from the research brief; check it against the claims before scripting.",
                      "support": angle_support(ang, claims)}, "The creator's own angle.", custom_claims, [], label="creator-decision", source="creator")
        take = "To be set by the creator for their own angle."

    # --- audience and takeaway
    aud = ("Curious general viewers interested in science, technology, AI, engineering, business or economics, who are not specialists."
           if account == "personal-creator" else
           "Viewers who enjoy hypothetical scenarios and 'what if' questions and will accept AI-generated visuals when the imagined parts are labelled.")
    put("audience", aud, "Taken from the account profile. There is no audience research or analytics behind it: it is an assumption to confirm.",
        (), pick_cards("audience", pool, cards=cards, limit=1), label="our-reasoning")
    put("takeaway", take, "From the chosen angle in the research brief." if a["kind"] == "brief" else "Creator's own angle.", ang["claims"],
        (), label=("evidence-backed" if any(claims[c]["status"] == "verified" for c in ang["claims"]) else "our-reasoning"))

    # --- approach(es)
    ids = [i for i in sel["approach"]["ids"] if i in approaches]
    custom = sel["approach"].get("custom")
    chosen = [approaches[i] for i in ids]
    a_cards = []
    for ap in chosen:
        a_cards += [i for i in ap["cards"] if i in cards]
    names = " + ".join(ap["name"] for ap in chosen)
    notes = []
    for i, x in enumerate(chosen):
        for y in chosen[i + 1:]:
            notes.append(f"{x['name']} + {y['name']}: {C.combine_note(x, y)}")
    appr_why = sel["approach"].get("reason") or sel["approach"].get("basis") or ""
    fit = "; ".join(f"{ap['name']}: {ap['sections'].get('Strengths', '').splitlines()[0] if ap['sections'].get('Strengths') else ''}" for ap in chosen)
    put("approach", {"ids": ids, "custom": custom, "names": names or None, "combination_notes": notes,
                     "limitations": [f"{ap['name']}: {ap['sections'].get('Limitations', '')}" for ap in chosen]},
        (appr_why + (" Strengths: " + fit if fit else "")).strip() or "Original treatment chosen by the creator.",
        [], list(dict.fromkeys(a_cards))[:5] or pick_cards("approach", pool, cards=cards),
        label=None if chosen else "creator-decision", source="proposed" if (ids == proposal_sel["approach"]["ids"] and custom == proposal_sel["approach"].get("custom")) else "creator")
    if F["approach"]["source"] == "creator":
        F["approach"]["label"] = "creator-decision"
        F["approach"]["why"] = "The creator selected or blended these approaches. " + F["approach"]["why"]
    if custom:
        F["approach"]["why"] = f"Original treatment (not one of the ten library approaches): {custom}. " + F["approach"]["why"]
        if F["approach"]["source"] == "proposed":
            F["approach"]["label"] = "creative-hypothesis"

    # --- complexity
    lvl_default, lvl_why = default_complexity(ctx, ids, approaches)
    base = sel["complexity"]
    lvl = LEVELS.index(base) if base in LEVELS else lvl_default
    creator_cx = base is not None and base != proposal_sel.get("complexity")
    cx_why = ("The creator set this level." if creator_cx else lvl_why + ". Simplest suitable treatment preferred; more elaborate is optional.")
    put("complexity", {"level": LEVELS[lvl], "simpler": SIMPLER[lvl], "more_elaborate": ELABORATE[lvl]}, cx_why, [],
        pick_cards("complexity", pool, cards=cards, limit=2), label="creator-decision" if creator_cx else "creative-hypothesis",
        source="creator" if creator_cx else "proposed")

    # --- platform and duration
    plat = sel["platform"]
    prim = plat["primary"]
    n = angle_support(ang, claims)["n_claims"]
    band = "long" if prim == "youtube-long" else "short"
    dur = next(txt for lim, txt in DURATION_BANDS[band] if n <= lim)
    other = [p for p in PLATFORMS if p != prim]
    alts = []
    for p in other:
        if p == "youtube-long" and len(ctx["claims"]) >= 20 and sum(1 for c in claims.values() if c["class"] == "source-opinion") >= 3:
            alts.append(f"{p}: the brief carries {len(ctx['claims'])} claims and several competing expert views, which long-form could show in full; not recommended as primary because no long-form channel is documented")
        else:
            alts.append(f"{p}: {PLATFORM_NOTES[p]}")
    changed_plat = prim != proposal_sel["platform"]["primary"] or plat["also"] != proposal_sel["platform"]["also"]
    put("platform", {"primary": prim, "also": plat["also"], "notes": PLATFORM_NOTES[prim],
                     "also_notes": {p: PLATFORM_NOTES[p] for p in plat["also"]}, "alternatives_considered": alts},
        "Recommended primary platform. Not every video has to go on every platform: 'also' is empty unless the creator adds one." if not changed_plat
        else "The creator chose this platform.", [], [], label="creator-decision" if changed_plat else "our-reasoning",
        source="creator" if changed_plat else "proposed")
    dur_why = (f"Planning heuristic (our hypothesis, untested; not a platform rule): the chosen angle carries {n} supporting claims, which maps to this range. "
               "One insight a 30 to 60 second answer can close is the guiding idea (card CUR-05). Pacing is set per script, not by a fixed speed. "
               "Check current platform length limits before finalising (needs source).")
    if band == "short" and n > 7:
        dur_why += " This angle is claim-heavy for a short; consider trimming to the verified claims or using long-form."
    put("duration", dur, dur_why, ang["claims"], pick_cards("duration", pool, extra_ids=["CUR-05"], cards=cards, limit=2), label="creative-hypothesis")

    # --- structure, tone, visual (from approaches, adaptable)
    def joined(key):
        parts = [C.for_account(ap["sections"].get(key, ""), account).strip() for ap in chosen]
        parts = [f"{ap['name']}: {p}" if len(chosen) > 1 else p for ap, p in zip(chosen, parts) if p]
        return "\n".join(parts)
    struct = joined("Structure")
    if custom:
        struct = (struct + "\n" if struct else "") + f"Original treatment: {custom}"
    if prim == "youtube-long":
        struct += "\nLong-form: expand to chapters, one per supporting claim group, with a standalone opening (our recommendation)."
    struct = struct or "No library structure selected; the creator's original treatment decides."
    central = ctx["central"]
    put("structure", {"text": struct, "central_question": central, "formats": sorted({f for ap in chosen for f in ap["formats"]})},
        "Taken from the chosen approaches' structure notes and tied to the research brief's central question; adapt freely.",
        ang["claims"], [cards[i] for i in a_cards if i in cards and set(cards[i]["stage"]) & {"structure", "explanation", "ending"}][:3]
        or pick_cards("structure", pool, cards=cards))
    feats = []
    disputed = [c for c, v in claims.items() if v["status"] == "disputed"]
    if disputed:
        feats.append("sources disagree on some points, so uncertainty is stated plainly (ETH-05)")
    if account == "ai-video" or "what-if-hypothetical" in ctx["types"]:
        feats.append("the premise is imagined, so imagined parts are labelled in the line (ETH-03)")
    if re.search(r"fair|named|company|people|expert", ctx["text"], re.I) and account == "personal-creator":
        feats.append("named companies and people are discussed, so the tone stays fair and never attacks anyone (ETH-06)")
    tone_base = joined("Tone") or "Chosen to fit the story; calm and plain unless the story calls otherwise."
    put("tone", tone_base + (" Reasons from this brief: " + "; ".join(feats) + "." if feats else ""),
        "Proposed from the approaches' tone notes and the brief's features. Tone is a recommendation; your own tone overrides it.",
        disputed[:4], pick_cards("tone", pool, cards=cards, limit=2), label=None)
    visual = joined("Visual presentation") or "No library visual treatment selected."
    if lvl == 0:
        visual += "\nSimplest suitable treatment: start from the plainest visual that carries each claim; add a visual only where it shows or proves something."
    put("visual", {"text": visual, "camera": joined("Camera"), "editing": joined("Editing"), "sound": joined("Sound")},
        "Visual storytelling follows the chosen approaches, kept as simple as the complexity level allows. Sentence-level mapping happens in Phase 6.",
        [], pick_cards("visual", pool, cards=cards))
    if account == "ai-video":
        narr = REQ_TEXT["ai-video"]["voiceover"][LEVELS[lvl]]
        n_why = "Account profile: narration is not assumed for the AI-video account."
    else:
        narr = REQ_TEXT["personal-creator"]["voiceover"][LEVELS[lvl]]
        n_why = "Account profile: you are the on-camera creator and the voice."
    put("narration", narr, n_why + " A recommendation, not a rule.", [], pick_cards("narration", pool, cards=cards, limit=2), label="our-reasoning")
    req = {k: REQ_TEXT[account][k][LEVELS[lvl]] for k in ("presenter", "voiceover", "footage", "animation", "graphics")}
    req["note"] = "These are recommendations. Your own footage, images and ideas can replace any item, and the plan adapts."
    put("requirements", req, f"Written for the {account} account at the {LEVELS[lvl]} level.", [], pick_cards("requirements", pool, cards=cards, limit=2),
        label="our-reasoning")

    # --- why appropriate
    reasons = [f"topic and type: {', '.join(ctx['types']) or 'unclassified'} for the {account} account"]
    sup = angle_support(ang, claims)
    if sup["verified"]:
        reasons.append(f"the angle rests on {len(sup['verified'])} verified fact(s) ({', '.join(sup['verified'])}), each from sources read through extracts")
    if sup["weak"]:
        reasons.append(f"it also touches disputed or unsourced claims ({', '.join(sup['weak'])}), which the script must show as such")
    if ctx["simplest_version"]:
        reasons.append("the research brief names a simple version that would still work, which is why the complexity is kept low")
    put("why_appropriate", "; ".join(reasons) + ".", "Summary of the reasoning above.", ang["claims"],
        pick_cards("why_appropriate", pool, cards=cards, limit=2))

    # --- creator text overrides, applied last
    for fld, key in (("tone", "tone"), ("visual", "visual"), ("structure", "structure"), ("narration", "narration"), ("duration", "duration")):
        if key in ov:
            prev = F[fld]["value"]
            if fld == "visual":
                F[fld] = {"value": {"text": ov[key], "camera": "", "editing": "", "sound": ""}, "why": "", "claims": [], "cards": [],
                          "label": "creator-decision", "source": "creator"}
            elif fld == "structure":
                F[fld] = {"value": {"text": ov[key], "central_question": central, "formats": []}, "why": "", "claims": [], "cards": [],
                          "label": "creator-decision", "source": "creator"}
            else:
                F[fld] = {"value": ov[key], "why": "", "claims": [], "cards": [], "label": "creator-decision", "source": "creator"}
            F[fld]["why"] = "The creator's decision. Not evidence-checked."
            F[fld]["proposed_value"] = prev
    return F, ang


def open_issues(ctx, sel, F, ang):
    issues = []  # (severity, text)
    claims = ctx["claims"]
    if not ctx["approved"] and not sel["accepted_unapproved_brief"]:
        issues.append(("blocker", f"The research brief is not approved (status {ctx['status']}). Approve the brief, or record `accept-unapproved-brief`."))
    if ctx["checker_errors"]:
        issues.append(("blocker", f"The research brief fails its own checker ({len(ctx['checker_errors'])} error(s)). Fix it first."))
    for c in ang["claims"]:
        st = claims[c]["status"]
        if st == "needs source":
            issues.append(("caution", f"{c} still needs a source and must not be used: {claims[c]['claim'][:80]}"))
        elif st == "disputed":
            issues.append(("caution", f"{c} is disputed; the script must show the disagreement: {claims[c]['claim'][:80]}"))
    if F["angle"]["value"].get("id") == "CUSTOM" and not ang["claims"]:
        issues.append(("caution", "The custom angle is linked to no claims in the brief: it needs research before scripting."))
    facts = [c for c in ang["claims"] if claims[c]["class"] == "fact"]
    if facts and not any(claims[c]["status"] == "verified" for c in facts):
        issues.append(("caution", "No supporting fact for this angle is verified; its claims must be attributed, not stated as settled."))
    if ctx["avoid"]:
        avoided = [c for c in re.findall(rf"\b{K.CID}\b", ctx["avoid"]) if c in ang["claims"]]
        if avoided:
            issues.append(("caution", f"The brief's 'claims to avoid' includes claims this angle uses: {', '.join(avoided)}."))
    for c in F["approach"]["value"].get("combination_notes", []):
        if "conflict" in c:
            issues.append(("caution", c))
    if F["platform"]["value"]["primary"] != "instagram-reels" or F["platform"]["value"]["also"]:
        issues.append(("caution", "Platform rules (length limits, labels, licensing) were not researched: check them before production (needs source)."))
    return issues


# ---------------------------------------------------------------- state, decisions, hash

def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def load_context(brief_path):
    ctx = parse_brief(brief_path)
    return ctx, {"approaches": C.load_approaches(), "cards": R.load_cards(), "routing": R.load_routing()}


def full_ctx(ctx, sc):
    sc = dict(sc)
    sc["pool"] = card_pool(ctx, sc["cards"], sc["routing"])
    return sc


def apply_decision(sel, d, angle_ids, current_level=None):
    """Apply one recorded decision to a selection (in place). Decisions only change selections or overrides."""
    a, v = d["action"], d.get("value")
    if a == "set-angle":
        if v in angle_ids:
            sel["angle"] = {"kind": "brief", "id": v, "basis": "chosen by the creator", "reason": d.get("note", ""),
                            "computed_top": sel["angle"].get("computed_top")}
        else:
            sel["angle"] = {"kind": "custom", "text": v, "claims": d.get("claims", []), "basis": "creator's own angle"}
    elif a in ("set-approach", "blend-approaches"):
        sel["approach"] = {"ids": [x for x in v.split(",") if x], "custom": sel["approach"].get("custom"),
                           "basis": "chosen by the creator", "reason": d.get("note", "")}
    elif a == "original-treatment":
        sel["approach"]["custom"] = v
    elif a == "set-platform":
        sel["platform"] = {"primary": v, "also": d.get("also", [])}
    elif a == "set-complexity":
        sel["complexity"] = v
    elif a in ("simpler", "more-elaborate") and current_level in LEVELS:
        i = LEVELS.index(current_level) + (-1 if a == "simpler" else 1)
        sel["complexity"] = LEVELS[max(0, min(2, i))]
    elif a in ("set-tone", "set-visual", "set-structure", "set-narration", "set-duration"):
        sel["overrides"][a.split("-", 1)[1]] = v
    elif a == "add-idea":
        sel["ideas"].append(v)
    elif a == "accept-unapproved-brief":
        sel["accepted_unapproved_brief"] = True


def effective(state, ctx, sc_full):
    """Replay the decisions, in order, on the proposal's starting selections, then derive every field."""
    sc = dict(sc_full)
    sc["proposal_sel"] = state["proposal_selections"]
    sel = json.loads(json.dumps(state["proposal_selections"]))
    angle_ids = set(ctx["angles"])
    for d in state["decisions"]:
        level = None
        if d["action"] in ("simpler", "more-elaborate"):
            F0, _ = derive(ctx, sel, sc)
            level = F0["complexity"]["value"]["level"]
        apply_decision(sel, d, angle_ids, level)
    F, ang = derive(ctx, sel, sc)
    return sel, F, ang


def eff_hash(F, sel):
    core = {k: F[k]["value"] for k in MAJOR_FIELDS}
    core["ideas"] = sel["ideas"]
    return hashlib.sha256(json.dumps(core, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:16]


def status_of(state, F, sel):
    h = eff_hash(F, sel)
    last = None
    for d in state["decisions"]:
        if d["action"] == "approve":
            last = d
        elif d["action"] == "revoke-approval":
            last = None
    if last is None:
        return "PROPOSED" if not state["decisions"] else "REVISED-NOT-APPROVED", h
    if last.get("hash") == h:
        return "APPROVED", h
    return "CHANGED-SINCE-APPROVAL", h


# ---------------------------------------------------------------- rendering

def lab(f):
    return {"evidence-backed": "evidence-backed in its source context (untested on Reels)",
            "creative-hypothesis": "creative hypothesis (experimental, untested)",
            "our-reasoning": "our reasoning (no card or study behind it)",
            "creator-decision": "creator decision"}[f["label"]]


def trace(f, cards):
    bits = [f"label: {lab(f)}"]
    if f["claims"]:
        bits.append("research claims: " + ", ".join(f["claims"]))
    if f["cards"]:
        bits.append("cards: " + ", ".join(f"{i} [{cards[i]['evidence']}]" for i in f["cards"] if i in cards))
    return "Traceability: " + " | ".join(bits)


def render(state, ctx, sc, sel, F, ang, status, h):
    cards = sc["cards"]
    L = [f"# Creative direction: {ctx['topic']}", "",
         f"**Status: {status}**" + ("" if status == "APPROVED" else " (not approved; nothing proceeds to scriptwriting)"), "",
         f"Account: {ctx['account']} | Research brief: `{state['brief']['path']}` (status {ctx['status']}"
         + ("" if ctx["approved"] else ", NOT approved") + ")",
         f"Video type: {', '.join(ctx['types'])} | Direction file: `direction.json` is the source of truth; this page is rendered from it.", "",
         f"_{NOTICE}_", "",
         "## How to respond", "",
         "You decide. Say it in plain words and the decision is recorded exactly as you give it: approve; change the angle; pick or blend approaches; "
         "change tone or visual treatment; change platform or duration; ask for a simpler or more elaborate production; add your own ideas. "
         "A change voids any earlier approval, and final scriptwriting waits for a current approval.", ""]
    def sec(title, name, body):
        f = F[name]
        out = [f"## {title}", "", body, ""]
        if f["why"]:
            out += [f"Why: {f['why']}", ""]
        if f.get("proposed_value") not in (None, "") and f["source"] == "creator":
            out += [f"(Originally proposed: {f['proposed_value'] if not isinstance(f['proposed_value'], dict) else f['proposed_value'].get('text', f['proposed_value'])})", ""]
        out += [trace(f, cards), ""]
        return out
    a = F["angle"]["value"]
    sup = a["support"]
    alts = [x for x in ctx["angles"].values() if x["id"] != a["id"]]
    body = [f"**{a['id']}: {a['name']}**", f"Evidence support: average {sup['score']} over {sup['n_claims']} claims; verified: {', '.join(sup['verified']) or 'none'}; weak: {', '.join(sup['weak']) or 'none'}."]
    if a.get("risk"):
        body.append(f"Main risk: {a['risk']}")
    if sel["angle"].get("kind") == "brief" and sel["angle"].get("computed_top") and sel["angle"]["computed_top"] != a["id"]:
        body.append(f"Note: by evidence support alone the top angle is {sel['angle']['computed_top']}; {sel['angle'].get('basis', '')}.")
    L += sec("1. Recommended content angle", "angle", "\n".join(body))
    L += ["### Alternative angles worth considering", ""]
    for x in sorted(alts, key=lambda x: x["id"]):
        s = angle_support(x, ctx["claims"])
        L.append(f"- **{x['id']}: {x['name']}**: support {s['score']} (verified: {', '.join(s['verified']) or 'none'}). {x['why']} Risk: {x['risk']}")
    L += ["", "Evidence support is one input, not a creative ranking.", ""]
    L += sec("2. Target audience", "audience", F["audience"]["value"])
    L += sec("3. Intended audience takeaway", "takeaway", F["takeaway"]["value"])
    ap = F["approach"]["value"]
    body = f"**{ap['names'] or 'Original treatment'}**" + (f"\nOriginal treatment: {ap['custom']}" if ap["custom"] else "")
    if ap["combination_notes"]:
        body += "\n" + "\n".join(f"- {n}" for n in ap["combination_notes"])
    if ap["limitations"]:
        body += "\nLimitations:\n" + "\n".join(f"- {l}" for l in ap["limitations"])
    body += "\nThe ten library approaches are a toolbox, not a menu: blend them, change them or use an original treatment."
    L += sec("4. Recommended creative approach", "approach", body)
    st = F["structure"]["value"]
    L += sec("5. Recommended narrative structure", "structure", f"Central question: {st['central_question']}\n{st['text']}")
    L += sec("6. Tone and delivery style", "tone", F["tone"]["value"])
    pl = F["platform"]["value"]
    body = f"**Primary: {pl['primary']}**" + (f"; also: {', '.join(pl['also'])}" if pl["also"] else "; no other platform assumed") + f"\n{pl['notes']}\nAlternatives considered:\n" + "\n".join(f"- {x}" for x in pl["alternatives_considered"])
    L += sec("7. Recommended platform", "platform", body)
    L += sec("8. Recommended duration", "duration", F["duration"]["value"])
    v = F["visual"]["value"]
    body = v["text"] + "".join(f"\n- {k}: {v[k]}" for k in ("camera", "editing", "sound") if v.get(k))
    L += sec("9. Visual storytelling treatment", "visual", body)
    r = F["requirements"]["value"]
    L += sec("10. Presenter, voice-over, footage, animation and graphics", "requirements",
             "\n".join(f"- **{k.capitalize()}:** {r[k]}" for k in ("presenter", "voiceover", "footage", "animation", "graphics")) + f"\n{r['note']}\n- **Narration style:** {F['narration']['value']}")
    cx = F["complexity"]["value"]
    L += sec("11. Production complexity", "complexity", f"**{cx['level']}** (minimal, moderate or elaborate)\n- Simpler: {cx['simpler']}\n- More elaborate: {cx['more_elaborate']}")
    L += sec("12. Why this direction suits the topic", "why_appropriate", F["why_appropriate"]["value"])
    L += ["## 13. Knowledge cards and evidence references", ""]
    used = {}
    for k in MAJOR_FIELDS:
        for c in F[k]["cards"]:
            used.setdefault(c, []).append(k)
    for c, fields in sorted(used.items()):
        if c in cards:
            L.append(f"- {c} ({cards[c]['title']}) [{cards[c]['status']}, {cards[c]['evidence']}]: used for {', '.join(fields)}")
    L += ["- Always-on ethics gates for any Reel: ETH-01 to ETH-06 (see `knowledge/cards/`).", "", "Research claims relied on:", ""]
    cl = []
    for k in MAJOR_FIELDS:
        cl += F[k]["claims"]
    for c in dict.fromkeys(cl):
        v2 = ctx["claims"][c]
        L.append(f"- {c} [{v2['class']}, {v2['status']}; sources {v2['sources'] or 'none'}]: {v2['claim'][:110]}")
    L += ["", "All sources were read through extracts at most (see the brief's Via column). 'Verified' never means a person read the original.", ""]
    iss = open_issues(ctx, sel, F, ang)
    L += ["## 14. Open issues", ""] + ([f"- **{s.upper()}**: {t}" for s, t in iss] or ["- None."]) + [""]
    L += ["## 15. Your decisions and ideas (preserved, in order)", ""]
    if not state["decisions"]:
        L.append("- None yet. This is the system's proposal only.")
    for i, d in enumerate(state["decisions"], 1):
        L.append(f"{i}. [{d['at']}] {d['action']}" + (f": {d['value']}" if d.get("value") else "") + (f" (note: {d['note']})" if d.get("note") else ""))
    if sel["ideas"]:
        L += ["", "Your ideas to carry forward:"] + [f"- {x}" for x in sel["ideas"]]
    L += ["", "## 16. Approval record", ""]
    L.append(f"Status: **{status}** (direction fingerprint {h}).")
    L.append("Final scriptwriting (Phase 6) may start only when `direction.py gate` passes for this folder: current direction, approved by you, unchanged since.")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- persistence and commands

def paths(folder):
    f = Path(folder)
    return f / "direction.json", f / "direction.md"


def build_state(brief_path, args_like):
    ctx, sc = load_context(brief_path)
    sc = full_ctx(ctx, sc)
    sel = fresh_selection(ctx, sc["approaches"], sc["routing"], args_like.get("recommend_angle"), args_like.get("angle_reason", ""),
                          args_like.get("approach_ids"), args_like.get("approach_reason", ""), args_like.get("original"),
                          args_like.get("platform", "instagram-reels"), args_like.get("complexity"))
    state = {"version": 1, "created": now(), "brief": {"path": ctx["path"], "sha256": ctx["sha256"], "status_at_proposal": ctx["status"],
             "topic": ctx["topic"], "account": ctx["account"]}, "proposal_selections": sel, "decisions": []}
    return state, ctx, sc


def load_state(folder):
    jp, _ = paths(folder)
    state = json.loads(jp.read_text(encoding="utf-8"))
    brief = ROOT / state["brief"]["path"] if not Path(state["brief"]["path"]).is_absolute() else Path(state["brief"]["path"])
    ctx, sc = load_context(brief)
    return state, ctx, full_ctx(ctx, sc)


def evaluate(folder):
    state, ctx, sc = load_state(folder)
    sel, F, ang = effective(state, ctx, sc)
    status, h = status_of(state, F, sel)
    return state, ctx, sc, sel, F, ang, status, h


def write(folder, state, ctx, sc, sel, F, ang, status, h):
    jp, mp = paths(folder)
    jp.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    mp.write_text(render(state, ctx, sc, sel, F, ang, status, h), encoding="utf-8")


def cmd_propose(a):
    bp = find_brief(a.brief)
    folder = Path(a.out_dir) if a.out_dir else bp.parent
    jp, _ = paths(folder)
    if jp.exists() and not a.new_revision:
        print(f"error: {jp} already exists; decisions are never overwritten. Use --new-revision to archive it and start again.", file=sys.stderr)
        return 1
    ctx, _ = load_context(bp)
    if not ctx["approved"] and not a.allow_unapproved_brief:
        print(f"error: the research brief is not approved (status {ctx['status']}). Approve it, or pass --allow-unapproved-brief to draft a proposal "
              f"(the direction cannot be approved until the brief is approved or you record accept-unapproved-brief).", file=sys.stderr)
        return 3
    if jp.exists():
        n = 1
        while (folder / f"direction_rev{n}.json").exists():
            n += 1
        jp.rename(folder / f"direction_rev{n}.json")
        paths(folder)[1].rename(folder / f"direction_rev{n}.md")
    original = a.original
    state, ctx, sc = build_state(bp, {"recommend_angle": a.recommend_angle, "angle_reason": a.angle_reason,
                                      "approach_ids": a.approach.split(",") if a.approach else None, "approach_reason": a.approach_reason,
                                      "original": original, "platform": a.platform, "complexity": a.complexity})
    bad = [i for i in (a.approach.split(",") if a.approach else []) if i not in sc["approaches"]]
    if bad:
        print(f"error: unknown approach id(s): {', '.join(bad)}", file=sys.stderr)
        return 1
    if a.recommend_angle and a.recommend_angle not in ctx["angles"]:
        print(f"error: the brief has no angle {a.recommend_angle}", file=sys.stderr)
        return 1
    folder.mkdir(parents=True, exist_ok=True)
    sel, F, ang = effective(state, ctx, sc)
    status, h = status_of(state, F, sel)
    write(folder, state, ctx, sc, sel, F, ang, status, h)
    print(f"wrote {paths(folder)[1]}  (status {status}; nothing approved)")
    return 0


def cmd_show(a):
    st = evaluate(a.folder)
    sys.stdout.reconfigure(encoding="utf-8")
    print(paths(a.folder)[1].read_text(encoding="utf-8") if paths(a.folder)[1].exists() else render(*[st[0], st[1], st[2], st[3], st[4], st[5], st[6], st[7]]))
    return 0


def cmd_decide(a):
    state, ctx, sc, sel, F, ang, status, h = evaluate(a.folder)
    act, val = a.action, (" ".join(a.value) if a.value else "")
    d = {"at": now(), "action": act, "value": val or None}
    if a.note:
        d["note"] = a.note
    simple_text = {"set-tone", "set-visual", "set-structure", "set-narration", "set-duration", "add-idea", "original-treatment", "note"}
    if act in simple_text and not val:
        print(f"error: {act} needs a value", file=sys.stderr)
        return 1
    if act == "set-angle":
        if not val:
            print("error: set-angle needs A# or your own angle text", file=sys.stderr)
            return 1
        if val not in ctx["angles"]:
            d["claims"] = [c.strip() for c in (a.claims or "").split(",") if c.strip()]
            bad = [c for c in d["claims"] if c not in ctx["claims"]]
            if bad:
                print(f"error: unknown claim id(s): {', '.join(bad)}", file=sys.stderr)
                return 1
    elif act in ("set-approach", "blend-approaches"):
        ids = [x for x in val.split(",") if x]
        bad = [i for i in ids if i not in sc["approaches"]]
        if not ids or bad:
            print(f"error: unknown or missing approach id(s): {', '.join(bad) or '(none given)'}", file=sys.stderr)
            return 1
    elif act == "set-platform":
        if val not in PLATFORMS:
            print(f"error: platform must be one of {', '.join(PLATFORMS)}", file=sys.stderr)
            return 1
        d["also"] = [p for p in (a.also or "").split(",") if p]
        if [p for p in d["also"] if p not in PLATFORMS or p == val]:
            print(f"error: --also must be other platforms from {', '.join(PLATFORMS)}", file=sys.stderr)
            return 1
    elif act == "set-complexity":
        if val not in LEVELS:
            print(f"error: complexity must be one of {', '.join(LEVELS)}", file=sys.stderr)
            return 1
    elif act in ("simpler", "more-elaborate", "accept-unapproved-brief", "revoke-approval"):
        pass
    elif act == "approve":
        iss = open_issues(ctx, sel, F, ang)
        blockers = [t for s, t in iss if s == "blocker"]
        if blockers:
            print("cannot approve:\n- " + "\n- ".join(blockers), file=sys.stderr)
            return 3
        cautions = [t for s, t in iss if s == "caution"]
        if cautions and not a.acknowledge:
            print("open cautions must be acknowledged with --acknowledge before approving:\n- " + "\n- ".join(cautions), file=sys.stderr)
            return 4
        d["hash"] = h
        d["acknowledged"] = cautions
    elif act not in simple_text:
        print(f"error: unknown action '{act}'", file=sys.stderr)
        return 1
    state["decisions"].append(d)
    state2 = state
    sel2, F2, ang2 = effective(state2, ctx, sc)
    if act == "approve":
        d["hash"] = eff_hash(F2, sel2)  # approve changes no content, so this equals h
    status2, h2 = status_of(state2, F2, sel2)
    write(a.folder, state2, ctx, sc, sel2, F2, ang2, status2, h2)
    print(f"recorded: {act}" + (f" {val}" if val else "") + f"\nstatus: {status2}")
    return 0


def check_state(folder):
    errors = []
    state, ctx, sc, sel, F, ang, status, h = evaluate(folder)
    claims, cards = ctx["claims"], sc["cards"]
    for k in MAJOR_FIELDS:
        f = F.get(k)
        if not f:
            errors.append(f"missing field {k}")
            continue
        if f["label"] not in LABELS:
            errors.append(f"{k}: bad label {f['label']}")
        if not f["why"]:
            errors.append(f"{k}: no reasoning")
        for c in f["claims"]:
            if c not in claims:
                errors.append(f"{k}: unknown claim {c}")
        for c in f["cards"]:
            if c not in cards:
                errors.append(f"{k}: unknown card {c}")
        if f["label"] == "evidence-backed" and not f["cards"] and not any(claims[c]["status"] == "verified" for c in f["claims"]):
            errors.append(f"{k}: labelled evidence-backed with no verified claim or backing card")
        if f["label"] == "evidence-backed" and f["cards"] and not any(card_label(cards[c]) == "evidence-backed" for c in f["cards"]) \
                and not any(claims[c]["status"] == "verified" for c in f["claims"]):
            errors.append(f"{k}: labelled evidence-backed but its cards are proposals or untested")
        if f["label"] != "creator-decision" and f["source"] == "creator":
            errors.append(f"{k}: creator-sourced field must be labelled creator-decision")
    text = (paths(folder)[1].read_text(encoding="utf-8") if paths(folder)[1].exists() else "") + json.dumps(F, default=str)
    if POPULARITY_AS_PROOF.search(text):
        errors.append("popularity or views presented as proof of a technique: " + POPULARITY_AS_PROOF.search(text).group(0))
    if re.search(r"^(LINE|VISUAL|ACTION|ON-SCREEN TEXT|TRANSITION)\s*:", text, re.M):
        errors.append("script notation found; Phase 5 writes no script")
    if F["platform"]["value"]["primary"] not in PLATFORMS:
        errors.append("bad primary platform")
    if F["complexity"]["value"]["level"] not in LEVELS:
        errors.append("bad complexity level")
    if status == "APPROVED":
        if not ctx["approved"] and not sel["accepted_unapproved_brief"]:
            errors.append("approved while the research brief is unapproved and no acceptance was recorded")
    if ctx["sha256"] != state["brief"]["sha256"]:
        errors.append("warning-stale: the research brief changed after this direction was proposed")
    return errors, status


def cmd_check(a):
    errors, status = check_state(a.folder)
    for e in errors:
        print(("warning: " + e[len("warning-stale: "):]) if e.startswith("warning-stale") else "ERROR: " + e)
    hard = [e for e in errors if not e.startswith("warning-stale")]
    print(f"status {status}; {len(hard)} error(s), {len(errors) - len(hard)} warning(s)")
    return 1 if hard else 0


def cmd_gate(a):
    errors, status = check_state(a.folder)
    hard = [e for e in errors if not e.startswith("warning-stale")]
    if status != "APPROVED":
        print(f"GATE CLOSED: the direction is {status}. Scriptwriting needs a current approval from the creator.", file=sys.stderr)
        return 2
    if hard:
        print("GATE CLOSED: the approved direction fails its checks:\n- " + "\n- ".join(hard), file=sys.stderr)
        return 2
    print("GATE OPEN: the direction is approved and unchanged since approval.")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Creative direction and approval workflow.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("propose")
    p.add_argument("--brief", required=True)
    p.add_argument("--out-dir")
    p.add_argument("--allow-unapproved-brief", action="store_true")
    p.add_argument("--new-revision", action="store_true")
    p.add_argument("--recommend-angle", help="override the evidence-ranked default (needs --angle-reason)")
    p.add_argument("--angle-reason", default="")
    p.add_argument("--approach", help="comma-separated library ids to recommend instead of the chooser's pick")
    p.add_argument("--approach-reason", default="")
    p.add_argument("--original", help="an original treatment: 'name: what it is'")
    p.add_argument("--platform", default="instagram-reels", choices=PLATFORMS)
    p.add_argument("--complexity", choices=LEVELS)
    s = sub.add_parser("show")
    s.add_argument("folder")
    d = sub.add_parser("decide")
    d.add_argument("folder")
    d.add_argument("action")
    d.add_argument("value", nargs="*")
    d.add_argument("--note")
    d.add_argument("--claims")
    d.add_argument("--also")
    d.add_argument("--acknowledge", action="store_true")
    c = sub.add_parser("check")
    c.add_argument("folder")
    g = sub.add_parser("gate")
    g.add_argument("folder")
    a = ap.parse_args(argv)
    if a.cmd == "propose" and a.recommend_angle and not a.angle_reason:
        print("error: --recommend-angle needs --angle-reason", file=sys.stderr)
        return 1
    try:
        return {"propose": cmd_propose, "show": cmd_show, "decide": cmd_decide, "check": cmd_check, "gate": cmd_gate}[a.cmd](a)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
