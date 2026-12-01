# V-Kernel Wave Computing Research

**Research status:** exploratory architecture proposal  
**Version:** 0.1.0  
**Purpose:** investigate whether wave-based physical or simulated computing can benefit from geometric state organization, nodal gates, and history-dependent transition memory.

This repository is a research boot layer for the V-Kernel / Flower architecture. It does **not** claim a new physical law, a working wave processor, or a demonstrated Fibonacci advantage.

## Core research question

> Can wave-based computing benefit from geometric state organization and history-dependent transition gates?

The proposed computational chain is:

```text
INPUT
  -> WAVE FIELD
  -> NODAL MAP
  -> GEOMETRIC STATE PARTITION
  -> FLOWER GATE
  -> SHADOW MEMORY
  -> BINDU VERDICT
  -> OUTPUT
```

## Working interpretation

- **Wave Field:** a physical or simulated medium whose dynamics transform an input signal.
- **Nodal Map:** locations or boundaries associated with low response / zero crossings / constrained motion.
- **Geometry:** a candidate organization of regions, routes, and interfaces.
- **Flower Gate:** rules that evaluate whether a transition is permitted, stable, or unsafe.
- **Shadow Memory:** an explicit history record of previous states. It is not assumed to exist automatically in a memoryless physical plate.
- **Bindu:** the commit / hold / repair / block decision point.
- **Fibonacci / Sri geometry:** candidate geometric organizations to test against neutral baselines, not privileged truths.

## What is established vs proposed

### Established background
Wave-based and physical reservoir computing, photonic computing, spin-wave / magnonic computing, and acoustic / phononic structures are active research areas. Resonant modes and nodal patterns depend on geometry, boundary conditions, material properties, and excitation.

### Proposed here
The integration of:
1. geometric partitioning,
2. transition gating,
3. explicit history-dependent memory,
4. a common state representation across simulation and physical experiments.

This integration is a hypothesis to test.

## Repository map

- `docs/RESEARCH_PROPOSAL.md` — external-facing research proposal.
- `docs/ARCHITECTURE_SPEC.md` — internal architecture and terminology.
- `docs/EXPERIMENT_PROTOCOL.md` — staged, falsifiable experiments.
- `docs/CLAIMS_AND_EVIDENCE.md` — evidence discipline and claim boundaries.
- `BOOT_PROMPT.md` — prompt for a new AI / contributor.
- `experiments/EXPERIMENT_LOG_TEMPLATE.md` — reproducible experiment record.

## First milestone

Build a reproducible software benchmark comparing:
- a plain wave / eigenmode baseline,
- a neutral geometric partition baseline,
- Fibonacci recursive partitioning,
- Fibonacci / Sri candidate layouts with and without Shadow feedback.

Measure prediction accuracy, stability, compute cost, memory cost, and sensitivity to parameter changes.

## Non-goals for v0.1

- Claiming Fibonacci ratios are universal physical laws.
- Claiming Chladni patterns prove a new computation principle.
- Claiming electrons, photons, or atoms possess semantic memory or intent.
- Claiming a physical chip exists.
- Using hazardous materials or high-voltage experiments.

## Research principle

**Not every intent has the right to become action.**

A candidate transition must pass explicit checks before it is committed.
