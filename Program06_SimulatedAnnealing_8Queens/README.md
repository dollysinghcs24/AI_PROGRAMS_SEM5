# Program 6: Simulated Annealing to solve the 8-Queens problem

**Date:** 02-11-2026

## Aim

Solve the 8-Queens problem with Simulated Annealing (T = 1000, cooling factor 0.99).

## Files

- `simulated_annealing_8queens.py`: Simulated Annealing (sample run in `output.txt`)

## How to run

```bash
python simulated_annealing_8queens.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)

## Sample output

### Simulated Annealing

```text
Maximum number of annealing runs: 5

Run 1
Initial state: [4, 5, 0, 7, 3, 0, 2, 1]   cost = 5
  iteration  200   T =  133.9797   cost = 8
  iteration  400   T =   17.9506   cost = 9
  iteration  600   T =    2.4050   cost = 8
  iteration  800   T =    0.3222   cost = 2
Final state: [1, 6, 4, 7, 0, 3, 5, 2]   cost = 0   (after 852 iterations)

Final board:
   . . . . Q . . .
   Q . . . . . . .
   . . . . . . . Q
   . . . . . Q . .
   . . Q . . . . .
   . . . . . . Q .
   . Q . . . . . .
   . . . Q . . . .
Solution found!
```
