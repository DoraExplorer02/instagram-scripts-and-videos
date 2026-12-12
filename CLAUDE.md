# Personal Visual Explainer: viral script engine

An engine for researching, writing, critiquing and learning from Instagram Reel scripts for the creator's visual-explainer channel. There is also a what-if series and a personal account.

## Read before any content work

- `knowledge/PLAYBOOK.md`: start here. What we are making, pipeline and which skill to use when, research findings so far, where all data lives, open decisions
- `knowledge_base/creator_brief.md`: role, content areas, style references, visual and research standards
- `CONTENT_RULES.md`: hard rules, never crossed
- `WORKFLOW.md`: topic, then research, then gap, then script, then performance direction, then rules check

## Working method (the creator's instruction)

Work step by step. For each task: explain what you'll do, do it, show the result, then name the next practical step. Don't move to a later stage without the creator's approval. The current stage is **building the knowledge base** from sources the creator provides. Don't start generating scripts until they say so.

## The five stages

| Stage | Claude Code (no API key) | Headless script (needs `.env` key) |
|---|---|---|
| 1. Knowledge base | `content-research` skill → `researcher` agent; notes use the template in `knowledge_base/README.md` | n/a |
| 2. Pattern recognition | `researcher` agent + `scripts/analyse_video.py --no-llm` | `scripts/analyse_video.py` |
| 3. Script generation | `storytelling` / `hook-generation` skills → `scriptwriter` agent | `scripts/generate.py` |
| 4. Script evaluation | `script-evaluation` skill → `critic` agent | `scripts/evaluate.py` |
| 5. Performance learning | `scripts/learn.py record` (no key), then `learn.py distill` (key) | same |

Scripts run with `.venv/Scripts/python scripts/<name>.py`. Every script uses the same notation: LINE, VISUAL, ACTION, ON-SCREEN TEXT and TRANSITION per beat, plus a Sources section (see `SCRIPT_LAYOUT` in `scripts/generate.py`).

## Ground rules

- Never invent statistics, quotes, view counts or source links. Mark unsourced claims "needs source".
- State your access level honestly. Never claim to have watched or read something you couldn't access.
- The format library is a toolbox chosen per idea, never one fixed template.

## Constraints on this machine

- Instagram pages are behind a login wall for web fetches. Third-party Instagram scraper or mirror sites are blocked by the permission system as unauthorised access. Get video files via Instagram Share > Download.
- `ffmpeg` is installed via WinGet but not on PATH (`scripts/measure_video.py` finds it; set `FFMPEG_DIR` or add it to PATH for `analyse_video.py` and `transcribe.py`).
- Local Whisper transcription (faster-whisper) is blocked by Windows Application Control. For TikTok/YouTube URLs, transcripts come from platform captions via yt-dlp. Otherwise ask the creator to paste the transcript and use `analyse_video.py --transcript`.
- The cloned `instagram-reel-to-script/` repo stays in the project root, because moving it into `.claude/skills/` was denied while the folder was in use. `scripts/common.py` points at it there.

## Build direction (added 2026-12-05)

The project is evolving into a full content-production system (strategist, creative director, scriptwriter, production director, critic, analyst). Read `MASTER_BUILD_INSTRUCTIONS.md` (source of truth) and `PROGRESS.md` (current phase, test results, next steps) before development work. Knowledge retrieval: `scripts/retrieve.py`. Account profiles: `knowledge/accounts/`. The earlier "don't generate scripts yet" instruction applies until the creator approves a direction; retrieval and planning tools can be built now.
