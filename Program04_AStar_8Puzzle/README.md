# Program 4: A* search algorithm for the 8-puzzle

**Date:** 05-10-2026

## Aim

Solve the 8-puzzle using A* search with f(n) = g(n) + h(n), where h(n) is the Manhattan distance.

## Files

- `astar_8puzzle.py`: A* search (Manhattan distance) (sample run in `output.txt`)

## How to run

```bash
python astar_8puzzle.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)

## Sample output

### A* search (Manhattan distance)

```text
Enter the initial state (9 numbers, 0 = blank): 1 2 3 4 0 5 7 8 6

Initial state   (h = 2)
   1 2 3
   4 0 5
   7 8 6

Move 1: RIGHT   g = 1, h = 1, f = 2
   1 2 3
   4 5 0
   7 8 6

Move 2: DOWN    g = 2, h = 0, f = 2
   1 2 3
   4 5 6
   7 8 0

Goal reached. Moves: 2   States expanded: 3
```
