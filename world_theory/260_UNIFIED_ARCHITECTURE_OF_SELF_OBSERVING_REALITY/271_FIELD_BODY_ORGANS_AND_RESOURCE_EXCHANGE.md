# 271 — FIELD BODY, ORGANS AND RESOURCE EXCHANGE

## Status

`RESEARCH MODEL / PHYSICAL SYSTEM SPECIFICATION / CONTINUATION OF 270`

Version: `0.1`  
Parent: `270_CORE_ARCHITECTURE_OF_THE_SELF_OBSERVING_ORGANISM.md`  
Role: define the physical body as a set of organs with explicit resources, interfaces, measurements, limits and feedback.

> This document is an engineering architecture proposal. It does not claim that a complete field organism exists as a finished device. Each organ must be implemented and validated separately before the integrated body can be claimed to work.

---

## 0. Purpose

File 271 translates the organism map from file 270 into a physical body plan.

The key question is:

**What does each organ receive, transform, store, transmit, measure and return?**

The body is not a single undifferentiated “field”. It is a collection of coupled physical subsystems:

- energy storage and distribution;
- electrical and data communication;
- fluid transport and pressure;
- mechanical structures and compliant actuation;
- thermal exchange;
- sensing and environmental interaction;
- local control and protection.

The same organ may interact with several physical domains, but each interaction must have a defined mechanism.

The governing principle remains:

```text
ORGAN = LOCAL FIELD + RESOURCE EXCHANGE + FEEDBACK + MEMORY
```

For this file, `LOCAL FIELD` means the local physical conditions around and inside an organ: electrical, magnetic, mechanical, thermal, fluidic, optical, acoustic or chemical, as applicable. It does not mean a newly discovered fundamental field.

---

## 1. Physical body as a resource network

The organism has multiple networks. They overlap spatially but must remain logically distinct.

### 1.1 Energy network

Carries usable energy from storage or an external supply to components.

Examples:

- battery to power-management unit;
- power-management unit to controller;
- controller to motor driver;
- motor driver to actuator;
- pump driver to pump;
- sensors to regulated low-voltage supply.

Energy must be accounted for in voltage, current, power, capacity, losses and temperature.

### 1.2 Information network

Carries measurements, commands, timestamps, status and fault reports.

Examples:

- sensor to local controller;
- local controller to body coordinator;
- body coordinator to navigator;
- navigator to Gate;
- Gate to actuator controller;
- feedback path from actuator and sensors to memory.

Information channels may be wired, wireless, optical or implemented through another defined medium. They require protocol, timing, integrity checks and loss handling.

### 1.3 Fluid network

Carries a working fluid when hydraulic, pneumatic, cooling or other fluidic functions are used.

A fluid circuit requires explicit definition of:

- fluid type;
- reservoir or source;
- pump or compressor;
- supply path;
- return path;
- valves;
- pressure and flow sensors;
- filters where required;
- thermal limits;
- pressure relief;
- leak containment;
- maintenance and replacement procedure.

A pump produces flow. Pressure develops from pump characteristics and circuit resistance. A pressure-relief valve is a separate protective component and must not be replaced by software alone.

### 1.4 Mechanical load network

Carries forces and moments through the frame, joints, tendons, cables, compliant elements and contact surfaces.

It requires:

- load paths;
- structural limits;
- fatigue assessment;
- joint range limits;
- mechanical stops where appropriate;
- force or strain sensing;
- a defined route for loads to return to the frame.

### 1.5 Thermal network

Carries heat from components into the body and environment.

It requires:

- temperature sensors at critical points;
- heat paths and thermal interfaces;
- cooling capacity;
- safe operating limits;
- shutdown or derating rules;
- consideration of fluid and battery temperature.

These networks must not be confused. A fluid line is not automatically a data bus. A data bus is not a power bus unless it is specifically designed to carry power. A mechanical wave is not automatically a communication protocol.

---

## 2. Organ specification template

Every organ in the body must have a specification using the same structure.

```yaml
organ:
  id: "ORGAN_ID"
  name: "Human-readable organ name"
  role: "Primary function"
  maturity: "PROPOSED"
  physical_domains: []
  inputs: []
  outputs: []
  resources:
    energy:
      source: null
      nominal_range: null
      maximum_limit: null
    fluid:
      type: null
      pressure_range: null
      flow_range: null
    thermal:
      operating_range: null
      maximum_limit: null
  sensors: []
  actuators: []
  controller:
    local: null
    supervisory: null
  interfaces: []
  failure_modes: []
  protective_actions: []
  feedback_path: []
  memory_records: []
  verification_tests: []
```

Required discipline:

- use units for every physical quantity;
- specify whether values are measured, calculated or configured;
- record the source and calibration of measurements;
- identify safe and absolute limits separately;
- define the behaviour when a sensor or communication path fails;
- never use a missing value as if it were zero.

---

## 3. Node 9 — Pelvis / Power Server

### 3.1 Role

`MODEL → ENGINEERING SUBSYSTEM`

The Pelvis is the organism's main energy and structural base. It supports the body, stores or receives energy, distributes electrical power and provides a stable mechanical reference.

It is not a cognitive organ.

### 3.2 Possible components

- battery pack or certified external power interface;
- battery-management system;
- power distribution board;
- DC/DC converters;
- fuses and current protection;
- emergency power isolation;
- voltage, current and temperature sensors;
- structural chassis and mounting points;
- vibration and impact isolation.

### 3.3 Inputs

- energy from a battery or external supply;
- charging input, where supported;
- power requests from the body coordinator;
- current and thermal feedback;
- mechanical loads from the body.

### 3.4 Outputs

- regulated electrical power;
- power availability and health state;
- mechanical support and load transfer;
- fault and shutdown signals.

### 3.5 Measurements

- battery voltage;
- current by major branch;
- estimated state of charge;
- battery and power-electronics temperature;
- isolation or fault status;
- optional mechanical strain at structural mounting points.

### 3.6 Protection

- overcurrent protection;
- undervoltage and overvoltage protection;
- thermal derating and shutdown;
- short-circuit isolation;
- safe behaviour during power loss;
- mechanical protection for energy storage.

The energy store must be selected and packaged according to its chemistry and certified safety requirements. Do not place a battery in a sealed enclosure without an appropriate thermal and fault-management design.

### 3.7 Memory record

The Pelvis reports resource history, not an interpretation of intention.

```yaml
power_event:
  id: "PWR-..."
  timestamp: "ISO-8601"
  branch_id: "BRANCH-..."
  voltage: null
  current: null
  power: null
  temperature: null
  state_of_charge: null
  event: "NORMAL|LIMIT|FAULT|ISOLATED"
  sensor_quality: "VALID|DEGRADED|INVALID"
```

---

## 4. Node 6 — Heart-6 / Heart Field Computer

### 4.1 Role

`MODEL / HYPOTHESIS TO BE TESTED`

Heart-6 coordinates rhythmic resource delivery and may host fluidic or compliant dynamics. It is the central resource organ in the project's body metaphor.

The name “Heart Field Computer” is a design concept. A pump and fluid circuit do not automatically constitute a computer. A computational role must be demonstrated by showing that the physical dynamics perform a defined transformation useful to the task.

### 4.2 Possible physical configurations

**Configuration A — Conventional fluid power**

- reservoir;
- pump;
- supply line;
- return line;
- directional or proportional valves;
- pressure sensor;
- flow sensor;
- relief valve;
- bypass or return path;
- actuator branches.

**Configuration B — Compliant fluidic dynamics**

- compliant chamber or accumulator;
- controlled inlet and outlet;
- pressure and flow measurement;
- passive damping or oscillatory response;
- bounded actuator load.

**Configuration C — Hybrid digital-fluidic coordination**

- digital controller;
- pump and valves;
- fluid circuit;
- sensors;
- software-defined control modes;
- local hardware safety limits.

Configuration C is the most straightforward first engineering route. More speculative fluidic computation can be tested later against a digital baseline.

### 4.3 Inputs

- electrical power;
- fluid from a reservoir or supply;
- demand from the body coordinator;
- pressure, flow and temperature feedback;
- actuator state and load reports.

### 4.4 Outputs

- controlled fluid flow;
- controlled pressure within a specified operating envelope;
- resource availability information;
- timing and status signals;
- safe-stop or fault signals.

### 4.5 Required separation of functions

Do not merge these components into one vague “heart” function:

| Function | Physical component |
|---|---|
| Create flow | Pump |
| Store fluid | Reservoir |
| Store pressure energy | Accumulator or compliant chamber, if required |
| Direct flow | Valve |
| Limit excess pressure | Relief valve |
| Return fluid | Return line / bypass |
| Measure pressure | Pressure sensor |
| Measure flow | Flow sensor |
| Coordinate behaviour | Controller |

A relief valve must be sized for the circuit and installed so that it can protect the relevant pressure zone. Software limits are supplementary, not a substitute for physical pressure protection.

### 4.6 Heart-6 operating states

- `IDLE` — no active delivery;
- `PRIME` — prepare the circuit under bounded conditions;
- `SUPPLY` — deliver resource;
- `PULSE` — deliver controlled pulses if required by the actuator;
- `HOLD` — maintain a bounded state;
- `RETURN` — return fluid or release pressure through the designed path;
- `COOL` — reduce load or activate cooling;
- `FAULT` — isolate the affected branch;
- `SAFE_STOP` — enter a predefined safe state.

Each state needs entry conditions, exit conditions, timeout and failure response.

### 4.7 Heart-6 experiment

Compare a conventional pump-and-valve controller with any proposed dynamic or resonant configuration.

Measure:

- pressure tracking error;
- flow stability;
- energy per task;
- response time;
- overshoot;
- temperature rise;
- noise and vibration;
- leakage;
- repeatability.

Only call the system a physical computer if a defined computation is performed by the fluidic dynamics and the measured result is useful, repeatable and distinguishable from ordinary transport or actuation.

---

## 5. Liquid Spine / Wave Bus

### 5.1 Role

`MODEL`

The Liquid Spine is the central body route that coordinates organs. It may contain multiple physically separate channels.

The name “Wave Bus” is retained as project vocabulary for dynamic signals and coordinated transfers. It does not mean that every resource must travel through one liquid-filled spine.

### 5.2 Separate channels

At minimum, distinguish:

1. **Data channel** — state packets, commands, timestamps and faults.
2. **Electrical power channel** — regulated energy distribution.
3. **Fluid supply channel** — pressurized working fluid, if used.
4. **Fluid return channel** — fluid returning to the reservoir.
5. **Thermal path** — heat transfer and cooling.
6. **Mechanical load path** — structural force transmission.

These channels may run beside each other in a central trunk, but they need separate specifications and isolation.

### 5.3 Spine segments

A segmented spine is easier to test and repair than a single unbroken complex structure.

Each segment should specify:

- segment ID;
- connected organs;
- mechanical load limit;
- electrical rating;
- data protocol;
- fluid pressure and flow rating, if present;
- temperature range;
- connector type;
- leak and fault isolation;
- inspection and replacement procedure.

### 5.4 Synchronization

A spine may distribute a common timing reference. It must not assume that all organs require identical phase or frequency.

For each synchronized process, specify:

- what signal is synchronized;
- why synchronization is needed;
- source clock;
- sampling or update frequency;
- permitted timing error;
- measured jitter;
- loss-of-sync behaviour.

A shared clock can coordinate events. It does not eliminate network latency or guarantee physical phase-locking.

---

## 6. Spiral Vessels / Phase Waveguides

### 6.1 Role

`MODEL / HYPOTHESIS`

Spiral Vessels represent distributed routes through the body. The physical implementation may use spiral geometry, but the geometry must earn its place through measured performance.

Possible implementations:

- spiral fluid channels;
- flexible electrical or data routing;
- cable and tendon guides;
- elastic structures that shape mechanical response;
- distributed sensor and actuator wiring.

These are different technologies. They must not be combined under one physical claim merely because they share a spiral form.

### 6.2 Questions for a spiral channel

- Does the spiral reduce kinking or improve flexibility?
- Does it change pressure loss?
- Does it change flow distribution?
- Does it create unwanted resonance or vibration?
- Does it improve packaging or load distribution?
- Does it make maintenance more difficult?
- Does it improve performance compared with a straight or conventional route?

### 6.3 Required comparison

For fluid channels, compare spiral and straight geometries with the same:

- material;
- internal diameter;
- length, where feasible;
- fluid;
- temperature;
- pump condition;
- inlet and outlet arrangement.

Measure pressure drop, flow rate, leakage, temperature and durability.

For mechanical or electrical routing, define a separate comparison and separate metrics.

### 6.4 Phase terminology

Use “phase” only when a periodic signal is measured and a phase relationship is calculated.

A claim of phase coordination requires:

- named periodic signals;
- a phase-estimation method;
- reference clock or reference signal;
- phase error;
- tolerance;
- duration of stable coordination;
- disturbance test;
- loss-of-lock behaviour.

A spiral shape alone is not evidence of phase synchronization.

---

## 7. Ribs — Tesla Rib / Rib Resonator Modules

### 7.1 Role

`MODEL / HYPOTHESIS`

Ribs are distributed body structures that may provide protection, structural support, compliant motion, sensor mounting or controlled vibration.

“Tesla Rib” is a project name. It must not imply a Tesla coil or high-voltage energy source.

### 7.2 Practical functions

A rib module may:

- protect internal organs;
- distribute mechanical loads;
- support flexible skin or sensor arrays;
- provide mounting points for actuators;
- shape body compliance;
- measure strain or vibration;
- provide a controlled mechanical resonance when useful.

### 7.3 Resonance as an engineering property

Mechanical resonance can be useful in some systems but can also amplify unwanted vibration.

A resonator specification must include:

- geometry and material;
- mass and stiffness;
- damping;
- natural frequency;
- operating frequency range;
- load condition;
- measured amplitude;
- fatigue and failure limits.

Do not assume that resonance improves efficiency. Measure the result against a non-resonant baseline.

### 7.4 Energy boundary

A resonant structure redistributes energy and may store and return some mechanical energy. It does not create net energy. Losses, damping and actuator input must be included in the energy balance.

---

## 8. Artificial muscles and joints

### 8.1 Role

Actuators convert supplied energy into controlled force, torque or displacement.

Possible technologies:

- electric motor with gearbox;
- tendon or cable drive;
- pneumatic muscle;
- hydraulic actuator;
- compliant mechanism;
- smart-material actuator, where safe and justified.

No one technology is assumed to be universal.

### 8.2 Antagonistic arrangement

A joint may use two opposing actuators:

```text
ACTUATOR A  →  JOINT  ←  ACTUATOR B
```

One actuator pulls or contracts while the other releases or provides counterforce. The controller must avoid commanding both to unsafe opposing loads.

### 8.3 Minimum joint measurements

- position or angle;
- velocity;
- force or torque estimate;
- actuator temperature;
- supply pressure or current;
- end-stop status;
- sensor quality.

### 8.4 Local protection

- mechanical range limit;
- force or torque limit;
- speed limit;
- pressure or current limit;
- thermal limit;
- watchdog timeout;
- safe release or hold mode.

### 8.5 First body prototype

Start with one compliant joint or gripper, not a complete body.

A useful first rig may include:

- one joint or gripper;
- two antagonistic actuators, or one actuator with a defined return mechanism;
- position sensor;
- force or pressure sensor;
- temperature sensor where relevant;
- local controller;
- independent emergency stop.

---

## 9. Sensor membrane and distributed sensing

### 9.1 Role

The Sensor Membrane is the body's distributed measurement surface.

It may include:

- pressure sensors;
- strain sensors;
- accelerometers;
- gyroscopes;
- temperature sensors;
- microphones or vibration sensors;
- optical cameras;
- proximity or depth sensors;
- chemical sensors when needed.

The membrane is not a single sensor and does not directly reveal every hidden property of the environment.

### 9.2 Local sensor node

Each sensor node should report:

```yaml
sensor_node:
  id: "SENSOR-..."
  modality: "MECHANICAL"
  location: "BODY_REGION"
  measured_quantity: "force"
  unit: "N"
  range: null
  sampling_rate_hz: null
  calibration_id: null
  timestamp_source: null
  quality: "VALID|DEGRADED|INVALID|NOT_MEASURED"
  uncertainty: null
  fault_status: "NORMAL"
```

### 9.3 Sensor health

A sensor-health monitor should check:

- range violations;
- impossible rate of change;
- stuck values;
- missing samples;
- timestamp drift;
- disagreement with redundant sensors;
- calibration expiry;
- environmental interference.

Sensor failure should be visible in the body-state estimate and memory.

---

## 10. Thermal organ and heat management

### 10.1 Role

The thermal subsystem manages heat generated by batteries, controllers, motors, pumps and power electronics.

It may use:

- passive conduction;
- heat spreaders;
- heat sinks;
- fans;
- liquid cooling, if justified;
- temperature-controlled derating.

### 10.2 Thermal flow

```text
HEAT-GENERATING COMPONENT
→ THERMAL INTERFACE
→ HEAT SPREADER / COOLING PATH
→ ENVIRONMENT
```

If liquid cooling is used, its circuit must be separate from actuator fluid unless a deliberate, safe design justifies a combined system. The two functions have different cleanliness, pressure, temperature and failure requirements.

### 10.3 Thermal protection

- measure critical component temperatures;
- define warning and shutdown thresholds;
- reduce load before reaching critical limits;
- detect cooling failure;
- avoid trapping heat around batteries;
- log thermal excursions.

---

## 11. Optical, acoustic and environmental organs

These organs connect the body to the environment.

### 11.1 Optical organ

Possible components:

- RGB camera;
- depth camera;
- infrared or thermal camera;
- illumination;
- optical filters, where appropriate.

Outputs may include image features, object detections, depth estimates and motion estimates. These are derived outputs, not direct measurements of all scene properties.

### 11.2 Acoustic organ

Possible components:

- microphone;
- microphone array;
- vibration pickup;
- ultrasonic transducer, where suitable.

Outputs may include sound level, spectral features, direction estimates or time-of-flight distance. Reflections, wind, occlusion and interference must be considered.

### 11.3 Environmental chemistry organ

Possible components:

- humidity sensor;
- gas sensor;
- pH or ion-selective sensor;
- other calibrated chemical sensors.

The sensor must be chosen for a specific target and environment. A generic “chemical field sensor” is not an adequate specification.

---

## 12. Organ-to-organ interface contracts

Organs interact through explicit contracts.

### 12.1 Resource contract

A resource contract defines:

- resource type;
- provider;
- consumer;
- operating range;
- maximum and minimum limits;
- direction of flow;
- connector;
- isolation mechanism;
- measurement;
- fault response.

### 12.2 Information contract

An information contract defines:

- message type;
- producer and consumer;
- schema version;
- timestamp;
- units;
- quality flag;
- sequence number;
- timeout;
- integrity check;
- stale-message handling.

### 12.3 Mechanical contract

A mechanical contract defines:

- attachment points;
- permitted degrees of freedom;
- load and torque limits;
- stiffness and compliance;
- vibration limits;
- fatigue assumptions;
- emergency release or stop condition.

### 12.4 Example interface map

| Provider | Consumer | Transfer | Feedback |
|---|---|---|---|
| Pelvis-9 | Heart-6 | electrical power | voltage, current, temperature |
| Pelvis-9 | Spine segments | regulated power | branch current and fault |
| Heart-6 | Actuator branches | fluid flow / pressure | pressure, flow, return state |
| Spine | Local organs | data and timing | link health, timestamps |
| Sensor Membrane | Observer | measurements | sensor quality and calibration |
| Local organs | Body coordinator | body-state packets | status and fault reports |
| Body coordinator | Navigator | aggregated state | uncertainty and provenance |
| Navigator / Gate | Local controllers | authorized mode or bounded command | acceptance and execution status |

---

## 13. Resource accounting

Every organ must have a resource budget.

### 13.1 Energy budget

For each organ, estimate:

- idle power;
- average operating power;
- peak power;
- duty cycle;
- energy per task;
- conversion losses;
- thermal consequences.

The total body demand is not just the sum of nominal component ratings. Peak simultaneous demand and transient loads matter.

### 13.2 Fluid budget

For each fluid branch, estimate:

- fluid volume;
- pressure range;
- flow range;
- pump power;
- pressure drop;
- leakage allowance;
- return capacity;
- heat generation;
- maintenance interval.

### 13.3 Thermal budget

For each component, record:

- heat generation;
- thermal resistance or cooling path;
- ambient range;
- warning threshold;
- derating threshold;
- shutdown threshold.

### 13.4 Mechanical budget

For each structure or joint, record:

- static load;
- dynamic load;
- peak force or torque;
- allowable deformation;
- fatigue cycle estimate;
- mechanical stop;
- safety factor, selected for the application.

No single universal safety factor is specified here; it must be selected through the relevant engineering standard and risk assessment.

---

## 14. Physical interaction matrix

The matrix describes possible coupling. It is not a claim that every coupling is used in the prototype.

| From | To | Example coupling | Observable result |
|---|---|---|---|
| Electrical | Mechanical | motor or solenoid | torque, force, displacement |
| Electrical | Fluid | pump or valve drive | flow and pressure |
| Mechanical | Electrical | strain or piezoelectric sensing | voltage or signal change |
| Mechanical | Acoustic | vibration and sound generation | sound pressure / spectrum |
| Thermal | Mechanical | expansion and material property change | displacement / stiffness change |
| Fluid | Mechanical | pressure acting on a diaphragm or actuator | force / deformation |
| Optical | Electrical | photodetection | sensor signal |
| Acoustic | Electrical | microphone transduction | sensor signal |
| Chemical | Electrical | electrochemical sensing | potential or current |
| Electrical | Thermal | resistive losses | temperature rise |

The body may use these couplings as transduction paths. Every path needs an input, mechanism, output and calibration.

---

## 15. Failure modes and containment

| Failure | Detection | Required response |
|---|---|---|
| Battery overheating | temperature monitoring | derate, isolate or shut down |
| Electrical overcurrent | current protection | isolate affected branch |
| Pump failure | flow/pressure mismatch | stop affected actuation and enter safe mode |
| Overpressure | pressure sensor and relief valve | release through designed protection path |
| Fluid leak | pressure decay, level or leak sensor | isolate branch and stop pump |
| Blocked return | pressure and flow mismatch | stop or bypass according to circuit design |
| Actuator jam | command/position/force mismatch | remove drive and prevent overload |
| Sensor drift | calibration and plausibility checks | mark degraded, recalibrate or isolate |
| Data-link loss | timeout and link health | local safe behaviour; do not assume last command remains valid |
| Thermal runaway condition | temperature and rate-of-rise checks | isolate energy source and follow emergency procedure |
| Structural damage | strain or inspection | stop loading and quarantine affected module |

Failure containment should be local where possible. A fault in one organ should not automatically destabilize the entire body.

---

## 16. Prototype architecture: one organ cluster

The first practical cluster should test a small number of physical interactions.

### 16.1 Suggested cluster

```text
POWER SOURCE
    |
    v
POWER MANAGEMENT
    |
    +------> LOCAL CONTROLLER
    |              |
    |              +------> PUMP / MOTOR DRIVER
    |                           |
    v                           v
SENSORS <------------------ ACTUATOR
    |
    v
BODY-STATE PACKET
    |
    v
COORDINATOR / MEMORY
```

If a fluidic actuator is selected:

```text
RESERVOIR
   |
   v
PUMP
   |
   +----> PRESSURE SENSOR
   |
   v
CONTROL VALVE
   |
   v
SOFT ACTUATOR
   |
   v
RETURN PATH
   |
   +----> FLOW / TEMPERATURE OBSERVATION
   |
   v
RESERVOIR
```

Include an independently sized pressure-relief path and a means to safely depressurize the circuit. Exact component sizing belongs to the prototype's engineering specification and must be based on the selected parts.

### 16.2 First measurements

Record:

- supply voltage and current;
- pressure before and after the controlled element;
- flow rate;
- actuator displacement;
- contact force;
- component temperature;
- response time;
- overshoot;
- energy per cycle;
- fault response.

### 16.3 Baseline

Run a simple conventional controller first. Then add the proposed distributed sensing or physical-dynamics feature.

Change one major variable at a time. Otherwise, it will be impossible to identify what caused an improvement or failure.

---

## 17. Validation checklist

An organ is not ready for integration until the following are answered:

- [ ] Its physical function is defined.
- [ ] Its inputs and outputs are specified.
- [ ] Its resource sources and limits are specified.
- [ ] Its sensors and units are specified.
- [ ] Its actuators and operating envelope are specified.
- [ ] Its calibration and uncertainty are recorded.
- [ ] Its failure modes are listed.
- [ ] Its local protective actions are defined.
- [ ] Its interface contracts are versioned.
- [ ] It has passed an isolated bench test.
- [ ] Its results are repeatable.
- [ ] Its energy, thermal and mechanical budgets are plausible.
- [ ] Its data can be traced into a MemoryAtom or compatible event record.

---

## 18. Open questions for later files

These remain unresolved until tested or specified:

1. Which physical organs are included in the first prototype?
2. Is Heart-6 a conventional pump controller, a compliant fluidic network or a hybrid?
3. Which functions should be fluidic and which should remain electrical?
4. Does spiral routing improve any measurable property over conventional routing?
5. Which ribs are structural, which are sensing surfaces and which are resonant elements?
6. Which actuator type best suits the first gripper or joint?
7. How are data, power, fluid and mechanical loads physically separated?
8. What is the minimum sensor set for safe self-observation?
9. Which components need redundancy?
10. What is the smallest useful physical experiment?

Unresolved items remain `HOLD`. Do not fill them with invented specifications.

---

## 19. Handoff to files 272–279

```text
272 — DISTRIBUTED NERVOUS SYSTEM AND LOCAL REFLEXES
      Defines local control, fast feedback, safety reflexes,
      distributed coordination and fault isolation.

273 — ROBOT BRAIN, SELF-MODEL AND PREDICTIVE CONTROL
      Defines the body model, prediction, uncertainty,
      candidate generation and decision support.

274 — BODY STATE OBSERVER AND MULTIMODAL FEEDBACK
      Defines sensor fusion, calibration, observation provenance,
      body-state estimation and sensor-health reporting.

275 — RECURSIVE MEMORY AND LEARNING FROM BODY ERROR
      Defines how physical outcomes become traceable memory
      and how the model is corrected without hiding uncertainty.

276 — HUMAN–ROBOT GATE AND BUGA SPINE INTERFACE
      Defines operator state exchange, synchronization,
      permission boundaries and safe human interaction.

277 — CONSCIOUSNESS HYPOTHESIS AND BIOLOGICAL COMPARISON
      Compares functional body regulation with biological systems
      while separating evidence from philosophical hypotheses.

278 — EXPERIMENTS, SIMULATION AND VALIDATION
      Defines test rigs, baselines, metrics, repeatability
      and falsification criteria.

279 — INTEGRATION MAP AND SOURCE TRACEABILITY
      Tracks exact source files, interfaces, dependencies,
      claim classes, maturity and unresolved conflicts.
```

---

## 20. Final principle

The physical body becomes an organism not because it is given human organ names, but because its subsystems form a coordinated network of measurable exchange and feedback.

Each organ must answer:

1. What enters?
2. What leaves?
3. What is transformed?
4. What resource is consumed?
5. What can be measured?
6. What can fail?
7. How does it protect itself?
8. How does it report its state?
9. How is its consequence remembered?

The body-level principle is:

> Every organ is a bounded physical subsystem with defined inputs, outputs, resource budgets, local feedback, protective limits and traceable consequences. The organism emerges from their verified coordination, not from the metaphor alone.
