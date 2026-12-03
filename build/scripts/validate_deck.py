#!/usr/bin/env python3
"""Validate a static HTML deck before it enters the render/delivery chain."""

from __future__ import annotations

import argparse
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


class DeckParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.slides: list[dict[str, Any]] = []
        self.current: dict[str, Any] | None = None
        self.slide_depth = 0
        self.references: list[tuple[str, str]] = []
        self.has_html = False
        self.has_head = False
        self.has_body = False
        self.has_title = False
        self.has_inline_runtime = False

    @staticmethod
    def _attrs(attrs: list[tuple[str, str | None]]) -> dict[str, str]:
        return {key: value or "" for key, value in attrs}

    @staticmethod
    def _has_class(attrs: dict[str, str], name: str) -> bool:
        return name in set(attrs.get("class", "").split())

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = self._attrs(attrs_list)
        if tag == "html":
            self.has_html = True
        elif tag == "head":
            self.has_head = True
        elif tag == "body":
            self.has_body = True
        elif tag == "title":
            self.has_title = True
        elif tag == "script" and attrs.get("data-runtime") == "inline":
            self.has_inline_runtime = True

        for attr in ("src", "href"):
            if attrs.get(attr):
                self.references.append((attr, attrs[attr]))

        is_slide = tag == "section" and self._has_class(attrs, "slide")
        if is_slide and self.current is None:
            self.current = {"title": attrs.get("data-title", ""), "notes": 0}
            self.slide_depth = 1
            self.slides.append(self.current)
        elif self.current is not None and tag == "section":
            self.slide_depth += 1

        if self.current is not None and self._has_class(attrs, "notes"):
            self.current["notes"] += 1

    def handle_endtag(self, tag: str) -> None:
        if self.current is not None and tag == "section":
            self.slide_depth -= 1
            if self.slide_depth <= 0:
                self.current = None
                self.slide_depth = 0


def _is_external(value: str) -> bool:
    parsed = urlparse(value)
    return bool(parsed.scheme or value.startswith(("//", "#", "data:", "mailto:", "javascript:")))


def validate(deck: Path, *, strict: bool = False) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    deck = deck.resolve()
    if not deck.is_file():
        return {"schema": "html-ppt.validation.v1", "deck": str(deck), "status": "failed", "errors": ["deck file does not exist"], "warnings": []}

    parser = DeckParser()
    try:
        parser.feed(deck.read_text(encoding="utf-8"))
    except UnicodeDecodeError as exc:
        errors.append(f"deck is not valid UTF-8: {exc}")
    except Exception as exc:  # HTMLParser is deliberately kept fail-closed.
        errors.append(f"HTML parse failed: {exc}")

    if not parser.has_html:
        errors.append("missing <html>")
    if not parser.has_head:
        errors.append("missing <head>")
    if not parser.has_body:
        errors.append("missing <body>")
    if not parser.has_title:
        warnings.append("missing <title>")
    if not parser.slides:
        errors.append("no <section class=\"slide\"> found")

    seen_titles: set[str] = set()
    for index, slide in enumerate(parser.slides, 1):
        if slide["notes"] == 0:
            errors.append(f"slide {index} has no .notes block")
        title = slide["title"]
        if not title:
            warnings.append(f"slide {index} has no data-title")
        elif title in seen_titles:
            warnings.append(f"duplicate data-title on slide {index}: {title}")
        seen_titles.add(title)

    references = [value for _, value in parser.references]
    has_external_runtime = any(value.replace("\\", "/").endswith("runtime.js") for value in references)
    if not has_external_runtime and not parser.has_inline_runtime:
        errors.append("deck does not include runtime.js or an inline runtime")

    missing_assets: list[str] = []
    deck_root = deck.parent.resolve()
    for _, value in parser.references:
        if _is_external(value):
            continue
        relative = value.split("#", 1)[0].split("?", 1)[0]
        if not relative:
            continue
        target = (deck_root / relative).resolve()
        if not target.is_relative_to(deck_root):
            errors.append(f"local asset escapes deck directory: {relative}")
            continue
        if not target.exists():
            missing_assets.append(relative)
    for asset in sorted(set(missing_assets)):
        errors.append(f"missing local asset: {asset}")

    status = "failed" if errors or (strict and warnings) else "passed"
    return {
        "schema": "html-ppt.validation.v1",
        "deck": str(deck),
        "status": status,
        "slides": len(parser.slides),
        "notes": sum(slide["notes"] for slide in parser.slides),
        "local_references": len([value for value in references if not _is_external(value)]),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate one HTML PPT deck")
    parser.add_argument("deck", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = parser.parse_args(argv)
    report = validate(args.deck, strict=args.strict)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
