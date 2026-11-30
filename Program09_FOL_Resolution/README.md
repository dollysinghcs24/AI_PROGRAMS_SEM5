# Program 9: Create a knowledge base of first-order logic statements and prove a query using resolution

**Date:** 23-11-2026

## Aim

Convert the knowledge base to clauses, add the negated query and apply resolution until the empty clause is derived.

## Files

- `resolution.py`: Resolution (sample run in `output.txt`)

## How to run

```bash
python resolution.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)

## Sample output

### Resolution

```text
Enter facts one per line, e.g. Cat(Tom)  (blank line to finish):
Cat(Tom)

Enter rules as  A(x) & B(x) -> C(x)  (blank line to finish):
Cat(x) -> Mammal(x)

Enter the goal to prove: Mammal(Tom)

Clauses (KB + negated goal):
  C1: Cat(Tom)
  C2: !Cat(x) | Mammal(x)
  C3: !Mammal(Tom)

Resolution steps:
  1. resolve C1 and C2 with {x/Tom}  ->  C4: Mammal(Tom)
  2. resolve C2 and C3 with {x/Tom}  ->  C5: !Cat(Tom)
  3. resolve C1 and C5  ->  C6: {}  (empty clause)

Empty clause derived - query proved!
Mammal(Tom) is TRUE
```
