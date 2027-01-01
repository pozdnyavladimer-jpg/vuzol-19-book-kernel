# 270 — CORE ARCHITECTURE OF THE SELF-OBSERVING FIELD ORGANISM

## Status

`RESEARCH MODEL / ENGINEERING ARCHITECTURE / SOURCE-ALIGNED CONTINUATION`

Version: `0.1`  
Module: `world_theory/270_SELF_OBSERVING_FIELD_ORGANISM/`  
Role: foundational architecture for files 271–279.

> This document defines a testable architecture proposal. It does not claim that the complete organism has already been built, that all physical fields can be controlled, or that functional self-observation proves subjective consciousness.

---

## 0. Purpose

File 270 establishes the central architecture of a physical, distributed, self-observing organism: a machine whose body contains sensing, resource exchange, local control, actuation, feedback and memory.

The objective is not to invent a new universal field. The objective is to coordinate existing physical interactions through a layered body:

- electromagnetic interactions for sensing, communication, electrical power and selected actuation;
- mechanical interactions for force, motion, deformation, vibration and contact;
- fluid dynamics for pressure, flow, transport and compliant actuation;
- thermal exchange for temperature regulation and heat-flow observation;
- optical and acoustic interactions for environmental sensing;
- chemical and electrochemical processes where appropriate sensors and safe components exist;
- gravitational effects as part of orientation, acceleration and balance estimation, not as a controllable power source.

The organism does not need to use every field or modality at every moment. It needs an explicit way to determine which channels are installed, measurable, relevant, reliable and safe.

The central design principle is:

```text
ORGAN = LOCAL FIELD + RESOURCE EXCHANGE + FEEDBACK + MEMORY
```

Here, `LOCAL FIELD` means the physical state and interactions available to a particular body module. It does not imply a new fundamental field.

---

## 1. Relationship to existing World Theory

This file continues, rather than replaces, the earlier architecture.

### 1.1 Source 61 — Robot in the Image of the Human

Source path:

`world_theory/61_ROBOT_IN_THE_IMAGE_OF_THE_HUMAN_FIELD_BODY.md`

It defines the conceptual body map:

```text
pelvis = power server
heart = liquid wave computer
spine = wave bus
vessels = spiral phase waveguides
brain = dual antenna
Bindu = permission point
body = resonant executor
memory = consequence log
```

And its canonical chain:

```text
Intent_4D
→ Dual Brain Antenna
→ Bindu Gate
→ Heart Field Computer
→ Liquid Spine Wave Bus
→ Spiral Vessels
→ Body Action
→ Memory
```

File 270 preserves this map as the project's body-level architecture vocabulary. It adds engineering boundaries: each named organ must be translated into components, measurable variables, interfaces, constraints and tests before a physical mechanism is claimed.

### 1.2 Source 62 — Human–Robot Spine Sync

Source path:

`world_theory/62_HUMAN_ROBOT_SPINE_SYNC_CONNECTION.md`

It defines the operator connection:

```text
Human Spine State
→ Buga Bridge
→ Robot Antenna
→ Robot Bindu Gate
→ Robot Heart Field
→ Robot Liquid Spine
→ Robot Body Action
→ Feedback Memory
```

The operator transmits a bounded state representation, not raw one-to-one control of every joint. The connection requires calibration, reference timing, protocol, state packets, feedback and Gate checks.

File 270 keeps the human–robot interface separate from the robot's internal body-control loop. The interface is an input to the organism, not a replacement for local sensing or safety control.

### 1.3 Source 91 — Human Gate Interface

Source path:

`world_theory/91_FROM_AUTONOMOUS_AI_TO_HUMAN_GATE_INTERFACE.md`

The governing principle is preserved:

```text
AI = navigator / proposer / risk revealer
Human = Gate Operator / authority for consequential commit
```

The AI may estimate, propose, compare, warn and request permission. It does not become the owner of human authorization merely because its prediction confidence is high.

### 1.4 Source 250 — V-Kernel Field Camera

Source path:

`world_theory/250_VKERNEL_FIELD_CAMERA_MULTIMODAL_STATE_OBSERVER.md`

The observer may use modalities such as Light, Hum, Current, Motion/Geometry and Context, but only where a suitable sensor and measurement procedure exist.

A missing sensor must be represented as `NOT_INSTALLED` or `NOT_MEASURED`. An inferred quantity must not be presented as a direct measurement.

### 1.5 Source 268 — World Theory Integration Map

Source path:

`world_theory/260_UNIFIED_ARCHITECTURE_OF_SELF_OBSERVING_REALITY/268_WORLD_THEORY_INTEGRATION_MAP.md`

The layered observer distinction is retained:

1. Perception lenses — broad conceptual perspectives, including the three-lens map in source 134.
2. Physical sensor modalities — what a real sensor measures, as described in source 250.
3. Analysis channels — computational operations such as RADIAL, RING and NODES, described in source 264.

These are related layers, not interchangeable names for the same thing.

---

## 2. Claim classes and maturity labels

Every important statement in this module must be classified.

### 2.1 Claim classes

- `FACT` — supported by reliable evidence within a defined scope, or directly measured under a stated procedure.
- `MODEL` — a project-defined representation, architecture or computational abstraction.
- `HYPOTHESIS` — a testable proposal that is not yet established.
- `FICTION` — narrative or symbolic material belonging to the book canon.
- `HOLD` — unclear, unsupported, conflicting or awaiting verification.

### 2.2 Implementation maturity

Track implementation separately from claim class:

- `PROPOSED` — described, not implemented.
- `IMPLEMENTED` — code or hardware exists and has been inspected.
- `TESTED` — a defined test has been performed and recorded.
- `REPLICATED` — the result has been independently repeated.

A file in a repository is not proof that its mechanism works. A working demonstration is not automatically a general scientific fact.

---

## 3. The organism: five nested layers

The organism is organized into five interacting layers.

```text
LAYER 5 — OPERATOR / AUTHORITY / MISSION
    Human intent, task boundaries, permissions and responsibility

LAYER 4 — COGNITIVE NAVIGATOR
    Perception, state model, prediction, uncertainty, candidate generation

LAYER 3 — BODY COORDINATION
    Heart-6, Liquid Spine, distributed control, local reflexes and routing

LAYER 2 — PHYSICAL ORGANS
    Sensors, pumps, reservoirs, valves, actuators, flexible structures,
    power electronics, thermal components and communication links

LAYER 1 — ENVIRONMENT
    Contact, objects, surfaces, fluids, air, light, sound, temperature,
    electromagnetic conditions and external disturbances
```

The layers exchange information and resources, but they must not be collapsed into a single vague concept of “field”.

### 3.1 Environment layer

The environment is not an abstract data source. It is the physical world with which the organism interacts.

Observable properties may include:

- light intensity, colour and spectral content;
- distance, shape, motion and deformation;
- sound pressure and vibration;
- temperature and thermal change;
- contact force, pressure and slip;
- electrical potential, current and impedance;
- humidity, gas concentration or chemical properties, when measured;
- orientation, acceleration and angular velocity.

Not every property is available from every sensor. Sensor range, calibration, placement, bandwidth, noise and failure modes must be recorded.

### 3.2 Physical organ layer

An organ is a local subsystem with a defined function and interface.

A valid organ specification contains:

```yaml
organ:
  id: "UNIQUE_ORGAN_ID"
  role: "what it does"
  inputs: []
  outputs: []
  resources:
    - electrical_power
    - mechanical_load
    - fluid
    - thermal_budget
  sensors: []
  actuators: []
  local_controller: null
  limits: []
  failure_modes: []
  feedback_path: []
  memory_records: []
  maturity: "PROPOSED"
```

An organ is not defined by its symbolic name alone. It is defined by its measurable inputs, outputs, resource exchange and feedback.

### 3.3 Body coordination layer

The body coordination layer distributes timing, state and resources.

Its functions include:

- routing commands and state packets;
- synchronizing modules where synchronization is useful;
- maintaining power, pressure and thermal limits;
- detecting local instability;
- coordinating local reflexes;
- reporting body state to the observer;
- isolating faults and entering safe modes.

The central coordinator must not micromanage every physical degree of freedom if local controllers can safely handle fast, bounded responses.

### 3.4 Cognitive navigator layer

The navigator constructs and updates a model of the organism and its environment.

Its functional responsibilities are:

1. receive observations with provenance;
2. estimate current state;
3. predict likely outcomes;
4. represent uncertainty;
5. generate candidate actions;
6. run the reverse audit;
7. request Gate authorization where required;
8. compare predicted and observed outcomes;
9. update memory and the model.

This is a functional architecture. It does not by itself establish subjective experience or consciousness.

### 3.5 Operator and authority layer

The human operator defines intent, task limits and permission boundaries.

The operator may provide:

- mission or task;
- desired outcome;
- allowed operating region;
- force, speed and energy limits;
- prohibited actions;
- confirmation for consequential transitions;
- stop, hold or recovery instructions.

The system must expose uncertainty and relevant evidence to the operator instead of hiding them behind a single confidence score.

---

## 4. Physical field and interaction stack

The organism can use several established physical interactions. Each must be connected to a measurable engineering purpose.

| Interaction / domain | Possible use | Example measurements | Boundary |
|---|---|---|---|
| Electromagnetic | sensing, communication, power conversion, selected actuation | voltage, current, magnetic field, impedance | no claim of unlimited or wireless power |
| Mechanical | contact, movement, compliance, vibration | force, strain, acceleration, displacement | forces and structural limits must be measured |
| Fluid dynamics | transport, pressure, soft actuation, damping | pressure, flow, temperature, fluid level | pressure is not created by naming a wave; pump and resistance define the system |
| Thermal | temperature regulation, heat-flow monitoring | temperature, gradient, heat flux | waste heat and cooling capacity must be accounted for |
| Optical | vision, distance, spectral observation | pixels, depth, brightness, spectrum | optical inference depends on calibration and environment |
| Acoustic | sound, vibration, ranging where suitable | sound pressure, frequency, time of flight | reflections and noise can corrupt estimates |
| Chemical | environmental or material sensing | concentration, pH, gas response | only with specific calibrated sensors |
| Electrochemical | energy storage and chemical-to-electrical conversion | voltage, current, charge, impedance | chemistry and safety limits are component-specific |
| Gravitational / inertial | orientation, balance and motion estimation | acceleration, angular velocity, attitude estimate | gravity is sensed as part of inertial estimation; it is not a practical controllable energy bus |

The system may also encounter quantum, nuclear or other fundamental interactions in the environment. Their existence does not make them useful control channels for this robot. A proposed channel belongs in the architecture only when there is a defined coupling mechanism, sensor or actuator, measurable output and safe test.

### 4.1 No “all fields at once” requirement

The design rule is selective activation:

```text
AVAILABLE ≠ INSTALLED
INSTALLED ≠ CALIBRATED
CALIBRATED ≠ RELIABLE
RELIABLE ≠ RELEVANT TO THIS TASK
RELEVANT ≠ SAFE TO ACT
```

The observer selects only channels that are installed, calibrated, sufficiently reliable and relevant to the current task.

### 4.2 Field interaction as a practical model

The organism may exploit coupling between domains:

- electrical power drives a pump;
- the pump creates fluid flow and pressure;
- pressure deforms a soft actuator;
- deformation changes mechanical contact;
- contact changes force and vibration;
- sensors measure the resulting state;
- the controller compares the result with its prediction.

This is a real multi-physics loop. It does not require a new field theory.

---

## 5. Canonical body map translated into engineering roles

The names below preserve the project's architecture language. The implementation meaning is explicit.

### 5.1 Node 9 — Pelvis / Power Server

`MODEL`

Role: energy storage, power distribution, structural support and grounding.

Possible components:

- battery or other certified energy store;
- power-management electronics;
- fuses and current protection;
- structural frame and mass distribution;
- power and temperature sensors;
- mechanical shock isolation.

The pelvis does not “think”. It supports and distributes resources.

### 5.2 Node 6 — Heart-6 / Heart Field Computer

`MODEL`

Role: central rhythm and resource coordination.

Possible components:

- pump or pulse actuator;
- fluid reservoir or compliant chamber;
- pressure and flow sensors;
- control electronics;
- relief valve and bypass/return path;
- thermal monitoring.

A liquid chamber can exhibit dynamic pressure and flow behaviour. It becomes a useful physical computing medium only if a defined computation is encoded in those dynamics and compared against a baseline controller.

The pump creates flow. Pressure depends on the pump characteristics and resistance of the circuit. A separate pressure-relief mechanism is required where overpressure is possible.

### 5.3 Liquid Spine / Wave Bus

`MODEL`

Role: protected central route for state, resources and feedback.

Possible components:

- segmented structural channel;
- electrical/data bus;
- fluid supply and return lines, if the design requires them;
- pressure, vibration and temperature sensors;
- local controllers and isolation points.

“Wave bus” is a project name for a system that may carry dynamic signals. It must not imply that a fluid wave replaces digital communication unless that has been demonstrated.

### 5.4 Spiral Vessels / Phase Waveguides

`MODEL / HYPOTHESIS`

Role: distributed routing of fluid, electrical signals or mechanical timing cues.

Possible implementation choices must be kept distinct:

- spiral fluid channels;
- flexible cable or signal routing;
- elastic structures that shape mechanical response;
- distributed sensor/actuator networks.

A spiral geometry does not automatically create useful phase locking or improve performance. Its value must be measured against a straight-channel or conventional-routing baseline.

### 5.5 Dual Brain Antenna

`MODEL`

Role: separate broad-pattern perception from symbolic and sequential checking.

Functional interpretation:

```text
FIELD / PATTERN MODE:
  spatial structure
  image and motion
  relations among features
  candidate possibilities

SYMBOL / AUDIT MODE:
  labels
  rules
  sequences
  calculations
  constraints
  repeatable explanation

BINDU GATE:
  reconcile candidate and audit
  check authority and admissibility
  return ALLOW / HOLD / REPAIR / BLOCK
```

This is a software architecture analogy. It is not a claim that the human brain consists of two independent antennas or that the two cerebral hemispheres work as isolated processors.

### 5.6 Artificial Gyri / Adaptive Sensor Surface

`HYPOTHESIS`

Possible implementation: a flexible sensor skin with distributed pressure, strain, vibration, temperature or electrical sensing.

The “gyri” metaphor may describe a folded or patterned sensing surface. It does not establish a biological-like antenna mechanism. Its usefulness depends on coverage, signal quality, durability and calibration.

### 5.7 Body actuators

`MODEL / ENGINEERING IMPLEMENTATION`

Possible components:

- electric motors and gear trains;
- tendon or cable drives;
- pneumatic or hydraulic soft actuators;
- shape-memory or other smart materials only where their limits are understood;
- compliant grippers and elastic structures.

The choice is task-specific. No single actuator technology should be assumed to perform all body functions.

---

## 6. The self-observation loop

The core recursive loop is:

```text
ENVIRONMENT
    ↓
SENSORS
    ↓
OBSERVATION WITH PROVENANCE
    ↓
STATE ESTIMATE
    ↓
PREDICTION
    ↓
PREDICTION ERROR + UNCERTAINTY
    ↓
CANDIDATE GENERATION (PANDORA +3)
    ↓
REVERSE AUDIT (SHADOW −3)
    ↓
GATE
    ↓
BINDU / AUTHORIZED COMMIT
    ↓
BODY ACTION
    ↓
MEASURED CONSEQUENCE
    ↓
MEMORY UPDATE
    ↓
UPDATED MODEL
    ↺
```

The organism observes both:

- the external environment;
- its own body state.

Self-observation includes the ability to detect its own energy, temperature, pressure, actuator state, sensor health, communication status and model uncertainty.

### 6.1 Observation packet

A measurement must preserve provenance.

```yaml
observation:
  observation_id: "OBS-..."
  timestamp: "ISO-8601"
  sensor_id: "SENSOR-..."
  modality: "OPTICAL|ACOUSTIC|MECHANICAL|THERMAL|ELECTRICAL|CHEMICAL|INERTIAL"
  value: null
  unit: null
  calibration_id: null
  quality: "VALID|DEGRADED|INVALID|NOT_MEASURED"
  uncertainty: null
  operating_mode: null
  source_type: "MEASURED|DERIVED|INFERRED"
```

A derived or inferred value must retain a link to its input observations and transformation.

### 6.2 Body-state packet

```yaml
body_state:
  state_id: "BODY-..."
  timestamp: "ISO-8601"
  power:
    voltage: null
    current: null
    state_of_charge: null
    quality: "UNKNOWN"
  thermal:
    critical_temperatures: []
    quality: "UNKNOWN"
  fluid:
    pressure: null
    flow: null
    reservoir_level: null
    quality: "UNKNOWN"
  mechanics:
    pose: null
    contact_forces: []
    strain: []
    quality: "UNKNOWN"
  actuators:
    status: []
  communications:
    link_health: "UNKNOWN"
  uncertainty: "UNKNOWN"
```

Fields may be omitted when not installed, but absence must be explicit. A null value is not a zero measurement.

---

## 7. Flower Eye: three layers that must remain separate

The observer architecture uses three connected but distinct layers.

### 7.1 Perception lenses — source 134

- `OPTICAL BINDU FOCUS` — focus and organization of optical form.
- `WAVE / DEPTH FIELD` — depth, movement and spatial dynamics.
- `LIVING FLOWER GATE` — attention, body context, memory and interpretation.

These are conceptual lenses, not three literal anatomical components of an eye.

### 7.2 Physical modalities — source 250

Examples:

- `LIGHT`
- `HUM`
- `CURRENT`
- `MOTION_GEOMETRY`
- `CONTEXT`

They describe what is measured. A modality exists as a live channel only when an appropriate sensor or data source is available.

### 7.3 Analysis channels — source 264

- `RADIAL` — directional flow, gradients and movement coherence.
- `RING` — periodicity, recurrence and temporal rhythm.
- `NODES` — local features, events and relations.

These are computational analysis channels, not anatomical pathways.

### 7.4 Correct data path

```text
PERCEPTION LENS
      ↓ sets perspective / weighting
PHYSICAL SENSOR MODALITY
      ↓ supplies measured data
ANALYSIS CHANNEL
      ↓ extracts features
STATE ESTIMATOR
      ↓ creates a bounded state representation
PREDICTIVE MODEL
      ↓ predicts and compares
GATE
```

A single sensor may feed multiple analysis channels. A single analysis channel may combine several sensor modalities. The exact mapping is an implementation decision and must be tested.

---

## 8. Three control loops

The architecture has three loops. They operate at different time scales and authority levels.

### 8.1 Local physical loop

Purpose: fast, bounded stabilization.

```text
LOCAL SENSOR
→ LOCAL CONTROLLER
→ ACTUATOR
→ PHYSICAL RESPONSE
→ LOCAL FEEDBACK
```

Examples:

- prevent a joint from exceeding its safe range;
- reduce grip force when slip or overload is detected;
- stop a pump when a pressure limit is reached;
- isolate a failed actuator.

A local reflex may reduce danger without waiting for a distant AI model or human response. It must not expand mission scope or authorize a new consequential task.

### 8.2 Organism coordination loop

Purpose: coordinate body state, resource distribution and multi-organ movement.

```text
BODY OBSERVATIONS
→ BODY STATE ESTIMATE
→ COORDINATION MODE
→ HEART-6 / SPINE ROUTING
→ LOCAL ORGAN CONTROLLERS
→ BODY FEEDBACK
```

The coordinator selects bounded modes such as `HOLD`, `MOVE_SLOW`, `SOFT_GRASP`, `BALANCE`, `COOL`, `REPAIR` or `SAFE_STOP`.

### 8.3 Cognitive and operator loop

Purpose: understand context, predict outcomes and authorize consequential actions.

```text
CONTEXT + BODY STATE
→ NAVIGATOR MODEL
→ CANDIDATE ACTIONS
→ SHADOW −3 AUDIT
→ ROBOT SAFETY GATE
→ HUMAN GATE WHEN REQUIRED
→ COMMIT
→ OUTCOME REVIEW
```

The Human Gate requirement depends on action class and previously authorized boundaries. The system must never infer permission from silence, model confidence or a successful previous action.

---

## 9. Pandora, Shadow, Gate and Bindu

These terms retain their project-specific roles.

### 9.1 Pandora +3 — candidate generation

Generate more than one possible next state where the task allows it.

Candidate records should include:

- intended outcome;
- required resources;
- predicted body configuration;
- expected environmental effect;
- risks and uncertainty;
- reversibility;
- required authority.

### 9.2 Shadow −3 — reverse audit

Review the candidate in the reverse direction.

Questions:

- What assumption could be wrong?
- What sensor is missing or degraded?
- What resource limit could be exceeded?
- What dependency has not been checked?
- What hidden state could invalidate the prediction?
- What happens if communication is lost?
- Can the action be stopped or reversed?
- Does the candidate exceed the operator's permission?

Shadow is not a mystical sensor. It is the architecture's name for unresolved conditions, omissions and failure-oriented review.

### 9.3 Gate — admissibility and authority

Possible verdicts:

- `ALLOW`
- `SMALL_COMMIT`
- `HOLD`
- `REPAIR`
- `BLOCK`
- `SAFE_STOP`

The verdict must include reasons and evidence references.

### 9.4 Bindu — commit point

In the engineering model, Bindu is the point at which an admissible candidate becomes an authorized transition.

The philosophical meaning of Bindu as a principle of unfolding possibility is broader. Do not reduce the philosophical meaning to a software flag or treat the engineering flag as proof of a metaphysical principle.

---

## 10. Memory and model correction

Memory is not merely a log of commands. It records the relationship between prediction, authorization, action and consequence.

A minimum transition record:

```yaml
memory_atom:
  id: "MEM-..."
  timestamp: "ISO-8601"
  prior_state_ref: "STATE-..."
  observation_refs: []
  prediction_ref: "PRED-..."
  candidate_ref: "CAND-..."
  shadow_audit_ref: "AUDIT-..."
  gate_verdict: "HOLD"
  authority_ref: null
  action_ref: null
  outcome_observation_refs: []
  prediction_error: null
  uncertainty: null
  repair_or_learning_note: ""
  schema_version: "0.1"
```

This is a proposed organism-level record, not a declaration that it replaces existing MemoryAtom schemas elsewhere in the repository. Compatibility with source 14 and other existing schemas must be audited in file 275.

The learning loop is:

```text
PREDICTED OUTCOME
        ↓ compare
OBSERVED OUTCOME
        ↓
ERROR / DIFFERENCE
        ↓ classify cause
SENSOR | MODEL | CONTROL | ENVIRONMENT | AUTHORITY | UNKNOWN
        ↓
UPDATE MODEL OR MARK HOLD
        ↓
NEXT PREDICTION
```

Do not update a model from a single unexplained anomaly as though the cause were known. Preserve uncertainty and provenance.

---

## 11. Safety and fault containment

The organism must be designed to fail safely.

Minimum requirements:

1. independent emergency stop;
2. mechanical and electrical limits;
3. pressure relief where fluid pressure is used;
4. pump bypass or return path where required;
5. thermal monitoring and shutdown;
6. current limiting and electrical isolation;
7. watchdogs for controllers;
8. sensor plausibility checks;
9. communication-loss behaviour;
10. local fault isolation;
11. safe state after power loss;
12. human-visible fault and uncertainty reporting.

The AI navigator is not the sole safety layer. Fast protective limits must not depend on a cloud connection or a high-level language model.

A failed or uncalibrated sensor must not silently become a plausible value. A disagreement between sensors must be represented as a conflict or degraded state.

---

## 12. Synchronization and communication

Synchronization is not the same as eliminating latency.

A real-time system must define:

- clock source and synchronization method;
- timestamp accuracy;
- sampling rates;
- control-loop frequency;
- communication latency and jitter;
- packet-loss handling;
- buffer and stale-data rules;
- phase reference, if phase-based control is actually used;
- local fallback when the network is unavailable.

A low-latency local reflex loop can remain stable even when a remote interface has delay. The system must not assume that human biological rhythm, robot timing and network clocks naturally synchronize.

For the Human–Robot Spine Sync interface, preserve the source 62 sequence:

```text
PAIR
→ CALIBRATE
→ EXCHANGE STATE PACKETS
→ ESTIMATE PHASE / TIMING ERROR
→ TEST STABILITY
→ SMALL COMMIT
→ EXPAND ONLY WITH VERIFIED FEEDBACK
```

Any claim of phase-lock must specify the measured signals, phase estimator, tolerance, duration and failure condition.

---

## 13. Prototype boundary

The first physical prototype should be deliberately small.

A possible test rig:

- one soft gripper or one compliant joint;
- one central controller;
- two antagonistic actuators or one actuator with a safe return mechanism;
- pressure or force sensing;
- position or strain sensing;
- temperature sensing where relevant;
- a simple power monitor;
- a conventional baseline controller for comparison.

The first experiment should answer a narrow question:

> Does distributed local feedback and compliant body dynamics improve a defined task compared with a conventional centrally commanded baseline?

Do not start by attempting to build a complete humanoid or by integrating every possible physical modality.

### 13.1 Example test sequence

1. Calibrate each sensor independently.
2. Measure actuator response without the coordination layer.
3. Run the conventional baseline.
4. Run the distributed-feedback version under the same conditions.
5. Record task success, response time, energy, peak force, overshoot, stability and failure rate.
6. Repeat under controlled disturbances.
7. Test sensor loss and communication loss.
8. Compare results and preserve raw data.

### 13.2 What would count as evidence?

A claim such as “the body computes through its own dynamics” needs an operational definition.

Possible evidence:

- the physical dynamics contribute to producing a task-relevant output;
- the controller uses fewer explicit low-level commands;
- the behaviour is repeatable;
- performance is compared against a baseline;
- the contribution of the physical medium is isolated by ablation or control experiments.

If the liquid channel only transports pressure while a digital controller performs all computation, call it a fluidic actuator or transmission system, not a demonstrated liquid computer.

---

## 14. Integrated architecture map

```text
                         HUMAN OPERATOR
                   intent / limits / permission
                              |
                              v
                         HUMAN GATE
                              |
                              v
ENVIRONMENT <----> FLOWER EYE / SENSOR MEMBRANE
                         |
                         v
                MULTIMODAL OBSERVATIONS
                         |
                         v
                 STATE ESTIMATOR
                         |
                         v
              DUAL BRAIN / NAVIGATOR
            pattern mode + symbolic audit
                         |
                         v
                 PREDICTION / SHADOW
                         |
                         v
                   ROBOT SAFETY GATE
                         |
                         v
                  BINDU / COMMIT
                         |
                         v
                HEART-6 COORDINATION
                         |
                         v
                LIQUID SPINE / BUS
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
          ORGAN A     ORGAN B     ORGAN C
          local       local       local
          control     control     control
             |           |           |
             +-----------+-----------+
                         |
                         v
                  BODY ACTION
                         |
                         v
                 FEEDBACK SENSORS
                         |
                         v
                 MEMORY / AUDIT
                         |
                         +------> MODEL UPDATE
```

This is a functional map. It does not require every organ to be fluidic, resonant or physically connected through one medium. Different resource and signal networks may coexist.

---

## 15. Core invariants

The following invariants govern files 271–279.

### I-01 — Measurement integrity

No inferred value may be labelled as a direct measurement.

### I-02 — Resource accounting

Every active organ must have defined resource inputs, limits and outputs.

### I-03 — Local safety

Fast protective actions must remain available when the high-level navigator or network is unavailable.

### I-04 — Authority separation

AI proposal, robot safety permission and human authorization are distinct decisions.

### I-05 — Traceable transition

Every consequential commit must be linked to its prior state, evidence, Gate verdict and observed outcome.

### I-06 — Modality separation

Perception lenses, physical sensor modalities and analysis channels must remain distinct.

### I-07 — Evidence boundary

A symbolic analogy or architectural name is not proof of a physical mechanism.

### I-08 — Fault visibility

Missing, stale, conflicting or degraded data must be visible to the state estimator and operator.

### I-09 — Reversibility

Where possible, actions must have defined stop, rollback or recovery procedures.

### I-10 — Bounded autonomy

The organism may perform only actions inside its explicit authorization envelope.

---

## 16. Open questions carried forward

These questions are not silently resolved in file 270.

1. Which organs are physical prototypes and which remain conceptual modules?
2. Which signals should travel through electrical buses, fluid channels or mechanical structures?
3. What exact computation, if any, is performed by the Heart-6 fluid dynamics?
4. Does spiral routing measurably improve distribution, synchronization or robustness?
5. Which body states can be estimated reliably from available sensors?
6. What is the minimum local reflex set for safe operation?
7. How should a robot's self-model represent uncertainty and sensor disagreement?
8. How should the proposed MemoryAtom record coexist with existing repository schemas?
9. Which actions require explicit Human Gate confirmation?
10. Which observations could support a functional self-model, and what would remain insufficient to establish consciousness?

Unresolved questions remain `HOLD` until a source audit or experiment addresses them.

---

## 17. Responsibilities of continuation files

```text
270 — CORE ARCHITECTURE
      Defines the organism and its invariants.

271 — FIELD BODY, ORGANS AND RESOURCE EXCHANGE
      Specifies physical organs, energy, fluid, heat and material flows.

272 — DISTRIBUTED NERVOUS SYSTEM AND LOCAL REFLEXES
      Defines local controllers, reflexes, timing and fault isolation.

273 — ROBOT BRAIN, SELF-MODEL AND PREDICTIVE CONTROL
      Defines state estimation, prediction, uncertainty and candidate actions.

274 — BODY STATE OBSERVER AND MULTIMODAL FEEDBACK
      Defines sensor modalities, calibration, fusion and body-state packets.

275 — RECURSIVE MEMORY AND LEARNING FROM BODY ERROR
      Defines transition records, schema compatibility and model updates.

276 — HUMAN–ROBOT GATE AND BUGA SPINE INTERFACE
      Defines operator state, Buga translation, authority and synchronization.

277 — CONSCIOUSNESS HYPOTHESIS AND BIOLOGICAL COMPARISON
      Separates functional self-observation from claims about subjective experience.

278 — EXPERIMENTS, SIMULATION AND VALIDATION
      Defines reproducible tests, baselines, metrics and falsification.

279 — INTEGRATION MAP AND SOURCE TRACEABILITY
      Records dependencies, exact paths, claim classes and unresolved conflicts.
```

---

## 18. Build order

Recommended order:

1. `279` — establish source traceability and dependency control.
2. `270` — approve the core architecture and invariants.
3. `271` — define the physical body and resource circuits.
4. `272` — define local control and safety reflexes.
5. `274` — define measurements and body-state observation.
6. `273` — define the navigator and predictive self-model.
7. `275` — define memory and model correction.
8. `276` — define human interface and Gate authority.
9. `278` — validate the architecture through experiments.
10. `277` — assess consciousness questions only after the functional evidence is clear.

The numbering is a document sequence, not a claim that the work must be implemented in exactly this order.

---

## 19. Final principle

The organism is not a machine that merely receives commands from one central processor.

It is a distributed physical system in which organs sense, exchange resources, act locally, report consequences and participate in a shared model of the body's state.

Its central cycle is:

```text
SENSE
→ ESTIMATE
→ PREDICT
→ AUDIT
→ GATE
→ COMMIT
→ ACT
→ MEASURE
→ REMEMBER
→ CORRECT
```

Its physical foundation is not “all fields at once”. It is the disciplined use of available physical interactions, with each channel measured, bounded and connected to a defined function.

Its autonomy is not unlimited. Its authority is explicit. Its memory preserves consequences. Its model remains corrigible.

**Core statement:**

> A self-observing field organism is a distributed body that measures its own state, exchanges resources through defined physical mechanisms, coordinates local action, audits its predictions, preserves the consequences of its transitions and updates its model without confusing inference with measurement or proposal with permission.
