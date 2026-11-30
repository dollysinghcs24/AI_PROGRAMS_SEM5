# Program 9: FOL knowledge base - prove a query using Resolution
# Dolly Singh - 1BF24CS106
#
# Algorithm (from the lab record):
# 1. Read the case study and identify the facts, rules and goal.
# 2. Convert the statements into FOL.
# 3. Negate the goal and add it to the KB.
# 4. Convert every statement into clause (CNF) form:
#       a rule  A(x) & B(x) -> C(x)  becomes the clause  !A(x) | !B(x) | C(x)
# 5. Select two clauses containing complementary literals and apply unification.
# 6. Apply the resolution rule to generate a new clause.
# 7. If the empty clause is obtained, the goal is proved;
#    otherwise it cannot be proved from the given clauses.
#
# A literal is stored as (predicate, args, positive), e.g. ("Cat", ("Tom",), True).

import re
from itertools import combinations


def parse_atom(text):
    name, args = re.fullmatch(r"\s*(\w+)\((.*)\)\s*", text).groups()
    return name, tuple(a.strip() for a in args.split(","))


def lit_str(l):
    return ("" if l[2] else "!") + f"{l[0]}({', '.join(l[1])})"


def clause_str(c):
    return " | ".join(sorted(lit_str(l) for l in c)) if c else "{}  (empty clause)"


def is_var(t):
    return t[0].islower()


def unify_args(a, b):
    theta = {}
    for x, y in zip(a, b):
        x, y = theta.get(x, x), theta.get(y, y)
        if x == y:
            continue
        if is_var(x):
            theta[x] = y
        elif is_var(y):
            theta[y] = x
        else:
            return None
    return theta


def apply(clause, theta):
    return frozenset(
        (p, tuple(theta.get(a, a) for a in args), pos) for p, args, pos in clause
    )


def resolve(c1, c2):
    """All resolvents of two clauses, with the substitution used."""
    out = []
    for l1 in c1:
        for l2 in c2:
            if l1[0] == l2[0] and l1[2] != l2[2] and len(l1[1]) == len(l2[1]):
                theta = unify_args(l1[1], l2[1])
                if theta is not None:
                    new = apply(c1 - {l1}, theta) | apply(c2 - {l2}, theta)
                    out.append((new, theta))
    return out


def resolution(clauses, max_rounds=10):
    known = list(dict.fromkeys(clauses))
    print("Clauses (KB + negated goal):")
    for i, c in enumerate(known, 1):
        print(f"  C{i}: {clause_str(c)}")
    print("\nResolution steps:")
    step = 0
    for _ in range(max_rounds):
        new = []
        for (i, a), (j, b) in combinations(enumerate(known, 1), 2):
            for res, theta in resolve(a, b):
                if res in known or res in new:
                    continue
                step += 1
                subs = ", ".join(f"{k}/{v}" for k, v in theta.items())
                label = f"C{len(known) + len(new) + 1}"
                print(
                    f"  {step}. resolve C{i} and C{j}"
                    + (f" with {{{subs}}}" if subs else "")
                    + f"  ->  {label}: {clause_str(res)}"
                )
                if not res:
                    return True
                new.append(res)
        if not new:
            return False
        known.extend(new)
    return False


if __name__ == "__main__":
    print("Enter facts one per line, e.g. Cat(Tom)  (blank line to finish):")
    kb = []
    while (line := input()).strip():
        kb.append(frozenset({(*parse_atom(line), True)}))
    print("Enter rules as  A(x) & B(x) -> C(x)  (blank line to finish):")
    while (line := input()).strip():
        left, right = line.split("->")
        lits = {(*parse_atom(p), False) for p in left.split("&")} | {
            (*parse_atom(right), True)
        }
        kb.append(frozenset(lits))
    goal = parse_atom(input("Enter the goal to prove: "))
    kb.append(frozenset({(*goal, False)}))  # negate the goal and add it to the KB
    print()
    proved = resolution(kb)
    goal_text = f"{goal[0]}({', '.join(goal[1])})"
    print(
        "\nEmpty clause derived - query proved!"
        if proved
        else "\nQuery cannot be proved."
    )
    print(f"{goal_text} is {'TRUE' if proved else 'NOT proved'}")
