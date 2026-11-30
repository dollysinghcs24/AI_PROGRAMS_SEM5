# Program 5: Hill Climbing search to solve the N-Queens (4-Queens) problem

**Date:** 02-11-2026

## Aim

Solve the 4-Queens problem with steepest-ascent Hill Climbing, using swaps of two queens as neighbours.

## Files

- `hill_climbing_4queens.py`: Hill Climbing (sample run in `output.txt`)

## How to run

```bash
python hill_climbing_4queens.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)
![Algorithm page 3](algorithm/algorithm_page3.jpg)

## Sample output

### Hill Climbing

```text
Enter the row of the queen in each column (4 numbers, 0-3): 3 1 2 0
Initial state: [3, 1, 2, 0]   cost = 2

Step 1
  swap (0,1) : [1, 3, 2, 0]   cost = 1
  swap (0,2) : [2, 1, 3, 0]   cost = 1
  swap (0,3) : [0, 1, 2, 3]   cost = 6
  swap (1,2) : [3, 2, 1, 0]   cost = 6
  swap (1,3) : [3, 0, 2, 1]   cost = 1
  swap (2,3) : [3, 1, 0, 2]   cost = 1
  -> move to [1, 3, 2, 0]   cost = 1

Step 2
  swap (0,1) : [3, 1, 2, 0]   cost = 2
  swap (0,2) : [2, 3, 1, 0]   cost = 2
  swap (0,3) : [0, 3, 2, 1]   cost = 4
  swap (1,2) : [1, 2, 3, 0]   cost = 4
  swap (1,3) : [1, 0, 2, 3]   cost = 2
  swap (2,3) : [1, 3, 0, 2]   cost = 0
  -> move to [1, 3, 0, 2]   cost = 0

Final state: [1, 3, 0, 2]   cost = 0
Solution found!

Final board:
   . . Q .
   Q . . .
   . . . Q
   . Q . .
```
