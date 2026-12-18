"""Трансляция программы JSON в промежуточное представление."""

import argparse
import json
from pathlib import Path

from src.isa import FORMATS, WORD_BYTES, encode_word


def translate(command):
    """Проверить команду и получить кортеж полей A, B, C, D."""
    if not isinstance(command, dict):
        raise ValueError("Команда должна быть объектом JSON")
    name = command.get("op")
    if not isinstance(name, str) or name not in FORMATS:
        raise ValueError(f"Неизвестная команда: {name}")
    code, fields = FORMATS[name]
    args = command.get("args")
    if not isinstance(args, list) or len(args) != len(fields):
        raise ValueError(f"{name}: неверное количество аргументов")
    for value, (_, width) in zip(args, fields):
        if type(value) is not int or not 0 <= value < (1 << width):
            raise ValueError(f"{name}: аргумент {value} вне диапазона")
    return (code, *args)


def parse_program(path):
    """Прочитать JSON-программу и преобразовать каждую команду."""
    program = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(program, list):
        raise ValueError("Программа должна быть массивом JSON")
    return [translate(command) for command in program]


def show_fields(program):
    """Вывести промежуточное представление для первого этапа."""
    for command in program:
        fields = zip("ABCD", command)
        print(", ".join(f"{key}={value}" for key, value in fields))


def assemble(program):
    """Преобразовать слова в последовательность байтов little-endian."""
    return b"".join(
        encode_word(command).to_bytes(WORD_BYTES, "little")
        for command in program
    )


def show_bytes(data):
    """Вывести байты каждой команды в формате методички."""
    for offset in range(0, len(data), WORD_BYTES):
        chunk = data[offset:offset + WORD_BYTES]
        print(", ".join(f"0x{byte:02X}" for byte in chunk))


def parse_args(argv=None):
    """Получить пути к файлам и режим тестирования."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("-t", "--test", action="store_true")
    parser.add_argument("--fields", action="store_true")
    return parser.parse_args(argv)


def main(argv=None):
    """Собрать бинарный файл и вывести запрошенные данные."""
    args = parse_args(argv)
    try:
        program = parse_program(args.input)
        if args.fields:
            show_fields(program)
        data = assemble(program)
        Path(args.output).write_bytes(data)
        print(f"Число ассемблированных команд: {len(program)}")
        if args.test:
            show_bytes(data)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Ошибка: {error}") from error


if __name__ == "__main__":
    main()
