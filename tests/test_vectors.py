"""Проверка трёх поэлементных операций над векторами длины 10."""

import unittest

from tests.test_machine import run_example

LENGTH = 10
LEFT = 128
RIGHT = 144
RESULT = 160
WORD_BITS = 32


def expected_rotation(value, count):
    """Независимая проверка сдвига через строку битов."""
    bits = f"{value:032b}"
    count %= WORD_BITS
    return int(bits[count:] + bits[:count], 2)


class VectorTests(unittest.TestCase):
    def test_vectors(self):
        for example in ("vector1.json", "vector2.json", "vector3.json"):
            with self.subTest(example=example):
                machine = run_example(example)
                left = [machine.read(LEFT + i) for i in range(LENGTH)]
                right = [machine.read(RIGHT + i) for i in range(LENGTH)]
                expected = [expected_rotation(a, b)
                            for a, b in zip(left, right)]
                actual = [machine.read(RESULT + i) for i in range(LENGTH)]
                self.assertEqual(actual, expected)
