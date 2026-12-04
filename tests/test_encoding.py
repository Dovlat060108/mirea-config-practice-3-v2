"""Byte-for-byte specification fixtures and malformed machine code."""

import unittest
from isa import decode, encode, parse_instruction


class EncodingTests(unittest.TestCase):
    """Use independently specified bytes, plus boundary round trips."""

    def test_specification(self):
        cases = [("LOAD", (3,34), "1f880000"),
                 ("READ", (58,44,17), "d1591100"),
                 ("WRITE", (25,95,6), "cd7c0d00"),
                 ("NE", (106,93,85), "5377ab00")]
        for op, values, expected in cases:
            instruction = parse_instruction(dict(op=op, **dict(
                zip("BCD", values))))
            self.assertEqual(encode(instruction), bytes.fromhex(expected))
            self.assertEqual(decode(bytes.fromhex(expected)), instruction)

    def test_invalid_binary(self):
        for data in [b"", b"abc", b"\x00"*4, bytes.fromhex("07000080")]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                decode(data)
