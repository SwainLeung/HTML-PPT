# Feature Specification: Deck Local Asset Boundary

**Feature Branch**: `001-local-asset-boundary`
**Created**: 2026-12-03
**Status**: Implemented
**Input**: A deck must not reference files outside its own directory, while inline runtimes remain valid.

## User Scenarios & Testing

### User Story 1 - Prevent package leakage (Priority: P1)

As a deck publisher, I need validation to reject local references that resolve outside the deck directory so that a deliverable cannot silently depend on unrelated files.

**Why this priority**: The deck is distributed as a folder; escaping references break packaging and can leak local files.

**Independent Test**: Create a deck referencing `../secret.txt`; `validate()` returns `failed` with `escapes deck directory`.

**Acceptance Scenarios**:

1. **Given** a deck and an existing file outside its directory, **When** the deck references `../secret.txt`, **Then** validation fails with an escape error.
2. **Given** a valid local asset inside the deck directory, **When** validation runs, **Then** it passes.
3. **Given** a deck with `<script data-runtime="inline">`, **When** validation runs, **Then** it passes.

### Edge Cases

- Remote URLs (`https:`, `//`, `data:`, `mailto:`, `#fragment`) are not local assets and remain unaffected.
- Missing local assets still report `missing local asset`.
- Subdirectory assets (`assets/pic.png`) remain valid.

## Requirements

### Functional Requirements

- **FR-001**: `validate()` MUST fail when a local `src`/`href` resolves outside the deck directory.
- **FR-002**: `validate()` MUST continue to accept inline runtimes (`script[data-runtime=inline]`).
- **FR-003**: Existing checks (HTML structure, slides, notes, missing assets) MUST remain unchanged.

### Key Entities

- **Deck**: one HTML file and its sibling assets.
- **Local reference**: `src`/`href` without a scheme, `//`, `#`, `data:`, `mailto:`, or `javascript:`.
- **Validation report**: `status`, `errors`, `warnings`, counters.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Escape test fails before the change and passes after (RED→GREEN evidence).
- **SC-002**: Valid deck and inline-runtime tests pass; suite is 3 tests.
- **SC-003**: `scripts/sdd_check.py` and `scripts/governance_selfcheck.py` pass.

## Assumptions

- Deck assets are distributed relative to the deck HTML file.
- No remote fetching is performed during validation.
