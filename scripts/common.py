"""Shared paths, knowledge-base loading, results log and Claude calls for the script engine."""
import csv
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import anthropic
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

KB = ROOT / "knowledge_base"
FRAMEWORKS = KB / "storytelling_frameworks"
BRIEF = KB / "creator_brief.md"
RUBRIC = KB / "evaluation_rubric.md"
INSIGHTS = KB / "performance_insights.md"
RULES = ROOT / "CONTENT_RULES.md"
DATASETS = ROOT / "datasets"
BUCKETS = ("high_performing", "low_performing", "own_content")
HOOKS_DIR = ROOT / "outputs" / "hooks"
SCRIPTS_DIR = ROOT / "outputs" / "final_scripts"
RESULTS_CSV = ROOT / "experiments" / "results.csv"
VIDEO_EYES = ROOT / "instagram-reel-to-script" / "scripts" / "video-eyes.py"

MODEL = os.environ.get("SCRIPT_ENGINE_MODEL", "claude-opus-5-5")
FALLBACK_BETA = "server-side-fallback-2026-07-01"

CHANNELS = {
    "explainer": "Visual explainer covering science, AI and technology, engineering, startups and business, "
                 "economics, and ideas that explain how the world works. The creator appears on camera and "
                 "speaks directly to the viewer, with explanatory visuals.",
    "whatif": "'What if' speculative science and history series. AI-generated visuals with a real, "
              "consistent human narrator (voiceover or on camera). AI is disclosed and is never "
              "presented as a real person.",
    "personal": "The creator's personal account.",
}

CRITERIA = ("hook", "retention", "pacing", "originality", "emotional_payoff", "audience_relevance")

RESULT_COLUMNS = [
    "created_at", "script_file", "topic", "channel", "formats", "hook",
    *[f"score_{c}" for c in CRITERIA], "overall", "verdict", "rules_pass",
    "posted_url", "posted_at", "views", "likes", "comments", "shares", "saves",
    "avg_watch_time_s", "followers_gained", "metrics_collected_at",
]

ENGINE_ROLE = (
    "You are the writing and analysis engine behind a creator's Instagram Reels channels. "
    "The documents below are the creator's knowledge base: their brief, hard content rules, a library of "
    "script formats and psychological mechanisms (each tagged with how well its claims are "
    "sourced), and lessons learned from the creator's own posted Reels. Treat the formats as a "
    "toolbox chosen per idea, never a single template. The content rules are non-negotiable. "
    "Respect the evidence tags: do not present a claim the library marks as folklore or "
    "inference as established fact."
)


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slugify(text, limit=60):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:limit].rstrip("-") or "untitled"


def rel(path):
    path = Path(path).resolve()
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def _document(path):
    return f'<document path="{rel(path)}">\n{Path(path).read_text(encoding="utf-8")}\n</document>'


def doctrine():
    """System prompt shared by every call. Identical bytes across scripts, so one cache serves all."""
    docs = [BRIEF, RULES, FRAMEWORKS / "INDEX.md"]
    docs += sorted(p for p in FRAMEWORKS.glob("*.md") if p.name != "INDEX.md")
    if INSIGHTS.exists():
        docs.append(INSIGHTS)
    body = "\n\n".join(_document(p) for p in docs)
    return [
        {"type": "text", "text": ENGINE_ROLE},
        {"type": "text", "text": body, "cache_control": {"type": "ephemeral", "ttl": "1h"}},
    ]


def _client():
    return anthropic.Anthropic()


def _request(system, content, effort, max_tokens):
    return dict(
        model=MODEL,
        max_tokens=max_tokens,
        betas=[FALLBACK_BETA],
        system=system,
        messages=[{"role": "user", "content": content}],
        output_config={"effort": effort},
        fallbacks="default",
    )


def _check(message):
    if message.stop_reason == "refusal":
        details = getattr(message, "stop_details", None)
        category = getattr(details, "category", None) if details else None
        sys.exit(f"Claude declined this request (category: {category}). Rephrase the input and retry.")
    if message.stop_reason == "max_tokens":
        print("warning: output hit max_tokens and may be cut off", file=sys.stderr)


def ask_structured(system, content, schema, *, effort="high", max_tokens=32000):
    """Stream a request whose answer must match a pydantic model; return the validated instance."""
    try:
        with _client().beta.messages.stream(output_format=schema, **_request(system, content, effort, max_tokens)) as stream:
            message = stream.get_final_message()
    except anthropic.AuthenticationError:
        sys.exit("No valid Anthropic credentials. Set ANTHROPIC_API_KEY in .env (see README).")
    except anthropic.APIConnectionError:
        sys.exit("Could not reach the Anthropic API. Check your connection.")
    _check(message)
    if message.parsed_output is None:
        sys.exit("Claude's reply did not match the expected structure. Retry the command.")
    return message.parsed_output


def read_results():
    if not RESULTS_CSV.exists():
        return []
    with RESULTS_CSV.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write_results(rows):
    RESULTS_CSV.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=RESULT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: row.get(c, "") for c in RESULT_COLUMNS})


def front_matter(path):
    """Read the `key: value` header that generate.py writes between the first two '---' lines."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip().strip('"')
    return meta
