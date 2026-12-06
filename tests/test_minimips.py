import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1]))

from minimips import MiniMIPS, MiniMIPSError


class MiniMIPSTests(unittest.TestCase):

    def test_arithmetic_and_print(self):
        program = """
        LI r1, 7
        LI r2, 5
        ADD r3, r1, r2
        PRINT r3
        HALT
        """
        self.assertEqual(MiniMIPS(program).run(), ["12"])

    def test_loop_and_branch(self):
        program = """
        LI r1, 0
        LI r2, 3
        loop: ADDI r1, r1, 1
        BNE r1, r2, loop
        PRINT r1
        HALT
        """
        self.assertEqual(MiniMIPS(program).run(), ["3"])

    def test_memory(self):
        program = """
        LI r1, 42
        SW r1, 10
        LW r2, 10
        PRINT r2
        HALT
        """
        self.assertEqual(MiniMIPS(program).run(), ["42"])

    def test_r0_is_constant_zero(self):
        program = """
        LI r0, 99
        PRINT r0
        HALT
        """
        self.assertEqual(MiniMIPS(program).run(), ["0"])

    def test_unknown_instruction_fails(self):
        with self.assertRaises(MiniMIPSError):
            MiniMIPS("NOPE\nHALT").run()


if __name__ == "__main__":
    unittest.main()
