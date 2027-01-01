# 266 — EXPERIMENTS AND VALIDATION
## Reproducible Tests, Metrics, Controls, and Falsification Criteria

**Version:** 1.0  
**Status:** EXPERIMENTAL PLAN / NOT YET VALIDATED  
**Module:** `260_UNIFIED_ARCHITECTURE_OF_SELF_OBSERVING_REALITY`  
**Parent documents:** `260_CORE_THEORY.md` · `261_OBSERVER_AND_PERCEPTION_ARCHITECTURE.md` · `262_PREDICTIVE_PERCEPTION_AND_MODEL_CORRECTION.md` · `263_PHYSICAL_BIOLOGICAL_COGNITIVE_BRIDGE.md` · `264_FLOWER_EYE_AND_MULTIMODAL_OBSERVER.md` · `265_RECURSIVE_MEMORY_AND_SELF_OBSERVATION.md`

---

## 0. Purpose

This document defines how to test the Unified Architecture of Self-Observing Reality.

The purpose is not to prove the entire architecture with one experiment. It is to divide the architecture into smaller claims, define measurable outcomes, compare them with suitable baselines, and record both positive and negative results.

The central rule is:

**A concept becomes an experimentally useful model only when its variables, procedures, measurements, and possible failure conditions are defined.**

The experiments below are proposals. They have not been performed merely because they are described here.

---

## 1. Evidence and claim classification

Every experimental claim must be assigned one status:

- `FACT` — supported by established evidence or directly verified measurement.
- `MODEL` — an explicitly defined representation or mechanism.
- `HYPOTHESIS` — a claim that makes a testable prediction.
- `OPEN QUESTION` — a question without a sufficiently defined answer.
- `HOLD` — insufficient evidence, missing definitions, or unresolved conflict.
- `FICTION` — narrative or symbolic material, not an empirical claim.

Every result must also be labelled:

- `SUPPORTED` — the result meets the predefined support criteria;
- `NOT_SUPPORTED` — the result does not meet them;
- `INCONCLUSIVE` — the test cannot distinguish the alternatives;
- `FAILED_TEST` — the procedure or measurement failed;
- `REQUIRES_REPLICATION` — the result needs independent repetition.

Do not change a hypothesis into a fact because one demonstration appears successful.

---

## 2. Experimental design principles

### 2.1 Define the claim before running the test

For each experiment, specify:
1. the question;
2. the hypothesis;
3. the independent variable or intervention;
4. the dependent variables and metrics;
5. the baseline or comparison condition;
6. the controls;
7. the sample or test cases;
8. the procedure;
9. the expected result;
10. the result that would count against the hypothesis.

### 2.2 Use a baseline

A proposed architecture should be compared with a simpler or established alternative.

Examples:
- one vision channel versus three channels;
- a standard state estimator versus a Flower-integrated estimator;
- memory with provenance versus memory without provenance;
- forward evaluation versus forward evaluation plus reverse audit.

Without a baseline, an observed result may not show that the proposed architecture adds value.

### 2.3 Change one major factor at a time where possible

When several components change simultaneously, it becomes difficult to identify which component caused an outcome.

Use controlled comparisons, ablation tests, and repeated runs.

### 2.4 Separate development and evaluation data

Do not tune a system on the same test cases used to report its final performance.

Keep:
- development data for building and tuning;
- validation data for selecting configurations;
- held-out test data for final evaluation.

For small datasets, use a documented cross-validation method and report its limitations.

### 2.5 Record uncertainty

Report sample size, variation, measurement error, confidence intervals where appropriate, and known limitations.

A single successful run is not enough to establish reliability.

---

## 3. Core research hypotheses

### H-266-01 — Multichannel observation

Combining RADIAL, RING, and NODES will improve performance on at least one predefined observation task compared with the strongest individual channel.

**Possible disconfirmation:** the combined model does not outperform the best individual channel, or its improvement is smaller than the added latency and complexity justify.

### H-266-02 — Preserved disagreement

Keeping channel disagreement visible will improve error detection or diagnosis compared with a pipeline that collapses channel outputs into one score without retaining their provenance.

**Possible disconfirmation:** preserving disagreement does not improve diagnosis, or creates unacceptable false alarms and complexity.

### H-266-03 — Predictive correction

A model that compares predictions with incoming observations and updates according to a defined rule will reduce a specified prediction error relative to a fixed model under changing conditions.

**Possible disconfirmation:** the update rule does not reduce error, adapts too slowly, or becomes unstable.

### H-266-04 — Memory continuity

Preserving selected dependencies and transition provenance during system updates will improve post-update task continuity or failure diagnosis compared with a memory-reduced update.

**Possible disconfirmation:** preserved information produces no measurable benefit, or increases cost and fragility without improving continuity.

### H-266-05 — Reverse audit

A defined Shadow −3 audit will detect some injected dependency or assumption failures missed by forward candidate evaluation.

**Possible disconfirmation:** the audit does not detect additional failures, or its false-positive rate makes it impractical.

### H-266-06 — Gated transitions

A Gate with explicit criteria will reduce unauthorized or invalid transitions compared with a system that commits candidate changes without the same checks.

**Possible disconfirmation:** the Gate does not reduce invalid transitions, or blocks valid transitions so often that the system becomes unusable.

These hypotheses are independent. Support for one does not prove the others or establish a universal theory.

---

## 4. Experiment A — Flower Eye channel evaluation

**Question:** What does each channel contribute, and does their combination improve a defined task?

### Setup

Use a fixed video dataset or controlled recorded scenes containing:
- static backgrounds;
- moving objects;
- camera motion;
- periodic motion;
- irregular motion;
- partial occlusion;
- illumination changes.

Define the target task before collecting results, such as motion classification, periodic-event detection, or local feature tracking.

### Conditions

1. RADIAL only.
2. RING only.
3. NODES only.
4. RADIAL + RING.
5. RADIAL + NODES.
6. RING + NODES.
7. RADIAL + RING + NODES.
8. A suitable baseline vision method.

### Metrics

Select metrics appropriate to the task:
- precision and recall;
- F1 score;
- false-positive rate;
- tracking persistence;
- periodicity estimation error;
- processing latency;
- resource use.

### Controls

Use the same input clips, evaluation labels, hardware conditions, and timing procedure for each condition.

### Interpretation

The three-channel architecture is useful only if it provides a repeatable improvement or a clearly defined complementary capability.

If one channel consistently adds no value for a task, document that result rather than retaining the channel by assumption.

---

## 5. Experiment B — Predictive perception and model correction

**Question:** Does an explicit prediction-and-correction loop improve performance when the environment changes?

### Setup

Create a simulated or recorded environment with known state changes.

The system must:
1. estimate the current state;
2. predict a future observation or state;
3. receive new evidence;
4. calculate a defined prediction error;
5. update its model using a specified rule.

A generic error measure may be:

\[
e_t = y_t - \hat{y}_t
\]

where \(y_t\) is the measured value and \(\hat{y}_t\) is the prediction. The exact variables and units must be defined for each task.

### Conditions

- fixed model with no update;
- model updated at every observation;
- model updated only when an evidence threshold is met;
- model updated using a confidence-weighted rule.

### Metrics

- prediction error;
- adaptation time;
- stability after a change;
- sensitivity to noise;
- false adaptation rate;
- computational cost.

### Possible failure

A model may overreact to noise, adapt to an incorrect signal, or become less accurate after an update.

The experiment must test these cases rather than only showing successful adaptation.

---

## 6. Experiment C — Memory-preserving transformation

**Question:** Does preserving selected dependencies improve continuity after an architectural change?

### Setup

Build a computational system with a known set of tasks and dependencies.

Record:
- initial architecture;
- task performance;
- dependency graph;
- constraints;
- version and provenance information.

Create two matched update procedures:

**Condition A — Preserved memory**
- retains selected dependencies;
- retains transition provenance;
- records the reason for each change.

**Condition B — Reduced memory**
- removes a predefined subset of those records or dependencies;
- applies the same architectural update where possible.

### Metrics

- post-update task performance;
- number of broken dependencies;
- recovery time;
- failure diagnosis accuracy;
- storage and processing cost.

### Controls

Use matched initial systems, equivalent update difficulty, and identical post-update tests.

### Interpretation

The experiment tests a specific memory policy. It does not prove that all historical information should be preserved.

---

## 7. Experiment D — Shadow −3 reverse audit

**Question:** Does reverse auditing detect risks that forward evaluation misses?

### Setup

Prepare candidate system changes containing controlled, documented issues:
- a missing dependency;
- an invalid assumption;
- a broken interface;
- an unhandled state;
- a removed safety constraint;
- an incomplete provenance record.

Do not disclose the injected issue to the audit procedure.

### Conditions

1. forward evaluation only;
2. forward evaluation plus Shadow −3 audit;
3. independent human or external reference review.

### Metrics

- true-positive detection rate;
- false-positive rate;
- false-negative rate;
- detection time;
- severity-weighted missed-risk score.

### Interpretation

A useful reverse audit should detect additional relevant problems without overwhelming the process with false alarms.

Shadow findings must be traceable to evidence. An unexplained warning is not a successful audit.

---

## 8. Experiment E — Gate and Bindu transition control

**Question:** Do explicit Gate criteria prevent invalid state changes while allowing valid ones?

### Setup

Create a test environment with:
- valid candidate transitions;
- invalid transitions;
- uncertain transitions;
- transitions requiring human authorization;
- reversible and irreversible actions.

### Conditions

Compare:
- direct commit without a Gate;
- Gate with minimal criteria;
- Gate with explicit evidence, uncertainty, safety, and authorization criteria.

### Metrics

- invalid commits;
- valid transitions incorrectly blocked;
- review time;
- successful recovery rate;
- policy violations.

### Safety rule

Run this experiment in simulation or a sandbox. Do not test unverified commit logic on systems where failure could cause physical, financial, legal, or personal harm.

### Architectural distinction

- Pandora generates candidate possibilities.
- Shadow performs reverse checking and records unresolved conditions.
- Gate evaluates admissibility.
- Bindu commits an admissible transition.
- Memory preserves the transition and its outcome.

These roles should remain distinguishable in implementation and logs.

---

## 9. Experiment F — Multimodal time synchronization

**Question:** How much does timestamp alignment affect state estimation?

### Setup

Use two or more recorded or simulated sensor streams with a known common event.

Create controlled offsets between streams.

### Conditions

- synchronized streams;
- streams with a known fixed offset;
- streams with variable delay;
- streams with missing samples.

### Metrics

- event association accuracy;
- state-estimation error;
- false event correlations;
- latency;
- robustness to missing data.

### Interpretation

This test checks a concrete technical requirement of multimodal observation. It does not establish a theory of consciousness or subjective experience.

---

## 10. Experiment G — Invariant preservation

**Question:** Can a system change its architecture while preserving explicitly defined properties?

### Setup

Select one or more candidate invariants before transformation.

For each invariant, define:
- the property;
- the allowed transformation;
- the domain;
- the measurement;
- the tolerance;
- the failure condition.

Apply controlled transformations of increasing complexity.

### Metrics

- invariant preservation rate;
- functional performance;
- number of constraint violations;
- recovery success;
- transformation cost.

### Interpretation

If the selected property fails under an allowed transformation, either the preservation mechanism failed or the proposed invariant was incorrectly defined.

Do not redefine the invariant after seeing the result without documenting the change and running a new test.

---

## 11. Consciousness: limits of experimental claims

This module may test functional capabilities such as:
- sensing;
- state estimation;
- prediction;
- error monitoring;
- self-model updating;
- memory;
- action selection;
- metacognitive confidence reporting.

These tests can establish that a system performs specified information-processing functions.

They do not, by themselves, establish subjective experience — what it is like to be that system.

Any claim about consciousness must:
1. define the intended meaning of consciousness;
2. distinguish functional access from subjective experience;
3. state the theory or operational criteria being used;
4. consider competing explanations;
5. avoid treating self-report as sufficient proof.

The relationship between physical interaction, biological organization, self-modeling, and subjective experience remains an open research question.

---

## 12. Experimental record template

Use one record for every completed experiment.

```yaml
experiment_id: null
title: null
date: null
version: null
status: PLANNED

question: null
hypothesis: null
claim_class: HYPOTHESIS

system:
  repository_commit: null
  software_version: null
  hardware: null
  dataset: null

design:
  independent_variables: []
  dependent_variables: []
  baseline: null
  controls: []
  sample_size: null
  procedure: []

metrics:
  definitions: []
  units: []
  thresholds: []

results:
  observations: []
  uncertainty: null
  deviations_from_protocol: []
  outcome: INCONCLUSIVE

interpretation:
  supported_claims: []
  unsupported_claims: []
  alternative_explanations: []
  limitations: []

reproducibility:
  code_reference: null
  data_reference: null
  random_seed: null
  environment: null

review:
  reviewer: null
  replication_status: NOT_REPLICATED
  next_action: null
```

Do not fill unknown values with invented data. Use `UNKNOWN`, `NOT_MEASURED`, or `NOT_APPLICABLE` where appropriate.

---

## 13. Reproducibility and data integrity

For every experiment, preserve:
- source code revision or commit hash;
- configuration;
- dataset version and provenance;
- random seed where applicable;
- hardware and software environment;
- exact procedure;
- raw or appropriately protected source data;
- derived results;
- analysis scripts;
- deviations from the original plan.

Protect personal and sensitive data. Collect only what is necessary, obtain required permissions, and document retention and access rules.

A result that cannot be traced to its inputs and procedure should not be treated as independently reproducible.

---

## 14. Decision rules for the research program

After each experiment, choose one of the following:

- `KEEP` — retain the component because it meets predefined criteria.
- `MODIFY` — revise the component and define a new test.
- `SIMPLIFY` — remove unnecessary complexity.
- `HOLD` — pause because evidence or definitions are insufficient.
- `REJECT` — discontinue the tested claim or mechanism.
- `REPLICATE` — repeat independently before deciding.

A failed hypothesis is not a failure of the research process. It is information that can improve the architecture.

Do not preserve a component solely because it is central to the metaphor or naming system.

---

## 15. Minimum viable research sequence

Recommended order:

1. Test RADIAL, RING, and NODES independently.
2. Test whether channel fusion adds measurable value.
3. Add timestamp alignment and uncertainty reporting.
4. Test prediction and model correction.
5. Test transition provenance and memory preservation.
6. Test Shadow −3 as a reverse audit.
7. Test Gate criteria in a sandbox.
8. Test invariant preservation under controlled transformations.
9. Integrate successful components into a larger observer prototype.
10. Review what the experiments do and do not imply about consciousness.

This order builds from measurable engineering components toward broader questions.

---

## 16. Current status

**Document status:** `EXPERIMENTAL PLAN / NOT YET VALIDATED`

The experiments in this file are proposed tests, not completed research. No performance result or scientific conclusion should be attributed to them until the procedures are run and the evidence is recorded.

**Next dependency:** `267_CONSCIOUSNESS_AND_OPEN_QUESTIONS.md`

**Next task:** define the philosophical and scientific questions about consciousness, selfhood, observation, and the limits of what this architecture can establish.
