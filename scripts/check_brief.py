"""Check a research brief for honesty and completeness. Standard library only.

usage: .venv/Scripts/python -I scripts/check_brief.py <research_brief.md>
Exit 0 = no errors (warnings may exist), 1 = errors. DRAFT briefs are checked for structure only.

It cannot tell whether a claim is true or a URL is real. It enforces how evidence is described:
 - every source records HOW it was read (Via: raw, extract, snippet, none) and its underlying Origin;
 - reading a model-generated extract can never be logged as opened-full;
 - every claim lists its sources with a ROLE (direct, secondary, indirect, ...) so primary support,
   secondary corroboration and indirect evidence stay separate;
 - "verified" needs a direct primary source that covers the whole claim, or two secondary sources with different
   underlying origins; two sources repeating one origin count once; abstracts, previews and conference abstracts
   (type primary-limited) and indirect reports never verify; a part-supported claim must be split.

Source cell syntax in the claims table:   S1:direct, S5:secondary@sasson-account, S2:unread
  roles: direct | direct-part | secondary | secondary-part | indirect | basis | unread
  @origin overrides the source's Origin for that claim (when a source repeats someone else's account).
"""
import re
import sys
from pathlib import Path

SECTIONS = ["## 0. Context", "## 1. Knowledge loaded", "## 2. Central question", "## 3. Claims table", "## 4. Findings",
            "## 5. Angles", "## 6. Counterarguments", "## 7. Knowledge gaps", "## 8. Existing coverage", "## 9. Sources",
            "## 10. Handoff", "## 11. Creator approval"]
CLASSES = {"fact": {"verified", "single-source", "disputed", "needs source"},
           "interpretation": {"reasoned", "single-source", "disputed"},
           "hypothesis": {"untested"},
           "source-opinion": {"single-source", "disputed"}}
ACCESS = {"opened-full", "opened-partial", "snippet-only", "not-opened"}
OPENED = {"opened-full", "opened-partial"}
VIA = {"raw", "extract", "snippet", "none"}
TYPES = {"primary", "primary-limited", "secondary", "tertiary"}
ROLES = {"direct", "direct-part", "secondary", "secondary-part", "indirect", "basis", "unread"}
SUPPORT_ROLES = {"direct", "direct-part", "secondary", "secondary-part", "indirect"}
STATUSES = {"DRAFT", "RESEARCHED", "APPROVED"}
CID = r"C\d+[a-z]?"
SOURCE_HEADER = ["ID", "Title", "Publisher", "URL or file", "Published", "Accessed", "Access", "Via", "Type", "Origin"]


def section(text, heading):
    m = re.search(re.escape(heading) + r"[^\n]*\n(.*?)(?=\n## |\Z)", text, re.S)
    return m.group(1) if m else ""


def table_rows(body, min_cols):
    rows = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"\|[\s\-|]+\|?$", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= min_cols and cells[0] != "ID":
            rows.append(cells)
    return rows


def parse_sources(text, errors):
    body = section(text, "## 9. Sources")
    header = next((l for l in body.splitlines() if l.strip().startswith("| ID")), "")
    cols = [c.strip() for c in header.strip().strip("|").split("|")]
    if header and cols != SOURCE_HEADER:
        errors.append("sources table must have the columns: " + " | ".join(SOURCE_HEADER) +
                      " (older 8-column tables lack Via and Origin; add them)")
        return {}
    sources = {}
    for r in table_rows(body, 10):
        sid, title, pub, loc, published, accessed, access, via, typ, origin = r[:10]
        sources[sid] = {"access": access, "via": via, "type": typ, "origin": origin, "published": published,
                        "publisher": pub.lower(), "title": title}
        if not re.fullmatch(r"S\d+", sid):
            errors.append(f"source id '{sid}' should look like S1")
        if not (loc.startswith(("http://", "https://")) or loc.startswith(("knowledge/", "outputs/", "knowledge_base/"))):
            errors.append(f"{sid}: location must be an http(s) URL or a project file path, got '{loc[:40]}'")
        if access not in ACCESS:
            errors.append(f"{sid}: access must be one of {sorted(ACCESS)}")
        if via not in VIA:
            errors.append(f"{sid}: via must be one of {sorted(VIA)}")
        if typ not in TYPES:
            errors.append(f"{sid}: type must be one of {sorted(TYPES)}")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", origin):
            errors.append(f"{sid}: origin must be a short lowercase slug naming the underlying account (e.g. kodak-10k-2011)")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", accessed):
            errors.append(f"{sid}: accessed date must be YYYY-MM-DD")
        if not published:
            errors.append(f"{sid}: published date is empty (write 'undated' if unknown)")
        if not title:
            errors.append(f"{sid}: title is empty")
        # access must honestly describe what was inspected
        if access == "opened-full" and via != "raw":
            errors.append(f"{sid}: opened-full requires the complete original read raw (via raw); a model-generated extract "
                          f"is at most opened-partial")
        if access == "opened-partial" and via not in ("raw", "extract"):
            errors.append(f"{sid}: opened-partial needs via raw or extract")
        if access == "snippet-only" and via != "snippet":
            errors.append(f"{sid}: snippet-only must have via snippet")
        if access == "not-opened" and via != "none":
            errors.append(f"{sid}: not-opened must have via none")
    return sources


def parse_claim_sources(cell, cid, sources, errors):
    """Return list of (sid, role, effective_origin). Empty for 'needs source' or blank."""
    cell = cell.strip()
    if cell == "" or cell.lower() == "needs source":
        return []
    out = []
    for part in [p.strip() for p in cell.split(",") if p.strip()]:
        m = re.fullmatch(r"(S\d+):([a-z-]+)(?:@([a-z0-9-]+))?", part)
        if not m:
            errors.append(f"{cid}: source entry '{part}' must look like S1:direct or S5:secondary@origin")
            continue
        sid, role, override = m.groups()
        if sid not in sources:
            errors.append(f"{cid}: unknown source id {sid}")
            continue
        if role not in ROLES:
            errors.append(f"{cid}: role '{role}' for {sid} must be one of {sorted(ROLES)}")
            continue
        out.append((sid, role, override or sources[sid]["origin"]))
    return out


def check(text):
    errors, warnings = [], []
    for h in SECTIONS:
        if h not in text:
            errors.append(f"missing section: {h}")
    m = re.search(r"^Status:\s*(\S+)", text, re.M)
    status = m.group(1) if m else ""
    if status not in STATUSES:
        errors.append(f"Status must be one of {sorted(STATUSES)}, got '{status}'")
    if re.search(r"^(LINE|VISUAL|ACTION|ON-SCREEN TEXT|TRANSITION)\s*:", text, re.M) or re.search(r"^##+\s*(final )?script\b", text, re.I | re.M):
        errors.append("the brief contains script notation (LINE:/VISUAL:/... or a Script heading). Phase 4 produces no script")

    sources = parse_sources(text, errors)

    claims = {}
    verified_on_extract = []
    for r in table_rows(section(text, "## 3. Claims table"), 6):
        cid, claim, cls, srcs, st, notes = r[:6]
        if not re.fullmatch(CID, cid):
            errors.append(f"claim id '{cid}' should look like C1 or C1a")
        entries = parse_claim_sources(srcs, cid, sources, errors)
        claims[cid] = {"class": cls, "status": st, "entries": entries}
        if cls not in CLASSES:
            errors.append(f"{cid}: class must be one of {sorted(CLASSES)}")
            continue
        if st not in CLASSES[cls]:
            errors.append(f"{cid}: a {cls} cannot have status '{st}' (allowed: {sorted(CLASSES[cls])})")
        roles = {role for _, role, _ in entries}
        has_support = any(role in SUPPORT_ROLES for _, role, _ in entries)
        if cls in ("fact", "source-opinion") and not entries and st != "needs source":
            errors.append(f"{cid}: no source and status is not 'needs source'")
        if st == "needs source" and entries:
            errors.append(f"{cid}: status 'needs source' but sources are listed")
        if cls == "fact" and "basis" in roles:
            errors.append(f"{cid}: role 'basis' is for interpretations; a fact's sources are direct, secondary or indirect")
        if cls == "interpretation" and roles - {"basis"}:
            errors.append(f"{cid}: an interpretation's sources must have role 'basis' (the evidence it reasons from)")
        if cls == "hypothesis" and entries:
            warnings.append(f"{cid}: hypotheses normally cite no source; if one inspired it, say so in Notes")
        if cls == "fact" and re.search(r"\d", claim) and not entries:
            warnings.append(f"{cid}: numeric fact with no source")
        for sid, role, _ in entries:
            s = sources[sid]
            if role == "unread" and s["access"] in OPENED:
                errors.append(f"{cid}: {sid} is marked unread but its access is {s['access']}")
            if role in ("direct", "direct-part") and s["access"] not in OPENED:
                errors.append(f"{cid}: {sid} has role {role} but was not opened ({s['access']}); use unread")
            if role in ("direct", "direct-part") and s["type"] not in ("primary", "primary-limited"):
                errors.append(f"{cid}: role {role} needs a primary source; {sid} is {s['type']}. Use secondary or indirect")
            if role in ("secondary", "secondary-part", "indirect") and s["access"] not in OPENED:
                errors.append(f"{cid}: {sid} has role {role} but was not opened ({s['access']}); use unread")

        if st == "single-source":
            if cls in ("fact", "source-opinion") and not has_support:
                errors.append(f"{cid}: single-source needs at least one opened source that supports it (not only unread)")
            if cls == "fact" and has_support and roles <= {"indirect", "unread"}:
                warnings.append(f"{cid}: rests only on indirect evidence (reports of someone else's account)")
        if st == "disputed" and len({sid for sid, role, _ in entries if role != "unread"}) < 2:
            errors.append(f"{cid}: 'disputed' needs at least two listed sources that disagree")

        if st == "verified" and cls == "fact":
            part = [sid for sid, role, _ in entries if role.endswith("-part")]
            if part:
                errors.append(f"{cid}: 'verified' with part-supported sources ({', '.join(part)}); split the claim into "
                              f"independently verifiable components")
            direct_ok = [sid for sid, role, _ in entries if role == "direct" and sources[sid]["type"] == "primary"
                         and sources[sid]["access"] in OPENED]
            sec_origins = {org for sid, role, org in entries if role == "secondary" and sources[sid]["type"] == "secondary"
                           and sources[sid]["access"] in OPENED}
            if not direct_ok and len(sec_origins) < 2:
                why = []
                if any(role == "direct" and sources[sid]["type"] == "primary-limited" for sid, role, _ in entries):
                    why.append("the only direct source is primary-limited (abstract, preliminary or conference abstract)")
                if any(role == "indirect" for _, role, _ in entries):
                    why.append("indirect reports do not verify")
                n_sec = sum(1 for _, role, _ in entries if role == "secondary")
                if n_sec >= 2 and len(sec_origins) < 2:
                    why.append("the secondary sources share one underlying origin, so they count once")
                errors.append(f"{cid}: 'verified' needs a direct opened primary source covering the whole claim, or two "
                              f"secondary sources with different origins" + (" (" + "; ".join(why) + ")" if why else ""))
            counting = direct_ok or [sid for sid, role, _ in entries if role == "secondary"]
            if counting and all(sources[sid]["via"] == "extract" for sid in counting):
                verified_on_extract.append(cid)
        if len(claim.split()) > 60:
            warnings.append(f"{cid}: very long claim; split it")
        if re.search(r"[\"“][^\"”]{150,}[\"”]", claim):
            warnings.append(f"{cid}: long quotation in a claim")
    if verified_on_extract:
        warnings.append(f"{len(verified_on_extract)} verified claim(s) rest only on sources read through a model-generated "
                        f"extract, not the raw original: {', '.join(verified_on_extract)}")

    f4 = section(text, "## 4. Findings")
    for letter, cls in (("4a", "fact"), ("4b", "interpretation"), ("4c", "hypothesis"), ("4d", "source-opinion")):
        m = re.search(rf"### {letter}[^\n]*\n(.*?)(?=\n### |\Z)", f4, re.S)
        for cid in re.findall(rf"\b{CID}\b", m.group(1) if m else ""):
            if cid not in claims:
                errors.append(f"section {letter} lists unknown claim {cid}")
            elif claims[cid]["class"] != cls:
                errors.append(f"section {letter} lists {cid}, but its class is {claims[cid]['class']}")

    for heading, label in (("## 5. Angles", "angle"), ("## 8. Existing coverage", "coverage")):
        for cid in re.findall(rf"\b{CID}\b", section(text, heading)):
            if cid not in claims:
                errors.append(f"{label} section refers to unknown claim {cid}")
    angles = {}
    for line in section(text, "## 5. Angles").splitlines():
        am = re.match(r"-\s+(A\d+)\.", line.strip())
        if am:
            angles[am.group(1)] = [c for c in re.findall(rf"\b{CID}\b", line) if c in claims]
    for aid, deps in angles.items():
        for cid in deps:
            if claims[cid]["status"] == "needs source":
                warnings.append(f"{aid} relies on {cid}, which still needs a source")
        facts = [c for c in deps if claims[c]["class"] == "fact"]
        if facts and not any(claims[c]["status"] == "verified" for c in facts):
            warnings.append(f"{aid} has no verified fact among its supporting claims ({', '.join(facts)})")
    cov = section(text, "## 8. Existing coverage")
    for line in cov.splitlines():
        if re.search(r"\b\d[\d,.]*\s*(k|m|million|thousand|billion)?\s*(views|followers|likes|subscribers)\b", line, re.I):
            if not re.search(r"\bS\d+\b|unverified", line, re.I):
                errors.append("coverage line gives view/follower figures with no source id and no 'unverified': " + line.strip()[:70])

    if "IDEA-05" in (re.search(r"Triggered gates:[^\n]*", text) or [""])[0]:
        for sid, s in sources.items():
            if s["published"].lower() in ("undated", ""):
                errors.append(f"{sid}: IDEA-05 is triggered, so every source needs a publication date")
        if not re.search(r"as of\s+\d{4}-\d{2}-\d{2}", text, re.I):
            errors.append("IDEA-05 is triggered: state 'as of YYYY-MM-DD' in the brief")

    if status in ("RESEARCHED", "APPROVED"):
        if len(claims) < 5:
            errors.append(f"RESEARCHED brief needs at least 5 claims, found {len(claims)}")
        if not sources:
            errors.append("RESEARCHED brief has no sources")
        if len(re.findall(r"^-\s+A\d+\.\s+\S", section(text, "## 5. Angles"), re.M)) < 3:
            errors.append("RESEARCHED brief needs at least 3 angles (lines starting '- A1. ...')")
        for heading in ("## 6. Counterarguments", "## 7. Knowledge gaps"):
            if not re.search(r"^-\s+\S", section(text, heading), re.M):
                errors.append(f"{heading[:14]}: nothing written")
        if not re.search(r"^Central question:\s*[^*\s]", section(text, "## 2. Central question"), re.M):
            errors.append("central question is empty")
        if "*(who or what researched" in text:
            errors.append("section 0: researcher and tools not filled in")
        if "*(paywalls" in text:
            errors.append("section 0: 'Not accessed' not filled in")
        if not any(c["class"] == "hypothesis" for c in claims.values()):
            warnings.append("no hypotheses listed; creative guesses should be labelled as such")
    if status == "APPROVED" and "- [x]" not in text.lower():
        errors.append("APPROVED but the creator approval box is not ticked")
    return errors, warnings


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__)
        return 1
    errors, warnings = check(Path(argv[0]).read_text(encoding="utf-8"))
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
