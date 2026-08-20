#!/usr/bin/env python3
"""Run generation and validation as a resumable, auditable control loop."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from validate_deck import validate


ROOT = Path(__file__).resolve().parents[2]
LOCK = ROOT / ".pipeline.lock"


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temp, path)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def acquire_lock() -> None:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(json.dumps({"pid": os.getpid(), "created_at": now()}))
    except FileExistsError as exc:
        raise RuntimeError(f"another pipeline run is active: {LOCK}") from exc


def release_lock() -> None:
    try:
        LOCK.unlink()
    except FileNotFoundError:
        pass


def discover_decks(*, since_ns: int | None = None) -> list[Path]:
    output = ROOT / "output"
    paths = [path for path in output.glob("**/index.html") if path.is_file()]
    if since_ns is not None:
        paths = [path for path in paths if path.stat().st_mtime_ns >= since_ns]
    return sorted(paths)


def run_generation(script: Path, log_path: Path) -> dict[str, Any]:
    command = [sys.executable, str(script)]
    started = time.monotonic()
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, encoding="utf-8", errors="replace")
    log_path.write_text(result.stdout + "\n--- STDERR ---\n" + result.stderr, encoding="utf-8")
    return {"name": "generation", "command": command, "returncode": result.returncode, "seconds": round(time.monotonic() - started, 3), "log": str(log_path)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate, validate, and record an HTML PPT run")
    parser.add_argument("--generate", action="store_true", help="run build/scripts/generate-decks.py first")
    parser.add_argument("--generation-script", type=Path, default=ROOT / "build/scripts/generate-decks.py")
    parser.add_argument("--deck", action="append", type=Path, help="deck to validate; may be repeated")
    parser.add_argument("--report-dir", type=Path, default=ROOT / "output/.pipeline")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)

    run_id = datetime.now().strftime("%Y%m%d-%H%M%S") + f"-{os.getpid()}"
    run_started_ns = time.time_ns()
    run_dir = args.report_dir / run_id
    manifest: dict[str, Any] = {"schema": "html-ppt.pipeline-run.v1", "run_id": run_id, "started_at": now(), "status": "running", "stages": []}
    acquire_lock()
    try:
        run_dir.mkdir(parents=True, exist_ok=True)
        atomic_json(run_dir / "run.json", manifest)

        if args.generate:
            generation = run_generation(args.generation_script.resolve(), run_dir / "generation.log")
            manifest["stages"].append(generation)
            atomic_json(run_dir / "run.json", manifest)
            if generation["returncode"] != 0:
                manifest["status"] = "failed"
                manifest["finished_at"] = now()
                atomic_json(run_dir / "run.json", manifest)
                return 1

        decks = [path.resolve() for path in args.deck] if args.deck else discover_decks(since_ns=run_started_ns)
        if not decks:
            raise RuntimeError("no decks supplied and no output/**/index.html found")

        reports: list[dict[str, Any]] = []
        for deck in decks:
            report = validate(deck, strict=args.strict)
            relative_name = "__".join(deck.relative_to(ROOT).parts).replace(".", "_")
            report_path = run_dir / (relative_name + ".validation.json")
            atomic_json(report_path, report)
            report["report_path"] = str(report_path)
            if report["status"] == "passed":
                report["sha256"] = sha256(deck)
            reports.append(report)
        manifest["decks"] = reports
        manifest["status"] = "passed" if all(report["status"] == "passed" for report in reports) else "failed"
        manifest["finished_at"] = now()
        atomic_json(run_dir / "run.json", manifest)
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
        return 0 if manifest["status"] == "passed" else 1
    except Exception as exc:
        manifest["status"] = "failed"
        manifest["error"] = str(exc)
        manifest["finished_at"] = now()
        run_dir.mkdir(parents=True, exist_ok=True)
        atomic_json(run_dir / "run.json", manifest)
        print(f"pipeline failed: {exc}", file=sys.stderr)
        return 1
    finally:
        release_lock()


if __name__ == "__main__":
    raise SystemExit(main())
