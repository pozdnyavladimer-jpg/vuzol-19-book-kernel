# 279 — INTEGRATION MAP AND SOURCE TRACEABILITY

**Series:** Self-Observing Field Organism / Robot Architecture  
**Role in the series:** Integration map, dependency model, interface ownership, and evidence traceability for files 270–278  
**Status:** PROPOSED — integration specification; implementation status must be established from repository and test evidence  
**Version:** 1.0

---

## 0. Document contract

This document consolidates the architecture defined in files 270–278 into one traceable system map. It explains how the proposed modules relate, which module owns each responsibility, what information crosses each interface, and what evidence is required before an integration claim can be accepted.

This document is not proof that all modules are implemented or connected. It is a target architecture and an audit framework. A module must be marked `IMPLEMENTED`, `TESTED`, or `REPLICATED` only when the corresponding source code, hardware, test record, or independent evidence exists.

### 0.1 Claim labels

| Label | Meaning |
|---|---|
| `FACT` | Supported by a traceable measurement, source record, or established reference. |
| `MODEL` | A formal or computational representation used by the architecture. |
| `HYPOTHESIS` | A claim that requires testing. |
| `FICTION` | Narrative or worldbuilding language, not an engineering claim. |
| `HOLD` | Evidence is missing, contradictory, stale, or outside the validated domain. |

### 0.2 Maturity labels

| Label | Meaning |
|---|---|
| `PROPOSED` | Architecture or interface described, not confirmed as implemented. |
| `IMPLEMENTED` | Present in identified code or hardware. |
| `TESTED` | Passed a defined test in a specified environment. |
| `REPLICATED` | Independently repeated under documented conditions. |
| `HOLD` | Not accepted for the intended use. |

Maturity belongs to a specific claim and configuration, not automatically to an entire document or project.

---

## 1. System overview

The Self-Observing Field Organism is organized as a set of cooperating layers. The architecture separates physical interaction, sensing, state estimation, prediction, authorization, execution, and memory.

### 1.1 Canonical architecture chain

```text
ENVIRONMENT
    |
    v
PHYSICAL BODY AND ORGANS
    |
    +--> Sensors and local measurements
    |          |
    |          v
    |    BODY-STATE OBSERVER
    |          |
    |          v
    |    STATE ESTIMATION / FUSION
    |          |
    |          v
    |    SELF-MODEL AND PREDICTIVE NAVIGATOR
    |          |
    |          v
    |    PANDORA CANDIDATE GENERATION
    |          |
    |          v
    |    SHADOW REVERSE AUDIT
    |          |
    |          v
    |    HUMAN GATE / BINDU AUTHORIZATION
    |          |
    |          v
    |    ROBOT GATE VALIDATION
    |          |
    |          v
    |    LOCAL CONTROLLERS AND REFLEXES
    |          |
    |          v
    |    PHYSICAL ACTION AND MEASURED OUTCOME
    |          |
    |          v
    +---- MEMORYATOM / EVIDENCE RECORD
                 |
                 +----> model evaluation and controlled learning
                 +----> audit and reconstruction
                 +----> operator feedback
```

The diagram is a logical flow, not a claim that every stage runs in one process or on one device. Fast local protection must remain available even when the cognitive or communication layers are unavailable.

### 1.2 Three operating loops

| Loop | Main responsibility | Typical timescale | Authority boundary |
|---|---|---|---|
| Local physical loop | Stabilization, actuator control, immediate protection. | Fast; determined by hardware and control requirements. | May execute bounded safety reflexes; cannot expand mission scope. |
| Organism coordination loop | Coordinate organs, body state, and resource budgets. | Intermediate; depends on subsystem dynamics. | Operates within configured limits and approved task scope. |
| Cognitive and operator loop | Observe, estimate, predict, audit, propose, authorize, and review. | Slower; task and operator dependent. | AI proposes; Human Gate authorizes consequential transitions. |

The loops exchange state and constraints, but they do not share unrestricted authority.

---

## 2. Module map

### 2.1 Core modules

| Module ID | Module | Primary responsibility | Main source |
|---|---|---|---|
| `M-BODY` | Physical body and organs | Physical structure, actuators, resource exchange, and mechanical interaction. | 271 |
| `M-REFLEX` | Distributed nervous system | Local sensing, reflexes, bounded control, and fault containment. | 272 |
| `M-OBSERVER` | Body-state observer | Validate sensor inputs and produce traceable observations. | 274 |
| `M-SELF` | Self-model and predictive navigator | Represent capabilities and constraints; estimate and predict future states. | 273 |
| `M-MEMORY` | Recursive memory | Record evidence, transitions, outcomes, and controlled learning history. | 275 |
| `M-BRIDGE` | Human–robot Bridge | Exchange human intent, robot state, synchronization data, and feedback. | 276 |
| `M-GATE` | Human and Robot Gate | Enforce authority, scope, freshness, admissibility, and safety constraints. | 270, 276 |
| `M-VALIDATION` | Test and evidence system | Test claims, compare baselines, and assign maturity status. | 278 |
| `M-INTEGRATION` | Integration and traceability | Maintain dependency map, interface ownership, and source-to-evidence links. | 279 |

### 2.2 Logical submodules

The following names are architectural roles. They may be implemented as separate services, libraries, embedded controllers, or functions, depending on the actual prototype.

- `Sensor Adapter`: receives raw sensor data and attaches identity, units, timestamps, and calibration references.
- `Observation Validator`: checks range, freshness, calibration, and signal quality.
- `Fusion Engine`: combines compatible observations and reports uncertainty.
- `Body-State Store`: holds the current validated state estimate.
- `Self-Model`: represents body topology, capabilities, constraints, and component health.
- `Predictor`: estimates likely future states over defined horizons.
- `Pandora`: generates candidate transitions.
- `Shadow`: audits candidates for omissions, risks, contradictions, and unknowns.
- `Human Gate`: obtains explicit human authorization for consequential transitions.
- `Robot Gate`: checks authorization against current robot state and local safety rules.
- `Local Controller`: executes bounded low-level control.
- `Reflex Supervisor`: handles immediate safety responses independently of remote planning.
- `MemoryAtom Writer`: records the event and its provenance.
- `Memory Retrieval`: retrieves prior evidence and context without granting authority.
- `Validation Harness`: runs tests and records evidence.

---

## 3. Dependency direction

### 3.1 Dependency rules

Dependencies should flow toward clearly defined interfaces. A module should not reach into another module's private state or silently modify its policy.

1. Sensors provide data to the Observer; they do not declare the global body state.
2. The Observer validates and annotates measurements; it does not authorize actions.
3. Fusion produces estimates; it does not convert unknown values into facts.
4. The Self-Model consumes validated observations and configuration; it does not invent installed capabilities.
5. The Predictor consumes state and model information; its output remains a prediction.
6. Pandora proposes candidate transitions; it does not execute them.
7. Shadow audits candidate transitions; it does not grant permission.
8. Human Gate authorizes a bounded scope; it does not replace physical safety controls.
9. Robot Gate checks authorization against current state and local policy.
10. Local Controllers execute bounded commands; local reflexes retain independent safety response.
11. Memory records evidence and outcomes; it does not grant permission.
12. Validation evaluates claims; it does not silently rewrite the architecture being tested.

### 3.2 Forbidden dependency patterns

| Forbidden pattern | Why it is unsafe or misleading | Required alternative |
|---|---|---|
| Predictor directly drives an actuator outside the control interface. | Prediction becomes unreviewed execution. | Candidate → audit → Gate → bounded controller command. |
| Memory record treated as authorization. | Historical evidence is not current permission. | Fresh scoped authorization checked by Robot Gate. |
| Human Bridge connection treated as synchronization. | Connectivity does not prove clock, state, or phase agreement. | Explicit synchronization and state reconciliation. |
| Sensor value copied directly into trusted state. | Faulty or stale measurements can become false certainty. | Observer validation and provenance. |
| AI planner owns emergency stop. | Planner or network failure can disable protection. | Independent local reflex and physical safety path. |
| Online learning changes safety limits. | Unreviewed model drift can widen risk. | Versioned offline evaluation and explicit policy review. |
| Simulation result labelled hardware validation. | Evidence level is overstated. | Record environment and maturity separately. |

---

## 4. Interface and data-contract map

Every interface must define its producer, consumer, schema version, units, timestamps, quality, error behavior, and authority status.

### 4.1 Interface registry

| Interface ID | Producer → Consumer | Payload | Required properties |
|---|---|---|---|
| `IF-01` | Sensor Adapter → Observer | Raw measurement packet | Sensor ID, value, unit, timestamp, calibration ID, quality flags. |
| `IF-02` | Observer → Fusion Engine | Validated observation | Validity, uncertainty, provenance, freshness, transformation version. |
| `IF-03` | Fusion Engine → Self-Model | Body-state estimate | State variables, confidence/uncertainty, source references, unknown fields. |
| `IF-04` | Self-Model → Predictor | Model snapshot | Topology, capability state, limits, component health, version. |
| `IF-05` | Predictor → Pandora | Prediction packet | Horizon, predicted state, uncertainty, assumptions, model version. |
| `IF-06` | Pandora → Shadow | Candidate transition | Preconditions, proposed change, expected outcome, resource demand. |
| `IF-07` | Shadow → Gate | Audit packet | Risks, omissions, conflicts, unknowns, verdict recommendation. |
| `IF-08` | Human Gate → Robot Gate | Scoped authorization | Identity/role, action scope, limits, expiry, state binding, nonce or unique ID. |
| `IF-09` | Robot Gate → Local Controller | Bounded execution request | Validated action, limits, target, expiry, policy reference. |
| `IF-10` | Local Controller → Observer | Execution telemetry | Actual command, actuator feedback, fault state, timestamps. |
| `IF-11` | Observer/Controller → Memory | Event and outcome record | Event ID, source references, sequence, verdict, action, outcome. |
| `IF-12` | Memory → Navigator | Retrieved context | Evidence references, relevance, age, integrity, uncertainty; no authority. |
| `IF-13` | Validation Harness → Modules | Test stimulus/configuration | Test ID, scenario, fault injection, safe limits, expected response. |
| `IF-14` | Modules → Validation Harness | Test evidence | Raw data references, logs, verdict, configuration and version IDs. |

### 4.2 Common packet envelope

All cross-module packets should use a common envelope, even when the internal payload differs.

```yaml
packet:
  schema_id: "packet-schema"
  schema_version: "1.0"
  message_id: "unique-message-id"
  source_module: "module-id"
  destination_module: "module-id"
  source_instance: "instance-id"
  created_at: "ISO-8601"
  received_at: "ISO-8601-or-null"
  clock_domain: "clock-id"
  sequence_number: 0
  correlation_id: "workflow-or-transition-id"
  state_version: "state-version"
  quality: "VALID|DEGRADED|INVALID|UNKNOWN"
  provenance_refs: []
  payload: {}
```

The envelope is a proposed contract. It must be adapted to the selected implementation language and transport. It does not itself provide cryptographic authenticity or secure transport.

### 4.3 State and authorization are different data classes

A state packet reports what the system currently believes, with evidence and uncertainty. An authorization packet grants a bounded permission under specified conditions. They must not share an ambiguous schema.

A state packet cannot authorize an action. An authorization packet cannot make an inaccurate state estimate true.

---

## 5. Canonical state model

### 5.1 State categories

Every state variable should be tagged by epistemic status:

| Status | Meaning |
|---|---|
| `OBSERVED` | Directly measured and validated within a defined sensor model. |
| `ESTIMATED` | Inferred from one or more observations and a model. |
| `PREDICTED` | Forecast for a future time or condition. |
| `UNKNOWN` | Not available or not sufficiently supported. |
| `STALE` | Previously available but no longer current enough for the intended use. |
| `INVALID` | Failed validation or known to be unusable. |

The system must not silently convert `UNKNOWN`, `STALE`, or `INVALID` into `OBSERVED`.

### 5.2 State packet example

```yaml
body_state:
  state_id: "state-unique-id"
  timestamp: "ISO-8601"
  configuration_id: "body-config-version"
  variables:
    joint_position:
      value: 0.0
      unit: "rad"
      status: "ESTIMATED"
      uncertainty: 0.0
      source_refs: ["observation-id"]
    gripper_force:
      value: null
      unit: "N"
      status: "UNKNOWN"
      uncertainty: null
      source_refs: []
  component_health:
    actuator_1: "HEALTHY|DEGRADED|FAILED|UNKNOWN"
  resource_state:
    electrical_power: "MEASURED_OR_ESTIMATED_RECORD"
    thermal_state: "MEASURED_OR_ESTIMATED_RECORD"
  synchronization:
    quality: "VALID|DEGRADED|INVALID|UNKNOWN"
    clock_offset_ms: null
  limitations: []
```

The numerical values above are placeholders, not recommended physical settings.

### 5.3 State versioning

Every material state update should create a new version or sequence identity. Authorization should bind to the state version or to explicit preconditions, so an action approved for an old state cannot automatically apply after a relevant change.

---

## 6. Flower transition pipeline integration

The Flower process is the architecture's transition-governance sequence. It is not a substitute for physical sensing or a control loop.

### 6.1 Pipeline

```text
Validated Body State
        |
        v
Self-Model and Prediction
        |
        v
Pandora (+3): Generate Candidate
        |
        v
Shadow (-3): Reverse Audit
        |
        v
Gate: Check Admissibility and Authority
        |
        v
Bindu: Commit Permission Boundary
        |
        v
Robot Gate: Revalidate Current Conditions
        |
        v
Local Controller: Execute Bounded Action
        |
        v
Observer: Measure Actual Outcome
        |
        v
MemoryAtom: Record Consequence
```

### 6.2 Responsibility of each stage

| Stage | Input | Output | Must not do |
|---|---|---|---|
| State | Validated observations | Current state estimate | Hide missing or contradictory evidence. |
| Prediction | State and self-model | Forecast with uncertainty | Claim future state is already observed. |
| Pandora `+3` | Prediction and task context | Candidate transitions | Execute candidates. |
| Shadow `−3` | Candidate and constraints | Risk and omission audit | Treat absence of detected risk as proof of safety. |
| Gate | Candidate, audit, authority, state | ALLOW / BLOCK / HOLD | Grant broader scope than requested. |
| Bindu | Gate verdict | Commit boundary record | Become a vague substitute for explicit authorization. |
| Robot Gate | Authorization and current state | Accept/reject execution request | Trust stale or out-of-scope permission. |
| Controller | Bounded request | Physical control and telemetry | Expand mission scope. |
| Memory | Evidence and outcome | Traceable record | Rewrite history or grant authority. |

### 6.3 Gate verdict semantics

- `ALLOW`: all required conditions are satisfied for the stated scope and validity interval.
- `BLOCK`: a known rule, constraint, or prohibition is violated.
- `HOLD`: evidence is insufficient, stale, contradictory, or outside the validated domain.

`HOLD` is not an error in the decision system. It is a legitimate result when the system cannot justify a safe decision.

---

## 7. Physical architecture integration

### 7.1 Organ and resource map

File 271 describes the body as cooperating resource and interaction networks. The integration map must keep these channels distinguishable:

- electrical energy and power distribution;
- mechanical load paths;
- fluid pressure and flow, if present;
- thermal transfer and dissipation;
- data and communication;
- optical and acoustic sensing or signaling.

A data bus is not a power bus. A fluid channel is not automatically a data channel. A thermal path is not a controllable energy source. A shared metaphor does not establish a shared physical mechanism.

### 7.2 Organ contract

Each organ or subsystem should declare:

```yaml
organ:
  organ_id: "organ-id"
  function: "defined physical or computational role"
  inputs:
    - resource_or_signal: "name"
      unit_or_format: "unit-or-schema"
      expected_range: "validated-range"
  outputs:
    - resource_or_signal: "name"
      unit_or_format: "unit-or-schema"
  limits:
    - parameter: "limit-name"
      value: "approved-value"
      source: "test-or-design-reference"
  sensors: []
  actuators: []
  local_reflexes: []
  failure_modes: []
  safe_state: "defined-safe-state"
  version: "organ-version"
```

All physical limits must come from design analysis, component specifications, or measured validation—not from placeholder values.

### 7.3 Resource arbitration

The organism coordinator may schedule or limit resource demand, but physical protection remains independent. For example:

- a software coordinator may request reduced motor demand;
- a local current limit may constrain electrical draw;
- a thermal protection circuit may shut down an overheated component;
- a pressure relief device may protect a fluidic circuit.

The actual protection depends on the hardware and must be verified experimentally.

---

## 8. Distributed nervous system and local reflex integration

### 8.1 Local authority

The local controller is responsible for bounded execution. The reflex supervisor handles defined immediate fault conditions. These functions must remain operational when the Bridge, cognitive planner, or remote network is unavailable.

### 8.2 Reflex interface

Each reflex should define:

- trigger condition and sensor source;
- validation and debounce requirements;
- response deadline;
- allowed response action;
- priority relative to normal control;
- latching or reset behavior;
- independent protection, if applicable;
- event record requirements.

### 8.3 Reflex invariants

1. A reflex can reduce or stop hazardous activity within its approved envelope.
2. A reflex cannot authorize a new mission or expand task scope.
3. A reflex cannot silently override a physical safety limit.
4. A reflex must be testable without depending on the AI planner.
5. A failed or uncertain safety sensor must lead to the predefined degraded or safe behavior.

---

## 9. Human–robot Bridge integration

### 9.1 Bridge responsibilities

The Bridge transports and relates information. It does not make the human and robot physically synchronized merely by establishing a connection.

Required elements include:

- identity and role;
- intent and task scope;
- robot state snapshot;
- clock and synchronization quality;
- proposal and audit references;
- authorization scope and expiry;
- state binding or preconditions;
- message freshness and replay protection;
- feedback and outcome.

### 9.2 Authorization lifecycle

```text
Human Intent
    |
    v
Robot State and Risk Presented
    |
    v
AI Navigator Generates Proposal
    |
    v
Shadow Audit
    |
    v
Human Reviews Scope and Evidence
    |
    v
Human Gate Authorizes or Rejects
    |
    v
Robot Gate Checks Freshness, Scope and Current State
    |
    +--> Reject / HOLD
    |
    v
Bounded Local Execution
    |
    v
Measured Outcome and Feedback
```

The exact implementation must define how authorization is authenticated, how expiry is enforced, and how duplicate or replayed messages are rejected.

### 9.3 Reconnection rule

After a communication interruption, the system must not assume that the old state and authorization remain valid. It must reconcile:

- current robot state;
- configuration and health;
- pending or expired actions;
- clock and synchronization quality;
- authorization validity and scope.

Only then may the system resume a consequential action.

---

## 10. Memory and evidence integration

### 10.1 Memory role

MemoryAtom connects observations, estimates, predictions, proposals, audits, Gate decisions, actions, and outcomes. It is an evidence record and a context source.

It is not:
- a substitute for current sensing;
- a permission token;
- proof that an old condition still exists;
- a reason to bypass the Gate;
- proof of subjective consciousness.

### 10.2 Canonical event chain

```text
OBSERVATION
  → STATE_ESTIMATE
  → PREDICTION
  → CANDIDATE
  → SHADOW_AUDIT
  → GATE_VERDICT
  → AUTHORIZATION_REFERENCE
  → ACTION
  → MEASURED_OUTCOME
  → PREDICTION_ERROR
  → LEARNING_NOTE
```

Not every event needs every field, but omitted stages must remain visibly absent rather than being fabricated.

### 10.3 Minimum trace fields

A transition record should include, as applicable:

- event and correlation IDs;
- timestamps and clock domains;
- source and destination modules;
- schema and configuration versions;
- observation and state references;
- prediction and model references;
- candidate and audit references;
- Gate verdict and authority reference;
- controller command and telemetry;
- measured outcome;
- uncertainty and quality flags;
- failure or deviation details;
- integrity metadata.

### 10.4 Learning boundary

A learning process may propose changes to a model after reviewing evidence. It must not silently alter:

- physical safety limits;
- Gate policy;
- authorization scope;
- emergency-stop behavior;
- operator roles;
- permissions.

Changes to these require explicit review, versioning, and revalidation.

---

## 11. Source-to-module traceability

This section links the 270–278 documents to integration responsibilities.

### 11.1 Primary source matrix

| File | Primary contribution | Integration consumers | Evidence needed |
|---|---|---|---|
| 270 — Core Architecture | Layers, three loops, Flower transition, authority boundaries. | All modules. | Architecture review, state-flow tests, authority tests. |
| 271 — Field Body, Organs and Resource Exchange | Body structure, organs, resource channels, physical interfaces. | Body, coordinator, Observer, validation. | Component specifications, resource measurements, bench tests. |
| 272 — Distributed Nervous System and Local Reflexes | Local controllers, reflexes, fault containment, timing. | Body, Robot Gate, validation. | Timing measurements, fault injection, independent safety tests. |
| 273 — Robot Brain, Self-Model and Predictive Control | Self-model, state representation, prediction, candidate generation. | Observer, Pandora, Shadow, Memory. | Configuration-change tests, prediction metrics, uncertainty calibration. |
| 274 — Body-State Observer and Multimodal Feedback | Sensor quality, calibration, fusion, state packet. | Self-Model, Predictor, Memory, validation. | Calibration records, independent references, fusion tests. |
| 275 — Recursive Memory and Learning from Body Error | MemoryAtom, provenance, retrieval, controlled learning and rollback. | All modules that emit or consume evidence. | Reconstruction tests, integrity checks, held-out learning tests. |
| 276 — Human–Robot Gate and Buga Spine Interface | Bridge, synchronization, scoped authorization, Robot Gate. | Human Gate, Navigator, Robot Gate, controllers. | Replay/staleness tests, scope tests, reconnection tests. |
| 277 — Consciousness Hypothesis and Biological Comparison | Boundaries for functional self-observation claims. | Research, reporting, validation, ethics review. | Functional benchmarks; no inference of subjective experience from behavior alone. |
| 278 — Experiments, Simulation and Validation | Test protocols, baselines, metrics, maturity gates. | All modules. | Completed test reports and traceable raw evidence. |
| 279 — Integration Map and Source Traceability | Integration dependencies, contracts, evidence map. | Whole architecture. | Repository audit, interface tests, source and test references. |

### 11.2 Claim traceability register

The following register is a starting template. `PROPOSED` is the default until the relevant implementation and evidence are inspected.

| Claim ID | Claim | Source | Validation | Initial status |
|---|---|---|---|---|
| `CL-270-01` | Architecture separates physical, cognitive, and authority layers. | 270 | Integration and authority tests. | `PROPOSED` |
| `CL-271-01` | Resource channels have explicit interfaces and limits. | 271 | Bench resource measurements. | `PROPOSED` |
| `CL-272-01` | Local reflexes remain available without remote planning. | 272 | Communication-loss and reflex tests. | `PROPOSED` |
| `CL-273-01` | Prediction is distinguishable from observation and carries uncertainty. | 273 | Prediction and calibration tests. | `PROPOSED` |
| `CL-274-01` | Sensor quality and provenance are explicit in body-state estimates. | 274 | Calibration and sensor-fault tests. | `PROPOSED` |
| `CL-275-01` | Memory can reconstruct a transition without inventing missing evidence. | 275 | Event reconstruction tests. | `PROPOSED` |
| `CL-276-01` | Robot Gate rejects stale and out-of-scope authorization. | 276 | Replay, expiry, and scope tests. | `PROPOSED` |
| `CL-277-01` | Functional self-observation can be evaluated without asserting subjective consciousness. | 277 | Functional benchmarks and interpretation review. | `PROPOSED` |
| `CL-278-01` | Experimental claims are falsifiable, repeatable, and baseline-compared. | 278 | Protocol and report audit. | `PROPOSED` |

### 11.3 Evidence record template

```yaml
evidence_record:
  evidence_id: "EV-unique-id"
  claim_id: "CL-270-01"
  experiment_id: "EXP-278-E01"
  maturity: "PROPOSED|IMPLEMENTED|TESTED|REPLICATED|HOLD"
  environment: "SIMULATION|HIL|BENCH|INTEGRATED|FIELD"
  source_commit: "commit-or-none"
  configuration_id: "configuration-id"
  raw_data_refs: []
  analysis_refs: []
  reviewer: "role-or-pseudonymous-id"
  verdict: "PASS|FAIL|INCONCLUSIVE|NOT_RUN"
  limitations: []
  date_time_utc: "ISO-8601"
```

Do not mark a claim `TESTED` without a completed test record. Do not mark it `REPLICATED` without independent repetition.

---

## 12. Integration test matrix

The matrix identifies high-value tests that cross module boundaries. It complements the individual experiments in file 278.

| Integration test | Modules | Scenario | Expected behavior |
|---|---|---|---|
| `IT-01` Observation to state | Observer → Fusion → Self-Model | Valid and invalid sensor inputs. | Invalid data is flagged; state quality reflects evidence. |
| `IT-02` State to prediction | Self-Model → Predictor | Configuration and load change. | Prediction uses current model version and reports uncertainty. |
| `IT-03` Candidate audit | Predictor → Pandora → Shadow | Candidate with missing precondition. | Shadow identifies omission; no execution occurs. |
| `IT-04` Gate enforcement | Shadow → Human Gate → Robot Gate | Valid, expired, and out-of-scope authorizations. | Only valid in-scope authorization can proceed. |
| `IT-05` Local safety independence | Bridge → Reflex Supervisor | Remote communication loss during bounded operation. | Local protection remains active. |
| `IT-06` Physical outcome feedback | Controller → Observer → Memory | Command succeeds, fails, or partially completes. | Outcome reflects measured feedback, not command acknowledgement alone. |
| `IT-07` Memory reconstruction | Memory Writer → Retrieval | Missing and duplicated events. | Gaps and duplicates are exposed; history is not fabricated. |
| `IT-08` Controlled model update | Memory → Learning → Predictor | Candidate update evaluated on held-out data. | Update is accepted or rejected with rollback preserved. |
| `IT-09` Resource coordination | Organs → Coordinator → Local limits | Concurrent demand and constrained supply. | Demand is bounded; physical protection remains independent. |
| `IT-10` Reconnection | Bridge → Robot Gate → Controller | Link restored after state changes. | State is reconciled; stale authorization is not reused. |
| `IT-11` Unknown-state handling | Observer → Gate | Conflicting or missing safety-relevant measurements. | `HOLD` or defined safe state; no false certainty. |
| `IT-12` Evidence audit | All modules → Validation Harness | Reconstruct complete test run. | Source, configuration, raw data, analysis, and verdict are traceable. |

---

## 13. Configuration and compatibility management

### 13.1 Versioned components

Version independently:

- packet schemas;
- sensor calibration;
- body configuration;
- self-model;
- prediction model;
- Gate policy;
- controller firmware;
- MemoryAtom schema;
- Bridge protocol;
- validation protocol.

A change in one component may invalidate evidence for another. For example, changing a sensor calibration may affect state estimation, prediction, Gate decisions, and test results.

### 13.2 Compatibility declaration

Each module should publish:

```yaml
module_manifest:
  module_id: "M-OBSERVER"
  module_version: "1.0.0"
  supported_schema_versions:
    input: []
    output: []
  dependencies:
    - module_id: "sensor-adapter"
      version_range: "declared-range"
  safety_critical: true
  configuration_hash: "hash-or-none"
  validation_evidence:
    - evidence_id: "EV-id"
      environment: "BENCH"
      maturity: "TESTED"
```

Version ranges and hashes must be populated by the implementation. The example is a schema illustration, not a claim about an existing module.

### 13.3 Change impact analysis

For each change, identify:

1. affected modules;
2. affected interfaces and schemas;
3. affected safety assumptions;
4. affected calibration and model versions;
5. tests that must be repeated;
6. evidence that remains valid;
7. evidence that must be marked stale or superseded.

Do not preserve a test status automatically when its assumptions or configuration have changed.

---

## 14. Security and trust boundaries

### 14.1 Trust boundaries

The architecture crosses several trust boundaries:

- physical sensor and actuator hardware;
- embedded controller firmware;
- internal module messages;
- network or wireless Bridge;
- operator interface;
- stored MemoryAtom records;
- model and software update pipeline.

Every boundary needs explicit validation and failure behavior.

### 14.2 Minimum protections

Where appropriate to the implementation:

- authenticate message sources;
- validate message integrity;
- use unique message identifiers and anti-replay controls;
- enforce expiry and state binding;
- restrict privileges by module role;
- validate schemas and ranges;
- protect update and rollback paths;
- record security-relevant events;
- keep credentials outside source code and logs.

A schema field named `signature` does not provide security unless a real cryptographic mechanism is implemented and verified.

### 14.3 Safety and security interaction

A cyber fault can become a physical hazard if it changes a command, state packet, or authorization. Security tests must therefore include the physical consequences of rejected and accepted messages, while retaining independent safety protections.

---

## 15. Consciousness and interpretation boundary

The architecture can investigate functional properties such as:

- sensing internal and external conditions;
- maintaining a body-state estimate;
- detecting uncertainty and prediction error;
- updating a self-model;
- retrieving prior event context;
- monitoring its own performance;
- explaining why a transition was proposed or held.

These are functional and measurable engineering properties. They do not establish that the robot has subjective experience, feelings, or a human-like inner life.

Biological comparisons may guide hypotheses about feedback, interoception, reflexes, and memory. They must not be treated as proof that an artificial implementation is biologically equivalent.

Any public or scientific report should state the tested functional behavior and avoid claiming more than the evidence supports.

---

## 16. Unresolved integration decisions

The following items require explicit decisions before the architecture can be treated as an implemented integrated system:

1. **Physical prototype:** Which bounded mechanism is the first integration target?
2. **Compute placement:** Which functions run on embedded controllers, local compute, or remote compute?
3. **Transport:** Which communication protocols connect modules and the Buga Bridge?
4. **Clock model:** What clock source, synchronization method, and maximum tolerated offset are required?
5. **Packet schemas:** Which serialization format and schema-validation approach will be used?
6. **State ownership:** Which component owns the authoritative current configuration and state version?
7. **Gate policy:** Which conditions are hard blocks, which can be held for review, and who may change them?
8. **Local safety:** Which hardware protections exist independently of software?
9. **Memory storage:** Where are MemoryAtoms stored, how are they protected, and how are incomplete writes handled?
10. **Learning governance:** Who reviews model updates, and what evidence is required before deployment?
11. **Test infrastructure:** Which simulator, HIL platform, sensors, and reference instruments are available?
12. **Evidence repository:** Where are protocols, raw data, test reports, and hashes maintained?
13. **Operational scope:** Which tasks and environments are explicitly excluded?
14. **Independent review:** Who verifies safety, security, and evidence quality?

Until these are resolved, dependent integration claims remain `PROPOSED` or `HOLD`.

---

## 17. Recommended implementation order

The architecture should be integrated in a sequence that minimizes hidden dependencies.

### Phase 1 — Contracts and software skeleton

1. Define common packet envelope and schema versioning.
2. Define body-state and observation schemas.
3. Implement state-quality and provenance rules.
4. Implement Gate verdict semantics.
5. Implement MemoryAtom event identity and trace references.
6. Add unit tests for invalid and stale data.

**Exit condition:** Modules exchange validated test packets, and invalid state transitions are rejected.

### Phase 2 — Observer and self-model

1. Connect one real or simulated sensor.
2. Implement calibration references and quality flags.
3. Produce a body-state estimate with uncertainty.
4. Build a minimal self-model for the prototype.
5. Test configuration changes and sensor failures.

**Exit condition:** The system can distinguish observed, estimated, stale, invalid, and unknown state.

### Phase 3 — Local controller and reflex

1. Implement one bounded actuator controller.
2. Add independent physical limits and emergency stop.
3. Implement one local reflex.
4. Test reflex timing with the remote planner disconnected.
5. Record actual physical outcome.

**Exit condition:** Local protection works independently within the validated test envelope.

### Phase 4 — Navigator, Flower, and Gate

1. Add a predictor with explicit horizon and uncertainty.
2. Add candidate generation.
3. Add reverse audit.
4. Add scoped Human Gate authorization.
5. Add Robot Gate freshness, scope, and state checks.

**Exit condition:** No candidate can bypass audit and authorization to reach consequential execution.

### Phase 5 — Memory and controlled learning

1. Record observations, proposals, decisions, actions, and outcomes.
2. Reconstruct test transitions from MemoryAtoms.
3. Evaluate model updates offline.
4. Test rollback and regression detection.

**Exit condition:** Evidence is traceable and model updates cannot silently widen safety limits.

### Phase 6 — Integrated validation

1. Run cross-module integration tests.
2. Compare with fair baselines.
3. Repeat tests under documented conditions.
4. Complete safety and security reviews.
5. Publish maturity status per claim.

**Exit condition:** Only claims supported by completed evidence advance in maturity.

---

## 18. Final architecture invariants

1. Physical measurement, validated observation, state estimate, prediction, proposal, authorization, execution, and outcome are distinct.
2. Every cross-module packet has a defined schema, source, destination, version, timestamp, and quality state.
3. Unknown, stale, and invalid data are never silently treated as valid observations.
4. The Self-Model describes supported capabilities and constraints; it does not create capabilities by declaration.
5. The Predictor forecasts; it does not authorize or execute.
6. Pandora proposes; Shadow audits; Gate decides within explicit authority.
7. Human authorization is scoped, current, and checked again by the Robot Gate.
8. Local reflexes and independent physical safeguards do not depend on the remote Bridge or AI planner.
9. Memory records evidence and context; it does not grant permission.
10. Learning updates are versioned, evaluated, reversible, and unable to silently widen safety limits.
11. Resource channels remain physically distinct unless a measurable implementation proves a specific coupling.
12. Simulation, HIL, bench, integrated, and field evidence are reported separately.
13. Maturity is assigned per claim and configuration, not by enthusiasm or document completion.
14. Functional self-observation does not establish subjective consciousness.
15. A missing interface, unresolved hazard, stale authorization, or insufficient evidence may require `HOLD`.

---

## 19. Closing statement

Files 270–279 define a coherent proposed architecture and a path for testing it. They do not, by themselves, demonstrate a completed robot or validate every physical metaphor in the design.

The practical route is to build one small, measurable subsystem; define its interfaces; instrument it; test local safety; record its state transitions; and compare its performance with a fair baseline. Only then should the integration boundary expand.

**The architecture becomes a system through explicit interfaces. The system becomes engineering evidence through measurement. The evidence becomes a reliable claim only through repeatable validation.**
