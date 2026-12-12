# Common principles across five long-form explainers

Cross-video synthesis of the five analyses in this folder. Written 2026-12-05 from local files only (no web search).

**Read this first.** The five source videos are 6 to 22 minute YouTube explainers. The creator makes 30 to 60 second Reels. **Every "For a Reel" line below is an inference about transferring to Reels. None of it is tested on Reels.** The only evidence here is what five long videos did. **Numeric Reel targets (seconds, number of terms or figures, and similar) are starting hypotheses to test, not findings.**

Source analyses: [V = Veritasium](01_veritasium_rotating_bodies.md), [K = Kurzgesagt](02_kurzgesagt_fermi_paradox.md), [3B = 3Blue1Brown](03_3blue1brown_neural_network.md), [CF = ColdFusion](04_coldfusion_gopro.md), [W = Wendover](05_wendover_ikea.md). Letters after a pointer (for example "V D") mean that file's section.

Framework notes used for support: [Made to Stick](../frameworks/made-to-stick.md), [Psychology of Curiosity](../frameworks/psychology-of-curiosity.md), [Narrative Transportation](../frameworks/narrative-transportation.md). The [viral idea selection note](../frameworks/viral-idea-selection-martin-wang.md) is context only (creator-advice claims, unverified) and is not used as evidence.

---

## 1. Access level and method

- **Available for each video:** a transcript (creator-provided captions for V and 3B; auto-captions with visible errors for K, CF, W), YouTube storyboard thumbnails, sampled frames (0.5 s frames to 6 s, 2 s frames to 30 s, 10 s contact sheets), machine-measured scene cuts, and machine-measured audio (pitch, loudness, pauses, words per minute).
- **Not done for any of the five:** watching or listening. Motion is inferred from stills. Voice claims are machine measurements or readings of transcript text.
- **Method:** I compared sections A to G of the five files. I recomputed nothing. All numbers are as the files state them.
- **Sample caveat:** five long-form videos from established channels. They were picked for being well known, not as a controlled sample. Five is too few to call anything a rule, and the hooks may lean on viewer loyalty.
- **Views** (as fetched 2026-12-05, unverified by me) show these videos got big, not why. No retention, Reel or performance data exists here.
- **Audio caveat:** every file warns that background music can contaminate pitch and loudness. CF's numbers include clip speakers and a sponsor read; 3B's include a guest.

---

## 2. Comparison table

Cuts are detected hard cuts only. All five files say this under-counts dissolves and continuous animation.

| | V (14:48) | K (6:20) | 3B (18:40) | CF (21:57) | W (18:29) |
|---|---|---|---|---|---|
| **Views** | 14.0M | 35.6M | 25.6M | 1.44M | 1.07M |
| **Hook type** | Anomaly shown on screen, then teasers | Overwhelming expectation, then contradiction | Viewer's easy skill, then why it is hard for a machine | Intro "shot on the product", then peak and crash numbers | Rule-breaking claim plus one shopper on a map |
| **First ~5 s** | Sponsor line over branded animation of the effect; first cut 7.54 s | Question spoken at once; alien ring by 1.0 s; white flash; diagram | Four-second logo ident; subject at ~4 s | Static presenter; dissolve to product render at 3.5 s | Store establishing shot; voice at 0.14 s; dissolve at 4.5 s |
| **Spine** | Cosmonaut story, explanation, "will Earth flip?" | Scale ladder, funnel, paradox named, ranked options | Digit puzzle, network built layer by layer, reframed as a function | Rise, fall, strange afterlife | One paradox, four mechanisms, final answer |
| **Loops** | Nested; longest ~13 min | Main loop never answered; two short sub-loops | Hook partly closed; learning left for next video | Five loops, ~5.5 to ~17.5 min gaps | Master loop 15+ min; short micro-loops |
| **Explanation built by** | Demo, then vocabulary, toy model, application | Numbers before the label; funnel of fractions | Concrete before abstract; jargon shrunk | Number cards, screenshots, one-clause definitions | One person, one object, ratios, cause chain |
| **Cut rate** | 6.9/min; median shot 6.3 s | 2 detections (one event); working estimate of a new visual every 5 to 10 s (inference) | 1 cut in total; screen changes in nearly every 10 s sample | 4.7/min; median 2.64 s, mean 12.5 s; none in first 72.6 s | Content ~10.5/min, median ~3.1 s; one cut in first 30 s |
| **Median pitch** | 158 Hz | 131 Hz | 134.5 Hz | 127 Hz | 141.6 Hz |
| **Pitch spread (SD)** | 5.4 st | 7.3 st (upper bound) | 6.16 st (probably inflated) | 6.7 st (likely inflated) | 5.3 st |
| **Pauses/min (0.25 s+)** | 14.5 | 1.7 | 16.0 | 13.9 | 6.7 |
| **Speech rate** | ~164 wpm | ~168 wpm | ~180 wpm | ~172 wpm | ~180 wpm |
| **Tone (from text)** | Conversational, self-deprecating | Conversational-authoritative; jokes, dread, sincerity | Candid, curious, dry | Understated, dry irony | Calm documentary, dry |

**Numbers the files flag as unreliable:**
- **Cut counts for K and 3B** say almost nothing about visual change. Their frames show constant builds.
- **V's animated model section (about 6:44 to 9:53)** shows 0 to 2 cuts per minute, but the animation changes inside the shot.
- **Pitch spread for K, 3B and CF** reaches ranges the files call implausible for speech alone.
- **V's per-window wpm** extremes (82, 46) are called artefacts. K's and CF's caption-based figures are rough (K about +/-10%). Different files estimated wpm differently, so the five rates compare only loosely.
- **K's 1.7 pauses/min** is far below the others (6.7 to 16.0). No file explains it. Unresolved.

---

## 3. Principles

### 3a. Seen in several videos

#### P1. Concrete first, abstract second, label last (5 of 5)

- **Saw:** V shows the wing-nut and racket before axes and the effect's term (V C). K builds nine numbers before the paradox is named (K C). 3B goes digit, pixels, neurons (3B C). CF shows product failures before the label "fast followers" (CF C). W uses one shopper, bookcase and bed before theory (W C).
- **Why it may work.** *Reported finding:* people remember concrete nouns better (Made to Stick, "Concrete"; the book is a practitioner synthesis with no video evidence). *Research proposal:* Loewenstein's account says curiosity needs some existing knowledge to make a gap feel like a gap ([curiosity note](../frameworks/psychology-of-curiosity.md) 2.4). *Our reasoning:* the label feels like a reward once the idea is built.
- **For a Reel (untested):** open on one recognisable object, person or place. Hold the technical term until the viewer has felt the problem. One or two terms at most.

#### P2. The hook is a contradiction or anomaly, not a topic announcement (5 of 5)

- **Saw:** an object misbehaving (V A); certainty turned into a puzzle (K A); easy for you, hard for a machine (3B A); peak versus crash (CF A); inconvenient yet winning (W A).
- **Why it may work.** *Research proposal:* a puzzle or a violated expectation is among Loewenstein's listed curiosity triggers (curiosity note 2.4). *Our reasoning:* a contradiction gives the viewer a specific missing piece.
- **Five opening shapes seen:** show the misbehaving thing and name it later (V); make an expectation feel certain, then break it (K); turn the viewer's easy skill into a hard problem (3B); make the medium the message, then a peak-and-crash pair (CF); one person, one place, one reason to choose otherwise (W). Shared shape: a specific, easily pictured start, then a gap, with the technical label held back (clearest in V, K, 3B). A pattern in the analyses, not a tested hook rule.
- **For a Reel (untested):** state the contradiction in the first sentence. Resolve it, or say plainly that it is unknown (CONTENT_RULES 8; curiosity note 7.1 and 7.5).

#### P3. Jargon gets one plain clause plus an on-screen label (5 of 5)

- **Saw:** V defines "moment of inertia" by feel first (V C). K never says the energy-scale term aloud; the header supplies it (K C). 3B shrinks "neuron" to a number holder (3B C). CF defines each filing or deal term in one clause (CF C). W gives three named effects one clause each, then steps down to plain talk (W C).
- **Why it may work.** *Our reasoning:* it guards against the curse of knowledge that Made to Stick describes (the book's argument).
- **For a Reel (untested):** say the plain version, show the term as text at the same moment. W's three effects in ~25 s is too dense (W F).

#### P4. The picture mirrors the line (5 of 5), built up additively (4 of 5: V, K, 3B, W)

- **Saw:** V's disc gains one element at a time (V D). K adds layers (K D). 3B builds on the prior image rather than cutting (3B D). W's pentagon fills one criterion per clause (W D). CF puts a number card or screenshot under the matching noun, with less additive build (CF D).
- **Why it may work.** *Our reasoning:* one new item per beat keeps the viewer's job small. The [transportation note](../frameworks/narrative-transportation.md) R3 (avoid asking a second job of the viewer) is consistent, but the finding comes from written stories.
- **For a Reel (untested):** one vertical diagram, one new element per spoken line, one colour per meaning.

#### P5. Few hard cuts in the opening; change comes from motion inside the shot (5 of 5)

- **Saw:** detected cuts in the first 30 s: V 2, K 0, 3B 0, CF 0 (none until 72.6 s), W 1. Frames still show builds, push-ins, dissolves and a continuous map move (V A, K D, 3B D, CF D, W A). For K and 3B the near-zero count only reflects continuous animation (their own files call the cut count meaningless), so the support there is the frames, not the detector.
- **Why it may work:** unknown. No framework note covers it.
- **For a Reel (untested):** don't equate engaging with many hard cuts. Aim for visible change every few seconds. These viewers had chosen to click on long videos, so this may not hold in a feed.

#### P6. Pose a question or anomaly, answer it within seconds (5 of 5)

- **Saw:** V has 12 questions, mostly used as transitions, and a satellite question answered in ~10 s (V B, E). K asks at every hinge (K E). 3B has 14 mostly rhetorical questions (3B E). CF's own file is inconsistent: CF E says rhetorical questions are answered at once, CF B says the 1:54 question gets a teaser, not an answer. W poses an anomaly before its cause three times (W B, F).
- **Why it may work.** *Research proposal:* a direct question is the most direct trigger Loewenstein lists. The note reports lab support that guessing then feedback raised curiosity.
- **For a Reel (untested):** one main loop, at most one or two short sub-loops, each closed or flagged as unknown.

#### P7. The ending returns to something planted early (5 of 5 return to something planted; only 3 of 5 close the main hook)

- **Saw:** V answers its opening fear in a few plain words (V B). K reuses the first diagram with one caption changed (K D). 3B revises its early definition on screen (3B B). CF flips a trait planted at 3:25 into an irony line (CF B). W recasts the opening problem as the answer (W B). Only V, CF and W answer the main hook. K leaves its question open by design. 3B partly closes its hook (3B B) and revises a definition.
- **Why it may work.** *Our reasoning:* the ending feels earned. Transportation note R5 (explanation inside the story's turn) is a recommendation, untested.
- **For a Reel (untested):** plant one detail in the first 5 to 10 s, flip it in the last 5 s. Whether echoing frame one helps replays is unverified.

#### P8. The longest silences sit at structural joints (4 of 5; K is a weak fit)

- **Saw (measured):** V after questions and reveals, longest 2.16 s before the sponsor (V G). K's few pauses cluster in the breather after the hook (about 33 to 41 s, plus one at 102 s) and it has almost none elsewhere (1.7 per minute), so it fits only weakly (K G). 3B over key visuals, 2.1 to 3.6 s (3B G). CF on chapter cards, 5.96 s and 5.58 s (CF G). W after short verdict lines, up to 1.7 s (W G).
- **Why it may work:** our reasoning only (silence marks importance). No framework note tests pauses.
- **For a Reel (untested):** one beat of about 0.5 to 1 s after the key reveal. V (about 1 s), 3B, CF and W each suggest a figure in that range; K gives none. It is an analyst's guess: the measured pauses in the videos are about 2 to 6 s.

#### P9. Credibility moves: show the source, admit the trade-off (4 of 5: V, 3B, CF, W)

- **Saw:** V names sources and labels a shaky anecdote as one (V G). 3B admits arbitrary choices and calls its layered story a hope (3B C). CF shows headline and filing screenshots and hedges a suspicion (CF D, G). W admits a quality compromise before concluding (W C). K has a telescope label and a reading card (K D) but no hedging is noted.
- **Why it may work:** our reasoning; it fits the creator brief's sourcing rule. Made to Stick's "Credible" chapter covers checkable proof, with no short-video evidence.
- **For a Reel (untested):** a highlighted line from the real source on screen, and a brief hedge ("roughly") where true.

#### P10. Scale turned into a human-sized comparison, number on screen (4 of 5: K, 3B, CF, W)

- **Saw:** K turns a star count into lifetimes of counting (K C). 3B builds its total from a small multiplication (3B F). CF restates a sale as a small fraction of the peak (CF C). W turns total sales into one per ~60 people (W C).
- **Why it may work.** *Book claim:* statistics land as relationships (Made to Stick principle 8). *Our reasoning:* a ratio is felt, a raw total is not.
- **For a Reel (untested):** show the ratio as text as it is spoken. K and CF suggest keeping figures to two or three.

#### P11. A person or character as entry point (3 of 5: V, CF, W)

- **Saw:** a named cosmonaut (V B), a founder's origin (CF B), a hypothetical shopper (W A). K and 3B open on a concept.
- **Why it may work.** Transportation note R1 and R7 recommend a character with stakes, but its evidence is written stories and the note calls the Reel step an extrapolation. "One person, not the mass" is a book claim.
- **For a Reel (untested):** one person, place and stake in the first seconds. K and 3B show an abstract opener can also work at long length.

#### P12. Dry, calm register without hype words (4 of 5; K is more overt; read from caption text only, the weakest evidence in this file)

- **Saw:** understated humour in V, 3B, CF, W. K is more overt (gag captions, a dark punchline), then drops humour for its sincere ending (K G).
- **Why it may work:** our reasoning; it matches the brief's ban on artificial motivational language.
- **For a Reel (untested):** let the facts carry the surprise; one humour beat at most.

### 3b. Single-source ideas (one of five; test, don't assume)

- **V: freeze a fast motion** with a pause overlay and one arrow (V D). Reel: explains a one-second event cheaply.
- **K: one recurring object that changes state** (the wall becomes several walls, then a graveyard) (K D). Reel: a single shape as the visual spine.
- **3B: visualise the unknown** as a question-mark box (3B F). Reel: a greyed-out part; curiosity note 5.5 proposes the same.
- **3B: plant a simple definition, strike it out and upgrade it** (3B B). Reel: easy model first, visible upgrade last.
- **CF: peak/trough number pair in the hook** (CF F). Reel: two numbers in the first 5 s, one restated as a ratio.
- **W: voice the viewer's guess, then reject it** (W F). Reel: source any "most people think" claim.
- **W: consequence cascade ending on the starting number** (W F). Reel: an arrow chain, 2 to 3 s per link.

---

## 4. Where the videos differ, and what it means

- **Continuous animation vs cutting.** K and 3B have near-zero detected cuts and constant builds. V runs 6.9 cuts/min, W about 10.5 in content, CF comes in bursts (24 cuts in one minute, none for long stretches). V, W and CF vary pace by content: slow graphics for frameworks, fast footage for lists. *Meaning:* the rate of visual change matters more than the cut rate, but we cannot measure the former.
- **Pace and pauses.** V, K and CF slow at payoffs and turning points, 3B while a visual is being built. Pauses run from 1.7/min (K) to 16.0/min (3B), too wide to set a target, and 3B's pauses of up to 3.6 s don't fit a 45 s Reel. The files disagree on whether explanation beats are slow or fast (section 8).
- **Music.** All five show a bed hint. Style unknown. Nobody listened.
- **Opening branding.** V opens with a sponsor line over branded animation and 3B with a four-second ident. K, CF and W start speaking within about half a second (0.14 to 0.56 s measured). *Possible inference:* big established audiences can afford it. A Reel viewer is unlikely to wait.
- **Other disagreements** (pace in explanation, voice energy, deferred payoffs, K's pause rate) are listed in section 8, where they stay unresolved.

---

## 5. What does not transfer, and what must be compressed

**Does not transfer (the files say so too):**
- Length: master loops run 5 to 17 minutes. A Reel holds one.
- Sponsor reads (V, CF, W), Patreon or channel promos (K, 3B). CF's mid-video sponsor needed a recap. Transportation note R3 flags mid-story pitches as a likely distraction (untested).
- Branded idents, mascots and art styles. They are the channels' creative identity (creator brief).
- Deferring the answer to a next video.
- Long sentences: 3B averages about 25 words; W uses long concession chains.
- Several arcs in one video. V and W hold four or more. Split, don't compress.

**Must be compressed (inference):**
- The "and yet" turn: about a minute in W, to a few seconds.
- One toy model, one object, one funnel step, not three.
- Number density: CF has about 15 figures in under five minutes (CF F). A Reel carries two or three.
- W's 40 s map move: one pin and one distance line.
- V's 13-minute payoff gap: a payoff before about 45 s.

---

## 6. Tone and delivery (section G of each file)

**Measurements** (machine output; contamination caveat applies):
- Slow windows follow structure. V: the teaser and final lines. K: the paradox naming. 3B: 118 wpm while the first layer is built. CF: 90 wpm after the chapter break.
- First 10 s: within V it is the widest pitch spread (7.4 st) with zero pauses. 3B's first 10 s measure wider still (8.0 st), most likely the ident music (our inference). CF's first 10 s are its loudest, highest stretch.

**Interpretation** (from transcript or inferred; not heard):
- Emotional arcs end differently: V in relief, CF in irony and an open question, K in sincerity, W in warm resolution, 3B in reassurance.
- Humour tends to precede a heavy turn (K, V). An observation, not a measured pattern.

---

## 7. Open questions and gaps

- **No Reel-length reference videos analysed yet.** All transfer claims are inference.
- **No performance data:** retention, replays, saves, shares.
- **K part 2 not analysed** (ID 1fQkVqno-uI). Whether it closes K's loop is unknown (K Gaps).
- **Voice and music not separated.** Music style and effects unassessed.
- **Established-channel bias.** Branding-first hooks (V, 3B) may only suit loyal audiences.
- **Burned-in captions** are not studied here (only CF and W say none appeared in sampled frames).
- **Age spread, 2015 to 2026:** K's figures need re-sourcing before reuse.
- **All factual claims inside the videos are the videos' own, unverified.**

---

## 8. Tensions inside the analyses

- **Pace in explanation.** V's G advises slowing the explanation beat, but V's E measures the fastest window in the axes walkthrough and says pace rises during step-by-step mechanics. 3B measures the opposite (slow while building the core visual). Unresolved.
- **Reveal pacing.** K's E says pace speeds into each reveal and slows after it. V says it slows at promises and payoffs. Both say slow at the reveal itself; the lead-in differs.
- **Second-person address.** V, 3B and W lean on "you". The transportation note finds no support for "imagine you are" as a transportation device (R4), though it may help for other reasons. Not a contradiction, but do not cite transportation research for it.
- **Voice energy.** V says make story beats the most animated. CF says the hook is the loudest part. 3B says keep energy even and let visuals spike. W says vary pitch where arguing. No consensus; all of it is interpretation.
- **Deferred payoffs.** K leaves its main loop open on purpose and 3B defers one to the next video, while V, CF and W close theirs. Reels cannot defer (curiosity note 7.5).
- **K's pause rate.** 1.7 per minute against 6.7 to 16.0 in the others. No file explains it.
- **Unanswered main loop.** K's main question is never answered. The curiosity note predicts people avoid gaps unlikely to close (a prediction, p. 90) and recommends flagging real unknowns plainly (7.1). K does this, and got large views, but one video proves nothing.

---

## 9. What to look for next in Reel-length examples

When the creator supplies Reel files, transcripts or TikTok/Shorts URLs (`scripts/analyse_video.py --no-llm`), check:

1. **Frame one:** subject on screen at 0.0 s? How much text or branding?
2. **Time to the contradiction:** seconds to the "and yet" line.
3. **Loop count:** one main loop? Closed inside the Reel?
4. **Label timing:** when does the technical term appear?
5. **Number count:** how many figures, each on screen?
6. **Visual change rate:** count visible changes per 5 s by hand, not by cut detection.
7. **Pauses:** one beat after the reveal? How long?
8. **Ending:** does it return to something from the first 10 s?
9. **Captions:** burned-in, word by word, or none? Does text differ from the voice?
10. **Performance numbers with a source:** views, replays, saves, shares. Without them nothing is a pattern.
