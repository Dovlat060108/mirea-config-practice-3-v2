"""CLI assembler: JSON source, output path and optional test mode."""

import argparse
import json
from pathlib import Path
import sys

from isa import parse_program


def main(argv=None):
    """Print intermediate fields; stage 1 does not yet write machine code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args(argv)
    try:
        program = parse_program(json.loads(args.source.read_text()))
        if args.test:
            for instruction in program:
                print(json.dumps(instruction.fields()))
        print(f"Команд: {len(program)}")
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
