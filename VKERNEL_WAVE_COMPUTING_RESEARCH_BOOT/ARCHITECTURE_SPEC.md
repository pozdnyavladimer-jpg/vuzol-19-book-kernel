# Architecture Specification

## 1. System layers

### 1.1 Wave Field
Input signal and medium dynamics. A field snapshot may include amplitude, phase, displacement, intensity, frequency, or other medium-specific measurements.

### 1.2 State Vector
A normalized, versioned representation of the measured field. Example:

```json
{
  "state_id": "S-0001",
  "medium": "simulated_plate",
  "frequency": 15.224,
  "amplitude_scale": 1.0,
  "boundary_model": "dirichlet_laplacian_proxy",
  "features": {
    "nodal_pixel_fraction": 0.0,
    "region_count": 0
  }
}
```

The example values are placeholders; they must be replaced by measured or computed values.

### 1.3 Nodal / Feature Extraction
Possible features:
- nodal contour coordinates,
- connected positive / negative regions,
- region areas and area ratios,
- modal coefficients,
- amplitude and phase maps,
- spatial correlation,
- sensitivity to excitation position.

Do not equate a zero crossing in one sampled phase with a complete physical nodal structure without checking the mode / time dependence.

### 1.4 Geometric Representation
Represent regions as a graph:
- nodes = regions / states,
- edges = adjacency or allowed transition,
- node attributes = area, centroid, mode energy, confidence,
- edge attributes = boundary length, transition cost, compatibility.

Candidate layouts:
- regular grid,
- equal-area partition,
- random graph / partition,
- Fibonacci recursive split,
- Sri-inspired spatial graph.

### 1.5 Flower Gate
Suggested verdicts:
- `ALLOW` — constraints satisfied;
- `HOLD` — insufficient evidence or unstable result;
- `REPAIR` — candidate can be corrected;
- `BLOCK` — violates a hard constraint.

Gate input:
- current state,
- candidate next state,
- transition cost,
- confidence,
- stability metrics,
- safety constraints,
- Shadow summary.

Gate must be deterministic for a fixed input and versioned policy, unless stochasticity is explicitly part of the experiment.

### 1.6 Shadow Memory
Shadow is an explicit data structure, not a metaphorical assertion about the material.

Minimum record:
```json
{
  "event_id": "E-0001",
  "previous_state_id": "S-0001",
  "next_state_id": "S-0002",
  "transition_type": "frequency_change",
  "features_before": {},
  "features_after": {},
  "timestamp_or_step": 1,
  "weight": 1.0
}
```

Possible memory update:
\[
S_{t+1} = \lambda S_t + \alpha \Phi(x_t, x_{t-1})
\]

- \(0 \leq \lambda \leq 1\): decay.
- \(\alpha\): update gain.
- \(\Phi\): encoded transition trace.

A separate feedback function may allow Shadow to influence a controllable parameter, such as drive amplitude, frequency, damping, or a programmable boundary. This feedback must be ablated and compared with a no-memory baseline.

### 1.7 Bindu
Bindu returns one of:
- `COMMIT`
- `HOLD`
- `REPAIR`
- `BLOCK`

The Bindu verdict is a software decision unless a physical actuator is explicitly implemented.

## 2. Data flow

```text
raw_input
  -> medium_response
  -> state_vector
  -> feature_map
  -> geometric_graph
  -> gate_evaluation
  -> shadow_update
  -> bindu_verdict
  -> output + audit_log
```

## 3. Required invariants

1. Same input, model version, and parameters produce reproducible output within numerical tolerance.
2. Every state has a source and parameter record.
3. Every Gate verdict includes reason codes.
4. Shadow updates are logged and can be replayed.
5. Memory feedback can be disabled for ablation.
6. Geometry baselines are compared using the same input data and evaluation budget.
7. No external action is committed without the required human approval.

## 4. Suggested reason codes

- `INSUFFICIENT_SIGNAL`
- `UNSTABLE_MODE`
- `BOUNDARY_MISMATCH`
- `HIGH_TRANSITION_COST`
- `HISTORY_CONFLICT`
- `LOW_CONFIDENCE`
- `SAFETY_CONSTRAINT`
- `BASELINE_NOT_BEATEN`
