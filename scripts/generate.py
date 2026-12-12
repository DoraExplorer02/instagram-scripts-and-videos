"""Stage 3: generate an original Reel script (or a batch of hooks) from a topic.

Examples:
  python scripts/generate.py "why you can't stop overthinking at night" --channel explainer
  python scripts/generate.py "what if humans never needed sleep" --channel whatif \
      --reference datasets/high_performing/time-traveller-pov --reference knowledge_base/creator_analysis/sleep.md
  python scripts/generate.py "dopamine detox myths" --hooks-only --n-hooks 12
"""
import argparse
from pathlib import Path

from pydantic import BaseModel

from common import (CHANNELS, HOOKS_DIR, MODEL, ROOT, SCRIPTS_DIR, ask_structured, doctrine,
                    now_iso, rel, slugify)


class GeneratedScript(BaseModel):
    title: str
    formats_used: list[str]
    hook: str
    script_markdown: str


class Hook(BaseModel):
    spoken: str
    on_screen_text: str
    first_frame_action: str
    mechanism: str
    why_it_works: str
    risk: str


class HookBatch(BaseModel):
    hooks: list[Hook]


SCRIPT_LAYOUT = """script_markdown must use exactly these sections:
## Strategy
Format(s) chosen and why this topic's tension suits them. The angle, and how it differs from the
references (or a plain statement that no reference research was supplied). The audience assumed.
## Hook options
The main hook plus 3 alternatives, each using a different mechanism, each naming its library file.
## Props and setup
Everything the creator needs to prepare, or "None".
## Script
One block per beat:
**[m:ss–m:ss] Beat name**
LINE: "exact words"
VISUAL: what the viewer sees and its type (animation, diagram, footage, map, chart, demonstration
or text), and how it explains this line rather than decorating it
ACTION: the creator's gesture, prop or movement tied to a word in the line (or NONE)
ON-SCREEN TEXT: text overlay (or NONE)
TRANSITION: how the screen changes into the next beat, and why that change helps
## Caption
## Sources
Every factual claim in the script, each with a source link taken from the references, or marked
"needs source" when no supplied reference backs it. Never invent a link.
## Rules check
One line per CONTENT_RULES.md rule that is relevant, with pass or the fix made."""


def load_references(paths):
    blocks = []
    for raw in paths:
        path = (ROOT / raw) if not Path(raw).is_absolute() else Path(raw)
        if path.is_dir():
            files = [f for f in ("analysis.md", "transcript.txt") if (path / f).exists()]
            if not files:
                raise SystemExit(f"{raw}: no analysis.md or transcript.txt inside. Run analyse_video.py first.")
            text = "\n\n".join((path / f).read_text(encoding="utf-8") for f in files)
        elif path.is_file():
            text = path.read_text(encoding="utf-8")
        else:
            raise SystemExit(f"Reference not found: {raw}")
        blocks.append(f'<reference source="{rel(path)}">\n{text}\n</reference>')
    return blocks


def task_header(args):
    lines = [
        f"Topic: {args.topic}",
        f"Channel: {CHANNELS[args.channel]}",
        f"Audience: {args.audience or 'infer from the channel and state who you assumed'}",
    ]
    if args.format:
        lines.append(f"Requested format(s): {', '.join(args.format)}. Use them unless they clearly don't fit, and say why.")
    return "\n".join(lines)


def script_prompt(args, references):
    refs = "\n\n".join(references) if references else (
        "No reference research was supplied. Write from the knowledge base, and say in the Strategy "
        "section that the angle has not been checked against what currently performs on this topic.")
    return f"""<task>
Write one original Instagram Reel script.
{task_header(args)}
Target spoken length: {args.duration} seconds (about {round(args.duration * 2.5)} words).
</task>

<references>
{refs}
</references>

Work through it like this:
1. Choose the format, or combination of formats, from the library that best carries this topic's
   natural tension. If references are supplied, name what made them work and what is overdone,
   then take a different angle (WORKFLOW step 2). Keep their structure and strategy if useful, never their wording.
2. Make the hook concrete and specific rather than vague curiosity bait (files 00, 01, 16).
3. Explain one central idea, building it step by step with a concrete example or analogy, as the
   creator brief describes. Plan the visual for every beat as part of the explanation.
4. Tie gestures to specific words (file 18). Change the ACTION and VISUAL only when the change helps
   understanding or attention; constant motion cancels itself out.
5. Accuracy comes first. If you can't stand behind a number, soften it or cut it. Separate facts
   from hypotheses, and list every claim under Sources.
6. The CTA and caption must follow file 00's engagement-bait rules.

formats_used lists the library file stems you used (for example "16_emotional_relatability_self_recognition").
hook is the main spoken hook line, verbatim.
{SCRIPT_LAYOUT}"""


def hooks_prompt(args):
    return f"""<task>
Write {args.n_hooks} candidate hooks for an Instagram Reel.
{task_header(args)}
</task>

Spread the hooks across different mechanisms from the library (curiosity gap, pattern interrupt,
contrarian, data shock, relatability and others). Don't write variations of one idea. For each hook give:
the spoken line; the on-screen text; the first-frame action (what the creator physically does in second
one, per file 18); the mechanism with its library file; why it should work for this audience; and the
main risk (vagueness, payoff mismatch, credibility, engagement bait). Every hook must be one the video
can honestly pay off."""


def render_hooks(args, batch):
    out = [f"# Hooks: {args.topic}", "",
           f"- Channel: {args.channel}", f"- Generated: {now_iso()} with {MODEL}", ""]
    for i, h in enumerate(batch.hooks, 1):
        out += [f"## {i}. {h.spoken}", "",
                f"- **On screen:** {h.on_screen_text}",
                f"- **First frame:** {h.first_frame_action}",
                f"- **Mechanism:** {h.mechanism}",
                f"- **Why it works:** {h.why_it_works}",
                f"- **Risk:** {h.risk}", ""]
    return "\n".join(out)


def render_script(args, result):
    header = ["---",
              f"topic: {args.topic}",
              f"channel: {args.channel}",
              f"formats: {', '.join(result.formats_used)}",
              f'hook: "{result.hook.replace(chr(34), chr(39))}"',
              f"generated_at: {now_iso()}",
              f"model: {MODEL}",
              "---", "",
              f"# {result.title}", ""]
    return "\n".join(header) + result.script_markdown.strip() + "\n"


def main():
    ap = argparse.ArgumentParser(description="Generate a Reel script or hooks from a topic.")
    ap.add_argument("topic")
    ap.add_argument("--channel", choices=sorted(CHANNELS), default="explainer")
    ap.add_argument("--audience", help="who the Reel is for, in one line")
    ap.add_argument("--format", action="append", help="library file stem to use; repeatable")
    ap.add_argument("--reference", action="append", default=[],
                    help="a datasets/<bucket>/<slug> folder or a research .md file; repeatable")
    ap.add_argument("--duration", type=int, default=40, help="target spoken seconds (default 40)")
    ap.add_argument("--hooks-only", action="store_true", help="write a batch of hooks instead of a script")
    ap.add_argument("--n-hooks", type=int, default=10)
    args = ap.parse_args()

    stamp = now_iso()[:10]
    if args.hooks_only:
        batch = ask_structured(doctrine(), hooks_prompt(args), HookBatch)
        path = HOOKS_DIR / f"{stamp}_{slugify(args.topic)}.md"
        text = render_hooks(args, batch)
    else:
        result = ask_structured(doctrine(), script_prompt(args, load_references(args.reference)), GeneratedScript)
        path = SCRIPTS_DIR / f"{stamp}_{slugify(args.topic)}.md"
        text = render_script(args, result)

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"Saved {rel(path)}")
    if not args.hooks_only:
        print(f"Next: python scripts/evaluate.py {rel(path)}")


if __name__ == "__main__":
    main()
