"""End-to-end vector comparison with the scalar 210."""

import json
import unittest
from test_machine import EXAMPLES, execute


class VectorTests(unittest.TestCase):
    """Check all three input datasets independently of generated binaries."""

    def test_examples(self):
        cases = [("mixed", [210,9,210,0,211], [0,1,0,1,1]),
                 ("equal", [210]*5, [0]*5),
                 ("different", [0,1,209,211,131071], [1]*5)]
        for name, source, expected in cases:
            with self.subTest(name=name):
                path = EXAMPLES / f"vector-{name}.json"
                machine = execute(json.loads(path.read_text()))
                self.assertEqual(machine.memory[2048:2053], source)
                self.assertEqual(machine.memory[2100:2105], expected)
