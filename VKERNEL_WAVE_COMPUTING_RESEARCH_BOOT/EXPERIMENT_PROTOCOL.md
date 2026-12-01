# Experiment Protocol

## Experiment 001 — Does nodal geometry contain Fibonacci-like area ratios?

**Question:** Across shapes and eigenmodes, do adjacent nodal-region areas repeatedly approach Fibonacci ratios more often than suitable controls?

**Status:** preliminary numerical exploration only.

### Current preliminary observations
Earlier exploratory scripts compared an idealized triangular domain and other shapes. They selected best-fitting modes after scanning multiple modes. Such best-of-many selection creates a multiple-comparison bias. Reported near-matches are therefore exploratory and cannot establish a Fibonacci law.

### Improved protocol
1. Fix domain shapes and boundary conditions before running.
2. Compute a declared range of eigenmodes.
3. Extract connected nodal regions with a documented threshold / contour method.
4. Compute region areas.
5. Compare against:
   - Fibonacci ratios,
   - random partitions with matched region count,
   - equal-area partitions,
   - ratios from other recurrences (e.g. constant ratio or Lucas sequence).
6. Use all modes, not only the best mode.
7. Report full distributions, confidence intervals, and sensitivity to grid resolution.
8. Correct for multiple comparisons or use a held-out set of modes.

### Primary metrics
- distribution of adjacent region area ratios,
- distance to nearest candidate ratio,
- rate within predeclared tolerance,
- baseline-adjusted effect size.

## Experiment 002 — Does returning to a prior frequency reproduce the same state?

Sequence:

```text
A -> B -> C -> A
```

Hold geometry, boundary conditions, source location, damping, and numerical solver fixed. Change only the drive frequency.

Measure:
- overlap of nodal masks,
- field correlation,
- modal coefficient difference,
- sensitivity to noise.

**Interpretation:** In a linear, time-invariant, memoryless model, returning to the same input and conditions should reproduce the same steady-state response. Hysteresis or history dependence requires an explicit stateful mechanism or a nonlinear / material memory effect.

## Experiment 003 — Does Shadow feedback improve a task?

Compare four conditions:
1. no Gate, no Shadow;
2. Gate only;
3. Shadow only;
4. Gate + Shadow.

Define a task where history matters (e.g. classify a sequence, detect a transition pattern, or predict a next state under controlled drift).

Shadow update:
\[
S_{t+1}=\lambda S_t+\alpha\Phi(x_t,x_{t-1})
\]

Run a second set where Shadow affects one controllable parameter. Compare with a matched controller that has the same number of parameters but no Fibonacci / Sri structure.

Measure:
- task accuracy,
- stability,
- robustness to noise,
- latency,
- memory cost,
- parameter sensitivity.

## Experiment 004 — Does geometry help beyond a neutral baseline?

Compare on identical data and computational budget:
- regular grid,
- random partition,
- equal-area partition,
- Fibonacci split,
- Sri-inspired graph.

Do not select only the best mode or best parameter after inspecting test data. Use separate development and test sets.

## Reporting template

For each run record:
- experiment ID and code commit,
- environment and library versions,
- random seed,
- domain geometry,
- boundary conditions,
- grid resolution,
- mode indices / drive frequencies,
- excitation position,
- damping,
- feature extraction threshold,
- all results (including failures),
- plots,
- limitations,
- next test.
