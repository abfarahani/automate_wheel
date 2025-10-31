"""Tests for the calculator module."""

import pytest
from sample_package import Calculator


def test_add():
    """Test addition operation."""
    assert Calculator.add(2, 3) == 5
    assert Calculator.add(-1, 1) == 0
    assert Calculator.add(0, 0) == 0
    assert Calculator.add(1.5, 2.5) == 4.0


def test_subtract():
    """Test subtraction operation."""
    assert Calculator.subtract(5, 3) == 2
    assert Calculator.subtract(0, 5) == -5
    assert Calculator.subtract(10, 10) == 0


def test_multiply():
    """Test multiplication operation."""
    assert Calculator.multiply(3, 4) == 12
    assert Calculator.multiply(0, 100) == 0
    assert Calculator.multiply(-2, 3) == -6


def test_divide():
    """Test division operation."""
    assert Calculator.divide(10, 2) == 5
    assert Calculator.divide(7, 2) == 3.5
    assert Calculator.divide(-10, 2) == -5


def test_divide_by_zero():
    """Test that dividing by zero raises ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Calculator.divide(10, 0)


def test_power():
    """Test power operation."""
    assert Calculator.power(2, 3) == 8
    assert Calculator.power(5, 0) == 1
    assert Calculator.power(10, 2) == 100


if __name__ == "__main__":
    pytest.main([__file__, "-v"])