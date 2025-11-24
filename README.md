# Design-Analysis-Agorithms-Assignments
# Design and Analysis of Algorithms

A curated collection of Python implementations for core algorithms developed as part of a university course on Design and Analysis of Algorithms. This repository documents the code, usage, and rationale behind each assignment, and is intended as an educational reference and portfolio of coursework.

---

## Overview

This repository contains five algorithm implementations that illustrate fundamental algorithmic techniques taught in the course:

- **Graph algorithms** for shortest paths
- **Greedy and coding algorithms** for compression
- **Dynamic programming** for optimization problems
- **Divide and conquer** for sorting and fast multiplication

Each script is self contained, includes a clear example in a `__main__` block, and is written for readability and learning rather than micro-optimizations.

---

## Contents

- `dijkstra.py`  
  Dijkstra shortest path algorithm using a priority queue.

- `huffman.py`  
  Huffman coding implementation for building prefix codes and encoding/decoding strings.

- `knapsack.py`  
  0/1 Knapsack dynamic programming solution that returns maximum value and selected items.

- `merge_sort.py`  
  Merge sort implementation demonstrating divide and conquer sorting.

- `karatsuba.py`  
  Karatsuba multiplication for large integers using recursive divide and conquer.

- `README.md`  
  This file: comprehensive documentation and usage instructions.

Suggested repository layout

```
design-analysis-algorithms/
├─ dijkstra.py
├─ huffman.py
├─ knapsack.py
├─ merge_sort.py
├─ karatsuba.py
├─ README.md
└─ LICENSE
```

---

## File Descriptions

### dijkstra.py
- **Purpose**: Compute shortest path distances from a source node to all reachable nodes in a weighted graph with nonnegative weights.
- **Key concepts**: Priority queue, greedy relaxation, adjacency dictionary representation.
- **How to run**: `python dijkstra.py`
- **Input**: Example graph is embedded; modify the `graph` dictionary and `start_node` variable to test other graphs.

### huffman.py
- **Purpose**: Build Huffman tree from input text, generate binary codes, encode and decode strings.
- **Key concepts**: Frequency counting, min-heap, binary tree traversal for code generation.
- **How to run**: `python huffman.py`
- **Input**: Example string is embedded; replace the sample text to test different inputs.

### knapsack.py
- **Purpose**: Solve the 0/1 knapsack problem using dynamic programming and reconstruct the chosen items.
- **Key concepts**: DP table construction, backtracking to recover solution.
- **How to run**: `python knapsack.py`
- **Input**: Example `values`, `weights`, and `capacity` are embedded; edit them to try other instances.

### merge_sort.py
- **Purpose**: Sort an array using merge sort and demonstrate stable O(n log n) sorting.
- **Key concepts**: Recursion, merging two sorted halves.
- **How to run**: `python merge_sort.py`
- **Input**: Example array is embedded; replace with custom arrays for testing.

### karatsuba.py
- **Purpose**: Multiply large integers efficiently using Karatsuba algorithm.
- **Key concepts**: Recursive divide and conquer, splitting numbers, threshold for switching to built-in multiplication.
- **How to run**: `python karatsuba.py`
- **Input**: Example integers and threshold are embedded; adjust to test performance and correctness.

---

## Usage

### Prerequisites
- Python 3.7 or later
- No external libraries required for the provided scripts. Some scripts use standard library modules such as `heapq` and `collections`.

### Running a script
1. Clone the repository
```bash
git clone https://github.com/your-username/design-analysis-algorithms.git
cd design-analysis-algorithms
```

2. Run any example directly
```bash
python dijkstra.py
python huffman.py
python knapsack.py
python merge_sort.py
python karatsuba.py
```

### How to adapt examples
- Each file contains a `__main__` example block. Edit the example inputs at the bottom of the file to run custom test cases.
- For larger experiments, import functions from the scripts into your own Python modules or notebooks:
```python
from dijkstra import dijkstra
distances = dijkstra(my_graph, 'S')
```

### Testing and Validation
- Compare outputs with known solutions or Python built-ins where applicable:
  - Merge sort output can be validated with `sorted()`.
  - Karatsuba result can be validated with Python integer multiplication.
  - Knapsack result can be cross-checked with brute force for small instances.

---

## Development and Contribution

- **Style**: Code emphasizes clarity and explanatory variable names. Comments and docstrings are included where helpful.
- **Extending**: You can add more algorithms, unit tests, or performance benchmarks in a `tests/` or `benchmarks/` folder.
- **Contributions**: If you want to contribute, fork the repository, add your changes, and open a pull request with a clear description of the improvement.
- **Issues**: Use GitHub Issues to report bugs, request features, or ask for clarifications about implementations.

Suggested improvements to consider
- Add unit tests using `pytest` for each algorithm.
- Add complexity analysis notes and empirical runtime plots.
- Provide alternative implementations (iterative vs recursive) and compare memory usage.

---

## License and Academic Note

- **License**: This project is released under the MIT License. Include a `LICENSE` file with the standard MIT text when publishing.
- **Academic Attribution**: These programs were developed as assignments for a university course in Design and Analysis of Algorithms. If you reuse or adapt the code for coursework or publication, please cite the repository and follow your institution’s academic integrity policies.

---
