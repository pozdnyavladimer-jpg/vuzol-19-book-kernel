# 24 — WT-HYP-002: First Reproducible Experiment

**Status:** `OBSERVED` for this toy state-machine example; `HYPOTHESIS` remains open as a general research claim.  
**Target repository path:** `world_theory/WORLD_THEORY_BOOT/24_WT_HYP_002_FIRST_EXPERIMENT.md`  
**Executable companion:** `WT_HYP_002_noncommuting_transitions.py`

## 1. Question

For two state transitions `T_ship` and `T_cancel`, does reversing their order change the final state when both are applied to the same initial state?

This is a narrow test of order dependence in a software state machine. It is not evidence that all natural or physical processes are noncommutative.

## 2. Defined system

A minimal order-processing state machine:

- order is paid;
- order is pending;
- one item is in stock;
- `T_ship` ships only a paid, pending order when stock is available;
- `T_cancel` cancels only an order that is still pending.

Initial state:

```json
{
  "order_id": "ORDER-001",
  "payment_status": "paid",
  "order_status": "pending",
  "stock": 1,
  "shipped": false,
  "cancelled": false
}
```

## 3. Operations

- `T_ship(x)`: if paid, pending and stock > 0, decrement stock and set status to shipped.
- `T_cancel(x)`: if status is pending, set status to cancelled.

The operations are deterministic and use the same initial state. No random numbers, external services or clock values are involved.

## 4. Results

### Order A: ship, then cancel

```json
{
  "order_id": "ORDER-001",
  "payment_status": "paid",
  "order_status": "shipped",
  "stock": 0,
  "shipped": true,
  "cancelled": false
}
```

### Order B: cancel, then ship

```json
{
  "order_id": "ORDER-001",
  "payment_status": "paid",
  "order_status": "cancelled",
  "stock": 1,
  "shipped": false,
  "cancelled": true
}
```

**Same final state:** `false`  
**Noncommuting for this initial state:** `true`

The outcomes differ because the first operation changes `order_status`, which is a guard condition for the second operation.

## 5. Invariant checks

| Invariant | Result |
|---|---|
| Stock never becomes negative | `True` |
| An order is not both shipped and cancelled | `True` |
| Stock accounting is consistent in each outcome | `True` |

All three checks passed in this run.

## 6. Interpretation

The experiment demonstrates a precise, limited statement:

> In this state machine and for this initial state, `T_cancel(T_ship(x))` is not equal to `T_ship(T_cancel(x))`.

The order effect is caused by a shared state variable (`order_status`) and conditional guards. This is a software-level mechanism, not a universal physical principle.

The example also illustrates why a transition system needs explicit preconditions, state variables and invariants. Merely listing two operations is insufficient to predict the result; their interaction through state must be specified.

## 7. Falsification and next tests

The narrow claim for this exact example would be contradicted if a correct independent implementation, using the stated initial state and operation definitions, produced identical canonical final states for both orders.

To test the broader hypothesis responsibly:

1. enumerate multiple initial states (unpaid, already cancelled, no stock, multiple stock);
2. identify which states satisfy both operations' preconditions;
3. compare both operation orders for every state;
4. distinguish states where operations are inapplicable from states where they genuinely interact;
5. test additional operation pairs from real project workflows;
6. preserve counterexamples where the order does not matter.

A general claim should be narrowed to: **operation order can affect the result when operations interact through shared state, guards, constraints or side effects.** It should not claim that every pair of operations is order-dependent.

## 8. Flower Gate research trace

- `STATE`: paid, pending order; stock = 1.
- `PRESSURE`: determine whether transition order matters.
- `SHADOW`: shared guard variable `order_status`.
- `CANDIDATE TRANSITION`: compare `T_cancel(T_ship(x))` and `T_ship(T_cancel(x))`.
- `GATE`: deterministic definitions and invariant checks pass.
- `BINDU`: freeze the initial state and transition rules.
- `COMMIT`: execute both sequences.
- `MEMORY`: record both outputs and the scope-limited conclusion.

## 9. MemoryAtom

```yaml
memory_atom_id: WT-MEM-002-001
state_before: "paid, pending, stock=1"
transition: "compare ship→cancel with cancel→ship"
state_after:
  ship_then_cancel: "shipped, stock=0"
  cancel_then_ship: "cancelled, stock=1"
observed_consequence: "final states differ"
evidence_refs:
  - "WT_HYP_002_noncommuting_transitions.py"
uncertainty: "toy model; no claim about other domains"
claim_status_change: "example-specific order dependence observed"
reason_for_update: "deterministic execution and invariant checks"
```

## 10. Conclusion

`WT-HYP-002` has passed a first demonstration test in a deliberately small software model. The result is useful because the mechanism is explicit and reproducible. It does **not** establish a universal law. The next meaningful step is to test operation pairs drawn from actual GitCube OS or V-Kernel workflows and compare their orderings under documented invariants.
