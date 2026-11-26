"""Tests simples pour verifier les deux programmes."""

import unittest

from machin_pi import format_decimal, pi_machin
from bbp_hex_digit import hex_digits_pi


class TestPiAlgorithms(unittest.TestCase):
    def test_machin_20_decimales(self):
        attendu = "3.14159265358979323846"
        obtenu = format_decimal(pi_machin(20), 20)
        self.assertEqual(obtenu, attendu)

    def test_bbp_premiers_chiffres_hexadecimaux(self):
        self.assertEqual(hex_digits_pi(1, 20), "243F6A8885A308D31319")

    def test_entrees_invalides(self):
        with self.assertRaises(ValueError):
            pi_machin(0)
        with self.assertRaises(ValueError):
            hex_digits_pi(1, 0)
        with self.assertRaises(ValueError):
            hex_digits_pi(0, 1)


if __name__ == "__main__":
    unittest.main()
