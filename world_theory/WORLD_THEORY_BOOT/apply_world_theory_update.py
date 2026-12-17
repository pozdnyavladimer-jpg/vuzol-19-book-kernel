#!/usr/bin/env python3
"""
Apply the World Theory documentation update to a local clone of
pozdnyavladimer-jpg/vuzol-19-book-kernel.

Run from the repository root:
    python apply_world_theory_update.py

The script is idempotent: it skips a section if its marker already exists.
It does not overwrite existing document bodies; it appends focused sections
and adds navigation to the root and boot READMEs.
"""
from pathlib import Path
import sys

ROOT = Path.cwd()

APPENDS = {
    "world_theory/WORLD_THEORY_BOOT/00_WORLD_THEORY_MASTER_OVERVIEW.md": r"""
## 12. Six candidate architectural laws

These are research principles for organizing domain-specific questions, not six established universal physical laws.

1. **WT-LAW-01 — Relational Identity:** a component's functional role may depend on its properties, relations, state, and context. This does not mean every property is relational.
2. **WT-LAW-02 — Architectural Realization / Structural Unfolding:** a possible configuration becomes a realized state through domain-specific mechanisms, interactions, constraints, initial and boundary conditions, and resources.
3. **WT-LAW-03 — Functional Boundary:** a boundary regulates exchange and constrains admissible transitions. Physical membranes, software permissions, and social rules are different implementations.
4. **WT-LAW-04 — Transition Memory:** a prior transition can leave a persistent trace in a carrier or state that changes later outcomes. The carrier and retention mechanism must be specified.
5. **WT-LAW-05 — Energy, Resources, and Dissipation:** realization and maintenance are limited by domain-specific balances and resources. Physical energy, computational time, memory capacity, and human labor are not interchangeable.
6. **WT-LAW-06 — Order and Scale:** operation order and description scale may affect results. Noncommutativity and coarse-graining are separate questions and must be tested separately.

## 13. Expanded architectural cycle

For formal analysis, use:

`POTENTIAL → RELATIONAL CONFIGURATION → DOMAIN INTERACTION → BOUNDARY / CONSTRAINTS → CANDIDATE TRANSITION → RESOURCE CHECK → REALIZED STATE → STABILITY / PERSISTENCE → MEMORY → UPDATED POTENTIAL`

This is a shared architecture for asking questions. Each domain must supply its own state variables, governing dynamics, units, boundary conditions, measurement method, and uncertainty.

A useful mathematical shell may be written with domain-indexed functions:

- Continuous dynamics: `ẋ = f_D(x,u,t; θ_D)`
- Discrete dynamics: `x[k+1] = F_D(x[k],u[k]; θ_D)`
- Memory update: `m[k+1] = H_D(m[k],x[k],u[k],x[k+1])`
- Observation: `y = H_obs,D(x) + ε`

The subscript `D` is essential: it indicates that the actual mechanism and equation depend on the domain. This shell is not a universal equation of nature.

## 14. From framework to test

Every candidate hypothesis must identify its domain and system, mechanism, measurable variables, measurement method and units, baseline, prediction, falsification condition, confounders, uncertainty, and scope limits.

The first WT-HYP-002 software demonstration shows that two state transitions can produce different final states when they interact through a shared state variable. It is an example-specific result, not proof of a universal physical principle.

## 15. Governing distinction

World Theory uses one architectural vocabulary to compare systems, not to erase their differences. Electric current, electromagnetic radiation, sound, gravity, chemical bonding, biological transport, neural plasticity, and digital state updates have distinct mechanisms. A valid cross-domain bridge must state what is mapped, what is preserved, and where the analogy ends.
""",
    "world_theory/WORLD_THEORY_BOOT/01_WORLD_MECHANISM_MAP.md": r"""
## 6. Six-law overlay

The six candidate laws are an analytical overlay on the process map. They do not replace domain-specific mechanisms.

| Candidate law | Question applied to the map | Required specification |
|---|---|---|
| WT-LAW-01 Relational Identity | Does context or a relation change a component's functional role? | Component properties, relations, context, outcome |
| WT-LAW-02 Architectural Realization | How does a candidate configuration become an actual state? | Dynamics, initial state, boundary conditions, constraints |
| WT-LAW-03 Functional Boundary | Which exchanges or transitions are permitted or blocked? | Boundary definition, admissible set, exchange mechanism |
| WT-LAW-04 Transition Memory | What trace persists and changes a later transition? | Carrier, retention mechanism, persistence, readout |
| WT-LAW-05 Energy / Resources / Dissipation | What limits realization and maintenance? | Domain-specific resource balance and units |
| WT-LAW-06 Order and Scale | Does operation order or aggregation change the result? | Operation pair, state space, ordering, scale mapping |

## 7. Expanded transition sequence

`POTENTIAL → RELATIONAL CONFIGURATION → DOMAIN INTERACTION → BOUNDARY / CONSTRAINTS → CANDIDATE TRANSITION → RESOURCE CHECK → REALIZED STATE → STABILITY / PERSISTENCE → MEMORY → UPDATED POTENTIAL`

Read this as a checklist of questions, not as a universal physical chronology. Some domains will not use every stage, and the stages may require a different order in a particular model.

## 8. Domain-specific mechanism rule

For each arrow in the map, record:

1. source state and destination state;
2. domain and physical or computational quantities;
3. governing mechanism or algorithm;
4. initial and boundary conditions;
5. constraints and resource limits;
6. measurement or observation method;
7. uncertainty and validity range;
8. evidence status: FACT, MODEL, HYPOTHESIS, or HOLD.

Do not infer a common physical mechanism from similar diagrams, words, colors, or geometry. A software Gate is a permission protocol; a biological membrane is a physical structure; a physical boundary condition belongs to a mathematical or experimental model.

## 9. First testable order-effect example

WT-HYP-002 compares `T_cancel(T_ship(x))` with `T_ship(T_cancel(x))` in a small deterministic order-processing state machine. The final states differ because the first operation changes the `order_status` guard used by the second operation.

This example illustrates one mechanism for order dependence: operations interact through shared state and conditional guards. It does not imply that every pair of transitions is noncommutative or that natural processes share the same implementation.
""",
    "world_theory/WORLD_THEORY_BOOT/04_READING_PATH.md": r"""
## Route D — Formalize and test the six candidate laws

1. Read the six-law overlay in the Master Overview.
2. Read `22_MATHEMATICAL_ARCHITECTURE_OF_REALITY.md`.
3. Read the Claim Register before treating any statement as established.
4. Read `23_HYPOTHESIS_DERIVATION_AND_VALIDATION.md`.
5. Reproduce `24_WT_HYP_002_FIRST_EXPERIMENT.md`.
6. Inspect the falsification conditions and scope limits.
7. Select a domain-specific hypothesis before designing a new test.

Goal: move from shared architecture vocabulary to a testable statement without treating the framework as a universal physical theory.

## Route E — Cross-domain comparison

Use `21_CROSS_DOMAIN_ARCHITECTURE_ATLAS.md` as a comparison guide. For each domain, preserve its own mechanisms, quantities, units, evidence standards, and experimental methods. The atlas is a map of questions and analogies; it is not independent evidence.

## Recommended order for a first implementation

Start with deterministic software transitions, then test transition memory and model coupling. Move to simulations only with clearly defined assumptions. Physical materials or biological studies require qualified methods, appropriate instruments, and relevant safety and ethics review.
""",
    "world_theory/WORLD_THEORY_BOOT/07_WORLD_THEORY_CLAIM_REGISTER.md": r"""
## 10. Six candidate architectural laws — tracked as MODEL / HYPOTHESIS

The six entries below are project-level research principles. They are not FACT claims about universal physical laws.

### WT-CLAIM-0009 — Relational Identity
- **Claim:** In a specified system, a component's functional role may depend on its properties, relations, state, and context.
- **Status:** MODEL
- **Scope:** Cross-domain research framework; each application requires a domain-specific operational definition.
- **Test / falsification:** Compare a context-aware model with an isolated-component baseline on held-out data.
- **Open issues:** Identify domains where context measurably changes function; avoid claiming that all properties are relational.

### WT-CLAIM-0010 — Architectural Realization
- **Claim:** A candidate configuration becomes a realized state through domain-specific dynamics, constraints, boundary conditions, and resources.
- **Status:** MODEL
- **Scope:** Formal organization of domain-specific transition models.
- **Test / falsification:** Test whether explicit transition mechanisms and constraints improve prediction over a suitable baseline.
- **Open issues:** The mechanism must be specified separately for each domain.

### WT-CLAIM-0011 — Functional Boundary
- **Claim:** In a defined model or system, boundaries can constrain exchange and the set of admissible transitions.
- **Status:** MODEL
- **Scope:** Physical, computational, biological, and social boundaries only through their distinct implementations.
- **Test / falsification:** Vary a defined boundary condition and test a pre-specified change in allowed or observed transitions.
- **Open issues:** Do not equate membranes, software permissions, and institutional rules.

### WT-CLAIM-0012 — Transition Memory
- **Claim:** Some systems retain traces of previous transitions that can influence later outcomes.
- **Status:** FACT only for individually demonstrated carrier-specific mechanisms; MODEL as a cross-domain comparison principle.
- **Scope:** Must name the carrier and retention mechanism for each application.
- **Test / falsification:** Compare later behavior with the trace retained, removed, or altered under controlled current inputs.
- **Open issues:** No single memory mechanism is implied across physical, biological, neural, and digital systems.

### WT-CLAIM-0013 — Energy, Resources, and Dissipation
- **Claim:** Realization and maintenance are constrained by resources and losses defined within the relevant domain.
- **Status:** MODEL
- **Scope:** Domain-specific balances; quantities and units must not be conflated.
- **Test / falsification:** Measure whether the proposed resource budget predicts feasible transitions or maintenance outcomes.
- **Open issues:** Distinguish physical energy from compute, storage, time, and human effort.

### WT-CLAIM-0014 — Order and Scale
- **Claim:** In some systems, operation order or scale of description can change the observed result.
- **Status:** HYPOTHESIS as a broad research claim; specific mathematical cases may be established independently.
- **Scope:** A named system, operation set, and scale mapping.
- **Test / falsification:** Compare operation orderings and aggregation levels under controlled conditions.
- **Open issues:** Noncommutativity and coarse-graining are separate effects.

## 11. First WT-HYP-002 demonstration — scoped result

### WT-CLAIM-0015 — Order dependence in the toy order-processing state machine
- **Claim:** In the defined deterministic order-processing example, applying `ship` then `cancel` produces a different final state from applying `cancel` then `ship`.
- **Status:** MODEL / OBSERVED (example-specific execution)
- **Scope:** Only the documented initial state and transition definitions in WT-HYP-002.
- **Source document(s):** `24_WT_HYP_002_FIRST_EXPERIMENT.md`; executable companion `WT_HYP_002_noncommuting_transitions.py`.
- **Evidence / source:** The two deterministic operation sequences were executed and their final states compared; three stated invariants passed.
- **Reasoning:** Both operations interact through the shared `order_status` variable, which is also a guard condition.
- **Test / falsification:** Re-run an independent implementation from the same initial state and exact transition rules. Identical canonical outputs would contradict the example-specific result.
- **Open issues:** Enumerate additional initial states and test operation pairs from actual GitCube OS / V-Kernel workflows.
- **Scope warning:** This result does not prove that every pair of operations is noncommutative or that all physical processes share this mechanism.
""",
    "world_theory/WORLD_THEORY_BOOT/09_WORLD_THEORY_RESEARCH_GAPS.md": r"""
## 10. Research gaps introduced by the six-law formalization

### WT-GAP-0016 — Operational definitions for the six candidate laws
- **Question:** What measurable variables and domain-specific mechanisms instantiate each candidate law?
- **Needed work:** Create a Field Passport for every selected domain, with variables, units, carrier, boundaries, governing mechanism, measurement method, uncertainty, and validity range.
- **Evidence needed:** Complete domain-specific records and reproducible tests.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0009 through WT-CLAIM-0014

### WT-GAP-0017 — Generality of transition order effects
- **Question:** Under what conditions do operation orderings produce different final states in actual project workflows?
- **Needed work:** Select real pairs of GitCube OS or V-Kernel operations; define state, guards, shared variables, invariants, and equivalence criteria; test both orderings.
- **Evidence needed:** Reproducible traces across multiple initial states, including counterexamples where order does not matter.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0014, WT-CLAIM-0015

### WT-GAP-0018 — Transition-memory ablation
- **Question:** Does stored transition history measurably improve future decisions in a bounded software system?
- **Needed work:** Compare memory-enabled and memory-ablated versions under identical inputs, budgets, and held-out scenarios.
- **Evidence needed:** Predefined metrics, baseline comparison, ablation results, and leakage-resistant validation.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0002, WT-CLAIM-0012

### WT-GAP-0019 — Predictive value of the six-axis representation
- **Question:** Does the project's six-axis representation add predictive or interpretive value beyond simpler baselines?
- **Needed work:** Define one task, dataset, axis semantics, evaluation metrics, and reduced-axis ablations.
- **Evidence needed:** Held-out comparison, sensitivity analysis, and documented limits.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0009, WT-CLAIM-0010

### WT-GAP-0020 — Cross-domain validity of the mathematical architecture
- **Question:** Which parts of the shared mathematical shell can be instantiated in each domain without changing the underlying meaning of variables or mechanisms?
- **Needed work:** Map each domain to its own state variables, dynamics, units, observations, boundary conditions, and uncertainty. Record where the shared notation ceases to be useful.
- **Evidence needed:** Domain-specific derivations and validated examples, not only symbolic similarity.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0001, WT-CLAIM-0009 through WT-CLAIM-0014
""",
    "world_theory/WORLD_THEORY_BOOT/14_WORLD_THEORY_DEPENDENCY_AND_LINK_MAP.md": r"""
## 13. New research-document layer

The following four documents extend the original boot package from orientation and navigation into comparison, formalization, hypothesis design, and a first reproducible software demonstration.

| File | Responsibility | Depends on | Status |
|---|---|---|---|
| `21_CROSS_DOMAIN_ARCHITECTURE_ATLAS.md` | Compare ten domains while preserving their mechanisms and evidence boundaries. | Master Overview, Mechanism Map, topic sources | Research atlas / comparison framework |
| `22_MATHEMATICAL_ARCHITECTURE_OF_REALITY.md` | Define a domain-indexed mathematical shell for states, constraints, dynamics, observations, and memory. | Six candidate laws, Field Passport, model boundaries | Formal framework; not a universal equation |
| `23_HYPOTHESIS_DERIVATION_AND_VALIDATION.md` | Convert candidate laws into measurable, falsifiable hypotheses and protocols. | Claim Register, mathematical architecture, evidence protocol | Research protocol |
| `24_WT_HYP_002_FIRST_EXPERIMENT.md` | Record the first deterministic order-dependence demonstration. | WT-HYP-002, executable Python companion | Example-specific result |

The four files must be present on the target branch before links to them are treated as valid. If maintained outside the repository temporarily, mark them as pending import rather than implying they are already committed.

## 14. Updated dependency flow

```text
MASTER OVERVIEW
      |
      v
MECHANISM MAP  <---->  SCIENCE / MODEL BOUNDARIES
      |                         |
      v                         v
CROSS-DOMAIN ATLAS       CLAIM REGISTER
      |                         |
      v                         v
MATHEMATICAL ARCHITECTURE      RESEARCH GAPS
      |                         |
      +------------+------------+
                   v
      HYPOTHESIS DERIVATION
                   |
                   v
        REPRODUCIBLE EXPERIMENT
                   |
                   v
        RESULT + MEMORY ATOM
                   |
                   v
       CLAIM / GAP / MAP REVIEW
```

The dependency is editorial and methodological. It does not mean that a successful software test validates unrelated physical or biological claims.

## 15. Change-impact rules for the new layer

| Change | Review |
|---|---|
| One of the six candidate laws changes | Master Overview, Mechanism Map, Claim Register, Research Gaps, Mathematical Architecture, Hypothesis Protocol |
| A hypothesis is added or revised | Claim Register, Research Gaps, Hypothesis Protocol, relevant experiment |
| An experiment changes its result or scope | Experiment report, Claim Register, Research Gaps, dependency map |
| A cross-domain mapping changes | Atlas, Science and Model Boundaries, Claim Register, relevant topic navigation |
| A mathematical definition changes | Mathematical Architecture, Hypothesis Protocol, affected experiment reports |
""",
}

def append_once(relpath: str, marker: str, addition: str):
    path = ROOT / relpath
    if not path.exists():
        print(f"SKIP missing: {relpath}")
        return
    original = path.read_text(encoding="utf-8")
    if marker in original:
        print(f"SKIP already updated: {relpath}")
        return
    path.write_text(original.rstrip() + "\n\n" + addition.strip() + "\n", encoding="utf-8")
    print(f"UPDATED: {relpath}")

# Append focused sections to existing boot documents.
for relpath, addition in APPENDS.items():
    first_heading = addition.strip().splitlines()[0]
    append_once(relpath, first_heading, addition)

# Add a World Theory entry point to the repository README without replacing its existing content.
root_readme = ROOT / "README.md"
if root_readme.exists():
    text = root_readme.read_text(encoding="utf-8")
    marker = "## World Theory — research framework"
    if marker not in text:
        section = r"""
## World Theory — research framework

The `world_theory/` area contains the research framework connected to the Vuzol-19 transition runtime. It organizes cross-domain questions through a shared architectural vocabulary while preserving the distinct mechanisms and evidence standards of each discipline.

Start here:
- [World Theory Boot README](world_theory/WORLD_THEORY_BOOT/README.md)
- [Master Overview](world_theory/WORLD_THEORY_BOOT/00_WORLD_THEORY_MASTER_OVERVIEW.md)
- [Science and Model Boundaries](world_theory/WORLD_THEORY_BOOT/02_SCIENCE_AND_MODEL_BOUNDARIES.md)
- [Claim Register](world_theory/WORLD_THEORY_BOOT/07_WORLD_THEORY_CLAIM_REGISTER.md)
- [Research Gaps](world_theory/WORLD_THEORY_BOOT/09_WORLD_THEORY_RESEARCH_GAPS.md)

Research rule: the six candidate laws are an architectural framework for generating domain-specific hypotheses. They are not declared universal physical laws. Every hypothesis requires a named mechanism, measurable variables, a baseline, a falsification condition, and a stated scope.

The first software demonstration of order-dependent transitions is documented in the World Theory research package. It demonstrates noncommutativity in one deliberately small state machine; it does not establish a universal law of nature.
"""
        root_readme.write_text(text.rstrip() + "\n\n---\n" + section.strip() + "\n", encoding="utf-8")
        print("UPDATED: README.md")
    else:
        print("SKIP already updated: README.md")
else:
    print("SKIP missing: README.md")

# Replace the short reading order in the boot README with a staged route.
boot_readme = ROOT / "world_theory/WORLD_THEORY_BOOT/README.md"
if boot_readme.exists():
    text = boot_readme.read_text(encoding="utf-8")
    marker = "### Formalization and validation"
    if marker not in text:
        old = """## Reading order
1. `00_WORLD_THEORY_MASTER_OVERVIEW.md`
2. `01_WORLD_MECHANISM_MAP.md`
3. `02_SCIENCE_AND_MODEL_BOUNDARIES.md`
4. `03_TOPIC_TO_FILE_NAVIGATION.md`
5. `04_READING_PATH.md`"""
        new = """## Reading order

### Orientation
1. `00_WORLD_THEORY_MASTER_OVERVIEW.md`
2. `01_WORLD_MECHANISM_MAP.md`
3. `02_SCIENCE_AND_MODEL_BOUNDARIES.md`

### Formalization and validation
4. `22_MATHEMATICAL_ARCHITECTURE_OF_REALITY.md`
5. `07_WORLD_THEORY_CLAIM_REGISTER.md`
6. `23_HYPOTHESIS_DERIVATION_AND_VALIDATION.md`
7. `24_WT_HYP_002_FIRST_EXPERIMENT.md`

### Navigation and research
8. `03_TOPIC_TO_FILE_NAVIGATION.md`
9. `04_READING_PATH.md`
10. `09_WORLD_THEORY_RESEARCH_GAPS.md`
11. `21_CROSS_DOMAIN_ARCHITECTURE_ATLAS.md`
12. `14_WORLD_THEORY_DEPENDENCY_AND_LINK_MAP.md`

The four numbered research documents must exist on the target branch before their links are treated as valid."""
        if old in text:
            text = text.replace(old, new)
        text += r"""

## Six candidate architectural laws

1. **Relational Identity** — functional role may depend on properties, relations, state, and context.
2. **Architectural Realization** — a possible configuration becomes a realized state through domain-specific dynamics and constraints.
3. **Functional Boundary** — boundaries regulate exchange and admissible transitions.
4. **Transition Memory** — retained traces can influence later transitions.
5. **Energy, Resources, and Dissipation** — realization and maintenance have domain-specific resource limits.
6. **Order and Scale** — operation order and description scale may affect outcomes.

These are research principles, not six proven universal laws. Physics, chemistry, biology, neuroscience, materials science, and software retain their own mechanisms and units.

## First experiment

The WT-HYP-002 demonstration compares two operation orders in a deterministic order-processing state machine. It observes different final states because both operations interact through the shared `order_status` variable. The result is scoped to that example only; the broader hypothesis requires additional tests.

## Evidence discipline

Use `FACT`, `MODEL`, `HYPOTHESIS`, `FICTION`, and `HOLD` carefully. A successful software demonstration does not validate a physical claim. A cross-domain analogy is not evidence of a shared causal mechanism.
"""
        boot_readme.write_text(text.rstrip() + "\n", encoding="utf-8")
        print("UPDATED: world_theory/WORLD_THEORY_BOOT/README.md")
    else:
        print("SKIP already updated: world_theory/WORLD_THEORY_BOOT/README.md")
else:
    print("SKIP missing: world_theory/WORLD_THEORY_BOOT/README.md")

print("\nDone. Review the diff before committing. The script does not create Git commits.")
