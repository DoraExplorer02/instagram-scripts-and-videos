"""Stage 2: pattern recognition. Break a reference Reel down into why it works and save it to datasets/.

Examples:
  python scripts/analyse_video.py downloads/reel.mp4 --bucket high_performing --views 6200000 \
      --creator-median-views 400000 --url https://www.instagram.com/reel/XXXX/
  python scripts/analyse_video.py --transcript pasted.txt --name insideq-script-course --bucket high_performing
  python scripts/analyse_video.py downloads/reel.mp4 --no-llm      # frames + transcript only, no API call
"""
import argparse
import base64
import json
import os
import re
import shutil
import sys
from pathlib import Path

from pydantic import BaseModel

from common import BUCKETS, DATASETS, ask_structured, doctrine, now_iso, rel, slugify
from transcribe import as_text, load_video_eyes

MAX_HOOK_FRAMES = 6
METRICS = ("url", "creator", "posted_at", "views", "likes", "comments", "shares", "saves",
           "followers", "creator_median_views")


class Beat(BaseModel):
    start: str
    end: str
    job: str
    said: str
    visual: str


class VideoAnalysis(BaseModel):
    summary: str
    hook_spoken: str
    hook_visual: str
    hook_mechanism: str
    formats_used: list[str]
    beats: list[Beat]
    pacing: str
    open_loops: list[str]
    emotional_triggers: list[str]
    share_trigger: str
    save_trigger: str
    comment_trigger: str
    driver: str
    transferable_patterns: list[str]
    do_not_copy: list[str]
    outlier_assessment: str
    unobserved: list[str]


def run_video_eyes(source, out):
    ve = load_video_eyes()
    if os.name == "nt":
        # video-eyes builds its contact sheet with os.symlink, which needs admin rights on Windows.
        ve.os.symlink = shutil.copyfile
    sys.argv = ["video-eyes", source, "--out", str(out)]
    ve.main()
    return json.loads((out / "timeline.json").read_text(encoding="utf-8"))


def image(path):
    data = base64.standard_b64encode(path.read_bytes()).decode("ascii")
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}}


def build_content(record_dir, metadata, timeline, transcript_text):
    parts = [f"<video_record>\n{json.dumps(metadata, indent=2)}\n</video_record>"]
    images = []
    if timeline:
        summary = {k: timeline.get(k) for k in ("video", "pacing", "hook_window", "audio")}
        summary["shots"] = [{k: s[k] for k in ("shot", "start", "end", "said")} for s in timeline["shots"]]
        summary["frames"] = [{k: f[k] for k in ("t", "why", "file", "ocr_hint") if k in f} for f in timeline["frames"]]
        parts.append(f"<timeline>\n{json.dumps(summary, indent=2, ensure_ascii=False)}\n</timeline>")
        if timeline.get("contact_sheet"):
            images.append(image(record_dir / timeline["contact_sheet"]))
        hook = [f for f in timeline["frames"] if f["why"] == "hook window"][:MAX_HOOK_FRAMES]
        images += [image(record_dir / f["file"]) for f in hook]
        if images:
            parts.append("The images that follow are the contact sheet (every sampled frame in timeline order) "
                         "and then the hook-window frames in order.")
    else:
        parts.append("<timeline>No video was supplied, only a transcript. You cannot see visuals, cuts or "
                     "on-screen text.</timeline>")
    parts.append(f"<transcript>\n{transcript_text or 'No speech transcribed.'}\n</transcript>")
    parts.append("""Study this Reel to learn why it works, so the creator can reuse the mechanism on their own topic.
- Describe only what the transcript, timeline and frames show. Motion between frames is inferred: say so.
  List everything you couldn't observe under unobserved.
- Map the hook and structure onto the library files by stem.
- driver: the one or two features the video could not lose without failing (counterfactual test).
- transferable_patterns: mechanisms reusable on a different topic.
- do_not_copy: wording, examples, footage and audio whose reuse would breach CONTENT_RULES rule 7 or
  Instagram's originality rule.
- outlier_assessment: judge only from the metrics in video_record. A single video without the creator's
  usual views is a reference, not a proven outlier. Say so when the baseline is missing.""")
    return [{"type": "text", "text": "\n\n".join(parts)}, *images]


def render(name, metadata, a):
    bullets = lambda items: [f"- {i}" for i in items] or ["- None"]
    out = [f"# Reel analysis: {name}", "",
           *[f"- **{k.replace('_', ' ')}:** {v}" for k, v in metadata.items()], "",
           "## Summary", "", a.summary, "",
           "## Hook", "", f"- **Spoken:** {a.hook_spoken}", f"- **Visual:** {a.hook_visual}",
           f"- **Mechanism:** {a.hook_mechanism}", "",
           "## Formats used", "", *bullets(a.formats_used), "",
           "## Beat sheet", "", "| Time | Job | Said | Visual |", "|---|---|---|---|",
           *[f"| {b.start}–{b.end} | {b.job} | {b.said.replace('|', '/')} | {b.visual.replace('|', '/')} |" for b in a.beats], "",
           "## Pacing", "", a.pacing, "",
           "## Open loops", "", *bullets(a.open_loops), "",
           "## Emotional triggers", "", *bullets(a.emotional_triggers), "",
           "## Engagement triggers", "", f"- **Share:** {a.share_trigger}", f"- **Save:** {a.save_trigger}",
           f"- **Comment:** {a.comment_trigger}", "",
           "## Driver", "", a.driver, "",
           "## Transferable patterns", "", *bullets(a.transferable_patterns), "",
           "## Do not copy", "", *bullets(a.do_not_copy), "",
           "## Outlier assessment", "", a.outlier_assessment, "",
           "## Not observed", "", *bullets(a.unobserved)]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Analyse a reference Reel and save it to datasets/.")
    ap.add_argument("source", nargs="?", help="video file, or TikTok/YouTube URL")
    ap.add_argument("--transcript", help="analyse a pasted transcript (.txt) instead of a video")
    ap.add_argument("--bucket", choices=BUCKETS, default="high_performing")
    ap.add_argument("--name", help="folder name for this record (default: from the file name or URL)")
    ap.add_argument("--no-llm", action="store_true", help="only extract frames and transcript")
    for m in METRICS:
        ap.add_argument(f"--{m.replace('_', '-')}", dest=m)
    args = ap.parse_args()
    if bool(args.source) == bool(args.transcript):
        ap.error("give either a video source or --transcript, not both")

    origin = args.source or args.transcript
    is_url = re.match(r"https?://", origin)
    name = slugify(args.name or (origin.split("://", 1)[1] if is_url else Path(origin).stem))
    record = DATASETS / args.bucket / name
    record.mkdir(parents=True, exist_ok=True)

    metadata = {m: getattr(args, m) for m in METRICS if getattr(args, m)}
    metadata.update(source=origin, recorded_at=now_iso())
    (record / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    if args.source:
        timeline = run_video_eyes(args.source, record)
        transcript_text = as_text(timeline["transcript"])
    else:
        timeline = None
        transcript_text = Path(args.transcript).read_text(encoding="utf-8")
    (record / "transcript.txt").write_text(transcript_text + "\n", encoding="utf-8")

    if args.no_llm:
        print(f"Saved frames and transcript to {rel(record)}. Run again without --no-llm to analyse.")
        return

    analysis = ask_structured(doctrine(), build_content(record, metadata, timeline, transcript_text), VideoAnalysis)
    (record / "analysis.json").write_text(analysis.model_dump_json(indent=2), encoding="utf-8")
    (record / "analysis.md").write_text(render(name, metadata, analysis), encoding="utf-8")
    print(f"Saved {rel(record / 'analysis.md')}")


if __name__ == "__main__":
    main()
