"""
Module for merging k sorted lists using heap algorithm.
"""
import heapq


def merge_k_lists(lists):
    """
    Merge k sorted lists into one sorted list using a min-heap.

    The algorithm uses a heap to efficiently find the minimum element:
    1. Initialize heap with the first element from each list
    2. Pop the minimum element and add to result
    3. Push the next element from the same list to heap
    4. Repeat until all lists are exhausted

    Args:
        lists: List of sorted lists (each sublist is sorted in ascending order)

    Returns:
        list: Merged sorted list containing all elements

    Examples:
        >>> merge_k_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
        [1, 1, 2, 3, 4, 4, 5, 6]
        >>> merge_k_lists([[1, 2], [3, 4]])
        [1, 2, 3, 4]
    """
    if not lists:
        return []

    min_heap = []
    result = []

    for list_idx, sorted_list in enumerate(lists):
        if sorted_list:
            heapq.heappush(min_heap, (sorted_list[0], list_idx, 0))

    while min_heap:
        value, list_idx, element_idx = heapq.heappop(min_heap)
        result.append(value)

        next_idx = element_idx + 1
        if next_idx < len(lists[list_idx]):
            heapq.heappush(
                min_heap,
                (lists[list_idx][next_idx], list_idx, next_idx)
            )

    return result
