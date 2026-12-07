"""Calculadora básica en Python que permite sumar y restar."""

from __future__ import annotations

import argparse
from typing import Sequence


def sumar(a: float, b: float) -> float:
    """Retorna la suma de dos números."""
    return a + b


def restar(a: float, b: float) -> float:
    """Retorna la resta de dos números (a - b)."""
    return a - b


def formatear_numero(valor: float) -> str:
    """Formatea enteros sin decimales innecesarios."""
    return str(int(valor)) if valor.is_integer() else str(valor)


def leer_numero(mensaje: str) -> float:
    """Solicita un número válido al usuario por entrada estándar."""
    while True:
        entrada = input(mensaje).strip()
        try:
            return float(entrada)
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número válido.")


def ejecutar_interactivo() -> None:
    """Ejecuta el menú interactivo de la calculadora."""
    operaciones = {
        "1": ("+", sumar),
        "2": ("-", restar),
    }

    while True:
        print("\n=== Calculadora ===")
        print("1. Sumar")
        print("2. Restar")
        print("3. Salir")
        opcion = input("Elige una opción (1-3): ").strip()

        if opcion == "3":
            print("¡Hasta luego!")
            break

        if opcion not in operaciones:
            print("Opción inválida. Elige 1, 2 o 3.")
            continue

        simbolo, funcion = operaciones[opcion]
        a = leer_numero("Ingresa el primer número: ")
        b = leer_numero("Ingresa el segundo número: ")
        resultado = funcion(a, b)
        print(
            f"Resultado: {formatear_numero(a)} {simbolo} {formatear_numero(b)} "
            f"= {formatear_numero(resultado)}"
        )


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parsea argumentos opcionales de línea de comandos."""
    parser = argparse.ArgumentParser(
        description="Calculadora en Python para sumar y restar."
    )
    parser.add_argument(
        "operacion",
        nargs="?",
        choices=["sumar", "restar"],
        help="Operación a realizar.",
    )
    parser.add_argument("a", nargs="?", type=float, help="Primer número.")
    parser.add_argument("b", nargs="?", type=float, help="Segundo número.")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """Punto de entrada principal de la calculadora."""
    args = parse_args(argv)
    if args.operacion is None:
        ejecutar_interactivo()
        return 0

    if args.a is None or args.b is None:
        print("Error: debes proporcionar ambos números (a y b).")
        return 1

    if args.operacion == "sumar":
        resultado = sumar(args.a, args.b)
    else:
        resultado = restar(args.a, args.b)

    print(formatear_numero(resultado))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
