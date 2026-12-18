"""Арифметико-логическое устройство УВМ."""

from src.isa import WORD_BITS, WORD_MASK


def rotate_left(value, count):
    """Циклически сдвинуть 32-битное слово влево."""
    value &= WORD_MASK
    count %= WORD_BITS
    return ((value << count) | (value >> (WORD_BITS - count))) & WORD_MASK
