# PLAYBOOK: start here

One-page map of what we are making, how we work, which tool to use when, what the research says so far, and where every piece of data lives. Read this first, then follow the pointers. Keep it updated (last updated 2026-12-11).

Precedence: `CONTENT_RULES.md` and the approval workflow beat everything below. Installed third-party skills are pattern-based opinion, never proof, and never override our rules (no invented stats or quotes, mark "needs source", state access honestly, fictional content labelled, AI disclosed).

## 1. What we are making

- Platform: Instagram Reels first. Structures must adapt to YouTube Shorts (and TikTok where useful).
- Accounts (profiles in `knowledge/accounts/`):
  - `personal-creator`: the creator on camera plus B-roll, animation, graphics. First person only for real experience.
  - `ai-video`: AI-generated stories and scenarios. Narrator not assumed. Fictional content labelled, AI disclosed. Channel name for the what-if series: "Your Delulu Life".
- Content ideas in play: space data-centre heat problem, El Nino 2026, cycling brain study (first-reel candidates); Moon what-if; Avengers: Doomsday what-if; Kodak; strawberry supermarket commercial.
- The creator is a beginner: explain in plain language, step by step, show results, name the next step. Nothing moves to the next stage without approval.

## 2. Pipeline: stage, tool, output

| Stage | Use | Output location |
|---|---|---|
| Topic choice | `researcher` agent, `content-research`, `niche-research` | `outputs/research/` |
| Research brief | `scripts/new_brief.py` then researcher agent, `scripts/check_brief.py` | `outputs/briefs/<date>_<topic>/research_brief.md` |
| Creative direction and approval | `scripts/direction.py propose/show/decide/check/gate` | `outputs/briefs/<topic>/direction.*` |
| Hooks | `hook-generation` (ours), `viral-hooks` (global) | `outputs/hooks/` |
| Script and shot plan | `storytelling`, `viral-short-form`, `instagram-reel`, `scriptwriter` agent | `outputs/plans/`, `outputs/final_scripts/` |
| Caption, CTA, on-screen text | `viral-captions-and-ctas`, `viral-instagram-reels` | with the script |
| Critique and fact-check | `script-evaluation`, `critic` agent | `experiments/results.csv` |
| Performance learning | `scripts/learn.py record` then `distill` | `performance-data/` |

Gate: script writing for the brief-driven workflow starts only when `direction.py gate <folder>` exits 0 (approved and unchanged). Never auto-approve. Never use `accept-unapproved-brief` automatically. Current directions are all unapproved. Phase 7 not started.

## 3. Installed skills: when to reach for each

Project skills (`.claude/skills/`): `content-research`, `hook-generation`, `reels-scripting`, `script-evaluation`, `storytelling`.

Global skills (`~/.claude/skills/`, installed 2026-12-11, read first, no scripts shipped):

| Skill | Use it for | Keys / caveats |
|---|---|---|
| `viral-hooks` | Batches of hook ideas, hook critique, archetypes | none |
| `viral-instagram-reels` | Reels strategy, flop diagnosis, Trial Reels, caption for IG search | none |
| `viral-short-form` | Hook, escalation, payoff, CTA scripts for any short-form | none |
| `viral-short-form-ideas` | Idea volume, pillars, repurposing | none |
| `viral-captions-and-ctas` | Captions, on-screen text, hashtags, send/save CTAs | none |
| `viral-tiktok-content` | TikTok-shaped script/hook | none |
| `viral-youtube-shorts` | Shorts script, Shorts to long-form funnel | none |
| `instagram-reel` | One Reel: hook, timed shots, caption, audio direction | none |
| `social` | Organic social content across platforms, calendars | none |
| `copywriting` | Written copy (commercials, captions), no AI tells | none |
| `product-marketing` | Positioning/audience context doc; run before other marketing skills on a new project | none |
| `niche-research` | Top stories in a niche from the last 7 days | needs live web access |
| `content-matrix` | 24-40 ideas from pillars x formats (LinkedIn-framed; adapt) | none |
| `voice-builder` | Builds `about-me.md` and `voice.md` from interview plus samples | none |
| `reels-scripting` | Reference Reel to script | NEEDS `APIFY_API_TOKEN`, `GOOGLE_AI_API_KEY`, Node packages |
| `post-scorer` | Scores a LinkedIn post from history | needs Apify (LinkedIn only, not for Reels) |
| LinkedIn-only: `hook-generator`, `post-writer`, `post-formatter`, `quote-post`, `pinned-comment`, `profile-optimizer`, `analytics-dashboard`, `newsletter-voice`, `gemini-carousel`, `gemini-infographic`, `graphic-designer`, `youtube-thumbnail` | Not relevant to Reels. Ignore unless the creator opens a LinkedIn or YouTube track | gemini-* and thumbnail output prompts to paste into Gemini |

Key check was a text search of the skill files, not a full read of each; confirm before relying on "none".

Not installed (still downloaded in the session scratch folder, may be cleared): the other 46 marketingskills (SEO, ads, cold email, pricing and similar). Pasted `/plugin` commands were not run (interactive); the same files were copied manually.

## 4. Strategy findings so far (evidence labelled)

From `outputs/research/2026-12-11_posted-video-analysis.md` (34 YouTube videos, 18 Shorts-length; captions or metadata only; not a random sample; views confounded by channel size; no Instagram or TikTok data):
- Reach follows a news peg more than explanation depth: the top space-data-centre Shorts (209k-232k views) cover the headline with 0-1 sentences on cooling; Shorts that explain cooling got about 1.6k-2k views (channel sizes unknown).
- Long videos that did well frame it as a dispute ("is it really impossible", "has a physics problem").
- Hook types seen verbatim: number first; expectation flip ("Space should be the perfect place to cool a computer."); reversal ("The space station's real problem isn't the cold."); paradox question.
- Script shapes seen: myth-bust, mechanism, analogy, loop-back; and number, mechanism, comparison unit, punchline.
- Cycling brain study: tiny coverage (2-440 views), study is 14 epilepsy patients, memory not tested. No demand signal: deprioritised.
- El Nino: reach comes from regional stakes and news footage; NOAA (10 Dec 2026) put odds of a historic event at about 1 in 4, so avoid "strongest ever" framing. Conflicting figure (3.6 C WMO extract vs +2.4 C NOAA snippet) unresolved.
- Many numbers in those videos are creator claims, unverified (175 kW, 160 m2, 10,000 launches, El Nino casualty figures).

Current recommendation (assistant judgment, not tested): first reel on the space data-centre heat problem, news-pegged hook plus one simple physics image (heat leaves only by radiation), physics checked by calculation. The creator has not chosen yet.

Framing rules we use:
- Hook = visual + spoken line + on-screen text, each doing a job; honest payoff, no fake urgency.
- Label every claim: fact / interpretation / hypothesis / source-opinion; verified / single-source / disputed / needs source.
- Popularity is not proof a format works for us. Real proof comes from `learn.py record` on posted Reels.

## 5. Where the data lives

- Rules and method: `CLAUDE.md`, `CONTENT_RULES.md`, `WORKFLOW.md`, `MASTER_BUILD_INSTRUCTIONS.md`, `PROGRESS.md`
- Creator brief and rubric: `knowledge_base/creator_brief.md`, `knowledge_base/evaluation_rubric.md`
- Storytelling frameworks: `knowledge_base/storytelling_frameworks/`
- Knowledge cards, frameworks, accounts, voice: `knowledge/` (retrieve with `scripts/retrieve.py`, routing in `knowledge/routing.json`, voice in `knowledge/VOICE_GUIDE.md`)
- Research and topic selection: `outputs/research/`
- Briefs and directions: `outputs/briefs/` (Moon, Kodak, Avengers)
- Hooks: `outputs/hooks/` (strawberry set)
- Plans and shot plans: `outputs/plans/` (strawberry draft template)
- Performance results: `performance-data/`, `experiments/results.csv`
- Machine limits: Instagram login-walled, ffmpeg not on PATH, local Whisper blocked (see `CLAUDE.md`).

## 6. Open decisions (waiting on the creator)

1. First-reel topic and account (recommended: space data-centre heat, account to confirm).
2. Moon: apply proposed file changes, hook, visual package, brief approval.
3. Avengers: scenario, real vs stylised characters, narrator, approval, post timing vs 2026-12-18 release.
4. Strawberry commercial: real price, offer, store, dates, origin, which hook.
5. Optional: give 3-5 Reels or TikToks the creator likes (Share, then Download) for `analyse_video.py --no-llm`; run `voice-builder` for the personal-creator voice.
