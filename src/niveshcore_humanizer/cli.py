"""Command-line interface for Nivesh Core Humanizer."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .refine import refine_draft


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Apply conservative, explainable edits to a draft text file."
    )
    parser.add_argument("input", type=Path, help="UTF-8 input text file")
    parser.add_argument("-o", "--output", type=Path, help="Output file (default: stdout)")
    parser.add_argument(
        "--contractions",
        action="store_true",
        help="Use common English contractions where configured",
    )
    args = parser.parse_args()

    try:
        draft = args.input.read_text(encoding="utf-8")
        refined = refine_draft(draft, use_contractions=args.contractions)
        if args.output:
            args.output.write_text(refined + "\n", encoding="utf-8")
        else:
            print(refined)
        return 0
    except (OSError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
