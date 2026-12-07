"""Tests for the educational machine."""
import unittest
from assembler import parse


class MachineTests(unittest.TestCase):
    """Check specification examples."""

    def test_fields(self):
        """Check intermediate representation."""
        self.assertEqual(parse('- [load, 201, 375]'), [(0, 201, 375)])
