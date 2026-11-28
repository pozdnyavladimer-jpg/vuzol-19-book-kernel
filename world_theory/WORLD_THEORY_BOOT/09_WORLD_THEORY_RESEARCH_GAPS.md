# WORLD THEORY — RESEARCH GAPS AND OPEN QUESTIONS

## 1. Purpose

This document records what the World Theory project does not yet explain, what remains uncertain, and what work would be needed to move an idea forward.

A research gap is not a failure. It is a visible boundary between what is currently described and what has not yet been established.

This document is an initial planning framework. Its entries are provisional until the corresponding source documents and implementations have been reviewed directly.

## 2. Governing process map

The project uses the following integrative sequence:

`Field → Interaction → Vector → Form → Memory → Transition → New Field State`

For each connection, ask:

- Is the mechanism explicitly described?
- Are the inputs and outputs defined?
- Is the connection supported by established evidence, defined as a model, or only proposed?
- What observation, calculation, or implementation could check it?

Do not assume that every domain follows one identical mechanism. The map is a comparison framework; each scientific domain retains its own laws and methods.

## 3. Gap status

Use one status for each gap:

- **OPEN** — a question has been identified but not yet investigated sufficiently.
- **IN REVIEW** — relevant documents, evidence, or implementations are being examined.
- **PARTIALLY RESOLVED** — some parts are clarified, while important questions remain.
- **RESOLVED WITH EVIDENCE** — the question has been addressed within a defined scope and supporting evidence is recorded.
- **HOLD** — progress depends on missing data, a decision, or an unresolved prerequisite.

Do not mark a gap resolved merely because a plausible explanation has been written.

## 4. Initial research-gap register

The following entries are starting questions inferred from the structure and terminology of the World Theory framework. They are not findings from a completed audit of every repository document.

### WT-GAP-0001 — Operational definition of Field

- **Question:** What exactly counts as a Field in each application of the World Theory map?
- **Why it matters:** The word can refer to a physical field, an environment, a data space, or an abstract state space. These meanings cannot be substituted for one another without explanation.
- **Needed work:** Define the entities, variables, boundaries, units (where applicable), and state representation for each domain.
- **Evidence needed:** Domain-specific definitions and sources for scientific uses; explicit schema for computational uses.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0001

### WT-GAP-0002 — From interaction to vector

- **Question:** Under what rules does an interaction produce a directed change or vector in the model?
- **Why it matters:** Without a defined mapping, “interaction creates a vector” remains a verbal description rather than an inspectable mechanism.
- **Needed work:** Specify state variables, update rules, direction, magnitude or ordering, constraints, and examples.
- **Evidence needed:** Equations, algorithm definitions, experiments, or a clearly bounded conceptual model.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0001

### WT-GAP-0003 — From vector to stable form

- **Question:** What conditions make a proposed change produce a persistent or recognizable form rather than a transient pattern?
- **Why it matters:** Formation, stability, and persistence are different questions.
- **Needed work:** Identify the relevant dynamics, boundary conditions, stability criteria, and failure modes for each domain.
- **Evidence needed:** Domain-specific theory, simulation with validated assumptions, or experimental observations.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0001

### WT-GAP-0004 — Memory across different carriers

- **Question:** Which common properties can be compared across physical, biological, neural, and digital memory without implying a single underlying mechanism?
- **Why it matters:** A shared abstract vocabulary can help comparison, but may conceal important physical differences.
- **Needed work:** Create a carrier-by-carrier table: what is retained, how it is retained, how long it persists, how it is read, and how it affects later states.
- **Evidence needed:** Separate reliable sources and measurements for each carrier type.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0002, WT-CLAIM-0003

### WT-GAP-0005 — Memory and subsequent transition

- **Question:** How can the influence of a retained trace on a later state be demonstrated rather than merely assumed?
- **Why it matters:** The central cycle depends on memory changing future conditions.
- **Needed work:** Define a baseline state, a retained trace, a later response, and a comparison where the trace is absent or altered.
- **Evidence needed:** A measurable difference attributable to the retained trace, with relevant confounding factors considered.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0002, WT-CLAIM-0003

### WT-GAP-0006 — Formal definition of Flower Grid

- **Question:** What are the exact mathematical or computational rules of the Flower Grid?
- **Why it matters:** A visual arrangement alone does not specify a state space or transition system.
- **Needed work:** Define node identity, edges, permitted transitions, coordinate system, weights, constraints, and mapping from input data.
- **Evidence needed:** Formal specification and reproducible test cases.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0004

### WT-GAP-0007 — Gate criteria and validation

- **Question:** How does Gate decide whether a candidate transition should be allowed, held, repaired, or blocked?
- **Why it matters:** A Gate without explicit criteria can simply encode an operator's assumptions.
- **Needed work:** Define inputs, rules, thresholds, uncertainty handling, authority, explanation output, and appeal or override conditions.
- **Evidence needed:** Test suite with known cases, edge cases, false positives, false negatives, and documented outcomes.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0005

### WT-GAP-0008 — Bindu and real-world commitment

- **Question:** How is a recorded model verdict distinguished from an actual external action?
- **Why it matters:** Recording a decision, changing a repository, and performing a consequential real-world action have different levels of impact.
- **Needed work:** Define decision states, authorization, execution boundary, rollback or recovery, and audit trail.
- **Evidence needed:** A working bounded implementation and tests showing that unauthorized actions cannot cross the commit boundary.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0006, WT-CLAIM-0007

### WT-GAP-0009 — Meaning and measurement of Shadow

- **Question:** How can a hidden constraint, missing factor, or unaccounted cost be identified and represented in a specific application?
- **Why it matters:** If Shadow has no operational definition, it risks becoming a label for anything not yet explained.
- **Needed work:** Define categories of missing information, uncertainty, hidden dependencies, and unmeasured costs; specify detection methods and confidence.
- **Evidence needed:** Examples where the proposed Shadow representation identifies a real omitted factor and improves the analysis.
- **Status:** OPEN

### WT-GAP-0010 — Color as compressed verdict

- **Question:** Does the color encoding preserve enough information for reliable interpretation, and how are uncertainty and conflicting signals represented?
- **Why it matters:** A compact color can hide the reasoning behind a verdict.
- **Needed work:** Define the mapping from metrics or rules to colors, precedence when signals conflict, confidence, and a text or data explanation for every assignment.
- **Evidence needed:** User tests, consistency checks, and examples where color-only interpretation would be misleading.
- **Status:** OPEN

### WT-GAP-0011 — Aura as an operational model

- **Question:** Which measurable variables, if any, are included in the project's model term Aura, and what explanatory value does the combined description add?
- **Why it matters:** The term must not imply an unverified separate energy field.
- **Needed work:** Separate physiological signals, observable behavior, psychological interpretation, and metaphorical description. Define any proposed measurements.
- **Evidence needed:** Validated measures for each included variable and tests of whether their combination adds explanatory value.
- **Status:** OPEN
- **Related claims:** WT-CLAIM-0008

### WT-GAP-0012 — Scientific bridges between domains

- **Question:** Which cross-domain links are supported by a shared mathematical structure or demonstrated causal mechanism, and which are analogies only?
- **Why it matters:** Similar shapes or vocabulary do not prove a common origin or mechanism.
- **Needed work:** For every bridge, name the source and target domains, define the mapping, state what is preserved, and identify where the analogy breaks.
- **Evidence needed:** Formal derivation, empirical comparison, or a clearly labelled MODEL/HYPOTHESIS with testable predictions.
- **Status:** OPEN

### WT-GAP-0013 — Cosmic applications

- **Question:** Which World Theory descriptions of stars, galaxies, black holes, dark matter, or large-scale structure produce predictions beyond established scientific models?
- **Why it matters:** A conceptual analogy must not be presented as a replacement for observational cosmology or general relativity.
- **Needed work:** Extract each specific claim, define its variables, compare it with established models, and identify a distinct measurable prediction.
- **Evidence needed:** Reproducible calculations and comparison with observational data.
- **Status:** OPEN

### WT-GAP-0014 — Human, nervous system, and consciousness

- **Question:** Which parts of the human-state model correspond to established physiological or neuroscientific mechanisms, and which are interpretive constructs?
- **Why it matters:** A useful systems analogy does not automatically describe actual brain or body mechanisms.
- **Needed work:** Map each term to measurable variables or mark it explicitly as a conceptual model; avoid medical conclusions without appropriate evidence.
- **Evidence needed:** Reliable domain-specific research and operational definitions.
- **Status:** OPEN

### WT-GAP-0015 — End-to-end demonstration

- **Question:** Can one bounded example demonstrate the complete sequence from input state through interaction, transition, retained trace, and changed next state?
- **Why it matters:** The integrated map becomes more useful when its links can be tested in a reproducible example.
- **Needed work:** Select a narrow domain, define the data, implement each stage, record intermediate states, and compare predicted with observed results.
- **Evidence needed:** Reproducible code or procedure, test data, expected outputs, and documented limitations.
- **Status:** OPEN

## 5. Gap prioritization

Prioritize gaps using these questions:

1. Does this gap block the definition of several other concepts?
2. Does it affect a central claim?
3. Can it be investigated with available data or a bounded implementation?
4. Would resolving it reduce ambiguity across multiple documents?
5. Could an incorrect assumption create unsafe or misleading conclusions?

A useful initial priority is to resolve definitions and mechanisms before making broad cross-domain claims.

Do not rank a gap as high priority solely because its topic sounds fundamental or dramatic.

## 6. Research task template

For each gap selected for work, create a task record:

### WT-TASK-XXXX — Short task title

- **Related gap:**
- **Question to resolve:**
- **Scope:**
- **Current evidence:**
- **Missing information:**
- **Method:** literature review / mathematical derivation / code test / experiment / data analysis
- **Expected output:**
- **Success criteria:**
- **Failure or inconclusive criteria:**
- **Responsible reviewer:**
- **Status:** NOT STARTED / IN PROGRESS / BLOCKED / COMPLETE
- **Related claim IDs:**
- **Related documents:**

## 7. Rules for closing a gap

A gap may be marked RESOLVED WITH EVIDENCE only when:

- the original question is answered within a stated scope;
- the supporting sources, data, derivation, or tests are recorded;
- limitations and alternative explanations are addressed;
- related claims and documents are updated;
- the conclusion does not exceed what the evidence supports.

If only part of the question is answered, use PARTIALLY RESOLVED.

If evidence contradicts the original proposal, record that result. Do not rewrite the question after the fact to make the original proposal appear correct.

## 8. Relationship to the Claim Register

Every major gap should point to the claim or claims it affects.

When a gap is resolved:

- update the relevant claim status if justified;
- preserve the claim ID;
- record the evidence and review date;
- update the topic document and navigation map if needed.

A research gap and a claim are different records: the claim says what is asserted; the gap says what remains unknown or untested about it.

## 9. Governing principle

The purpose of this map is not to make World Theory appear complete. It is to show exactly where its explanations are strong, where they are provisional, and where further work is required.

A visible unknown is more useful than an invented answer.

`Not every intent has the right to become action.`
