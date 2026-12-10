"""
GSL EVA Text Encoder v3 — research prototype.

This module maps observable EVA token-pattern features into the existing
six-dimensional GSL state profile. It does NOT translate Voynich words.

Important:
- Prefix/suffix families are exploratory feature groups, not proven morphemes.
- The 6D mapping is an explicit heuristic, not a learned semantic model.
- Use held-out folios and shuffled baselines before interpreting results.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Iterable, Optional, Sequence

STATE_KEYS = (
    "red_mass", "orange_flow", "yellow_struct",
    "green_balance", "blue_law", "violet_future",
)

PREFIXES = ("qok", "ot", "ok", "qo", "ch", "sh")
SUFFIXES = ("aiin", "edy", "ol", "or", "ar", "al", "ey", "y")

# These weights are deliberately exposed and versioned.
# They encode structural diagnostics only; they are not lexical meanings.
DEFAULT_WEIGHTS = {
    "red_mass": {
        "unparsed_rate": 0.45,
        "rare_token_rate": 0.20,
        "transition_entropy_norm": 0.25,
    },
    "orange_flow": {
        "process_ending_rate": 0.55,
        "transition_diversity": 0.25,
        "position_change_rate": 0.20,
    },
    "yellow_struct": {
        "slot_parse_rate": 0.35,
        "prefix_suffix_coverage": 0.25,
        "repeat_rate": 0.20,
        "position_regularization": 0.20,
    },
    "green_balance": {
        "slot_distribution_balance": 0.35,
        "parse_consistency": 0.30,
        "position_distribution_balance": 0.20,
        "feature_coverage": 0.15,
    },
    "blue_law": {
        "boundary_regularity": 0.35,
        "prefix_suffix_coverage": 0.30,
        "position_regularization": 0.20,
        "slot_parse_rate": 0.15,
    },
    "violet_future": {
        "process_ending_rate": 0.35,
        "transition_diversity": 0.30,
        "unknown_token_rate": 0.20,
        "position_change_rate": 0.15,
    },
}

PROCESS_ENDINGS = {"edy", "ey", "y"}
NODE_ENDINGS = {"ol", "or", "ar", "al", "aiin"}


def _norm_entropy(counts: Counter) -> float:
    n = sum(counts.values())
    k = len(counts)
    if n <= 1 or k <= 1:
        return 0.0
    h = -sum((v / n) * math.log2(v / n) for v in counts.values() if v)
    return min(1.0, h / math.log2(k))


def _balance(counts: Counter) -> float:
    """1 means evenly distributed among observed categories; 0 means one category."""
    if not counts or len(counts) <= 1:
        return 0.0
    p = [v / sum(counts.values()) for v in counts.values()]
    return _norm_entropy(Counter({str(i): v for i, v in enumerate(p)}))


def _parse_token(token: str, prefixes=PREFIXES, suffixes=SUFFIXES) -> dict:
    raw = token.strip().lower()
    prefix = next((p for p in sorted(prefixes, key=len, reverse=True)
                   if raw.startswith(p) and len(raw) > len(p)), "")
    rest = raw[len(prefix):] if prefix else raw
    suffix = next((s for s in sorted(suffixes, key=len, reverse=True)
                   if rest.endswith(s) and len(rest) > len(s)), "")
    root = rest[:-len(suffix)] if suffix else rest
    parsed = bool(prefix or suffix)
    # A token is "slot parsed" only when both outer slots are found.
    full_parse = bool(prefix and suffix and root)
    return {
        "raw": raw, "prefix": prefix, "root": root, "suffix": suffix,
        "parsed": parsed, "full_parse": full_parse,
    }


def encode_eva_to_state_v3(
    text: str | Sequence[str],
    *,
    positions: Optional[Sequence[str]] = None,
    block_type: Optional[str] = None,
    prefixes: Sequence[str] = PREFIXES,
    suffixes: Sequence[str] = SUFFIXES,
    weights: Optional[dict] = None,
) -> dict:
    """
    Encode an EVA string or token sequence into a transparent 6D heuristic.

    positions: optional per-token labels such as LINE_START, LINE_MID,
               PRE_END, LINE_END. Must match token count.
    block_type: optional metadata (LABEL, PARAGRAPH, etc.). It is returned
                as metadata but is NOT used to force a desired vector.
    """
    if isinstance(text, str):
        tokens = re.findall(r"[A-Za-z0-9*]+", text.lower())
    else:
        tokens = [str(t).strip().lower() for t in text if str(t).strip()]

    n = len(tokens)
    if positions is not None and len(positions) != n:
        raise ValueError("positions must have the same length as tokens")
    if positions is None:
        pos = ["UNKNOWN"] * n
    else:
        pos = [str(p).upper() for p in positions]

    parsed = [_parse_token(t, prefixes, suffixes) for t in tokens]
    prefix_counts = Counter(p["prefix"] or "NONE" for p in parsed)
    suffix_counts = Counter(p["suffix"] or "NONE" for p in parsed)
    root_counts = Counter(p["root"] for p in parsed if p["root"])
    position_counts = Counter(pos)
    transition_counts = Counter(
        f"{parsed[i]['suffix'] or 'NONE'}>{parsed[i+1]['prefix'] or 'NONE'}"
        for i in range(max(0, n - 1))
    )

    if n == 0:
        return {
            "state": {k: 1.0 / 6 for k in STATE_KEYS},
            "features": {},
            "metadata": {"token_count": 0, "block_type": block_type,
                         "status": "EMPTY_INPUT", "confidence": 0.0},
            "parses": [],
        }

    full_parse_rate = sum(p["full_parse"] for p in parsed) / n
    partial_parse_rate = sum(p["parsed"] for p in parsed) / n
    unknown_token_rate = sum(not p["parsed"] for p in parsed) / n
    unparsed_rate = unknown_token_rate
    rare_token_rate = sum(v == 1 for v in Counter(tokens).values()) / max(1, len(set(tokens)))
    process_ending_rate = sum(p["suffix"] in PROCESS_ENDINGS for p in parsed) / n
    node_ending_rate = sum(p["suffix"] in NODE_ENDINGS for p in parsed) / n
    prefix_suffix_coverage = (
        sum(bool(p["prefix"]) and bool(p["suffix"]) for p in parsed) / n
    )
    repeat_rate = 1.0 - (len(set(tokens)) / n)
    transition_entropy_norm = _norm_entropy(transition_counts)
    transition_diversity = min(1.0, len(transition_counts) / max(1, n - 1))
    position_change_rate = (
        sum(pos[i] != pos[i-1] for i in range(1, n)) / max(1, n - 1)
        if n > 1 else 0.0
    )
    known_position_rate = sum(p != "UNKNOWN" for p in pos) / n
    unknown_position_rate = 1.0 - known_position_rate
    position_regularization = (1.0 - _norm_entropy(Counter({k: v for k, v in position_counts.items() if k != "UNKNOWN"}))) if known_position_rate > 0 else 0.0
    slot_distribution_balance = (
        (_balance(prefix_counts) + _balance(suffix_counts)) / 2
    )
    parse_consistency = 1.0 - abs(full_parse_rate - partial_parse_rate)
    feature_coverage = sum([
        1.0,  # token sequence present
        known_position_rate,
        1.0 if block_type else 0.0,
    ]) / 3
    boundary_regularity = min(1.0, (prefix_suffix_coverage + position_regularization) / 2)

    f = {
        "unparsed_rate": unparsed_rate,
        "rare_token_rate": rare_token_rate,
        "transition_entropy_norm": transition_entropy_norm,
        "unknown_position_rate": unknown_position_rate,
        "process_ending_rate": process_ending_rate,
        "transition_diversity": transition_diversity,
        "position_change_rate": position_change_rate,
        "slot_parse_rate": full_parse_rate,
        "prefix_suffix_coverage": prefix_suffix_coverage,
        "repeat_rate": repeat_rate,
        "position_regularization": position_regularization,
        "slot_distribution_balance": slot_distribution_balance,
        "parse_consistency": parse_consistency,
        "position_distribution_balance": _balance(position_counts),
        "feature_coverage": feature_coverage,
        "boundary_regularity": boundary_regularity,
        "unknown_token_rate": unknown_token_rate,
        "node_ending_rate": node_ending_rate,
        "partial_parse_rate": partial_parse_rate,
    }

    w = weights or DEFAULT_WEIGHTS
    raw_scores = {}
    for dim in STATE_KEYS:
        terms = w[dim]
        denom = sum(terms.values()) or 1.0
        raw_scores[dim] = sum(f[name] * weight for name, weight in terms.items()) / denom

    # Preserve the notebook's normalized six-dimensional output contract.
    total = sum(raw_scores.values())
    state = ({k: raw_scores[k] / total for k in STATE_KEYS}
             if total > 1e-12 else {k: 1.0 / 6 for k in STATE_KEYS})

    sample_size_factor = min(1.0, n / 30.0)
    confidence = sample_size_factor * min(1.0, (
        full_parse_rate * 0.50 +
        known_position_rate * 0.20 +
        feature_coverage * 0.30
    ))
    return {
        "state": state,
        "features": f,
        "metadata": {
            "token_count": n,
            "block_type": block_type,
            "confidence": confidence,
            "sample_size_factor": sample_size_factor,
            "status": "HEURISTIC_UNCALIBRATED",
            "encoder": "encode_eva_to_state_v3",
            "prefix_inventory": list(prefixes),
            "suffix_inventory": list(suffixes),
        },
        "parses": parsed,
    }
