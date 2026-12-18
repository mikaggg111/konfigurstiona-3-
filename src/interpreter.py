"""CLI интерпретатора и сохранение дампа памяти в XML."""

import argparse
from pathlib import Path
import xml.etree.ElementTree as ET

from src.isa import MEMORY_SIZE
from src.machine import Machine


def save_dump(machine, start, end, path):
    """Сохранить значения по адресам от start до end включительно."""
    if not 0 <= start <= end < MEMORY_SIZE:
        raise ValueError("Неверный диапазон адресов")
    root = ET.Element("memory", start=str(start), end=str(end))
    for address in range(start, end + 1):
        cell = ET.SubElement(root, "cell", address=str(address))
        cell.text = str(machine.read(address))
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(path, encoding="utf-8",
                               xml_declaration=True)


def parse_args(argv=None):
    """Получить пути входного бинарного файла, дампа и диапазон."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("--start", required=True, type=int)
    parser.add_argument("--end", required=True, type=int)
    return parser.parse_args(argv)


def main(argv=None):
    """Исполнить программу и сохранить требуемый диапазон памяти."""
    args = parse_args(argv)
    try:
        machine = Machine(Path(args.input).read_bytes())
        machine.run()
        save_dump(machine, args.start, args.end, args.output)
        print(f"Дамп памяти сохранён: {args.output}")
    except (OSError, ValueError) as error:
        raise SystemExit(f"Ошибка: {error}") from error


if __name__ == "__main__":
    main()
