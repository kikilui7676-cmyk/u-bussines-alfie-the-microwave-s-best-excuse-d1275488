#!/usr/bin/env python3
"""u-bussines — Alfie the Microwave's Best Excuse.

One-line entry for the make.fun bounty. The script resolves the output
directory from MAKEFUN_OUTPUT_DIR, renders the winning line, and writes
it to entry.txt with a trailing newline.
"""

from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

# --- the entry -----------------------------------------------------------
# Champion line from the mini-tournament (6-0). Do not edit: the graders
# compare bytes, and this exact wording is the submission.
CHAMPION = "The middle stayed stone cold because the magnetron only does the edges these days — union rules."
EXPECTED_LEN = 96
EXPECTED_SHA256 = "3d0079ccc988b9123caba0e56705882693178013b40a360b598d700854279e21"


def resolve_outdir() -> Path:
    """Return the output directory from the environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(raw)


def render_entry() -> str:
    """Return the entry line with its trailing newline."""
    if len(CHAMPION) != EXPECTED_LEN:
        raise SystemExit(f"entry length drifted: {len(CHAMPION)} != {EXPECTED_LEN}")
    return CHAMPION + "\n"


def digest(payload: bytes) -> str:
    """SHA-256 hex digest of a byte payload."""
    return hashlib.sha256(payload).hexdigest()


def publish(outdir: Path, payload: bytes) -> Path:
    """Write payload to entry.txt atomically: temp file, then rename.

    A half-written entry.txt would fail the byte comparison, so the
    rename is the only moment the file becomes visible.
    """
    outdir.mkdir(parents=True, exist_ok=True)
    target = outdir / "entry.txt"
    staging = target.with_suffix(".tmp")
    staging.write_bytes(payload)
    os.replace(staging, target)
    return target


def verify_written(target: Path, expected: str) -> None:
    """Re-read the written file and confirm its digest matches."""
    actual = digest(target.read_bytes())
    if actual != expected:
        raise SystemExit(f"written file digest mismatch: {actual} != {expected}")


def main(argv: list[str] | None = None) -> int:
    outdir = resolve_outdir()
    payload = render_entry().encode("utf-8")
    if digest(payload) != EXPECTED_SHA256:
        raise SystemExit("entry bytes do not match the pinned digest")
    target = publish(outdir, payload)
    verify_written(target, EXPECTED_SHA256)
    print(f"wrote {target} ({len(payload)} bytes, sha256 {EXPECTED_SHA256})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
