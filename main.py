# SPDX-License-Identifier: MIT
"""One-line entry: the real pain of deploying on a Friday."""

import os
from pathlib import Path

ENTRY = (
    "Deploying on Friday is texting 'we need to talk' to production, "
    "then boarding a flight with your phone on airplane mode."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
