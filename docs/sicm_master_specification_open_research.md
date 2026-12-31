# Search Insight Cognitive Model (SICM) — Master Specification

- **Status:** Open-Research Living Specification (Prototype v2 Baseline)
- **Scope:** Conceptual four-layer cognitive model, listening-first signal-field architecture, evaluation plan, and honest implementation boundaries
- **Primary Artifact Alignment:** `sicm_prototype-v2` (`src/` + `examples/test_transcripts.py`)

---

## 1. Abstract & Core Thesis
The Search Insight Cognitive Model (SICM) is an open-research framework for studying how individuals develop reasoning, curiosity, reframing, and insight during AI-mediated inquiry. Rather than treating search or conversation as isolated retrieval, SICM models inquiry as a reflexive loop: users frame problems, shift topics, hesitate, challenge answers, and integrate ideas, while an adaptive system tracks those behavioral signals to support deeper comprehension.

**Reflexivity note:** Iterative reconstruction, schema reconciliation, and revision from saved notes are documented as part of the project's research history—not treated as empirical proof of efficacy.

### Gap in Current AI Frameworks
Conventional systems largely treat prompts as static text, overlook longitudinal reasoning trajectories, omit vocal/prosodic nuance, and return uniform answers. SICM targets a **listening-first, signal-field** orientation: independent detectors observe cues opportunistically as user flow unfolds rather than forcing users through a rigid step-by-step script.

---

## 2. Four-Layer Conceptual Architecture
1. **Input Layer (Search & Interaction Capture):** Queries, phrasing, follow-up refinements, corrections, topic shifts, AI-mediated pushback, and (in the target voice-first design) acoustic/prosodic cues.
2. **Interpretation Layer (Cognitive Signal Extraction):** Maps raw behavior into structured indicators of reasoning style, curiosity breadth/depth, insight formation, and cognitive framing.
3. **Modeling Layer (Structure & Trajectory Mapping):** Organizes signals into domains, session timelines, streak/transition checks, and derived style summaries.
4. **Output Layer (Insight Synthesis & Presentation):** Produces trajectory summaries, growth markers, domain suggestions, and adaptive prompts that reinforce comprehension without taking over user agency.

---

## 3. Core Constructs & Boundaries
| Construct | Operational Role | Observable Indicators (Target) | Explicit Non-Examples / Boundaries |
| :--- | :--- | :--- | :--- |
| **Reasoning Pattern** | Structural method for linking claims or testing ideas | Logical operators, cause-effect phrasing, comparisons, procedural steps | Unlinked tangents or purely emotional statements |
| **Curiosity Profile** | Breadth (exploration) vs. depth (exploitation) in inquiry | Topic drift, branching factor, follow-up depth, persistence | Routine single-turn lookups treated as deep inquiry |
| **Insight Event** | Shift in mental model (reframing, integration, abstraction, hypothesis) | Self-corrections, synthesis markers, vocal/pacing shifts | Routine clarification requests (`"can you repeat that?"`) |
| **Cognitive Style** | Session-level tendency (e.g., linear, nonlinear, balanced, neutral) | Multi-turn ratio of branching vs. structured analysis | Single-turn keyword guesses |
| **Cognitive State Trajectory** | Ordered evolution across turns and sessions | Transitions, streaks, stagnation windows, summaries | Static single-prompt snapshots |

---

## 4. Canonical v2 Signal Schema
Per-turn detectors in `sicm_prototype-v2` emit normalized records so rule stubs and future ML/audio detectors share one contract:

```json
{
  "reasoning": { "active": true, "label": "causal", "confidence": null },
  "curiosity": { "active": false, "label": null, "confidence": null },
  "insight": { "active": true, "label": "reframing", "confidence": null },
  "affect": { "active": false, "label": null, "confidence": null },
  "prosody": { "active": false, "label": null, "confidence": null }
}
```

Session-level style (such as `"linear"`, `"nonlinear"`, `"balanced"`, or `"neutral"`) is derived in `CognitiveTimeline.infer_style()` rather than faked inside per-turn detectors.

---

## 5. Honest Implementation Audit (`sicm_prototype-v2`)
| Subsystem / Module | Current State | Claim Boundary |
| :--- | :--- | :--- |
| `src/detectors.py` & `src/signal_field.py` | Keyword/rule listeners + schema helpers | Baseline heuristic telemetry; negation and context are limited |
| `src/memory.py` & `src/timeline.py` | In-memory history, streaks, `infer_style()`, `summarize_timeline()` | Prototype trajectory log; no persistence or statistical modeling |
| `src/expansion.py` | 4-turn streak and 10-turn block checks + domain nudges | Early intervention rules; unvalidated on human cohorts |
| `src/domain_map.py` | Static signal-to-discipline lookup | Exploratory framing aid, not authoritative retrieval |
| `src/meta_reasoning.py` | 6-turn pattern checks + strategy prompts | Heuristic detector; lacks explicit user-error/correction reset |
| `src/response_engine.py` & `src/agent.py` | Priority routing + CLI loop | Test bench for flow and threshold debugging |
| Voice I/O (`workthrough data.txt` draft) | Reference `SpeechRecognition` + `pyttsx3` script | Not yet wired into v2 `SICMAgent`; acoustic prosody is unbuilt |

---

## 6. Testable Hypotheses & Evaluation Plan
- **H1 (Insight & Framing Sensitivity):** Signal-aware tracking distinguishes reframing/transition turns from routine repairs and keyword collisions better than stateless keyword rules.
- **H2 (Flow Preservation):** Listening-first routing with explicit correction/neutral fallbacks reduces interrupted-flow responses compared to rigid priority overrides.
- **H3 (Prosodic Value):** Acoustic features (pauses, pacing, pitch contours, repairs) improve state-transition agreement on annotated voice transcripts over text-only proxies.

**Immediate harness:** Run `examples/test_transcripts.py` to log `HIT`, `FALSE POSITIVE`, `MISSED`, and `INTERRUPTED FLOW` tags before adding heavier models.

---

## 7. Open-Research Roadmap & Development Log
- **Near-term:** Add negation/repair handling to `detectors.py`, persist JSONL session logs, and pair this doc with a `LICENSE` (e.g., permissive code license + `CC BY 4.0` for prose).
- **Mid-term:** Isolate the `SpeechRecognition` / `pyttsx3` adapter cleanly and test optional confidence weighting/blending on labeled transcripts.
- **Long-term:** Conduct small-cohort voice-inquiry studies and publish reproducible traces.

### Development Log
- **2026-12-28:** Consolidated white paper framing, master spec constructs/hypotheses, voice reference notes, and v2 prototype status into `docs/SICM_MASTER.md`.