class Calculator:
    """Calculadora base del Laboratorio de Trunk-Based Development (Taller 1)."""

    def suma(self, a: int, b: int) -> int:
        """Retorna la suma de dos enteros."""
        return a + b


if __name__ == "__main__":
    calc = Calculator()
    print(f"Calculator lista (2 + 2 = {calc.suma(2, 2)})")

# verificacion branch protection ruleset
