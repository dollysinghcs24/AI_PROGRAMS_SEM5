# Program 10: Implement Alpha-Beta pruning

**Date:** 30-11-2026

## Aim

Optimise the Minimax algorithm with Alpha-Beta pruning and show which branches are pruned.

## Files

- `alpha_beta.py`: Alpha-Beta pruning (sample run in `output.txt`)

## How to run

```bash
python alpha_beta.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)
![Algorithm page 3](algorithm/algorithm_page3.jpg)

## Sample output

### Alpha-Beta pruning

```text
Enter the leaf values: 3 5 2 9
Enter the branching factor: 2
Is the root a MAX node? (y/n): y

Depth of the tree: 2

MAX node  (alpha = -inf, beta = inf)
    MIN node  (alpha = -inf, beta = inf)
        leaf = 3
      beta updated to 3
        leaf = 5
    MIN returns 3
  alpha updated to 3
    MIN node  (alpha = 3, beta = inf)
        leaf = 2
      beta updated to 2
      alpha (3) >= beta (2): pruning remaining branch [9]
    MIN returns 2
MAX returns 3

Optimal value at the root : 3
Pruned leaves             : [9]  (count = 1)
```
