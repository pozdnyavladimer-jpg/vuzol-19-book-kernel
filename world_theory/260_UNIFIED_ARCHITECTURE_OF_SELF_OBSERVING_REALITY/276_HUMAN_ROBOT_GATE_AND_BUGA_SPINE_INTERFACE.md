# 276 — HUMAN–ROBOT GATE AND BUGA SPINE INTERFACE

**Series:** Self-Observing Field Organism, files 270–279  
**Status:** PROPOSED architecture specification  
**Maturity labels:** `PROPOSED` · `IMPLEMENTED` · `TESTED` · `REPLICATED` · `HOLD`  
**Primary principle:** The human supplies authorization; the robot supplies measured state, bounded proposals, and accountable execution.

---

## 0. Document contract

This document specifies the interface between a human operator and a self-observing robot, using the project term **Buga Bridge** for the communication and synchronization boundary.

It continues:

- **270 — Core Architecture:** organism layers, authority boundaries, and control loops.
- **271 — Field Body:** physical organs and resource-exchange networks.
- **272 — Distributed Nervous System:** local reflexes and fault containment.
- **273 — Robot Brain:** self-model, prediction, and candidate generation.
- **274 — Body State Observer:** sensor provenance, calibration, and multimodal state estimates.
- **275 — Recursive Memory:** traceable decisions, outcomes, and model learning.

This is an engineering interface specification, not a claim that a particular physical Buga device or communication protocol has already been implemented.

### 0.1 Normative language

- **MUST** — required for a safe and traceable implementation.
- **SHOULD** — recommended unless a documented reason justifies another choice.
- **MAY** — optional.
- **HOLD** — stop the relevant action path until the condition is resolved.

### 0.2 Claim and maturity labels

Use `FACT`, `MODEL`, `HYPOTHESIS`, `FICTION`, and `HOLD` to distinguish evidence from interpretation. Use `PROPOSED`, `IMPLEMENTED`, `TESTED`, and `REPLICATED` to describe engineering maturity.

A design diagram does not establish a working interface. A successful communication test does not establish safe physical control.

---

## 1. Purpose and central relationship

The interface must let a human understand the robot’s current state, review a proposed transition, authorize or reject it, and receive evidence of what happened.

The core relationship is:

`Human Spine State → Buga Bridge → Robot Interface → Robot State Observer → Navigator → Robot Gate → Local Controllers → Body Action → Feedback → Buga Bridge → Human`

This is a logical flow, not a requirement that every signal travel through one physical cable or one central processor.

### 1.1 Roles

**Human Gate Operator**
- defines or confirms the task scope;
- reviews relevant state, uncertainty, and risk;
- grants, denies, or withholds authorization;
- can request stop or safe-state behavior;
- remains accountable for human authorization decisions.

**Robot Navigator**
- estimates and predicts;
- generates candidate transitions;
- explains constraints and uncertainty;
- does not own the human authorization decision.

**Robot Gate**
- checks whether a candidate satisfies current policy, safety constraints, task scope, and authorization;
- records `ALLOW`, `HOLD`, or `BLOCK`;
- prevents an invalid or expired authorization from being used.

**Local controllers and reflexes**
- stabilize and protect bounded physical components;
- act within pre-approved limits;
- do not expand task scope or create mission-level permission.

**Buga Bridge**
- carries structured state, proposal, authorization, acknowledgement, and feedback messages;
- checks identity, freshness, integrity, synchronization, and protocol compatibility;
- reports communication uncertainty rather than pretending that a missing message means success.

### 1.2 Authority invariant

`AI proposal ≠ human authorization`

`Communication success ≠ physical success`

`Human authorization ≠ permission to violate physical safety limits`

The human may authorize a task within the permitted operating envelope. Independent safety constraints remain active.

---

## 2. What is transmitted: state, not a stream of joint commands

The human should normally interact with a meaningful **state and intent representation**, rather than micromanaging every actuator.

A human request may describe:
- desired task;
- target object or region;
- allowed operating area;
- permitted interaction class;
- time or resource constraints;
- stop conditions;
- level of autonomy allowed.

The robot converts the request into a proposed plan and exposes the expected consequences for review.

This does not mean low-level commands are never transmitted. Low-level control remains necessary inside validated controllers. The distinction is about authority and interface: the human authorizes a bounded task or transition, while the robot’s local control system executes the approved low-level behavior.

### 2.1 Human intent packet

Conceptual schema:

```yaml
human_intent:
  intent_id: "unique-id"
  operator_id: "authenticated-operator"
  issued_at: "ISO-8601 timestamp"
  expires_at: "ISO-8601 timestamp"
  task_scope:
    task_id: "task-id"
    objective: "plain-language objective"
    allowed_area: "bounded region reference"
    allowed_actions: []
    prohibited_actions: []
  constraints:
    resource_budget: {}
    physical_limits_ref: "approved-config-version"
    stop_conditions: []
  autonomy_level: "observe|recommend|supervised_execute"
  operator_context:
    interface_session_id: "session-id"
    acknowledgement_required: true
  signature_or_authentication_ref: "verification-reference"
```

The schema is conceptual. Production implementations must define exact types, units, authentication, and validation.

### 2.2 Robot state packet

The robot returns a structured summary:

```yaml
robot_state:
  robot_id: "robot-id"
  packet_id: "unique-id"
  timestamp:
    event_time: "ISO-8601 timestamp"
    clock_source: "clock-id"
    uncertainty_ms: 0
  body_configuration_version: "version"
  operating_mode: "idle|observe|ready|executing|degraded|safe_stop"
  task_id: "task-id-or-null"
  body_state:
    observed: {}
    estimated: {}
    unknown: []
  resources:
    energy: {}
    thermal: {}
    pressure_or_fluid: {}
  health:
    active_faults: []
    degraded_components: []
    reflex_state: []
  uncertainty: {}
  sensor_quality: {}
  observer_version: "version"
  model_version: "version"
  memory_trace_ref: "reference"
```

The robot must distinguish observed values from estimates and unknowns. A compact status label must not conceal the underlying uncertainty.

---

## 3. Buga Bridge: interface boundary

Buga Bridge is the project’s name for the boundary that connects the human-side interface and the robot-side control architecture.

It can be implemented over wired, wireless, or local communication technologies. The chosen technology must be evaluated for range, latency, reliability, interference, security, power consumption, and failure behavior.

### 3.1 Logical components

1. **Human Interface Adapter** — converts operator input into typed intent and authorization messages.
2. **Protocol Gateway** — validates message structure, identity, version, and permissions.
3. **Time and Synchronization Service** — tracks clock quality and stale messages.
4. **State Publisher** — sends robot state and health information.
5. **Proposal Channel** — sends candidate plans, predicted outcomes, and risk explanations.
6. **Authorization Channel** — carries explicit, scoped, expiring decisions.
7. **Acknowledgement and Feedback Channel** — reports receipt, execution state, outcome, and faults.
8. **Audit Recorder** — links all messages to MemoryAtom records.

These are logical functions. They may share hardware in a prototype, but their permissions and failure modes should remain distinct.

### 3.2 Bridge responsibilities

The Bridge MUST:
- authenticate the endpoints;
- validate message schemas and protocol versions;
- reject malformed or unauthorized messages;
- identify stale, duplicated, or out-of-order messages;
- preserve message provenance;
- expose communication quality;
- report connection loss;
- avoid converting communication failure into implicit authorization.

### 3.3 What the Bridge does not do

The Bridge does not:
- decide whether a physical action is safe;
- replace the robot’s local safety controller;
- infer consent from silence;
- treat a delayed approval as current;
- turn a candidate into an authorized command;
- guarantee physical execution merely because a packet was delivered.

---

## 4. Synchronization: reference, clock, phase, and state

Synchronization is not a single property. The architecture separates four kinds.

### 4.1 Reference synchronization

Both sides must agree on:
- robot identity;
- active task;
- body configuration;
- coordinate frames;
- units;
- protocol version;
- current authorization scope.

Without shared references, identical numeric values may mean different things.

### 4.2 Clock synchronization

The system needs timestamps to determine whether state and authorization messages are fresh.

Record:
- clock source;
- estimated offset;
- uncertainty;
- last synchronization time;
- monotonic sequence or counter where supported.

If clock uncertainty exceeds the permitted threshold, time-sensitive authorization should enter `HOLD`.

### 4.3 Phase synchronization

The project may use *phase* to describe timing relationships between cyclic or periodic processes, such as gait, motor cycles, or sensor sampling.

Phase is meaningful only when the periodic signal, reference, measurement method, and uncertainty are defined. It must not be treated as a universal hidden synchronization field.

### 4.4 State synchronization

The human interface and robot must know whether they are viewing:
- the same state version;
- a newer state;
- a delayed snapshot;
- an incomplete state;
- a state from before a fault or configuration change.

Every state update should carry an identifier or sequence number. The UI should visibly mark stale data.

### 4.5 Synchronization verdict

A synchronization check can return:

- `SYNC_OK` — references, timing, and versions meet the configured requirements;
- `SYNC_DEGRADED` — communication or timing quality is reduced but a limited observation mode may remain available;
- `SYNC_HOLD` — information is too stale or inconsistent for the requested action;
- `SYNC_LOST` — the required link is unavailable.

The exact thresholds must be established experimentally for the hardware and task.

---

## 5. Proposal and authorization protocol

The human should see enough information to make a meaningful decision without being forced to interpret raw telemetry.

### 5.1 Proposal packet

```yaml
robot_proposal:
  proposal_id: "unique-id"
  task_id: "task-id"
  created_at: "ISO-8601 timestamp"
  expires_at: "ISO-8601 timestamp"
  initial_state_ref: "state-packet-id"
  candidate_transition:
    description: "bounded action description"
    target_components: []
    expected_outcome: {}
    expected_duration: {}
    resource_estimate: {}
  constraints_checked:
    physical_limits_ref: "version"
    task_scope_ref: "intent-id"
    policy_version: "version"
  shadow_audit:
    risks: []
    missing_inputs: []
    contradictions: []
    unknowns: []
  uncertainty: {}
  alternatives: []
  requested_authority: "operator-approval"
  model_version: "version"
```

### 5.2 Operator display

A proposal display SHOULD show:

- current robot mode and state freshness;
- what the robot proposes to do;
- which components will be affected;
- expected result and duration;
- resource demand;
- relevant limits;
- known hazards and uncertainty;
- what the robot cannot currently verify;
- what will cause an automatic stop;
- the exact scope and expiry of the requested approval.

Do not hide critical risk information behind a generic green status indicator.

### 5.3 Authorization packet

```yaml
authorization:
  authorization_id: "unique-id"
  operator_id: "authenticated-operator"
  proposal_id: "proposal-id"
  task_id: "task-id"
  decision: "ALLOW|DENY|HOLD"
  scope:
    permitted_transition: "proposal-reference"
    allowed_components: []
    allowed_region: "region-reference"
    constraints_ref: "approved-config-version"
  issued_at: "ISO-8601 timestamp"
  expires_at: "ISO-8601 timestamp"
  single_use: true
  authentication_ref: "signature-or-session-proof"
```

An authorization is valid only for the specified proposal, task, scope, configuration, and validity interval. If the proposal or relevant state changes materially, the old authorization must not be reused without revalidation.

### 5.4 No implied consent

Silence, loss of connection, UI inactivity, or a missing acknowledgement is not approval.

The system must never interpret:
- no response as `ALLOW`;
- a previous approval as approval for a changed proposal;
- a disconnected session as permission to continue a new task;
- a generic “connected” state as confirmation that the operator reviewed the current proposal.

---

## 6. Robot-side Gate sequence

Before execution, the robot Gate checks:

1. Is the operator authenticated and permitted for this task?
2. Does the authorization refer to this exact proposal?
3. Is the authorization current and unused where single-use is required?
4. Is the robot state sufficiently fresh?
5. Has the body configuration changed since the proposal?
6. Are the required sensors valid and calibrated?
7. Are resources within permitted limits?
8. Are local safety systems healthy?
9. Is the action within the approved task scope?
10. Has the Shadow audit identified unresolved critical risks?

Possible verdicts:

- `ALLOW` — all required checks pass.
- `HOLD` — missing, stale, uncertain, or inconsistent information requires review.
- `BLOCK` — the action violates a hard constraint or is outside authority.

A Gate verdict must include reason codes and evidence references.

### 6.1 Revalidation

Revalidate if:
- the proposal expires;
- a relevant sensor fails;
- the body configuration changes;
- the task scope changes;
- a resource limit is approached;
- a new hazard is detected;
- the communication or synchronization state degrades;
- the operator revokes authorization.

### 6.2 Gate is not a replacement for local safety

Even after `ALLOW`, local controllers continue enforcing their physical limits. The Gate grants permission to attempt a bounded transition; it does not guarantee that the environment remains unchanged.

---

## 7. Local reflexes and human authority

The distributed nervous system described in file 272 provides local protection. This document defines how those reflexes relate to the human interface.

### 7.1 Reflexes may act locally

A validated local reflex may:
- reduce motor output;
- release or reduce grip under a defined hazard policy;
- stop motion;
- isolate a faulty component;
- enter a safe mechanical state;
- report a fault when communication is available.

### 7.2 Reflexes may not expand authority

A reflex MUST NOT:
- begin an unrelated task;
- move into a new area;
- override a human denial;
- disable a safety boundary;
- interpret an emergency as permission for unrestricted action.

### 7.3 Human stop and emergency stop

The design should distinguish:

- **Task stop:** requests an orderly halt to the current task.
- **Safe-state request:** asks the robot to reach a defined safe condition.
- **Emergency stop:** invokes the independent emergency-stop mechanism according to the hardware safety design.

The emergency-stop path should not depend solely on the cloud, a remote interface, or the general-purpose AI process. Its physical implementation and reset procedure must be defined in the robot’s safety case.

---

## 8. Communication loss and degraded operation

Communication loss is a foreseeable operating condition, not an exceptional impossibility.

### 8.1 State machine

```text
DISCONNECTED
    |
    v
CONNECTING
    |
    v
AUTHENTICATED
    |
    v
SYNCHRONIZED
    |
    v
READY
    |
    v
PROPOSAL_PENDING
    |
    v
AUTHORIZED
    |
    v
EXECUTING
    |
    v
FEEDBACK_COMPLETE

Any active state may transition to:
DEGRADED → HOLD or SAFE_STOP
```

This is a logical state machine. Actual transitions depend on task risk and hardware behavior.

### 8.2 Loss during observation

If the link is lost while the robot is only observing, it may continue local sensing and logging if permitted. It must mark the remote view as unavailable and must not claim that the operator is receiving updates.

### 8.3 Loss while awaiting approval

The robot must not execute the pending proposal. The proposal may expire and require a new review after reconnection.

### 8.4 Loss during execution

The response depends on the pre-approved task policy:
- finish only a narrowly defined safe atomic action, if independently validated;
- pause or stop;
- enter a safe state;
- preserve local logs for later synchronization.

The robot must not invent a new continuation plan that exceeds the authorized scope.

### 8.5 Reconnection

On reconnection:
1. authenticate endpoints again as required;
2. compare protocol and configuration versions;
3. synchronize clocks and state references;
4. exchange fault and event summaries;
5. identify gaps and delayed messages;
6. invalidate stale proposals and authorizations;
7. require fresh review before consequential continuation.

---

## 9. Feedback: confirm what happened

The robot should report execution in distinct stages:

- `RECEIVED` — message arrived;
- `VALIDATED` — message passed protocol checks;
- `AUTHORIZED` — Gate accepted the scoped authorization;
- `STARTED` — action began;
- `INTERVENED` — a reflex or safety monitor changed the action;
- `COMPLETED` — controller reports completion;
- `VERIFIED` — measured evidence supports the reported outcome;
- `FAILED` — action did not complete as intended;
- `UNKNOWN` — available evidence cannot establish the outcome.

`COMPLETED` and `VERIFIED` are not interchangeable.

### 9.1 Feedback packet

```yaml
execution_feedback:
  feedback_id: "unique-id"
  proposal_id: "proposal-id"
  authorization_id: "authorization-id"
  action_id: "action-id"
  timestamp: "ISO-8601 timestamp"
  status: "RECEIVED|VALIDATED|AUTHORIZED|STARTED|INTERVENED|COMPLETED|VERIFIED|FAILED|UNKNOWN"
  actual_state_ref: "state-packet-id"
  deviations: []
  reflex_events: []
  faults: []
  resource_actuals: {}
  uncertainty: {}
  memory_atom_refs: []
```

### 9.2 Outcome explanation

The interface should explain:
- intended result;
- measured result;
- difference from prediction;
- any reflex intervention;
- unresolved uncertainty;
- whether another approval is required.

This closes the feedback loop without pretending that the system has perfect knowledge.

---

## 10. Human factors and interface design

A technically correct protocol can still fail if the human interface encourages misunderstanding.

### 10.1 Show state freshness

Display:
- timestamp;
- age of the displayed state;
- connection quality;
- synchronization verdict;
- missing sensor indicators.

### 10.2 Separate status from authority

A robot can be:
- connected but not synchronized;
- synchronized but not ready;
- ready but not authorized;
- authorized but blocked by a local safety condition;
- executing but not yet verified.

Do not collapse these states into a single “online” indicator.

### 10.3 Explain uncertainty

Use plain language and identify the source:
- “position estimate uncertain because sensor B is degraded”;
- “load estimate is outside the validated range”;
- “camera data is delayed”;
- “robot cannot verify the object is clear”.

Avoid vague statements such as “AI confidence is 83%” without defining what that number means.

### 10.4 Prevent accidental approval

Consequential approval should require a deliberate action and show the exact scope. The interface should make denial and `HOLD` available without penalty or hidden friction.

### 10.5 Accessibility and workload

The interface SHOULD:
- use clear text and consistent terms;
- avoid relying on color alone;
- provide audible or tactile alerts where appropriate;
- distinguish urgent safety alerts from routine updates;
- support a concise summary with access to detailed evidence;
- avoid flooding the operator with raw telemetry.

---

## 11. Security and trust boundary

The Buga Bridge is a control boundary and must be treated as security-sensitive.

### 11.1 Threats

Consider:
- impersonated operator;
- replayed authorization;
- altered or injected messages;
- compromised endpoint;
- stale but validly signed message;
- denial of service;
- protocol downgrade;
- stolen session;
- corrupted clock;
- malicious or accidental configuration change.

### 11.2 Controls

Use appropriate combinations of:
- strong endpoint and operator authentication;
- message integrity and authenticity;
- replay protection and sequence numbers;
- short-lived, scoped authorization;
- least-privilege permissions;
- secure key storage;
- protocol version checks;
- audit logging;
- secure update and recovery processes.

Encryption protects confidentiality but does not by itself establish that a command is safe or authorized.

### 11.3 Revocation

The operator or authorized safety mechanism must be able to revoke an authorization. Revocation should be recorded and propagated. If the robot cannot confirm receipt, the interface must report that uncertainty rather than claiming the action was stopped.

---

## 12. Memory and audit integration

All significant Bridge events should link to the MemoryAtom system in file 275.

Record:
- intent received;
- state packet published;
- proposal created;
- Shadow findings;
- operator decision;
- Gate verdict;
- action start and completion;
- reflex intervention;
- communication loss and reconnection;
- measured outcome;
- authorization revocation.

### 12.1 Trace chain

`Intent ID → State Packet ID → Proposal ID → Authorization ID → Gate Verdict ID → Action ID → Feedback ID → MemoryAtom IDs`

The chain should support reconstruction of:
- what the operator saw;
- which proposal was reviewed;
- what scope was authorized;
- which policy and model versions were active;
- what the robot actually did;
- what evidence verified the outcome.

### 12.2 Missing records

If an event cannot be recorded, the system must mark the audit gap. It must not fabricate a record after the fact as though it were captured at the event time.

A later reconstruction must be labeled as a reconstruction and identify its evidence sources.

---

## 13. Prototype implementation

Start with a small, non-hazardous robot or one-joint test rig.

### 13.1 Minimal setup

- one robot controller;
- one human interface;
- authenticated communication;
- a state packet with timestamp and quality;
- one bounded proposal type;
- explicit approval and denial;
- a local stop mechanism;
- execution feedback;
- append-only event logging.

### 13.2 Test A — Basic handshake

Verify:
- endpoint identity;
- protocol compatibility;
- message integrity;
- acknowledgement;
- sequence ordering;
- rejection of malformed packets.

### 13.3 Test B — Stale authorization

Send an authorization after its expiry or after the proposal has changed.

Expected result: reject or `HOLD`; do not execute.

### 13.4 Test C — Replay attempt

Replay a previously valid authorization.

Expected result: detect duplicate or expired authorization and reject it.

### 13.5 Test D — State mismatch

Change the body configuration or relevant state after the proposal is created.

Expected result: invalidate or revalidate the proposal before action.

### 13.6 Test E — Communication loss

Disconnect the interface:
- while observing;
- while waiting for approval;
- during a bounded test action.

Verify the defined behavior for each state and confirm that no missing response becomes approval.

### 13.7 Test F — Reflex intervention

Trigger a safe, controlled local limit event.

Verify that:
- the local reflex acts within its approved envelope;
- the action is reported;
- the human interface distinguishes intervention from normal completion;
- the event is recorded.

### 13.8 Test G — Reconnection

Restore communication and verify:
- fresh authentication;
- clock and state resynchronization;
- stale authorization invalidation;
- event-gap reporting;
- fresh approval before consequential continuation.

---

## 14. Validation metrics

| Metric | Meaning |
|---|---|
| Message integrity failure detection | Ability to reject altered messages |
| Replay rejection rate | Ability to reject reused authorization |
| Stale-message rejection | Ability to reject outdated state or approval |
| Synchronization error | Measured clock/reference mismatch |
| State freshness | Age of state at decision time |
| Authorization trace completeness | Share of consequential actions linked to valid authority |
| Feedback completeness | Share of actions with a final status and evidence |
| Communication-loss response time | Time to enter the defined degraded or safe behavior |
| Revocation propagation time | Time from revocation to confirmed handling |
| False authorization rate | Unauthorized action accepted by the Gate |
| False completion rate | Completion reported without supporting evidence |
| Operator comprehension | Ability to correctly understand state, scope, and risk |

A false authorization is a critical failure, not a metric to trade casually against speed or convenience.

---

## 15. Failure modes and countermeasures

| Failure mode | Risk | Countermeasure |
|---|---|---|
| Silence treated as approval | Unauthorized action | Explicit authorization only |
| Stale state shown as current | Wrong human decision | Timestamp and freshness indicator |
| Replayed approval | Duplicate action | Nonces, sequence IDs, expiry, single-use policy |
| Proposal changes after approval | Scope mismatch | Bind authorization to proposal and state |
| Clock uncertainty ignored | Expired approval accepted | Clock-quality check |
| Connection mistaken for synchronization | Invalid state assumptions | Separate connection and sync states |
| Local reflex hidden from operator | Misleading outcome | Explicit intervention feedback |
| Completion mistaken for verification | False success claim | Separate status values |
| Bridge failure disables local safety | Unsafe physical state | Independent local safety path |
| Reconnection resumes old task automatically | Scope drift | Invalidate stale authorization |
| Operator overload | Missed risk | Prioritized, explainable summaries |
| Audit gap concealed | Unreconstructable event | Explicit gap records |

---

## 16. Integration with the wider architecture

### 16.1 File 270 — Core Architecture

The Bridge connects the operator/authority layer to the robot’s cognitive and physical layers. It must preserve the boundary between navigation and authorization.

### 16.2 File 271 — Field Body

State packets report organ health and resource conditions. Resource measurements and physical limits remain local safety inputs.

### 16.3 File 272 — Distributed Nervous System

Local reflexes remain available even when the Bridge is unavailable. The Bridge receives reflex reports but is not in the critical local reflex loop.

### 16.4 File 273 — Robot Brain

The Navigator creates predictions and proposals. It cannot convert them into human approval.

### 16.5 File 274 — Body State Observer

The Bridge transports state estimates with source, calibration, timestamp, and uncertainty. It must not strip provenance when summarizing.

### 16.6 File 275 — Recursive Memory

Intent, proposal, authorization, action, feedback, and outcome are linked through MemoryAtom records.

---

## 17. Open questions

1. Which wired or wireless protocol meets the first prototype’s safety and timing needs?
2. What is the required synchronization tolerance for each action class?
3. Which actions may continue briefly after link loss, if any?
4. Which safe state is appropriate for each body configuration?
5. How should authorization be represented for multi-step tasks?
6. When does a state change invalidate an existing approval?
7. How is operator identity established and revoked?
8. How should multiple operators or supervisors resolve conflicting decisions?
9. What minimum information must appear on the approval screen?
10. How should the Bridge behave when robot state is internally contradictory?
11. Which events require a physical emergency-stop path rather than a software stop?
12. What evidence is required to claim that a completed action was verified?

Until these are answered and tested, the relevant implementation claims remain `PROPOSED` or `HOLD`.

---

## 18. Invariants

1. The human remains the authority for consequential mission-level authorization.
2. The AI Navigator proposes; it does not own the commit.
3. The robot Gate checks scope, freshness, policy, and safety.
4. Silence and communication loss never imply approval.
5. Authorization is scoped, time-limited, and linked to a specific proposal.
6. A material state or configuration change requires revalidation.
7. Local reflexes protect within bounded authority and do not expand the mission.
8. Local safety does not depend solely on the Bridge.
9. Connection, synchronization, readiness, authorization, execution, and verification are distinct states.
10. A delivered command is not proof of physical completion.
11. A controller-reported completion is not necessarily a verified outcome.
12. Every consequential transition must be traceable to its authority and evidence.

---

## 19. Handoff to files 277–279

### 277 — Consciousness Hypothesis and Biological Comparison

Use the architecture’s distinctions between sensing, state estimation, self-modeling, memory, prediction, and authority. Compare biological nervous systems only where the comparison is operationally meaningful. Do not infer subjective experience from functional organization.

### 278 — Experiments, Simulation and Validation

Convert the Bridge protocol into testable scenarios: stale authorization, replay, communication loss, synchronization error, reflex intervention, and operator comprehension.

### 279 — Integration Map and Source Traceability

Map all message types, authority paths, data dependencies, model versions, safety boundaries, and unresolved implementation choices across files 270–278.

---

## Final architecture statement

Buga Bridge is not simply a communication cable or a remote-control channel. It is a defined boundary for exchanging state, proposals, scoped authorization, and verified feedback.

The intended relationship is:

`Human = Gate Operator`

`AI = Navigator`

`Robot Gate = Policy and authorization validator`

`Local Controllers = Bounded physical execution and protection`

`Buga Bridge = Authenticated, synchronized, traceable interface`

The human authorizes the bounded transition. The robot reports what it knows, what it does not know, what it proposes, and what actually happened. The physical safety system remains active throughout.
