from copy import deepcopy
import json

INITIAL = {
    "order_id": "ORDER-001",
    "payment_status": "paid",
    "order_status": "pending",
    "stock": 1,
    "shipped": False,
    "cancelled": False,
}

def ship(state):
    """Ship only a paid, pending order when stock is available."""
    s = deepcopy(state)
    if (
        s["payment_status"] == "paid"
        and s["order_status"] == "pending"
        and s["stock"] > 0
    ):
        s["stock"] -= 1
        s["order_status"] = "shipped"
        s["shipped"] = True
    return s

def cancel(state):
    """Cancel only an order that is still pending."""
    s = deepcopy(state)
    if s["order_status"] == "pending":
        s["order_status"] = "cancelled"
        s["cancelled"] = True
    return s

def canonical(state):
    """Stable representation for comparison."""
    return json.dumps(state, sort_keys=True, separators=(",", ":"))

def run_experiment():
    ship_then_cancel = cancel(ship(INITIAL))
    cancel_then_ship = ship(cancel(INITIAL))

    result = {
        "initial_state": INITIAL,
        "ship_then_cancel": ship_then_cancel,
        "cancel_then_ship": cancel_then_ship,
        "same_final_state": canonical(ship_then_cancel) == canonical(cancel_then_ship),
        "noncommuting_in_this_initial_state": canonical(ship_then_cancel) != canonical(cancel_then_ship),
        "invariants": {
            "stock_never_negative": (
                ship_then_cancel["stock"] >= 0 and cancel_then_ship["stock"] >= 0
            ),
            "shipped_and_cancelled_not_both_true": not (
                (ship_then_cancel["shipped"] and ship_then_cancel["cancelled"])
                or (cancel_then_ship["shipped"] and cancel_then_ship["cancelled"])
            ),
            "stock_conserved_per_outcome": (
                ship_then_cancel["stock"] + int(ship_then_cancel["shipped"]) == INITIAL["stock"]
                and cancel_then_ship["stock"] + int(cancel_then_ship["shipped"]) == INITIAL["stock"]
            ),
        },
    }
    return result

if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2))
