# Script evaluation rubric

Used by `scripts/evaluate.py` and the `critic` agent. Score each criterion 1–10 against this scale, quote the exact line that justifies the score, and give one concrete fix.

**Calibration:** 5 = an average Reel in this niche. 7 = clearly above average. 8 = top 10% of the niche. 9–10 = plausibly a breakout for this account. Don't reward length or polish. A score above 7 needs a quoted line that earns it.

## The six criteria

1. **Hook.** The first 1–3 seconds, spoken and visual together. Is it concrete and specific (not vague curiosity bait)? Would the target viewer stop scrolling? Does the first frame or action carry it with the sound off? (Library files 00, 01, 02, 16.)
2. **Retention.** Does the middle keep the viewer? Look for open loops and rehooks, payoff timing, and dead stretches where nothing new is promised or delivered. (Files 01, 07, 09, 17.)
3. **Pacing.** Is the spoken length right for the target duration (roughly 2.5 words per second)? Does sentence length vary? Is beat density right? Do the ACTION lines change often enough to hold the eye without constant motion? (Files 02, 18.)
4. **Originality.** Is this a different angle from the common takes and any reference videos? No copied wording or examples (CONTENT_RULES rule 7). Would someone who saw the reference call it "the same format", not "the same video"?
5. **Emotional payoff.** Does the ending deliver an earned feeling (awe, relief, recognition, surprise) and keep the hook's promise? A payoff that doesn't match the hook scores 3 or lower. (Files 05, 11, 16; CONTENT_RULES rule 8.)
6. **Audience relevance.** Does it fit the stated channel and audience? Is the viewer the protagonist? Will this specific audience recognise themselves in the details? (Files 16, 17.)

## Hard gates (separate from the scores)

- **Rules violations:** list every breach of `CONTENT_RULES.md`. Any breach means the script cannot ship as written, whatever its scores.
- **Unverified claims:** list every factual claim that has no source link or is marked "needs source", especially numbers. An accurate script with honest hedges beats a punchier one with an unverifiable stat. A link that doesn't match its claim counts as a rules violation.
- **Performance direction:** every beat has a LINE, a VISUAL, an ACTION (NONE when still) and a TRANSITION. Each VISUAL explains its line instead of decorating it (`creator_brief.md`). Props are listed up top.

## Verdict

- **ship:** no rules violations, no criterion below 6, overall 70+.
- **revise:** fixable problems. Give the top fixes in order of impact.
- **reject:** the core idea or angle doesn't work. Fixing lines won't save it.
