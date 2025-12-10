# Algorithm Homework 08 - Heap Data Structures

![Coverage](coverage.svg)

This repository contains solutions to homework tasks focused on heap data structures and priority queue algorithms.

## Requirements

- Python 3.8 or higher
- pytest 7.4.0+
- pytest-cov 4.1.0+

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd goit-algo-hw-08
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Tasks

### Task 1: Minimize Cable Connection Cost

Implement an algorithm to connect multiple network cables with minimum total cost using a heap-based greedy approach.

**Problem**: Given several network cables of different lengths, connect them pairwise using connectors. The cost of connecting two cables equals their combined length. Find the connection order that minimizes total cost.

**Solution**: `src/utils/cable_connection.py`

**Usage Example**:
```python
from src.utils.cable_connection import minimize_cable_cost

cables = [4, 3, 2, 6]
total_cost = minimize_cable_cost(cables)
print(f"Minimum total cost: {total_cost}")
```

**Output**:
```
Minimum total cost: 29
```

**Explanation**: The algorithm connects cables in order: [2,3]→5, [4,5]→9, [6,9]→15, with total cost 5+9+15=29.

### Task 2: Merge K Sorted Lists

Merge k sorted lists into one sorted list using a min-heap for efficient merging.

**Problem**: Given k sorted lists of integers, merge them into a single sorted list.

**Solution**: `src/utils/merge_sorted_lists.py`

**Usage Example**:
```python
from src.utils.merge_sorted_lists import merge_k_lists

lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Sorted list:", merged_list)
```

**Output**:
```
Sorted list: [1, 1, 2, 3, 4, 4, 5, 6]
```

**Explanation**: The algorithm uses a min-heap to efficiently track the smallest unmerged element from each list, achieving O(N log k) time complexity where N is the total number of elements.

## API Documentation

### minimize_cable_cost(cables)

Calculate the minimum cost to connect all cables using a greedy heap-based algorithm.

**Parameters**:
- `cables` (list): List of cable lengths (int or float)

**Returns**:
- `int` or `float`: Minimum total cost to connect all cables

**Time Complexity**: O(n log n) where n is the number of cables

**Space Complexity**: O(n) for the heap storage

### merge_k_lists(lists)

Merge k sorted lists into one sorted list using a min-heap.

**Parameters**:
- `lists` (list of lists): List of sorted lists to merge

**Returns**:
- `list`: Single merged sorted list containing all elements

**Time Complexity**: O(N log k) where N is total number of elements and k is number of lists

**Space Complexity**: O(k) for the heap storage

## Testing

Run all tests:
```bash
pytest
```

Run tests with coverage report:
```bash
pytest --cov=src --cov-report=html
```

View coverage report:
```bash
open htmlcov/index.html  # On macOS
xdg-open htmlcov/index.html  # On Linux
start htmlcov/index.html  # On Windows
```

## Project Structure

```
goit-algo-hw-08/
├── src/
│   └── utils/
│       ├── cable_connection.py      # Task 1: Cable connection algorithm
│       └── merge_sorted_lists.py    # Task 2: Merge k sorted lists
├── tests/
│   ├── test_cable_connection.py     # Tests for Task 1
│   └── test_merge_sorted_lists.py   # Tests for Task 2
├── requirements.txt                 # Project dependencies
├── coverage.svg                     # Coverage badge
└── README.md                        # This file
```

## Algorithm Complexity Analysis

### Cable Connection (Task 1)
- **Time**: O(n log n) - Each insertion/deletion from heap is O(log n), performed n times
- **Space**: O(n) - Heap stores all cable lengths

### Merge K Lists (Task 2)
- **Time**: O(N log k) - N total elements, each heap operation is O(log k)
- **Space**: O(k) - Heap stores at most one element per list

## License

This project is part of an educational assignment.
