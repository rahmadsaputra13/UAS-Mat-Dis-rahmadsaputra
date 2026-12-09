import unittest
from src.tabel_kebenaran import truth_table, equivalent


class TestTruthTable(unittest.TestCase):
    def test_four_combinations(self):
        self.assertEqual(len(truth_table()), 4)

    def test_demorgan_equivalence(self):
        self.assertTrue(equivalent(
            lambda P, Q: not (P and Q),
            lambda P, Q: (not P) or (not Q)
        ))

    def test_non_equivalence(self):
        self.assertFalse(equivalent(
            lambda P, Q: P and Q,
            lambda P, Q: P or Q
        ))


if __name__ == "__main__":
    unittest.main()
