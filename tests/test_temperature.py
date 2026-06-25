"""Tests for the temperature helpers.

The gate runs these with pytest. The seeded Foreman task adds
``fahrenheit_to_celsius`` plus its own test; the bite check confirms that new
test fails against the pre-change production code and passes afterward.
"""

from src.temperature import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_freezing_point():
    assert celsius_to_fahrenheit(0.0) == 32.0


def test_boiling_point():
    assert celsius_to_fahrenheit(100.0) == 212.0


def test_body_temperature():
    assert celsius_to_fahrenheit(37.0) == 98.6


def test_fahrenheit_freezing():
    assert fahrenheit_to_celsius(32.0) == 0.0


def test_fahrenheit_boiling():
    assert fahrenheit_to_celsius(212.0) == 100.0
