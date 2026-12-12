# Knowledge-base audit report

Date: 2026-12-05. Scope: the 3 framework notes, the 16 VID cards, `COMMON_PRINCIPLES.md`, and the always-on/ethics-gate decisions. Nothing here touches `generate.py`; retrieval is not built.

## 1. Method and how far to trust this

- Four independent auditors, each a new agent that did not write the file it checked, read the original sources: the book text (327 PDF pages), the Green & Brock text and PDF, and all 24 page images of the Loewenstein scan. The VID auditor read the five analyses plus `COMMON_PRINCIPLES.md`.
- Auditors corrected errors in place with small edits. Where something could not be confirmed, the rule was to mark it "[unverified in source]" and not delete it.
- **What I re-checked myself:** the comparison table in `COMMON_PRINCIPLES.md` against the raw `cuts.json`, `audio.json` and `metadata.json` (all matched); the ethics cards' rule numbers against `CONTENT_RULES.md`; the Green & Brock paper's stated N = 258 for Experiment 4; the existence of the section pointers the cards use in the curiosity and transportation notes.
- **Everything else in section 2 rests on the auditors' reports.** They are model output, not independent human review.

## 2. Results

| Item | Checked | Verified as written | Corrected | Could not verify |
|---|---|---|---|---|
| *Made to Stick* note | 40 studies/reviews, 19 quotes, all numbers, ~75 pages | 20 | 18 | 2 |
| Loewenstein note | ~150 claims, 8 quotes, all 24 pages (all legible), ~60 page cites | ~138 | 11 | 0 |
| Green & Brock note | ~190 claims, 6 quotes, all 20 content pages | ~165 | 22 | 3 |
| 16 VID cards | every pointer, count and label | 4 cards needed no change (VID-05, 13, 14, 15) | 12 cards edited, 15 corrections (the auditor's summary said "15 cards"; its own per-card list shows 12) | framework contents partly checked |
| `COMMON_PRINCIPLES.md` | recent edits | | 5 more fixes after the VID audit | |

All quotes in all three notes were present at the cited page and under 25 words, apart from one wrong page number (fixed).

## 3. Main corrections

**Made to Stick note**
- Goldenberg ad study: the "89% of 200" and "2% of 200" figures were mis-stated. The 200 ads were highly regarded ads (finalists and winners). 89% of the award-winning ones fit the templates, and only 2% of the 200 non-award-winning ads could be classified.
- Labels the book doesn't support were fixed: Driskell et al. is a review, not a meta-analysis; Dadds et al. is not called a review; Brunvand is a quoted expert view, not a study; Bechky was not described as observational; Klein's "field interviews" is not in the book.
- Pennington & Hastie: 78% / 31% restated correctly (the story-ordering condition, identical information).
- A wrong page for the Curse of Knowledge quote, the introduction's start page, and several page ranges reconciled. The Tempe study and Gregory, Cialdini & Carpenter (1982) are one study, not two.
- Kinder and March claims narrowed to what the book says.

**Loewenstein note**
- The paper says curiosity rises as the answer gets closer, "a more gradual increase" after an initial jump (p. 89). The note said both "steadier" and "accelerating". Both fixed.
- "Feedback quick vs delayed" over-read p. 92: the comparison was feedback after each guess against feedback after all three. Fixed in the note and cards CUR-06.
- Disappointment page cites corrected (pp. 75, 86, not p. 76). One hook given a missing "(needs source)".
- Confirmed from the pages: curiosity as deprivation from a gap (pp. 75, 87); **no inverted U in his account** (it belongs to incongruity and Hebb/Berlyne, pp. 82, 84-85, 93); the five triggers (p. 91); the four explanations are untested (p. 93); no case of a proposal presented as evidence.

**Green & Brock note**
- Experiment 4 sample: the paper states N = 258 but its own counts imply about 301. The note now says so and marks it unverified.
- Mechanisms: the paper could not test mediation for two of its proposed routes. The note had implied it did.
- "Only Experiment 4 manipulated transportation" corrected: Experiments 2 and 3 tried via instructions and failed.
- Fiction-label conclusion narrowed (labels gave similar beliefs; beliefs still varied with transportation).
- Several limitations and hook rationales relabelled as our inference.
- Confirmed: every correlational/experimental label; all means, F, p and alpha values checked; the theory section contains nothing misattributed from later work.

**VID cards and `COMMON_PRINCIPLES.md`**
- Invented Reel bullets removed from four cards (not in the sources). Source pointers repaired after the section renumbering. "12 transition questions" restated as "12 questions, mostly transitions".
- My own error: I had written that Veritasium gives no pause figure. It suggests about 1 s. Fixed.
- Pause advice on P8, P7's wording about 3B partly closing its hook, and K's pause description corrected.

**Earlier corrections to older notes (before this audit):** the inverted-U claim in six `knowledge_base/` notes, and caveats on transportation claims in four.

## 4. Always-on and retrieval rules (spec only, not built)

- **Always-on (6 cards, about 1,100 words):** ETH-01 to ETH-06.
- **MTS-04:** reclassified from ethics-gate to **principle**, retrieved during hook development. Its safety content already sits in ETH-01, ETH-02 and ETH-06; its unique content is craft.
- **IDEA-05:** stays an **ethics-gate**, conditional. Trigger: video type is news-reaction, OR the topic or brief contains news/trend keywords. I removed `all` and `explainer-how-it-works` from its video types, which would have triggered it on every topic.
- **Rules so a triggered gate cannot be silently skipped:**
  1. A triggered ethics-gate bypasses ranking and the token cap. If the cap would exclude one, the cap is exceeded.
  2. The dry run lists every triggered gate by id and fails loudly if any is missing from the final selection.
  3. Gate triggers use specific video types and keywords only, never `all`.
  4. The card checker now enforces rule 3 and fails any conditional gate with no trigger keywords.
- Result: 57 cards pass the checker, and the `INDEX.md` is rebuilt.

## 5. Unresolved limitations

- **Green & Brock Figure 1 (p. 717)** could not be viewed as an image. No coefficient from it is reported. The N = 258 vs about 301 mismatch is in the paper and stays unresolved. Experiment 2's degrees of freedom (1,62) don't fit its stated N of 69.
- **Loewenstein's strongest support** is his unpublished 1992 working paper. The note says so, but treat those results as weaker than published experiments.
- **Made to Stick** is a popular book that reports other people's studies, and I did not check any against its original paper. Page numbers are PDF pages, not printed pages. Two items are unverifiable: Mazur's concept testing has no outcome data, and the 1993 maths study and the human-scale comparison have no named researchers. The "survey, not experiment" label for Farrelly et al. is our inference. Kinder's year is 1998 in the text but 1988 in the endnote.
- **VID cards:** the claims made inside the five videos, and the measured audio, were not independently re-checked. The analyses rest on transcripts, storyboards, sampled frames and machine measurements; none was watched or listened to. All five are long-form videos from established channels, with no Reel data.
- **Older `knowledge_base/` notes:** only the Loewenstein and transportation claims were corrected. Their other claims were not audited.
- **No framework note has been tested on Reels or against performance data.**

## 6. Files changed by this audit

- `knowledge/frameworks/made-to-stick.md`, `psychology-of-curiosity.md`, `narrative-transportation.md`
- `knowledge/video-analysis/COMMON_PRINCIPLES.md`
- Cards: 12 VID cards (all except VID-05, 13, 14, 15); MTS-01, MTS-04, MTS-06, MTS-08; CUR-02, CUR-06; ETH-03; TRA-07; IDEA-05
- `knowledge/cards/INDEX.md` (rebuilt)
- `knowledge/AUDIT_REPORT.md` (new)
