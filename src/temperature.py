"""Temperature conversion helpers.

This module is intentionally small. It exists so Foreman has a real, testable
unit of production code to extend. The seeded task asks for a
``fahrenheit_to_celsius`` companion to ``celsius_to_fahrenheit``.
"""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit."""
    return celsius * 9.0 / 5.0 + 32.0
