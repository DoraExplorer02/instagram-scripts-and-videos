# MASTER BUILD INSTRUCTIONS: script_writer_mine

The permanent source of truth. If this file and any other document disagree on product direction, this file wins, except that `CONTENT_RULES.md` always wins on safety and ethics. Progress, test results and open decisions live in `PROGRESS.md`. Read both before doing any work. Last structural update: 2026-12-05.

## 1. Product vision

An AI-powered content creation system for Instagram Reels that acts as six roles: **content strategist, creative director, scriptwriter, video production director, critic and fact-checker, and (later) performance analyst.**

It decides not only what to say but how the whole Reel is presented: angle, format, narrative structure, tone, pacing, who or what is on screen for each segment, camera, setting, visual style, editing and sound. It learns transferable principles from successful short-form video, never copies creators, and keeps a hard line between verified facts, observed patterns, and creative hypotheses.

The creator keeps final creative control. The system recommends, explains why, and adapts when the creator changes something.

## 2. Accounts (distinct identities, shared standards)

| | `ai-video` (Account A) | `personal-creator` (Account B) |
|---|---|---|
| Content | AI-generated stories, scenarios, questions and concepts | science, technology, AI, engineering, startups, business models, economics, interesting developments |
| On screen | AI-generated visuals and cinematic scenes where they serve the idea | the creator, in varied settings and framings, plus B-roll, animation, graphics, demonstrations, screen recordings, footage |
| Narrator | **not assumed**: synthetic, human-recorded or other | the creator on camera and as voiceover |
| Labelling | fictional and hypothetical content is labelled in the narration; every AI-generated video carries a disclosure (CONTENT_RULES 3); never present an AI persona as real | normal sourcing; AI-generated footage is disclosed (CONTENT_RULES 3) |
| Production notes | AI prompts, consistency of characters and style | shoot notes: setting, framing, light, props, which shots can be recorded together |

Both share: factuality, sourcing, the content rules, quality checks. Profiles live in `knowledge/accounts/`. The old channel names (`explainer`, `whatif`, `personal`) in `scripts/common.py` remain for compatibility until Phase 6 maps them.

## 3. Architecture

**Central idea: the Reel production blueprint.** One document per Reel, shared by all roles. The script is one section of it.

```
topic + account (+ optional tone / format / length / own footage)
  1 STRATEGIST        research, angle, audience, central question, format   ─┐
  2 CREATIVE DIRECTOR tone (proposed, overridable), structure, visual style   ├─ creator approves DIRECTION
  3 HOOKS             several options                                         ─┘ then picks a hook
  4 SCRIPTWRITER      recommended narration
  5 PRODUCTION DIRECTOR  segment-by-segment visual mapping and production plan ─ creator approves BLUEPRINT
  6 CRITIC + FACT-CHECKER
  7 ANALYST           real results feed back into the knowledge
```

Every stage retrieves only the knowledge it needs (section 6).

**Component responsibilities**

| Component | Does | Where |
|---|---|---|
| Knowledge retrieval | picks the relevant cards for a task, topic and account; never skips a triggered ethics gate | `scripts/retrieve.py`, `knowledge/routing.json` |
| Account profiles | what each account may use, how it differs | `knowledge/accounts/*.md` |
| Cards | one principle each, with evidence status, tags and sources | `knowledge/cards/` (+ `INDEX.md`) |
| Frameworks and analyses | audited research notes and reference-video analyses | `knowledge/frameworks/`, `knowledge/video-analysis/`, `knowledge/videos/` |
| Format library | 19 script formats (the structure toolbox) | `knowledge_base/storytelling_frameworks/` |
| Research briefs | protocol, scaffold and checker for a sourced research brief: claims table with evidence classes and per-source roles (direct, secondary, indirect), sources with Access, Via (raw or extract) and Origin, angles, counterarguments, gaps; no script | `knowledge/research/`, `scripts/new_brief.py`, `scripts/check_brief.py`, `outputs/briefs/` |
| Creative approaches and chooser | 10 editable approaches across structure, tone, visuals, camera, editing, sound; proposes 3 per topic and account; reference-video template and checker | `knowledge/creative/`, `scripts/choose_approach.py`, `scripts/check_reference.py` |
| Creative direction and approval | turns an approved research brief into a 13-field direction (angle and alternatives, audience, takeaway, approach or blend or original treatment, structure, tone, platform, duration, visual treatment, presenter/voice/footage/animation/graphics needs, complexity, why it suits the topic, cards and claims). Every field is labelled evidence-backed (in its source context, untested on Reels), creative hypothesis, our reasoning or creator decision. The creator's decisions form an append-only log; the effective direction is the proposal plus the replayed decisions; approval stores a hash and any later change voids it (status PROPOSED, REVISED-NOT-APPROVED, APPROVED, CHANGED-SINCE-APPROVAL); never auto-approved | `scripts/direction.py`, `outputs/briefs/<folder>/direction.*` |
| Voice guide, banned phrases | narration rules and flexible tone/pacing | `knowledge/VOICE_GUIDE.md`, `knowledge/banned_phrases.txt` |
| Agents and skills | the roles in Claude Code (no API key needed) | `.claude/agents/`, `.claude/skills/` |
| Scripts | retrieval, checks, measuring videos, evaluating, learning | `scripts/` |
| Visual assessment and editing assistance (planned, section 13) | assess creator-supplied images, clips and rough cuts; timestamped edit suggestions | Phases 10 and 11 |
| Outputs | plans and blueprints per Reel | `outputs/plans/<date>_<slug>/`, `outputs/final_scripts/` |

**Design rules**
- Claude Code first. Scripts that need no key (retrieval, checks, measurement) are plain Python using the standard library where possible. API use is optional later; instructions live in files both modes read.
- Markdown is the source of truth. Add structured JSON only when a tool needs it.
- Prefer extending existing files over adding new ones. No duplicate libraries.
- Deterministic checks for what can be checked mechanically (banned phrases, sources present, card selection). Judgement stays with the model and the creator.

## 4. User workflow

1. Creator gives a topic and account. Optional: tone, format, length, own footage or ideas.
2. System retrieves cards, researches on demand (trend research only when asked), and proposes a **creative direction**: angle, audience, what the viewer should understand or feel, central question, narrative approach, framework, tone and delivery, visual treatment, production requirements. Creator approves or changes.
3. System offers hook options. Creator picks one or writes their own.
4. System writes the recommended narration, then maps **each meaningful segment** to a presentation (section 5).
5. System produces the production blueprint (section 7).
6. Checks run, then the critic and fact-checker. Findings are listed, not hidden.
7. Creator produces the Reel, changes whatever they like, and tells the system. The plan adapts.
8. After posting, creator enters real numbers (manual import). The analyst learns, cautiously.

## 5. Creative intelligence requirements

- **Sentence-level visual intelligence.** For each meaningful segment decide how it appears: creator to camera, different angle or location, talking head with B-roll, full-screen footage with continuing voiceover, split screen or picture-in-picture, animation, diagram or infographic, screen recording or demonstration, cinematic AI scene, map, chart, archival footage, visual metaphor, or text. State the relationship between narration and visual: illustration, evidence, analogy, contrast, emotional reinforcement, curiosity, or another purpose. Never add B-roll mechanically. Every visual change must serve the story.
- **Presenter variety (Account B).** Decide when the creator appears, when the camera or location changes, when footage replaces the creator, and when narration continues over visuals. No Reel stays in one setting or frame throughout unless the story calls for it.
- **Tone, pacing, duration** are chosen per topic and story. No fixed tone categories, no fixed words-per-second, no universal length. Propose with a reason, allow override.
- **Evidence labels everywhere.** Observed in the references / research finding / our reasoning / creative hypothesis. High views do not prove a technique caused them.
- **Production restraint.** Do not assume a Reel needs elaborate editing or effects. Production complexity is decided per Reel (section 13.2). A plain shot with no effects is sometimes the strongest choice.

## 6. Knowledge and research strategy

- **Retrieval (built, Phase 2; `python -I scripts/retrieve.py --topic ... --account ... --task strategy|direction|hooks|script|visuals|critique`).** Keyword-based, no model call. Always-on ethics cards; routed cards by task stage, inferred video type and account; hard cap on non-gate cards; **triggered ethics gates bypass the cap and the run fails loudly if one is missing.** Output lists each card, why it was chosen, and near-misses. Manual `--add` for anything keywords miss.
- **Reference intelligence: superseded in scope by section 14 (revised 2026-12-05).** The five long-form videos and three research notes are starting references only, not a representative base. Existing cards that cite only them are provisional until re-grounded in the library (section 14.9). The rule below still applies inside the library.
- **Reference intelligence (Phase 3).** Observe, then pattern, then card. Measure with `scripts/measure_video.py` (cut timing, hook frames, voice measures) and look at frames. A pattern needs at least three observed videos before it becomes a "pattern" card. Single-video ideas are marked "test". Every card keeps provenance and a do-not-copy note. "Successful" needs a number (views against that creator's median) or is stated as unverified.
- **Access limits:** Instagram is behind a login wall and scraper sites are blocked; the creator downloads files or pastes transcripts. Local Whisper is blocked by Windows Application Control (numba). YouTube captions work. Do not bypass these.
- **Audited knowledge is preserved.** See `knowledge/AUDIT_REPORT.md` for what was verified and what is unresolved. Do not weaken labels when editing.
**Evidence standards for research (binding, enforced by `scripts/check_brief.py`).** (1) A model-generated extract of a page is never `opened-full`; the fetch tool here returns extracts, so sources are at most `opened-partial`, with Via recorded. (2) A claim is `verified` only with one opened direct primary source covering the whole claim, or two secondary sources with different underlying origins. Repeated accounts count once; abstracts, previews and conference abstracts (`primary-limited`), indirect reports and tertiary sources never verify; part-supported claims are split into components. (3) Each source on a claim carries a role, so primary support, secondary corroboration and indirect evidence stay separate. (4) "Verified" never means a human read the original. (5) Video-type classification keeps several plausible types, reports its confidence, tells the creator when it fell back to a default, and always allows `--video-type`.
- **Research notes** use the template in `knowledge_base/README.md`; sources are linked or marked "needs source".

## 7. Production blueprint requirements

Per segment (timestamped, shot by shot): time and duration; recommended narration; whether the creator appears; camera framing, angle, position, movement; setting, background and lighting; exact visual requirement; **filmed, sourced, animated or AI-generated**; voiceover and visual timing; on-screen text and captions; transitions and edit instructions; music, effects, ambience or silence; purpose of the visual; props and equipment; which shots can be recorded together; assembly instructions. Plus: a claims table (claim, source, status), cards used, a rules check, and the disclosure line where required.

Each element is marked **essential** or **optional**, with a reason for essentials. The plan must be detailed enough to produce from, without overwhelming: keep technical requirements to what changes the result.

## 8. Creative flexibility (non-negotiable)

- Narration is recommended, not mandatory dialogue. The creator may paraphrase, improvise, add words.
- Camera, light, location, background, transitions and visual treatments are recommendations.
- The creator may bring own footage, graphics, examples and ideas at any stage.
- Do not demand technical perfection; prioritise story and visual coherence.
- If the creator changes something, adapt the remaining plan; do not insist on the original.
- Do not pile on production requirements. Explain why only when it genuinely matters.
- The creator retains final creative control.
- Scripts, camera directions, lighting, framing, locations and editing suggestions are recommendations, not rigid requirements. The creator may add their own words, footage, images and ideas at any stage, including after assessment; the remaining plan adapts (section 13.4).

## 9. Development phases

1. Project audit and architecture (done: this file, `PROGRESS.md`).
2. Knowledge retrieval and topic routing (done 2026-12-05: `scripts/retrieve.py`, 21 tests).
3. Creative framework and reference intelligence (done 2026-12-05: `knowledge/creative/`, `scripts/choose_approach.py`, `scripts/check_reference.py`).
3B. **Video Intelligence and Creative Research Library** (section 14). Inserted after Phase 3 and before Phase 4, because strategy, direction, scripting and visual planning all draw on its evidence. Numbering of the other phases is unchanged. Sub-phases 3B-1 to 3B-5 are in section 14.10.
4. Topic research and content strategy (built 2026-12-05, corrected 2026-12-06: `knowledge/research/RESEARCH_PROTOCOL.md`, `scripts/new_brief.py`, `scripts/check_brief.py`; briefs in `outputs/briefs/`).
5. Creative direction and approval workflow (built 2026-12-06: `scripts/direction.py`, `scripts/test_direction.py`; directions in `outputs/briefs/<folder>/direction.json` and `direction.md`). Rule: **scriptwriting (Phase 6) may only start when `direction.py gate <folder>` exits 0**, meaning the current direction is APPROVED by the creator and unchanged since approval.
6. Scriptwriting and sentence-level visual mapping.
7. Production blueprint generation (includes capability 1, visual planning, and the production-complexity decision, section 13).
8. Critique, fact-checking and quality control.
9. Performance tracking and iterative improvement (manual import first).
10. Visual assessment of creator-supplied images, clips and rough cuts (section 13, capability 2).
11. Editing assistance: timestamped edit suggestions (section 13, capability 3).

Phases 10 and 11 were appended so phases 4 to 9 keep their numbers. They may be pulled forward if the creator wants to assess footage sooner; the dependencies in section 13.5 decide whether that is possible.

Reorder only for technical reasons, and record the reasoning in `PROGRESS.md`. Per phase: inspect dependencies, implement the simplest maintainable solution, test, fix failures before moving on, update both documents, record limitations. Retrieval comes first because every later phase depends on it.

## 10. Testing and quality requirements

- Every component gets tests that really run. Report the actual output. Never fabricate a passing result. Say what was not tested.
- Retrieval tests: fixed topics and accounts with expected cards, gate-trigger tests, determinism, card-format validity.
- Card format check: `knowledge/cards/` must stay valid (see the checker rules in `AUDIT_REPORT.md` section 4).
- Script checks: banned phrases, claims have a source or "needs source", disclosure present when required.
- No claim of having watched or read a source that could not be accessed.

## 11. Safety and factuality rules

`CONTENT_RULES.md` is binding. In short: no invented statistics, quotes or links; claims sourced or marked "needs source"; fact versus hypothesis versus fiction clearly separated; AI content disclosed and never presented as real; no engagement bait or payoff-mismatch clickbait; no plagiarism; no medical advice; child safety. Process rules: do not bypass operating-system restrictions (Windows Application Control), do not scrape or log in to Instagram, do not install packages beyond what a phase needs, do not delete or overwrite important files without a backup, keep credentials out of files. A recommendation not to clone a real person's voice without consent is ours, not a numbered rule.

## 12. Resuming development

1. Read this file, then `PROGRESS.md` (current phase, last milestone, open decisions, exact next steps).
2. Read `CLAUDE.md`, `CONTENT_RULES.md` and `knowledge/AUDIT_REPORT.md`.
3. Run the existing tests before changing anything: `.venv/Scripts/python -I -m unittest discover -s scripts -p "test_*.py"`.
4. Make ordinary technical decisions independently and log them. Ask the creator only when a decision significantly changes the product, involves a paid service, credential or permission, or a creative preference cannot be inferred.
5. Before stopping or reaching a limit, update `PROGRESS.md` and, if the architecture changed, this file.

## 13. Visual intelligence, assessment and editing assistance (long-term architecture)

Added 2026-12-05. These capabilities extend the existing roles (creative director, production director, critic). They are recorded now and built in the phases named below. They do not interrupt the current phase.

### 13.1 Three connected capabilities

1. **Visual planning (Phase 7).** Decide which visuals, footage, camera treatments, graphics, animations and settings best communicate each segment. This is the segment-by-segment mapping in sections 5 and 7.
2. **Visual assessment (Phase 10).** Analyse creator-uploaded images, video clips and rough cuts. Evaluate:
   - visual storytelling and narrative continuity
   - shot composition, framing and cinematography
   - lighting, exposure and colour consistency
   - backgrounds and visual distractions
   - B-roll relevance and visual-narrative alignment
   - visual hierarchy and readability
   - repetitive shots and monotonous sequences
   - transitions and match cuts
   - editing rhythm and pacing

   For each weakness: identify it specifically (clip or timestamp), explain why it matters to the viewer, recommend an improvement.
3. **Editing assistance (Phase 11).** Timestamp-specific suggestions covering: cuts, transitions and match cuts; zooms, punch-ins and reframing; animations, overlays and kinetic typography; split screens and picture-in-picture; colour correction and grading; sound effects, ambience and music; visual effects and motion graphics. Every suggestion states **(a) the timestamp or clip, (b) the proposed change, (c) the reason, (d) practical implementation steps** (in the creator's editing tool once known), and is marked essential or optional.

### 13.2 Production simplicity and restraint

Production complexity is decided independently for each Reel. These are flexible possibilities, not mandatory categories:
- **Minimal:** simple presenter-led footage, limited editing.
- **Moderate:** selected B-roll, graphics and camera changes.
- **Elaborate:** cinematic scenes, complex animations, detailed sound design.

Every visual and editing choice must serve the story. Sometimes a simple shot with no effects is the strongest choice, and the system must be willing to say so, in planning and in assessment. Assessment must not penalise a clean, simple cut for lacking effects, and must not suggest an effect without a stated reason. Keep suggestions to what changes the result.

### 13.3 Honesty about what can be perceived

Assessment may only claim what the system actually accessed. Frames, contact sheets and `measure_video.py` output support claims about composition, lighting, cut timing and repetition. Without audio analysis or a transcript, no claim about sound, music or voice is made. Anything judged from a still frame is labelled as such (motion, timing and transitions cannot be judged from stills). Findings carry the usual evidence labels (observed / our reasoning / creative hypothesis). Suggestions are hypotheses, not guarantees of performance.

### 13.4 Creative control and adaptation

All assessment and editing output is advice. The creator can reject any item, supply their own words, footage, images or ideas, and change the plan. When they do, the remaining plan and the open suggestions are recomputed from the changed state; the original is not defended. The creator retains final creative control.

### 13.5 Dependencies (record, then build in order)

| Needed by | Dependency | Status |
|---|---|---|
| Phase 7 | Production complexity decision and per-segment visual mapping in the blueprint template; production tools and editing software known (PROGRESS pending decision 2) | not started |
| Phase 10 | Frame and contact-sheet extraction and cut detection: `scripts/measure_video.py` (needs ffmpeg, which it finds via `FFMPEG_DIR`, PATH or WinGet) | exists; ffmpeg confirmed installed via WinGet (not on PATH), 2026-12-05 |
| Phase 10 | The model reading extracted frames as images (Claude Code can open image files) | to verify on real footage |
| Phase 10 | A visual-assessment rubric as knowledge cards, with evidence labels and do-not-copy notes (needs reference analyses from Phase 3 workflow) | not started |
| Phase 10 | An intake step: creator supplies files by path (no scraping, no Instagram login) | not started |
| Phase 10/11 | Audio and transcript access for sound and pacing feedback: platform captions, creator-pasted transcript, or lifted Whisper block | blocked (Whisper) |
| Phase 11 | Assessment findings stored in a structured form (clip or timestamp, issue, reason, fix, status), so suggestions can be tracked and recomputed | not started |
| Phase 11 | Editing tool known (to write implementation steps) | open decision |
| All | `CONTENT_RULES.md` gates still apply (AI-generated footage disclosure, no real-person impersonation) | in place |

### 13.6 Where it plugs in

Planning feeds the blueprint (section 7). Assessment is a mode of the critic, run on creator-supplied material and fed by the same retrieval (`--task visuals|critique`). Editing assistance consumes assessment findings plus the blueprint and produces the timestamped list. Performance data (Phase 9) may later inform which visual choices to trust, cautiously.

## 14. Video Intelligence and Creative Research Library (revised foundation)

Added 2026-12-05. The creative intelligence of this system is built on a large, expandable library of real reference videos across platforms, not on the first five videos. Everything here is a maintained research system, never a one-time collection.

### 14.1 Scope
- **Platforms:** Instagram Reels, YouTube Shorts, regular long-form YouTube, TikTok where useful. **Formats:** documentary, educational, entertainment, commentary, cinematic.
- **Initial target:** about 100 to 150 videos, **at least 60 short-form** (Reels, Shorts, TikTok). A target, not a quota to hit by lowering standards; the catalogue reports actual counts by access level.
- **Diversity dimensions:** creators and channels; content categories; durations; storytelling approaches; visual styles; production complexity; audience size. Priority subjects: science, technology, AI, engineering, startups, business, economics, educational explainers, storytelling. Also a minority of exceptional examples from unrelated categories that offer a transferable technique.
- **Selection rules:** not only famous creators; include small and mid-sized creators who beat their own baseline; not only viral outliers; at most 3 videos per creator in the first pass so patterns come from independent creators; record why each video was chosen, and record the selection method (a catalogue that only holds winners cannot say what fails).

### 14.2 Catalogue (structured, traceable)
Location: `knowledge/library/`. `catalogue.csv` is the index (one row per video); `analyses/<video-id>.md` holds one analysis per video, using and extending `knowledge/creative/REFERENCE_ANALYSIS_TEMPLATE.md`; `snapshots.csv` holds metric snapshots; `creators.csv` holds channel baselines. Row fields: video id; title; creator; platform; URL; publication date (or `unavailable`); duration; format; topic; category; selection reason and selection method; **access level** (14.3); what was actually inspected; **analysis status** (14.3); first-recorded date; last-checked date; analysis version. Metrics live in `snapshots.csv`, never overwritten: video id, date recorded, views, likes, comments, shares and saves if public, source of the number; any metric not publicly visible is `unavailable`. `creators.csv`: channel, platform, follower or subscriber count with date, median views of recent uploads with the date range and sample size.
Existing data under `knowledge/videos/` and `knowledge/video-analysis/` is kept and migrated into the catalogue as rows 1 to 5, marked as starting references, not representative.

### 14.3 Access levels and analysis status
- **A0** metadata only (title, creator, public numbers). **A1** plus transcript or platform captions. **A2** plus frames (storyboard, extracted frames, thumbnails). **A3** full video and audio file inspected (creator-supplied download, or a permitted public download). Each analysis states its level and may only make claims that level supports: A0 and A1 make **no** visual claims, A1 and A2 make **no** sound or music claims, A2 makes no motion or transition claims. Unavailable things are written `unavailable`, never guessed.
- **Status:** `queued` → `catalogued` (A0) → `narration-analysed` (A1) → `visual-partial` (A2) → `full` (A3) → `needs-recheck`. A video can be upgraded later when better access exists (for example when a creator supplies the downloaded Reel); the workflow records the limitation and the upgrade path.

### 14.4 Analysis dimensions (what each accessible video is studied for)
- **Narrative and communication:** how the opening captures attention; how the central question or premise is introduced; sentence construction and spoken delivery; story progression and information sequencing; curiosity, suspense, surprise, emotion; how interest is kept; how it concludes and whether it pays off the opening promise.
- **Visual storytelling:** presenter vs voiceover vs fully visual; camera angles, framing, movement, location changes; B-roll and footage selection; cinematic shots and visual metaphors; animation, motion graphics, diagrams; screen recordings, demonstrations, maps, charts; split screen, picture-in-picture, green screen; transitions and continuity; how visuals relate to narration.
- **Editing and sound:** cutting rhythm and pacing; purpose of each visual change; transitions, effects, animation; captions and kinetic typography; music, ambience, sound effects, silence; how sound supports emotion.
- **Production:** lighting, background, composition, colour; camera setup and presenter performance; production complexity; what a solo creator could realistically recreate (and what not).
- Measured where possible with `scripts/measure_video.py` (cut timing, hook frames, voice measures) and by looking at frames. Subjective reading is labelled as such.

### 14.5 Three separate layers (never blended)
1. **Observations:** what a specific video visibly or audibly does, with the video id, timestamp where possible, and access level. Copied nowhere else without that reference.
2. **Hypotheses:** why a choice may work, with at least one alternative explanation and a way it could be tested. No technique is claimed to have caused views. Success is judged by views against the creator's baseline plus available engagement, audience response, repeatability and quality; retention data is recorded as `unavailable` unless the creator supplies it.
3. **Principles:** a **recurring pattern** requires at least 3 observations from at least 2 independent creators (3 creators preferred), and for a platform-specific claim, observations on that platform. Fewer is a "test" hypothesis. A principle lists supporting ids, counter-examples seen, last-reviewed date, and is revised or demoted when new evidence contradicts it. External research may support a principle; it is cited as such.

### 14.6 Principle domains (what the library builds knowledge for)
Hook mechanisms; narrative frameworks; storytelling structures; visual presentation frameworks; speech-to-visual relationships; camera and cinematography; editing patterns; pacing and retention; sound design; platform-specific storytelling; production techniques for solo creators; techniques for AI-generated cinematic video. Output form: principle cards in the existing card format (section 14.9), grouped by domain, each citing library ids.

### 14.7 Learn from creators without copying
Record decisions, possible reasons, transferability and how different creators solve the same problem. Never store or reuse a creator's script, distinctive expressions or footage; quotes in analyses stay short, attributed and only for analysis. Each card keeps a do-not-copy note. Output is original frameworks built from many creators.

### 14.8 Platform-specific intelligence
Separate but linked knowledge for Instagram Reels, YouTube Shorts and long-form YouTube: opening structure, pacing, storytelling depth, visual continuity, audience expectations, titles, thumbnails, descriptions, endings. The system can then recommend, as optional suggestions only: a short-form treatment; a long-form treatment; a topic strong in both; a short version that works as an entry point to a deeper YouTube video. These are never mandatory distribution strategies. Until enough platform-specific observations exist, platform guidance is labelled "hypothesis".

### 14.9 Integration with the existing system
- The ten approaches and the existing cards are **retained**. Their evidence base is expanded: each approach and card gets a library evidence line (supporting ids, counter-examples, count of independent creators). Cards that only cite the first five videos stay but are flagged `provisional` until re-grounded. Nothing is deleted or silently upgraded.
- Retrieval (`scripts/retrieve.py`) gains library-aware ranking and platform filtering; the chooser (`scripts/choose_approach.py`) reports library support per approach; scriptwriting, creative direction, the blueprint, the future assessment and editing assistant (section 13) and the future performance analyst all read the same principles. The analyst (Phase 9) adds the creator's own results as a separate evidence source; it does not overwrite reference-library findings.

### 14.10 Build sub-phases (each needs the creator's approval before the next)
- **3B-1 Foundation:** capability inventory (done, recorded in `PROGRESS.md`), catalogue schema and files, library README, validator script and tests, migration of the five existing videos as rows 1 to 5.
- **3B-2 Candidate discovery:** build a candidate list by diversity quota from web search and platform pages. Candidates are `queued`; discovery records nothing it did not read. The creator reviews the list and the selection method.
- **3B-3 Capture:** for each candidate, capture A0 metadata (and channel baseline) and A1 captions where legitimately available; add A2 frames where possible; list for the creator the Reels and videos that need a downloaded file for A3.
- **3B-4 Analysis:** analyse in batches, state the access level for each, run the template checker (extended with the catalogue rules).
- **3B-5 Synthesis:** extract principles under 14.5, write platform notes, re-ground cards and approaches (14.9), present to the creator for review.
- **Ongoing maintenance:** add videos and creators; refresh snapshots (dated, never overwritten); recheck stale analyses (default review date 6 months after last check, shorter for platform-behaviour claims); compare approaches; flag emerging techniques (technique appearing in new videos not yet in the principles); revise principles on contradiction. Every conclusion traces to ids and URLs.

### 14.11 Access and research integrity
- Use only permitted, legitimate access. Do not log in to or scrape Instagram, do not use blocked scraper or mirror sites, do not bypass Windows Application Control or any access control, do not fabricate metrics, transcripts, visual observations or analyses. Do not claim to have watched a video when only a title, thumbnail, storyboard or transcript was read.
- Confirmed on this machine (2026-12-05): `yt-dlp` 2026.11.23 in `.venv` (public YouTube metadata, captions, storyboards); `ffmpeg`, `ffprobe` installed via WinGet but not on PATH (`measure_video.py` finds them); `openai-whisper` installed but blocked by Windows Application Control; web search and page fetch tools available in Claude Code; no API key, no `.env`. Instagram needs creator-supplied files or pasted transcripts. TikTok and Shorts capture through yt-dlp is to be tested in 3B-3, not assumed.

**Preserve:** the 19 formats, `CONTENT_RULES.md`, the audited notes and cards, the video data under `knowledge/videos/`, and the existing agents, skills and scripts. Extend, don't replace. `master_instructions.md` in the root is an empty file created by the creator and is left untouched.
