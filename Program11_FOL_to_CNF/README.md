# Program 11: Convert a first-order logic statement into Conjunctive Normal Form (CNF)

**Date:** 30-11-2026

## Aim

Convert a first-order logic statement into CNF: remove implications, move NOT inwards, standardize variables, Skolemize, drop universal quantifiers and distribute OR over AND.

## Files

- `fol_to_cnf.py`: FOL to CNF (sample run in `output.txt`)

## How to run

```bash
python fol_to_cnf.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)

## Sample output

### FOL to CNF

```text

Enter an FOL expression (blank line to stop): P -> (Q & R)
Input FOL expression        : P -> (Q & R)
Step 1  remove implications : !P | (Q & R)
Step 2  move NOT inwards    : !P | (Q & R)
Step 3  standardize vars    : !P | (Q & R)
Step 4  Skolemization       : !P | (Q & R)
Step 5  drop universals     : !P | (Q & R)
Step 6  distribute OR/AND   : (!P | Q) & (!P | R)
Step 7  final CNF           : (!P | Q) & (!P | R)
        clauses             : ['!P | Q', '!P | R']

Enter an FOL expression (blank line to stop): forall x (Human(x) -> exists y Loves(x, y))
Input FOL expression        : forall x (Human(x) -> exists y Loves(x, y))
Step 1  remove implications : forall x (!Human(x) | exists y Loves(x, y))
Step 2  move NOT inwards    : forall x (!Human(x) | exists y Loves(x, y))
Step 3  standardize vars    : forall x (!Human(x) | exists y Loves(x, y))
Step 4  Skolemization       : forall x (!Human(x) | Loves(x, F1(x)))
Step 5  drop universals     : !Human(x) | Loves(x, F1(x))
Step 6  distribute OR/AND   : !Human(x) | Loves(x, F1(x))
Step 7  final CNF           : (!Human(x) | Loves(x, F1(x)))
        clauses             : ['!Human(x) | Loves(x, F1(x))']

Enter an FOL expression (blank line to stop):
```
