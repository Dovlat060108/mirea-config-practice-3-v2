"""Memory operations, unified addressing and copy-program integration."""

import json
from pathlib import Path
import unittest
from isa import encode, parse_program
from machine import Machine, MEMORY_SIZE

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def execute(items):
    """Assemble and execute an in-memory source program."""
    machine = Machine(b"".join(map(encode, parse_program(items))))
    machine.run()
    return machine


class MemoryTests(unittest.TestCase):
    """Verify register values and persisted data after complete execution."""

    def test_copy(self):
        machine = execute(json.loads((EXAMPLES / "copy.json").read_text()))
        self.assertEqual(machine.memory[2048:2053], [8,13,21,34,55])
        self.assertEqual(machine.memory[2100:2105], [8,13,21,34,55])

    def test_unified_memory(self):
        machine = execute([{"op":"LOAD", "B":0, "C":0},
                           {"op":"READ", "B":0, "C":0, "D":1}])
        self.assertEqual(machine.registers[1], 7)

    def test_bounds_and_binary(self):
        with self.assertRaises(ValueError):
            Machine(b"x")
        machine = Machine(b"")
        for address in [-1, MEMORY_SIZE]:
            with self.assertRaises(ValueError):
                machine.address(address)
        with self.assertRaises(ValueError):
            machine.dump(2,1)
