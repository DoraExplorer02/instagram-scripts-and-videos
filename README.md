# Viral script engine

Researches, writes, critiques and learns from Instagram Reel scripts for a personal visual-explainer channel.

## The five stages

1. **Knowledge base** (`knowledge_base/`): the creator brief, content rules, a library of 19 script formats and mechanisms, research notes and creator studies.
2. **Pattern recognition** (`scripts/analyse_video.py`): breaks a reference Reel down into its hook, beats, pacing, open loops, emotional triggers and the one feature it couldn't lose. Saves to `datasets/`.
3. **Script generation** (`scripts/generate.py`): writes an original script, or a batch of hooks, from a topic and optional reference analyses.
4. **Script evaluation** (`scripts/evaluate.py`): scores hook, retention, pacing, originality, emotional payoff and audience relevance, checks the content rules and sources, and logs to `experiments/results.csv`.
5. **Performance learning** (`scripts/learn.py`): logs real Reel results, compares them with the predicted scores, and writes `knowledge_base/performance_insights.md`. Every later script reads that file.

Inside Claude Code you can do all of this through the skills (`content-research`, `hook-generation`, `storytelling`, `script-evaluation`) and agents (`researcher`, `scriptwriter`, `critic`), with no API key.

## Setup for the Python scripts

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
cp .env.example .env        # then add your ANTHROPIC_API_KEY
winget install Gyan.FFmpeg  # needed for video analysis and transcription
```

The scripts call Claude Opus 5.5. The full knowledge base (about 66K tokens) is sent with every call and cached for an hour, so repeat calls cost much less than the first.

## Commands

```bash
# Stage 2: analyse a reference Reel (saved file, or a TikTok/YouTube URL)
.venv/Scripts/python scripts/analyse_video.py reel.mp4 --bucket high_performing --views 6200000 --creator-median-views 400000
.venv/Scripts/python scripts/analyse_video.py --transcript pasted.txt --name some-video
.venv/Scripts/python scripts/transcribe.py "https://www.youtube.com/watch?v=..." --save knowledge_base/viral_scripts/some-video

# Stage 3: generate
.venv/Scripts/python scripts/generate.py "why bridges don't collapse in the wind" --reference datasets/high_performing/some-reel
.venv/Scripts/python scripts/generate.py "how ASML became a monopoly" --hooks-only

# Stage 4: evaluate
.venv/Scripts/python scripts/evaluate.py outputs/final_scripts/2026-12-05_why-bridges-dont-collapse.md

# Stage 5: learn from real results
.venv/Scripts/python scripts/learn.py record outputs/final_scripts/<script>.md --url <reel> --views 48200 --shares 920 --saves 1400
.venv/Scripts/python scripts/learn.py distill
```

## Known limits

- Instagram links can't be downloaded automatically. Use Share > Download in the Instagram app and pass the file.
- On this PC, local Whisper is blocked by Windows Application Control. Transcripts come from platform captions (TikTok/YouTube) or from transcripts you paste.
- `generate.py` can't browse. It links only sources you pass in with `--reference`, and marks every other claim "needs source".
