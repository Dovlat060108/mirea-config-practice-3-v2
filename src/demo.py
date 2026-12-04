"""Assemble and execute one example without typing commands in a console."""

import argparse
import json
from pathlib import Path

from isa import encode, parse_program
from machine import Machine


def main():
    """Use paths relative to this project so PyCharm can run any example."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", nargs="?", default="vector-mixed")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parents[1] / "examples"
    source = folder / (args.example + ".json")
    program = parse_program(json.loads(source.read_text()))
    binary = b"".join(map(encode, program))
    source.with_suffix(".bin").write_bytes(binary)
    machine = Machine(binary)
    machine.run()
    start = 2048 if args.example == "alu" else 2100
    end = start + (2 if args.example == "alu" else 4)
    data = machine.dump(start, end)
    path = folder / (args.example + "-dump.json")
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Команд: {len(program)}")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
