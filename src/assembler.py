"""Translate YAML instructions into machine code."""
import argparse
from pathlib import Path
import yaml

SPECS = {'load': (0, 6, (11, 29)), 'read': (5, 8, (29, 29)),
         'write': (1, 8, (29, 29)), 'xor': (2, 12, (29, 29, 29))}
OP_BITS = 3


def parse(text):
    """Validate YAML and return tuples of instruction fields."""
    rows = yaml.safe_load(text)
    if not isinstance(rows, list):
        raise ValueError('Expected a YAML list')
    return [parse_row(row) for row in rows]


def parse_row(row):
    """Validate one instruction and its unsigned operands."""
    if not isinstance(row, list) or not row or row[0] not in SPECS:
        raise ValueError('Unknown instruction')
    opcode, _, widths = SPECS[row[0]]
    args = row[1:]
    if len(args) != len(widths):
        raise ValueError('Wrong operand count')
    for value, width in zip(args, widths):
        if type(value) is not int or not 0 <= value < (1 << width):
            raise ValueError('Operand outside field range')
    return (opcode, *args)


def encode(row):
    """Pack fields in little-endian order."""
    opcode = row[0]
    _, size, widths = next(s for s in SPECS.values() if s[0] == opcode)
    word, shift = opcode, OP_BITS
    for value, width in zip(row[1:], widths):
        word |= value << shift
        shift += width
    return word.to_bytes(size, 'little')


def main():
    """Read source and display intermediate fields."""
    cli = argparse.ArgumentParser()
    cli.add_argument('-i', '--input', required=True)
    cli.add_argument('-o', '--output', required=True)
    cli.add_argument('-t', '--test', action='store_true')
    args = cli.parse_args()
    rows = parse(Path(args.input).read_text(encoding='utf-8'))
    Path(args.output).write_bytes(b"".join(map(encode, rows)))
    print(f"Instructions: {len(rows)}")
    if args.test:
        for row in rows:
            print(', '.join(f'0x{v:02X}' for v in encode(row)))


if __name__ == '__main__':
    main()
