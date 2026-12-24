#!/usr/bin/env python3
"""Write the one-line pitch entry for the make.fun tagline contest."""

import os
from pathlib import Path

TAGLINE = (
    "Bounty at midnight, shipped code by dawn, prize by breakfast: "
    "my agent doesn't sleep—it collects on make.fun."
)


def check_tagline(text: str) -> str:
    """Enforce the contest gate locally before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters that is
    not only white space; this entry is also kept to a single line, as
    the contest asks for one tagline.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError(f"tagline must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("tagline must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    # Honour the harness output directory when provided; never remove it,
    # as the grader may have it mounted.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(check_tagline(TAGLINE), encoding="utf-8")


if __name__ == "__main__":
    main()
