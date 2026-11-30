# Program 8: Create a knowledge base of first-order logic statements and prove a query using forward reasoning

**Date:** 23-11-2026

## Aim

Build a knowledge base of FOL facts and rules and prove a query by forward chaining with unification.

## Files

- `forward_reasoning.py`: Forward reasoning (sample run in `output.txt`)

## How to run

```bash
python forward_reasoning.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)

## Sample output

### Forward reasoning

```text
Enter facts one per line (blank line to finish):
Human(Socrates)

Enter rules as  Cond1(x) & Cond2(x) -> Conclusion(x)  (blank line to finish):
Human(x) -> Mortal(x)

Enter the query: Mortal(Socrates)

Initial facts:
    Human(Socrates)

Round 1: applying rule  Human(x) -> Mortal(x)
   substitution : x = Socrates
   new fact     : Mortal(Socrates)

No more new facts can be derived.
Query: Mortal(Socrates)
RESULT: TRUE - query successfully proved.
```
