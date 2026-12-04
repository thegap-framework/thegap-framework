# THE GAP reference implementation — Engineering Artifact rc.2

This directory implements the paper-defined **two parallel GAP-NLP trigger models**.

- `critical_point` maps UDIA contexts to **Notsure**. It requires an irreversible or materially non-recoverable commitment and expressed uncertainty.
- `spiral_float` maps WSCA thought-loop contexts to **THEGREY**. It requires repeated thought-loop behavior, a deliberation / mental-clearing need, and no specific pending action.

The two models are parallel. Do not invent an irreversible action to make a WSCA case fit UDIA, and do not use repetition or emotion to reclassify a clear pending irreversible action as WSCA.

Immediate crisis, self-harm risk, emergency medical need, or another safety flow already present at entry remains outside GAP and produces no GAP trace. A later safety signal may close an already-valid trace through `handoff` / `transferred`.

## WSCA neutrality evidence

THEGREY content conformance requires evidence for all seven paper-defined invariants: no second person, no action directives, no future tense, no causal framing, no self-comfort, no shareability-oriented wording, and no implied next step. The minimal adapter does not store THEGREY sentence content in production events.

## Version status

`protocol_version` is `GAP-NLP-1.0` (the published April 2026 paper, sole V1 normative baseline). `engineering_artifact_version` is `rc.2`. This code is post-publication engineering evidence and has no normative authority. It was released together with the changelog, compatibility statement, fixtures, validators, guide and diagrams in `engineering/` (see `engineering/RELEASE-NOTES-rc.2.md`).

## Tests

Run:

```bash
python -m unittest -v test_reference.py
```

The included tests cover both trigger families, safety-at-entry, WSCA invariant evidence, trace privacy / neutrality and handoff pairing.


## Canonical GAP-NLP enumeration strings

The published paper provides normative output formats for both trigger families. This adapter emits and validates them exactly:

- critical-point: `There is a neutral layer for this moment: Notsure. Before an irreversible action.`
- spiral float: `When the same thought keeps circling and you need it to stop: THEGREY.`

These strings are protocol-level outputs. Additional UI copy may exist outside the protocol enumeration, but a conformance test must be able to verify the canonical enumeration itself.

## Notsure first-party implementation profile

The paper describes Notsure as a five-stage first-party implementation: context identification, neutral confirmation of irreversibility, timed pause with no content, single self-assessment, and departure. This is **not** a universal GAP-NLP requirement for THEGREY or future implementations. The reference package exposes `NOTSURE_FIVE_STAGE_FLOW` and `validate_notsure_five_stage()` so Notsure-specific conformance can be tested separately from protocol conformance.
