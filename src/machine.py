"""Unified command/data memory and 128 registers for variant 2."""

from isa import COMMAND_BYTES, REGISTER_COUNT, decode

MEMORY_SIZE = 1 << 17
BYTE_MAX = 255


class Machine:
    """Store code bytes and data cells in one address space."""

    def __init__(self, code):
        """Load binary bytes starting at zero; all other cells start at zero."""
        if len(code) % COMMAND_BYTES or len(code) > MEMORY_SIZE:
            raise ValueError("неверный размер программы")
        self.memory = [0] * MEMORY_SIZE
        self.memory[:len(code)] = code
        self.registers = [0] * REGISTER_COUNT
        self.code_size = len(code)
        self.pc = 0

    def address(self, value):
        """Check a data address before accessing shared memory."""
        if type(value) is not int or not 0 <= value < MEMORY_SIZE:
            raise ValueError(f"адрес вне памяти: {value}")
        return value

    def step(self, instruction):
        """Execute LOAD, READ or WRITE with register-based addressing."""
        values = instruction.values
        if instruction.op == "LOAD":
            target, value = values
            self.registers[target] = value
        elif instruction.op == "READ":
            offset, base, target = values
            address = self.address(self.registers[base] + offset)
            self.registers[target] = self.memory[address]
        elif instruction.op == "WRITE":
            source, base, offset = values
            address = self.address(self.registers[base] + offset)
            self.memory[address] = self.registers[source]
        elif instruction.op == "NE":
            self.not_equal(*values)
        else:
            raise ValueError("неизвестная команда")

    def run(self):
        """Fetch commands from shared memory up to the code boundary."""
        while self.pc < self.code_size:
            cells = self.memory[self.pc:self.pc + COMMAND_BYTES]
            if any(not 0 <= cell <= BYTE_MAX for cell in cells):
                raise ValueError("повреждена команда в общей памяти")
            instruction = decode(bytes(cells))
            self.pc += COMMAND_BYTES
            self.step(instruction)

    def dump(self, start, end):
        """Return an inclusive address range with explicit address keys."""
        self.address(start)
        self.address(end)
        if start > end:
            raise ValueError("начало диапазона больше конца")
        return {str(i): self.memory[i] for i in range(start, end + 1)}

    def not_equal(self, base, target, source):
        """Compare register D with memory at register B; write boolean to C."""
        address = self.address(self.registers[base])
        self.registers[target] = int(
            self.registers[source] != self.memory[address]
        )
