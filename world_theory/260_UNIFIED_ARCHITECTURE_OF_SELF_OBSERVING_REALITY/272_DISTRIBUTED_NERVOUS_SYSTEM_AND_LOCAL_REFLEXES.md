# 272 — DISTRIBUTED NERVOUS SYSTEM AND LOCAL REFLEXES

**Series:** Self-Observing Field Organism  
**Role in the series:** Engineering architecture for distributed sensing, local control, reflex safety, and coordination  
**Status:** `PROPOSED`  
**Claim discipline:** `MODEL` unless a mechanism is implemented and experimentally verified

---

## 0. Document contract

This document defines the proposed distributed control network of the organism. The phrase **nervous system** is an engineering analogy: it refers to sensors, communication links, local controllers, coordination logic, and safety reflexes. It does not claim that a robot has a biological nervous system or subjective experience.

The design must preserve the architecture established in files 270 and 271:

- the physical body consists of organs and resource networks;
- each organ has local state, resource exchange, feedback, and memory;
- the Liquid Spine / Wave Bus is a coordination concept, not a claim that all physical and information channels are one medium;
- the cognitive Navigator proposes and predicts;
- the Human Gate Operator retains authority over consequential actions;
- local safety reflexes may reduce immediate danger within predefined bounds, but cannot expand mission scope or grant new authority.

### 0.1 Core principle

> Fast protection belongs close to the physical mechanism. Global coordination belongs to the organism. Mission authority belongs to the Gate.

This separation reduces dependence on a distant controller for immediate protective action while preventing local controllers from becoming independent mission planners.

### 0.2 Maturity labels

Use the following labels in implementation and test reports:

- `PROPOSED` — specified but not implemented.
- `IMPLEMENTED` — present in code or hardware.
- `TESTED` — passed a documented test under stated conditions.
- `REPLICATED` — independently repeated with comparable results.
- `HOLD` — not permitted to advance until a named uncertainty or fault is resolved.

Do not describe a proposed reflex as an existing capability.

---

## 1. Purpose and scope

The distributed nervous system answers six engineering questions:

1. How does each organ observe its own physical state?
2. Which decisions must be made locally, without waiting for the central system?
3. How do local controllers exchange state and coordinate actions?
4. What happens when a sensor, actuator, communication link, or controller fails?
5. How are local protective actions bounded so they do not become unauthorized mission actions?
6. How are observations, reflexes, faults, and outcomes recorded for later learning?

This document specifies control architecture and contracts. It does not specify final hardware, exact control frequencies, safety thresholds, or actuator-specific gains. Those values require component data, hazard analysis, stability analysis, and experiments.

### 1.1 In scope

- sensor nodes and signal conditioning;
- local reflex controllers;
- organ-level controllers;
- body coordination;
- communication and watchdog mechanisms;
- bounded autonomy and command arbitration;
- fault containment and safe recovery;
- event logging and validation.

### 1.2 Out of scope

- claims of biological equivalence;
- claims of consciousness or subjective awareness;
- unverified claims about electromagnetic, acoustic, fluid, or other fields acting as a universal control channel;
- unrestricted autonomous mission execution;
- final numerical timing or force limits without hardware evidence.

---

## 2. Architecture overview

The network is hierarchical but not dependent on a single central processor for every protective response.

```text
                 HUMAN GATE OPERATOR
                         |
                 Authority / Buga Bridge
                         |
                 COGNITIVE NAVIGATOR
              prediction / planning / audit
                         |
                  BODY COORDINATOR
              priorities / resource budgets
                         |
              LIQUID SPINE / WAVE BUS
          state packets / events / coordination
              /          |           \
       ORGAN CTRL    ORGAN CTRL    ORGAN CTRL
           |             |             |
       LOCAL REFLEX  LOCAL REFLEX  LOCAL REFLEX
           |             |             |
       SENSOR NODES  SENSOR NODES  SENSOR NODES
           |             |             |
       ACTUATORS     ACTUATORS     ACTUATORS
```

The diagram represents logical responsibility, not necessarily separate physical processors. A prototype may place several functions on one microcontroller, provided their authority and failure boundaries remain explicit.

### 2.1 Seven logical layers

| Layer | Responsibility | Must not do |
|---|---|---|
| Sensor node | Measure and report a physical quantity | Invent missing measurements |
| Local reflex controller | Apply bounded protective response | Authorize a new mission |
| Organ controller | Coordinate one organ's actuators and resources | Override global safety limits |
| Spine communication | Transport timestamped state and events | Treat stale data as current |
| Body coordinator | Resolve cross-organ priorities and budgets | Hide local faults |
| Cognitive Navigator | Predict, propose, audit, and explain | Own the final human authorization |
| Human Gate | Authorize consequential scope and transitions | Depend on an unverified sensor claim |

### 2.2 Local-first protection

A local reflex must remain capable of entering its defined protective state when the global network is delayed or unavailable. For example, a joint controller should be able to stop or limit a dangerous movement using its local sensor inputs and configured bounds.

The local reflex must not continue an unrelated task simply because it has entered a protective mode. Its permitted action is limited to reducing the identified hazard and preserving a safe state.

---

## 3. Sensor nodes

A sensor node converts a physical observation into a typed, time-stamped measurement.

### 3.1 Sensor-node contract

Every measurement should include, where applicable:

- `sensor_id` — stable identifier;
- `organ_id` — organ or body region;
- `quantity` — force, position, pressure, temperature, current, light, sound level, flow, or another defined quantity;
- `value` — measured value;
- `unit` — explicit unit;
- `timestamp` — time of acquisition;
- `sequence_id` — monotonically increasing sample or event identifier;
- `quality` — validity or quality state;
- `uncertainty` — known measurement uncertainty or an explicit unknown marker;
- `calibration_id` — calibration record/version;
- `source_status` — normal, degraded, disconnected, saturated, or faulted.

Do not combine unlike quantities into an unlabeled scalar. A pressure reading, motor current, and acoustic amplitude are not interchangeable merely because each can be represented by a number.

### 3.2 Measurement quality states

Recommended states:

- `VALID` — measurement is within the declared operating and quality limits;
- `DEGRADED` — measurement exists but quality is reduced;
- `STALE` — measurement is older than the allowed age for its use;
- `INVALID` — measurement failed validation;
- `MISSING` — no measurement received;
- `SATURATED` — sensor output reached its range limit;
- `CALIBRATION_DUE` — calibration validity has expired or is unknown.

A controller must not silently reinterpret `MISSING`, `STALE`, or `INVALID` as zero.

### 3.3 Sensor disagreement

When redundant sensors disagree:

1. preserve both raw observations;
2. check timestamps and calibration status;
3. evaluate whether the sensors measure the same physical quantity and location;
4. estimate whether the difference is within declared uncertainty;
5. enter a conservative mode if the conflict affects safety;
6. record the disagreement for audit.

Do not average measurements automatically when their physical meanings, calibration, or time bases differ.

---

## 4. Local reflex controllers

A **local reflex** is a bounded control response triggered by a validated local condition. It is intended to protect the mechanism, nearby objects, or the system's safe operating envelope.

A reflex is not a general-purpose autonomous agent.

### 4.1 Reflex contract

Each reflex must define:

| Field | Required meaning |
|---|---|
| `reflex_id` | Stable identifier |
| `trigger` | Exact condition that activates the reflex |
| `input_sources` | Sensors and signals used |
| `validity_rule` | Required quality, freshness, and calibration |
| `protective_action` | Allowed response |
| `action_bounds` | Maximum permitted force, speed, duration, or other limits |
| `priority` | Relative priority among reflexes |
| `release_condition` | Evidence required to leave the protective state |
| `timeout` | Maximum duration before escalation or hold |
| `fallback` | Action if required inputs or actuator feedback are unavailable |
| `event_record` | Information written to memory |

A reflex without a release condition can remain latched indefinitely. A reflex without action bounds can become a new hazard. Both omissions must block deployment.

### 4.2 Reflex examples

The examples below are design patterns, not claims that the hardware already supports them.

#### A. Joint overtravel

- **Trigger:** measured position approaches or crosses a validated mechanical limit.
- **Action:** reduce commanded motion, stop, or move toward a safe position if that movement is independently known to be safe.
- **Bounds:** joint-specific travel and speed limits.
- **Release:** position is inside the permitted region and sensor validity is restored.
- **Fallback:** hold or safe-stop if position feedback is unavailable.

#### B. Grip slip

- **Trigger:** a validated combination of tactile, force, or motion observations indicates object slip.
- **Action:** make a small bounded grip correction if object and actuator limits permit.
- **Bounds:** maximum grip force and correction duration.
- **Release:** slip signal clears and grip is stable.
- **Fallback:** hold the current safe grip or release only if retaining the object is more hazardous and the release path is safe.

#### C. Grip overforce

- **Trigger:** measured force exceeds the configured limit or rises beyond an allowed rate.
- **Action:** reduce force or stop closing.
- **Bounds:** force and rate limits.
- **Release:** force returns to the permitted range and the controller verifies sensor validity.
- **Fallback:** stop actuator output if force feedback is not trustworthy.

#### D. Overpressure

- **Trigger:** pressure exceeds a component-specific limit.
- **Action:** stop the pressure source and activate the independent relief path where the physical design provides one.
- **Bounds:** relief hardware must be rated for the circuit.
- **Release:** pressure is below the restart threshold and the cause has been assessed.
- **Fallback:** isolate the affected circuit and enter `SAFE_STOP` or `FAULT`.

Software is not a substitute for a physical pressure-relief device where one is required by the hazard analysis.

#### E. Overheating

- **Trigger:** temperature or temperature-rise rate exceeds the validated envelope.
- **Action:** reduce load, stop the heat-generating actuator, or isolate the affected organ.
- **Bounds:** component-specific temperature limits and cooling constraints.
- **Release:** temperature returns to a validated restart range.
- **Fallback:** remain in hold or safe-stop if temperature sensing is unavailable.

#### F. Motor stall

- **Trigger:** current, position, and motion observations indicate that the motor is energized but not moving as expected.
- **Action:** stop or reduce drive and report a jam.
- **Bounds:** current and detection-duration limits established for the motor and driver.
- **Release:** obstruction is removed and a controlled test confirms movement.
- **Fallback:** isolate the motor.

#### G. Sensor failure

- **Trigger:** invalid, stale, saturated, disconnected, or contradictory safety-critical measurement.
- **Action:** disable actions that depend on that measurement; switch to a validated redundant source only if one exists.
- **Bounds:** no inferred replacement value without a documented estimator and uncertainty.
- **Release:** sensor health and calibration are verified.
- **Fallback:** hold or safe-stop.

#### H. Communication loss

- **Trigger:** heartbeat or packet freshness exceeds the configured timeout.
- **Action:** local controller maintains its safe bounded state; it must not assume that the missing coordinator still approves new movement.
- **Bounds:** local policy and actuator limits.
- **Release:** link is restored, state is reconciled, and command ownership is re-established.
- **Fallback:** safe-stop if local stability cannot be maintained.

---

## 5. Reflex priority and arbitration

Protective actions can conflict. For example, a joint may need to stop while a body coordinator requests movement to rebalance the organism.

### 5.1 Priority order

A proposed priority order is:

1. `EMERGENCY_PROTECTION` — prevent immediate physical harm or uncontrolled energy release.
2. `LOCAL_SAFETY_LIMIT` — enforce local mechanical, thermal, electrical, or fluid limits.
3. `FAULT_CONTAINMENT` — isolate a failing component and preserve unaffected functions.
4. `STABILITY_CONTROL` — maintain balance or a stable configuration within safe bounds.
5. `TASK_EXECUTION` — carry out an authorized task.
6. `OPTIMIZATION` — improve speed, energy use, or efficiency.

A lower-priority command cannot cancel a higher-priority protective state.

### 5.2 Conflict resolution

When two controllers request incompatible actions:

- identify the resources and actuators involved;
- compare the requests against the priority order;
- choose the action that preserves the safer admissible state;
- prevent simultaneous ownership of the same actuator;
- report the conflict to the body coordinator;
- log the winning and rejected requests.

If no safe resolution is established, enter `HOLD` or `SAFE_STOP`. Do not resolve uncertainty by selecting the most ambitious action.

### 5.3 Authority boundary

A local controller may:

- stop an actuator;
- reduce force, speed, pressure, or power;
- isolate a faulty organ;
- maintain a predefined stable state;
- request human review.

A local controller may not:

- expand the mission;
- select a new target;
- change the task objective;
- grant itself additional permissions;
- bypass a Human Gate decision;
- reinterpret a protective reflex as authorization for a new action.

---

## 6. Reflex state machine

A common state model makes local controllers easier to inspect and test. Individual organs may use a smaller state machine if the mapping is documented.

```text
NORMAL
  |
  | early warning
  v
WATCH
  |
  | limit approached or risk confirmed
  v
LIMIT
  |
  | safe operation cannot be guaranteed
  v
HOLD
  |
  | immediate stop or isolation required
  v
SAFE_STOP
  |
  | fault detected / recovery required
  v
FAULT
  |
  | verified recovery procedure
  v
RECOVERY
  |
  | checks pass
  v
NORMAL
```

### 6.1 State definitions

- `NORMAL` — normal bounded operation.
- `WATCH` — risk is rising; increase observation or reduce optional activity.
- `LIMIT` — enforce a configured operating limit.
- `HOLD` — suspend the relevant action while preserving a safe state.
- `SAFE_STOP` — stop or isolate the affected actuator or organ according to the safety design.
- `FAULT` — a fault is latched; normal task execution is blocked.
- `RECOVERY` — controlled verification and restart procedure.

### 6.2 Transition rules

Every transition must have:

- a named trigger;
- validated input requirements;
- a timestamp;
- an originating controller;
- an action taken;
- a release or escalation rule.

Recovery must not be triggered solely by the disappearance of an alarm. The underlying condition must be checked. Safety-critical faults may require human confirmation before restart.

---

## 7. Local control timing

The local controller must respond within the physical dynamics and safety requirements of its mechanism.

No universal sampling frequency is specified here. The correct rate depends on:

- actuator response and bandwidth;
- sensor bandwidth and latency;
- mechanical compliance and inertia;
- fluid or thermal time constants;
- controller computation time;
- communication delay and jitter;
- stability margins;
- the maximum acceptable detection and stopping time.

### 7.1 Timing design procedure

For each controlled mechanism:

1. characterize the plant and actuator;
2. measure sensor latency and noise;
3. define the hazard and maximum allowable response time;
4. select a sampling and control rate with justified margin;
5. analyze stability and worst-case timing;
6. test under load and fault conditions;
7. document the validated operating envelope.

A rate chosen because it is a convenient round number is not a safety argument.

### 7.2 Separate control from telemetry

High-rate local control should not depend on sending every sample to a remote or central processor. Local controllers can publish summaries, state changes, and selected measurements while retaining the data needed for immediate control.

Telemetry loss must not disable a local safety reflex.

---

## 8. Communication network and Liquid Spine

The Liquid Spine / Wave Bus is the project's name for the body coordination network. It must be implemented as explicit, typed channels. It is not one undifferentiated physical medium.

### 8.1 Separate channel classes

Keep these channels distinct:

1. **Information channel** — commands, state packets, events, timestamps.
2. **Electrical power channel** — energy delivery and power monitoring.
3. **Fluid channel** — pressure, flow, valves, reservoirs, and leakage.
4. **Mechanical load path** — forces, torques, structural loads, and motion.
5. **Thermal path** — heat generation, conduction, and cooling.

A shared physical assembly may contain several channel types, but their interfaces and failure modes must remain separately specified.

### 8.2 Packet classes

Recommended message classes:

- `STATE` — current organ state;
- `EVENT` — discrete change or reflex activation;
- `COMMAND` — bounded request from an authorized controller;
- `ACK` — receipt and acceptance status;
- `HEARTBEAT` — controller and link health;
- `FAULT` — fault declaration;
- `RESOURCE` — power, pressure, flow, or thermal budget;
- `GATE_REQUEST` — request for authorization;
- `GATE_VERDICT` — allow, hold, reject, or request more evidence.

### 8.3 Packet envelope

A packet should contain:

```json
{
  "schema_version": "1.0",
  "message_id": "unique-message-id",
  "message_type": "STATE",
  "source_id": "organ-controller-id",
  "destination_id": "body-coordinator-id",
  "timestamp": "monotonic-or-synchronized-time",
  "sequence_id": 1042,
  "valid_until": "expiry-time",
  "quality": "VALID",
  "payload": {},
  "authority_scope": "declared-scope",
  "correlation_id": "related-request-or-event-id"
}
```

The example is a schema illustration, not a complete transport protocol. Actual encoding, clock synchronization, authentication, and replay protection must be selected for the platform.

### 8.4 Freshness and ordering

- Reject or quarantine packets outside their freshness window.
- Detect duplicate and out-of-order sequence identifiers.
- Do not treat arrival time as acquisition time.
- Define behavior for clock drift and loss of synchronization.
- Preserve the last known state as historical data, not as a current measurement.
- Require acknowledgements for commands whose acceptance matters.
- Distinguish packet receipt from command execution.

### 8.5 Heartbeat and watchdog

A heartbeat indicates that a controller or communication path is functioning. It does not prove that its sensor data is correct or its actuator is healthy.

A watchdog should detect:

- missing heartbeat;
- missed deadlines;
- stalled control task;
- repeated invalid packets;
- controller reset;
- unexpected command ownership.

On watchdog activation, the local controller follows its documented fallback. It must not wait indefinitely for a central response.

### 8.6 Latency and jitter

Measure both average and worst-case latency. Record jitter and packet loss. A system that performs well on average may still fail when a rare delay coincides with a critical movement.

The required limits must be derived from the controlled mechanism and hazard analysis.

---

## 9. Organ controllers and body coordination

### 9.1 Organ controller responsibilities

Each organ controller:

- maintains its organ's local state estimate;
- supervises local actuators;
- enforces organ resource budgets;
- receives bounded commands;
- checks command validity and authority;
- coordinates local reflexes;
- reports faults and resource status;
- records actions and outcomes.

### 9.2 Body coordinator responsibilities

The body coordinator:

- combines organ state reports;
- detects cross-organ conflicts;
- allocates shared resources within approved budgets;
- selects admissible body-level configurations;
- tracks degraded organs;
- requests a new plan when the current one is no longer safe;
- sends a Gate request when a consequential scope change is needed.

The body coordinator must not hide local uncertainty behind a single confidence score. Important sensor disagreements and component faults remain visible.

### 9.3 Command ownership

Every actuator command must have one active owner at a time.

A command lease should specify:

- owner ID;
- actuator or resource scope;
- allowed command range;
- start and expiry;
- priority;
- revocation condition;
- authorizing policy or Gate verdict.

If a lease expires, the actuator returns to its configured safe behavior. A controller must not silently inherit an expired lease.

### 9.4 Avoiding command loops

Distributed controllers can create oscillations if each reacts to the other's corrections. To reduce this risk:

- assign clear control responsibilities;
- define which controller owns each variable;
- separate fast local stabilization from slower body coordination;
- use explicit rate and authority limits;
- include hysteresis where appropriate;
- test coupled organs together, not only in isolation.

---

## 10. Human Gate and Buga Bridge

The Buga Bridge carries state and authorization context between the human operator and the robot organism.

### 10.1 What the operator should receive

A Gate request should present:

- current body state;
- relevant sensor evidence and quality;
- proposed transition;
- predicted consequences;
- known risks and uncertainty;
- active reflexes and faults;
- resource impact;
- the exact permission being requested.

A vague request such as “continue” is insufficient when the underlying action or scope is consequential.

### 10.2 What the operator authorizes

The Gate verdict should be scoped to a specific action, resource, target, and validity period where applicable.

Suggested verdicts:

- `ALLOW` — the specified action is permitted within the stated scope;
- `HOLD` — wait for more evidence or a safer state;
- `REJECT` — the proposed transition is not permitted;
- `REVIEW` — human assessment is required;
- `EXPIRED` — authorization is no longer valid.

### 10.3 Local safety does not wait for mission approval

A local controller can stop an unsafe movement before a human responds. This is protective control, not mission authority.

After a reflex activates, the system should report the event and request further authorization if the next step would change the task, target, or operational scope.

### 10.4 Human response loss

If the operator connection is lost:

- do not infer approval;
- do not begin a new consequential action;
- maintain or enter the predefined safe state;
- preserve the event and pending request;
- reconcile state and authorization after reconnection.

---

## 11. Fault containment and graceful degradation

The organism should not fail as one indivisible block when a single organ becomes unavailable.

### 11.1 Fault domains

Define fault domains for:

- each sensor;
- each actuator and driver;
- each organ controller;
- each communication segment;
- power distribution;
- fluid distribution;
- body coordinator;
- operator interface.

A fault in one domain should be contained where possible.

### 11.2 Degradation policy

For every organ, document:

- which functions remain safe when one sensor fails;
- which functions require redundant sensing;
- what happens when an actuator jams;
- whether the organ can be isolated;
- which other organs depend on it;
- what body configurations remain admissible;
- when the entire organism must stop.

Graceful degradation is not permission to continue at any cost. If safe operation cannot be demonstrated, the correct state is `HOLD`, `SAFE_STOP`, or `FAULT`.

### 11.3 Independent protection

Where hazards justify it, use independent hardware protection such as:

- emergency stop circuits;
- fuses and current limits;
- mechanical travel stops;
- pressure relief devices;
- thermal cutoffs;
- isolation valves;
- power disconnects.

A software controller can fail. Critical protection should not depend exclusively on the same processor, sensor, or power path whose failure it is intended to mitigate.

---

## 12. Memory and event traceability

Every reflex and significant coordination event should produce a traceable record. This connects the nervous-system layer to the MemoryAtom concept.

### 12.1 Reflex event record

```json
{
  "event_type": "LOCAL_REFLEX",
  "event_id": "unique-event-id",
  "timestamp": "event-time",
  "organ_id": "joint-or-organ-id",
  "reflex_id": "joint-overtravel",
  "state_before": "NORMAL",
  "trigger_observations": [
    {
      "sensor_id": "position-sensor",
      "value": 0,
      "unit": "declared-unit",
      "quality": "VALID",
      "timestamp": "sample-time"
    }
  ],
  "state_after": "LIMIT",
  "action": "bounded-stop-or-limit",
  "authority": "local-safety-policy",
  "reason": "validated-protective-trigger",
  "outcome": "pending-or-observed",
  "uncertainty": "declared-uncertainty",
  "related_gate_request": null
}
```

Values are placeholders. Real records must use actual measurements, units, timestamps, and identifiers.

### 12.2 What memory must preserve

- observations and their provenance;
- measurement quality and uncertainty;
- predicted state;
- reflex trigger;
- selected action and its bounds;
- state transition;
- authority source;
- rejected or conflicting commands;
- observed outcome;
- prediction error;
- recovery result;
- learning note and software/hardware version.

### 12.3 Learning boundary

A reflex controller may update diagnostic estimates only under a controlled learning policy. It must not autonomously widen safety limits because previous events appeared harmless.

Safety limits require an explicit engineering change, review, and validation.

---

## 13. Simulation and validation plan

Validate the local controller before integrating the full organism. Then test interactions among multiple organs.

### 13.1 Minimum simulation scenarios

1. normal movement inside the operating envelope;
2. gradual approach to a joint limit;
3. sudden overforce;
4. grip slip and grip overforce;
5. pressure rise and simulated leak;
6. thermal rise;
7. motor stall;
8. sensor disconnection;
9. sensor saturation;
10. conflicting redundant sensors;
11. delayed and reordered packets;
12. complete communication loss;
13. body coordinator restart;
14. conflicting organ commands;
15. operator connection loss;
16. recovery after a latched fault.

### 13.2 Hardware-in-the-loop progression

Recommended progression:

1. software simulation;
2. controller with simulated sensors and actuators;
3. real sensors with actuator disabled or mechanically isolated;
4. low-energy actuator test;
5. single-organ test;
6. coupled-organ test;
7. integrated body test under a restricted operating envelope.

Each stage needs an exit criterion. Do not move to a more energetic stage merely because the previous stage ran once without an obvious fault.

### 13.3 Metrics

| Metric | What it measures |
|---|---|
| Detection latency | Time from physical condition to validated detection |
| Reflex response latency | Time from trigger to protective action |
| Stopping distance / overshoot | How far motion continues after the stop request |
| Peak force or pressure | Whether the protective action remains within limits |
| False-trigger rate | Unnecessary reflex activations |
| Missed-trigger rate | Hazard conditions not detected |
| Packet loss | Missing communication messages |
| Worst-case latency | Maximum observed communication delay under test |
| Jitter | Variation in message or control timing |
| Recovery time | Time to reach a verified safe operating state |
| Fault containment | Whether a fault remains within its intended domain |
| Resource cost | Energy, heat, or fluid use of the reflex |
| Trace completeness | Whether the event can be reconstructed from records |

A good average result does not compensate for an unacceptable worst-case safety result.

---

## 14. Prototype recommendation

The first practical prototype should be deliberately small.

### 14.1 Suggested test article

A single compliant joint or gripper can demonstrate the architecture without requiring a complete humanoid body.

Possible elements:

- one actuator with a documented driver;
- position feedback;
- force or torque sensing where relevant;
- temperature sensing where relevant;
- a local microcontroller;
- a bounded local reflex;
- a separate supervisory controller;
- an emergency stop or independent power isolation;
- event logging.

### 14.2 First reflex set

Start with only a few well-defined reflexes:

1. travel-limit protection;
2. overforce protection;
3. motor-stall detection;
4. sensor-failure response;
5. communication-loss fallback.

Do not add complex reflex behavior until these are measurable and repeatable.

### 14.3 Baseline comparison

Compare the distributed design against a conventional single-controller implementation using the same hardware and test conditions.

Measure:

- response latency;
- overshoot;
- stability;
- fault behavior;
- recovery;
- energy use;
- implementation complexity.

The distributed architecture should be retained only where experiments demonstrate a meaningful benefit or a necessary safety property.

---

## 15. Safety checklist

Before a reflex is enabled on physical hardware, verify:

- [ ] Trigger is measurable and unambiguous.
- [ ] Sensor source, unit, calibration, and freshness are defined.
- [ ] Measurement uncertainty is considered.
- [ ] Action is bounded in magnitude and duration.
- [ ] Release and escalation conditions are defined.
- [ ] Missing or contradictory data has a safe response.
- [ ] The reflex cannot expand mission authority.
- [ ] Command ownership is explicit.
- [ ] Watchdog and communication-loss behavior are tested.
- [ ] Independent hardware protection is provided where required.
- [ ] Event records preserve evidence and outcome.
- [ ] Tests include worst-case and fault conditions.
- [ ] Recovery requires verification, not merely alarm disappearance.
- [ ] Version and configuration are recorded.

If any safety-critical item is unresolved, mark the relevant capability `HOLD`.

---

## 16. Open engineering questions

The following questions require hardware or implementation decisions:

1. Which controller platform is assigned to each organ?
2. Which sensors are safety-critical and which are diagnostic only?
3. What is the clock and timestamp strategy?
4. Which communication protocol supports the required reliability and timing?
5. What are the actuator-specific safe states?
6. Which protections must be independent hardware?
7. How are command leases authenticated and revoked?
8. Which faults require human confirmation before recovery?
9. What is the minimum event record retained locally during network loss?
10. How are safety configuration changes reviewed and versioned?

Do not fill these gaps with arbitrary defaults. Record them as open decisions and resolve them through component selection and testing.

---

## 17. Integration with the Flower transition model

The nervous-system layer can be represented using the project's transition vocabulary:

```text
OBSERVATION
    |
    v
FLOWER — map the current state and candidate transitions
    |
    v
PANDORA +3 — generate bounded response candidates
    |
    v
SHADOW -3 — audit omissions, risks, and unknowns
    |
    v
LOCAL REFLEX GATE — check local safety contract
    |
    +---- protective action within approved bounds
    |
    v
BODY COORDINATOR — reconcile organ-level state
    |
    v
HUMAN GATE — authorize consequential scope changes
    |
    v
BINDU — commit the permitted transition
    |
    v
MEMORYATOM — record evidence, action, and outcome
```

This is a conceptual mapping. A reflex's local safety check is not identical to the Human Gate. It can authorize only the predefined protective action delegated to it by the system's safety design.

### 17.1 Color and state interpretation

If the project's color map is used:

- `RED` can indicate pressure, risk, anomaly, or a protective trigger;
- `ORANGE` can indicate active movement or transition;
- other colors must retain their separately defined meanings.

Color is a compressed display representation, not a substitute for the underlying measurement, unit, uncertainty, or fault record.

---

## 18. Invariants

The following invariants must hold across implementations:

1. Local safety does not depend on uninterrupted global communication.
2. Missing data is never silently treated as a valid zero.
3. A heartbeat does not prove sensor or actuator correctness.
4. A lower-priority command cannot cancel a higher-priority safety state.
5. Each actuator has one active command owner at a time.
6. A local reflex can reduce risk but cannot expand mission scope.
7. Recovery requires verification of the underlying condition.
8. Safety limits cannot be widened by unreviewed online learning.
9. Information, power, fluid, mechanical, and thermal paths remain separately specified.
10. Every consequential reflex and fault is traceable.
11. The Navigator proposes; the Gate Operator retains consequential authorization.
12. Unknown or unvalidated behavior is marked `HOLD`, not described as capability.

---

## 19. Handoff to files 273–279

This file establishes how the organism senses and protects itself locally while coordinating across organs.

The next documents should build on these contracts:

- **273 — ROBOT BRAIN, SELF-MODEL AND PREDICTIVE CONTROL:** how the Navigator builds a body-state model, predicts transitions, represents uncertainty, and avoids confusing prediction with observation.
- **274 — BODY STATE OBSERVER AND MULTIMODAL FEEDBACK:** how sensor modalities are calibrated, fused, and converted into a traceable body-state estimate.
- **275 — RECURSIVE MEMORY AND LEARNING FROM BODY ERROR:** how prediction errors and outcomes update memory without silently changing safety limits.
- **276 — HUMAN–ROBOT GATE AND BUGA SPINE INTERFACE:** how operator state, robot state, timing, and authorization are exchanged.
- **277 — CONSCIOUSNESS HYPOTHESIS AND BIOLOGICAL COMPARISON:** how functional self-observation is compared with biology without claiming subjective consciousness.
- **278 — EXPERIMENTS, SIMULATION AND VALIDATION:** how the architecture is falsified, measured, and compared with baselines.
- **279 — INTEGRATION MAP AND SOURCE TRACEABILITY:** how all components, interfaces, versions, and evidence are connected.

---

## 20. Final definition

**The Distributed Nervous System is a network of sensor nodes, local reflex controllers, organ controllers, and coordination links that observes and regulates the physical organism through bounded, traceable actions.**

Its defining property is not biological resemblance. It is the separation of fast local protection, body-level coordination, predictive navigation, and human authorization.

**Local reflex protects. Organ controller coordinates. Navigator predicts. Human Gate authorizes. Memory records.**
