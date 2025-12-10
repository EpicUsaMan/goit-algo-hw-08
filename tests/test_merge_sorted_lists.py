"""
Tests for merging k sorted lists module.
"""
import pytest
from src.utils.merge_sorted_lists import merge_k_lists


class TestMergeKLists:
    """Test cases for merge_k_lists function."""

    def test_basic_example(self):
        """Test with basic example from task description."""
        lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        result = merge_k_lists(lists)
        assert result == [1, 1, 2, 3, 4, 4, 5, 6]

    def test_two_lists(self):
        """Test merging two sorted lists."""
        lists = [[1, 2], [3, 4]]
        result = merge_k_lists(lists)
        assert result == [1, 2, 3, 4]

    def test_single_list(self):
        """Test with a single list."""
        lists = [[1, 2, 3, 4, 5]]
        result = merge_k_lists(lists)
        assert result == [1, 2, 3, 4, 5]

    def test_empty_input(self):
        """Test with empty input."""
        lists = []
        result = merge_k_lists(lists)
        assert result == []

    def test_lists_with_empty_sublists(self):
        """Test with some empty sublists."""
        lists = [[1, 4, 5], [], [1, 3, 4], [2, 6]]
        result = merge_k_lists(lists)
        assert result == [1, 1, 2, 3, 4, 4, 5, 6]

    def test_all_empty_sublists(self):
        """Test with all empty sublists."""
        lists = [[], [], []]
        result = merge_k_lists(lists)
        assert result == []

    def test_single_elements(self):
        """Test with lists containing single elements."""
        lists = [[5], [1], [3], [2], [4]]
        result = merge_k_lists(lists)
        assert result == [1, 2, 3, 4, 5]

    def test_overlapping_ranges(self):
        """Test with overlapping ranges."""
        lists = [[1, 3, 5, 7], [2, 4, 6, 8], [0, 9, 10]]
        result = merge_k_lists(lists)
        assert result == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    def test_negative_numbers(self):
        """Test with negative numbers."""
        lists = [[-5, -1, 0], [-3, 2, 4], [-4, -2, 1]]
        result = merge_k_lists(lists)
        assert result == [-5, -4, -3, -2, -1, 0, 1, 2, 4]

    def test_duplicate_numbers_across_lists(self):
        """Test with duplicate numbers across multiple lists."""
        lists = [[1, 1, 1], [1, 1], [1, 1, 1, 1]]
        result = merge_k_lists(lists)
        assert result == [1, 1, 1, 1, 1, 1, 1, 1, 1]

    def test_large_numbers(self):
        """Test with large numbers."""
        lists = [[100, 500, 1000], [200, 400], [300, 600, 900]]
        result = merge_k_lists(lists)
        assert result == [100, 200, 300, 400, 500, 600, 900, 1000]

    def test_many_lists(self):
        """Test with many lists."""
        lists = [[i * 10] for i in range(10, 0, -1)]
        result = merge_k_lists(lists)
        assert result == [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    def test_different_length_lists(self):
        """Test with lists of different lengths."""
        lists = [[1], [2, 3, 4, 5], [6, 7], [8, 9, 10, 11, 12]]
        result = merge_k_lists(lists)
        assert result == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

    def test_original_lists_unchanged(self):
        """Test that original lists are not modified."""
        lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        original = [lst.copy() for lst in lists]
        merge_k_lists(lists)
        assert lists == original
