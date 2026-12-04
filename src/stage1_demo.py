"""Display intermediate fields without producing a binary file."""

import json
from pathlib import Path
from isa import parse_program


def main():
    """Show the four original specification tests as A/B/C/D fields."""
    path = Path(__file__).resolve().parents[1] / 'examples/spec.json'
    for instruction in parse_program(json.loads(path.read_text())):
        print(json.dumps(instruction.fields()))


if __name__ == '__main__':
    main()
