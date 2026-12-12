# Creative approaches (Phase 3)

A flexible toolbox, not a set of templates. Each file in `approaches/` describes one way to present an idea across six dimensions: narrative structure, tone, visual presentation, camera, editing and sound, plus strengths, limitations, production needs and evidence status. The 19 script formats in `knowledge_base/storytelling_frameworks/` stay as they are; each approach points to the formats it usually draws on.

## Use
`.venv/Scripts/python -I scripts/choose_approach.py --topic "..." --account ai-video|personal-creator`
Prints a PROPOSAL with three options, how they combine, what was not offered and why, the knowledge cards to load next (including any triggered ethics gate), and a decision block for the creator. Add `--json` for machine output.

## Creator control (part of the workflow, Phase 5 will store the decision)
- `--prefer ID` puts an approach first. `--exclude ID` removes one. `--force ID` offers one the account profile would normally rule out.
- `--no-camera`, `--max-load low|medium|high`, `--available a,b` describe what you can actually produce.
- `--tone "..."` replaces the proposed tone. `--blend A,B` shows two approaches side by side with a combination note.
- Nothing is approved by the tool. The creator approves, blends, changes, brings their own idea or footage, or asks for another round. Their choice wins, and the rest of the plan adapts.

## Adding or editing an approach
Copy an existing file. Required front matter: id, name, family, account_fit_ai_video and account_fit_personal_creator (0 to 3; 0 means the account profile rules it out), video_types, keywords, needs, production_load, pairs_with, conflicts_with, cards, formats. Required sections: Structure, Tone, Visual presentation, Camera, Editing, Sound, Strengths, Limitations, Evidence. In Visual presentation, Camera and other sections, bullets starting `ai-video:`, `personal-creator:` or `both:` apply to that account only. `scripts/test_choose_approach.py` checks that every cross-reference (cards, pairs, conflicts) resolves.

## Evidence status
The approaches are our recommendations. Where a card gives observed or researched support it is listed in `cards`, and each card keeps its own label. None of these approaches is shown to cause views. Do not upgrade a label without evidence.

## Reference-video analysis
`REFERENCE_ANALYSIS_TEMPLATE.md` is the template; `scripts/check_reference.py` checks a filled copy. Rules it enforces: an access level is stated and limits what may be claimed (a transcript-only analysis cannot contain visual observations); every observation has evidence; every hypothesis links to observations, names an alternative explanation and is never "high" confidence; a "pattern" needs 3 videos, otherwise it is a `TEST:` idea. The checker cannot judge truth; it only keeps the structure honest. No analysis of a video may be written without access to that video, its frames, its audio measurements or its transcript.
