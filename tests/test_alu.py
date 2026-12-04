"""Both inequality outcomes must be stored as numeric booleans."""

import json
import unittest
from test_machine import EXAMPLES, execute


class AluTests(unittest.TestCase):
    """Run the documented ALU demonstration."""

    def test_equal_and_not_equal(self):
        machine = execute(json.loads((EXAMPLES / "alu.json").read_text()))
        self.assertEqual(machine.memory[2048:2051], [210,0,1])
