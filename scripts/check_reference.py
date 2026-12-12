"""Check a filled-in reference-video analysis for honesty and structure. Standard library only.

usage: .venv/Scripts/python -I scripts/check_reference.py <analysis.md>
Exit code 0 = no errors (warnings may exist), 1 = errors found.
It cannot tell whether an observation is true. It checks that the file keeps observations and hypotheses apart,
states its access level, and does not claim to have seen what the access level cannot show.
"""
import re
import sys
from pathlib import Path

ACCESS = {"watched-file", "frames-and-audio-measured", "transcript-only", "metadata-only"}
HEADINGS = ["## 0. Source and access", "## 1. Beat map", "## 2. Observations", "## 3. Hypotheses",
            "## 4. Reusable principles", "## 5. Do not copy", "## 6. Unobserved", "## 7. Card candidates"]
WHY_WORDS = re.compile(r"\b(because|so that|which makes|which is why|works|worked|causes?|caused|leads? to|drives?|"
                       r"is effective|hooks? the viewer|keeps? (people|viewers))\b", re.I)
TAGS = {"visual", "audio", "text", "structure", "delivery"}
NO_VISUAL = {"transcript-only", "metadata-only"}
NO_AUDIO = {"transcript-only", "metadata-only"}


def section(text, heading):
    m = re.search(re.escape(heading) + r".*?\n(.*?)(?=\n## |\Z)", text, re.S)
    return m.group(1) if m else ""


def bullets(body, prefix):
    return [l.strip() for l in body.splitlines() if re.match(rf"-\s+{prefix}\d+\.", l.strip())]


def check(text):
    errors, warnings = [], []
    for h in HEADINGS:
        if h not in text:
            errors.append(f"missing section: {h}")
    src = section(text, "## 0. Source and access")
    m = re.search(r"Access level:\s*(.+)", src)
    level = (m.group(1).strip().strip("<>").lower() if m else "")
    if level not in ACCESS:
        errors.append(f"access level must be one of {sorted(ACCESS)}, got '{level}'")
    for field in ("What was NOT accessed", "Performance", "Link or file"):
        m = re.search(rf"{field}:\s*(.*)", src)
        if not m or not m.group(1).strip() or m.group(1).strip().startswith("*("):
            errors.append(f"section 0: '{field}' is empty")
    perf = re.search(r"Performance:\s*(.*)", src)
    if perf and re.search(r"\d", perf.group(1)) and not re.search(r"unverified|source|via|from|as of|\d{4}", perf.group(1), re.I):
        errors.append("performance figures need a source or date, or the word 'unverified'")

    obs = bullets(section(text, "## 2. Observations"), "O")
    hyp = bullets(section(text, "## 3. Hypotheses"), "H")
    obs_ids = {re.match(r"-\s+(O\d+)\.", o).group(1) for o in obs}
    if not obs:
        errors.append("no observations (O1, O2, ...) found")
    for o in obs:
        oid = re.match(r"-\s+(O\d+)\.", o).group(1)
        if not re.search(r"\[evidence:\s*[^\]]+\]", o):
            errors.append(f"{oid}: no [evidence: ...] tag")
        tag = re.search(r"\[(visual|audio|text|structure|delivery)\]", o)
        if not tag:
            errors.append(f"{oid}: no type tag {sorted(TAGS)}")
        elif tag.group(1) == "visual" and level in NO_VISUAL:
            errors.append(f"{oid}: visual observation, but access level is {level} (nothing was seen)")
        elif tag.group(1) in ("audio", "delivery") and level in NO_AUDIO:
            errors.append(f"{oid}: {tag.group(1)} observation, but access level is {level} (nothing was heard)")
        claim = re.sub(r"\[evidence:[^\]]*\]", "", o)
        if WHY_WORDS.search(claim):
            warnings.append(f"{oid}: contains explanation language ('{WHY_WORDS.search(claim).group(0)}'); move the why to a hypothesis")
    for h in hyp:
        hid = re.match(r"-\s+(H\d+)\.", h).group(1)
        refs = re.search(r"\[from:\s*([^\]]+)\]", h)
        if not refs:
            errors.append(f"{hid}: no [from: O#] link")
        else:
            bad = [r.strip() for r in refs.group(1).split(",") if r.strip() not in obs_ids]
            if bad:
                errors.append(f"{hid}: refers to unknown observation(s) {bad}")
        if "alternative:" not in h.lower():
            errors.append(f"{hid}: no 'Alternative:' explanation")
        if "test:" not in h.lower():
            warnings.append(f"{hid}: no 'Test:'")
        if re.search(r"confidence:\s*high", h, re.I):
            errors.append(f"{hid}: confidence 'high' is not allowed from reference videos alone")

    # observations that look invented: exact quotes need access beyond metadata
    if level == "metadata-only" and re.search(r"[\"“][^\"”]{10,}[\"”]", section(text, "## 1. Beat map")):
        errors.append("beat map contains quoted lines, but access level is metadata-only")
    princ = section(text, "## 4. Reusable principles")
    videos = re.findall(r"\b(?:videos?|references?)\b[^\n]*?(\d+)", princ, re.I)
    for line in princ.splitlines():
        line = line.strip()
        if line.startswith("- ") and len(line) > 3 and not line.startswith("- TEST:") and "none yet" not in princ.lower():
            if not re.search(r"seen in\s+\d+\s+videos|observed in\s+\d+\s+videos|\[videos:\s*[^\]]+\]", line, re.I):
                warnings.append("principle without a video count ('seen in N videos' or [videos: ...]): " + line[:60])
            else:
                m = re.search(r"(?:seen|observed) in\s+(\d+)\s+videos", line, re.I)
                if m and int(m.group(1)) < 3:
                    errors.append("principle claims a pattern from fewer than 3 videos; mark it 'TEST:' instead: " + line[:60])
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
