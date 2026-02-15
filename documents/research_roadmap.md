# LQPA Policy Lab Roadmap

This document outlines the planned evolution of the Land Quota Per American (LQPA)
policy lab. The roadmap is intentionally staged to prioritize understanding,
stability, and intellectual honesty over speed.

Each phase is independently valuable; progress is not required to be linear.

---

## Phase 0 — Stabilization and Familiarization

**Goal:** Build intuition and confidence with the existing simulation and documentation.

### Focus

- Run the simulation repeatedly
- Adjust parameters (“knobs”) and observe outcomes
- Read, review, and lightly revise notebook documentation
- Allow questions and uncertainties to surface organically

### Suggested Activities

- Experiment with:
  - Tax curve steepness
  - Upper tax rate
  - Average land value assumptions
- Observe:
  - Where tax liability becomes meaningfully punitive
  - Where rebates become significant
- Record notes in:
  - `notebook/05_experiments.md`
  - `notebook/06_failure_modes.md`

### Exit Criteria

- The behavior of the tax curve can be explained intuitively
- Parameter changes feel predictable rather than mysterious

---

## Phase 1 — Pandas as a Policy Analysis Tool

**Goal:** Use Pandas to explore and reason about policy outcomes, not to perform
formal data science.

### Rationale

Pandas enables:

- Filtering and slicing scenarios
- Comparing multiple parameter sets
- Asking “what changes if…?” questions
- Preserving experiment outputs for inspection

### Scope

- Convert simulation output into DataFrame objects
- Use basic operations (describe, filtering, sorting)
- Export CSVs locally for inspection (not committed)

### Constraints

- No real‑world data ingestion yet
- No visualization requirements
- Outputs remain exploratory

### Exit Criteria

- Simulation output is treated as a manipulable dataset
- Comparative reasoning across scenarios feels natural

---

## Phase 2 — Exploratory Analysis Layer

**Goal:** Separate exploratory analysis from core simulation code.

### Rationale

An exploratory layer allows narrative reasoning, experimentation, and iteration
without destabilizing the core model.

### Structure

`notebooks/lqpa_exploration.ipynb`

### Notebook Responsibilities

- Import the simulation engine
- Run multiple parameter scenarios
- Compare outcomes across curves
- Record interpretive notes alongside results

### Discipline

- Exploratory work is disposable and iterative
- Core Python modules remain stable and minimal

### Exit Criteria

- Policy tradeoffs can be compared and explained clearly
- Parameter effects are visually and numerically intuitive

---

## Phase 3 — Incremental Real‑World Data Ingestion

**Goal:** Ground the model using real benchmarks without allowing data complexity
to dominate the project.

### Approach

- Begin with small, symbolic datasets
- Treat real data as a comparison tool, not a replacement
- Ask where reality reinforces or resists the synthetic model

### Candidate Data Sources

- Census population aggregates
- National land area statistics
- High‑level land or housing value indices

### Implementation

- Store benchmark data under a dedicated data directory
- Load and analyze data primarily in the exploratory layer
- Avoid premature normalization or overfitting

### Exit Criteria

- Differences between model and reality are understood and documented
- Model limitations are clearer, not obscured

---

## Phase 4 — Documentation Deepening

**Goal:** Improve clarity, precision, and internal consistency without expanding
scope unnecessarily.

### Focus Areas

- Tighten definitions and language
- Add cross‑references between principles and model behavior
- Clarify rationale for design choices

### High‑Value Targets

- Model design documentation
- Failure modes and risk analysis
- Neutral rebuttals and clarifications

### Exit Criteria

- Documentation reads clearly to a skeptical but good‑faith reader
- Ambiguities are intentional and explicitly noted

---

## Phase 5 — External Review Readiness (Future Phase)

**Goal:** Prepare the project for serious external critique and engagement.

### Possible Activities

- Curate a small set of representative results
- Clean and standardize charts
- Write a short results appendix
- Invite feedback from:
  - Legal scholars
  - Economists
  - Policy analysts

### Note

This phase is intentionally deferred. Premature externalization risks weakening
the intellectual foundation.

---

## Guiding Principle

Progress is measured not by completeness or persuasiveness, but by increasing
clarity of understanding.

The objective is not to defend a conclusion, but to explore a framework honestly,
transparently, and rigorously.
