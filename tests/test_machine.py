"""Проверка интерпретатора, общей памяти и XML."""

import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

from src.assembler import assemble, parse_program
from src.interpreter import save_dump
from src.isa import decode_word, encode_word
from src.machine import Machine
from tests.test_assembler import EXPECTED, EXAMPLES


def run_example(name):
    """Собрать и выполнить программу из папки examples."""
    machine = Machine(assemble(parse_program(EXAMPLES / name)))
    machine.run()
    return machine


class MachineTests(unittest.TestCase):
    def test_decode(self):
        for command in EXPECTED:
            self.assertEqual(decode_word(encode_word(command)), command)

    def test_copy(self):
        machine = run_example("copy.json")
        self.assertEqual([machine.read(i) for i in range(100, 103)],
                         [10, 20, 30])
        self.assertEqual([machine.read(i) for i in range(110, 113)],
                         [10, 20, 30])

    def test_shared_memory(self):
        binary = assemble([(12, 0, 1)])
        machine = Machine(binary)
        machine.write(0, encode_word((12, 0, 7)))
        machine.run()
        self.assertEqual(machine.reg[0], 7)

    def test_dump(self):
        machine = run_example("copy.json")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "dump.xml"
            save_dump(machine, 110, 112, path)
            root = ET.parse(path).getroot()
            self.assertEqual([int(cell.text) for cell in root],
                             [10, 20, 30])
            self.assertEqual([cell.get("address") for cell in root],
                             ["110", "111", "112"])

    def test_invalid_binary(self):
        with self.assertRaises(ValueError):
            Machine(b"\x00")
