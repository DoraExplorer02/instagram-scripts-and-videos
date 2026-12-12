# 3Blue1Brown: But what is a neural network? | Deep learning chapter 1

- **Link**: https://www.youtube.com/watch?v=aircAruvnKk
- **Channel**: 3Blue1Brown
- **Upload date**: 2017-10-05
- **Duration**: 18:40 (1,120 s), 12 creator chapters
- **Views / likes (fetched 2026-12-05, metadata.json)**: 25,600,894 views, 573,320 likes, 9,700 comments
- **Access level**: I worked from four kinds of material. **I did not watch the video play or listen to it.**
  1. **Transcript.** The full spoken transcript, built from **creator-provided** captions: 150 timestamped segments, 3,357 words, no speaker labels.
  2. **Storyboard.** 13 YouTube storyboard sprites (`grid000`–`grid012`). Each is a 3x3 grid of 320x180 thumbnails taken every 9.91 s; the last is every 5.51 s and holds only 4 used tiles. That is about 112 stills. Tile times are computed as grid start + (tile index x interval), accurate to about ±5 s. Tiles are numbered 1–9, left to right, then top to bottom.
  3. **Sampled frames** from the downloaded video, in `media/`:
     - `hook/`: frames every 0.5 s for 0–6 s and every 2 s for 6–30 s, plus a sheet of the 0–6 s frames.
     - `sheets/`: 7 contact sheets with one frame every 10 s across the whole video.
     - Caveat on `sheets/` timing: the printed timestamps drift early in the video. The sheet labelled 0:00 shows what the 0.5 s hook frames place at about 4.5 s, and the sheet labelled 0:10 matches the hook frame at 18 s. From about 2:00 onward the sheets agree with the storyboard to within about ±10 s. For 0–30 s I rely on the hook frames.
  4. **Measured data**: `cuts.json` (ffmpeg scene-change detection) and `audio.json` (automated pitch, loudness, pause and speech-rate measurements).

  I still cannot observe motion between samples, easing, exact transition styles, or what the voice and music actually sound like. The audio numbers are measurements, not listening.

---

## A. Hook

**The first ~3 seconds.** This corrects the earlier version of this note. The 0.5 s hook frames show the video opens with a **channel ident, not the hook**:
- A thin circle draws itself on (hook/t000.0s).
- It fills into a blue-and-brown iris shape (t001.0s–t001.5s), with the channel wordmark writing in beneath it.
- The ident holds still from t002.0s to t003.5s.

At t004.0s the screen changes to the pi character alone on black. A low-resolution digit then fades up beside it, from t004.5s (barely visible) to t005.5s–t006.0s (fully bright). The first caption starts at 0:04. So the actual hook starts at about 4 s, after the branded intro.

`audio.json` detects sound from 0.12 s and a pitched signal from 0.14 s. With no captioned speech before 0:04, this pitched signal is most likely the ident's music or jingle, but that is an inference from the measurement, not observed.

**The first 30 seconds.** The narrator opens by naming a single object: a handwritten digit (0:04). He then points out its flaws: it is messy and only 28x28 pixels (0:06). Next he tells the viewer that their brain reads it instantly anyway, and asks them to stop and notice how remarkable that is (0:14). He shows several more versions of the same digit that differ pixel by pixel but are still obviously the same number (0:19). He then moves the point down to the eye's light-sensitive cells: different cells fire for each version, yet the brain treats them as one idea (0:28–0:47).

What's shown:
- At hook/t008.0s, a fine grid overlay sweeps across the digit, revealing its pixels. By t010.0s the overlay is gone, and two 28px dimension brackets frame the digit.
- A pi-shaped cartoon character stands beside a pixelated 3 with a 28px dimension bracket (grid000, tile 2, ~0:10).
- At hook/t012.0s the digit has moved into a thought bubble above the character.
- The character "thinks" the image turning into the number, with a small brain icon and a puzzled exclamation (grid000, tile 3, ~0:20).
- At hook/t018.0s the bubble shows the image turning into the numeral, with a brain icon and a puzzled exclamation beside it.
- At t024.0s a small yellow copy of the digit sits apart from a column of three differently written 3s. At t030.0s that yellow copy is mid-move, overlapping the middle 3. One digit is visibly compared against the others, which matches the narration about different pixel values.
- Three different 3s are stacked, one highlighted in yellow (grid000, tile 4, ~0:30).
- Thought bubbles show two 3s as equal (tile 5, ~0:40) and a 3 and a 5 as not equal (tile 6, ~0:50).

**The curiosity created.** It is a contrast gap. Something you do effortlessly is turned into something mysterious. At 0:49–1:04 the gap turns around: writing a program to do the same thing goes from laughably easy to daunting. A pixel grid filled with numbers, with a digit list ending in a question mark, makes that difficulty visible (grid000, tile 7, ~0:59).

**Why someone keeps watching.** The hook starts from the viewer's own ability, which needs no background knowledge, and leaves a question that only the rest of the video answers: how could a machine do what your brain does? The topic word "neural network" doesn't appear until about 1:07–1:15, after the viewer already cares. See [04_contrast_before_after_gap_reveal.md](../../knowledge_base/storytelling_frameworks/04_contrast_before_after_gap_reveal.md) and [16_emotional_relatability_self_recognition.md](../../knowledge_base/storytelling_frameworks/16_emotional_relatability_self_recognition.md).

---

## B. Story

**Central question:** what is a neural network, structurally? Behind that sits the hook's question: how could layered numbers recognise a digit? The narrator scopes the video to structure only and openly defers learning to the next video (1:35).

| Time | Beat | What's revealed | How interest is held |
|---|---|---|---|
| 0:04–1:04 | Hook: the digit puzzle | Brains find this easy; programs find it hard | Contrast; addresses "you"; one concrete object |
| 1:07–2:42 | Promise and scope | Goal: build a network that recognises handwritten digits, using the simplest no-frills variant | States the payoff in advance; names what will *not* be covered; jokey cartoon asides (grid001, tile 8, ~2:38) |
| 2:42–3:35 | Neuron redefined | A neuron is just a container for a number between 0 and 1 | Shrinks a scary word into something trivially small (grid002, tile 1, ~2:58) |
| 3:35–5:31 | Layers | 784 input neurons, 10 outputs, hidden layers left as a mystery | Hidden layers shown literally as a yellow box with a big question mark (grid002, tile 8, ~4:08); several digits fed through (grid003, tiles 3–7) |
| 5:31–8:38 | Why layers? (the hoped-for story) | Digits break into loops and lines; loops break into edges; the same applies to speech | A cartoon objection raises the next problem (grid004, tile 6, ~6:46). A loop is explicitly left open for later (grid005, tile 3, ~7:46) |
| 8:38–11:34 | One neuron in detail | Weights, weighted sum, sigmoid squash, bias | Viewer is cast as the designer (8:21); a small, visual edge-detector goal |
| 11:34–12:30 | Count | Roughly 13,000 adjustable parameters | Number reveal built up from a formula to the total (grid008, tiles 2–4) |
| 12:30–13:26 | What learning means | Learning = finding good settings for those numbers | Turns the count into the bridge to the next video |
| 13:26–15:17 | Compact notation | Weights as a matrix, activations as a vector | Optional detour; cross-reference to another series (grid009, tile 6, ~14:11) |
| 15:17–16:27 | Recap and reframe | A neuron is really a function; the whole network is one big function | Earlier definition visibly struck out and replaced (grid010, tiles 3–6) |
| 16:27–17:03 | Outro | Subscribe joke about recommendation algorithms; Patreon thanks | Self-aware humour (grid011, tiles 2–3) |
| 17:03–18:40 | Guest coda | Sigmoid vs ReLU discussion | New voice; live-action still (grid011, tile 5, ~17:01) |

**Open loops.**
- **Hook loop** (0:49, can a program recognise digits?). Partly closed at 5:03–5:22: the trained network lights the correct output (grid002, tile 7, ~3:58, output 0.97 beside the 9).
- **Hidden-layer loop** (4:03, the question-mark box). Answered with a *hypothesis* at 5:48–7:40, then honestly left unconfirmed until a later video (7:40).
- **Learning loop** (1:35, 12:31, 16:13). Deliberately left open as the cliffhanger for chapter 2.
- **"Neuron = holder of a number"** (2:52). Called back at 15:17 and upgraded to "neuron = function". This planted definition followed by a revision is the cleanest setup-and-payoff in the video.

**Where the payoff lands.** At 15:39–16:07. The whole network is reframed as one (very complicated) function, and the narrator adds that the complexity is reassuring, because a simpler machine couldn't plausibly do the task. A cartoon character voices that same thought (grid010, tile 8, ~16:01).

---

## C. Explanation

- **Concrete before abstract, every time.** It goes from a single digit (0:04), to the pixel grid (3:03), to neurons. It goes from loops and lines (5:54), to edges (6:57), to the formula (9:18), to the matrix (13:40). The general notation only arrives at 13:26, after every symbol has had a picture.
- **Shrinking the jargon.** "Neuron" is stripped down to a number container (2:52). "Activation" is introduced *after* the viewer has seen a glowing value (grid002, tile 4, ~3:28). "Hidden layers" is introduced as a placeholder for ignorance. "Sigmoid" is introduced only after the problem it solves, keeping sums between 0 and 1, has been shown on a number line (grid007, tile 1, ~10:24 → tile 2, ~10:34). The bias gets a plain-language job before its name (11:02–11:20).
- **Decomposition as the main analogy.** Digits split into parts, parts into edges. The same idea then transfers to speech: audio, sounds, syllables, words (8:08; grid005, tile 6, ~8:15). The biological analogy is used but hedged as only loose (4:49).
- **A control-panel metaphor** (adjustable controls) stands in for parameters (8:55, 12:23), so a count of 13,000 feels like a physical control panel.
- **Honest scaffolding.** The narrator admits that some choices (two layers, 16 neurons) are arbitrary (4:14–4:28), that the layered story is a *hope* (7:40), and that the notation is a detour. This keeps trust high while simplifying.
- **The viewer as designer.** The invitation to imagine designing the layer-to-layer rule yourself (8:21) and the hand-tuning thought experiment (12:42) turn passive watching into problem-solving. See [17_viewer_as_protagonist_structure.md](../../knowledge_base/storytelling_frameworks/17_viewer_as_protagonist_structure.md).

Factual claims (parameter count, sigmoid vs ReLU history) are the video's claims and were not verified here.

---

## D. Visual communication

**What appears (from tiles):**
- **Recurring diagram.** The same network schematic appears in almost every grid: a 784-input column, two hidden columns and 10 labelled outputs (e.g. grid001, tile 3; grid003, tiles 2–7). Repeating one diagram gives the viewer a stable mental map.
- **Lit neurons as data flow.** White-filled nodes and yellow-highlighted connections show which path a given digit activates (grid003, tile 3, ~4:47 for a 7; tile 4, ~4:57 for a 2).
- **Colour-coded decomposition.** Digits are written as "equations" of coloured parts (grid004, tiles 1–2, ~5:56–6:06), and a loop is made of five coloured edge pieces (grid004, tile 8, ~7:06).
- **Weights as an image.** Green/red weight grids are overlaid on a digit, so the abstract weighted sum becomes "where the neuron looks" (grid006, tiles 5–8, ~9:34–10:04).
- **Graphs.** Number lines and the sigmoid curve (grid007, tiles 1–2), and the ReLU graph with a red label for the inactive region (grid012, tile 2, ~17:56).
- **On-screen text** is short labels and questions anchored to the diagram: a question about what parameters should exist (grid006, tile 1), the 13,002 total (grid008, tile 4), and a struck-out definition (grid010, tile 4).
- **Cartoon characters** act as surrogate viewers. They ask the obvious question or object in speech or thought bubbles (grid001, tile 1; grid004, tile 6; grid008, tile 9; grid010, tile 8).
- **Rare real imagery**: a lion photo beside its edge-detected version (grid005, tile 4, ~7:56); a live-action still of a person writing at a board during the guest section (grid011, tile 5, ~17:01); a code snippet (grid010, tile 2).
- **No presenter on camera** appears in any tile except the guest segment.

**How visuals carry the narration.** Almost every tile shows the exact noun being spoken at that moment, e.g. "784" and the grid at 3:03–3:36 (grid002, tiles 2–5). The background is consistently black, with one highlight colour pointing attention (yellow boxes in grid002, tile 8 and grid004, tile 3).

**The visuals that make the abstraction understandable.** The question-mark box for hidden layers, the coloured digit "equations", the green/red weight overlay on a digit, and the struck-out definition being replaced.

**What the sampled frames add:**

- **Cut count vs. visual change.** `cuts.json` finds **1 scene cut in 18:40**, at 475.0 s (7:55). That is when the canvas switches from black diagrams to the full-colour lion photograph (sheet04, 7:50–8:00; grid005, tile 4). This does **not** mean the video is static. ffmpeg's scene-change threshold doesn't register gradual changes on the same black canvas, so cut counts badly under-count animated transitions here. Judged from the frames, the screen changes in nearly every 10 s sample:
  - On sheet03 (5:20–7:50), consecutive frames go from a lit network, to cartoon characters, to digit "equations", to highlighted wiring, to edge pieces.
  - In the hook frames, the screen changes noticeably every 2–6 s (t004 → t006 → t008 → t010 → t012 → t018 → t024 → t030).
- **Transitions are builds, not cuts.** Frames catch elements part-way through appearing or moving:
  - the digit fading up (hook t004.5s–t005.5s);
  - a grid sweeping across the digit (t008.0s);
  - a yellow digit sliding onto another (t030.0s);
  - a pixel grid unspooling into the input column (sheet02, 4:40–4:50);
  - a dotted trail carrying a weight pattern onto a digit (sheet04, 9:50);
  - an old definition sliding off with a red strike-through while the new label stays (sheet06, 15:30).

  The pattern is that each new idea is built on top of the previous image rather than replacing it.
- **Persistent anchors.** The network diagram stays in the same screen position across many samples, while only the highlights change (sheet02, 3:50–5:10; sheet03, 6:10–6:30; sheet05, 12:00–12:30). Cartoon characters return in a fixed bottom-of-frame lineup (sheet01, 1:10–1:30; sheet04, 8:00–8:10; sheet06, 13:20).
- **Hook visuals.** The first 4 s are a branded ident (an iris logo drawing on, then the wordmark). The subject appears only at about 4 s, and the digit is fully visible by about 5.5 s (hook sheet).
- **Guest segment.** A live-action inset of a person writing equations on a board sits beside a cartoon character, shown in a window on the black canvas rather than full-frame (sheet07, 17:00–17:10). This may be why the scene detector didn't flag it.
- **On-screen correction.** The sigmoid formula is crossed out in red with an "old" label arrow (sheet07, 17:30), using the same strike-through device as the neuron redefinition at 15:30.

**Still not observable:** motion between the 0.5 s, 2 s and 10 s samples; easing and exact timing of builds; any camera-like zooms that fall between samples; how sound effects line up with the animation.

---

## E. Delivery

- **Person.** Heavy second person: "you" appears 61 times. "I" appears 38 times, used for honest asides about choices and hopes. "We/our/us" appears 26 times, used to frame shared building. It reads as one friendly expert thinking aloud *with* the viewer.
- **Sentences.** These are long, spoken-explanatory sentences: 131 sentences, mean 25.6 words, median 23, longest 61. Only 14 are 8 words or fewer. The short ones are used as punctuation: defining an object, deflating a term (2:52–3:00), or reacting to a big number (11:58). There are 14 questions, mostly rhetorical setups for the next beat (5:44–5:45, 8:51, 16:13–16:15). A common pattern is stating a hope, then an objection, then a refinement (e.g. 6:41, where he admits the proposed answer only moves the problem one layer down).
- **Pacing (computed from caption timestamps; approximate).** The overall pace is about 180 wpm.
  - The slowest stretches are the hook (≈165 wpm), the neuron definition (≈168), the number reveal (≈164) and the guest coda (≈161).
  - The fastest are the scope/preview section (≈210 wpm) and the asides on learning and outro (≈195).
  - The pace drops at 3:00–4:00 (152 words in that minute). There is a ~10 s gap between captions at 3:36 and 3:46, The measured audio places a 3.0 s pause at 3:42, which supports a visual-only beat while the first layer is assembled (sheet02, 3:40).
  - So the pace slows for new concepts and speeds up for logistics.
- **Tone and measured voice data:** see section G.
- **Ending.** The ending is layered: the conceptual payoff (network = function, 15:39), then a forward hook to the learning video (16:13–16:20), then a humorous subscribe aside, thanks, and a guest discussion. The real payoff lands about 2.5 minutes before the video ends.

---

## F. Lessons for 30–60 s Reels

1. **Begin with the viewer's own effortless ability, then flip it into a machine problem.** Evidence: 0:04–1:04. *Reel principle:* the first frame is one ordinary object the viewer instantly understands. The next line reveals how hard that same thing is for a machine or for physics. Name the technical topic only after the gap is felt.
2. **Shrink the jargon word before using it.** Evidence: 2:52 (neuron), 10:24–10:38 (sigmoid after its job). *Reel principle:* give each technical term a one-clause, everyday job first, show it as one visual, and only then name it. Budget one or two named terms per Reel.
3. **Visualise ignorance.** Evidence: the question-mark box at 4:08 (grid002, tile 8). *Reel principle:* literally draw the unknown part as a box or blank on screen. Filling it in later becomes the retention driver. See [01_curiosity_gap_open_loop.md](../../knowledge_base/storytelling_frameworks/01_curiosity_gap_open_loop.md).
4. **Plant a simple definition, then revise it on screen.** Evidence: 2:52 → 15:17–15:39 (grid010, tiles 4–6). *Reel principle:* open with the easy mental model and close by visibly crossing it out and replacing it with the deeper one. That gives a short video a built-in payoff and a "now I really get it" ending.
5. **Show decomposition as visual equations.** Evidence: 5:54–7:15 (grid004, tiles 1–2 and 8). *Reel principle:* break the complex thing into 2–3 coloured parts written as "X = A + B". It is legible on a vertical screen without narration and works with the sound off.
6. **Use a surrogate-viewer objection to change beats.** Evidence: grid004, tile 6 (~6:46); grid010, tile 8 (~16:01). *Reel principle:* a single on-screen objection or question bubble can replace a spoken transition and buy the next beat in about one second.
7. **Build a big number up from its parts.** Evidence: 11:59–12:23 (grid008, tiles 2–4). *Reel principle:* show the small multiplication first, then let the total land as its own beat. This links to [05_data_shock_stat_reveal.md](../../knowledge_base/storytelling_frameworks/05_data_shock_stat_reveal.md). Any number used needs its own source.
8. **Say when it's a simplification.** Evidence: 4:14–4:28, 7:40. *Reel principle:* a half-second "roughly speaking" or "in theory" keeps a science channel credible without slowing the Reel.

**What doesn't translate to short form:**
- The 95-second scope and preview section (1:07–2:42).
- The matrix-notation detour.
- Cross-promotion, the subscribe/Patreon segment, and the guest coda.
- The 25-word average sentence. At about 180 wpm, a 45 s Reel holds roughly 130 words, so sentences need to be much shorter.
- Leaving the core question deferred to "next video". A Reel must pay off inside itself; a follow-up hook can only be an extra.
- A 10-second visual-only stretch. The measured pauses peak at 3–3.6 s.
- A ~4 s branded logo ident before the hook (hook/t000.0s–t003.5s). That works on YouTube for a returning audience. In a Reel, the first frame must carry the hook.

Related: [17_viewer_as_protagonist_structure.md](../../knowledge_base/storytelling_frameworks/17_viewer_as_protagonist_structure.md), [04_contrast_before_after_gap_reveal.md](../../knowledge_base/storytelling_frameworks/04_contrast_before_after_gap_reveal.md), [10_tactical_howto_tutorial.md](../../knowledge_base/storytelling_frameworks/10_tactical_howto_tutorial.md) (step-by-step build).

---

## G. Tone and delivery

These are **automated measurements from `audio.json`, not listening.** The file warns that background music can contaminate the pitch and loudness numbers, so treat them as indicative, not exact.

**Measured vocal numbers:**

| Measure | Value | Read |
|---|---|---|
| Median pitch (F0), whole video | 134.5 Hz | A low-to-mid speaking voice |
| Pitch spread | SD 6.16 semitones; p5–p95 range −5.7 to +15.7 st | Wide variation for speech. The upper tail is probably inflated by music or by the guest voice (see below) |
| Loudness range (p10–p90, active audio) | 20.2 dB | Large dynamic range |
| Pauses ≥0.25 s | 299 (16.0 per minute) | Frequent short breaks |
| Pauses ≥0.7 s | 78 | About 4 per minute, i.e. deliberate breaths or beats |
| Level during pauses | −25.5 dB relative to speech | The file's music-bed hint: pauses stay well above silence, so something (music or ambience) plays under the voice throughout |
| Words per minute per 30 s window | median 184; range 118–250; SD ≈ 30 | See below |

**Segment readings:**
- **First 10 s:** median F0 173.9 Hz and spread 8.0 st, both higher than the whole-video figures, with only one pause ≥0.25 s. Speech only starts at 0:04, after the logo ident, so the raised pitch is most plausibly the ident's music. Inferred, not confirmed.
- **Narration from 1:00 to 17:00:** the 60 s segments are very stable, with median F0 between 124 and 141 Hz and loudness medians between −23.7 and −25.8 dB. That points to an even, unforced delivery with no shouting peaks or whispering dips.
- **The last 40 s (18:00–18:40):** median F0 jumps to 197.5 Hz. This lines up with the guest dialogue and the end screen, where a second speaker and outro music are both present.

**Where the longest pauses fall.** They line up with visual beats seen in the frames:
- 3.6 s at 1:46, inside the series-preview diagrams;
- 3.0 s at 3:42, while the 784-neuron input column assembles (sheet02, 3:40);
- 2.9 s at 10:47, on the sigmoid graph (sheet05, 10:40);
- 3.2 s at 14:11, over the linear-algebra series clip (sheet06, 14:10–14:20);
- 2.1 s at 13:31, just before the notation section.

So the narration goes quiet to let a key image land.

**Words per minute per 30 s window:**
- **Slowest windows:**
  - 3:30–4:00 (118 wpm): first layer built;
  - 12:00–12:30 (128 wpm): parameter total revealed;
  - 14:30–15:00 (136 wpm): matrix assembled.
- **Fastest windows:**
  - 12:30–13:00 (250 wpm): the aside about hand-tuning the weights;
  - 16:00–16:30 (238 wpm): the payoff followed by the subscribe joke;
  - 13:30–14:00 (228 wpm): the run-through of standard notation.

The measured pattern is clear: speech slows where a new visual object is being constructed and speeds up for asides, framing and logistics.

**Register and emotional tone (from the transcript):**
- Conversational, curious and candid. He invites the viewer to marvel at their own brain (0:14), confesses arbitrary choices (4:14–4:28), and frames a hypothesis as a hope rather than a fact (7:40).
- Mild, dry humour: an aside teasing anyone who hasn't heard of machine learning (1:07), a playful made-up name for the squashing function (11:11), and the self-aware joke about subscribing for the recommendation algorithm (16:38).
- Reassuring at the climax: the complexity is presented as a comfort rather than a threat (16:03).
- No hype words and no urgency. The emotional arc runs from wonder, to puzzlement, to the satisfaction of understanding.

**What a Reel creator can learn:**
1. **Pause on the visual, not on the words.** A short silent beat (about 0.5–1 s in a Reel; the measured pauses here reach 3 s) as a key image completes lets it register.
2. **Vary speed by content type.** Slow down to roughly 120–140 wpm when building the core visual, and go up to 200+ wpm for connective lines. In a Reel the average can sit near the measured median (~184) without feeling rushed, as long as the key reveal is slower.
3. **Keep vocal energy even and let the visuals provide the spikes.** The measured loudness and pitch stay flat across 16 minutes of narration, which suggests calm authority. Variety comes from the animation instead.
4. **Use a quiet music bed under the voice, not over it.** The pause level sits about 25 dB below speech.
5. **Be candid and use light humour**, not hype. Admitting a simplification and making a dry joke build trust in a few words.

---

## Gaps

- **Frame-accurate animation timing.** The frames are 0.5–10 s samples. Denser extraction (e.g. 4 fps) around 4–30 s and 5:56–7:20 would show the timing and easing of builds. Scene-cut detection is not a usable proxy for this kind of animation.
- **Source separation of voice and music.** Pitch and loudness are possibly contaminated by the music bed. Separating the voice track would give cleaner numbers. A human listening pass would be needed for timbre, emphasis and warmth, which the measurements can't capture.
- **Speaker labels** for the guest dialogue (17:03–18:40).
- **Retention graph or YouTube analytics** to check which beats actually held viewers. Not available to us.
