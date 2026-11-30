# Program 7: Implement unification in first-order logic

**Date:** 16-11-2026

## Aim

Unify two first-order logic expressions and display the most general substitution, with the occurs check.

## Files

- `unification.py`: Unification (sample run in `output.txt`)

## How to run

```bash
python unification.py
```

Python 3.8 or later; only the standard library is used.

## Algorithm (handwritten, from the lab record)

![Algorithm page 1](algorithm/algorithm_page1.jpg)

## Sample output

### Unification

```text
Enter the first expression : Eats(x, Apple)
Enter the second expression: Eats(Riya, y)

  Substitute x -> Riya
  Substitute y -> Apple

Unification successful!
Substitution        : {'x': 'Riya', 'y': 'Apple'}
Unified expression  : ('Eats', 'Riya', 'Apple')
Readable form       : Eats(Riya, Apple)
```
