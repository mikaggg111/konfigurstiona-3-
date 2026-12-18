"""Проверка полей команд по спецификации варианта 3."""

import unittest
from pathlib import Path

from src.assembler import parse_program, translate

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
EXPECTED = [(12, 7, 71), (15, 0, 351), (24, 2, 51, 6), (6, 1, 694)]


class AssemblerTests(unittest.TestCase):
    def test_fields(self):
        self.assertEqual(parse_program(EXAMPLES / "spec.json"), EXPECTED)

    def test_invalid_args(self):
        for command in [
            {"op": "LOAD", "args": [8, 0]},
            {"op": "LOAD", "args": [0, 256]},
            {"op": "READ", "args": [0, -1]},
            {"op": "WRITE", "args": [0, 0]},
            {"op": "ROL", "args": [True, 1]},
            {"op": "UNKNOWN", "args": []},
        ]:
            with self.subTest(command=command), self.assertRaises(ValueError):
                translate(command)


class EncodingTests(unittest.TestCase):
    def test_bytes(self):
        from src.assembler import assemble

        data = assemble(EXPECTED)
        expected = bytes.fromhex(
            "EC 47 00 00 0F 5F 01 00 58 33 00 06 26 B6 02 00"
        )
        self.assertEqual(data, expected)
