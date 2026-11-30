# Program 12: Create a knowledge base using propositional logic and show that the given query entails the knowledge base or not

**Date:** 30-11-2026

## Aim

Determine whether a given query is true using the facts and rules stored in a knowledge base (TELL facts and rules, infer new facts until nothing changes, then ASK the query).

## Files

- `propositional_entailment.py`: Propositional entailment (sample run in `output.txt`)

## How to run

```bash
python propositional_entailment.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)
![Algorithm page 2](algorithm/algorithm_page2.jpg)

## Sample output

### Propositional entailment

```text
Enter facts (e.g. P) and rules (e.g. P -> Q or A & B -> C).
Press Enter on a blank line to finish.
TELL: P = True
TELL: P -> Q
TELL: Q -> R
TELL: 

Initial KB:
  P = True
  P -> Q
  Q -> R

Inferred facts:
  Q = True   (from P -> Q, pass 1)
  R = True   (from Q -> R, pass 1)

Query: R
Result: True
Query is entailed by KB
```
