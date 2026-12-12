"""Transcribe a saved video, or a TikTok/YouTube URL, locally with Whisper. No API key needed.

Examples:
  python scripts/transcribe.py downloads/reel.mp4
  python scripts/transcribe.py "https://www.youtube.com/watch?v=KnvlQIWrRDc" --save knowledge_base/viral_scripts/insideq
"""
import argparse
import importlib.util
import json
import re
import shutil
import tempfile
from pathlib import Path

from common import VIDEO_EYES, rel


def load_video_eyes():
    if not VIDEO_EYES.exists():
        raise SystemExit(f"Missing {VIDEO_EYES}. Clone social-media-skills/instagram-reel-to-script into the project root.")
    spec = importlib.util.spec_from_file_location("video_eyes", VIDEO_EYES)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def stamp(seconds):
    return f"{int(seconds // 60)}:{seconds % 60:04.1f}"


def transcribe(source):
    """Return video-eyes' transcript dict for a local file or URL."""
    ve = load_video_eyes()
    ve.need("ffmpeg")
    ve.need("ffprobe")
    work = tempfile.mkdtemp(prefix="transcribe-")
    try:
        src = ve.fetch_url(source, work) if re.match(r"https?://", source) else source
        if not Path(src).is_file():
            raise SystemExit(f"File not found: {source}")
        return ve.transcribe(src, ve.probe(src)["has_audio"], work)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def as_text(transcript):
    return "\n".join(f"[{stamp(s['start'])}] {s['text']}" for s in transcript["segments"])


def main():
    ap = argparse.ArgumentParser(description="Transcribe a video file or TikTok/YouTube URL.")
    ap.add_argument("source", help="video file path or URL (Instagram links usually need Share > Download first)")
    ap.add_argument("--save", help="folder to write transcript.txt and transcript.json into")
    args = ap.parse_args()

    transcript = transcribe(args.source)
    if not transcript["segments"]:
        raise SystemExit(transcript.get("note", "No speech found."))
    text = as_text(transcript)
    if args.save:
        out = Path(args.save)
        out.mkdir(parents=True, exist_ok=True)
        (out / "transcript.txt").write_text(text + "\n", encoding="utf-8")
        (out / "transcript.json").write_text(json.dumps(transcript, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved {rel(out / 'transcript.txt')} ({transcript['source']})")
    else:
        print(text)


if __name__ == "__main__":
    main()
