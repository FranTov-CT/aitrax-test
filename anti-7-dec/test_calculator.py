"""Pruebas unitarias para la calculadora."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from calculator import formatear_numero, main, restar, sumar


class TestCalculator(unittest.TestCase):
    """Pruebas de suma, resta y CLI."""

    def test_sumar(self) -> None:
        self.assertEqual(sumar(2, 3), 5)
        self.assertEqual(sumar(-4, 1.5), -2.5)

    def test_restar(self) -> None:
        self.assertEqual(restar(10, 4), 6)
        self.assertEqual(restar(3, 5), -2)

    def test_formatear_numero(self) -> None:
        self.assertEqual(formatear_numero(5.0), "5")
        self.assertEqual(formatear_numero(2.75), "2.75")

    def test_cli_sumar_y_restar(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main(["sumar", "7", "8"])
        self.assertEqual(code, 0)
        self.assertEqual(stdout.getvalue().strip(), "15")

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main(["restar", "10", "3.5"])
        self.assertEqual(code, 0)
        self.assertEqual(stdout.getvalue().strip(), "6.5")

    def test_cli_faltan_argumentos(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main(["sumar", "7"])
        self.assertEqual(code, 1)

    def test_interactivo(self) -> None:
        entradas = iter(["1", "4", "6", "2", "9", "5", "3"])
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=entradas), redirect_stdout(stdout):
            code = main([])
        salida = stdout.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("4 + 6 = 10", salida)
        self.assertIn("9 - 5 = 4", salida)


if __name__ == "__main__":
    unittest.main()
