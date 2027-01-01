# 275 — RECURSIVE MEMORY AND LEARNING FROM BODY ERROR

**Series:** Self-Observing Field Organism, files 270–279  
**Status:** PROPOSED architecture specification  
**Maturity labels:** `PROPOSED` · `IMPLEMENTED` · `TESTED` · `REPLICATED` · `HOLD`  
**Primary principle:** Memory records evidence and consequences. It does not grant authority.

---

## 0. Document contract

This document defines how a robot or other self-observing organism records state transitions, compares predictions with outcomes, and uses the resulting evidence to improve its models.

It continues the architecture established in:

- **270 — Core Architecture:** organism layers, authority boundaries, three control loops, Flower transition logic.
- **271 — Field Body:** physical organs and resource-exchange networks.
- **272 — Distributed Nervous System:** local reflexes, fault containment, and bounded local control.
- **273 — Robot Brain:** self-model, prediction, candidate generation, and uncertainty.
- **274 — Body State Observer:** sensor provenance, calibration, multimodal fusion, and state estimates.

This document does not claim that a robot has subjective experience. Here, *memory* means a technical record system, and *learning* means a measurable update to a model or policy under controlled conditions.

### 0.1 Normative language

- **MUST** — required for a safe and traceable implementation.
- **SHOULD** — recommended unless a documented reason justifies another choice.
- **MAY** — optional.
- **HOLD** — stop the relevant learning or action path until uncertainty or risk is resolved.

### 0.2 Claim and maturity discipline

Every important statement should be tagged where practical:

- `FACT` — directly measured or established by a cited source.
- `MODEL` — a representation used by the system.
- `HYPOTHESIS` — a proposition requiring an experiment.
- `FICTION` — narrative or metaphorical language, not an engineering claim.
- `HOLD` — unresolved or unsafe to use as an operational assumption.

A design proposal is not an implementation. An implementation is not a successful test. A successful test is not replication.

---

## 1. Purpose: memory as a trace of change

The organism needs to answer five questions:

1. What state did the Observer report?
2. What did the Navigator predict would happen?
3. Which candidate transition was considered and which one passed the Gate?
4. What action actually occurred?
5. How did the observed outcome differ from the prediction?

The memory system preserves the chain between these events.

The core sequence is:

`Observation → State Estimate → Prediction → Candidate → Shadow Audit → Gate Verdict → Action → Outcome → Prediction Error → MemoryAtom`

This chain allows later diagnosis. Without it, a system may store a successful action but lose the conditions that made it successful.

**MemoryAtom** is the project’s name for a traceable record of a state-transition consequence. It is not a magical particle, a biological neuron, or proof of consciousness.

### 1.1 What memory is for

Memory supports:

- reconstruction of previous system states;
- diagnosis of unexpected outcomes;
- retrieval of relevant prior cases;
- comparison between model versions;
- detection of recurring faults and drift;
- controlled improvement of predictive models;
- audit of decisions and authority;
- rollback when a change makes performance worse.

### 1.2 What memory must not do

Memory MUST NOT:

- convert an estimate into a measurement;
- turn a prediction into an observed fact;
- turn a previous successful action into permission for a new action;
- silently modify historical evidence;
- widen safety limits through unreviewed online learning;
- hide uncertainty behind a single confidence score;
- treat similarity between two situations as proof that they are equivalent.

**Invariant:** memory supplies evidence and context; the Gate and its authorized operator determine admissibility.

---

## 2. Memory architecture: keep different kinds of information separate

A single undifferentiated memory store creates ambiguity. The system SHOULD separate at least four logical classes.

### 2.1 Episodic or event memory

Stores what happened in a particular run:

- timestamped observations and state estimates;
- candidate transitions;
- Gate verdicts and reasons;
- commands and actuator responses;
- outcomes, anomalies, and prediction errors.

This is the primary audit trail.

### 2.2 State snapshots

Stores compact descriptions of the organism at selected points:

- body topology and active components;
- sensor and actuator availability;
- current resource estimates;
- health and fault states;
- active task and operating mode;
- uncertainty and data-quality flags.

A snapshot is a summary of a state at a time, not a complete replacement for the underlying event history.

### 2.3 Model memory

Stores versioned parameters and learned representations:

- body dynamics estimates;
- actuator response models;
- sensor calibration versions;
- prediction-model parameters;
- environment or task models;
- retrieval indexes and feature representations.

Model memory MUST identify the training evidence, version, validation results, and deployment status associated with each model.

### 2.4 Procedural and safety configuration

Stores controlled operational definitions:

- permitted action ranges;
- reflex thresholds;
- resource budgets;
- Gate policies;
- emergency-stop behavior;
- operator permissions;
- approved task scopes.

This class has stricter access and change control. It MUST NOT be silently updated by ordinary model learning.

### 2.5 Separation rule

| Information | Primary home | Change rule |
|---|---|---|
| What was observed | Event memory / source reference | Append correction; preserve original |
| Estimated body state | Event memory | Append new estimate |
| Predicted outcome | Event memory | Preserve prediction |
| Learned model parameters | Model memory | Versioned update |
| Safety limits and permissions | Controlled configuration | Explicit authorized change |
| Human-readable summary | Derived memory | Rebuildable; link to evidence |

---

## 3. MemoryAtom: canonical record

A MemoryAtom records one meaningful event or transition in a traceable sequence. It should be small enough to index and large enough to preserve the context needed for later interpretation.

### 3.1 Minimum conceptual schema

```yaml
memory_atom:
  atom_id: "unique-id"
  schema_version: "1.0"
  event_type: "observation|estimate|prediction|candidate|gate|action|outcome|error|model_update"
  timestamp:
    event_time: "ISO-8601 timestamp"
    clock_source: "clock-id"
    clock_uncertainty_ms: 0
  organism:
    organism_id: "robot-or-system-id"
    body_configuration_version: "version"
    task_id: "task-id-or-null"
    run_id: "run-id"
  provenance:
    source_ids: ["sensor-or-event-reference"]
    sensor_calibration_versions: ["version"]
    observer_version: "version"
    model_version: "version"
  state:
    observed: {}
    estimated: {}
    predicted: {}
    unknown: []
  transition:
    prior_atom_ids: []
    candidate_id: "candidate-id-or-null"
    gate_verdict: "ALLOW|HOLD|BLOCK|not-applicable"
    gate_reason: []
    authority_ref: "operator-or-policy-reference"
    action_ref: "action-id-or-null"
  outcome:
    observed_result: {}
    prediction_error: {}
    fault_labels: []
  quality:
    data_quality: "valid|degraded|invalid|unknown"
    uncertainty: {}
    completeness: "complete|partial"
  lifecycle:
    maturity: "PROPOSED|IMPLEMENTED|TESTED|REPLICATED|HOLD"
    supersedes: []
    related_atom_ids: []
```

This is a conceptual schema. A real implementation must define exact field types, units, validation rules, storage encoding, and compatibility behavior.

### 3.2 Required distinctions

The record MUST distinguish:

- **observed** — directly supplied by a sensor or external trusted source;
- **estimated** — inferred by the Observer from available evidence;
- **predicted** — expected future state generated by a model;
- **assumed** — temporarily accepted premise, explicitly marked;
- **unknown** — not measured or not reliably inferable.

Do not place all five into one generic `state` value.

### 3.3 Identity and references

Each atom needs:

- a stable unique identifier;
- schema version;
- organism and run identity;
- event timestamp and clock provenance;
- source references;
- relevant software, calibration, and model versions;
- links to preceding and following events.

If raw camera, audio, or high-rate sensor data is large, the atom SHOULD reference a content-addressed object or durable recording location rather than duplicate the entire payload. The reference must include integrity metadata and access controls.

### 3.4 Units and coordinate frames

Every numeric physical value MUST carry a unit or refer to a declared schema-level unit. Spatial and force values MUST identify their coordinate frame. A value such as `12.4` without unit, frame, or semantic definition is not operationally meaningful.

### 3.5 Authority record

For consequential actions, the record MUST identify:

- which Gate policy was applied;
- whether human approval was required;
- the identity or role of the authority that approved;
- the scope and expiry of that approval;
- whether the action was a bounded safety reflex or a mission-level action.

A local reflex may protect the body under its approved limits. It does not gain authority to expand the mission.

---

## 4. Event lifecycle: from sensing to learning

Memory is most useful when the event chain is explicit.

### 4.1 Stage A — Observation

The Observer receives sensor data and records:

- source and sensor identity;
- timestamp and synchronization quality;
- calibration version;
- raw or referenced measurement;
- validity and saturation flags.

This stage must not claim more than the sensor actually measured.

### 4.2 Stage B — State estimate

The Observer or Fusion layer produces an estimate:

- estimated body state;
- confidence or uncertainty representation;
- supporting sensor references;
- rejected or missing inputs;
- assumptions used by the estimator.

The estimate is stored separately from the raw observation.

### 4.3 Stage C — Prediction

The Navigator predicts possible future states using a named model version.

A prediction record includes:

- initial state reference;
- model version;
- prediction horizon;
- predicted values or distributions;
- assumptions and environmental conditions;
- expected resource use;
- uncertainty growth.

### 4.4 Stage D — Candidate and Shadow audit

The system generates one or more candidate transitions.

The Shadow audit checks, at minimum:

- missing inputs;
- contradictory signals;
- resource constraints;
- body and actuator limits;
- environmental hazards;
- uncertainty beyond the permitted threshold;
- mismatch with task scope.

A candidate is not an action and is not an authorization.

### 4.5 Stage E — Gate verdict

The Gate records `ALLOW`, `HOLD`, or `BLOCK`, together with:

- policy version;
- reason codes;
- relevant evidence;
- required approvals;
- authority reference.

A `HOLD` is a valid outcome. It means the available evidence does not justify proceeding.

### 4.6 Stage F — Action

If allowed, the system records:

- exact command or command reference;
- command owner;
- target component;
- time issued and acknowledged;
- actuator limits in force;
- whether local reflexes intervened.

The command record must not be confused with proof that the physical action completed.

### 4.7 Stage G — Outcome

The Observer measures the result and records:

- actual measured outcome;
- estimated final state;
- actuator response;
- resource use;
- faults and interruptions;
- remaining uncertainty.

### 4.8 Stage H — Prediction error

The system compares prediction with outcome only when the values are comparable in units, frames, timing, and meaning.

For a scalar example:

\[
e_t = y_t^{observed} - y_t^{predicted}
\]

For a vector:

\[
\mathbf{e}_t = \mathbf{y}_t^{observed} - \mathbf{y}_t^{predicted}
\]

A raw difference is not always sufficient. The implementation may need normalized error, covariance-aware distance, timing error, or task-specific loss. The selected metric must be documented.

### 4.9 Stage I — Memory commit

The event chain is appended to the event log. A derived MemoryAtom may link the related records into one transition summary.

The system must preserve the original prediction and outcome. A later diagnosis may add a new record but must not rewrite the old evidence.

---

## 5. Temporal ordering and causal traceability

### 5.1 Event time versus processing time

Distributed components may receive or process events after they occur. Store both where relevant:

- **event time** — when the event is believed to have occurred;
- **processing time** — when the system recorded or processed it.

Clock uncertainty must be represented. A timestamp without synchronization quality can create false causal order.

### 5.2 Causal links

Use explicit references such as:

- `caused_by`;
- `derived_from`;
- `predicted_from`;
- `approved_by`;
- `executed_as`;
- `observed_after`;
- `supersedes`.

These links are more reliable than assuming that adjacent database rows are causally related.

### 5.3 Append-only evidence

The event log SHOULD be append-only:

- original records remain available;
- corrections are new records;
- corrected records reference the records they supersede;
- summaries and indexes can be rebuilt;
- integrity checks detect accidental or malicious modification.

Append-only does not mean every record must be kept forever. Retention and deletion policies must be explicit, lawful, and compatible with safety and privacy requirements. If evidence is deleted, the system should retain a permitted audit marker describing the deletion event without retaining prohibited content.

---

## 6. Error taxonomy

Prediction error is a signal for investigation, not an automatic instruction to change the model.

| Error class | Example | First diagnostic question |
|---|---|---|
| Sensor error | Force sensor drift | Was the measurement valid and calibrated? |
| Timing error | Delayed feedback packet | Were clocks and event ordering reliable? |
| Model mismatch | Joint moved less than predicted | Was the body model valid in this condition? |
| Environmental disturbance | Unexpected contact or load | Was the disturbance measured or merely assumed? |
| Actuator deviation | Motor stalled or saturated | Did the actuator receive and execute the command? |
| Resource-estimation error | Battery or pressure estimate was wrong | Was the resource model calibrated? |
| Coordination error | Two organs issued conflicting requests | Was ownership and arbitration clear? |
| Data-fusion error | Sensors disagreed | Were frames, timestamps, and uncertainty handled correctly? |
| Unknown cause | Evidence insufficient | What additional measurement would distinguish causes? |

### 6.1 Avoid premature diagnosis

A large error does not prove that the model is wrong. It may result from:

- faulty sensing;
- a changed environment;
- incorrect time alignment;
- an unrecorded actuator limit;
- a software or communication fault;
- an invalid comparison metric.

If the cause is unknown, label it `UNKNOWN` and preserve the uncertainty. Do not force it into the nearest familiar category.

### 6.2 Error severity

Severity should consider:

- magnitude;
- persistence;
- rate of change;
- proximity to physical limits;
- effect on task outcome;
- confidence in the measurement;
- whether the error is recurring.

A small error near a safety boundary may be more important than a larger error in a harmless variable.

---

## 7. Learning from error: controlled model improvement

The learning process is a pipeline with review points.

`Detect → Classify → Diagnose → Propose → Test Offline → Review → Deploy → Monitor → Roll Back if Needed`

### 7.1 Detect

Compare predicted and observed outcomes using a defined metric and validity checks.

### 7.2 Classify

Assign one or more error classes with confidence and evidence references. Multiple causes may coexist.

### 7.3 Diagnose

Generate candidate explanations. Each explanation should state:

- supporting evidence;
- contradictory evidence;
- missing evidence;
- expected observations if the explanation is correct.

### 7.4 Propose

A model update is a proposal, not an immediate change to the live system.

Record:

- affected model and version;
- proposed parameter or structural change;
- training data references;
- expected improvement;
- expected regressions;
- safety implications.

### 7.5 Test offline

Test against:

- the new case;
- earlier cases;
- boundary conditions;
- fault-injection cases;
- out-of-distribution examples;
- a baseline model.

A change that fixes one recent event but damages previous performance is not an improvement.

### 7.6 Review and deploy

Deployment requires an explicit policy. For safety-relevant models, review must include authorized human approval and a documented validation result.

### 7.7 Monitor and rollback

Every deployed model must have:

- a unique version;
- a known previous stable version;
- monitored performance indicators;
- a rollback procedure;
- a record of the deployment authority.

If performance degrades, uncertainty rises, or safety indicators are violated, revert or enter `HOLD`.

---

## 8. Safety boundaries for online learning

Online learning may update a bounded predictive estimate when the system is designed and validated for that purpose. It must not silently change authority or physical safety constraints.

### 8.1 Non-negotiable boundaries

Unreviewed learning MUST NOT:

- widen joint travel limits;
- raise force, pressure, temperature, or speed limits;
- disable a reflex;
- suppress an emergency stop;
- change operator permissions;
- enlarge task scope;
- convert a blocked action into an allowed action;
- treat repeated success as a new authorization.

### 8.2 Separate adaptation classes

| Adaptation | Example | Control |
|---|---|---|
| State estimation | Improve estimate of joint angle | Bounded, monitored |
| Predictive model | Improve expected motor response | Versioned and validated |
| Retrieval index | Improve search for prior cases | Auditable, reversible |
| Reflex threshold | Change overpressure threshold | Controlled safety change |
| Gate policy | Change what is permitted | Explicit authorized review |
| Mission scope | Add a new task or capability | New authorization |

### 8.3 Safe adaptation envelope

If online adaptation is used, define in advance:

- which parameters may change;
- maximum change per update;
- permitted operating region;
- minimum data quality;
- uncertainty threshold;
- independent safety monitor;
- conditions that force `HOLD`;
- rollback trigger.

The safe envelope must be established outside the unreviewed learning process.

---

## 9. Memory retrieval: finding a relevant prior case

A retrieved memory is a candidate source of context, not proof that the present situation is the same.

### 9.1 Retrieval dimensions

A retrieval query may include:

- body configuration;
- task and operating mode;
- current state range;
- environment class;
- active faults;
- sensor availability and calibration;
- model version;
- resource conditions;
- transition type;
- outcome and error class.

### 9.2 Applicability checks

Before reusing a prior case, compare:

1. Are the physical components and configuration compatible?
2. Are the units and coordinate frames identical or safely convertible?
3. Are the sensor quality and calibration comparable?
4. Is the environment within the prior case’s validated range?
5. Are model and software versions compatible?
6. Are safety policies still current?
7. Is uncertainty low enough for the intended use?

If these checks fail, the memory may still be useful for diagnosis but must not be treated as a direct template for action.

### 9.3 Avoid naive nearest-neighbor behavior

A similarity score alone can retrieve a dangerous analogue. The retrieval system SHOULD:

- filter by hard compatibility constraints first;
- rank only the remaining cases;
- expose the features that drove similarity;
- show contradictory cases;
- preserve the distance metric and index version;
- report when no suitable case exists.

### 9.4 Retrieval output

A useful retrieval result includes:

- matched atom IDs;
- similarity or relevance score;
- compatibility verdict;
- important differences;
- prior outcome;
- known limitations;
- source and model versions.

---

## 10. Consolidation and compression

A long-running organism can accumulate large volumes of event data. Consolidation creates compact summaries while retaining links to original evidence.

### 10.1 Three levels

1. **Raw evidence:** sensor streams, command logs, and source records.
2. **Event records:** timestamped observations, estimates, predictions, actions, and outcomes.
3. **Derived summaries:** recurring patterns, model diagnostics, and compact transition descriptions.

### 10.2 Safe consolidation

A summary SHOULD include:

- time range;
- source atom IDs;
- aggregation method;
- omitted-data description;
- uncertainty;
- known exceptions;
- summary version.

A summary must not erase rare but safety-relevant events. Keep exceptional cases accessible even if they are statistically uncommon.

### 10.3 Compression rule

Compression may reduce storage, but it must not make a claim appear more certain than the underlying evidence.

For example, “the gripper usually holds this object” is not enough. The summary should retain the tested object range, force range, surface conditions, sample count, failure cases, and confidence limits.

---

## 11. Uncertainty and memory quality

Memory quality depends on the quality of its evidence and its context.

### 11.1 Quality dimensions

Track at least:

- completeness;
- sensor validity;
- calibration status;
- timing quality;
- provenance completeness;
- model compatibility;
- uncertainty;
- causal-link completeness.

Do not collapse these into one score unless the aggregation is defined and its limitations are visible.

### 11.2 Stale memory

A memory can become stale when:

- hardware changes;
- sensors are replaced or recalibrated;
- software changes;
- the body configuration changes;
- the environment moves outside the validated range;
- the safety policy changes.

Retrieval must check staleness and version compatibility.

### 11.3 Contradictory memory

If two records conflict, preserve both and investigate. Do not automatically average contradictory evidence. The difference may reveal a changed condition, a sensor fault, or a genuine system transition.

### 11.4 False reinforcement

Repeatedly retrieving a wrong assumption can reinforce it. Reduce this risk by:

- preserving negative and contradictory examples;
- tracking source independence;
- separating repeated copies from independent observations;
- checking model and sensor versions;
- periodically testing against held-out cases.

---

## 12. How memory feeds the organism

Memory informs the other layers without taking over their roles.

### 12.1 Observer

Memory provides calibration history, sensor fault patterns, and prior diagnostics. The Observer still evaluates current measurements and their quality.

### 12.2 Navigator

Memory provides prior transition outcomes, model performance, and relevant constraints. The Navigator still marks predictions as predictions and generates candidates rather than authorizing them.

### 12.3 Local reflexes

Memory can help diagnose repeated reflex activation and identify maintenance needs. A reflex must remain functional if memory storage or retrieval is unavailable.

### 12.4 Gate and Operator

Memory provides evidence for review, including prior approvals, blocks, failures, and model versions. It does not replace the current Gate check or the required human approval.

### 12.5 Resource coordination

Historical records can improve estimates of energy, heat, pressure, flow, and actuator demand. Current resource measurements and hard limits remain authoritative for immediate safety.

---

## 13. Memory integrity, security, and privacy

A memory system can contain operationally sensitive information. It must be protected as part of the organism’s safety architecture.

### 13.1 Integrity

Use:

- stable identifiers;
- schema validation;
- integrity hashes or equivalent tamper-evidence;
- authenticated writers;
- access-controlled readers;
- versioned schemas;
- backup and recovery tests.

A hash can help detect modification; it does not by itself prove that the original measurement was truthful.

### 13.2 Access control

Separate permissions for:

- reading raw sensor data;
- reading derived event records;
- proposing model updates;
- approving model deployment;
- changing safety configuration;
- deleting or exporting data.

### 13.3 Privacy and minimization

Collect only what is necessary for the task and safety case. Where human data is involved, define purpose, retention, access, consent or other lawful basis, and deletion procedures. Do not retain identifiable audio or video merely because storage is available.

### 13.4 Failure behavior

If memory is unavailable:

- local safety reflexes continue within their validated design;
- the system marks the missing audit capability;
- consequential actions may be restricted according to policy;
- no component fabricates a memory record;
- synchronization resumes with explicit gap markers when possible.

Memory failure must not silently become a false claim of successful recording.

---

## 14. Prototype: one joint or gripper

The first implementation should be small enough to measure and diagnose.

### 14.1 Minimal hardware

A suitable test rig may include:

- one compliant joint or gripper;
- motor or actuator with known limits;
- position measurement;
- force or torque measurement where appropriate;
- temperature measurement where relevant;
- local controller;
- independent emergency stop;
- a host computer for logging and model analysis.

The exact sensors depend on the mechanism. Do not add a modality unless it answers a defined measurement question.

### 14.2 Minimal software

Implement:

1. timestamped sensor acquisition;
2. validated state estimate;
3. prediction for a short action horizon;
4. bounded candidate action;
5. Gate check and explicit authorization;
6. local safety reflex;
7. outcome measurement;
8. prediction-error calculation;
9. append-only event record;
10. offline model-update proposal and test.

### 14.3 Experiment A — Baseline prediction

Run a repeatable low-risk movement under controlled load.

Measure:

- predicted versus actual position;
- timing error;
- force or torque deviation;
- temperature and resource changes if relevant;
- repeatability across trials.

### 14.4 Experiment B — Controlled disturbance

Introduce a safe, bounded change in load or contact condition.

Test whether the system:

- detects the changed condition;
- increases uncertainty when appropriate;
- avoids presenting the old model as universally valid;
- records the disturbance and outcome;
- enters `HOLD` if required.

### 14.5 Experiment C — Sensor degradation

Simulate or safely introduce a known sensor-quality problem.

Check whether:

- quality flags change;
- estimates reflect increased uncertainty;
- invalid data is excluded from learning;
- the event is traceable;
- the system avoids false precision.

### 14.6 Experiment D — Learning comparison

Compare:

- the original model;
- the proposed updated model;
- a simple conventional baseline.

Use held-out trials and the same evaluation conditions. Do not evaluate only on the data used to fit the update.

### 14.7 Experiment E — Memory retrieval

Query previous trials and check whether retrieval returns compatible cases while rejecting cases with different hardware, calibration, load range, or safety configuration.

---

## 15. Validation metrics

Choose metrics before running the experiment.

| Metric | What it measures |
|---|---|
| State reconstruction error | Difference between estimated and reference state |
| Prediction error | Difference between predicted and observed outcome |
| Timing error | Difference in event or response timing |
| Trace completeness | Share of required event links present |
| Provenance completeness | Share of records with source and version data |
| Retrieval precision | Fraction of retrieved cases judged relevant |
| Retrieval false-match rate | Incompatible cases incorrectly presented as applicable |
| Model generalization | Performance on held-out conditions |
| Drift detection delay | Time or samples before a meaningful change is detected |
| Rollback success | Ability to restore a known stable model |
| Safety-limit violations | Any violation of approved physical constraints |
| False certainty rate | Frequency of high-confidence claims unsupported by evidence |

Safety-limit violations are not merely another optimization metric. Any such event requires investigation and the relevant safe-state response.

### 15.1 Minimum acceptance conditions

A prototype should not be described as validated until:

- event ordering is reliable within declared clock uncertainty;
- observations and estimates are distinguishable;
- predictions and outcomes are linked;
- missing or degraded data is visible;
- model updates are versioned;
- rollback has been exercised;
- safety limits remain independent of ordinary learning;
- retrieval rejects incompatible cases;
- an independent reviewer can reconstruct a test run from its records.

---

## 16. Failure modes and countermeasures

| Failure mode | Consequence | Countermeasure |
|---|---|---|
| Estimate stored as observation | False evidence | Typed state fields and schema validation |
| Prediction overwritten by outcome | No honest error measurement | Immutable prediction record |
| Missing timestamps | False causal sequence | Clock source and uncertainty |
| Unversioned model | Unreproducible behavior | Mandatory model version |
| Silent historical edit | Broken audit trail | Append correction and supersession link |
| Similar but incompatible case retrieved | Unsafe reuse | Hard compatibility filters |
| Rare fault removed by compression | Lost safety evidence | Preserve exceptional events |
| Online learning changes limits | Unsafe expansion | Separate protected configuration |
| Memory service failure | Missing trace | Explicit gap marker and safe policy |
| Repeated correlated data treated as independent | Overconfidence | Source-dependence tracking |
| Model improvement judged on training data | False performance claim | Held-out validation |
| Unclear authority reference | Unaccountable action | Gate and operator provenance |

---

## 17. Integration with Flower, Shadow, Gate, Bindu, and MemoryAtom

The project’s conceptual vocabulary can be mapped to operational responsibilities:

- **Flower** — organizes states and candidate transitions.
- **Pandora +3** — proposes forward candidate paths.
- **Shadow −3** — audits omissions, reverse consequences, risks, and unknowns.
- **Gate** — checks admissibility, constraints, and authority.
- **Bindu** — represents the permission/commit point in the project model.
- **MemoryAtom** — records the trace and consequences of the transition.

The mapping is architectural. It does not imply that these names are established physical mechanisms.

A complete transition record should preserve:

`Prior State → Candidate → Shadow Findings → Gate Verdict → Authority → Action → Observed Outcome → Error → MemoryAtom`

The system should be able to explain not only what it did, but what it considered, what it rejected, why it was allowed to proceed, and what happened afterward.

---

## 18. Open questions

The following require implementation choices or experiments:

1. Which event-store technology and serialization format should be used?
2. Which clock synchronization method meets the prototype’s timing requirements?
3. Which raw data should be retained, summarized, or deleted?
4. What is the minimum MemoryAtom schema for the first prototype?
5. Which error metrics are meaningful for each actuator and task?
6. How should correlated sensor sources affect confidence?
7. Which model updates can be safely performed online?
8. What review process is required for safety-relevant model changes?
9. How should memory be shared between multiple robots without importing stale or incompatible assumptions?
10. How can retrieval explain why a prior case is relevant and where it differs?
11. What retention and privacy rules apply to human-facing sensor data?
12. Which records must remain available for incident reconstruction?

Until answered, implementation-dependent claims remain `PROPOSED` or `HOLD`.

---

## 19. Invariants

1. Memory is evidence and context, not authority.
2. An observation, estimate, assumption, and prediction are different data types.
3. Historical evidence is not silently rewritten.
4. Every consequential action is traceable to a Gate verdict and authority.
5. A candidate is not authorization.
6. A previous success is not permission for a future action.
7. Learning cannot silently widen safety limits.
8. A model update is tested against held-out and prior cases.
9. Unknown causes remain unknown until evidence distinguishes them.
10. Retrieval checks compatibility, not similarity alone.
11. Local safety reflexes do not depend on memory availability.
12. Functional learning does not establish subjective consciousness.

---

## 20. Handoff to files 276–279

### 276 — Human–Robot Gate and Buga Spine Interface

Use this document’s authority references, event provenance, model versions, and transition records to specify the human–robot interface. Define what state is transmitted, how synchronization is checked, and where approval remains with the Human Gate Operator.

### 277 — Consciousness Hypothesis and Biological Comparison

Use the distinction between functional memory, learning, self-modeling, and subjective experience. Compare biological systems carefully without treating an engineering analogy as proof of equivalence.

### 278 — Experiments, Simulation and Validation

Turn the proposed prototype and metrics into reproducible experiments, test protocols, baselines, acceptance criteria, and falsifiable hypotheses.

### 279 — Integration Map and Source Traceability

Map the complete architecture, document dependencies, schema versions, unresolved conflicts, and the evidence supporting each implemented or tested claim.

---

## Final architecture statement

The organism does not become reliable merely by accumulating records. Reliability comes from preserving the difference between what was measured, what was inferred, what was predicted, what was authorized, and what actually happened.

Memory closes the feedback loop:

`Observe → Estimate → Predict → Propose → Audit → Authorize → Act → Measure → Compare → Record → Improve`

The loop may improve the model, but it does not transfer authority from the human operator to the learning process.
