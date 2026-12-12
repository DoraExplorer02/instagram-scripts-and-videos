# Research brief: what if the moon disappeared

Status: RESEARCHED

*Status values: DRAFT (scaffold) → RESEARCHED (filled, checked) → APPROVED (creator signed off). Follow `knowledge/research/RESEARCH_PROTOCOL.md`. This is a research brief, not a script.*

## 0. Context

- Topic: what if the moon disappeared
- Account: ai-video
- Video type: what-if-hypothetical (inferred from topic words: what-if-hypothetical (matched: what if))
- Creative context (written by the assistant when scaffolding, NOT by the creator): Hypothetical scenario for the AI-video account; narrator undecided; keep production simple if possible.
- Date scaffolded: 2026-12-05
- Triggered gates: none
- Researcher and tools: the `researcher` agent (an AI model, not a human), using web search and a page-fetch tool that returns a model-written summary of each page, so every 'opened' source below was read through that summary, not as raw text. Access level is therefore logged as opened-partial at best. No video platform was searched.
- Real versus imagined: the physics (tides, tilt dynamics, spin-down, lunar recession, moonlight biology) is real science, modelled or measured. The Moon vanishing is the imagined scenario: no source describes a mechanism, and every 'without the Moon' outcome below is a model result or an expert's reasoning, not an observation (ETH-03).
- Page-text instructions: none seen in any page opened.
- Access labels corrected 2026-12-06: `opened-partial` means a model-generated extract of an original that was never read raw; no source here is `opened-full`. The Via column says how each was read.
- Not accessed: the Nature pages for Laskar et al. 1993 (login redirect); the author-hosted PDF of Laskar, Joutel and Robutel 1993 (fetched but a scanned image with no readable text); the 2012 Lissauer, Barnes and Chambers Icarus paper (no page found or opened; known only through later papers and a search summary); the Royal Society page for Kronfeld-Schor et al. (HTTP 403); the PMC copy of that review (browser check page only); the A&A 2025 length-of-day letter (HTTP 403); the Live Science articles (page body truncated, not readable); Instagram, TikTok, YouTube (not searched).

## 1. Knowledge loaded

Selected by `retrieve.py` for task `strategy`. Read these cards before choosing an angle.

- ETH-01 (always-on): Honest-gap test for every hook [rule]
- ETH-02 (always-on): The payoff must match the hook [rule]
- ETH-03 (always-on): Story-led Reels carry a higher accuracy duty [rule]
- ETH-04 (always-on): Source every factual claim; never invent [rule]
- ETH-05 (always-on): Keep findings and recommendations apart; flag uncertainty [rule]
- ETH-06 (always-on): No bait, fake urgency or attacks on people in hooks [rule]
- TRA-03 (ranked): Fiction or nonfiction label made no difference [experimental]
- TRA-04 (ranked): Pinocchio task - transported readers flagged fewer false notes [correlational]
- TRA-02 (ranked): What the four experiments showed and did not show [correlational]
- TRA-01 (ranked): What narrative transportation is [framework-supported]
- CUR-08 (ranked): People avoid gaps that look unclosable [proposal-untested]
- TRA-07 (ranked): Limits - students, text, one session [framework-supported]
- IDEA-01 (ranked): Pre-scripting idea filter (draft) [untested]
- IDEA-02 (ranked): DO-WHY-HOW - study why a video worked [untested]

Creative approaches the chooser proposes (**candidates only, not chosen**; the creator decides in Phase 5):

- AI cinematic narrative (`ai-cinematic-narrative`): account fit 3/3 for ai-video; video type what-if-hypothetical; topic words: what if
- Mystery and reveal (`mystery-reveal`): account fit 3/3 for ai-video; video type what-if-hypothetical; topic words: disappear
- Motion-graphics explainer (`motion-graphics-explainer`): account fit 2/3 for ai-video [weak match]

## 2. Central question and research questions

Central question: If the Moon were suddenly gone, what would change on Earth, how fast, and how sure is the science about each change?

Suggested starting questions (edit freely, aim for 3 to 8):

- RQ1. How much of today's tides does the Moon cause, and how big would tides be without it?
- RQ2. What does the Moon do to Earth's axial tilt, and what have models found for a moonless Earth?
- RQ3. Would day length change, and is the popular claim about shorter days supported?
- RQ4. What would change first, what only over very long times, and what would nobody notice in a lifetime?
- RQ5. What is known about effects on animals and ecosystems?
- RQ6. Where do the modelling studies and the popular explainers disagree?
- RQ7. Which parts are measured or modelled science, and which are the imagined premise?

## 3. Claims table

*Class: fact, interpretation, hypothesis, source-opinion. Sources: S-ids from section 9, or `needs source`. Status: verified, single-source, disputed, needs source, reasoned, untested.*

| ID | Claim | Class | Sources | Status | Notes |
|---|---|---|---|---|---|
| C1 | The Moon is the dominant body raising Earth's tides. | fact | S1:direct, S6:secondary, S7:secondary, S9:secondary | verified | NOAA (agency page) says the Moon is the dominant force; the other three agree. |
| C2 | The Sun's tide-generating force is about half the Moon's. | fact | S1:direct, S6:secondary, S9:secondary | disputed | NOAA says about half; Science in School says the Moon's effect is about twice the Sun's; Physics World says the Sun's pull is about one third of the Moon's. The ratio is not settled across the sources I read. |
| C3 | Without the Moon, tides would be much smaller but would not vanish, because the Sun still raises them. | interpretation | S7:basis, S8:basis, S9:basis | disputed | Direction agreed. Size differs: Physics World says about a quarter of today's spring range and half of today's neap range; Discover says less than half of current size. Estimates are ours or the outlets' own, not from a paper I opened. |
| C4 | Lunar laser ranging shows the Moon moving away from Earth by about 3.8 cm a year, driven by tides. | fact | S10:direct, S6:secondary | verified | NASA page opened (S10). It also gives about 3 mm a month. Lead architect's later search snippet check: a JPL page gives about 3.7 cm, NASA pages 3.8 cm; the difference looks like rounding (snippets only, JPL page not opened). |
| C5 | The Moon's tidal drag slows Earth's spin, lengthening the day by about 2 milliseconds per century. | fact | S6:secondary, S7:secondary, S8:secondary | verified | Three opened secondary sources, but S7 (Astronomy) and S8 (Discover) are the same article by one author, so they count as one origin; with Science in School (S6) that makes two independent origins. A 2025 A&A letter reportedly gives about 1.72 ms per century observed (snippet only, S16). |
| C6 | Laskar and colleagues (1993) found that without the Moon, Earth's tilt could wander chaotically from about 0 to about 85 degrees; with it, the tilt stays within a narrow band. | fact | S2:unread, S3:unread, S5:indirect, S11:indirect | single-source | Original paper not read (S2 unreadable, S3 login wall; both marked unread). Opened papers S5 and S11 only cite the 0 to 85 figure, so they are indirect evidence. The search summary also gave about 1.3 degrees variation around 23.3 degrees today; not confirmed from an opened page. |
| C7 | Li and Batygin (2014) find that for a moonless Earth the chaotic tilt change is slow (crossing a middle band takes about 2 billion years in their estimate) and state it should not be seen as implying extreme climate variations. | fact | S5:direct, S4:direct | verified | Peer-reviewed paper (ApJ 790:69); the arXiv abstract and the full-text HTML copy (S5, the direct source) were opened through a summary, not as raw text. The arXiv version may differ from the published text. The 7.5 and 10 million year figures are for crossing the two outer chaotic zones. |
| C8 | A 2004 conference abstract by Lissauer and Chambers reported a moonless Earth's tilt confined to about 12 to 38 degrees over 100 million years. | fact | S11:direct | single-source | Preliminary conference abstract, not the later 2012 paper. Corrected 2026-12-06: was 'verified'; a preliminary abstract is a primary-limited source and cannot verify a claim, so the status is single-source. It supports only that this abstract reported these figures. |
| C9 | Lissauer, Barnes and Chambers (2012) found a moonless Earth's tilt variations bounded and not catastrophic, with prograde cases varying about plus or minus 10 degrees over plus or minus 100 million years. | fact | S5:indirect, S12:indirect | single-source | 2012 Icarus paper itself not opened. Both opened sources are later papers describing it (indirect evidence). |
| C10 | Published modelling disagrees in emphasis: the 1993 work stresses chaotic swings up to about 85 degrees, later work finds the change slow or bounded and not catastrophic over billions of years. | interpretation | S5:basis, S9:basis, S11:basis, S12:basis | disputed | Our reading of the papers. Physics World says the tilt 'could exceed 45 degrees at times' without citing a study. The disagreement may be partly about timescale and rotation direction, not necessarily a contradiction; needs expert confirmation. |
| C11 | Any tilt change would unfold over millions of years, so nobody alive would see seasons change. | interpretation | S5:basis, S7:basis | reasoned | Our inference from the timescales in S5 (millions to billions of years) and the 'gradual' framing in S7. |
| C12 | Removing the Moon today would not make days noticeably shorter or longer, because the Moon's braking is only about 2 ms per century. | interpretation | S9:basis, S8:basis, S6:basis | disputed | Physics World says the day would stay at 24 hours; Discover says days would be shorter. Our reasoning from C5 supports Physics World. Science in School lists an 8 to 10 hour day as a scenario, but the summary I read did not show its context. |
| C13 | Moonlight affects animal activity, predation risk, foraging, and in intertidal species reproduction timing. | fact | S13:direct, S7:secondary | single-source | Review abstract read (S13, primary-limited: an abstract, not the full review); no study of a Moon vanishing exists in what I found. S7 gives moths and hatchling sea turtles as examples, attributed to the article's author. |
| C14 | Physicist Paul Sutter says that without the Moon some regions would rarely see the Sun while others would have it overhead for months. | source-opinion | S7:secondary, S8:secondary | single-source | Quoted opinion in two copies of one article by the same author (one origin). Not tied to a model run in the text I read. |
| C15 | The immediate transient response of the oceans if the Moon vanished instantly (timing, size of sloshing) is described. | fact | needs source | needs source | No source found. Do not state. |
| C16 | The Moon cannot realistically vanish; the scenario has no physical mechanism, so 'what if' answers are model results, not observations. | interpretation |  | reasoned | Our framing, to satisfy ETH-03 and CONTENT_RULES 2. No source claims a mechanism. |
| C17 | Viewers expecting an instant catastrophe will find a reveal that the biggest effects are slow and mostly unseen more surprising and worth watching. | hypothesis |  | untested | Audience guess. Not tested by us or any source. Treat as a test, not a finding. |
| C18 | Starting with a visible, near-term effect (tides, nights) before the slow tilt story will hold attention better than starting with the tilt. | hypothesis |  | untested | Presentation guess. Untested. |
## 4. Findings by evidence class

*Claim IDs only; each must match its class in the table.*

### 4a. Facts
- C1, C2, C4, C5, C6, C7, C8, C9, C13, C15 (C15 has no source and must not be used)
- The source-opinion claim (the Sutter quote) is in the table and is not a fact.

### 4b. Interpretations
- C3, C10, C11, C12, C16

### 4c. Hypotheses (creative or untested)
- C17, C18 (both about the audience or presentation, both untested)

## 5. Angles

*At least three, our proposals. Each: name, what the viewer should understand or feel, claims it depends on (C-ids), why it is interesting, main risk.*

- A1. The slow disaster. Viewer should understand that the Moon's biggest job, holding Earth's tilt steady, plays out over millions of years, so the loss would be mostly invisible to us while tides and nights change at once. Depends on C6, C7, C9, C10, C11. Interesting because it corrects the 'instant doom' expectation. Main risk: the modelling is contested (C10), so the video must show the range of results and not pick the scarier number.
- A2. Two clocks. Viewer should see fast effects (no moonlight, smaller tides) against slow effects (tilt, long-term climate) as two timelines. Depends on C1, C3, C5, C11, C12. Interesting because it separates what we would notice from what we would not. Main risk: tide-size figures differ between outlets (C2, C3), so any number needs a hedge or the primary calculation.
- A3. The Moon is leaving anyway. Viewer should feel that the Moon is already drifting off and already slowing the day. Depends on C4, C5. Interesting because the premise connects to measured data, which makes the imagined part clearly imagined. Main risk: could drift into a different topic (Moon's future) and weaken the 'disappeared' hook, which must still be honestly paid off (ETH-02).
- A4. Who would notice first. Viewer follows animals that use moonlight and tides (moths, turtles, intertidal species). Depends on C13, C1. Interesting because it is human-scale and visual. Main risk: no study models a vanishing Moon's ecological effect (C13 notes), so claims must stay at 'moonlight influences behaviour' and not predict collapse.

## 6. Counterarguments and complications

*Strongest honest objection, common misconception, who disagrees. Source each, or write `needs source`. If none found, say what was checked.*

- Strongest objection: whether a moonless Earth's tilt would be dangerous is contested. The 1993 Laskar-group result (chaotic zone about 0 to 85 degrees) is often quoted as 'no Moon, no stable climate', while Li and Batygin 2014 (S4, S5) and the 2012 Lissauer group work (S5, S12) conclude the change is slow enough not to rule out long-term habitability. Popular explainers (S7, S8, S9) mostly tell the more dramatic version.
- Common misconception: that days would be shorter or longer right away. Discover (S8) says shorter days; Physics World (S9) says 24 hours; the Moon's present braking is about 2 ms per century (C5), which supports Physics World. Early-Earth day length also varies by outlet (about 4 hours in S7, about 5 hours in S6).
- Common misconception: that the Moon alone makes tides. The Sun also raises them (S1), which is why tides would shrink, not vanish.
- Caution on timeliness: the tilt papers date from 1993 to 2014, and I did not search for newer modelling. 'As of 2026-12-05' means as of what I found; newer work may exist (not checked).
- Prograde versus retrograde rotation and rotation speed change the modelled tilt stability (from the search summary of the 2012 abstract and S12); this is a complication the popular articles skip. Not confirmed from the 2012 paper itself.

## 7. Knowledge gaps

*Unknown, disputed, or not checked, and what would resolve each.*

- The original Laskar, Joutel and Robutel 1993 and Lissauer et al. 2012 papers were not read. Resolve with an accessible PDF or the creator's institutional access.
- Exact tide size without the Moon (C3) and the Sun-to-Moon ratio (C2): resolve with a worked tide-generating-force calculation from a primary reference, or a physical oceanography source.
- Whether days would change (C12): resolve with an expert source or a primary length-of-day paper; the 2025 A&A letter (S16) could not be opened.
- Immediate ocean response to an instantaneous removal (C15): no source found.
- Ecological and climate consequences of a moonless Earth: nothing found that models them; only reviews on moonlight and behaviour (C13).
- Newer modelling after 2014: not searched.
- Audience hypotheses C17 and C18: untested; could be checked only after publishing or by a small test.
- How the Moon's removal would be treated physically (mass lost, orbital changes): not researched.

## 8. Existing coverage

*What already exists on this topic, labelled by what you accessed. No view or follower numbers unless sourced (add the S-id on the same line) or marked unverified. Write `not researched` if skipped.*

- Written explainers opened (summary read): Astronomy (S7), Discover (S8), Physics World (S9), Science in School (S6). All cover tides, tilt, day length and animals; they differ on tide size and day length (see C2, C3, C12). They lean on the dramatic tilt story.
- Written explainers seen as search snippets only: Live Science (S14), CBS News (S20), ScienceABC (S19). Not opened, so not characterised beyond the headline.
- Reels, TikTok, Shorts and YouTube videos on this topic: not researched; view counts and formats are unverified. No claim is made about what performs.
- Gap that the written coverage suggests (our reading): the contested modelling and the fast versus slow timeline are rarely separated. Not tested against video coverage.

## 9. Sources

*Access: opened-full, opened-partial, snippet-only, not-opened. Type: primary, secondary, tertiary. Published: date, or `undated`.*

| ID | Title | Publisher | URL or file | Published | Accessed | Access | Via | Type | Origin |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Tides and Water Levels: What causes tides | NOAA National Ocean Service | https://oceanservice.noaa.gov/education/tutorial_tides/tides02_cause.html | undated | 2026-12-05 | opened-partial | extract | primary | noaa-tides |
| S2 | Laskar, Joutel and Robutel, Stabilization of the Earth's obliquity by the Moon (author PDF; scanned image, text unreadable, content known only from a search summary) | Nature via IMCCE author page | https://perso.imcce.fr/jacques-laskar/pdf/Laskar_Joutel_Robutel_1993.pdf | 1993 | 2026-12-05 | not-opened | none | primary | laskar-1993 |
| S3 | Laskar, Joutel and Robutel, Stabilization of the Earth's obliquity by the Moon, Nature 361, 615-617 (login redirect) | Nature | https://www.nature.com/articles/361615a0 | 1993 | 2026-12-05 | not-opened | none | primary | laskar-1993 |
| S4 | On the Spin-axis Dynamics of a Moonless Earth (arXiv abstract page), Li and Batygin | arXiv | https://arxiv.org/abs/1404.7505 | 2014-04-29 | 2026-12-05 | opened-partial | extract | primary-limited | li-batygin-2014 |
| S5 | On the Spin-axis Dynamics of a Moonless Earth (full-text HTML copy), Li and Batygin; published in ApJ 790:69 | arXiv (ar5iv) | https://ar5iv.labs.arxiv.org/html/1404.7505 | 2014-04-29 | 2026-12-05 | opened-partial | extract | primary | li-batygin-2014 |
| S6 | Life without the Moon: a scientific speculation, Erin Tranfield, Science in School issue 26 | Science in School (EIROforum) | https://scienceinschool.web.cern.ch/article/2013/moon-2 | 2013-02-20 | 2026-12-05 | opened-partial | extract | secondary | scienceinschool-2013 |
| S7 | What if the Moon disappeared tomorrow?, Mara Johnson-Groh (updated 2025-07-18) | Astronomy magazine | https://www.astronomy.com/science/what-if-the-moon-disappeared-tomorrow/ | 2019-11-25 | 2026-12-05 | opened-partial | extract | secondary | johnson-groh-2019 |
| S8 | What if the Moon disappeared tomorrow?, Mara Johnson-Groh | Discover Magazine | https://www.discovermagazine.com/what-if-the-moon-disappeared-tomorrow-40946 | 2019-11-25 | 2026-12-05 | opened-partial | extract | secondary | johnson-groh-2019 |
| S9 | What's in a moon?, Ethan Siegel | Physics World | https://physicsworld.com/a/whats-in-a-moon/ | 2019-07-01 | 2026-12-05 | opened-partial | extract | secondary | siegel-2019 |
| S10 | The Apollo Experiment That Keeps on Giving | NASA | https://www.nasa.gov/solar-system/the-apollo-experiment-that-keeps-on-giving/ | 2019-07-24 | 2026-12-05 | opened-partial | extract | primary | nasa-llr-2019 |
| S11 | Obliquity Variations of Extrasolar Terrestrial Planets, Lissauer and Chambers (conference abstract) | NASA Technical Reports Server | https://ntrs.nasa.gov/citations/20040068133 | 2004-01-01 | 2026-12-05 | opened-partial | extract | primary-limited | lissauer-chambers-2004 |
| S12 | Obliquity Variability of a Potentially Habitable Early Venus (full-text HTML copy; cites the 2012 moonless-Earth work) | arXiv (ar5iv) | https://ar5iv.labs.arxiv.org/html/1602.00053 | undated | 2026-12-05 | opened-partial | extract | primary | venus-obliquity-2016 |
| S13 | Chronobiology by moonlight, Kronfeld-Schor and others (abstract record) | University of Konstanz KOPS, for Proc. R. Soc. B 280(1765) | https://kops.uni-konstanz.de/handle/123456789/42147 | 2013 | 2026-12-05 | opened-partial | extract | primary-limited | kronfeld-schor-2013 |
| S14 | What would happen if the moon disappeared tomorrow? (page body truncated) | Live Science | https://www.livescience.com/55477-what-if-the-moon-disappeared.html | undated | 2026-12-05 | not-opened | none | secondary | livescience-moon |
| S15 | How the Moon Affects the Nocturnal World (page body truncated) | Live Science | https://www.livescience.com/37927-how-moon-affects-nocturnal-animals.html | undated | 2026-12-05 | not-opened | none | secondary | livescience-animals |
| S16 | Length-of-day letter, A and A 700, L18 (HTTP 403; 1.72 ms per century known only from a search summary) | Astronomy and Astrophysics | https://www.aanda.org/10.1051/0004-6361/202555498 | 2025 | 2026-12-05 | not-opened | none | primary | aanda-2025 |
| S17 | Chronobiology by moonlight, Royal Society page (HTTP 403) | Royal Society Publishing | https://royalsocietypublishing.org/doi/10.1098/rspb.2012.3088 | 2013 | 2026-12-05 | not-opened | none | primary | kronfeld-schor-2013 |
| S18 | Chronobiology by moonlight, PMC copy (browser check page only) | PubMed Central | https://pmc.ncbi.nlm.nih.gov/articles/PMC3712431 | 2013 | 2026-12-05 | not-opened | none | primary | kronfeld-schor-2013 |
| S19 | What would happen if we had no moon (ScienceABC, search snippet only) | ScienceABC | https://www.scienceabc.com/nature/universe/what-would-happen-if-we-had-no-moon.html | undated | 2026-12-05 | snippet-only | snippet | tertiary | scienceabc |
| S20 | What if the Moon disappeared tomorrow (CBS News, search snippet only) | CBS News | https://www.cbsnews.com/news/what-if-the-moon-disappeared-tomorrow | undated | 2026-12-05 | snippet-only | snippet | secondary | cbs-news |
## 10. Handoff to the creative stage

- Must-keep claims (C-ids): C1, C4, C5, C7 (verified), plus C16 (the scenario is imagined, state this on screen). Use C6, C9 and C10 only with their uncertainty shown.
- Claims to avoid and why: C15 (no source); C2 and C3 as exact numbers (sources disagree); C12 as 'days would be shorter' (sources disagree and our reasoning points the other way); any statement of ecological collapse (C13 only supports that moonlight influences behaviour); C14 as established fact (one expert's opinion); C17 and C18 are guesses, not findings; the original 1993 paper was not read, so do not quote its numbers as read.
- Decisions for the creator: which angle (A1 to A4); whether to show the tilt dispute openly (recommended by the findings, since C10 is disputed); whether to obtain the Laskar 1993 and Lissauer 2012 papers for verification before scripting; narrator and AI-disclosure wording (CONTENT_RULES 3); whether video-platform coverage should be researched (not done here).
- Approaches that fit these findings, and why: AI cinematic narrative fits an imagined premise that must be labelled imagined (C16); motion-graphics explainer suits the fast versus slow timeline (A2) and the tilt range diagram; mystery and reveal fits A1 only if the reveal ('mostly slow and invisible') is honestly delivered (ETH-02). This is a fit assessment, not a choice.
- Simplest production version that would still work: a diagram-led explainer on one idea (A1 or A2) with a short on-screen 'imagined scenario' label and an on-screen source line for the tilt studies. No production plan is proposed here.

## 11. Creator approval

- [ ] Reviewed and approved by the creator (change Status to APPROVED). Notes:

## 12. Revision log

- 2026-12-06 correction pass. Claims and sources kept; labels and evidence status corrected.
- Sources table gained **Via** (raw, extract, snippet, none) and **Origin** (underlying account) columns. S4, S11 and S13 retyped `primary-limited` (abstracts).
- Claims now list each source with a role (direct, secondary, indirect, basis, unread). Where S2 and S3 (Laskar 1993) were listed as support they are now marked unread, and S5, S11 are marked indirect.
- **C8** lowered from verified to single-source (preliminary conference abstract).
- **C5** stays verified only because Science in School and the Astronomy/Discover article are independent origins; the A&A 2025 letter was never opened.
- C9 and C6 remain single-source and rest on indirect evidence only.
