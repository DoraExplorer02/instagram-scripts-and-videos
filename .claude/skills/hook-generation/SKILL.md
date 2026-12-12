---
name: hook-generation
description: Generate and compare opening hooks for a Reel, spread across different psychological mechanisms, each with its spoken line, on-screen text, first-frame visual and action, and its risk. Use when the user asks for hooks, openers, "the first 3 seconds", or wants to test angles before committing to a full script.
---

# Hook generation

Read first: `knowledge_base/creator_brief.md`, `CONTENT_RULES.md`, and these library files in `knowledge_base/storytelling_frameworks/`: 00 (algorithm and engagement words), 01 (curiosity gap), 02 (pattern interrupt), 03 (contrarian), 05 (data shock), 16 (relatability), 18 (physical delivery). Also read `knowledge_base/performance_insights.md` if it exists, and any research brief for the topic.

Write 10 hooks across different mechanisms, not variations of one idea. For each give:
- **Spoken:** the exact words
- **On screen:** text overlay
- **First frame:** what the viewer sees and what the creator physically does in second one
- **Mechanism:** with its library file number
- **Why it fits this audience**
- **Risk:** vagueness, payoff mismatch, credibility, or engagement bait

Rules: be concrete rather than vague curiosity bait. Every hook must be one the video can honestly pay off. No greetings and no generic AI openers (creator brief). Any number in a hook needs a source or gets cut.

Save to `outputs/hooks/<YYYY-MM-DD>_<topic-slug>.md` and recommend the top 3, with one line on why. Headless alternative: `python scripts/generate.py "<topic>" --hooks-only`.
