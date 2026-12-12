#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun one-liner entry.

Writes the single recipe line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output, the harness location).
"""
import os
from pathlib import Path

ENTRY = (
    "Brown 50g butter till nutty, whisk in 1 tbsp white miso with a ladle "
    "of pasta water, toss 200g spaghetti till glossy: a $28 Tokyo-Italian "
    "tasting-menu bowl."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
