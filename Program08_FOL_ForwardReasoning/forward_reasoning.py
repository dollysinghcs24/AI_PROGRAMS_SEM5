# Program 8: FOL knowledge base - prove a query using forward reasoning
#            (forward chaining)
# Dolly Singh - 1BF24CS106
#
# Pseudocode (from the lab record):
#   create knowledge base KB, store known facts and IF-THEN rules in KB
#   input query
#   REPEAT
#       new_fact = false
#       FOR each rule in KB
#           match the rule's conditions with known facts using unification
#           IF all conditions are satisfied THEN
#               derive the conclusion
#               IF the conclusion is not already in KB THEN add it, new_fact = true
#   UNTIL new_fact == false
#   IF the query exists in KB THEN print "Query is TRUE" ELSE "Query cannot be proved"
#
# Facts look like  Human(Socrates)
# Rules look like  Human(x) & Greek(x) -> Mortal(x)     (lowercase = variable)

import re


def atom(text):
    name, args = re.fullmatch(r"\s*(\w+)\((.*)\)\s*", text).groups()
    return (name, *[a.strip() for a in args.split(",")])


def show(a):
    return f"{a[0]}({', '.join(a[1:])})"


def is_var(t):
    return t[0].islower()


def match(pattern, fact, theta):
    """Unify a rule condition with a ground fact, extending substitution theta."""
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    theta = dict(theta)
    for p, f in zip(pattern[1:], fact[1:]):
        if is_var(p):
            if theta.get(p, f) != f:
                return None
            theta[p] = f
        elif p != f:
            return None
    return theta


def all_matches(conditions, facts, theta=None):
    theta = theta or {}
    if not conditions:
        yield theta
        return
    for fact in facts:
        t = match(conditions[0], fact, theta)
        if t is not None:
            yield from all_matches(conditions[1:], facts, t)


def forward_chain(facts, rules, query):
    kb = set(facts)
    print("Initial facts:")
    for f in facts:
        print("   ", show(f))
    rnd = 1
    while True:
        new = []
        for conds, concl in rules:
            for theta in all_matches(conds, kb):
                derived = (concl[0], *[theta.get(a, a) for a in concl[1:]])
                if derived not in kb and derived not in new:
                    rule = " & ".join(show(c) for c in conds) + " -> " + show(concl)
                    subs = ", ".join(f"{v} = {c}" for v, c in theta.items())
                    print(f"\nRound {rnd}: applying rule  {rule}")
                    print(f"   substitution : {subs}")
                    print(f"   new fact     : {show(derived)}")
                    new.append(derived)
        if not new:
            break
        kb.update(new)
        rnd += 1
    print("\nNo more new facts can be derived.")
    print(f"Query: {show(query)}")
    if query in kb:
        print("RESULT: TRUE - query successfully proved.")
    else:
        print("RESULT: query cannot be proved from the knowledge base.")


if __name__ == "__main__":
    print("Enter facts one per line (blank line to finish):")
    facts = []
    while (line := input()).strip():
        facts.append(atom(line))
    print(
        "Enter rules as  Cond1(x) & Cond2(x) -> Conclusion(x)"
        "  (blank line to finish):"
    )
    rules = []
    while (line := input()).strip():
        left, right = line.split("->")
        rules.append(([atom(c) for c in left.split("&")], atom(right)))
    query = atom(input("Enter the query: "))
    print()
    forward_chain(facts, rules, query)
