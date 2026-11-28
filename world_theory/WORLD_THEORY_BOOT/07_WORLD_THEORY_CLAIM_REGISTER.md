# WORLD THEORY — CLAIM REGISTER

## 1. Purpose

The Claim Register is a central inventory of important statements made across the World Theory repository.

It helps the project distinguish:

- established scientific findings;
- definitions and structures created by the World Theory model;
- hypotheses that require testing;
- fictional or narrative material;
- unresolved claims that must remain on HOLD.

The register does not prove or disprove a claim by itself. It makes claims visible, traceable, and reviewable.

## 2. Claim status definitions

Use one primary status for each individual claim:

| Status | Meaning | Minimum requirement |
|---|---|---|
| **FACT** | A statement supported by reliable evidence within a clearly defined scope. | A credible source, accurate interpretation, and stated limits. |
| **MODEL** | A definition, abstraction, diagram, or mechanism defined by World Theory. | A clear description of what the model means and where it applies. |
| **HYPOTHESIS** | A proposed explanation or connection that has not been established. | A testable statement and, where possible, a possible falsification condition. |
| **FICTION** | A narrative or worldbuilding statement. | Clear identification as fictional or narrative. |
| **HOLD** | A claim that is unclear, unverified, underspecified, or awaiting evidence. | A note describing what is missing or what would resolve it. |

A claim may be related to more than one category, but do not use a mixed label such as `FACT/MODEL`. Split it into separate claims when necessary.

## 3. Claim ID convention

Assign each claim a stable identifier:

`WT-CLAIM-0001`

Increase the number for each new claim. Do not reuse an ID after a claim is withdrawn. Mark withdrawn claims as `RETIRED` in the status history and preserve the reason.

A claim ID should remain stable even if its wording or location changes. Record revisions in the history field.

## 4. Required claim record

Use this template for every important claim:

### WT-CLAIM-XXXX — Short claim title

- **Claim:** One precise sentence stating what is being asserted.
- **Status:** FACT / MODEL / HYPOTHESIS / FICTION / HOLD
- **Scope:** Where and under what conditions the claim is intended to apply.
- **Source document(s):** Exact repository paths.
- **Evidence / source:** Reliable reference, dataset, experiment, or explicit statement that no independent evidence is currently available.
- **Reasoning:** Brief explanation of how the evidence or model supports the claim.
- **Assumptions:** Conditions that must be true for the claim to hold.
- **Test / falsification:** What observation could support, weaken, or falsify the claim.
- **Related claims:** Other claim IDs that depend on or constrain this one.
- **Open issues:** Remaining uncertainty.
- **Last reviewed:** YYYY-MM-DD
- **Revision history:** Short record of material changes.

## 5. Initial core claim register

The entries below define the initial claims that should be tracked. They are deliberately classified conservatively. They are not a declaration that every proposed connection has been demonstrated.

### WT-CLAIM-0001 — World-process sequence

- **Claim:** World Theory uses the sequence `Field → Interaction → Vector → Form → Memory → Transition → New Field State` as its shared integrative map.
- **Status:** MODEL
- **Scope:** The internal organization and navigation of World Theory.
- **Source document(s):** `WORLD_THEORY_BOOT/00_WORLD_THEORY_MASTER_OVERVIEW.md`; `WORLD_THEORY_BOOT/01_WORLD_MECHANISM_MAP.md`
- **Evidence / source:** This is a project-defined framework, not an independently established universal law.
- **Reasoning:** The sequence organizes the project's topics into a common process vocabulary.
- **Assumptions:** The stages are useful abstractions for comparing different domains.
- **Test / falsification:** Evaluate whether the map clarifies real mechanisms without hiding important domain-specific differences.
- **Related claims:** WT-CLAIM-0002, WT-CLAIM-0003
- **Open issues:** Define precise criteria for identifying each stage in different scientific domains.

### WT-CLAIM-0002 — Carriers can preserve traces

- **Claim:** Some physical, biological, and digital systems retain traces of prior interactions that influence later states.
- **Status:** FACT
- **Scope:** Only where a specific retention mechanism has been demonstrated for the carrier in question.
- **Source document(s):** Add the exact topic documents after review.
- **Evidence / source:** Must be supplied separately for each carrier and mechanism; examples include material deformation, crystal defects, biological adaptation, neural plasticity, and digital storage.
- **Reasoning:** These are distinct known classes of state retention; they do not imply one shared mechanism.
- **Assumptions:** The particular trace persists long enough and measurably affects a later state.
- **Test / falsification:** Identify the carrier, measure the retained trace, and test whether changing or removing it changes the subsequent response.
- **Related claims:** WT-CLAIM-0003
- **Open issues:** Do not generalize from one carrier type to all others.

### WT-CLAIM-0003 — Unified memory mechanism across carriers

- **Claim:** Different carriers may be described using a common abstract concept of memory while retaining different physical mechanisms.
- **Status:** MODEL
- **Scope:** Cross-domain comparison within World Theory.
- **Source document(s):** Add exact paths after review.
- **Evidence / source:** The shared vocabulary is a modelling choice; it is not evidence of a single physical memory mechanism.
- **Reasoning:** An abstract comparison can be useful if the underlying mechanisms remain explicit.
- **Assumptions:** The comparison preserves relevant differences between carriers.
- **Test / falsification:** Check whether the abstraction produces useful predictions or comparisons that cannot be obtained by simply listing each domain's own mechanism.
- **Related claims:** WT-CLAIM-0002
- **Open issues:** Define the minimum properties required for something to count as a retained trace.

### WT-CLAIM-0004 — Flower as a state-transition map

- **Claim:** The Flower represents a structured map of possible states and transitions in the World Theory architecture.
- **Status:** MODEL
- **Scope:** The project's conceptual and computational architecture.
- **Source document(s):** Add exact Flower and Gate core paths after repository review.
- **Evidence / source:** Project definition.
- **Reasoning:** The representation is intended to make relationships, constraints, and candidate transitions inspectable.
- **Assumptions:** The state space and transition rules can be defined sufficiently for the relevant application.
- **Test / falsification:** Implement a bounded example and test whether the representation identifies valid, invalid, and uncertain transitions consistently.
- **Related claims:** WT-CLAIM-0005, WT-CLAIM-0006
- **Open issues:** Specify the graph/state representation and criteria for transition validity in each implementation.

### WT-CLAIM-0005 — Gate evaluates proposed transitions

- **Claim:** In World Theory, Gate is the evaluation step applied to a proposed transition before commitment.
- **Status:** MODEL
- **Scope:** The project's decision and transition architecture.
- **Source document(s):** Add exact Gate protocol paths after repository review.
- **Evidence / source:** Project definition.
- **Reasoning:** The Gate is intended to make constraints, risks, missing information, and authority explicit before an action is committed.
- **Assumptions:** Evaluation criteria and decision authority are defined for the application.
- **Test / falsification:** Test whether the Gate detects specified unsafe or unsupported transitions and records why a decision was made.
- **Related claims:** WT-CLAIM-0004, WT-CLAIM-0006
- **Open issues:** Define domain-specific criteria and how uncertainty affects a Gate verdict.

### WT-CLAIM-0006 — Bindu fixes a model verdict

- **Claim:** Bindu represents the point at which a Gate evaluation is fixed as a model verdict or commitment.
- **Status:** MODEL
- **Scope:** The project's conceptual and computational architecture.
- **Source document(s):** Add exact Bindu protocol paths after repository review.
- **Evidence / source:** Project definition.
- **Reasoning:** The concept distinguishes evaluating a candidate from recording the resulting decision.
- **Assumptions:** A decision state and its authority can be represented explicitly.
- **Test / falsification:** Implement a decision log and verify that each committed result can be traced to its inputs, rules, and responsible authority.
- **Related claims:** WT-CLAIM-0004, WT-CLAIM-0005
- **Open issues:** Distinguish a recorded model verdict from an irreversible real-world action.

### WT-CLAIM-0007 — Human authority over consequential commitment

- **Claim:** In the proposed Human Gate architecture, AI may analyze and propose actions, while consequential commitment remains with an accountable human operator.
- **Status:** MODEL
- **Scope:** The project's governance and AI-assistance architecture.
- **Source document(s):** Add exact Human Gate and AI interface paths after repository review.
- **Evidence / source:** Project design principle.
- **Reasoning:** Separating recommendation from authorization makes responsibility and approval explicit.
- **Assumptions:** The human operator has meaningful information, authority, and ability to refuse or revise the proposal.
- **Test / falsification:** Test whether the interface makes uncertainty, consequences, and approval authority visible and whether actions can be stopped before commitment.
- **Related claims:** WT-CLAIM-0005, WT-CLAIM-0006
- **Open issues:** Define escalation, emergency handling, auditability, and cases where human review is insufficient.

### WT-CLAIM-0008 — Aura as an integrated state description

- **Claim:** World Theory may use the term aura as a model label for the integrated configuration of a person's state, interactions, signals, and traces of prior organization.
- **Status:** MODEL
- **Scope:** The project's interpretive vocabulary for human-state descriptions.
- **Source document(s):** Add exact aura-related paths after review.
- **Evidence / source:** Project definition; this entry does not establish a separate measurable energy field.
- **Reasoning:** The term is used as a compact description of multiple interacting factors.
- **Assumptions:** The component factors can be defined without implying an unsupported physical substance.
- **Test / falsification:** Operationalize each component and test whether the combined description adds measurable explanatory value.
- **Related claims:** WT-CLAIM-0002, WT-CLAIM-0003
- **Open issues:** Define measurable variables and avoid conflating metaphorical, psychological, physiological, and physical meanings.

## 6. Rules for adding claims

1. Add a claim when it is central to an argument, supports another claim, or creates a meaningful scientific or architectural commitment.
2. Keep each claim narrow enough to evaluate.
3. Split sentences that contain several different assertions.
4. Record exact source paths; do not infer document contents from filenames.
5. For FACT, cite the evidence that supports the exact wording and scope.
6. For HYPOTHESIS, state what could prove it wrong.
7. For MODEL, document the definition and intended use.
8. For HOLD, state what information is missing.
9. When a claim changes, preserve its ID and add a revision note.
10. When a claim is rejected, retain its record as RETIRED with the reason.

## 7. Dependency review

Claims may depend on other claims. Record those dependencies explicitly.

A dependency is not automatically proof. If WT-CLAIM-0004 depends on WT-CLAIM-0002 for an application, that means the application uses the carrier-memory concept; it does not mean the Flower model has been scientifically validated by evidence for carrier memory.

Review dependency chains for:

- unsupported leaps;
- circular reasoning;
- hidden assumptions;
- ambiguous terms;
- evidence that supports only part of a claim.

## 8. Review status

Use these review states separately from claim status:

- **NOT REVIEWED** — not yet checked.
- **IN REVIEW** — currently being checked.
- **REVIEWED** — checked against the stated criteria.
- **NEEDS REVISION** — wording, evidence, or scope must change.

A FACT label does not mean the repository review is complete. A MODEL label does not mean the model is useful or validated.

## 9. Governing principle

The register exists to prevent unsupported certainty, not to make the theory look more authoritative.

A strong research framework shows not only what it proposes, but also what it knows, what it assumes, what it cannot yet explain, and what evidence would change its position.

`Not every intent has the right to become action.`
