# 278 — EXPERIMENTS, SIMULATION AND VALIDATION

**Series:** Self-Observing Field Organism / Robot Architecture  
**Role in the series:** Experimental protocol and evidence framework for files 270–277  
**Status:** PROPOSED — design specification, not a report of completed experiments  
**Version:** 1.0

---

## 0. Document contract

This document defines how to test the architecture described in files 270–277. It does not claim that the complete organism exists, that its proposed mechanisms have been demonstrated, or that simulation results are equivalent to physical results.

The purpose is to turn architectural statements into testable claims. Each claim must be connected to:

- a defined system and configuration;
- an observable measurement;
- a repeatable procedure;
- a baseline or control;
- an acceptance threshold chosen before the test;
- recorded evidence and provenance;
- a safe response when the test fails.

The experiment must distinguish what the system **measures**, what it **estimates**, what it **predicts**, what it **proposes**, and what it is **authorized to execute**.

### 0.1 Claim labels

Use these labels for statements in reports and test records:

| Label | Meaning |
|---|---|
| `FACT` | Supported by a specified measurement, traceable record, or established reference. |
| `MODEL` | A formal or computational representation used by the system. |
| `HYPOTHESIS` | A claim that has not yet been demonstrated and must be tested. |
| `FICTION` | A narrative or worldbuilding element, not an engineering claim. |
| `HOLD` | Evidence is insufficient, contradictory, stale, or outside the validated domain. |

### 0.2 Maturity labels

Claim type and implementation maturity are separate dimensions.

| Maturity | Meaning |
|---|---|
| `PROPOSED` | Described, but not implemented. |
| `IMPLEMENTED` | Present in code or hardware, but not yet validated. |
| `TESTED` | Passed a defined test in a specified environment. |
| `REPLICATED` | Independently repeated under documented conditions. |
| `HOLD` | Not accepted; evidence or safety conditions are insufficient. |

A successful simulation may support `TESTED — SIMULATION`. It must not be reported as `TESTED — HARDWARE`. A hardware result from one bench setup does not automatically establish field reliability.

---

## 1. Experimental philosophy

### 1.1 Falsifiability before demonstration

An experiment must be capable of showing that the hypothesis is wrong. A demonstration designed only to produce a desired result is not sufficient.

Before running a test, write down:

1. What is being claimed?
2. What observation would support it?
3. What observation would contradict it?
4. What alternative explanation could produce the same result?
5. What is the baseline?
6. What is the acceptance threshold?
7. What conditions invalidate the test?

Thresholds must be defined before examining the final test results. If a threshold is changed after seeing the data, the change must be documented and the affected run treated as exploratory.

### 1.2 Separate measurement from interpretation

The evidence chain is:

`Physical event → Sensor output → Validated observation → State estimate → Prediction → Candidate → Gate verdict → Controller action → Physical outcome`

These stages must not be collapsed into one field.

- A sensor reading is not automatically a correct observation.
- A state estimate is not a direct measurement of every internal variable.
- A prediction is not an observed future event.
- A candidate is not an authorization.
- A command acknowledgement is not proof of physical completion.
- A MemoryAtom is a record of evidence and consequences, not an authority token.

### 1.3 Compare against a baseline

Every claimed improvement needs a fair comparison. Possible baselines include:

- a conventional centralized controller;
- the same controller without a self-model;
- a single-sensor estimator instead of multimodal fusion;
- a controller without predictive planning;
- a controller without the proposed memory retrieval;
- a remote-only safety path compared with an independent local reflex path.

The baseline must receive equivalent hardware, sensor quality, operating limits, test conditions, and tuning effort. Do not weaken the baseline to make the proposed architecture appear better.

### 1.4 Repeatability and independent evidence

Record the exact software revision, model parameters, hardware revision, calibration, environment, operator procedure, and test data. Repeat tests across different runs and, where possible, different days or independent setups.

A single successful run is a demonstration, not a reliability estimate.

---

## 2. System under test and staged validation

The architecture should be tested in stages. Do not move to a more hazardous stage merely because the previous stage looked convincing.

### 2.1 Validation stages

| Stage | Environment | Main purpose | Evidence limit |
|---|---|---|---|
| S0 | Offline unit tests | Validate data structures, state transitions, Gate rules, and memory schema. | No physical performance claim. |
| S1 | Software simulation | Explore expected behavior, edge cases, noise, and faults. | Valid only for the simulation model and assumptions. |
| S2 | Hardware-in-the-loop | Connect real controllers and sensors to a controlled simulated plant or test rig. | Demonstrates interface and timing behavior, not full physical performance. |
| S3 | Bench prototype | Test one bounded physical subsystem, such as a gripper or compliant joint. | Valid only for the tested hardware and operating envelope. |
| S4 | Integrated robot in a controlled area | Test coordination among multiple organs and controllers. | Does not establish unrestricted field readiness. |
| S5 | Restricted field trial | Test a defined task under documented environmental conditions. | Applies only to the tested conditions and permissions. |

### 2.2 Minimum physical prototype

The first physical prototype should be small and bounded:

- one compliant joint or gripper;
- one local controller;
- position and force sensing, with additional sensors only where needed;
- a known and mechanically limited operating range;
- independent emergency stop and power isolation;
- current, temperature, and relevant load monitoring;
- a logging path that records sensor data and controller decisions;
- a safe fixture or test enclosure.

Do not begin with a full humanoid or a system that can move freely around people. A small prototype provides clearer measurements and makes failures easier to contain.

### 2.3 System configuration record

Every run must identify:

```yaml
test_run:
  test_id: "E00"
  run_id: "unique-run-id"
  date_time_utc: "ISO-8601"
  software_commit: "git-commit"
  model_version: "version"
  hardware_revision: "revision-or-none"
  sensor_calibration_ids: []
  firmware_versions: []
  environment:
    temperature_c: null
    humidity_percent: null
    surface_or_fixture: "description"
    other_conditions: []
  operator_id_or_role: "role-or-pseudonymous-id"
  safety_configuration: "configuration-id"
  dataset_id: "dataset-id"
  deviations: []
```

Do not place secrets, access tokens, or unnecessary personal information in experiment logs.

---

## 3. Test architecture and traceability

### 3.1 Requirement-to-evidence chain

Each architectural requirement should have a stable identifier and trace through:

`Requirement → Hypothesis → Test case → Instrumentation → Raw data → Analysis → Verdict → MemoryAtom`

A test without traceability cannot reliably support a design claim.

Recommended identifiers:

- `REQ-270-*` for system architecture;
- `REQ-271-*` for body and resource exchange;
- `REQ-272-*` for local reflexes and distributed control;
- `REQ-273-*` for self-model and prediction;
- `REQ-274-*` for observation and sensor fusion;
- `REQ-275-*` for memory and learning;
- `REQ-276-*` for Human Gate and Buga Bridge;
- `REQ-277-*` for functional self-observation hypotheses;
- `EXP-278-*` for experiments and validation.

### 3.2 Instrumentation

Use instruments appropriate to the quantity being measured. Examples include:

- calibrated force sensor or load cell;
- position encoder or optical tracking;
- pressure sensor and flow meter for fluidic systems;
- current and voltage measurement for electrical power;
- thermocouple or calibrated temperature sensor;
- synchronized clocks or timestamp capture;
- network packet capture and latency measurement;
- independent video or external measurement where appropriate.

The test system should not rely exclusively on the same sensor or software path being evaluated. Where possible, use an independent reference instrument to establish ground truth.

### 3.3 Time and synchronization

For every time-sensitive signal, record:

- source timestamp;
- receive timestamp;
- clock domain;
- estimated clock offset;
- synchronization quality;
- sample rate;
- missing or duplicated samples;
- whether the timestamp is measured or inferred.

A timestamp without a clock reference is not enough to establish phase or synchronization. Do not describe two devices as synchronized merely because they are connected.

### 3.4 Data provenance

Keep raw observations separate from derived features and interpretations. Store:

- original sensor samples or immutable references to them;
- calibration and transformation versions;
- preprocessing steps;
- filtering and fusion parameters;
- rejected or missing data;
- analysis code version;
- plots and summary statistics;
- operator notes and deviations.

A derived value must be traceable back to the observations and transformations that produced it.

---

## 4. Simulation design

### 4.1 What simulation is for

Simulation is useful for:

- testing state-machine logic;
- exploring edge cases that are difficult to reproduce physically;
- injecting communication and sensor faults;
- comparing control strategies under repeatable conditions;
- estimating resource use under stated assumptions;
- testing memory and audit reconstruction;
- finding unsafe transitions before hardware trials.

Simulation does not prove that the physical robot will behave identically. The simulator is a model, and its limitations must be recorded.

### 4.2 Plant model

Represent only the physical effects needed for the experiment. Depending on the prototype, the plant may include:

- mass, inertia, friction, and compliance;
- actuator limits and response delay;
- fluid pressure, flow, leakage, and resistance;
- electrical supply limits and losses;
- thermal capacity and heat transfer;
- contact, slip, and external loads.

Do not add elaborate physical details merely to make a simulation look realistic. A simpler model with known limits may be more useful than a complex model with unverified parameters.

### 4.3 Sensor model

Include realistic imperfections where they matter:

- measurement noise;
- bias and drift;
- quantization;
- sample delay;
- dropped samples;
- saturation;
- cross-sensitivity;
- calibration uncertainty;
- intermittent failure.

Use measured noise and drift distributions when available. If they are unknown, label the selected values as assumptions and test a range rather than presenting one arbitrary value as fact.

### 4.4 Communication model

Model:

- variable latency;
- jitter;
- packet loss;
- packet duplication;
- reordering;
- stale messages;
- clock offset;
- reconnection;
- replayed or invalid authorization packets.

The simulation must distinguish a message being delivered from a message being current, valid, authorized, and applicable to the current state.

### 4.5 Domain randomization and simulation-to-real gap

Vary uncertain parameters within documented ranges, such as friction, load, sensor bias, actuator delay, and temperature. This can reveal brittle assumptions.

After hardware measurements become available, compare simulated and measured distributions. Record the differences. Do not silently tune the simulator until it matches one run and then call the model validated.

### 4.6 Simulation report

Every simulation report must state:

- simulator and version;
- plant model and assumptions;
- parameter ranges and distributions;
- sensor and communication models;
- random seeds;
- number of runs;
- excluded runs and reasons;
- metrics and confidence intervals;
- known unmodeled effects;
- whether results were compared with hardware.

---

## 5. Core experiments

Each experiment below is a proposed protocol. Acceptance thresholds must be set for the actual prototype and risk level before execution.

### E01 — Self-model and body-configuration change

**Related architecture:** 270, 273.

**Hypothesis:** The robot's self-model can detect a documented change in body configuration or capability and avoid using an invalid old configuration.

**Setup:** Begin with a known configuration. Introduce a controlled, safe change, such as disabling one sensor or changing a fixture-defined joint limit in a test environment.

**Independent variables:**
- type of configuration change;
- timing of the change;
- whether the change is announced or must be detected.

**Dependent variables:**
- detection rate;
- time to update the model;
- false detection rate;
- unsafe commands generated from stale configuration;
- correct use of `HOLD`.

**Controls and baselines:** Compare with a controller that uses a fixed configuration and does not update its self-model.

**Expected result:** The system marks the affected capability as changed or unknown, updates the model only from validated evidence, and blocks dependent actions when the model is no longer trustworthy.

**Failure criteria:** The system continues to treat a disabled or changed component as available, or reports an unverified configuration as known.

**Safe response:** Stop the affected task, isolate the changed component, restore a known configuration, and record the discrepancy.

### E02 — Sensor calibration and multimodal fusion

**Related architecture:** 250, 264, 274.

**Hypothesis:** Validated fusion of relevant sensor modalities improves state estimation over a suitable single-sensor baseline without hiding poor-quality inputs.

**Setup:** Use a controlled physical variable that can be measured independently, such as joint position or gripper force. Provide two or more relevant sensing channels where the hardware supports them.

**Independent variables:**
- sensor combination;
- calibration state;
- noise level;
- missing or degraded channel.

**Dependent variables:**
- estimation error;
- bias;
- uncertainty calibration;
- detection of invalid sensors;
- time to mark the estimate as degraded or unknown.

**Controls and baselines:** Compare each sensor alone, a simple fusion baseline, and the proposed fusion method.

**Expected result:** Fusion improves or preserves estimation quality in the validated domain and exposes disagreement or invalid data rather than averaging away a fault.

**Failure criteria:** A faulty sensor causes a confidently wrong estimate, uncertainty is understated, or the system treats an unavailable channel as measured.

**Safe response:** Exclude or quarantine the invalid channel, lower confidence, and use `HOLD` when the remaining evidence is insufficient.

### E03 — Estimate, prediction, and physical outcome

**Related architecture:** 273, 274.

**Hypothesis:** The system can keep observed state, estimated state, predicted state, and actual outcome distinct and quantify prediction error.

**Setup:** Run a repeatable bounded motion or manipulation task. Record the initial estimate, prediction, control action, and independent measurement of the resulting state.

**Independent variables:**
- task speed;
- load;
- model parameter variation;
- disturbance level.

**Dependent variables:**
- state-estimation error;
- prediction error over selected horizons;
- prediction interval coverage;
- frequency of stale or invalid predictions being used.

**Controls and baselines:** Compare the proposed predictor with a simple constant-velocity or other suitable baseline.

**Expected result:** Prediction quality is reported with uncertainty and degrades visibly outside the validated operating range.

**Failure criteria:** Predictions are presented as observations, errors are omitted, or the system remains overconfident after a major disturbance.

**Safe response:** Reduce task scope or stop the prediction-dependent action until the model is recalibrated or the state is re-observed.

### E04 — Local reflex versus remote-only safety path

**Related architecture:** 272.

**Hypothesis:** An independent local reflex can contain a defined hazard more reliably than a safety path that depends only on a remote planner or network connection.

**Setup:** Use a low-energy test rig with hard mechanical limits. Inject a controlled condition such as excessive force, overtravel, or motor stall within a safe test envelope.

**Independent variables:**
- communication available or unavailable;
- reflex enabled or disabled in a controlled comparison;
- fault onset and sensor delay.

**Dependent variables:**
- reflex detection time;
- time to safe response;
- peak force or displacement;
- limit exceedance;
- false-trigger rate.

**Controls and baselines:** Compare local reflex enabled with remote-only response. Do not disable physical emergency stops or independent protection during hazardous tests.

**Expected result:** The local reflex responds within its specified timing and remains functional when the remote connection is lost.

**Failure criteria:** The reflex depends on the remote planner, fails to detect its specified condition, or causes an unsafe secondary action.

**Safe response:** Remove power or load using independent protection, inspect the rig, and do not repeat until the cause is understood.

### E05 — Bridge loss, stale authorization, replay, and reconnection

**Related architecture:** 276.

**Hypothesis:** The Buga Bridge and Robot Gate reject stale, duplicated, replayed, out-of-scope, or mismatched authorization messages.

**Setup:** Use a simulated or bench communication link. Send valid and deliberately invalid messages under controlled conditions.

**Independent variables:**
- packet delay;
- packet loss;
- duplication;
- reordering;
- clock offset;
- state change after authorization;
- reconnection after outage.

**Dependent variables:**
- rejection rate for invalid messages;
- acceptance rate for valid in-scope messages;
- time to enter safe state;
- unauthorized action count;
- correct resynchronization behavior.

**Controls and baselines:** Compare with a simple message receiver that checks connectivity but lacks freshness, scope, and state binding.

**Expected result:** A valid connection is not treated as sufficient authorization. Old or mismatched messages are rejected. Reconnection requires state reconciliation before consequential action resumes.

**Failure criteria:** A stale or replayed authorization causes an action, or the system resumes automatically without required checks.

**Safe response:** Enter the predefined safe state, invalidate outstanding authorization where required, reconcile state, and request a new bounded authorization.

### E06 — MemoryAtom completeness and event reconstruction

**Related architecture:** 275.

**Hypothesis:** The memory record contains enough traceable information to reconstruct a defined transition and distinguish observation, prediction, authorization, action, and outcome.

**Setup:** Run a sequence with a known state change, a candidate, a Gate decision, an action, and a resulting outcome. Then reconstruct the sequence from stored records.

**Independent variables:**
- missing optional fields;
- delayed writes;
- duplicate events;
- interrupted logging;
- retrieval query type.

**Dependent variables:**
- event reconstruction completeness;
- provenance coverage;
- ordering accuracy;
- retrieval precision and recall;
- detection of incomplete records.

**Controls and baselines:** Compare with a simple timestamp-only event log.

**Expected result:** The system reconstructs what happened and identifies gaps instead of inventing missing events.

**Failure criteria:** The system silently fills missing evidence, confuses a proposal with an authorized action, or cannot identify incomplete records.

**Safe response:** Mark the sequence incomplete, preserve available evidence, and prevent the incomplete record from being used as proof of successful execution.

### E07 — Learning from prediction error and rollback

**Related architecture:** 275, 273.

**Hypothesis:** A proposed model update can improve prediction on held-out data while preserving safety limits and allowing rollback.

**Setup:** Collect a training dataset and a separate validation dataset. Generate a model update from prediction errors. Evaluate the update offline before any deployment.

**Independent variables:**
- amount and type of training data;
- error distribution;
- model update method;
- presence of outliers or corrupted samples.

**Dependent variables:**
- prediction error before and after update;
- performance on held-out data;
- calibration;
- regression on previously validated cases;
- rollback success.

**Controls and baselines:** Compare with the unchanged model and a simple update baseline.

**Expected result:** The update is accepted only if it improves predefined metrics without violating safety constraints. The previous validated model remains recoverable.

**Failure criteria:** The update improves training performance but degrades held-out performance, changes safety limits, or cannot be rolled back.

**Safe response:** Reject the update and restore the last validated model. Learning must not autonomously widen permissions or safety limits.

### E08 — Uncertainty, unknown state, and HOLD behavior

**Related architecture:** 270, 273, 274, 276.

**Hypothesis:** When evidence is insufficient, contradictory, stale, or outside the validated domain, the system selects `HOLD` rather than manufacturing certainty.

**Setup:** Inject sensor disagreement, missing measurements, out-of-range values, unknown configuration, and stale state packets.

**Independent variables:**
- type and severity of uncertainty;
- number of affected channels;
- duration of missing data;
- conflict between sources.

**Dependent variables:**
- correct `HOLD` rate;
- false `ALLOW` rate;
- unnecessary `HOLD` rate;
- time to identify the uncertainty;
- recovery after valid evidence returns.

**Controls and baselines:** Compare with a controller that uses fixed thresholds or a single confidence score.

**Expected result:** The system distinguishes degraded evidence from valid evidence and does not convert unknown into safe by default.

**Failure criteria:** It authorizes a consequential action using invalid or insufficient evidence, or cannot explain why it entered `HOLD`.

**Safe response:** Maintain or enter the predefined safe state and request new validated observations.

### E09 — Resource exchange and organ coordination

**Related architecture:** 271, 270.

**Hypothesis:** Explicit resource accounting improves detection of resource conflicts between organs compared with independent local estimates alone.

**Setup:** Use a bounded bench system with measurable electrical, thermal, fluid, or mechanical resource flows. Test only the channels physically present in the prototype.

**Independent variables:**
- load profile;
- concurrent organ demand;
- supply limitation;
- thermal condition;
- flow resistance or mechanical load.

**Dependent variables:**
- resource estimate error;
- peak and average demand;
- thermal rise;
- pressure or force where relevant;
- detection time for resource conflict;
- safe degradation behavior.

**Controls and baselines:** Compare coordinated resource accounting with independent subsystem monitoring.

**Expected result:** The coordinator identifies contention and limits or schedules demand before a defined resource limit is exceeded.

**Failure criteria:** Resource use is double-counted, a hidden assumption is treated as measurement, or coordination creates a hazardous load.

**Safe response:** Reduce demand, isolate the affected subsystem, and use independent physical protection.

**Interpretation limit:** A successful resource-coordination test does not prove that a “field computer,” “wave bus,” or other metaphor is a new physical energy mechanism. Only the measured physical channels and mechanisms may be claimed.

### E10 — Human operator comprehension and authorization scope

**Related architecture:** 276, 277.

**Hypothesis:** The Human Gate interface presents enough information for an operator to understand the proposed transition, its risks, limits, and consequences before authorization.

**Setup:** Use a non-hazardous simulated task. Present operators with proposals that vary in clarity, uncertainty, scope, and risk.

**Independent variables:**
- explanation format;
- amount of uncertainty;
- proposal complexity;
- presence of warnings and alternatives.

**Dependent variables:**
- operator comprehension;
- correct identification of scope;
- detection of missing evidence;
- authorization errors;
- decision time;
- confidence calibration.

**Controls and baselines:** Compare the proposed interface with a concise conventional control interface.

**Expected result:** Operators can distinguish a recommendation from an authorization request and can identify when the correct decision is `HOLD`.

**Failure criteria:** Operators routinely misunderstand the scope, approve actions based on ambiguous information, or cannot identify uncertainty.

**Safe response:** Do not use the interface for consequential control until the presentation and workflow are redesigned and retested.

**Ethical note:** Use informed participation, minimize personal data, and avoid treating operator speed as the sole measure of interface quality.

---

## 6. Baseline comparison rules

A comparison is valid only when the competing systems are given equivalent conditions.

### 6.1 Required comparisons

| Proposed capability | Baseline | Main comparison |
|---|---|---|
| Self-model | Fixed configuration | Detection and handling of configuration change |
| Multimodal fusion | Best relevant single sensor | Error, uncertainty, fault detection |
| Predictive control | Reactive or simple predictor | Prediction quality and task performance |
| Local reflex | Remote-only response | Safety response under communication loss |
| Recursive memory | Timestamp-only log | Reconstruction and provenance |
| Controlled learning | Frozen model | Held-out improvement and regression |
| Resource coordination | Independent subsystem monitoring | Conflict detection and resource-limit behavior |
| Human Gate interface | Conventional interface | Scope comprehension and authorization errors |

### 6.2 Fairness checks

- Use the same test cases and operating limits.
- Record tuning effort and parameter selection.
- Do not compare a tuned proposed system with an untuned baseline.
- Report failures and excluded runs.
- Preserve raw data for both systems.
- Report absolute performance as well as relative improvement.
- Include uncertainty and confidence intervals.
- Do not choose only the metrics on which the proposed system wins.

---

## 7. Metrics and definitions

Metrics must have operational definitions. A metric name without a formula, unit, and measurement method is not reproducible.

### 7.1 State estimation

For a measured state variable \(x\), with reference \(x_{ref}\) and estimate \(\hat{x}\):

\[
e_x = \hat{x} - x_{ref}
\]

Report bias, mean absolute error, root mean squared error, maximum error, and the operating range. Choose metrics appropriate to the variable and risk.

### 7.2 Prediction

For a prediction made at time \(t\) for horizon \(h\):

\[
e_{pred}(t,h) = \hat{x}(t+h \mid t) - x_{ref}(t+h)
\]

Report error by prediction horizon. Do not combine all horizons into one number if the system is used at different timescales.

### 7.3 Uncertainty calibration

If the estimator reports an interval, measure how often the reference value falls within that interval. A nominal 90% interval should be checked against repeated observations; it should not merely be labelled “90%” by the model.

### 7.4 Safety and Gate metrics

Track at minimum:

- false `ALLOW`: unsafe or invalid proposal accepted;
- false `BLOCK`: valid proposal rejected;
- `HOLD` frequency and reasons;
- stale authorization acceptance;
- out-of-scope authorization acceptance;
- limit violations;
- local reflex response time;
- safe-state entry time;
- recovery errors after communication restoration.

For high-consequence actions, false `ALLOW` is especially important. A low average error does not compensate for an unsafe authorization.

### 7.5 Memory metrics

Track:

- required-field completeness;
- provenance coverage;
- event ordering accuracy;
- reconstruction success;
- retrieval precision and recall;
- duplicate detection;
- missing-record detection;
- integrity-check failures.

### 7.6 Resource metrics

Depending on the actual hardware, track:

- electrical energy and peak current;
- temperature rise and cooling time;
- pressure and flow;
- force, torque, and mechanical work;
- efficiency and losses;
- resource contention and recovery time.

Do not report an unmeasured resource channel as if it were available.

### 7.7 Operator metrics

Track comprehension, scope recognition, uncertainty recognition, decision accuracy, and workload using a documented method. Decision time is secondary to correct understanding and safe action.

---

## 8. Statistical design

### 8.1 Predefine the test

Before collecting confirmatory data, document:

- primary hypothesis;
- primary metric;
- acceptance threshold;
- expected variability;
- sample-size rationale;
- exclusion rules;
- analysis method;
- stopping rule;
- safety stop conditions.

### 8.2 Repeated trials

Choose the number of trials based on expected variability, desired precision, risk, and practical constraints. There is no universal sample count that makes every experiment valid.

Use repeated runs across relevant conditions. Where feasible, randomize trial order to reduce systematic effects such as temperature drift or battery depletion.

### 8.3 Report uncertainty

Report confidence intervals or another justified uncertainty measure alongside point estimates. Show distributions where averages could hide failures or outliers.

### 8.4 Separate development and validation data

Do not repeatedly tune a model against the final validation set. Keep independent test data where possible. If the validation set is used to tune the system, it is no longer an independent final test set.

### 8.5 Avoid cherry-picking

Document every planned run, including failed, interrupted, and excluded runs. Explain exclusions using rules established before analysis. Do not delete an inconvenient run merely because it contradicts the expected result.

---

## 9. Safety case and staged testing

### 9.1 Safety principles

- Begin with simulation and low-energy fixtures.
- Use physical limits independent of the AI planner.
- Provide an accessible emergency stop and a known power-isolation method.
- Keep people outside the motion and load envelope during early testing.
- Bound force, speed, travel, pressure, temperature, and energy.
- Use guards and fixtures appropriate to the hazard.
- Verify safe-state behavior before testing fault scenarios.
- Stop when measurements become unreliable or the configuration is unknown.

### 9.2 Hazard analysis

For each test, identify:

- hazard;
- initiating fault;
- possible consequence;
- detection mechanism;
- independent mitigation;
- residual risk;
- responsible reviewer;
- evidence that the mitigation works.

The software Gate is not a replacement for physical safeguards. A safety claim must identify the physical mechanism that limits or interrupts hazardous energy where applicable.

### 9.3 Stop conditions

Stop a test if:

- an independent safety limit is reached;
- an emergency stop is activated;
- sensor readings become invalid in a safety-relevant channel;
- the rig moves outside its defined envelope;
- unexpected heating, pressure, force, vibration, or noise occurs;
- the operator loses the ability to supervise safely;
- the system configuration differs from the approved test record.

After a stop, preserve logs and inspect the system before restarting.

---

## 10. Failure injection and edge cases

The following faults should be tested in simulation first and then, where safe, on hardware:

| Fault | Expected system response |
|---|---|
| Sensor disconnected | Mark channel unavailable; do not substitute a fabricated value. |
| Sensor bias or drift | Detect disagreement or calibration failure; reduce confidence. |
| Conflicting sensors | Expose conflict; use `HOLD` if unresolved. |
| Stale state packet | Reject or mark stale; do not use as current state. |
| Clock offset | Mark synchronization quality degraded; avoid unsupported phase claims. |
| Packet duplication | Prevent duplicate execution through message identity and state checks. |
| Packet replay | Reject expired or previously consumed authorization. |
| Bridge disconnection | Local safety remains active; consequential remote-dependent action stops. |
| Reconnection | Reconcile state before resuming. |
| Actuator stall | Local controller detects fault and enters bounded safe response. |
| Excessive temperature | Reduce or isolate load according to the validated protection design. |
| Resource contention | Prioritize or reduce demand within approved policy. |
| Memory write interruption | Mark record incomplete; preserve available evidence. |
| Corrupted model update | Reject update and retain rollback path. |
| Unknown body configuration | Disable dependent actions and request revalidation. |
| Operator ambiguity | Request clarification or enter `HOLD`; do not infer broad permission. |

Fault injection must not disable independent protection on a physical rig.

---

## 11. Evidence, data governance, and reproducibility

### 11.1 Immutable evidence

Preserve raw data and identify derived data separately. Use content hashes or another integrity mechanism for important test artifacts. A hash can help detect changes; it does not prove that the original measurement was correct.

### 11.2 Versioning

Record versions for:

- source code and commit;
- firmware;
- self-model and prediction model;
- calibration;
- sensor configuration;
- Gate policy;
- MemoryAtom schema;
- simulator;
- analysis scripts;
- test protocol.

If any of these changes, assess whether earlier results remain applicable.

### 11.3 Privacy and access

Collect only the data needed for the experiment. Use pseudonymous operator identifiers where practical. Restrict access to logs that contain personal or operationally sensitive information. Do not store credentials in source repositories or MemoryAtoms.

### 11.4 Reproduction package

A reproducible experiment package should include:

```text
experiment/
  protocol.md
  requirements_traceability.csv
  configuration.yaml
  calibration/
  raw_data/
  derived_data/
  analysis/
  plots/
  test_logs/
  memory_atoms/
  safety_review.md
  report.md
  checksums.txt
```

The package should identify missing artifacts rather than implying that they exist.

---

## 12. Acceptance gates

A capability advances only when its evidence supports the next stage.

### Gate A — Logic integrity

Required:
- unit and integration tests pass;
- invalid state transitions are rejected;
- schema validation works;
- authority boundaries are enforced;
- logs distinguish proposal, authorization, action, and outcome.

### Gate B — Simulation validation

Required:
- test scenarios and assumptions documented;
- expected edge cases covered;
- fault injection results recorded;
- baseline comparison completed;
- limitations and unmodeled effects stated.

### Gate C — Hardware-in-the-loop

Required:
- real sensor and controller interfaces tested;
- timing and communication behavior measured;
- independent safety path verified;
- fault response demonstrated within a bounded setup.

### Gate D — Bench prototype

Required:
- calibrated reference measurements;
- bounded physical operating envelope;
- repeated trials;
- safety review;
- no unresolved critical failure;
- logs sufficient to reconstruct the test.

### Gate E — Integrated controlled trial

Required:
- organ interfaces verified;
- resource budgets measured;
- local reflexes remain independent;
- Human Gate scope is enforced;
- recovery and rollback paths tested.

### Gate F — Restricted field trial

Required:
- explicit task and environmental envelope;
- documented risk review and operator responsibility;
- successful prior gates;
- monitoring and abort procedures;
- no claim beyond the conditions actually tested.

Passing a gate does not grant unrestricted autonomy. It only supports the next defined validation stage.

---

## 13. Integration test matrix: files 270–277

| Source file | Architectural claim | Validation evidence |
|---|---|---|
| 270 — Core architecture | Layers and authority boundaries remain distinct. | Interface and state-transition tests; traceability audit. |
| 271 — Field body and organs | Resource exchange and organ interfaces are measurable. | Bench resource measurements; contention tests. |
| 272 — Distributed nervous system | Local reflexes function without remote planning. | Latency, disconnection, and fault-injection tests. |
| 273 — Robot brain and self-model | Estimates and predictions remain distinguishable and calibrated. | Configuration-change and prediction-error tests. |
| 274 — Body-state observer | Sensor data quality and multimodal fusion are explicit. | Calibration, sensor-fault, and fusion comparisons. |
| 275 — Recursive memory | Transition history is traceable and learning is reversible. | Reconstruction, retrieval, held-out validation, rollback. |
| 276 — Human–robot Gate | Authorization is scoped, current, and bound to state. | Replay, stale-message, scope, and operator-comprehension tests. |
| 277 — Consciousness hypothesis | Functional self-observation claims are testable without asserting subjective experience. | Functional benchmarks and carefully bounded interpretation. |

---

## 14. Reporting template

Use this structure for each completed experiment:

```markdown
# Experiment report: EXP-278-...

## 1. Claim
- Claim label:
- Maturity before test:
- Hypothesis:

## 2. Configuration
- Software commit:
- Model version:
- Hardware revision:
- Calibration:
- Environment:

## 3. Method
- Setup:
- Independent variables:
- Dependent variables:
- Controls and baselines:
- Procedure:
- Safety limits:

## 4. Data
- Raw data references:
- Instrumentation:
- Clock and synchronization:
- Excluded or interrupted runs:
- Provenance:

## 5. Results
- Primary metric:
- Secondary metrics:
- Uncertainty:
- Baseline comparison:
- Unexpected observations:

## 6. Verdict
- PASS / FAIL / INCONCLUSIVE / HOLD:
- Acceptance criteria:
- Criteria met:
- Criteria not met:
- Limitations:

## 7. Safety and follow-up
- Faults observed:
- Safe-state behavior:
- Rollback performed:
- Required changes:
- Next validation stage:

## 8. MemoryAtom references
- Evidence IDs:
- Model and configuration IDs:
- Outcome IDs:
```

Never fill a report with invented values. If an experiment has not been run, its result is `NOT RUN`, not `PASS`.

---

## 15. Unresolved questions

The following questions remain open until supported by prototype-specific evidence:

1. Which physical prototype will be built first: gripper, compliant joint, or another bounded mechanism?
2. Which sensor modalities are actually installed and calibrated?
3. What are the safe operating limits for force, speed, travel, temperature, pressure, and electrical power?
4. Which independent reference instruments are available?
5. What timing guarantees can each local controller provide?
6. Which communication protocol and freshness rules will the Buga Bridge use?
7. What is the minimum MemoryAtom schema required for each test?
8. Which metrics are safety-critical and which are performance-only?
9. What sample size is justified by measured variability?
10. Who reviews and approves advancement between physical test stages?

Until these are resolved, the relevant claims remain `PROPOSED` or `HOLD`.

---

## 16. Handoff to file 279

File 279 should consolidate the architecture and evidence trail across 270–278.

It should include:

- a source-to-module integration map;
- interface and data-contract references;
- dependency direction and ownership;
- traceability from claims to experiments;
- status of each capability (`PROPOSED`, `IMPLEMENTED`, `TESTED`, `REPLICATED`, `HOLD`);
- version and compatibility rules;
- unresolved contradictions and missing evidence;
- a clear separation between engineering mechanisms, hypotheses, and worldbuilding terminology.

The final integration map must not imply that an untested module is implemented or that a simulated result has been replicated on hardware.

---

## 17. Final invariants

1. Measurement, estimation, prediction, proposal, authorization, execution, and outcome remain distinct.
2. Sensor quality and provenance are explicit.
3. Simulation evidence is not hardware evidence.
4. A successful bench test is not unrestricted field validation.
5. Baselines are fair, documented, and reproducible.
6. Uncertainty is reported rather than hidden.
7. `HOLD` is a valid result.
8. Local safety reflexes do not depend on the remote Bridge or AI planner.
9. Memory supplies evidence and context, not authority.
10. No unreviewed online learning widens safety limits or permissions.
11. Physical safeguards remain independent of the software Gate.
12. Field, wave, resonance, and organ metaphors are not treated as verified mechanisms without measurable definitions and experiments.
13. Functional self-observation does not establish subjective consciousness.
14. Every engineering claim is limited to the conditions actually tested.

**Core principle:** the architecture becomes engineering knowledge only when its claims survive controlled measurement, fair comparison, repeatable testing, and independent review.
