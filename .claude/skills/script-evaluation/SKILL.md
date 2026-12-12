---
name: script-evaluation
description: Score a Reel script on hook, retention, pacing, originality, emotional payoff and audience relevance, check it against the content rules, sources and visual track, log the result for performance learning, and suggest fixes. Use when the user asks to review, rate, critique or improve a script, or after a new script is written.
---

# Script evaluation

1. Delegate to the `critic` agent with the script path. It scores against `knowledge_base/evaluation_rubric.md`, writes `<script>.eval.json`, and logs it with `scripts/evaluate.py --from-json`, which also writes `<script>.eval.md`.
2. Show the user the overall score, the verdict, the per-criterion scores, any rules violations or unsourced claims, and the top three fixes.
3. Offer to apply the fixes, then re-evaluate. Stop after three rounds, or when the verdict is "ship".

After the Reel is posted, remind the user to log its real numbers. Over time this is what teaches the engine what works for their audience:

```bash
.venv/Scripts/python scripts/learn.py record <script.md> --url <reel-url> --views N --likes N --comments N --shares N --saves N
.venv/Scripts/python scripts/learn.py distill   # once 3+ Reels are logged
```

Headless alternative to the critic agent: `python scripts/evaluate.py <script.md>`. It needs an Anthropic API key.
