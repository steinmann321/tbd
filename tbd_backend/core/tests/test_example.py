"""
Example test file demonstrating TDD setup.
Run with: pytest
"""
import pytest


def test_basic_assertion():
    """Basic test example."""
    assert 1 + 1 == 2


@pytest.mark.unit
def test_string_operations():
    """Example unit test."""
    result = "hello".upper()
    assert result == "HELLO"


class TestMath:
    """Example test class."""

    def test_addition(self):
        assert 2 + 2 == 4

    def test_subtraction(self):
        assert 5 - 3 == 2
