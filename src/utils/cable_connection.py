"""
Module for minimizing cable connection costs using heap algorithm.
"""
import heapq


def minimize_cable_cost(cables):
    """
    Calculate the minimum cost to connect all cables.

    The algorithm uses a greedy approach with a min-heap:
    1. Always connect the two shortest cables first
    2. The cost of connecting two cables equals their sum
    3. Add the connected cable back to the heap
    4. Repeat until one cable remains

    Args:
        cables: List of cable lengths (integers or floats)

    Returns:
        int or float: Minimum total cost to connect all cables

    Examples:
        >>> minimize_cable_cost([4, 3, 2, 6])
        29
        >>> minimize_cable_cost([1, 2, 3])
        9
    """
    if not cables:
        return 0

    if len(cables) == 1:
        return 0

    heap = cables.copy()
    heapq.heapify(heap)

    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        cost = first + second
        total_cost += cost

        heapq.heappush(heap, cost)

    return total_cost
