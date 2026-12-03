# Requirements Quality Checklist: Deck Local Asset Boundary

**Purpose**: Reviewer-owned quality gate for `spec.md`.

## Completeness

- [x] Every user story has an independent test.
- [x] Every functional requirement is testable.
- [x] Acceptance scenarios cover escape, valid asset, and inline runtime.
- [x] Edge cases (remote URL, missing asset, subdirectory) are addressed.

## Clarity

- [x] No `[NEEDS CLARIFICATION]` markers remain.
- [x] Scope is limited to local `src`/`href` containment.
- [x] Success criteria are measurable.

## Consistency

- [x] `plan.md` references the constitution and this spec.
- [x] `tasks.md` maps to FR-001/FR-002.
- [x] Requirement IDs align with `PILOT-HTMLPPT-001` (REQ-001/REQ-002).

## Risk

- [x] No render or external write is introduced.
- [x] Inline runtime behavior is preserved.
- [x] Rollback is a single revert of `validate_deck.py` + tests.
