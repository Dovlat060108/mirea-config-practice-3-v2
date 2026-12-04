"""Execute a binary program and save an inclusive JSON memory range."""

import argparse
import json
from pathlib import Path
import sys

from machine import Machine


def main(argv=None):
    """Accept binary input, dump path and start/end memory addresses."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("dump", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args(argv)
    try:
        machine = Machine(args.binary.read_bytes())
        machine.run()
        data = machine.dump(args.start, args.end)
        args.dump.write_text(json.dumps(data, indent=2) + "\n")
        print(json.dumps(data))
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
