# Program 3: 8-puzzle problem using DFS, IDS and BFS

**Date:** 28-09-2026

## Aim

Solve the 8-puzzle using Depth First Search, Iterative Deepening Search and Breadth First Search.

## Files

- `dfs_8puzzle.py`: Depth First Search (DFS) (sample run in `output_dfs.txt`)
- `ids_8puzzle.py`: Iterative Deepening Search (IDS) (sample run in `output_ids.txt`)
- `bfs_8puzzle.py`: Breadth First Search (BFS) (sample run in `output_bfs.txt`)

## How to run

```bash
python dfs_8puzzle.py
python ids_8puzzle.py
python bfs_8puzzle.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)
![Algorithm page 3](algorithm/algorithm_page3.jpg)
![Algorithm page 4](algorithm/algorithm_page4.jpg)

## Sample output

### Depth First Search (DFS)

```text
Enter the initial state (9 numbers, 0 = blank): 1 2 3 4 0 6 7 5 8

Goal found by DFS after expanding 393 states.
Moves (2): DOWN -> RIGHT

Initial state:
   1 2 3
   4 _ 6
   7 5 8
  | DOWN
   1 2 3
   4 5 6
   7 _ 8
  | RIGHT
   1 2 3
   4 5 6
   7 8 _
```

### Iterative Deepening Search (IDS)

```text
Enter the initial state (9 numbers, 0 = blank): 1 2 3 4 0 6 7 5 8
Searching with depth limit 0 ...
Searching with depth limit 1 ...
Searching with depth limit 2 ...

Goal found at depth 2.
Moves: DOWN -> RIGHT

Initial state:
   1 2 3
   4 _ 6
   7 5 8
  | DOWN
   1 2 3
   4 5 6
   7 _ 8
  | RIGHT
   1 2 3
   4 5 6
   7 8 _
```

### Breadth First Search (BFS)

```text
Enter the initial state (9 numbers, 0 = blank): 1 2 3 4 0 6 7 5 8

Goal found! States explored: 8
Path: DOWN -> RIGHT

Initial state:
   1 2 3
   4 _ 6
   7 5 8
  | DOWN
   1 2 3
   4 5 6
   7 _ 8
  | RIGHT
   1 2 3
   4 5 6
   7 8 _

Goal found!
```
