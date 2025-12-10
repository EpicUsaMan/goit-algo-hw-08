"""
Tests for cable connection cost minimization module.
"""
import pytest
from src.utils.cable_connection import minimize_cable_cost


class TestMinimizeCableCost:
    """Test cases for minimize_cable_cost function."""

    def test_basic_example(self):
        """Test with basic example from task description."""
        cables = [4, 3, 2, 6]
        result = minimize_cable_cost(cables)
        assert result == 29

    def test_three_cables(self):
        """Test with three cables."""
        cables = [1, 2, 3]
        result = minimize_cable_cost(cables)
        assert result == 9

    def test_two_cables(self):
        """Test with two cables."""
        cables = [5, 3]
        result = minimize_cable_cost(cables)
        assert result == 8

    def test_single_cable(self):
        """Test with single cable returns zero cost."""
        cables = [10]
        result = minimize_cable_cost(cables)
        assert result == 0

    def test_empty_list(self):
        """Test with empty list returns zero cost."""
        cables = []
        result = minimize_cable_cost(cables)
        assert result == 0

    def test_identical_cables(self):
        """Test with identical cable lengths."""
        cables = [5, 5, 5, 5]
        result = minimize_cable_cost(cables)
        assert result == 40

    def test_large_numbers(self):
        """Test with large cable lengths."""
        cables = [100, 200, 300, 400]
        result = minimize_cable_cost(cables)
        assert result == 1900

    def test_many_cables(self):
        """Test with many cables."""
        cables = [1, 2, 3, 4, 5, 6, 7, 8]
        result = minimize_cable_cost(cables)
        assert result == 102

    def test_float_values(self):
        """Test with float cable lengths."""
        cables = [1.5, 2.5, 3.5]
        result = minimize_cable_cost(cables)
        assert result == 11.5

    def test_original_list_unchanged(self):
        """Test that original list is not modified."""
        cables = [4, 3, 2, 6]
        original = cables.copy()
        minimize_cable_cost(cables)
        assert cables == original
