# Algorithm Signals & Engagement Words

This file is different from the other 14 — it isn't a script *format*, it's the mechanical layer underneath all of them: how Instagram's Reels system actually decides who sees a video, and what specific spoken/written words and phrases reliably convert attention into the actions (like, comment, share, save) that system rewards. Hook-mechanics and share-driving *emotion* theory are already covered in `../research_papers/synthesis_report_reels_virality.md` and `../research_papers/attention_virality_psychology.md` — this file does not repeat them. Read those first if you haven't.

**Sourcing key used throughout:** 🟦 Meta/Instagram official statement · 🟨 credible creator-economy/industry analysis (not peer-reviewed) · 🟩 academic/peer-reviewed research · 🟥 folklore/unverified stat — flagged explicitly, use only as a testable hypothesis, never a rule.

---

## 1. How the Reels algorithm actually works

### The official picture (🟦)
Instagram's own sources are thinner and vaguer than most creator-economy content implies. Two primary sources exist:

- **Meta's Transparency Center page on "Instagram Reels Chaining"** ([transparency.meta.com](https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/)) describes the actual pipeline: Instagram gathers ~100 candidate reels from people you follow and reels similar to what you've engaged with, runs integrity/policy filtering, then multiple models **predict specific actions** and rank reels by a combined relevance score. The predicted actions it names, each tied to specific input signals, are:
  - *Watching >95% of similar-length reels* — driven by reel length and historical watch time.
  - *Watching <3 seconds* (negative signal) — driven by sound-off viewing, skip-within-2-seconds rate, dismissal rate.
  - *Clicking "Interested"* — driven by authors of reels you under-watched, **how many people liked the reel**, **videos you've saved**, reshared posts, profiles you've clicked.
  - *Commenting* — driven by media/authors you've commented on before, country-level watch time on that reel, your recent comment volume.
  - *Resharing* and *Sharing off-Instagram* — both driven primarily by **your viewing time** and your past reshare/share history.
  - *Following the author*, *Using the audio*, *Clicking tall reels in Explore* — secondary predictions.
  - Meta explicitly states these models and signals "change frequently" — nothing here is a fixed, permanent weighting.

- **Adam Mosseri's "Instagram Ranking Explained" post** ([about.instagram.com](https://about.instagram.com/blog/announcements/instagram-ranking-explained)) names the actions Instagram tries hardest to predict for Reels specifically, in this order: **(1) will you reshare it, (2) will you watch it all the way through, (3) will you like it, (4) will you visit the audio page** (treated as a proxy for "inspired to make your own version"). Separately it lists ranking *input* signals "roughly in order of importance": your own recent activity (what you've liked/saved/reshared/commented on) → your history with that specific poster → information about the reel (audio, visuals, popularity) → information about the poster (followers, engagement level). It also states plainly that **watermarked, low-resolution, muted, bordered, or mostly-text reels get less reach**, and (per later Instagram statements, reported secondhand by Social Media Today) that **Instagram will not recommend reels over 90 seconds**, though longer reels can still be posted for existing followers.

- 🟨 Secondary reporting (Buffer, onlinemarketing.de, t3n — not Instagram's own words, treat as paraphrase) claims Mosseri has repeatedly named **watch time, like-rate, and send-rate ("sends per reach")** as the three metrics he tells creators to actually watch in Insights, with likes weighted slightly more for reaching your existing followers and sends weighted slightly more for reaching non-followers. This is consistent with the official sources above but is not itself a direct Instagram quote — treat the specific "three signals" framing as industry paraphrase of official intent, not verbatim policy.

### What this means, stated carefully
- **Shares/resends and completed watch-time are the signals Instagram's own post puts first**, for both Reels-specific ranking and for reaching non-followers. 🟦
- **Saves** appear in official sources as an input to the *"Interested"* prediction and as part of "your own activity" used to personalize future ranking — Instagram does not state a numeric weight for saves vs. likes vs. shares anywhere in the official sources found. Any specific "saves are worth 3x a like" style number circulating in creator blogs is 🟥 folklore with no traceable primary source — including the often-repeated line that "Instagram surfaces reels by save rate, not view count" (found only in an uncited blog post).
- **Comments** feed a real prediction model (commenting) but notably are *not* in Mosseri's named top-4 predicted actions for Reels, and one analyst explicitly noted comments are absent from his "signals to watch" framing. Comments likely matter more as a *relationship/activity* signal (did you comment with this creator before) than as a raw volume metric. 🟦/🟨
- **Likes** are real ranking inputs but are the ceiling-case, lowest-effort signal — Mosseri has said likes still carry weight because they give Instagram more information, but multiple sources (including Instagram's own emphasis on resharing/watch-time first) suggest likes alone are the weakest lever for *reach to new audiences* specifically, even though they still matter for ranking among already-interested viewers. 🟦/🟨
- **Replays** are not explicitly named as a ranking input in any official source found; their effect is plausibly folded into "watch time" (rewatching a 10-second reel 3 times likely registers similarly to one long watch) but this is 🟨 reasonable inference, not a confirmed mechanism.
- **Bottom line for scriptwriting:** optimize in this priority order per the official sources — (1) make it worth rewatching/finishing (watch time), (2) give people a concrete reason to send it to one specific person or repost it (shares), (3) give people a reason to save it (bookmarkable value), (4) comments and likes are real but secondary and follow from the first three rather than needing separate bait tactics.

---

## 2. What makes people SAVE

Saves are driven by **reference/utility value** — the viewer's implicit reasoning is "I will want this again and won't remember it by then." This is structurally different from share value (which is about *someone else*) and like value (which is about *in-the-moment* reaction).

**Content patterns that earn saves:**
- **Checklists, numbered steps, or "the 3 things" structure** — anything with enumerable, re-referenceable units. Maps directly onto file `07_listicle_countdown.md`.
- **Information too dense to absorb in one watch** — a script that deliberately packs one extra layer in than a single viewing can retain creates a legitimate (non-manipulative) save reason.
- **"Reference" framing**: content positioned as something to return to before a specific future moment (a decision, a conversation, an exam, a trip) rather than pure entertainment.
- **Name-the-use-case specificity** — "save this for the next time someone tells you X" beats a generic "save for later," because it gives the save a retrieval trigger.

**Phrasing that prompts the save action (🟨 creator-economy consensus, not Meta-confirmed; test don't assume):**
- "Save this — you'll want it when [specific future trigger]."
- "Screenshot this" / "Save this before it disappears from your feed."
- On-screen text restating the core fact as a standalone, re-readable card in the final 1-2 seconds (so a paused frame is itself useful) — this is a *content* design choice, not just a spoken line.
- Avoid vague "save for later" with no reason attached — 🟨 one practitioner source argues an unanchored save-CTA reads as filler and underperforms a specific one, though no controlled data confirms this.

**Niche-tailored examples:**
- *Neuroscience/science educator:* "Save this — next time you can't sleep, do step 2 instead of scrolling." / "This is the actual mechanism, not the oversimplified version you were taught — save it so you have the real one on hand."
- *What-if speculative series:* "Save this one — next time the 'simulation theory' argument comes up, you'll have the actual physics." (Converts a speculative narrative into reference value, which narrative content doesn't naturally have — this is a deliberate bridge, not automatic.)

---

## 3. What makes people SHARE

Per the existing baseline research, sharing is driven by **arousal** (awe, anger, anxiety — not valence) — see `attention_virality_psychology.md`. This section adds the *mechanical trigger phrase* layer on top of that emotional substrate: arousal makes someone *want* to share; a concrete addressee or packaged reason makes them *actually* do it.

**Content patterns:**
- **"Someone I know would relate to this exactly"** content — i.e., the video implicitly sorts itself into a relationship category (this is my sibling, this is my ex, this is my coworker). Specificity in the hook ("the friend who always...") does this work without needing an explicit tag-prompt.
- **Disbelief/debate payload** — content engineered to be shared as ammunition in a conversation the viewer is already having (pairs with `15_controversial_opinion_debate_bait.md`).
- **Identity-affirming or in-group content** — sharing as a way to say "this is us" or "this is so me," which is a social-currency mechanism (Berger's STEPPS) independent of arousal.

**Phrasing (🟨 widespread creator practice; the one closest-to-evidence data point is a small BYU descriptive study finding 8/8 analyzed giveaway captions used imperatives like "tag a friend," and that leading with the imperative increases the odds it gets executed — small sample, not causal proof):**
- "Tag the friend who does this." / "Send this to the person who needs to hear it."
- "Who do you know who..." (works as both a share-prompt and a comment-prompt simultaneously).
- Avoid numeric share-gaming phrasing ("send this to 5 friends or...") — 🟥 one source claims Instagram classifies numeric send-quotas as manipulative, unconfirmed against an official source, but it matches the spirit of Instagram's own stated engagement-bait concern (see Section 7) closely enough to avoid regardless.
- A naturally embedded, non-asked-for share trigger ("this is the fact that ends every dinner-table argument about X") outperforms an explicit CTA when the content itself is arousal-generating — the CTA should be a nudge on top of inherent shareability, not a substitute for it.

**Niche-tailored examples:**
- *Neuroscience educator:* "Send this to whoever told you multitasking works." (debate-ammunition framing)
- *What-if speculative series:* "Tag someone who still thinks [common assumption] — this changes the whole argument."

---

## 4. What makes people COMMENT

Comments are driven by **open loops that require the viewer's own input to close**, not just open loops that get closed by the video itself. Three mechanisms recur in the research and creator practice:

1. **Genuine open-ended questions.** A small BYU student project (10 companies, 10 captions with a question vs. 10 without) found captions ending in a question drove meaningfully higher engagement, in some cases tripling comment counts — small, non-peer-reviewed sample, directionally consistent with wider practitioner consensus that yes/no questions underperform open-ended ones (closed questions invite a one-word reply or none at all). 🟨
2. **Debate bait / controversial-but-safe statements** — see `15_controversial_opinion_debate_bait.md` for the full framework and credibility guardrails; the comment-driving mechanism here is that a stated position invites disagreement-as-engagement, which is higher-arousal (and thus more likely to be acted on) than a neutral question.
3. **Comment-to-unlock / keyword-triggered CTAs** ("comment 'BRAIN' and I'll send you..."). This is a real, functioning mechanism (keyword-triggered auto-DM tools like Manychat), confirmed as a legitimate practice by Instagram itself in 2025 clarifications. **But read Section 7 before using this** — Instagram has explicitly named "asking people to comment with a specific word, number, or emoji" as its own example of engagement bait that reduces recommendation reach. The 2025 clarification carves out an exception only for genuine audience interaction (e.g., delivering a real resource via ManyChat is fine), not for comment-count gaming. 🟦

**Phrasing patterns:**
- Genuine open question, specific not generic: "What's the one memory you'd actually want to delete — not a hypothetical, name it" beats "What do you think?"
- Fill-in-the-blank: "The thing nobody tells you about [X] is ___" left visually/verbally incomplete on screen, inviting completion in comments.
- Stated position + invitation: "Unpopular opinion: [claim]. Tell me where I'm wrong." — invites disagreement without accusing the viewer directly (keeps the "you" framing on the *claim*, not the *viewer* — see Section 6 on the second-person backfire caveat).
- Keyword-unlock, used sparingly and attached to a genuinely real resource: "Comment 'SOURCE' and I'll send you the actual study" — functions as both a comment driver and a DM/relationship signal, but should be rare enough not to read as a formula (see Section 7).

**Niche-tailored examples:**
- *Neuroscience educator:* "Which of these have you actually caught yourself doing — be honest in the comments." / "Comment 'STUDY' if you want the actual paper this is from."
- *What-if speculative series:* "If this actually happened, what's the first thing you think breaks? Argue it out below."

---

## 5. What makes people LIKE

Per Instagram's own ranking explainer, liking is one of the four predicted actions for Reels ranking, but across every official and secondary source found, it's the **lowest-differentiating, lowest-effort signal** — it requires one tap, carries no relationship/retrieval/social information the way a save, share, or comment does, and (per Mosseri, via secondary reporting) is weighted somewhat more toward reach among people who already follow you than toward reaching new audiences. 🟦/🟨

What still drives likes, briefly:
- Immediate emotional payoff at the resolution beat (the "oh, nice" moment) — likes track in-the-moment affective response more than any deliberate CTA.
- Likes correlate strongly with simply finishing the hook's promise cleanly (see the baseline report's point that a broken clickbait promise reduces liking *and* sharing) — the single best lever for likes is just a well-executed payoff, not a phrase.
- There is no credible evidence that asking for likes ("like if you agree") increases likes in a way that offsets the reach penalty described in Section 7 — Instagram's own 2017 Facebook engagement-bait policy specifically named "LIKE this if you're a [X]" as the original example of a pattern it demotes. 🟦

---

## 6. Word-choice / phrasing cheat sheet

A scriptwriter's scan-and-grab list. Each item is tagged with its evidence tier.

**Specificity over vagueness**
- Swap vague claims for a concrete number, named mechanism, or named entity: "scientists found something wild" → "a 2024 Stanford study found a 23% drop in X." Specificity itself acts as the pattern interrupt in a feed saturated with vague curiosity-bait (🟩 Le Quéré & Matias 2025 curvilinear curiosity-gap finding, cited in `attention_virality_psychology.md`).
- Payoff must match the hook's specific promise exactly — a broken promise measurably reduces both likes and shares (🟩 Frontiers 2022 clickbait study, same file).

**Second-person "you" — use it, but read the caveat every time**
- "You" increases perceived relevance and persuasion in neutral/positive framing, and is linked to higher engagement in cultural/advertising content (🟩 2020 *Psychological Science* song-lyric study; Stanford GSB ad-copy summary).
- **Backfire condition, already established in the baseline research:** "you" directed at the viewer in an adversarial/correcting frame ("you're wrong about X") reads as accusatory and reduces persuasion/sharing (🟩 Tormala & Hussein). **Build on this rather than drop "you" entirely**: keep second-person address on neutral or complimentary framing ("you've probably felt this") and redirect correction onto the *myth* or a third party ("most people think X, but...") rather than onto the viewer directly.

**Directive / imperative phrasing**
- Leading a caption or CTA with the imperative verb itself (Save, Tag, Send, Watch) rather than burying it mid-sentence appears to increase the odds the action gets executed, per a small descriptive study of giveaway captions (🟨 BYU study, 8/8 sample — directional, not proof).
- Imperatives work best when paired with a *reason clause* immediately after ("Save this — you'll need it when...") rather than standing alone.

**Question framing**
- Open-ended questions ("What's the first thing that..." ) outperform closed yes/no questions for comment volume, per small practitioner/student data (🟨). Avoid questions answerable in one word if the goal is comment volume.
- A posed-but-unanswered question early in a script functions as Loewenstein's information gap (🟩 well-supported mechanism, see baseline research) — distinct from, and better-evidenced than, "Zeigarnik effect" framing that creator culture often misattributes this to.

**Concrete vs. abstract language — genuinely mixed evidence, don't oversell either side**
- Some persuasion research favors concrete, sensory-specific language, especially under audience uncertainty or with weak arguments (🟩 toothpaste-attitude thesis; 2020s advertising-uncertainty study).
- Other research finds abstract language outperforms concrete language for high-prior-knowledge audiences and increases perceived conviction (🟩 word-of-mouth studies; Benjamins chapter found no concreteness effect at all once education level was controlled for).
- **Practical resolution for this creator's niche:** default to concrete, sensory, numbered specifics for the *hook and payoff* (where the audience has low prior knowledge of the specific fact being revealed), and allow more abstract, conviction-signaling language in framing/stakes beats aimed at an audience that already has baseline topic familiarity (returning subscribers). Treat this as a reasoned inference, not a settled finding — test both.

**Words/structures with the strongest multi-source backing, ranked by confidence:**
1. Concrete numbers and named sources over vague "experts say" (🟩+🟨 strong convergence)
2. Imperative verb placed early + reason clause attached (🟨 directional)
3. Open, specific questions over closed/generic ones (🟨 small-sample but directionally consistent across sources)
4. Neutral/affirming "you," redirected-at-the-myth "you" in corrective content (🟩 solid, with the documented caveat)
5. A single, legible save/share reason tied to a concrete future trigger, not a bare "save this" (🟨 reasonable inference from utility-value theory, untested at scale)

---

## 7. Pitfalls

**Platform-policy risk (🟦 directly sourced)**
- Instagram's own 2025 statements name **asking people to comment with a specific word, number, or emoji purely to farm engagement** as its working example of "engagement bait" that will reduce a post's recommendation reach. This directly implicates the popular "comment 'X' for the link" lead-gen tactic (Section 4) when it's used as a numbers-game rather than a genuine resource delivery — Instagram explicitly distinguishes "earnestly engaging... to connect personally, generate leads, or drive conversions" (fine) from "attempting to game the system... to maximize the quantity of engagements" (penalized). The difference is intent and whether a real payoff follows, not the surface phrasing — use keyword-comment CTAs sparingly, always attached to a real resource, never as a stock formula on every video.
- Facebook's older, foundational engagement-bait policy named the literal "LIKE this if you're a [type]" pattern as the original target for demotion — treat any like-begging phrasing as actively penalized, not just low-value.
- Numeric share-quota phrasing ("send this to 5 friends") is reported (unconfirmed against an official Instagram source) as treated as manipulative — avoid regardless, since it mirrors the comment-bait logic Instagram has confirmed it penalizes.
- Reels over 90 seconds are reportedly excluded from recommendation distribution entirely (per Instagram statements reported by Social Media Today) — a structural, not phrasing-level, constraint worth knowing when scripting longer narrative "what-if" pieces.

**Credibility risk specific to a science educator (inference, not sourced policy)**
- Comment-bait and like-bait phrasing reads as transparently manipulative to an audience that has chosen to follow a *credentialed, trust-based* channel — the parasocial/trust mechanism this creator's channel depends on (per the baseline report) is more fragile to perceived manipulation than a pure entertainment account's would be. A single viral "comment X" video might work once; repeated use risks training the audience to see the channel as formulaic rather than authoritative.
- Overusing the "you're wrong about X" second-person correction frame on contested science topics both backfires empirically (Tormala & Hussein, Section 6) and risks an adversarial tone mismatch with an educational brand.
- Debate-bait framing (Section 4, cross-ref `15_controversial_opinion_debate_bait.md`) is explicitly flagged in that file as the highest-credibility-risk format in the whole library — the same caution applies to any comment-farming phrasing layered on top of it: stacking "controversial take" + "comment bait" CTA compounds the manipulation-read risk rather than just adding engagement.
- Unverified "X% more likely to be shared" stats, of the kind found throughout this research pass, should never be stated on-camera as fact to an audience that trusts this channel for scientific rigor — if a number like this is used in a script, it should be sourced and hedged the same way this document hedges it, not presented as settled.

**General overuse risk**
- Multiple sources (both official Instagram guidance and creator-economy analysis) converge on the same point from different angles: a CTA or phrasing trick that appears on *every single video* degrades both audience trust and algorithmic reads of authenticity. Rotate which of the four actions (like/comment/share/save) a given script explicitly asks for, if it asks at all — and let strong hook/payoff execution (Sections 2-5) do most of the work before reaching for an explicit CTA.
