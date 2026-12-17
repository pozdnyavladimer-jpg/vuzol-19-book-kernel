# 23 — Hypothesis Derivation and Validation

**World Theory / V-Kernel**  
**Status:** research protocol and candidate hypothesis register  
**Target repository path:** `world_theory/WORLD_THEORY_BOOT/23_HYPOTHESIS_DERIVATION_AND_VALIDATION.md`  
**Depends on:** `21_CROSS_DOMAIN_ARCHITECTURE_ATLAS.md`, `22_MATHEMATICAL_ARCHITECTURE_OF_REALITY.md`

---

## 0. Purpose

This document defines how to derive testable hypotheses from the six candidate architectural laws and how to distinguish:

- an observation from an interpretation;
- a model from the physical or social system it represents;
- a hypothesis from a supported result;
- a shared architectural analogy from a shared causal mechanism.

The goal is not to declare the six laws proven. The goal is to turn them into precise, falsifiable research questions that can be tested within a named domain.

**Working principle:** a hypothesis is valid as a research object only when its domain, mechanism, variables, measurement procedure, prediction, baseline and possible falsification are stated.

## 1. Research status vocabulary

Use one status for each claim. Status describes the evidence currently available, not the importance of the idea.

| Status | Meaning | Minimum requirement |
|---|---|---|
| `OBSERVED` | A phenomenon was directly recorded. | Trace, measurement, source or reproducible observation. |
| `DERIVED` | A conclusion follows from stated assumptions or data. | Explicit derivation and assumptions. |
| `MODEL` | A formal or computational representation. | Equations, code or a specified model. |
| `HYPOTHESIS` | A testable proposed explanation or prediction. | Variables, prediction and falsification condition. |
| `HEURISTIC` | A practical rule that may help but is not established as a law. | Scope and known limitations. |
| `UNKNOWN` | Evidence is missing or insufficient. | Explicitly identify the missing evidence. |
| `SUPPORTED` | Evidence supports the claim within a defined scope. | Reproducible tests and comparison with alternatives. |
| `REJECTED_IN_SCOPE` | The prediction failed under the stated test conditions. | Documented negative result; do not generalize beyond tested scope. |

Do not promote a claim from `HYPOTHESIS` to `SUPPORTED` merely because it resembles another successful model.

## 2. The six candidate laws as hypothesis generators

These are architectural research principles. They are not asserted to be six universal physical laws.

### WT-LAW-01 — Relational Identity

**Candidate principle:** a component's functional role can depend on its properties, relations, state and context.

**Research question:** does adding relational/contextual information improve prediction of a component's behavior compared with a model using only its isolated properties?

**Boundary:** this does not mean every property is relational. Select a system in which context can be measured.

### WT-LAW-02 — Architectural Realization / Structural Unfolding

**Candidate principle:** a possible configuration becomes a realized state through domain-specific dynamics, interactions, constraints, initial and boundary conditions, and available resources.

**Research question:** can the observed transition be predicted more accurately when the model explicitly represents constraints and transition mechanisms?

**Boundary:** the realization mechanism must be specified for each domain. A chemical reaction, software state change and biological development are not the same process.

### WT-LAW-03 — Functional Boundary

**Candidate principle:** boundaries regulate exchange and constrain admissible transitions.

**Research question:** does changing a defined boundary condition change the set or probability of observed transitions in the predicted way?

**Boundary:** a membrane, a software permission boundary and an institutional rule have different mechanisms. Do not treat them as physically interchangeable.

### WT-LAW-04 — Transition Memory

**Candidate principle:** consequences of previous transitions persist in a carrier or state and influence later outcomes.

**Research question:** with current inputs held constant, does retaining or removing the recorded history change future system behavior?

**Boundary:** identify the memory carrier. A software log, a material's processing history and neural plasticity are different implementations.

### WT-LAW-05 — Energy, Resources and Dissipation

**Candidate principle:** realization and maintenance are limited by domain-specific resources and losses.

**Research question:** does a measured resource budget explain which transitions occur, fail or remain stable?

**Boundary:** physical energy, chemical free energy, computational time, memory capacity and organizational labor are not interchangeable quantities. Use the relevant units and balance equations for the selected domain.

### WT-LAW-06 — Order and Scale

**Candidate principle:** operation order and description scale can affect results.

**Research question A — order:** do two operations produce different outcomes when their order is reversed?

**Research question B — scale:** does aggregation or coarse-graining change the measured relationship or hide important state variables?

**Boundary:** noncommutativity and scale dependence are separate effects. Test them separately.

## 3. Standard hypothesis record

Every candidate hypothesis must use this record. Do not leave key fields implicit.

```yaml
id: WT-HYP-###
title: ""
status: HYPOTHESIS
law_links:
  - WT-LAW-##
domain: ""
system_under_test: ""
mechanism: ""
research_question: ""
independent_variables: []
dependent_variables: []
controlled_variables: []
measurement_units: []
measurement_method: ""
data_source: ""
baseline_model: ""
prediction: ""
expected_effect_direction: ""
falsification_condition: ""
confounders: []
replication_plan: ""
safety_and_ethics: ""
scope_limits: []
```

### Minimum acceptance gate

A candidate is not ready for testing until:

1. the domain and system are named;
2. the mechanism is described in domain-specific terms;
3. independent and dependent variables are measurable;
4. a baseline or comparison condition exists;
5. the prediction could be wrong;
6. the falsification condition is explicit;
7. measurement uncertainty and confounders are considered;
8. safety and ethics are addressed where people, organisms or hazardous materials are involved.

If any item is missing, assign `HOLD` and repair the record before testing.

## 4. Candidate hypothesis register

The entries below are research proposals, not findings. Each is deliberately narrow enough to test.

### WT-HYP-001 — Computational transition memory

- **Law links:** WT-LAW-04, WT-LAW-02, WT-LAW-05.
- **Domain:** software / route planning.
- **System under test:** a deterministic planner that selects a next action from the current state and available routes.
- **Mechanism:** a memory store records prior transitions and their outcomes; the planner may use this record when scoring future choices.
- **Question:** does transition history improve later decisions when the current state and available choices are otherwise equivalent?
- **Independent variable:** memory enabled versus memory ablated; optionally memory quality or retention window.
- **Dependent variables:** route cost, repeated failure rate, task completion rate, decision latency.
- **Controls:** same initial states, route graph, action budget, random seed where applicable, and scoring rules.
- **Baseline:** planner using current state only.
- **Prediction:** if the stored history contains relevant information, the memory-enabled planner should reduce repeated costly choices on held-out episodes.
- **Falsification:** no improvement, or a consistent degradation, across adequately powered repeated trials and held-out scenarios.
- **Confounders:** data leakage, changed planner parameters, unequal compute budget, overfitting to the test graph.
- **Measurement:** automated episode logs and pre-registered metrics.
- **Scope limit:** supports a claim about this software planner only; it does not prove a general law of biological or physical memory.

### WT-HYP-002 — Noncommuting software transitions

- **Law links:** WT-LAW-06, WT-LAW-02.
- **Domain:** software state machines.
- **System under test:** two specified state transformations, `T1` and `T2`, applied to the same valid initial state.
- **Mechanism:** transformations update overlapping state fields or impose order-dependent constraints.
- **Question:** does reversing operation order change the final state?
- **Independent variable:** operation order: `T2(T1(x))` versus `T1(T2(x))`.
- **Dependent variables:** final state, invariant violations, output hash or defined semantic difference.
- **Controls:** identical initial state, versions, parameters and execution environment.
- **Baseline:** each transformation run independently, plus a no-op control.
- **Prediction:** if the operations are noncommuting for the selected state, the two compositions will differ.
- **Falsification:** identical outcomes for all states in the declared test domain, within the chosen equivalence definition.
- **Confounders:** hidden state, nondeterminism, timestamps, external services, race conditions.
- **Measurement:** property-based tests and reproducible execution traces.
- **Scope limit:** an order effect in software does not imply that all natural processes are noncommutative.

### WT-HYP-003 — Boundary conditions and wave patterns

- **Law links:** WT-LAW-03, WT-LAW-02, WT-LAW-06.
- **Domain:** wave mechanics; simulation and physical experiment treated separately.
- **System under test:** first, a specified wave-equation simulation; optionally, a physical vibrating plate using an appropriate laboratory setup.
- **Mechanism:** boundary geometry and boundary constraints alter the permitted wave modes and resulting spatial patterns.
- **Question:** do defined changes in boundary conditions produce predicted changes in mode shapes or nodal patterns?
- **Independent variables:** boundary geometry, support conditions, excitation frequency and damping, varied in controlled steps.
- **Dependent variables:** simulated mode shape and nodal locations; in a physical test, measured displacement pattern and uncertainty.
- **Controls:** material and geometry where held constant, excitation amplitude, sensor placement, sampling rate and environmental conditions.
- **Baseline:** a reference boundary configuration with documented parameters.
- **Prediction:** the model will predict a measurable change in mode shape when a boundary condition is changed.
- **Falsification:** measured or simulated outcomes systematically fail the model's pre-specified predictions beyond the declared uncertainty.
- **Confounders:** imperfect supports, nonlinear response, damping, sensor resolution, material variation.
- **Measurement:** numerical eigenmode analysis for the simulation; calibrated vibration measurement for a physical experiment.
- **Scope limit:** a computational Chladni-like pattern is not itself evidence of a physical plate result. The project's `Z`, `E` and `D` fields remain model quantities unless independently connected to measured physical quantities.

### WT-HYP-004 — Processing history and material response

- **Law links:** WT-LAW-04, WT-LAW-05, WT-LAW-02.
- **Domain:** materials science / metallurgy.
- **System under test:** one named material and one controlled processing protocol, selected by a qualified laboratory.
- **Mechanism:** processing history may alter microstructure and therefore later mechanical or thermal response.
- **Question:** does a documented difference in processing history predict a measurable difference in a selected material property?
- **Independent variable:** one controlled processing parameter or treatment history.
- **Dependent variables:** one preselected property, such as hardness or tensile response, measured with an appropriate standard method.
- **Controls:** composition, specimen geometry, preparation, test temperature, equipment calibration and sampling protocol.
- **Baseline:** untreated or reference-treated specimens from the same material batch where feasible.
- **Prediction:** the selected treatment will produce a pre-specified change in the chosen property.
- **Falsification:** no reproducible difference, or a difference in the opposite direction, within the tested protocol and uncertainty.
- **Confounders:** composition variation, defects, specimen preparation, equipment drift, uncontrolled thermal history.
- **Measurement:** qualified materials laboratory using documented standards.
- **Safety and ethics:** no improvised high-temperature, pressure or chemical processing. Use trained personnel and approved procedures.
- **Scope limit:** a result for one material and treatment does not establish a universal memory law for matter.

### WT-HYP-005 — Coupling graph versus isolated models

- **Law links:** WT-LAW-01, WT-LAW-02, WT-LAW-06.
- **Domain:** computational modeling of a selected multi-component system.
- **System under test:** a system with at least two interacting components and measurable cross-component variables.
- **Mechanism:** explicit coupling edges transmit information or influence between component models.
- **Question:** does a model with justified coupling terms predict held-out observations better than otherwise comparable isolated-component models?
- **Independent variable:** model architecture: isolated models versus coupled model.
- **Dependent variables:** held-out prediction error, calibration, robustness and computational cost.
- **Controls:** same training data, comparable parameter budgets, same validation split and evaluation metric.
- **Baseline:** simplest adequate independent-component model.
- **Prediction:** coupling improves held-out performance when the selected components genuinely interact and the coupling variables are informative.
- **Falsification:** no improvement, worse generalization, or improvement that disappears under leakage-resistant validation.
- **Confounders:** excess parameters, data leakage, cherry-picked coupling edges, different tuning effort.
- **Measurement:** pre-registered evaluation on held-out data and ablation tests for each coupling edge.
- **Scope limit:** a better graph model does not prove that the graph is the unique or true causal structure.

### WT-HYP-006 — Does the six-axis representation add predictive value?

- **Law links:** WT-LAW-01, WT-LAW-02, WT-LAW-06.
- **Domain:** computational representation / Sri-6D project compiler.
- **System under test:** one explicitly defined task, dataset and output target.
- **Mechanism:** the six project axes encode distinctions that may help classify or predict system states.
- **Question:** does the six-axis representation improve performance or interpretability compared with simpler representations?
- **Independent variable:** representation: six-axis model, reduced-axis ablations and a simple baseline.
- **Dependent variables:** held-out predictive performance, calibration, stability under perturbation and human interpretability measured by a defined protocol.
- **Controls:** same data, train/test split, model capacity where possible, tuning budget and evaluation criteria.
- **Baseline:** simple feature model and/or domain-standard representation.
- **Prediction:** the six-axis representation provides a reproducible benefit on the declared task, not merely a visually compelling projection.
- **Falsification:** no measurable benefit, unstable results, or performance explained by extra parameters or data leakage.
- **Confounders:** subjective labels, arbitrary axis scaling, correlated inputs, post-hoc metric selection.
- **Measurement:** held-out benchmarks, ablation, sensitivity analysis and documented axis definitions.
- **Scope limit:** success on one task does not establish six axes as universal physical dimensions. Do not normalize independent safety axes to sum to one unless the model's semantics justify that operation.

### WT-HYP-007 — Context-dependent functional role

- **Law links:** WT-LAW-01, WT-LAW-02.
- **Domain:** software networks or another domain with explicit interaction records.
- **System under test:** nodes whose behavior can be observed under different network contexts.
- **Mechanism:** neighboring nodes, interaction history or system state changes the function a node performs.
- **Question:** does context improve prediction of a node's next action or output beyond its isolated attributes?
- **Independent variable:** availability of contextual relational features.
- **Dependent variables:** prediction accuracy and calibration on held-out nodes or time periods.
- **Controls:** identical target labels, data windows, model capacity and split strategy.
- **Baseline:** node attributes without relational features.
- **Prediction:** contextual features improve prediction when the relation carries real information.
- **Falsification:** no robust improvement, or performance collapses under a split that prevents information leakage.
- **Confounders:** target leakage, popularity effects, missing edges, changing network topology.
- **Measurement:** temporal or node-held-out validation.
- **Scope limit:** this tests context dependence in the selected network, not a claim that all identity is relational.

## 5. Experimental workflow: Flower Gate applied to research

Use the project's architecture as a research-control workflow. It organizes decisions; it does not replace scientific methods.

| Stage | Research operation | Gate output |
|---|---|---|
| `STATE` | Define the system, domain, available evidence and current model. | Scope recorded. |
| `PRESSURE` | Identify the unresolved question or prediction failure. | Research need recorded. |
| `SHADOW` | List unknowns, missing measurements, assumptions and confounders. | Uncertainty register. |
| `CANDIDATE TRANSITION` | Formulate a hypothesis and test design. | Candidate protocol. |
| `GATE` | Check measurability, controls, ethics, safety and falsifiability. | `ALLOW`, `HOLD`, `REPAIR` or `BLOCK`. |
| `BINDU` | Freeze the exact claim, metrics and decision criteria before testing. | Pre-registered test definition. |
| `COMMIT` | Run the test and preserve raw data, code and parameters. | Reproducible result package. |
| `MEMORY` | Record result, failed predictions, revisions and provenance. | Updated research record. |

### Gate rules

- `ALLOW`: the protocol is sufficiently specified and safe to run.
- `HOLD`: evidence or required information is missing.
- `REPAIR`: the design is testable after a specified correction.
- `BLOCK`: the proposed test is unsafe, unethical, invalid for the question or impossible under the stated constraints.

A Gate verdict is a project workflow decision, not a physical force or a substitute for peer review.

## 6. Minimum validation protocol

For every experiment or computational test:

1. **Freeze the question.** State one primary research question.
2. **Define the system boundary.** Specify what is inside and outside the model.
3. **Record provenance.** Save source data, versions, instruments, code and parameters.
4. **Choose a baseline.** Compare against a reasonable simpler or established alternative.
5. **Predefine metrics.** Select primary metrics before inspecting final test results.
6. **Separate development and evaluation.** Avoid tuning on the final test set.
7. **Measure uncertainty.** Report instrument error, sampling limits and model uncertainty as applicable.
8. **Run ablations.** Remove memory, coupling, axes or boundary terms one at a time when relevant.
9. **Attempt falsification.** Actively seek conditions under which the prediction should fail.
10. **Replicate.** Repeat with independent runs, samples or data where feasible.
11. **Publish negative results.** A failed prediction is useful evidence and must not be hidden.
12. **Limit the conclusion.** State exactly which system, conditions and range the result covers.

## 7. Evidence package and MemoryAtom

Each completed test should produce a traceable evidence package.

```yaml
experiment_id: WT-EXP-###
hypothesis_id: WT-HYP-###
claim_version: "1.0"
status_before: HYPOTHESIS
domain: ""
system: ""
protocol_version: ""
data_provenance: []
code_version: ""
parameters: {}
controls: []
measurements: []
uncertainty: {}
metrics: {}
baseline_result: {}
test_result: {}
falsification_check: ""
deviations: []
limitations: []
status_after: UNKNOWN
reviewer_or_operator: ""
date: ""
```

Suggested MemoryAtom:

```yaml
memory_atom_id: WT-MEM-###
state_before: ""
transition: ""
state_after: ""
observed_consequence: ""
evidence_refs: []
uncertainty: ""
claim_status_change: ""
reason_for_update: ""
```

The MemoryAtom stores the research transition and its consequence. It must not silently convert an interpretation into an observation.

## 8. Common failure modes

| Failure mode | Why it invalidates the inference | Repair |
|---|---|---|
| Same word, different mechanism | “Memory” or “field” may mean different things across domains. | Define the carrier and mechanism in each domain. |
| Analogy treated as evidence | Structural resemblance does not establish causation. | Test a domain-specific prediction. |
| No baseline | Improvement cannot be attributed to the proposed architecture. | Compare with a simpler adequate model. |
| No falsification condition | The claim can absorb every possible outcome. | State what result would count against it. |
| Post-hoc metrics | A favorable measure may be selected after seeing results. | Predefine primary metrics. |
| Data leakage | Test information contaminates training or tuning. | Use leakage-resistant splits and audit provenance. |
| Geometry treated as proof | A visual pattern may be a projection or artifact. | Compare with measurements and alternative representations. |
| Overgeneralization | One successful test is extended to unrelated domains. | Restrict the conclusion to the tested scope. |
| Hidden uncertainty | Measurement and model limits are omitted. | Report uncertainty and unresolved variables. |
| PRION / premature truth filling | An attractive explanation is fixed before adequate evidence. | Keep `HYPOTHESIS` or `UNKNOWN` until validated. |

## 9. Recommended research order

The order below prioritizes low-risk tests with clear measurements before more difficult physical or human studies.

1. **WT-HYP-002 — Noncommuting software transitions.** Small, deterministic and easy to falsify.
2. **WT-HYP-001 — Computational transition memory.** Directly tests whether stored transition history changes future decisions.
3. **WT-HYP-005 — Coupling graph versus isolated models.** Tests whether explicit relations add predictive value.
4. **WT-HYP-006 — Six-axis representation.** Uses ablations to check whether the project's geometry adds value beyond simpler baselines.
5. **WT-HYP-003 — Boundary conditions and wave patterns.** Begin with a clearly specified simulation; treat physical validation as a separate experiment.
6. **WT-HYP-004 — Material processing history.** Only through a qualified laboratory and controlled protocol.
7. **WT-HYP-007 — Context-dependent role.** Use an appropriate dataset and privacy-preserving design; do not infer personal traits or make high-stakes decisions from exploratory results.

This is a proposed order, not a claim that the first hypothesis is more fundamental than the others.

## 10. What would count as progress for World Theory?

Progress is not the number of domains to which the vocabulary can be applied. Progress is the number of precise predictions that survive fair tests.

A meaningful result should demonstrate at least one of the following:

- a model predicts an outcome better than a reasonable baseline;
- a proposed variable has measurable explanatory value;
- an ablation shows which architectural component contributes to performance;
- a predicted boundary or order effect is reproduced;
- a proposed relationship fails, narrowing the model's scope;
- independent replication confirms the result within stated limits.

A result should be considered especially strong when it is reproducible, survives alternative explanations, has a clearly stated uncertainty range and is independently replicated.

## 11. Source alignment and limitations

This protocol is aligned with the project's existing distinctions:

- `world_theory/251_VKERNEL_FIELD_FORMATION_AND_COUPLING_ENGINE.md` — Field Passport, domain-specific laws, coupling edges and measurement requirements.
- `world_theory/129_CREATION_MAP_WAVE_DIFFUSION_VECTOR_ELEMENT_MEMORY.md` — conceptual sequence from field and wave to boundary, state, form and memory; use as a conceptual map, not as a universal physical equation.
- `world_theory/136_CHLADNI_DAMPING_VECTOR_SIMULATION.md` — computational wave-pattern model; its variables must not be presented as physical measurements without validation.
- `world_theory/124_ELEMENT_STATE_VECTOR_PACKET_TABLE.md` — chemistry translation map and its limits relative to established chemical science.
- `world_theory/187_MATERIAL_GATE_SIMULATOR_INPUT_SCHEMA.md` — material simulation input structure; not a replacement for laboratory materials science.
- `world_theory/213_MEMORY_TRANSITION_GRID_SANDBOX.md` — project-specific computational memory model; its numerical weights are not universal constants.
- `world_theory/243_UNIVERSAL_SRI_6D_GEOMETRIC_COMPILER_BOOT.md` — six project axes and evidence-status requirements; the axes are project features, not established physical dimensions.
- `world_theory/154_POINCARE_FLOWER_FIELD_RECURSION_CANON.md` — Flower as a model/access-mask overlay; symbolic geometry alone is not proof.

The six candidate laws are a shared architecture for organizing research questions. They do not replace the governing equations, measurements or standards of chemistry, physics, biology, neuroscience, materials science, computer science or social science.

---

## 12. Next document boundary

The next useful step is not to add more universal claims. It is to select one candidate hypothesis and build a complete reproducible test package:

- exact system and scope;
- input data or experimental setup;
- baseline;
- implementation or measurement procedure;
- pre-registered metrics;
- falsification criteria;
- result log and MemoryAtom.

**Recommended first implementation:** `WT-HYP-002`, because a deterministic software test can establish the research discipline before the framework is applied to more complex physical systems.
