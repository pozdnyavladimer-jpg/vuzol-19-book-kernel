# 257 --- EXPERIENCE-TO-ROUTE ADAPTATION

## Pattern Memory, Self-State Neuron and Cross-Task Learning for V-Kernel

**Document type:** World Theory / Flower Gate Core architecture
proposal\
**Status:** Research concept with synthetic numerical demonstration\
**Version:** 1.0\
**Companion document:** `256_SRI_ADAPTIVE_MATHEMATICAL_ROUTER_BOOT.md`\
**Purpose:** Define how an AI Router can use verified experience from
previous tasks to recognize recurring structures in new tasks, change
its computational route, and preserve the reason for that change.

------------------------------------------------------------------------

## 1. Why this document exists

Document 256 defines the **Sri Adaptive Mathematical Router**: how an AI
should describe a problem, choose mathematical tools, execute a route,
verify the result, and preserve uncertainty.

This document extends that architecture with a more specific question:

> Can the system learn from the structure of previous results and use
> that experience to choose a better route for a different, previously
> unseen task?

The goal is not merely to remember answers. The goal is to remember
**conditions, methods, outcomes, failures and reasons**, then use those
records to influence future decisions.

The proposed mechanism is called **Experience-to-Route Adaptation**.

It has four central ideas:

1.  A result becomes structured memory.
2.  Similar patterns can be detected across different task domains.
3.  A learned pattern can influence the next route.
4.  The new result is independently checked and may update or weaken the
    learned pattern.

This is a research proposal. It does not claim that the existing GitCube
Lab repository already implements the full mechanism described here.

------------------------------------------------------------------------

## 2. Relationship to document 256

Document 256 and document 257 have complementary responsibilities.

  -----------------------------------------------------------------------
  Document                Main question           Responsibility
  ----------------------- ----------------------- -----------------------
  256 --- SRI Adaptive    How should a            Problem intake,
  Mathematical Router     mathematical task be    mathematical method
                          routed and verified?    selection, +3/−3,
                                                  execution, Gate, Bindu

  257 ---                 How should previous     Pattern discovery,
  Experience-to-Route     experience change       cross-task transfer,
  Adaptation              future routing?         adaptive memory,
                                                  self-state tracking
  -----------------------------------------------------------------------

The combined conceptual pipeline is:

``` text
TASK
  ↓
256: PROBLEM INTAKE AND SRI ROUTING
  ↓
CURRENT TASK FEATURES
  ↓
257: EXPERIENCE / PATTERN MEMORY LOOKUP
  ↓
CANDIDATE ROUTE ADJUSTMENT
  ↓
256: EXECUTION AND INDEPENDENT GATE
  ↓
VERIFIED RESULT OR UNRESOLVED SHADOW
  ↓
257: MEMORY AND PATTERN UPDATE
  ↓
NEXT TASK
```

Document 256 describes the computational and verification discipline.
Document 257 describes how experience changes the choice of future
computation.

Do not merge their roles into one undifferentiated process.

------------------------------------------------------------------------

## 3. The central distinction: remembering an answer vs remembering a pattern

A simple answer memory stores:

-   the task;
-   the selected method;
-   the answer.

A useful adaptive memory must additionally store:

-   structural features of the task;
-   assumptions and constraints;
-   which methods were tried;
-   the quality of each result;
-   the cost of each method;
-   the independent verification result;
-   why a method succeeded or failed;
-   where the experience may or may not transfer.

For example, remembering that SVD solved one polynomial fitting problem
is not enough.

A more useful memory is:

> When a least-squares problem has a severely ill-conditioned design
> matrix, normal equations may lose numerical accuracy; compare a more
> stable factorization such as QR or SVD, inspect residuals and
> coefficient sensitivity, and check whether the parameters are
> identifiable.

This statement can be relevant to polynomial fitting, sensor
calibration, control models and other domains. The domain changes; the
mathematical structure may remain similar.

**The transferable object is not the old answer. It is the verified
relationship between task features, method choice and outcome.**

------------------------------------------------------------------------

## 4. Four memory roles

The architecture should keep four record types conceptually separate.

### 4.1 MemoryAtom --- a recorded state or result

In the current GitCube Lab implementation, `memory/atom.py` defines a
`MemoryAtom` dataclass created from a report.

The implementation records fields including:

-   `kind`, `version`, `verdict`;
-   `dna` and normalized `dna_key`;
-   `band`, `phase_dir`, `phase_state`;
-   `baseline` and `metrics`;
-   extracted Flower geometry (`petal_area` and points);
-   `crystal_key`, `strength`, timestamps;
-   `context` and `atom_id`.

It also derives a phase direction from changes in risk, spectral entropy
and CUSUM-related metrics. The phase state is calculated from the band
and phase direction.

The atom can be serialized and converted to a compact state vector.

**Interpretation:** MemoryAtom is a structured record of a system
report/state. It is not, by itself, a general-purpose memory of
mathematical methods or a mechanism that discovers cross-domain
scientific laws.

Source: - `memory/atom.py` ---
https://github.com/pozdnyavladimer-jpg/gitcube-lab/blob/main/memory/atom.py

### 4.2 TransitionRecord --- a recorded change

In `memory/transitions.py`, GitCube Lab defines `TransitionRecord` and
`TransitionStore`.

A transition record stores:

-   task ID and action;
-   source DNA, phase state, risk and verdict;
-   destination DNA, phase state, risk and verdict;
-   risk delta;
-   timestamp.

`TransitionStore` appends records to a JSON Lines file and can load the
stored transitions.

**Interpretation:** This record answers: what action was taken, what
state came before it, and what state followed?

It is a basis for learning from consequences, but it does not
automatically establish causation. A reduction in risk after an action
is an observed association unless the experiment controls other changing
factors.

Source: - `memory/transitions.py` ---
https://github.com/pozdnyavladimer-jpg/gitcube-lab/blob/main/memory/transitions.py

### 4.3 ShadowAtom --- unresolved residual or uncertainty

ShadowAtom is part of the wider V-Kernel / Flower Gate conceptual
architecture.

It should preserve:

-   failed routes;
-   missing evidence;
-   uncertain assumptions;
-   unidentifiable parameters;
-   contradictory measurements;
-   unexpected consequences;
-   reasons a pattern may not transfer.

Do not turn every failure into a permanent rule. Preserve it as evidence
that may need further testing.

This document proposes how Shadow information should be used by adaptive
routing. It does not claim that the cited GitCube Lab files already
implement a complete general-purpose ShadowAtom store.

### 4.4 PatternAtom --- a proposed new memory type

**PatternAtom is a proposal in this document, not an existing class
confirmed in the cited repository files.**

Its purpose is to store a reusable relationship between task features,
method behavior and verified outcomes.

Suggested fields:

``` yaml
pattern_atom:
  pattern_id: ""
  feature_signature: {}
  discovered_structure: ""
  applicable_conditions: []
  excluded_conditions: []
  candidate_methods: []
  observed_outcomes: {}
  verification_evidence: []
  sample_count: 0
  confidence: "preliminary"
  known_failures: []
  source_memory_atoms: []
  source_transitions: []
  last_validated: null
```

A PatternAtom should retain links to the MemoryAtoms and transitions
from which it was inferred. It should not erase the underlying evidence.

------------------------------------------------------------------------

## 5. Existing GitCube Lab mechanism: what is already present

The current `agent/memory_policy.py` contains a limited but important
form of adaptive behavior.

It:

1.  maps recognized mutator names to action families;
2.  reads transition history;
3.  optionally filters by `dna_key`;
4.  compares `from_risk` with `to_risk`;
5.  calculates success rate and average risk gain;
6.  combines them into a score;
7.  predicts the historically best action family;
8.  ranks available mutators so the predicted action is tried first.

The implemented score is:

\[ `\text{score}`{=tex} = `\text{success\_rate}`{=tex} +
`\text{avg\_risk\_gain}`{=tex} \]

The code can use a matching DNA key and falls back to global transition
history when no local history is available.

Source: - `agent/memory_policy.py` ---
https://github.com/pozdnyavladimer-jpg/gitcube-lab/blob/main/agent/memory_policy.py

### What this implementation demonstrates

It demonstrates a practical first step:

> Previous transition outcomes can influence the order in which the
> system tries future actions.

### What it does not yet demonstrate

The cited code does not establish that GitCube Lab already:

-   discovers arbitrary mathematical patterns from raw numerical data;
-   clusters unrelated problem domains;
-   creates PatternAtom records;
-   learns general mathematical solver selection;
-   proves causal effectiveness of a mutator;
-   implements the Self-State Neuron proposed below.

Keep this distinction explicit when describing repository capabilities.

------------------------------------------------------------------------

## 6. Proposed mechanism: Experience-to-Route Adaptation

The proposed mechanism has six stages.

### Stage 1 --- Observe the task

Extract a feature representation from the current task.

Depending on the problem, features may include:

-   matrix singular values;
-   condition number;
-   rank or estimated rank;
-   residual distribution;
-   sparsity and density;
-   graph connectivity;
-   cycle structure;
-   constraint density;
-   noise level;
-   convergence behavior;
-   resource requirements.

Feature extraction must be appropriate to the task. Do not force every
task into one universal feature vector.

### Stage 2 --- Search memory

Search MemoryAtoms and TransitionRecords for prior cases with compatible
structural features.

Do not rely only on task names. Different names may hide the same
mathematical structure; similar names may hide different structures.

### Stage 3 --- Discover candidate patterns

Group or compare prior cases using measurable features.

Possible techniques include:

-   normalized feature distance;
-   clustering;
-   nearest-neighbor retrieval;
-   statistical grouping;
-   rule induction;
-   graph pattern matching.

A cluster is not automatically a meaningful scientific category. The
system must test whether the grouping predicts method performance on
unseen cases.

### Stage 4 --- Propose a route

Use the candidate PatternAtom to adjust the route ranking.

The pattern is a recommendation, not an unconditional command.

For example:

-   high matrix condition number → consider QR/SVD or regularization;
-   sparse graph with nonnegative weights → consider Dijkstra;
-   graph with negative edges → consider Bellman--Ford and check for
    negative cycles;
-   high noise and weak identifiability → request more data or report
    uncertainty.

### Stage 5 --- Verify independently

Use the Gate discipline from document 256.

Check:

-   whether the pattern's conditions actually apply;
-   whether the method's assumptions hold;
-   whether the result is accurate;
-   whether the result is stable;
-   whether parameters are identifiable;
-   whether the new result supports or contradicts the pattern.

A small residual alone is not sufficient proof that parameters are
reliable.

### Stage 6 --- Update memory

Record:

-   the new task features;
-   retrieved patterns;
-   selected method;
-   alternative methods tested;
-   outcome and cost;
-   independent Gate result;
-   any contradiction or limitation.

A new example may strengthen a pattern, weaken it, split it into
sub-patterns or create a new Shadow record.

------------------------------------------------------------------------

## 7. Numerical demonstration: learning a pattern across task domains

A synthetic experiment was conducted to explore this idea.

### 7.1 Problem design

Four application labels were used to create different task families:

-   robot motion;
-   sensor fusion;
-   network model;
-   growth forecast.

The Router was not given these domain labels as input to its clustering
process.

Each task generated a numerical least-squares system with a different
matrix structure. Two candidate solvers were compared:

-   normal equations;
-   SVD-based least squares.

The observable feature representation used numerical properties of the
matrix, including:

-   logarithm of the condition number;
-   a singular-value-based collinearity indicator;
-   matrix value dynamic range.

The first 40 generated cases were used to discover clusters and estimate
a method preference per cluster. The remaining 20 cases were held out
for evaluation.

### 7.2 What was discovered

Unsupervised clustering separated the training cases into three groups.
The groups had different average condition levels and different observed
solver behavior.

A practical tie rule preferred the simpler normal-equations method when
the two methods' average training errors were effectively equal.
Otherwise, the cluster selected the method with the lower average
observed coefficient error.

The resulting learned policy selected:

-   SVD for two clusters;
-   normal equations for one cluster.

### 7.3 Held-out results

On 20 unseen synthetic cases:

  Strategy                                               Mean relative coefficient error
  ---------------------------------------------------- ---------------------------------
  Fixed normal-equations baseline                                               3.324502
  Unsupervised-pattern memory Router                                            3.021569
  Oracle reference: best of the two methods per case                            1.342286

The learned Router selected SVD in 14 of 20 held-out cases.

The mean error improved by approximately 9.1% compared with the fixed
normal-equations baseline.

### 7.4 Interpretation and limitations

This is a preliminary demonstration, not proof of general adaptive
intelligence.

Important limitations:

1.  The data were synthetically generated.
2.  The candidate solvers were known in advance.
3.  The features were selected by the experiment designer. The Router
    did not invent the feature vocabulary from raw data.
4.  Clustering discovered groups in the selected feature space; it did
    not discover a universal law.
5.  Only 40 training and 20 held-out examples were used.
6.  SVD can also produce large errors when the problem is severely
    ill-conditioned and noisy.
7.  The oracle result is a reference that chooses the better of two
    methods after seeing each case; it is not a deployable Router.
8.  Results depend on the random data generator and experimental
    settings.

The useful result is narrower:

> A system can group tasks by numerical structure without using their
> application labels, then use the observed outcomes of those groups to
> influence method selection on new cases.

The next test should use more samples, multiple noise levels, different
matrix families, repeated random seeds and stronger baselines.

------------------------------------------------------------------------

## 8. Why residuals and identifiability belong in Shadow

A numerical method can return a small residual while the recovered
coefficients remain unreliable.

This happens when multiple parameter combinations explain the observed
data almost equally well.

Therefore, PatternAtom should not store only:

-   method;
-   residual;
-   success/failure.

It should also preserve:

-   condition number or rank estimate;
-   parameter sensitivity;
-   noise assumptions;
-   uncertainty intervals where available;
-   identifiability checks;
-   evidence that the result generalizes.

In V-Kernel language:

-   **MemoryAtom:** records the computed state and metrics.
-   **TransitionRecord:** records the route and its observed
    consequence.
-   **Shadow:** preserves unresolved instability and missing
    information.
-   **PatternAtom:** proposes a reusable relationship between features
    and outcomes.
-   **Gate:** decides whether the evidence supports accepting the
    result.

A pattern that predicts a method but ignores identifiability is
incomplete.

------------------------------------------------------------------------

## 9. Self-State Neuron --- proposed controller of adaptive strategy

The **Self-State Neuron** is a proposed functional component, not a
claim of biological equivalence or subjective consciousness.

Its job is to maintain a compact model of the Router's current operating
state.

Suggested fields:

``` yaml
self_state:
  current_goal: ""
  active_route: ""
  previous_route: ""
  retrieved_patterns: []
  reason_for_route_choice: ""
  available_methods: []
  known_capabilities: []
  known_limitations: []
  current_uncertainties: []
  gate_status: "HOLD"
  next_required_check: ""
```

It should answer:

1.  What am I trying to solve?
2.  Which route am I using?
3.  Why did I select it?
4.  Which previous experiences influenced the selection?
5.  What evidence supports that transfer?
6.  What could make the pattern inapplicable?
7.  What must be checked before accepting the result?

This makes strategy changes explicit and auditable.

It does not establish that the AI has subjective experience or
human-like consciousness. It is a functional model of its own process.

------------------------------------------------------------------------

## 10. Flower / +3 / −3 / Gate integration

The adaptive memory process fits the Flower architecture as follows.

### Flower scan

Identify the current task's structure and candidate routes.

### Memory resonance

Retrieve prior MemoryAtoms, TransitionRecords and PatternAtoms with
compatible features.

### +3 --- forward propagation

Use retrieved patterns to propose routes and estimate possible
consequences.

### −3 --- backward audit

Check whether the pattern's prerequisites, assumptions and limits are
satisfied in the current task.

### Shadow

Preserve mismatches, uncertainty, failed predictions and missing
evidence.

### Gate

Accept, hold, repair, block or mark unknown according to the evidence.

### Bindu

Integrate the result, verification record and route decision.

### Memory update

Store the new result and update the supporting or contradicting evidence
for the pattern.

The pattern must never bypass Gate simply because it worked before.

------------------------------------------------------------------------

## 11. Pattern confidence and lifecycle

A pattern should not become trusted after one successful example.

Suggested lifecycle:

1.  **CANDIDATE** --- a possible relationship was noticed.
2.  **PRELIMINARY** --- repeated examples support it, but coverage is
    limited.
3.  **VALIDATED** --- it predicts outcomes on held-out cases under
    stated conditions.
4.  **CONDITIONAL** --- it is valid only within a documented range or
    domain.
5.  **CONTRADICTED** --- new evidence conflicts with the pattern.
6.  **RETIRED** --- it is no longer used for routing, but remains in
    history.

Confidence should depend on more than sample count:

-   diversity of test cases;
-   independent validation;
-   robustness to noise;
-   repeatability;
-   out-of-distribution behavior;
-   known counterexamples;
-   quality of the measurement process.

A pattern should retain its conditions and counterexamples. Never turn a
conditional rule into a universal rule by deleting its limits.

------------------------------------------------------------------------

## 12. Proposed evaluation protocol

To test whether Experience-to-Route Adaptation genuinely helps:

1.  Generate or collect multiple task families.
2.  Separate training, validation and held-out test sets before
    learning.
3.  Hide application-domain labels from the pattern discovery algorithm.
4.  Define observable features and document how they are computed.
5.  Allow the system to discover candidate groups or relationships.
6.  Compare adaptive routing against fixed baselines.
7.  Include a strong conventional solver baseline.
8.  Measure accuracy, stability, runtime, memory and verification cost.
9.  Test on domains and distributions not represented in training.
10. Record cases where the learned pattern makes the result worse.
11. Repeat with multiple random seeds.
12. Preserve the full evidence trail.

Important metrics:

-   mean and median error;
-   worst-case error;
-   failure rate;
-   method-selection regret relative to a reference selector;
-   runtime and memory;
-   calibration of confidence;
-   false transfer rate;
-   frequency of correct HOLD / UNKNOWN decisions;
-   cost of independent verification.

A successful result is not merely faster execution. It is improved
decision quality without hiding uncertainty.

------------------------------------------------------------------------

## 13. Implementation roadmap for GitCube Lab / V-Kernel

### Phase 1 --- Use current memory structures

Reuse existing concepts and data where appropriate:

-   `memory/atom.py` for MemoryAtom state records;
-   `memory/transitions.py` for action and state transitions;
-   `agent/memory_policy.py` for the existing action-family scoring and
    ranking behavior.

Do not rewrite these files merely to rename their roles.

### Phase 2 --- Add feature extraction

Create task-specific feature extractors with explicit schemas and tests.
Do not assume that risk, spectral entropy or DNA keys alone describe
every mathematical problem.

### Phase 3 --- Add PatternAtom

Create a separate record type that references source MemoryAtoms and
TransitionRecords. Store conditions, evidence, confidence and known
counterexamples.

### Phase 4 --- Add pattern retrieval

Implement similarity search or clustering over normalized,
task-appropriate features. Keep the feature definitions visible and
versioned.

### Phase 5 --- Add route recommendations

Let patterns influence route ranking, but retain ordinary method
selection and independent Gate checks.

### Phase 6 --- Add Self-State tracking

Record the active route, retrieved patterns, reason for selection,
uncertainty and required checks.

### Phase 7 --- Evaluate generalization

Run held-out and cross-domain tests. Compare against fixed routing and
conventional baselines. Do not claim autonomous pattern discovery until
the implementation and tests demonstrate it.

------------------------------------------------------------------------

## 14. Canonical architecture

``` text
NEW TASK
  ↓
256: PROBLEM INTAKE
  ↓
FEATURE EXTRACTION
  ↓
MEMORY RETRIEVAL
  ├── MemoryAtom: prior states/results
  ├── TransitionRecord: prior changes/consequences
  └── PatternAtom: candidate reusable structures
  ↓
SELF-STATE NEURON
  ↓
CANDIDATE ROUTE RANKING
  ↓
256: COMPUTATION
  ↓
+3 FORWARD CONSEQUENCE SCAN
  ↓
−3 BACKWARD REQUIREMENT AUDIT
  ↓
SHADOW / COUNTEREXAMPLE CHECK
  ↓
INDEPENDENT GATE
  ↓
BINDU VERDICT
  ├── ALLOW → STORE VERIFIED RESULT
  ├── HOLD → REQUEST DATA / RUN MORE TESTS
  ├── REPAIR → CHANGE ROUTE AND RETEST
  ├── BLOCK → STOP
  └── UNKNOWN → PRESERVE UNCERTAINTY
  ↓
PATTERN UPDATE
  ↓
NEXT TASK WITH UPDATED EXPERIENCE
```

------------------------------------------------------------------------

## 15. Boot instructions for the next AI agent

When continuing this architecture:

1.  Read document 256 before implementing the adaptive extension.
2.  Inspect the actual GitCube Lab source before claiming a feature
    exists.
3.  Preserve the current distinction between MemoryAtom,
    TransitionRecord and the proposed PatternAtom.
4.  Treat `memory/atom.py`, `memory/transitions.py` and
    `agent/memory_policy.py` as existing implementation references, not
    as proof that the full proposed architecture already exists.
5.  Do not silently replace current code with a new memory model.
6.  Keep task features, patterns, evidence and confidence explicit.
7.  Never transfer a pattern without checking its applicability
    conditions.
8.  Preserve failed transfers and contradictions in Shadow.
9.  Use independent Gate verification.
10. Keep synthetic demonstrations separate from repository test results.
11. Do not claim consciousness from self-state tracking, memory or
    adaptive routing.
12. Do not automatically commit or apply consequential changes. The
    human operator remains the final Gate for external actions.

**Final principle:**

> Memory preserves experience. PatternMemory extracts reusable
> structure. Self-State tracks the current strategy. Flower proposes
> routes. Shadow preserves what does not fit. Gate checks the evidence.
> Bindu records the verdict. The next task begins with better-informed
> choices, not with blind certainty.
