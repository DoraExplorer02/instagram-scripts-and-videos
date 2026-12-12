# Research brief: why Kodak collapsed

Status: RESEARCHED

*Status values: DRAFT (scaffold) → RESEARCHED (filled, checked) → APPROVED (creator signed off). Follow `knowledge/research/RESEARCH_PROTOCOL.md`. This is a research brief, not a script.*

## 0. Context

- Topic: why Kodak collapsed
- Account: personal-creator
- Video type: business-case-study, story-narrative (confidence medium; inferred from topic words: business-case-study (collapse, named subject Kodak with cue 'why'); story-narrative (collapse, named subject Kodak with cue 'why'). Several types are plausible (business-case-study, story-narrative); none is forced. Override with --video-type.) [reclassified 2026-12-06 from the topic alone; the first scaffold had defaulted to explainer-how-it-works because no keyword matched]
- Creative context (written by the assistant when scaffolding, NOT by the creator; not used for classification): Business case study; creator on camera plus B-roll possible; must be fair to the company and sourced.
- Date scaffolded: 2026-12-05
- Triggered gates: none
- Researcher and tools: Claude (researcher agent), using WebSearch and WebFetch only, on 2026-12-05. Facts are as of 2026-12-05. WebFetch returns a model-written extract of each page, not raw text, and long SEC filings were only read in their first 100,000 characters (and the FY2011 10-K in a second 100,000-character slice), so 'opened-partial' is used for those. No video was watched and no transcript was read.
- Access labels corrected 2026-12-06: S6 to S12 were logged opened-full but were read through model-generated extracts, so they are now opened-partial (Via extract). No source in this brief is opened-full.
- Not accessed: Kodak's own 19 January 2012 press release (HTTP 403), the Snopes fact-check (HTTP 402 paywall), Chunka Mui's 'How Kodak Failed' (HTTP 403), PetaPixel articles (HTTP 403), the New York Times 2008 article containing Sasson's quoted reaction (nytimes.com not reachable by search or fetch), Scott Anthony's Harvard Business Review piece (the HBR page itself never opened; only a search summary), the Vinokurova working-paper PDF (binary, unreadable here), any YouTube/TikTok/Instagram video or its view count. Court dockets (Case 12-10202) were not opened. Notes and financial statements after character 200,000 of the FY2011 10-K, and after 100,000 of the FY2014 and FY2003 and FY1999 10-Ks, were not read.

## 1. Knowledge loaded

Selected by `retrieve.py` for task `strategy`. Read these cards before choosing an angle.

- ETH-01 (always-on): Honest-gap test for every hook [rule]
- ETH-02 (always-on): The payoff must match the hook [rule]
- ETH-03 (always-on): Story-led Reels carry a higher accuracy duty [rule]
- ETH-04 (always-on): Source every factual claim; never invent [rule]
- ETH-05 (always-on): Keep findings and recommendations apart; flag uncertainty [rule]
- ETH-06 (always-on): No bait, fake urgency or attacks on people in hooks [rule]
- CUR-05 (ranked): Size the gap to one insight a 30-60 s answer can close [experimental]
- TRA-04 (ranked): Pinocchio task - transported readers flagged fewer false notes [correlational]
- TRA-03 (ranked): Fiction or nonfiction label made no difference [experimental]
- VID-09 (ranked): Credibility moves: show the source, admit the trade-off [observed-in-3-4-videos]
- TRA-02 (ranked): What the four experiments showed and did not show [correlational]
- TRA-01 (ranked): What narrative transportation is [framework-supported]
- IDEA-04 (ranked): Make people feel seen (with honesty limits) [untested]
- VID-02 (ranked): Hook on a contradiction, not a topic announcement [observed-in-5-videos]

Also cited in the brief text but not in the regenerated list above: CUR-08 (People avoid gaps that look unclosable).

Creative approaches the chooser proposes (**candidates only, not chosen**; the creator decides in Phase 5):

- Investigative (`investigative`): account fit 3/3 for personal-creator; video type business-case-study, story-narrative; topic words: collapsed, collapse
- Cinematic documentary (`cinematic-documentary`): account fit 2/3 for personal-creator; video type business-case-study, story-narrative; topic words: collapse
- Mystery and reveal (`mystery-reveal`): account fit 2/3 for personal-creator; video type story-narrative; topic words: why

## 2. Central question and research questions

Central question: Did Kodak fail because it invented the digital camera and ignored it, or because of something harder to see, and what do filings and business historians actually show?

Research questions:

- RQ1. What is the documented timeline from Kodak's late-1990s peak to the January 2012 Chapter 11 filing, and which numbers come from filings?
- RQ2. What exactly was built in 1975, who built it, and what is documented about why it was not commercialised?
- RQ3. What did Kodak do in digital between 1981 and 2011 (products, spending, market position), i.e. did it ignore digital?
- RQ4. What do scholars and former insiders say was the main cause, and where do they disagree?
- RQ5. What is the fairest defence of Kodak's management?
- RQ6. Which numbers can be given a human-scale comparison, and where does each come from?
- RQ7. What is still disputed or not documented?

## 3. Claims table

*Class: fact, interpretation, hypothesis, source-opinion. Sources: S-ids from section 9, or `needs source`. Status: verified, single-source, disputed, needs source, reasoned, untested.*

| ID | Claim | Class | Sources | Status | Notes |
|---|---|---|---|---|---|
| C1 | Eastman Kodak and its U.S. subsidiaries filed voluntary Chapter 11 petitions on January 19, 2012 in the U.S. Bankruptcy Court for the Southern District of New York (Case No. 12-10202); foreign subsidiaries were not part of the filing. | fact | S1:direct, S2:direct | verified | Both are Kodak's own SEC 10-Ks. |
| C2 | Kodak's debtor-in-possession credit agreement was for up to $950 million: up to $250 million in asset-based revolving facilities and a $700 million term loan. | fact | S1:direct | verified | Entered into January 20, 2012 per the 10-K. Lender names not checked. |
| C3 | The bankruptcy court confirmed the reorganisation plan on August 23, 2013, and it became effective on September 3, 2013. | fact | S2:direct | verified | Kodak adopted fresh-start accounting as of Sept 1, 2013. |
| C4 | Kodak's net sales from continuing operations were $7,609 million in 2009, $7,167 million in 2010 and $6,022 million in 2011; 2011 net loss attributable to Kodak was $764 million. | fact | S1:direct | verified | Figures as reported in the FY2011 10-K. The filing also says the bankruptcy filing raises substantial doubt about going concern. |
| C5 | In 1999 Kodak reported sales of $14,089 million, net earnings of $1,392 million and 80,650 employees. | fact | S4:direct | verified | Figures as originally reported in the FY1999 10-K. |
| C6 | Kodak's headcount fell by roughly four fifths between 1999 (about 80,650 employees, C5) and 2011 (about 17,100 FTE, C6b); the counts use different bases (employees, then full-time equivalents), so the comparison is approximate. | interpretation | S4:basis, S3:basis, S1:basis | reasoned | Our arithmetic from C5, C6a and C6b. Split from the original C6, which mixed three filings and two bases in one 'verified' fact. |
| C6a | Kodak reported about 63,900 full-time-equivalent employees at the end of 2003. | fact | S3:direct | verified | From the FY2003 10-K (FTE basis). Split from the original C6. |
| C6b | Kodak reported about 17,100 full-time-equivalent employees at the end of 2011. | fact | S1:direct | verified | From the FY2011 10-K (FTE basis). Split from the original C6. |
| C7 | In 2003 worldwide consumer film sales fell 9% and U.S. consumer film sales fell 18%; Kodak itself attributed an 8% U.S. industry volume fall mainly to digital substitution and forecast a 10% to 12% U.S. decline for 2004. | fact | S3:direct | verified | Kodak's own filing shows it acknowledged substitution in writing by early 2004. 2003 net earnings from continuing operations were $238 million on sales of $13,317 million. |
| C8 | In 1975 Kodak engineer Steven Sasson built a prototype portable digital camera that Kodak did not commercialise. | fact | S5:secondary@sasson-account, S8:secondary@sasson-account | single-source | Corrected 2026-12-06: was 'verified' on two secondary sources. Both draw on Sasson's own accounts, so they are one origin. The patent grant is split out as C8b. |
| C8b | A patent for the prototype camera was granted (1978, according to IEEE Spectrum). | fact | S8:secondary | single-source | Direct verification would need the patent record, which was not opened. Split from the original C8. |
| C9 | The prototype used a 100 by 100 pixel Fairchild CCD, recorded black-and-white images to cassette tape (about 23 seconds per image), weighed roughly 3.6 kg (about 8 lb) and the first image was made in December 1975. | fact | S8:secondary@sasson-account, S11:secondary@sasson-account | single-source | Specs agree between the two articles, but both rest on Sasson's recollection. No primary document (lab notebook, patent) opened. |
| C10 | Kodak's reasons for not commercialising the 1975 camera, as recorded by business historians, were doubts about customer interest in viewing photos on a TV screen, low resolution and high cost. | fact | S5:secondary | single-source | One peer-reviewed article. S8 says executives saw no market. |
| C11 | Sasson says the camera was poorly received partly because it "didn't result in any consumables being used" and that Kodak feared cannibalising film. | source-opinion | S11:secondary | single-source | His view, given in a 2023 news interview. Sasson also says he predicted consumer availability in 15 to 20 years. |
| C12 | The widely quoted line that management told Sasson "that's cute, but don't tell anyone about it" comes from a 2008 New York Times interview. | fact | needs source | needs source | Seen only in search summaries; the NYT piece and the exact wording were not opened. Do not quote until traced. |
| C13 | After Sony publicly demonstrated an electronic still camera on August 24, 1981, Kodak's managers took a digital future seriously: a megapixel sensor in 1986, a professional digital SLR in 1991, Photo CD, and a consumer camera partnership with Apple in 1994. | fact | S5:secondary | single-source | S12 (student blog) also mentions Photo CD in 1992 but is tertiary. |
| C14 | Kodak spent more than 5% of revenue on R&D from 1966 to 2006, a total of $28.7 billion in nominal terms. | fact | S5:secondary | single-source | The authors' figure; underlying data not opened. Not all of it was digital. |
| C15 | Kodak's digital photography business did not break even until 2003, and Kodak held the leading U.S. digital camera market share in 2004 and 2005. | fact | S5:secondary, S13:indirect | single-source | S13 is a news summary of a YouTube video, not independent data. |
| C16 | Kodak's Digital Capture and Devices segment was 28% of 2010 revenue and 15% of 2011 revenue (23% in 2009); the licensing part of the segment was 12% of 2010 revenue and 1% of 2011 revenue. | fact | S1:direct | verified | Licensing income was large in 2010, so digital looked bigger than its product sales alone. Segment definitions are Kodak's. |
| C17 | In 1999, digital and digitization products were $2,333 million (17% of sales) and carried a loss of $116 million; Kodak described digitization options as aiming to stimulate more pictures, adding to film and paper consumption. | fact | S4:direct | verified | Kodak's own framing in 1999: digital as a way to sell more film and paper. |
| C18 | Kodak launched consumer inkjet printers in 2007. | fact | S5:secondary | single-source | Corrected 2026-12-06: the original C18 also stated the 35% shipment growth and was marked verified although the launch year came only from S5 (secondary). The growth figure is split out as C18b. |
| C18b | Kodak's 2011 consumer inkjet unit shipments grew 35% year on year. | fact | S1:direct | verified | Growth in units says nothing about profit. Split from the original C18. |
| C19 | Kodak sold about 1,100 digital imaging patents for $525 million in a deal announced December 19, 2012 to a consortium led by Intellectual Ventures and RPX; Kodak had hoped for about $2.6 billion. | fact | S10:secondary | single-source | One outlet opened. The court approval and other buyers' details appeared only in search summaries. |
| C20 | Former Kodak senior vice president Willy Shih argues the story that managers failed to see digital coming is wrong: leaders tracked it, but film's technology and cost structure, retailer ecosystem, and organisational conflict made a transition extremely hard. | source-opinion | S6:secondary | single-source | Insider view (Shih was at Kodak 1997 to 2003 and president of its consumer digital business), so both informed and potentially self-interested. |
| C21 | Vinokurova and Kapoor argue Kodak's failure cannot be blamed only on fear of cannibalisation or rigid routines; it followed decades of attempts to find new growth (copiers, pharmaceuticals, digital) and three obstacles: judging new paths against film's past, high uncertainty, and large short-term costs. | source-opinion | S5:secondary | single-source | Peer-reviewed, open access, 2025. |
| C22 | Kamal Munir argues Kodak's decline is better explained by its past success than by slow adaptation or executive failings, including a gender shift in who took photos that hurt printing. | source-opinion | S9:secondary | single-source | His figures (about 70% U.S. film share in the 1950s, close to 70% film gross margins, over 60% of 1970s U.S. pictures taken by women) are his own account and were not checked against primary data. |
| C23 | Larry Keeley argues Kodak understood the threat early but judged it through its strengths, and that its new ventures were too small to offset falling film profits; he says a 1979 internal report reportedly predicted a permanent film-to-digital shift by 2010. | source-opinion | S7:secondary | single-source | The 1979 report was not found or opened; 'reportedly' is Fortune's wording as extracted. Do not use the 1979 report claim until sourced. |
| C24 | "Kodak invented the digital camera and ignored digital" is an oversimplification: the 1975 prototype was not commercialised, but filings and scholarship show about four decades of digital investment, a leading U.S. digital camera share by 2004 and 2005, and a business that did not turn profitable. | interpretation | S5:basis, S6:basis, S3:basis, S4:basis | reasoned | Our synthesis. It does not say management made no mistakes. |
| C25 | What mainly caused the collapse (cannibalisation fear versus industry structure and economics versus legacy culture versus smartphones) is not agreed. | interpretation | S5:basis, S6:basis, S9:basis, S11:basis | disputed | Sasson stresses film's consumables; Shih stresses structure and cost; Munir stresses success and culture; Vinokurova and Kapoor stress uncertainty and high short-term costs. |
| C26 | Kodak's sales fell by more than half between 1999 ($14,089 million) and 2011 ($6,022 million), about 57%. | interpretation | S4:basis, S1:basis | reasoned | Our arithmetic from C4 and C5; the 2011 figure is continuing operations as reported in 2012, so the comparison is approximate. |
| C27 | HYPOTHESIS: a hook that sets the popular 'invented it and ignored it' story against Kodak's own 1999 and 2011 figures will feel more surprising to viewers than a plain 'Kodak missed digital' story. | hypothesis |  | untested | Audience guess, not tested with any viewers. |
| C28 | HYPOTHESIS: a creator on camera handling a physical roll of film and a phone, or showing the filing's page on screen, will make the numbers feel more credible than voiceover alone. | hypothesis |  | untested | Presentation guess; related to VID-09 but not tested here. |
## 4. Findings by evidence class

*Claim IDs only; each must match its class in the table.*

### 4a. Facts
- C1, C2, C3, C4, C5, C6a, C6b, C7, C8, C8b, C9, C10, C12, C13, C14, C15, C16, C17, C18, C18b, C19

### 4b. Interpretations
- C6, C24, C25, C26

### 4c. Hypotheses (creative or untested)
- C27, C28

### 4d. Source-opinions (recorded as their holders' views, not our findings)
- C11, C20, C21, C22, C23

## 5. Angles

*At least three, our proposals. Each: name, what the viewer should understand or feel, claims it depends on (C-ids), why it is interesting, main risk.*

- A1. The two Kodaks: what the 1975 camera really was, against what Kodak actually did next. The viewer should understand that the famous prototype was a real, small, slow device and that Kodak then spent decades and billions on digital, so 'ignored it' is the wrong frame. Depends on C8, C8b, C9, C10, C13, C14, C15, C24. Interesting because it replaces a repeated myth with a more surprising and sourced story. Main risk: it can read as excusing Kodak; it must also carry C11 and C25 (insider and critic views that cannibalisation did matter) and not overclaim.
- A2. The digital sale that fed on itself: Kodak's own 1999 framing of digital as a way to sell more film and paper, the 2003 film declines, and the 2011 numbers show how a profitable core and a shrinking one collide. Depends on C5, C6, C6a, C6b, C7, C17, C16, C4, C26. Interesting because every number comes from Kodak's own filings and a viewer can check them. Main risk: figures span different reporting bases (C26, C6) and a numbers-only story can be dry; the 'why' still rests on disputed interpretation (C25).
- A3. Four experts, four causes: Sasson, Shih, Munir and the Vinokurova-Kapoor paper each point at a different cause, and the honest answer is that historians have not settled it. Depends on C11, C20, C21, C22, C25. Interesting because it models fair, source-led thinking about a case study usually told with certainty. Main risk: a 'nobody agrees' ending can feel unresolved (see CUR-08) and the Munir figures are not independently checked.
- A4. The last move: the bet on inkjet, the cash squeeze, the bankruptcy filing and the $525 million patent sale against a $2.6 billion hope. Depends on C1, C2, C3, C18, C18b, C19, C4. Interesting because it covers the actual mechanism of the 2012 filing rather than the 1975 myth. Main risk: C19 is single-source and the cash-flow explanation (C21) is one scholarly view; the filing's own cash figures were not retrieved.

## 6. Counterarguments and complications

*Strongest honest objection, common misconception, who disagrees. Source each, or write `needs source`. If none found, say what was checked.*

- Strongest honest objection to 'Kodak ignored digital': Kodak invested heavily and early. Per S5, it built a megapixel sensor in 1986 and a professional digital SLR in 1991, spent more than 5% of revenue on R&D from 1966 to 2006, and led U.S. digital camera share in 2004 and 2005 (C13, C14, C15). Shih, a former executive, argues leaders tracked the shift closely (C20, S6).
- Fair defence of management: the 1975 device was 100 by 100 pixels, took about 23 seconds to record and used tape (C9); doubts about resolution, cost and demand were reasonable at the time (C10). Film coating was a hard-to-copy specialism whereas digital ran on commodity semiconductors with low barriers to entry (S6, S5), so profits in digital were thin when consumers finally adopted it. The iPhone-era shift to phones and sharing undermined both standalone cameras and printing (S5).
- Who disagrees the other way: Sasson says management resisted a product that sold no consumables (C11, S11), and S9 says Kodak first ignored then dismissed digital (C22). So the literature contains both 'ignored it' and 'did not ignore it' views; the brief should not present either as settled (C25).
- Common misconception: that the 1975 prototype was a marketable product Kodak could simply have launched. The documented specs and the three doubts recorded in S5 argue against that (C9, C10). A second misconception, that Kodak had no digital success at all, is contradicted by C15.
- Complication: Kodak's 2010 digital segment share (28%) included a large patent-licensing component (12% of revenue), so the drop to 15% in 2011 is partly a fall in licensing income, not only in camera sales (C16). Patent value was also a disappointment (C19).
- Complication: sources by named insiders and authors have their own angle (S6 is by a former executive; S7 pitches the author's own 'Convergences' framework). Treat them as views.
- Checked and found no source that supports a precise single-cause answer; none found after checking S5, S6, S7, S9 and S11.

## 7. Knowledge gaps

*Unknown, disputed, or not checked, and what would resolve each.*

- Exact wording and context of Sasson's 'that's cute' line (C12): resolve by opening the 2008 NYT article, or asking the creator for a saved copy.
- Kodak's own stated reasons for filing in its 19 January 2012 press release: the page returned HTTP 403 here; resolve by obtaining it from Kodak's investor site or SEC Form 8-K. The FY2011 10-K gives the facts but only part of the MD&A was read (characters 100,000 to 200,000 of the filing, no cash balance found in the extract).
- Kodak's cash position, debt, pension and legacy liabilities at filing: not retrieved. Resolve by reading the FY2011 10-K liquidity section and notes.
- The 1979 internal report predicting a shift by 2010 (C23): not found. Resolve by locating the document or a scholarly citation to it.
- The patent grant (1978) and the camera's specs against primary documents (C8b, C9): patent record not opened.
- The 2012 court record (docket 12-10202), including the patent sale approval and the judge's remarks on price: only seen in search summaries.
- Scott Anthony's HBR argument: the page was never opened, so his position is not used here.
- Peak-era figures (for example peak employment and film share in the 1970s and 1980s) were not verified; Munir's film-share and margin figures are unchecked (C22).
- What caused the collapse (C25) remains disputed; counterfactuals (a Kodak that sold the 1975 camera, or spun off film earlier) are unknowable.
- Audience hypotheses (C27, C28) are untested.

## 8. Existing coverage

*What already exists on this topic, labelled by what you accessed. No view or follower numbers unless sourced (add the S-id on the same line) or marked unverified. Write `not researched` if skipped.*

- Written: Digital Camera World article (S13, opened) describing a YouTube video by the channel History in the Dark that argues the 'Kodak failed because of digital' story is a misconception. I did not watch the video or open it; view count not researched.
- Written: MIT Sloan Management Review (S6), Fortune (S7) and a University of Cambridge news article (S9) were opened and are listed above. Business-school case commentary also exists (S12 is a student blog, tertiary).
- Seen only in a search summary, not opened: PetaPixel coverage naming explainer videos by Company Man (about 12 minutes) and Cheddar (about 7.5 minutes), and a video by FD Finance comparing Kodak with Olympus and Fujifilm. No URLs opened; views and engagement unverified.
- The common framing across what I saw: 'Kodak invented the digital camera but was protecting film'. The corrective framing (Kodak invested, but structure and economics beat it) appears in S5, S6 and S13.
- Instagram, TikTok and Shorts coverage: not researched. View counts for any video: unverified.

## 9. Sources

*Access: opened-full, opened-partial, snippet-only, not-opened. Type: primary, secondary, tertiary. Published: date, or `undated`.*

| ID | Title | Publisher | URL or file | Published | Accessed | Access | Via | Type | Origin |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Eastman Kodak Company Form 10-K for fiscal year 2011 (Item 1, Item 1A, MD&A first part) | U.S. Securities and Exchange Commission (EDGAR), filed by Eastman Kodak | https://www.sec.gov/Archives/edgar/data/31235/000003123512000036/ek2011_10k.htm | 2012-02-29 | 2026-12-05 | opened-partial | extract | primary | kodak-10k-2011 |
| S2 | Eastman Kodak Company Form 10-K for fiscal year 2014 (Chapter 11 history) | U.S. Securities and Exchange Commission (EDGAR), filed by Eastman Kodak | https://www.sec.gov/Archives/edgar/data/0000031235/000003123515000002/ek2014_form10k.htm | 2015-03-16 | 2026-12-05 | opened-partial | extract | primary | kodak-10k-2014 |
| S3 | Eastman Kodak Company Form 10-K for fiscal year 2003 | U.S. Securities and Exchange Commission (EDGAR), filed by Eastman Kodak (SEC) | https://www.sec.gov/Archives/edgar/data/31235/000003123504000049/ek10-k2003.txt | 2004-03-15 | 2026-12-05 | opened-partial | extract | primary | kodak-10k-2003 |
| S4 | Eastman Kodak Company Form 10-K for fiscal year 1999 (complete submission text) | U.S. Securities and Exchange Commission (EDGAR), filed by Eastman Kodak (SEC archive) | https://www.sec.gov/Archives/edgar/data/31235/000003123500000004/0000031235-00-000004.txt | 2000-03-13 | 2026-12-05 | opened-partial | extract | primary | kodak-10k-1999 |
| S5 | The Problem of Sustaining a Successful Enterprise: Kodak's Multiple Takes at Strategic Renewal that Culminated in Failure (Vinokurova and Kapoor) | Business History Review, Cambridge University Press | https://www.cambridge.org/core/product/BE8CCCEC173E0D91B1E7F0BBE2BF2744/core-reader | 2025-08-15 | 2026-12-05 | opened-partial | extract | secondary | vinokurova-kapoor-2025 |
| S6 | The Real Lessons From Kodak's Decline (Willy Shih) | MIT Sloan Management Review | https://sloanreview.mit.edu/article/the-real-lessons-from-kodaks-decline/ | 2016-05-20 | 2026-12-05 | opened-partial | extract | secondary | shih-2016 |
| S7 | The Kodak Lie (Larry Keeley) | Fortune | https://fortune.com/2012/01/18/the-kodak-lie | 2012-01-18 | 2026-12-05 | opened-partial | extract | secondary | keeley-2012 |
| S8 | First digital camera history (Joanna Goodrich) | IEEE Spectrum | https://spectrum.ieee.org/first-digital-camera-history | 2022-04-06 | 2026-12-05 | opened-partial | extract | secondary | ieee-spectrum-2022 |
| S9 | The rise and fall of Kodak's moment (on research by Dr Kamal Munir) | University of Cambridge (research news) | https://www.cam.ac.uk/research/news/the-rise-and-fall-of-kodaks-moment | 2012-03-14 | 2026-12-05 | opened-partial | extract | secondary | munir-cambridge-2012 |
| S10 | Kodak's Digital Imaging Patents Sold for $525 Million (Tekla S. Perry) | IEEE Spectrum (patent sale article) | https://spectrum.ieee.org/kodaks-digital-imaging-patents-sold-for-525-million | 2012-12-20 | 2026-12-05 | opened-partial | extract | secondary | ieee-patent-sale-2012 |
| S11 | Inventor of 1st digital camera: 'It was the size of a toaster.' So what does he think of smartphones? (Neal Augenstein) | WTOP News | https://wtop.com/tech/2023/10/inventor-of-1st-digital-camera-it-was-the-size-of-a-toaster-so-what-does-he-think-of-smartphones | 2023-10-12 | 2026-12-05 | opened-partial | extract | secondary | sasson-account |
| S12 | Did Kodak Ignore the Digital Revolution? (MBA student post, author 'Brian') | Harvard Business School Digital Initiative student platform | https://d3.harvard.edu/platform-rctom/submission/did-kodak-ignore-the-digital-revolution/index.html | 2016-11-15 | 2026-12-05 | opened-partial | extract | tertiary | hbs-student-2016 |
| S13 | The fall of Kodak wasn't because of digital cameras, says History in the Dark (Adam Waring) | Digital Camera World (news piece on a YouTube video) | https://digitalcameraworld.com/news/the-fall-of-kodak-wasnt-because-of-digital-cameras-says-history-in-the-dark | 2024-09-25 | 2026-12-05 | opened-partial | extract | secondary | history-in-the-dark-video |
| S14 | Kodak chapter 11 press release (static file on Kodak investor site) | Eastman Kodak investor relations | https://investor.kodak.com/static-files/05f5a744-ac6d-44ae-ab35-54ffca1c2133 | undated | 2026-12-05 | not-opened | none | primary | kodak-press-release-2012 |
| S15 | Did Eastman Kodak invent the first digital camera? (Snopes fact-check) | Snopes | https://www.snopes.com/fact-check/eastman-kodak-invented-first-digital-camera/ | undated | 2026-12-05 | not-opened | none | secondary | snopes |
| S16 | How Kodak Failed (Chunka Mui, Medium repost) | Medium | https://chunkamui.medium.com/how-kodak-failed-e1f929e12aa7 | undated | 2026-12-05 | not-opened | none | secondary | mui-medium |
## 10. Handoff to the creative stage

- Must-keep claims (C-ids): C1, C3, C4, C5, C6a, C6b, C7, C16, C17, C18b (the verified spine, all from Kodak's own filings), plus C8, C9, C13, C15 (single-source, so attribute them) and C24 (the honest reframing). C25 must be stated as disputed. If the creator is on camera, these need an on-screen source (show the filing page, the article, or a caption naming it): C1, C4, C5, C7, C16, C17 (SEC 10-Ks, so the page can be shown), C9 and C15 (IEEE and the Business History Review paper), C19 (IEEE), and any named person's view (C11, C20, C21, C22, C23).
- Claims to avoid and why: C12 (the 'that's cute' line is untraced; needs source), C23's 1979 report (not found), C22's film-share and gender figures (unchecked), any 'Kodak ignored digital' phrasing as fact (contradicted by C13 to C15), any single-cause statement of why Kodak failed (C25 is disputed), the $2.6 billion patent estimate stated without attribution (single outlet, C19), and any claim of audience reaction (C27, C28 untested).
- Decisions for the creator: which angle (A1 to A4) to take; whether to keep Sasson's reaction (C11) given C12 is untraced; whether to obtain the NYT article or Kodak's press release so C12 and the stated reasons for filing can be used; whether to present the disputed cause (C25) as the payoff or choose one view and attribute it; how to treat Kodak fairly and still say what filings show; whether to show on-screen sources.
- Approaches that fit these findings, and why: Hybrid talking head with B-roll fits best, since the claims rest on documents that can be shown on screen (C1, C4, C5, C16, C17) while the creator explains. Demonstration-led can work if the creator physically shows the details (film roll against a phone, the 100 by 100 pixel scale from C9), but only for claims that are verified. Mystery and reveal fits A1 (the myth versus the record), provided the payoff honestly resolves the hook (ETH-02) and the disputed cause is not oversold (ETH-05).
- Simplest production version that would still work: creator on camera with the FY2011 and FY1999 10-K pages and one IEEE page shown as on-screen sources, covering C4, C5, C8 (attributed), C9, C13, C15, C24 and naming C25 as disputed; no quotes from Sasson beyond C11 unless C12 is resolved.

## 11. Creator approval

- [ ] Reviewed and approved by the creator (change Status to APPROVED). Notes:

## 12. Revision log

- 2026-12-06 correction pass. Claims and sources kept; labels and evidence status corrected.
- **Access:** S6 to S12 downgraded from opened-full to opened-partial. Sources table gained **Via** and **Origin** columns.
- **C8** (build of the 1975 prototype) lowered from verified to single-source: its two secondary sources both draw on Sasson's account, so they are one origin. **C8b** (patent granted 1978) split out; it rests on one secondary source and the patent record was not opened.
- **C18** split: C18 (2007 launch, secondary only, single-source) and C18b (35% shipment growth, from the 10-K, verified).
- **C6** split: C6a and C6b (FTE headcounts, each verified from one filing) and C6, now an interpretation (our comparison across different bases).
- Claims now list each source with a role (direct, secondary, indirect, basis).
- Video type reclassified from explainer-how-it-works (an account default; no keyword matched) to business-case-study plus story-narrative, from the topic alone. The context line had been written by the assistant, so it is not used as evidence of the creator's intent. Section 1 cards and candidate approaches regenerated.
- Handoff must-keep list updated: only claims that are still verified are in the verified spine.
