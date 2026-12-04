"""Specification field checks and input validation."""

import unittest
from isa import parse_instruction, parse_program


class ParseTests(unittest.TestCase):
    """Check every instruction layout and invalid source forms."""

    def test_fields(self):
        cases = [("LOAD", 7, (3, 34)), ("READ", 1, (58, 44, 17)),
                 ("WRITE", 5, (25, 95, 6)), ("NE", 3, (106, 93, 85))]
        for op, opcode, values in cases:
            item = dict(op=op, **dict(zip("BCD", values)))
            self.assertEqual(parse_instruction(item).fields(),
                             dict(A=opcode, **dict(zip("BCD", values))))

    def test_invalid(self):
        for item in [None, {}, {"op":"BAD"}, {"op":"LOAD", "B":0},
                     {"op":"LOAD", "B":128, "C":0},
                     {"op":"LOAD", "B":0, "C":-1},
                     {"op":"LOAD", "B":True, "C":0},
                     {"op":"LOAD", "B":0, "C":131072}]:
            with self.subTest(item=item), self.assertRaises(ValueError):
                parse_instruction(item)
        with self.assertRaises(ValueError):
            parse_program({})
