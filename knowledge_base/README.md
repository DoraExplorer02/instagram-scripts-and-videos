# Knowledge base

Everything the engine knows. `scripts/common.py` sends `creator_brief.md`, the content rules, every file in `storytelling_frameworks/` and `performance_insights.md` (once it exists) to Claude on every call. The other folders are reference material that the agents read and that `generate.py --reference` can pass in.

## Folders

| Folder | Holds |
|---|---|
| `creator_brief.md` | The creator's standing instructions: content areas, style, visual and research standards |
| `evaluation_rubric.md` | The scoring rubric shared by `evaluate.py` and the critic agent |
| `performance_insights.md` | Written by `scripts/learn.py distill` from real Reel results (appears after 3+ Reels are logged) |
| `storytelling_frameworks/` | The format and mechanism library (files 00–18, see `INDEX.md`) |
| `research_papers/` | Research on attention, virality and short-form trends. Notes on individual papers go here too |
| `creator_analysis/` | Studies of creators and topic research briefs from the researcher agent |
| `viral_scripts/` | Transcripts and beat breakdowns of high-performing scripts |
| `books/` | Notes on books (storytelling, persuasion, copywriting, science communication) |

## Current contents

- `research_papers/`: `synthesis_report_reels_virality.md` (the main strategy report), plus four research notes: attention and virality psychology, magnetic script frameworks, 2026 content trends, and a niche comparison. These are web-research syntheses with inline citations, not copies of papers.
- `creator_analysis/`: breakout-creator studies for the what-if/AI-animation niche and the science/neuroscience niche.
- `storytelling_frameworks/`: 19 files covering the algorithm and engagement words, 15 script formats, relatability, the viewer-as-protagonist structure, and physical delivery.
- `books/`, `viral_scripts/`: empty. Ready for the sources you provide.

Researched earlier in the conversation but not yet saved as notes: Kallaway's content system, the three reference Instagram posts (Kallaway, Jimmy Tensor, Amelia Gonzamonte), and the Inside Q scriptwriting video transcript. Its principles are already in `storytelling_frameworks/17_viewer_as_protagonist_structure.md`.

## Source-note template

Use one file per source, named `<author-or-channel>_<short-title>.md`, in the matching folder.

```markdown
# <Title> (<author / channel>, <year>)

- **Type:** video | paper | book | framework | creator | script
- **Link:** <url, or "supplied file: path">
- **Access level:** full text | full transcript | partial (say which part) | summary only | title only
- **Evidence quality:** peer-reviewed | primary source | expert practitioner | secondary summary | anecdotal
- **Content areas it serves:** (from creator_brief.md)

## Core idea
One or two sentences.

## Principles
For each principle: the principle, the evidence or example from the source, and how to apply it in a Reel
(hook, structure, visual, pacing or payoff).

## Example from the source
A short quote or description (only what was actually accessed).

## Limits and caveats
What doesn't transfer to 30–60 second Reels, what's contested, what couldn't be accessed.

## Links into the library
Which storytelling_frameworks files this supports, extends or contradicts.
```

Rules: extract only what the accessed material supports. A title-only source gets no principles, just a note to obtain it. Mark inference as inference.
