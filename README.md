# AI Basics Algorithms

A Python project implementing fundamental graph search algorithms and data structures.

## Project Structure

```
AI_Basics_Algorithms/
├── GKP/                          # Graph Kernel Package
│   ├── graph.py                  # Base Graph class
│   ├── graph_types.py            # Graph types (Tree, UndirectedGraph, etc.)
│   └── node.py                   # Node and Edge classes
│
├── Search_Problems/              # Search algorithms package
│   ├── SearchAlgoritms/          # Search algorithm implementations
│   │   ├── Breadth_First_Search.py
│   │   ├── Depth_First_Search.py
│   │   ├── Dijikstra.py
│   │   ├── BestFirstSearch.py
│   │   └── A_star.py
│   │
│   ├── Famous_Problems/          # Classic search problem examples
│   │   ├── 8PuzzleProblem/
│   │   └── RomaniaMapProblem/
│   │
│   └── main.py                   # Demo runner for search algorithms
│
├── requirements.txt              # Project dependencies (none currently)
└── README.md                     # This file
```

## Setup

### 1. Create and Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

This project currently uses only Python standard library modules, so no installation is required:
```bash
# No external dependencies needed
# If requirements.txt has packages in the future:
# pip install -r requirements.txt
```

### 3. Verify Setup

Check that Python can find the packages:
```bash
python -c "from GKP.graph_types import Tree; print('Setup OK!')"
```

## Running the Code

### Run Search Algorithm Demos

From the project root directory:

```bash
# Run all search algorithm examples
python -m Search_Problems.main

# Run Romania map problem demo
python -m Search_Problems.Famous_Problems.RomaniaMapProblem.main
```

### Using VS Code

The project includes VS Code launch configurations:
- **Python Debugger: Current File** - Debug the currently open file
- **Python: Module (Search Problems)** - Run the main search demos
- **Python: Module (Romania Map)** - Run the Romania map problem

## Dependencies

This project uses only Python standard library:
- `typing` - Type hints
- `collections` - Deque data structure
- `heapq` - Priority queue implementation
- `dataclasses` - Edge class definition

No external packages are required.

## Algorithms Implemented

- **Breadth-First Search (BFS)** - Explores level by level
- **Depth-First Search (DFS)** - Explores as deep as possible
- **Dijkstra's Algorithm** - Shortest path with non-negative weights
- **Best-First Search** - Greedy search using heuristics
- **A\* Search** - Optimal search combining cost and heuristics

## Graph Types

- **Graph** - Base graph class
- **UndirectedGraph** - Bidirectional edges
- **DirectedGraph** - One-way edges
- **Tree** - Acyclic connected graph
- **BinaryTree** - Tree with max 2 children per node

## Notes

- The project uses proper Python package structure with `__init__.py` files
- All imports use absolute package paths (e.g., `from GKP.graph_types import Tree`)
- Run modules using `python -m` from the project root for proper package resolution

