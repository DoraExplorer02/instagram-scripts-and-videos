---
name: content-research
description: Research a Reel topic before writing. Find what already performs on it, the gap this channel can fill, and the sourced facts behind it. Also adds a supplied source (video, paper, book, framework) to the knowledge base as a structured note. Use when the user gives a bare topic ("make a reel about X", "I have no idea, something on Y"), asks what's working on a topic, asks to study a creator, or shares a source to learn from.
---

# Content research

1. Restate the topic and which content area from `knowledge_base/creator_brief.md` it falls under. Check `knowledge_base/creator_analysis/` for an existing brief on it.
2. Delegate to the `researcher` agent with the topic, the channel, and anything the user supplied (links, files, transcripts).
3. When it returns, show the user:
   - the 3–5 strongest reference videos: the angle, hook and format, with views only if verified
   - the gap: what's overdone and the angle this channel could take
   - the key facts with source links, and any claim still marked "needs source"
4. Name the next step: pick an angle, then write with the `storytelling` or `hook-generation` skill, or run `python scripts/generate.py "<topic>" --reference knowledge_base/creator_analysis/<slug>.md`.

For a source the user wants added to the knowledge base, the researcher writes a note using the template in `knowledge_base/README.md`. Show the user the extracted principles and the access level, then ask before moving on.

Follow the working method in `CLAUDE.md`: explain, do, show, then propose the next step. Don't jump ahead to writing without the user's go-ahead.
