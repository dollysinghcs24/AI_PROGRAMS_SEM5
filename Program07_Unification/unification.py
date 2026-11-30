# Program 7: Unification in first-order logic
# Dolly Singh - 1BF24CS106
#
# Algorithm (from the lab record):
# 1. Read the two logical expressions.
# 2. Initialise an empty substitution dictionary.
# 3. If both expressions are identical, return the current substitution.
# 4. If either term is a variable, bind it to the other term after the occurs check.
# 5. If both terms are predicates/functions, their names and number of
#    arguments must match.
# 6. Recursively unify the corresponding arguments, applying the substitution so far.
# 7. If any step fails, unification fails.
# 8. Display the final substitution if unification is successful.
#
# Convention: names starting with a lowercase letter are variables (x, y, z),
# names starting with an uppercase letter are constants or predicates (Riya, Eats).

import re


def parse(text):
    """'Eats(x, Apple)' -> ('Eats', 'x', 'Apple'); nested terms -> nested tuples."""
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|[(),]", text)
    pos = 0

    def term():
        nonlocal pos
        name = tokens[pos]
        pos += 1
        if pos < len(tokens) and tokens[pos] == "(":
            pos += 1
            args = [term()]
            while tokens[pos] == ",":
                pos += 1
                args.append(term())
            pos += 1  # skip ')'
            return (name, *args)
        return name

    return term()


def is_variable(t):
    return isinstance(t, str) and t[0].islower()


def substitute(t, theta):
    if is_variable(t):
        return substitute(theta[t], theta) if t in theta else t
    if isinstance(t, tuple):
        return tuple(substitute(a, theta) for a in t)
    return t


def occurs(var, t, theta):
    t = substitute(t, theta)
    if t == var:
        return True
    return isinstance(t, tuple) and any(occurs(var, a, theta) for a in t[1:])


def unify(a, b, theta, trace):
    if theta is None:
        return None
    a, b = substitute(a, theta), substitute(b, theta)
    if a == b:
        return theta
    if is_variable(a):
        return bind(a, b, theta, trace)
    if is_variable(b):
        return bind(b, a, theta, trace)
    if isinstance(a, tuple) and isinstance(b, tuple):
        if a[0] != b[0] or len(a) != len(b):
            trace.append(f"Mismatch: {a[0]}/{len(a) - 1} vs {b[0]}/{len(b) - 1}")
            return None
        for x, y in zip(a[1:], b[1:]):
            theta = unify(x, y, theta, trace)
            if theta is None:
                return None
        return theta
    trace.append(f"Cannot unify constants {a} and {b}")
    return None


def bind(var, t, theta, trace):
    if occurs(var, t, theta):
        trace.append(f"Occurs check failed: {var} appears in {show(t)}")
        return None
    trace.append(f"Substitute {var} -> {show(t)}")
    return {**theta, var: t}


def show(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(show(a) for a in t[1:])})"
    return t


if __name__ == "__main__":
    e1 = parse(input("Enter the first expression : "))
    e2 = parse(input("Enter the second expression: "))
    trace = []
    theta = unify(e1, e2, {}, trace)
    print()
    for line in trace:
        print("  " + line)
    if theta is None:
        print("\nUnification failed.")
    else:
        final = {v: substitute(t, theta) for v, t in theta.items()}
        print("\nUnification successful!")
        print("Substitution        :", {v: show(t) for v, t in final.items()})
        unified = substitute(e1, final)
        print("Unified expression  :", unified)
        print("Readable form       :", show(unified))
