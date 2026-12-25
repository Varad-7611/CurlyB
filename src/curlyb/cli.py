"""Command-line entry point."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .errors import CurlyBError
from .runtime import run_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="curlyb",
        description="Run a CurlyB program stored in a .py file.",
    )
    parser.add_argument("source", type=Path, help="CurlyB source file")
    arguments = parser.parse_args(argv)

    if arguments.source.suffix.lower() != ".py":
        parser.error("CurlyB source files must use the .py extension")
    try:
        run_file(arguments.source)
    except (CurlyBError, OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0
