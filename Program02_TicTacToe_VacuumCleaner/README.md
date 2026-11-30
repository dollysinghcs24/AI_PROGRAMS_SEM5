# Program 2: Tic-Tac-Toe game and vacuum cleaner agent

**Date:** 21-09-2026

## Aim

Implement a Tic-Tac-Toe game between a human and the computer, and a vacuum cleaner agent (two rooms, and a room grid with obstacles).

## Files

- `tic_tac_toe.py`: Tic-Tac-Toe (sample run in `output_tic_tac_toe.txt`)
- `vacuum_cleaner.py`: Vacuum cleaner agent (two rooms) (sample run in `output_vacuum_cleaner.txt`)
- `vacuum_with_obstacles.py`: Vacuum cleaner with obstacles (sample run in `output_vacuum_with_obstacles.txt`)

## How to run

```bash
python tic_tac_toe.py
python vacuum_cleaner.py
python vacuum_with_obstacles.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)
![Algorithm page 3](algorithm/algorithm_page3.jpg)

## Sample output

### Tic-Tac-Toe

```text
TIC-TAC-TOE  |  You: X   Computer: O

    1   2   3
 1  . | . | .
   ---+---+---
 2  . | . | .
   ---+---+---
 3  . | . | .

Your move - enter row and column (1-3 1-3): 2 2

    1   2   3
 1  . | . | .
   ---+---+---
 2  . | X | .
   ---+---+---
 3  . | . | .

Computer places O at row 2, column 1

    1   2   3
 1  . | . | .
   ---+---+---
 2  O | X | .
   ---+---+---
 3  . | . | .

Your move - enter row and column (1-3 1-3): 1 1

    1   2   3
 1  X | . | .
   ---+---+---
 2  O | X | .
   ---+---+---
 3  . | . | .

Computer places O at row 2, column 3

    1   2   3
 1  X | . | .
   ---+---+---
 2  O | X | O
   ---+---+---
 3  . | . | .

Your move - enter row and column (1-3 1-3): 3 3

    1   2   3
 1  X | . | .
   ---+---+---
 2  O | X | O
   ---+---+---
 3  . | . | X

Result: You win!
```

### Vacuum cleaner agent (two rooms)

```text
Enter the starting location (A/B): A
Enter status of room A (Clean/Dirty): Dirty
Enter status of room B (Clean/Dirty): Dirty

Step 1: Location = A, Status = Dirty -> Action = Suck
Step 2: Location = A, Status = Clean -> Action = Move Right
Step 3: Location = B, Status = Dirty -> Action = Suck
Step 4: Location = B, Status = Clean -> both rooms are clean, agent stops.
```

### Vacuum cleaner with obstacles

```text
Number of rows: 3
Enter each row as symbols separated by spaces (0 clean, 1 dirty, X obstacle):
Row 1: 1 0 X
Row 2: 0 X 1
Row 3: 1 0 1
Starting cell (row col, from 0): 0 0

Initial room (V = vacuum):
  V 0 X
  0 X 1
  1 0 1

At (0, 0): dirty -> CLEAN
Move DOWN to (1, 0)
Move DOWN to (2, 0)
At (2, 0): dirty -> CLEAN
Move RIGHT to (2, 1)
At (2, 1): obstacle UP at (1, 1), skipping
Move RIGHT to (2, 2)
At (2, 2): dirty -> CLEAN
Move UP to (1, 2)
At (1, 2): dirty -> CLEAN

Final room (vacuum stopped at (1, 2)):
  0 0 X
  0 X V
  0 0 0

Cells cleaned: 4. All reachable dirty cells are clean.
```
