"""Проверка циклического сдвига."""

import unittest

from src.alu import rotate_left
from tests.test_machine import run_example


class AluTests(unittest.TestCase):
    def test_rotate(self):
        for value, count, expected in [
            (5, 1, 10),
            (0x80000000, 1, 1),
            (0xFFFFFFFF, 4, 0xFFFFFFFF),
            (128, 25, 1),
            (123, 32, 123),
            (123, 0, 123),
        ]:
            with self.subTest(value=value, count=count):
                self.assertEqual(rotate_left(value, count), expected)

    def test_program(self):
        machine = run_example("rotate.json")
        self.assertEqual(machine.read(100), 25)
        self.assertEqual(machine.read(101), 1)
