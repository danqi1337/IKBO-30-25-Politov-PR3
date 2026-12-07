"""Tests for the educational machine."""
import unittest
from assembler import parse


class MachineTests(unittest.TestCase):
    """Check specification examples."""

    def test_fields(self):
        """Check intermediate representation."""
        self.assertEqual(parse('- [load, 201, 375]'), [(0, 201, 375)])

    def test_bytes(self):
        """Compare all four reference byte sequences."""
        from assembler import encode
        from pathlib import Path
        rows = parse(Path('examples/spec.yaml').read_text())
        expected = ['48 c6 5d 00 00 00', '9d 10 00 00 4e 03 00 00',
                    '29 11 00 00 b2 00 00 00',
                    '3a 0c 00 00 b9 02 00 40 54 00 00 00']
        self.assertEqual([encode(r) for r in rows],
                         [bytes.fromhex(s) for s in expected])

    def test_copy(self):
        """Copy two values through indirect addressing."""
        from assembler import encode
        from interpreter import run
        from pathlib import Path
        rows = parse(Path('examples/copy.yaml').read_text())
        memory = run(b''.join(map(encode, rows)))
        self.assertEqual([memory[200], memory[201]], [7, 9])

    def test_xor(self):
        """Check XOR result in memory."""
        from assembler import encode
        from interpreter import run
        from pathlib import Path
        rows = parse(Path('examples/xor.yaml').read_text())
        self.assertEqual(run(b''.join(map(encode, rows)))[102], 10)

    def test_vectors(self):
        """Check three seven-element vectors."""
        from assembler import encode
        from interpreter import run
        from pathlib import Path
        vectors = ([1, 2, 3, 4, 5, 6, 7], [0, 32, 63, 64, 127, 255, 1024],
                   [31, 33, 42, 100, 200, 500, 2047])
        for index, values in enumerate(vectors, 1):
            path = Path(f'examples/vector{index}.yaml')
            memory = run(b''.join(map(encode, parse(path.read_text()))))
            self.assertEqual([memory[i] for i in range(100, 107)],
                             [v ^ 32 for v in values])
