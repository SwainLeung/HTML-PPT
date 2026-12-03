# Implementation Plan: Deck Local Asset Boundary

**Branch**: `001-local-asset-boundary` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

## Summary

Harden `validate_deck.validate()` so local references resolving outside the deck directory fail validation. Keep inline runtime support and all existing structure checks.

## Technical Context

**Language/Version**: Python 3.10+ (pathlib, html.parser)
**Primary Dependencies**: standard library only
**Storage**: static HTML + sibling assets
**Testing**: `python -m unittest discover -s tests -v`
**Target Platform**: local + GitHub Actions Ubuntu
**Project Type**: CLI validator
**Performance Goals**: unchanged O(references)
**Constraints**: no network, no build/render side effects
**Scale/Scope**: one function, one containment check, three tests

## Constitution Check

| Principle | Gate | Status |
|---|---|---|
| Safety Before Automation | Validation only; no render/write | PASS |
| Single Source of Truth | Only `build/scripts/validate_deck.py` changes | PASS |
| Specification Before Code | spec/plan/tasks exist | PASS |
| Evidence Over Assertion | RED→GREEN in `governance/changes/PILOT-HTMLPPT-001/evidence/tdd.json` | PASS |
| Human Approval at Risk Boundaries | No deployment or external write | PASS |

## Project Structure

```text
specs/001-local-asset-boundary/{spec,plan,tasks}.md + checklists/requirements.md
build/scripts/validate_deck.py
tests/test_validate_deck.py
governance/changes/PILOT-HTMLPPT-001/
```

## Phase 0: Research

- **Decision**: reject escaping local refs, not remote URLs.
  **Rationale**: remote URLs are not part of the deck package; local refs are.
- **Decision**: compare resolved paths against the deck directory.
  **Rationale**: handles `..`, symlinks, and nested assets deterministically.

## Phase 1: Design

- **Contract**: `validate(deck) -> {status, errors, warnings, ...}`; new error prefix `local asset escapes deck directory:`.
- **Failure behavior**: status `failed`, exit code 1 from CLI.
- **Compatibility**: inline runtime and external URLs unchanged.

## Complexity Tracking

No violations. No new dependency or configuration.
