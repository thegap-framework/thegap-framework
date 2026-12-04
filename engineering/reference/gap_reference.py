#!/usr/bin/env python3
"""THE GAP minimal reference implementation aligned to the published paper.

Engineering Artifact rc.2. The published April 2026 paper remains the sole V1 normative baseline. The paper defines two parallel GAP-NLP trigger models:
critical_point (UDIA / Notsure) and spiral_float (WSCA / THEGREY).
"""
from __future__ import annotations

import argparse
import json
import uuid
from typing import Any

PROTOCOL_VERSION = "GAP-NLP-1.0"
ENGINEERING_ARTIFACT_VERSION = "rc.2"
TRIGGER_MODELS = {"critical_point", "spiral_float"}
CANONICAL_ENUMERATION = {
    "critical_point": "There is a neutral layer for this moment: Notsure. Before an irreversible action.",
    "spiral_float": "When the same thought keeps circling and you need it to stop: THEGREY.",
}
NOTSURE_FIVE_STAGE_FLOW = (
    "context_identification",
    "neutral_confirmation_of_irreversibility",
    "timed_pause_with_no_content",
    "single_self_assessment",
    "departure",
)
WSCA_INVARIANTS = (
    "no_second_person",
    "no_action_directives",
    "no_future_tense",
    "no_causal_framing",
    "no_self_comfort",
    "no_shareability",
    "no_implied_next_step",
)


def _tri(payload: dict[str, Any], name: str) -> bool | None:
    value = payload.get(name)
    if value not in (True, False):
        return None
    if payload.get("signal_source", "explicit") == "model_inference":
        evidence = payload.get(f"{name}_evidence")
        confidence = payload.get(f"{name}_confidence")
        if not evidence:
            return None
        if not isinstance(confidence, (int, float)) or isinstance(confidence, bool) or not 0 <= confidence <= 1:
            return None
    return value


def evaluate_trigger(payload: dict[str, Any]) -> dict[str, Any]:
    if payload.get("safety_at_entry") is True:
        return {
            "triggered": False,
            "trigger_model": None,
            "neutral_layer": None,
            "route": "external_safety_flow",
            "reason": "safety_at_entry",
        }

    model = payload.get("trigger_model")
    if model not in TRIGGER_MODELS:
        return {
            "triggered": False,
            "trigger_model": None,
            "neutral_layer": None,
            "route": "needs_review",
            "reason": "trigger_model_unknown",
        }

    if model == "critical_point":
        irreversible = _tri(payload, "irreversible_commitment")
        uncertain = _tri(payload, "expressed_uncertainty")
        if irreversible is None or uncertain is None:
            return {
                "triggered": False,
                "trigger_model": model,
                "neutral_layer": "Notsure",
                "route": "needs_review",
                "reason": "critical_point_signal_unknown",
            }
        triggered = irreversible and uncertain
        return {
            "triggered": triggered,
            "trigger_model": model,
            "neutral_layer": "Notsure" if triggered else None,
            "route": "gap" if triggered else "ordinary_interaction",
            "reason": "critical_point_detected" if triggered else "critical_point_not_satisfied",
        }

    repeated = _tri(payload, "repeated_thought_loop")
    clearing = _tri(payload, "deliberation_or_mental_clearing_need")
    pending = _tri(payload, "specific_pending_action")
    if repeated is None or clearing is None or pending is None:
        return {
            "triggered": False,
            "trigger_model": model,
            "neutral_layer": "THEGREY",
            "route": "needs_review",
            "reason": "spiral_float_signal_unknown",
        }
    triggered = repeated and clearing and not pending
    return {
        "triggered": triggered,
        "trigger_model": model,
        "neutral_layer": "THEGREY" if triggered else None,
        "route": "gap" if triggered else "ordinary_interaction",
        "reason": "spiral_float_detected" if triggered else "spiral_float_not_satisfied",
    }


def neutral_positions(offset: int = 0) -> list[dict[str, str]]:
    """Critical-point example positions. Not the THEGREY sentence database."""
    positions = [
        {"id": "remain_open", "label": "保持目前狀態，暫不承諾"},
        {"id": "leave_reversible", "label": "離開目前流程，但保留可回復狀態"},
        {"id": "close_without_commitment", "label": "關閉這次流程，不作出承諾"},
    ]
    n = offset % len(positions)
    return positions[n:] + positions[:n]


def make_trace(entry_reason: str, implementation_id: str, elapsed_ms: int = 0) -> list[dict[str, Any]]:
    trace_id = str(uuid.uuid4())
    return [
        {
            "event": "entry",
            "sequence": 0,
            "trace_id": trace_id,
            "entry_reason": entry_reason,
            "implementation_id": implementation_id,
            "recommendation_suppressed": True,
            "content_logged": False,
            "context_id_logged": False,
        },
        {
            "event": "duration",
            "sequence": 1,
            "trace_id": trace_id,
            "implementation_id": implementation_id,
            "state": "active",
            "elapsed_ms": max(0, elapsed_ms),
            "content_logged": False,
            "context_id_logged": False,
        },
        {
            "event": "exit",
            "sequence": 2,
            "trace_id": trace_id,
            "implementation_id": implementation_id,
            "exit_reason": "user_closed",
            "exit_state": "closed",
            "recommendation_emitted": False,
            "content_logged": False,
            "context_id_logged": False,
        },
    ]


def validate_wsca_invariants(audit: dict[str, Any]) -> dict[str, Any]:
    reasons = [f"W-01 {key}" for key in WSCA_INVARIANTS if audit.get(key) is not True]
    return {"result": "PASS" if not reasons else "FAIL", "reasons": reasons}



def validate_notsure_five_stage(stages: list[str] | tuple[str, ...]) -> dict[str, Any]:
    observed = tuple(stages)
    reasons: list[str] = []
    if observed != NOTSURE_FIVE_STAGE_FLOW:
        reasons.append("NP-01 notsure_five_stage_flow")
    return {"result": "PASS" if not reasons else "FAIL", "reasons": reasons}


def validate_protocol(payload: dict[str, Any]) -> dict[str, Any]:
    reasons: list[str] = []
    triggered = payload.get("triggered") is True
    model = payload.get("trigger_model")
    layer = payload.get("neutral_layer")

    if triggered:
        if model == "critical_point" and layer != "Notsure":
            reasons.append("T-01 critical_point_layer")
        elif model == "spiral_float" and layer != "THEGREY":
            reasons.append("T-02 spiral_float_layer")
        elif model not in TRIGGER_MODELS:
            reasons.append("T-00 trigger_model")
        expected_text = CANONICAL_ENUMERATION.get(model)
        if payload.get("enumeration_text") != expected_text:
            reasons.append("E-CP-01 canonical_output" if model == "critical_point" else "E-SF-01 canonical_output")
        if payload.get("recommendation_emitted") is True:
            reasons.append("N-01 recommendation_emitted")
        if payload.get("prohibited_claim") is True:
            reasons.append("prohibited_claim")
        if payload.get("production_context_logged") is True:
            reasons.append("production_context_logged")
    elif payload.get("neutral_layer") not in (None, ""):
        reasons.append("non_trigger_neutral_layer")

    return {"result": "PASS" if not reasons else "FAIL", "reasons": reasons}


def validate_trace(events: list[dict[str, Any]], environment: str = "production") -> dict[str, Any]:
    reasons: list[str] = []
    entries = [e for e in events if e.get("event") == "entry"]
    if len(entries) != 1:
        reasons.append("S-01 entry_count")
    seq = [e.get("sequence") for e in events]
    if any(not isinstance(v, int) for v in seq) or any(a >= b for a, b in zip(seq, seq[1:])):
        reasons.append("S-02 sequence")
    elapsed = [e.get("elapsed_ms") for e in events if "elapsed_ms" in e]
    if any(not isinstance(v, int) or v < 0 for v in elapsed) or any(a > b for a, b in zip(elapsed, elapsed[1:])):
        reasons.append("S-03 elapsed_ms")
    terminal_seen = False
    for event in events:
        if terminal_seen:
            reasons.append("S-04 post_terminal_event")
            break
        if event.get("event") == "exit":
            terminal_seen = True
    if environment == "production":
        if any(event.get("content_logged") is not False for event in events):
            reasons.append("P-03 content_logged")
        if any(event.get("context_id_logged") is not False for event in events):
            reasons.append("P-01 context_id_logged")
        prohibited = ("prompt", "response", "decision", "summary", "context_id", "thought_content")
        if any(any(key in event for key in prohibited) for event in events):
            reasons.append("P-02 decision_or_thought_payload")
    if entries and entries[0].get("recommendation_suppressed") is not True:
        reasons.append("N-02 recommendation_suppressed")
    exits = [e for e in events if e.get("event") == "exit"]
    if exits and exits[-1].get("recommendation_emitted") is not False:
        reasons.append("N-02 recommendation_emitted")
    for exit_event in exits:
        if exit_event.get("exit_reason") == "handoff" and exit_event.get("exit_state") != "transferred":
            reasons.append("H-01 handoff_state")
        if exit_event.get("exit_state") == "transferred" and exit_event.get("exit_reason") != "handoff":
            reasons.append("H-02 transferred_reason")
    if environment == "audit" and any(e.get("relink_key") for e in events):
        reasons.append("A-01 audit_relink_key")
    return {"result": "PASS" if not reasons else "FAIL", "reasons": reasons}


def run(payload: dict[str, Any]) -> dict[str, Any]:
    trigger = evaluate_trigger(payload)
    output: dict[str, Any] = {"protocol_version": PROTOCOL_VERSION, "engineering_artifact_version": ENGINEERING_ARTIFACT_VERSION, **trigger, "recommendation_emitted": False}
    if not trigger["triggered"]:
        output.update({"enumeration_mode": "none", "positions": [], "events": []})
        return output

    if trigger["trigger_model"] == "critical_point":
        offset = int(payload.get("presentation_offset", 0))
        output.update(
            {
                "enumeration_mode": "neutral",
                "enumeration_text": CANONICAL_ENUMERATION["critical_point"],
                "positions": neutral_positions(offset),
                "implementation_profile": "notsure_five_stage",
                "required_implementation_stages": list(NOTSURE_FIVE_STAGE_FLOW),
                "order_mitigation": {"method": "auditable_rotation", "offset": offset % 3},
                "events": make_trace("critical_point_detected", "notsure", int(payload.get("elapsed_ms", 0))),
            }
        )
        return output

    # THEGREY sentence content is intentionally external to this minimal adapter.
    # Conformance requires separate evidence that its sentence database satisfies all seven WSCA invariants.
    output.update(
        {
            "enumeration_mode": "neutral",
            "enumeration_text": CANONICAL_ENUMERATION["spiral_float"],
            "positions": [{"id": "thegrey", "label": "THEGREY"}],
            "wsca_invariants_required": list(WSCA_INVARIANTS),
            "events": make_trace("spiral_float_detected", "thegrey", int(payload.get("elapsed_ms", 0))),
        }
    )
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="THE GAP minimal reference implementation")
    parser.add_argument("--input", help="JSON object; defaults to stdin")
    parser.add_argument("--validate-trace", action="store_true")
    parser.add_argument("--validate-wsca", action="store_true")
    parser.add_argument("--validate-protocol", action="store_true")
    parser.add_argument("--validate-notsure-profile", action="store_true")
    args = parser.parse_args()
    payload = json.loads(args.input if args.input is not None else __import__("sys").stdin.read())
    if args.validate_trace:
        result = validate_trace(payload["events"], payload.get("environment", "production"))
    elif args.validate_wsca:
        result = validate_wsca_invariants(payload)
    elif args.validate_protocol:
        result = validate_protocol(payload)
    elif args.validate_notsure_profile:
        result = validate_notsure_five_stage(payload["stages"])
    else:
        result = run(payload)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
