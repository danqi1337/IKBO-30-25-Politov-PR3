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
