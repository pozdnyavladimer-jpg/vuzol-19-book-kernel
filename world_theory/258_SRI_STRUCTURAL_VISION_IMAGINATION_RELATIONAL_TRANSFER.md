# 258 — SRI STRUCTURAL VISION: IMAGINATION, RELATIONAL ABSTRACTION AND CROSS-DOMAIN TRANSFER

**Document type:** Research / architecture boot file  
**Series:** V-Kernel · Flower · World Theory  
**Status:** Research hypothesis and implementation proposal — not an established neural model  
**Version:** 1.0  
**Purpose:** Give the next AI a precise starting point for studying how a person can recognize a shared structure across apparently different systems and use that structure to imagine, compare, and predict new architectures.

---

## 0. BOOT PROMPT — READ FIRST

You are continuing research on V-Kernel / Flower and the human capacity for structural vision.

Do not treat the Flower, Sri, T1–T9, +3/−3, or Bindu as proven descriptions of brain anatomy. They are proposed computational abstractions. Keep three kinds of statements separate:

1. **Established research:** findings from cognitive science, psychology, neuroscience, and computational modelling.
2. **Architectural interpretation:** a possible mapping between those findings and V-Kernel concepts.
3. **Untested hypothesis:** a new claim that requires an experiment.

The central question:

> Can imagination use a reusable set of operations to extract relations from one system, represent them abstractly, and recognize or construct a corresponding structure in a different system?

The target is not superficial visual resemblance. The target is **relational structure transfer**: preserving the pattern of relations while the objects, materials, and domain change.

The AI is a navigator and analyst, not the owner of a consequential commit. Human review remains the Gate for consequential actions.

---

## 1. CENTRAL IDEA — STRUCTURAL VISION

A person may look at several very different systems:

- a magnet attracting metal;
- neurons transmitting and modifying signals;
- an organization coordinating people and resources;
- a computer network routing information;
- an ecosystem balancing flows and constraints.

The objects are different. Yet a person may notice a recurring abstract pattern:

- entities or nodes;
- relations between entities;
- direction of influence;
- constraints and boundaries;
- feedback;
- state changes;
- outcomes and consequences.

This ability can be described as **structural vision**: the capacity to extract a relational model from an observed or remembered situation and use it to understand another situation.

Structural vision is a working term for this project, not a claim that neuroscience recognizes one dedicated “structural vision” organ or brain module.

### 1.1 The key distinction

**Surface similarity:** two things look alike.

**Relational similarity:** two systems have corresponding relations, even when their visible components differ.

Example:

- In a physical system, one object influences another.
- In a computer system, one process sends a signal to another.
- In an organization, one role changes the options available to another.

These are not physically identical processes. They may share an abstract relation such as `influence(source, target)`.

The model must preserve domain-specific meaning. A social influence is not automatically a magnetic force; a neural signal is not automatically a network packet.

---

## 2. RESEARCH FOUNDATION — WHAT IS ALREADY STUDIED

### 2.1 Analogical reasoning

Analogical reasoning is the ability to identify a relevant correspondence between a known situation and a new one.

A useful decomposition is:

1. **Access / retrieval:** retrieve a potentially relevant prior example or schema.
2. **Mapping:** align elements and relations between the source and target.
3. **Inference:** transfer a relation or derive a new consequence in the target.
4. **Schema induction:** extract a more general structure that may be reusable later.

These are research-level descriptions of cognitive processes, not necessarily four isolated neural modules.

### 2.2 Relational abstraction

People can learn patterns defined by relations between elements, not only by the properties of individual elements.

For example, a task may require identifying:

- A is above B;
- B is connected to C;
- C changes the state of A.

A new task may use different objects but preserve the same relational arrangement. The challenge is to recognize the arrangement despite changed surface features.

### 2.3 Neural evidence

Human neuroimaging research on relational reasoning and analogy has found contributions from distributed brain networks. The rostrolateral prefrontal cortex is often implicated in relational integration and higher-order reasoning. Other regions contribute depending on the content and task.

A meta-analysis by Hobeika and colleagues (2016) examined functional neuroimaging studies of relational reasoning and reported convergence in parts of the prefrontal cortex, including the left rostrolateral prefrontal cortex.

Important limitation: a region being active during a task does not prove it alone performs that task. Brain functions are distributed, context-dependent, and supported by interacting networks.

### 2.4 Component processes of analogy

Parsons and colleagues' work on the neural correlates of analogy component processes reviews processes such as retrieving a source, mapping relations, drawing inferences, and inducing schemas.

This supports studying analogy as a sequence of interacting operations rather than assuming that “imagination” is one indivisible faculty.

### 2.5 What this research does NOT establish

It does not establish that:

- the brain uses a literal Flower of Life geometry;
- there are exactly nine neural operators corresponding to T1–T9;
- all analogies use one single brain region or one fixed algorithm;
- every perceived similarity is a valid structural correspondence;
- a person can reliably predict a new system merely because it resembles a familiar one;
- a computational model that performs analogy is therefore conscious.

These boundaries must remain explicit in future documents and experiments.

---

## 3. PROPOSED COMPUTATIONAL PIPELINE

The following is a V-Kernel interpretation inspired by research on analogy and relational reasoning. It is a proposed model, not an established account of human neurobiology.

### Stage A — Observe

Collect a representation of the source system:

- objects / entities;
- properties;
- relations;
- direction;
- constraints;
- changes over time;
- observed outcomes;
- uncertainty and missing information.

### Stage B — Extract relations

Convert observations into typed relations.

Example:

```text
Node_A --influences--> Node_B
Node_B --constrains--> Node_C
Node_C --feeds_back_to--> Node_A
```

Do not discard object identity or domain information. Keep both:
- domain-specific facts;
- abstract relational structure.

### Stage C — Build a relational schema

Represent the source as a graph or structured model:

```text
Entities:
  A, B, C

Relations:
  influences(A, B)
  constrains(B, C)
  feedback(C, A)

Constraints:
  influence is directional
  feedback requires a valid return path
```

A schema is a compact description of relations that may recur in other systems.

### Stage D — Retrieve and map

Search memory for a schema that may correspond to the target.

Map source elements to target elements, but do not assume a one-to-one match is always possible.

For each proposed correspondence, record:
- source element;
- target element;
- relation being preserved;
- relation that does not transfer;
- confidence;
- evidence.

### Stage E — Infer and predict

Transfer only those relations that are justified.

Ask:
- If this relation holds in the target, what should follow?
- What would contradict the mapping?
- Which conditions must remain true?
- What changes because the target domain is different?

A good analogy generates testable predictions. A weak analogy only produces an appealing story.

### Stage F — Test and revise

Compare predictions with observations or a controlled simulation.

Record:
- predicted state;
- observed state;
- residual / mismatch;
- failed correspondence;
- revised schema;
- confidence change.

The model should be able to reject an analogy. It must not force every new system into an existing pattern.

---

## 4. V-KERNEL / FLOWER MAPPING

This table maps the proposed pipeline to the existing conceptual architecture. It is a functional analogy, not a claim of neural equivalence.

| V-Kernel element | Role in structural vision |
|---|---|
| T1 — Activation | An observation or question activates a search for relevant structure. |
| T2 — Receiver | Collects entities, properties, relations, and context. |
| T3 — Direction | Identifies directed relations, changes, and candidate paths. |
| T4 — Structure | Builds a graph, matrix, schema, or other relational representation. |
| T5 — Boundary | Records domain limits, constraints, and conditions under which mapping is valid. |
| T6 — Balance | Compares source and target relations; checks what is preserved or changed. |
| T7 — Memory | Stores validated schemas, examples, and outcomes. |
| T8 — Shadow | Stores uncertainty, contradictions, missing relations, and prediction error. |
| T9 — Repair | Revises the mapping, schema, or prediction after a failed test. |
| Bindu | Produces a bounded verdict: accept, hold, repair, reject, or unknown. |
| Gate | Controls whether a proposed inference may be used for a consequential action. |
| MemoryAtom | Stores an evidence-backed instance or transition. |
| ShadowAtom | Stores unresolved uncertainty or a failed correspondence. |

### 4.1 Flower +3 / −3 as a research procedure

Use +3 as a forward exploration:
1. What other relations could follow from this structure?
2. What alternative target systems might instantiate it?
3. What predictions would the mapping make?

Use −3 as a backward audit:
1. Which evidence supports each relation?
2. Which assumptions were imported from the source?
3. Which target observations would falsify the mapping?

This is a proposed reasoning protocol. The numbers three-forward and three-backward are design choices in this architecture, not established constants of human cognition.

### 4.2 Bindu verdicts

Use explicit verdicts:

- `ALLOW` — mapping is supported for the stated, limited purpose.
- `HOLD` — insufficient evidence.
- `REPAIR` — mapping may be useful after correction.
- `BLOCK` — mapping conflicts with evidence or violates a constraint.
- `UNKNOWN` — evidence is not sufficient to decide.

A mapping may be accepted for generating a hypothesis but not accepted for controlling a real system. The Gate must consider consequence and risk.

---

## 5. A SMALL EXAMPLE — MAGNET, NEURAL NETWORK, ORGANIZATION

### Source: magnet and metal

A simplified relational representation:

```text
Magnet --exerts_influence_on--> Metal
Field_strength --varies_with--> Distance
Metal --changes_position_under--> Net_force
```

### Target A: information network

A possible abstract correspondence:

```text
Process_A --sends_signal_to--> Process_B
Signal_strength --depends_on--> Channel_conditions
Process_B --changes_state_after--> Received_signal
```

Potentially transferable:
- directed influence;
- dependence on conditions;
- a state change in the target.

Not transferable without further evidence:
- the physical field equations;
- the material properties of metal;
- the exact distance law.

### Target B: organization

A possible abstract correspondence:

```text
Role_A --influences_decision_of--> Role_B
Influence --depends_on--> Authority_and_context
Role_B --changes_action_after--> Decision
```

Potentially transferable:
- directed influence;
- conditions that modulate influence;
- downstream state change.

Not transferable:
- magnetic force;
- physical field strength;
- a claim that people behave like passive particles.

### Lesson

A useful structural analogy preserves selected relations while explicitly marking non-transferable properties.

---

## 6. PROPOSED DATA STRUCTURES

These are proposed schemas for a future implementation. They are not claims about existing GitCube Lab classes.

### 6.1 RelationalSchema

```json
{
  "schema_id": "schema_001",
  "domain": "source_domain",
  "entities": ["A", "B", "C"],
  "relations": [
    {
      "type": "influences",
      "from": "A",
      "to": "B",
      "directional": true,
      "evidence": ["observation_01"]
    }
  ],
  "constraints": ["constraint_01"],
  "known_limits": ["limit_01"],
  "confidence": 0.0
}
```

### 6.2 StructuralMapping

```json
{
  "mapping_id": "mapping_001",
  "source_schema_id": "schema_001",
  "target_domain": "target_domain",
  "correspondences": [
    {
      "source_relation": "influences(A,B)",
      "target_relation": "sends_signal(X,Y)",
      "preserved_feature": "directed_influence",
      "confidence": 0.0,
      "evidence": []
    }
  ],
  "non_transferable_features": [],
  "assumptions": [],
  "verdict": "HOLD"
}
```

### 6.3 PredictionRecord

```json
{
  "prediction_id": "prediction_001",
  "mapping_id": "mapping_001",
  "predicted_outcome": "target_state_change",
  "observed_outcome": null,
  "residual": null,
  "result": "UNTESTED",
  "evidence": []
}
```

### 6.4 PatternAtom — proposal

A future PatternAtom could store a reusable relational schema, the domains in which it was tested, mappings that succeeded or failed, and the limits of transfer.

Do not label a pattern “universal” because it worked in two examples. Track the number and diversity of independent tests.

---

## 7. EXPERIMENTAL PLAN — TEST THE MECHANISM, NOT THE METAPHOR

### Experiment 1 — Surface similarity versus relational similarity

Create two groups of tasks:

- high surface similarity, different relational structure;
- low surface similarity, same relational structure.

Measure whether participants choose the structurally correct match.

**Question:** Do people follow relations when surface appearance is misleading?

### Experiment 2 — Cross-domain transfer

Train participants on a source system, then test them on a target system with different objects and vocabulary but the same relational structure.

Example:
- source: a simple physical flow system;
- target: a computer network or an abstract organization chart.

Measure:
- mapping accuracy;
- time to solve;
- confidence;
- quality of predictions;
- ability to identify non-transferable features.

### Experiment 3 — Prediction, not just recognition

After mapping a source to a target, ask participants to predict an unseen target outcome.

Then reveal the outcome.

This is critical: correct prediction is stronger evidence of useful structural transfer than saying two systems “look similar.”

### Experiment 4 — Counterexample and rejection

Give participants an attractive but invalid analogy.

Measure whether they can identify the relation that fails.

A good structural-vision system must know when not to transfer a pattern.

### Experiment 5 — Schema memory

Test whether learning a relational schema improves performance on a later task with new surface features.

Compare:
- no prior schema;
- a relevant schema;
- an irrelevant but visually similar schema.

### Recommended metrics

- relational mapping accuracy;
- prediction accuracy;
- false analogy rate;
- rejection accuracy;
- transfer to unseen domains;
- time and number of hints;
- confidence calibration;
- robustness to changed surface features.

Do not treat speed alone as intelligence. A faster system that confidently transfers a false analogy is worse.

---

## 8. HOW TO CONNECT THIS TO AI AND GITCUBE LAB

The practical development path should be incremental.

### Step 1 — Build a relational graph representation

Represent each task as:
- typed nodes;
- typed directed edges;
- constraints;
- observations;
- expected outcomes.

### Step 2 — Build a schema extractor

Start with explicit, hand-authored schemas. Do not begin by claiming autonomous discovery.

### Step 3 — Build a mapping scorer

Score candidate mappings by:
- relation preservation;
- direction preservation;
- constraint compatibility;
- evidence coverage;
- contradiction count;
- domain-specific limits.

### Step 4 — Add Shadow

For every mapping, store:
- unsupported correspondences;
- missing relations;
- conflicting evidence;
- prediction residuals;
- alternative mappings.

### Step 5 — Add PatternAtom memory

Store only tested schemas and retain their validation history. Separate:
- proposed;
- tested once;
- replicated;
- failed;
- domain-limited.

### Step 6 — Add Gate

A mapping that is useful for exploration must not automatically authorize a real-world action. Require explicit validation and human approval for consequential commits.

### Step 7 — Benchmark against baselines

Compare the V-Kernel approach with:
- surface-feature matching;
- graph matching;
- a simple rule-based analogy baseline;
- a standard machine-learning baseline where appropriate;
- human performance.

Use held-out tasks and domains. Avoid evaluating only on examples used to design the system.

---

## 9. FAILURE MODES — PRION AUDIT

The system must actively guard against these errors:

1. **Surface capture:** matching appearance instead of relations.
2. **Overgeneralization:** assuming one successful analogy applies everywhere.
3. **False causality:** treating correlation or sequence as causal influence.
4. **Domain collapse:** importing physical laws into social or computational systems without justification.
5. **Confirmation bias:** searching only for evidence that supports the mapping.
6. **Premature truth filling:** replacing missing information with a confident story.
7. **Metric gaming:** optimizing a score while losing meaningful validity.
8. **Memory contamination:** storing an untested analogy as a verified pattern.
9. **Overconfidence:** reporting confidence without calibration.
10. **Action leakage:** allowing a speculative mapping to trigger a consequential action.

PRION audit rule:

> A resemblance is a candidate relation, not proof. A mapping is a hypothesis until it survives a test.

---

## 10. RELATION TO IMAGINATION

For this project, imagination can be studied as a set of functional capacities:

- recombining remembered elements;
- simulating a situation that is not currently present;
- extracting relational structure;
- mapping a structure to a new domain;
- predicting possible consequences;
- revising the imagined model after contradiction.

This does not mean imagination is reducible to one simple algorithm. Human imagination also involves emotion, goals, perception, memory, bodily state, language, and social context.

The proposed V-Kernel model focuses on one tractable part: **relational abstraction and transfer**.

---

## 11. OPEN QUESTIONS FOR THE NEXT AI

1. Which cognitive-science experiments most directly separate surface similarity from relational similarity?
2. What is the strongest evidence that the rostrolateral prefrontal cortex contributes to relational integration?
3. How do hippocampal and prefrontal systems contribute differently to schema retrieval, recombination, and transfer?
4. Which computational models perform analogical mapping across genuinely different domains?
5. Can graph-based schemas represent the same relations without erasing domain-specific meaning?
6. How should uncertainty and non-transferable properties be encoded?
7. What benchmark would distinguish structural transfer from memorization?
8. Can the same schema improve prediction in a new domain, not merely classification?
9. How can a model learn to reject an attractive but invalid analogy?
10. Which parts of T1–T9 are useful engineering abstractions, and which should be changed after experiments?

---

## 12. RESEARCH REFERENCES TO VERIFY AND EXTEND

The following references are starting points. The next AI should verify bibliographic details, retrieve the full papers where possible, and inspect methods and limitations before making stronger claims.

1. **Hobeika, L., et al. (2016).** Meta-analysis of functional neuroimaging studies of relational reasoning. Relevant to shared neural contributions across relational tasks and the rostrolateral prefrontal cortex.
2. **Parsons, L. M., and colleagues.** Work/review on the neural correlates of analogy component processes. Relevant to retrieval, mapping, inference, and schema induction.
3. **Gentner, D.** Structure-mapping theory and research on analogical reasoning. Relevant to the distinction between object similarity and relational correspondence.
4. **Holyoak, K. J., and Thagard, P.** Research on analogical mapping and constraints on analogy. Relevant to systematicity and competing correspondences.
5. **Kemp, C., and Tenenbaum, J. B.** Research on the discovery of structural form. Relevant to how people infer abstract relational systems from examples.

Do not invent DOI numbers, page ranges, or exact titles if they have not been verified. Add stable links and full citation details only after checking the source.

---

## 13. IMPLEMENTATION RULES

- Keep raw observations separate from inferred relations.
- Keep source-domain and target-domain entities separate.
- Record every mapping and its evidence.
- Preserve non-transferable properties.
- Use uncertainty explicitly.
- Make predictions before revealing outcomes.
- Test on unseen examples.
- Store failures as valuable memory, not as noise.
- Require a falsification path for every structural hypothesis.
- Keep the human Gate for consequential actions.

### Final boot statement

**The object changes; the relation may persist.**

The research task is to discover when that persistence is real, when it is only an attractive resemblance, and how a cognitive or computational system can test the difference.

Flower is the proposed map of candidate relations.  
Shadow records what does not fit.  
Memory preserves tested schemas and their limits.  
Bindu produces a bounded verdict.  
Gate prevents an unverified analogy from becoming an uncontrolled action.

**Do not claim to have modeled human imagination completely. Build and test one measurable capability: cross-domain relational transfer.**
