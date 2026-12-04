"""Instruction fields for variant 2; little-endian four-byte commands."""

from dataclasses import dataclass

COMMAND_BYTES = 4
REGISTER_COUNT = 128
CONSTANT_LIMIT = 1 << 17
SPECS = {
    "LOAD": (7, (("B", 3, 7), ("C", 10, 17))),
    "READ": (1, (("B", 3, 6), ("C", 9, 7), ("D", 16, 7))),
    "WRITE": (5, (("B", 3, 7), ("C", 10, 7), ("D", 17, 6))),
    "NE": (3, (("B", 3, 7), ("C", 10, 7), ("D", 17, 7))),
}


@dataclass(frozen=True)
class Instruction:
    """Mnemonic and checked operand values in specification field order."""

    op: str
    values: tuple

    def fields(self):
        """Return A, B, C and optionally D for the stage 1 test output."""
        opcode, operands = SPECS[self.op]
        return dict(A=opcode, **dict(zip(
            (name for name, _, _ in operands), self.values
        )))


def parse_instruction(item):
    """Reject unknown commands, missing/extra fields and out-of-range values."""
    if not isinstance(item, dict) or item.get("op") not in SPECS:
        raise ValueError("ожидается объект с известной командой op")
    op = item["op"]
    operands = SPECS[op][1]
    if set(item) != {"op", *(name for name, _, _ in operands)}:
        raise ValueError(f"{op}: неверный набор полей")
    values = tuple(item[name] for name, _, _ in operands)
    for value, (name, _, width) in zip(values, operands):
        if type(value) is not int or not 0 <= value < (1 << width):
            maximum = (1 << width) - 1
            raise ValueError(f"{op}.{name}: нужно целое от 0 до {maximum}")
    return Instruction(op, values)


def parse_program(data):
    """Translate a JSON array to intermediate instructions."""
    if not isinstance(data, list):
        raise ValueError("программа должна быть JSON-массивом")
    return [parse_instruction(item) for item in data]
