"""Модель УВМ с общей памятью команд и данных."""

from src.alu import rotate_left
from src.isa import (
    LOAD, READ, WRITE, ROL, WORD_BYTES, WORD_MASK, REGISTER_COUNT,
    MEMORY_SIZE, decode_word,
)


class Machine:
    """Восемь регистров и одна адресуемая память 32-битных слов."""

    def __init__(self, binary):
        if len(binary) % WORD_BYTES:
            raise ValueError("Размер программы должен быть кратен 4")
        self.reg = [0] * REGISTER_COUNT
        self.memory = {}
        self.length = len(binary) // WORD_BYTES
        for address in range(self.length):
            offset = address * WORD_BYTES
            chunk = binary[offset:offset + WORD_BYTES]
            self.write(address, int.from_bytes(chunk, "little"))

    def read(self, address):
        """Прочитать слово из общей памяти."""
        if not 0 <= address < MEMORY_SIZE:
            raise ValueError(f"Адрес вне памяти: {address}")
        return self.memory.get(address, 0)

    def write(self, address, value):
        """Записать 32-битное слово в общую память."""
        if not 0 <= address < MEMORY_SIZE:
            raise ValueError(f"Адрес вне памяти: {address}")
        self.memory[address] = value & WORD_MASK

    def execute(self, command):
        """Выполнить команду по её полям."""
        code, b, c, *rest = command
        if code == LOAD:
            self.reg[b] = c
        elif code == READ:
            self.reg[b] = self.read(c)
        elif code == WRITE:
            d, = rest
            self.write(self.reg[d] + c, self.reg[b])
        elif code == ROL:
            self.reg[b] = rotate_left(self.reg[b], self.read(c))
        else:
            raise ValueError(f"Команда не реализована: {code}")

    def run(self):
        """Последовательно читать, декодировать и выполнять команды."""
        for pc in range(self.length):
            command = decode_word(self.read(pc))
            self.execute(command)
