"""Спецификация команд УВМ, вариант 3."""

WORD_BYTES = 4
WORD_BITS = WORD_BYTES * 8
WORD_MASK = (1 << WORD_BITS) - 1
OPCODE_BITS = 5
REGISTER_COUNT = 8
ADDRESS_BITS = 23
MEMORY_SIZE = 1 << ADDRESS_BITS

LOAD = 12
READ = 15
WRITE = 24
ROL = 6

FORMATS = {
    "LOAD": (LOAD, ((5, 3), (8, 8))),
    "READ": (READ, ((5, 3), (8, 23))),
    "WRITE": (WRITE, ((5, 3), (8, 16), (24, 3))),
    "ROL": (ROL, ((5, 3), (8, 23))),
}
BY_OPCODE = {code: fields for code, fields in FORMATS.values()}


def encode_word(command):
    """Упаковать поля команды в одно 32-битное слово."""
    code, *args = command
    word = code
    for value, (shift, _) in zip(args, BY_OPCODE[code]):
        word |= value << shift
    return word


def decode_word(word):
    """Извлечь код операции и поля из машинного слова."""
    code = word & ((1 << OPCODE_BITS) - 1)
    if code not in BY_OPCODE:
        raise ValueError(f"Неизвестный код операции: {code}")
    fields = BY_OPCODE[code]
    args = [(word >> shift) & ((1 << size) - 1)
            for shift, size in fields]
    return (code, *args)
