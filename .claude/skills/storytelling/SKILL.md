---
name: storytelling
description: Write a full Reel script as a visual explainer or narrative, choosing the structure that fits the idea (step-by-step explanation, 3-act story, what-if scenario, viewer-as-protagonist) with a beat-by-beat visual, action and source track. Use when the user wants a complete script on a topic or angle they have chosen.
---

# Storytelling

Delegate the writing to the `scriptwriter` agent, passing the topic, channel, chosen angle, and the research brief path if one exists. If there's no research brief, say so and offer the `content-research` skill first. The user's workflow is research first.

Structures to consider (files in `knowledge_base/storytelling_frameworks/`):
- **One idea, built step by step:** the default for explainers. Hook, why it matters, build the idea through an example or analogy, the surprising turn, payoff. (Files 10, 17.)
- **3-act narrative / story circle:** company stories, inventions, discoveries. (File 09.)
- **What-if / application:** speculative scenarios and hypotheticals. (File 11.)
- **Viewer as protagonist:** when the viewer's own problem drives the topic. (File 17.)
- **Contrast or data reveal:** when the idea is a gap or a number. (Files 04, 05.)

The visual track is part of the explanation (creator brief): diagram, animation, map, chart, footage, demonstration or text, chosen for what it makes clear.

When the script is saved, offer the `script-evaluation` skill.
