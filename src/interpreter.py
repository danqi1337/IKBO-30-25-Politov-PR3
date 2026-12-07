"""Execute machine instructions with separate data memory."""
import argparse
import csv
from pathlib import Path
from collections import defaultdict
from assembler import SPECS, OP_BITS

MASK = (1 << OP_BITS) - 1
BY_OPCODE = {spec[0]: spec for spec in SPECS.values()}


def decode(code, offset):
    """Decode one variable-length instruction."""
    opcode = code[offset] & MASK
    if opcode not in BY_OPCODE:
        raise ValueError('Unknown opcode')
    _, size, widths = BY_OPCODE[opcode]
    chunk = code[offset:offset + size]
    if len(chunk) != size:
        raise ValueError('Truncated instruction')
    word = int.from_bytes(chunk, 'little') >> OP_BITS
    fields = [opcode]
    for width in widths:
        fields.append(word & ((1 << width) - 1))
        word >>= width
    return fields, size


def execute(row, memory):
    """Execute a single instruction."""
    opcode, b, c, *rest = row
    if opcode == SPECS['load'][0]:
        memory[c] = b
    elif opcode == SPECS['read'][0]:
        memory[c] = memory[memory[b]]
    elif opcode == SPECS['write'][0]:
        memory[memory[b]] = memory[c]
    elif opcode == SPECS['xor'][0]:
        memory[b] = memory[c] ^ memory[rest[0]]
    else:
        raise ValueError('Unsupported instruction')


def run(code):
    """Execute instructions until the end of code."""
    memory = defaultdict(int)
    offset = 0
    while offset < len(code):
        row, size = decode(code, offset)
        execute(row, memory)
        offset += size
    return memory


def main():
    """Run binary input and save an inclusive CSV address range."""
    cli = argparse.ArgumentParser()
    cli.add_argument('-i', '--input', required=True)
    cli.add_argument('-o', '--output', required=True)
    cli.add_argument('--start', type=int, required=True)
    cli.add_argument('--end', type=int, required=True)
    args = cli.parse_args()
    if not 0 <= args.start <= args.end < (1 << 29):
        cli.error('Invalid address range')
    memory = run(Path(args.input).read_bytes())
    with open(args.output, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['address', 'value'])
        writer.writerows((i, memory[i]) for i in
                         range(args.start, args.end + 1))


if __name__ == '__main__':
    main()
