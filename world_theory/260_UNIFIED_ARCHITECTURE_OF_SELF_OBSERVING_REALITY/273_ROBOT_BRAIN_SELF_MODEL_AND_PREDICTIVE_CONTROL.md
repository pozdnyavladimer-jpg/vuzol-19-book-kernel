# 273 — ROBOT BRAIN, SELF-MODEL AND PREDICTIVE CONTROL

**Series:** Self-Observing Field Organism  
**Role in the series:** Cognitive architecture for body-state modelling, prediction, planning, and uncertainty-aware control  
**Status:** `PROPOSED`  
**Claim discipline:** `MODEL` unless implemented and experimentally verified

---

## 0. Document contract

This document defines the robot's cognitive control layer: how it maintains a model of its own body, predicts possible future states, compares predictions with observations, and proposes bounded actions.

The word **brain** is used as an engineering name for a computational subsystem. It does not imply a biological brain, human-like understanding, or subjective consciousness.

The architecture must remain consistent with:

- **270 — Core Architecture:** five system layers, three control loops, Flower transitions, Gate, Bindu, and MemoryAtom;
- **271 — Field Body:** organs, resource networks, and separate physical paths;
- **272 — Distributed Nervous System:** local reflexes, organ controllers, communication contracts, fault containment, and local-first protection.

### 0.1 Central rule

> The self-model is an estimate, not the body itself. A prediction is not an observation. A proposal is not an authorization.

The Navigator can estimate and propose. Local controllers enforce their safety contracts. The Human Gate Operator retains authorization over consequential changes of task or scope.

### 0.2 Maturity labels

- `PROPOSED` — specified but not implemented.
- `IMPLEMENTED` — present in software or hardware.
- `TESTED` — passed a documented test under stated conditions.
- `REPLICATED` — independently repeated with comparable results.
- `HOLD` — not allowed to advance until a named uncertainty or fault is resolved.

---

## 1. Purpose

The robot brain must answer:

1. What state is the body probably in?
2. Which parts of that state were measured, inferred, or predicted?
3. What could happen if a candidate action is executed?
4. How uncertain is each estimate?
5. Does the candidate violate a local safety contract or resource budget?
6. What evidence is needed before asking the Human Gate for permission?
7. How does the system learn when its prediction differs from the observed outcome?

The goal is not to create an all-knowing central controller. The goal is to create a traceable model that helps coordinate organs without hiding uncertainty or overriding local protection.

---

## 2. Brain-layer architecture

The cognitive layer is divided into functions with explicit inputs and outputs.

```text
                  HUMAN GATE OPERATOR
                           |
                    Gate / Buga Bridge
                           |
                  COGNITIVE NAVIGATOR
                           |
       +-------------------+-------------------+
       |                   |                   |
   SELF-MODEL          PREDICTOR            PLANNER
       |                   |                   |
       +-------------------+-------------------+
                           |
                     SHADOW AUDIT
                           |
                   CANDIDATE FILTER
                           |
                 BODY COORDINATOR
                           |
                  ORGAN CONTROLLERS
                           |
                   LOCAL REFLEXES
                           |
                    PHYSICAL BODY
                           |
                  SENSOR OBSERVATIONS
                           |
                    STATE ESTIMATOR
                           |
                    MEMORY / ERROR
```

These functions may run on one processor or several. Their logical responsibilities must remain distinguishable even if they share hardware.

### 2.1 Functional modules

| Module | Responsibility | Output |
|---|---|---|
| State estimator | Combines valid observations into a state estimate | Estimated body state |
| Self-model | Represents body structure, capabilities, limits, and current configuration | Body model |
| Predictor | Estimates possible next states under candidate actions | Predicted trajectories |
| Planner | Generates candidate transitions | Candidate set |
| Shadow auditor | Searches for omitted risks, conflicts, and unknowns | Audit report |
| Candidate filter | Rejects candidates outside known constraints | Admissible candidate set |
| Body coordinator | Resolves organ-level requests and resource constraints | Bounded coordination request |
| Memory interface | Retrieves prior events and records prediction errors | Traceable history |

The modules must not be collapsed into a single opaque “confidence” output. Each important conclusion should retain the evidence and assumptions that produced it.

---

## 3. The self-model

The self-model is a structured representation of the robot's own body and operating condition.

It is not a claim that the robot experiences itself. It is an engineering model used for estimation, prediction, and control.

### 3.1 Five parts of the self-model

1. **Topology:** which organs, joints, actuators, sensors, and communication links exist, and how they connect.
2. **Capabilities:** what each component can do within its documented operating envelope.
3. **Constraints:** force, position, speed, pressure, temperature, energy, and other validated limits.
4. **Current state:** the latest estimated configuration and resource condition.
5. **Health state:** component status, faults, calibration validity, and uncertainty.

### 3.2 Static and dynamic model

Separate information that changes slowly from information that changes continuously.

| Static or slowly changing | Dynamic |
|---|---|
| Body topology | Joint position and velocity |
| Component identity | Current, force, torque |
| Rated limits | Temperature and pressure |
| Sensor calibration version | Battery and resource state |
| Actuator model parameters | Current faults and active reflexes |
| Mechanical dimensions | Current command ownership |

A calibration update or hardware replacement must create a new model version. Do not silently apply an old model to a changed body.

### 3.3 Body graph

Represent the body as a graph:

- nodes represent organs, sensors, actuators, controllers, and resources;
- edges represent physical connections, information links, dependencies, and load paths;
- edge types must remain explicit;
- each node and edge has identity, status, and version.

Example:

```text
[Power Unit]
     |
     | electrical supply
     v
[Joint Driver] ---- mechanical load ---- [Joint]
     |                                  |
     | control/status                   | position / force sensing
     v                                  v
[Organ Controller] <--- sensor data --- [Sensor Nodes]
     |
     | typed state packet
     v
[Body Coordinator]
```

An electrical connection is not a mechanical connection. A communication edge is not a fluid channel. The graph must preserve these distinctions.

---

## 4. State estimation: measured, inferred, predicted

A central discipline is to label the origin of every state value.

### 4.1 Three kinds of state information

- `OBSERVED` — directly measured by a sensor, with timestamp, unit, quality, and uncertainty.
- `ESTIMATED` — inferred from one or more observations and a documented model.
- `PREDICTED` — calculated for a future time or candidate action.

A fourth useful label is:

- `UNKNOWN` — insufficient evidence to provide a defensible value.

Never silently turn `UNKNOWN` into zero or into a normal state.

### 4.2 Example

A joint's position sensor reports an angle. That angle is `OBSERVED`.

The controller estimates angular velocity from a sequence of position samples. That velocity is `ESTIMATED`.

The predictor estimates the angle after a proposed motor command. That future angle is `PREDICTED`.

These values may be close, but they are not interchangeable.

### 4.3 State estimate record

A state variable should retain:

```json
{
  "variable": "joint_position",
  "value": 0,
  "unit": "declared-unit",
  "status": "OBSERVED",
  "source_ids": ["position-sensor-01"],
  "timestamp": "sample-time",
  "uncertainty": "declared-value-or-unknown",
  "model_version": "body-model-version"
}
```

The example uses placeholders. Implementations must provide real values and valid units.

### 4.4 Fusion rules

When combining observations:

1. verify that they refer to the same quantity and compatible physical location;
2. check timestamp alignment;
3. check calibration and quality;
4. account for uncertainty and correlation;
5. preserve source provenance;
6. reject or flag incompatible data;
7. publish the fused estimate with its method and uncertainty.

Two sensors do not automatically provide independent evidence. If they share a power supply, mounting, calibration error, or environmental interference, their errors may be correlated.

---

## 5. Uncertainty model

The Navigator must represent uncertainty explicitly rather than hiding it in confident language.

### 5.1 Sources of uncertainty

- sensor noise and limited resolution;
- calibration drift;
- missing or stale observations;
- model mismatch;
- unknown payload or contact conditions;
- friction and mechanical wear;
- communication delay;
- environmental changes;
- unmodelled interaction between organs.

### 5.2 Uncertainty categories

A practical implementation may distinguish:

- **measurement uncertainty** — uncertainty in the sensor reading;
- **state uncertainty** — uncertainty in the estimated body state;
- **model uncertainty** — uncertainty in component dynamics or structure;
- **prediction uncertainty** — uncertainty in the future trajectory;
- **authority uncertainty** — uncertainty about whether a requested action is within an active permission.

Authority uncertainty is not resolved by a better physical prediction. It must be resolved through the authorization policy and Gate.

### 5.3 Conservative handling

When uncertainty is high:

- shorten the prediction horizon if that improves validity;
- reduce action magnitude or speed;
- request additional observations;
- choose a reversible, low-risk candidate;
- enter `HOLD` if safe operation cannot be established;
- request human review when the action is consequential.

Do not use a single scalar confidence score to override a known fault or hard safety limit.

---

## 6. Predictive model

The predictor estimates what may happen under a candidate action. Its output depends on the quality of the body model and observations.

### 6.1 General form

A discrete-time state model can be written as:

\[
x_{k+1}=f(x_k,u_k,w_k;\theta)
\]

where:

- \(x_k\) is the estimated body state;
- \(u_k\) is the candidate control input;
- \(w_k\) represents disturbances and unmodelled effects;
- \(\theta\) represents model parameters;
- \(f\) is the selected transition model.

An observation model can be written as:

\[
y_k=h(x_k,v_k)
\]

where \(y_k\) is a sensor observation and \(v_k\) represents measurement noise.

These equations describe a general modelling pattern. They do not identify a specific physical model or guarantee that the real system follows it.

### 6.2 Prediction horizon

A prediction horizon is the interval over which the system estimates future state.

A longer horizon can reveal consequences that a short horizon misses, but prediction uncertainty usually grows with time and model mismatch.

Use a horizon appropriate to the task and dynamics. Do not assume that a longer prediction is always better.

### 6.3 Candidate trajectories

For each candidate action, the predictor should estimate:

- expected state trajectory;
- resource consumption;
- possible constraint violations;
- interaction with other organs;
- uncertainty growth;
- likely recovery or stopping options.

Candidates should be compared under the same model assumptions and initial state.

### 6.4 Prediction is not permission

A candidate can be predicted as physically feasible and still be unauthorized. The planner must keep feasibility, safety admissibility, and authority as separate checks.

---

## 7. Planning and candidate generation

The Planner generates a small set of candidate transitions from the current state and task context.

### 7.1 Candidate contract

Each candidate should contain:

- `candidate_id`;
- starting state reference;
- intended outcome;
- action sequence or bounded control request;
- affected organs and resources;
- predicted trajectory;
- expected duration;
- constraints checked;
- uncertainty summary;
- reversibility and stop conditions;
- required authority scope.

### 7.2 Candidate generation

The project vocabulary can describe candidate generation as `Pandora +3`: propose multiple possible transitions rather than committing to the first idea.

The number three is a design convention in this model, not a universal law of planning. A practical planner may generate fewer or more candidates depending on the task and computational budget.

Candidate diversity is useful only when candidates are meaningfully different and individually evaluated.

### 7.3 Candidate filtering

Reject a candidate if it:

- violates a validated hard limit;
- relies on stale or invalid safety-critical data;
- requires an unavailable organ;
- exceeds an approved resource budget;
- conflicts with an active local reflex;
- lacks required command ownership;
- exceeds the current authorization scope;
- cannot be stopped or recovered from within the validated design.

If every candidate is rejected, return `HOLD` and explain why. Do not force a selection.

---

## 8. Shadow audit: reverse examination of a plan

The Shadow process (`−3`) examines a candidate from the opposite direction: what might be missing, what could fail, and what assumptions are being treated as facts?

### 8.1 Three audit passes

1. **Physical audit:** forces, contacts, motion, heat, pressure, energy, and structural limits.
2. **Information audit:** stale data, missing sensors, clock mismatch, communication loss, and uncertain estimates.
3. **Authority audit:** task scope, command ownership, permission expiry, and actions not covered by the Gate verdict.

### 8.2 Shadow output

The audit should produce:

- detected risks;
- unresolved assumptions;
- missing evidence;
- conflicting constraints;
- possible failure paths;
- recommended mitigations;
- a disposition: `PASS`, `WARN`, `HOLD`, or `BLOCK`.

`PASS` means that no blocking issue was found within the defined audit scope. It does not prove that the plan is risk-free.

### 8.3 Anti-premature-truth rule

Do not fill an unknown state with the value that makes the preferred candidate look valid.

Preserve the distinction:

- known;
- estimated;
- predicted;
- assumed;
- unknown.

An assumption must be visible and testable.

---

## 9. Control hierarchy

The cognitive layer must respect the control hierarchy defined in file 272.

### 9.1 Three loops

**Loop A — local physical loop**

- fast actuator and sensor feedback;
- local reflexes;
- bounded stabilization;
- independent protective behavior where required.

**Loop B — organism coordination loop**

- organ state exchange;
- body configuration;
- resource allocation;
- cross-organ conflict resolution;
- fault containment.

**Loop C — cognitive and operator loop**

- self-model;
- prediction and planning;
- Shadow audit;
- Gate requests;
- memory and learning.

The loops operate at different timescales. The cognitive layer must not attempt to replace a fast local reflex with a slower planning decision.

### 9.2 Command path

```text
Task context
    |
    v
Self-model + current state estimate
    |
    v
Candidate generation
    |
    v
Prediction
    |
    v
Shadow audit
    |
    v
Constraint and authority checks
    |
    v
Gate request, if required
    |
    v
Bounded command to body coordinator
    |
    v
Organ controller
    |
    v
Local controller / reflex
    |
    v
Physical outcome
    |
    v
Observation and prediction-error update
```

A local reflex may interrupt this path at any time when its trigger condition is met.

---

## 10. Resource-aware prediction

The predictor must account for the resources defined in file 271.

### 10.1 Resource categories

- electrical energy and peak current;
- fluid pressure and flow;
- thermal capacity and cooling;
- mechanical load and fatigue;
- communication bandwidth and timing;
- available actuator and controller capacity.

Do not treat all resources as one generic energy number. Each resource has its own units, constraints, and failure modes.

### 10.2 Resource budget

For each candidate, estimate:

- starting resource state;
- expected consumption;
- peak demand;
- reserve required for safe stopping;
- uncertainty;
- effects on other organs.

A candidate that can complete a movement but leaves insufficient reserve for safe stopping is not admissible.

### 10.3 Shared resource arbitration

The body coordinator allocates shared resources under approved budgets. The cognitive layer may propose a reallocation, but it cannot override hardware limits or local protection.

---

## 11. Model mismatch and prediction error

The system should compare predicted outcomes with later observations.

### 11.1 Prediction error

For a measured variable, a simple residual is:

\[
e_k = y_k-\hat{y}_k
\]

where \(y_k\) is the observation and \(\hat{y}_k\) is the predicted observation.

The residual must be interpreted in the variable's unit and context. A large residual may indicate sensor error, timing mismatch, an incorrect model, an unexpected disturbance, or a real physical change.

### 11.2 Error classification

Possible categories:

- `SENSOR_ERROR`;
- `TIMING_ERROR`;
- `MODEL_MISMATCH`;
- `DISTURBANCE`;
- `UNMODELLED_CONTACT`;
- `RESOURCE_ESTIMATE_ERROR`;
- `ACTUATOR_DEVIATION`;
- `UNKNOWN_CAUSE`.

Do not label every mismatch as a learning opportunity. Some mismatches indicate a fault that should stop operation.

### 11.3 Response to large mismatch

1. preserve the prediction and observation;
2. check timing and sensor quality;
3. check whether a local reflex or fault was active;
4. determine whether the current model remains valid;
5. reduce the operating envelope or enter `HOLD` if needed;
6. update the model only through a controlled validation process.

---

## 12. Learning and model updates

Learning improves estimates; it must not silently rewrite the safety contract.

### 12.1 Safe learning boundary

The Navigator may propose updates to:

- friction estimates;
- actuator response estimates;
- sensor bias estimates;
- resource consumption estimates;
- prediction error statistics.

But updates that affect safety limits, force ceilings, pressure limits, travel limits, emergency behavior, or authorization rules require explicit engineering review and validation.

### 12.2 Versioned model updates

Every model update should record:

- old model version;
- proposed new version;
- data used;
- method;
- affected components;
- expected benefit;
- known risks;
- validation tests;
- reviewer or approval record;
- deployment and rollback status.

A model must be revertible to a previously validated version.

### 12.3 Avoiding self-confirmation

The system must not validate its own model solely by generating predictions from that same model.

Use independent measurements, known test conditions, baseline comparisons, and held-out test data where appropriate.

---

## 13. Memory integration

The MemoryAtom record should connect prior state, prediction, action, outcome, and learning.

### 13.1 Prediction episode

```json
{
  "episode_type": "PREDICTIVE_CONTROL",
  "episode_id": "unique-episode-id",
  "timestamp": "episode-time",
  "body_model_version": "model-version",
  "initial_state_ref": "state-record-id",
  "candidate_id": "candidate-id",
  "prediction_ref": "prediction-record-id",
  "shadow_audit_ref": "audit-record-id",
  "gate_verdict_ref": "gate-record-id-or-null",
  "command_ref": "command-record-id-or-null",
  "observed_outcome_ref": "outcome-record-id-or-null",
  "prediction_error_ref": "error-record-id-or-null",
  "disposition": "COMPLETED_HOLD_REJECTED_OR_FAULT"
}
```

### 13.2 Memory questions

For every significant episode, the memory system should be able to answer:

- What did the system believe the body state was?
- Which parts were measured and which were estimated?
- What did it predict?
- What assumptions did the Shadow audit identify?
- What did the Gate authorize?
- What action actually occurred?
- What did the sensors observe afterward?
- Where did the prediction differ?
- Was the model changed, and under whose review?

### 13.3 Memory is not authority

A past successful action does not automatically authorize repeating it in a different context. Memory provides evidence and context; current constraints and permission still apply.

---

## 14. Interfaces with other layers

### 14.1 Interface with file 272

The cognitive layer receives:

- organ state packets;
- reflex events;
- fault states;
- command ownership and lease status;
- resource summaries;
- measurement quality and freshness.

It sends:

- bounded candidate requests;
- body-level coordination proposals;
- requests for additional observation;
- Gate requests;
- model updates for controlled review.

It must not send commands that bypass local reflex limits.

### 14.2 Interface with file 274

The body-state observer will define how multimodal observations are calibrated, aligned, fused, and published. The self-model consumes those estimates with their provenance and uncertainty.

### 14.3 Interface with file 275

The memory and learning layer will define how prediction episodes, outcomes, and model updates are stored and reviewed.

### 14.4 Interface with file 276

The Human–Robot Gate interface will define the exact operator-facing state packet, authorization scope, timing, and synchronization.

---

## 15. Validation plan

### 15.1 Unit tests

Test independently:

- state estimator with known sensor inputs;
- stale and missing measurement handling;
- model version changes;
- predictor against known simulated dynamics;
- candidate rejection on hard-limit violation;
- Shadow audit on injected omissions;
- prediction residual calculation;
- memory episode completeness.

### 15.2 Integration tests

Test:

1. one organ with a local reflex and cognitive planner;
2. two coupled organs sharing a resource;
3. body coordinator with delayed state packets;
4. model mismatch during a task;
5. a sensor fault during prediction;
6. a local reflex interrupting a planned action;
7. Gate permission expiring before execution;
8. operator link loss;
9. recovery after a model or sensor fault.

### 15.3 Baseline comparison

Compare predictive control with a simpler reactive controller under the same conditions.

Measure:

- task success within the allowed scope;
- constraint violations;
- stopping performance;
- prediction error;
- resource use;
- recovery time;
- robustness to model mismatch;
- computation and communication cost.

Predictive control is justified only if it demonstrates a measurable benefit without unacceptable safety or complexity costs.

### 15.4 Falsification criteria

The proposed model or design should be revised or rejected if:

- predictions are not better than a simple baseline where improvement is claimed;
- uncertainty estimates are systematically misleading;
- the model hides faults or stale data;
- candidate filtering permits known constraint violations;
- model updates degrade safety or reproducibility;
- distributed coordination creates unstable command interactions;
- the system cannot reconstruct why an action was proposed or executed.

---

## 16. Prototype implementation sequence

A small implementation can be developed in stages:

1. Build a body graph for one joint or gripper.
2. Define a typed state packet for its sensors and actuator.
3. Implement a state estimator that preserves `OBSERVED`, `ESTIMATED`, `PREDICTED`, and `UNKNOWN`.
4. Implement a simple model of actuator response.
5. Predict a short trajectory for a bounded command.
6. Compare the prediction with measured outcome.
7. Record the episode in MemoryAtom-compatible form.
8. Add candidate filtering and Shadow audit.
9. Integrate the local reflex from file 272.
10. Test communication loss and model mismatch.
11. Add a second organ only after the single-organ behavior is repeatable.

Do not begin with a complex humanoid simulation if a small test article can expose the same modelling error more clearly.

---

## 17. Open questions

The following decisions remain platform-specific:

1. Which state-estimation method is suitable for each sensor and mechanism?
2. Which body variables are directly measured?
3. Which model parameters can be identified experimentally?
4. How is uncertainty represented in software and serialized in packets?
5. How long is each prediction horizon?
6. What computational budget is available?
7. Which candidate actions require Human Gate approval?
8. How are model updates reviewed and rolled back?
9. What is the minimum evidence required to declare a prediction model valid?
10. How are correlated sensor errors represented?

These questions should be resolved through implementation and test evidence, not by assigning arbitrary universal values.

---

## 18. Integration with Flower, Shadow, Gate, and Bindu

The project transition vocabulary can be mapped to the cognitive architecture:

```text
CURRENT BODY STATE
       |
       v
FLOWER — represent state and available transitions
       |
       v
PANDORA +3 — generate candidate transitions
       |
       v
PREDICTOR — estimate possible outcomes
       |
       v
SHADOW -3 — search for missing evidence and failure paths
       |
       v
CONSTRAINT FILTER — reject inadmissible candidates
       |
       v
GATE — request or verify required authority
       |
       v
BINDU — commit the permitted transition
       |
       v
OBSERVATION — measure the actual outcome
       |
       v
MEMORYATOM — preserve prediction, action, and error
```

This mapping is an architectural convention. It does not replace the specific safety and authorization contracts of the physical controllers.

### 18.1 Color as compressed state

If color is used to display cognitive state:

- `RED` may represent pressure, risk, anomaly, or constraint violation;
- `ORANGE` may represent active movement or transition;
- other colors must follow the project's separately documented definitions.

The color display must always be traceable to the underlying state packet. It cannot replace numerical measurements, uncertainty, provenance, or the Gate verdict.

---

## 19. Invariants

1. The self-model is an estimate, not the physical body.
2. Observed, estimated, predicted, assumed, and unknown values remain distinct.
3. A prediction never becomes an observation merely because it is confident.
4. A physically feasible candidate is not automatically authorized.
5. Local reflexes retain priority over cognitive task execution.
6. A candidate that violates a hard limit is rejected.
7. Missing safety-critical evidence cannot be filled by assumption.
8. Uncertainty is represented at the variable and model level where possible.
9. Learning cannot silently widen safety limits.
10. Model versions and updates are traceable and revertible.
11. Past success does not grant future permission.
12. The Navigator proposes; the Human Gate Operator retains consequential authorization.
13. Memory records evidence and outcomes; it does not itself grant authority.
14. Unvalidated behavior is marked `HOLD`.

---

## 20. Handoff to files 274–279

- **274 — BODY STATE OBSERVER AND MULTIMODAL FEEDBACK:** define sensor modalities, calibration, time alignment, fusion, uncertainty, and body-state publication.
- **275 — RECURSIVE MEMORY AND LEARNING FROM BODY ERROR:** define the MemoryAtom lifecycle, prediction-error learning, model review, and rollback.
- **276 — HUMAN–ROBOT GATE AND BUGA SPINE INTERFACE:** define operator and robot state exchange, synchronization, permission scope, and commit protocol.
- **277 — CONSCIOUSNESS HYPOTHESIS AND BIOLOGICAL COMPARISON:** distinguish functional self-model and metacognition from claims about subjective experience.
- **278 — EXPERIMENTS, SIMULATION AND VALIDATION:** define reproducible tests, baselines, metrics, and falsification.
- **279 — INTEGRATION MAP AND SOURCE TRACEABILITY:** connect architecture, interfaces, evidence, versions, and unresolved decisions.

---

## 21. Final definition

**The Robot Brain is the cognitive navigation layer that maintains a versioned model of the body, estimates current state, predicts possible outcomes, generates and audits candidate transitions, and learns from the difference between prediction and observation.**

It does not own the body, override local safety, or authorize its own mission.

**The body is measured. The self-model is estimated. The future is predicted. The candidate is audited. The Gate authorizes. Bindu commits. Memory records.**
