# Tasks: Deck Local Asset Boundary

**Input**: [spec.md](spec.md) / [plan.md](plan.md)
**Status**: Complete

## Phase 1: Setup

- [x] T001 Confirm constitution and `specs/001-local-asset-boundary/` exist.

## Phase 2: Test First (RED)

- [x] T002 Add `test_local_asset_cannot_escape_deck_directory` (FR-001).
- [x] T003 Run the suite and record RED (`06:52:58Z`, 1 failure).

## Phase 3: Implementation (GREEN)

- [x] T004 Add resolved-path containment to `validate()` (FR-001, FR-003).
- [x] T005 Re-run the suite and record GREEN (`06:53:04Z`, 3 tests OK).

## Phase 4: Governance

- [x] T006 Add `PILOT-HTMLPPT-001` package with spec/DDD/feature/tasks/trace/tdd (FR-001, FR-002).
- [x] T007 Run `scripts/sdd_check.py` and `scripts/governance_selfcheck.py`.

## Phase 5: Polish

- [x] T008 Update `governance/CHANGELOG.md` and open a PR.

## Dependencies

- T002 depends on T001.
- T004 depends on T003.
- T005 depends on T004.
