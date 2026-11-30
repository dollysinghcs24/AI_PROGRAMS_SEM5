# Program 11: Convert a first-order logic (FOL) statement into
#             Conjunctive Normal Form (CNF)
# Dolly Singh - 1BF24CS106
#
# Steps (from the lab record):
#   1. Remove implications          (P -> Q)  becomes  (!P | Q)
#   2. Move NOT inwards             De Morgan's laws, !!P becomes P
#   3. Standardize variables        rename so every quantifier uses its own variable
#   4. Remove existential quantifiers by Skolemization
#   5. Drop the universal quantifiers
#   6. Distribute OR over AND       P | (Q & R)  becomes  (P | Q) & (P | R)
#   7. Display the CNF
#
# Input syntax:  !  (not)   &  (and)   |  (or)   ->  (implies)   <->  (iff)
#                forall x ...   exists x ...   predicates like Loves(x, y)

import re

TOKEN = re.compile(r"\s*(<->|->|forall|exists|[!~&|(),]|[A-Za-z_][A-Za-z0-9_]*)")


# ---------------------------------------------------------------- parsing
def tokenize(text):
    pos, out = 0, []
    text = text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"Unexpected character at: {text[pos:]}")
        out.append(m.group(1))
        pos = m.end()
    return out


class Parser:
    def __init__(self, tokens):
        self.t, self.i = tokens, 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self, expected=None):
        tok = self.peek()
        if expected and tok != expected:
            raise ValueError(f"Expected {expected}, found {tok}")
        self.i += 1
        return tok

    def parse(self):
        node = self.iff()
        if self.peek() is not None:
            raise ValueError(f"Unexpected token {self.peek()}")
        return node

    def iff(self):
        left = self.imp()
        while self.peek() == "<->":
            self.take()
            left = ("iff", left, self.imp())
        return left

    def imp(self):
        left = self.disj()
        if self.peek() == "->":
            self.take()
            return ("imp", left, self.imp())
        return left

    def disj(self):
        left = self.conj()
        while self.peek() == "|":
            self.take()
            left = ("or", left, self.conj())
        return left

    def conj(self):
        left = self.unary()
        while self.peek() == "&":
            self.take()
            left = ("and", left, self.unary())
        return left

    def unary(self):
        tok = self.peek()
        if tok in ("!", "~"):
            self.take()
            return ("not", self.unary())
        if tok in ("forall", "exists"):
            self.take()
            var = self.take()
            return ("all" if tok == "forall" else "ex", var, self.unary())
        if tok == "(":
            self.take()
            node = self.iff()
            self.take(")")
            return node
        name = self.take()
        args = []
        if self.peek() == "(":
            self.take()
            while True:
                args.append(self.take())
                if self.peek() == ",":
                    self.take()
                    continue
                self.take(")")
                break
        return ("atom", name, tuple(args))


# ---------------------------------------------------------------- printing
def show(n, parent=None):
    k = n[0]
    if k == "atom":
        return n[1] + (f"({', '.join(n[2])})" if n[2] else "")
    if k == "not":
        return "!" + show(n[1], "not")
    if k in ("all", "ex"):
        return f"{'forall' if k == 'all' else 'exists'} {n[1]} " + show(n[2], k)
    sym = {"and": " & ", "or": " | ", "imp": " -> ", "iff": " <-> "}[k]
    s = show(n[1], k) + sym + show(n[2], k)
    # brackets only where needed: a chain of the same & or | needs none
    return s if parent is None or (parent == k and k in ("and", "or")) else f"({s})"


# ---------------------------------------------------------------- the 6 steps
def remove_implications(n):
    k = n[0]
    if k == "atom":
        return n
    if k == "not":
        return ("not", remove_implications(n[1]))
    if k in ("all", "ex"):
        return (k, n[1], remove_implications(n[2]))
    a, b = remove_implications(n[1]), remove_implications(n[2])
    if k == "imp":
        return ("or", ("not", a), b)
    if k == "iff":
        return ("and", ("or", ("not", a), b), ("or", ("not", b), a))
    return (k, a, b)


def move_not_inwards(n):
    k = n[0]
    if k == "not":
        m = n[1]
        if m[0] == "not":
            return move_not_inwards(m[1])  # !!P = P
        if m[0] == "and":
            return (
                "or",
                move_not_inwards(("not", m[1])),
                move_not_inwards(("not", m[2])),
            )
        if m[0] == "or":
            return (
                "and",
                move_not_inwards(("not", m[1])),
                move_not_inwards(("not", m[2])),
            )
        if m[0] == "all":
            return ("ex", m[1], move_not_inwards(("not", m[2])))
        if m[0] == "ex":
            return ("all", m[1], move_not_inwards(("not", m[2])))
        return n
    if k in ("and", "or"):
        return (k, move_not_inwards(n[1]), move_not_inwards(n[2]))
    if k in ("all", "ex"):
        return (k, n[1], move_not_inwards(n[2]))
    return n


def rename(n, old, new):
    k = n[0]
    if k == "atom":
        return ("atom", n[1], tuple(new if a == old else a for a in n[2]))
    if k == "not":
        return ("not", rename(n[1], old, new))
    if k in ("all", "ex"):
        return n if n[1] == old else (k, n[1], rename(n[2], old, new))
    return (k, rename(n[1], old, new), rename(n[2], old, new))


def standardize(n, used=None):
    used = set() if used is None else used
    k = n[0]
    if k in ("all", "ex"):
        var = n[1]
        new = var
        i = 1
        while new in used:
            new = f"{var}{i}"
            i += 1
        used.add(new)
        return (k, new, standardize(rename(n[2], var, new), used))
    if k == "not":
        return ("not", standardize(n[1], used))
    if k in ("and", "or"):
        return (k, standardize(n[1], used), standardize(n[2], used))
    return n


def skolemize(n, universals=(), counter=None):
    counter = counter if counter is not None else [0]
    k = n[0]
    if k == "all":
        return ("all", n[1], skolemize(n[2], universals + (n[1],), counter))
    if k == "ex":
        counter[0] += 1
        term = (
            f"F{counter[0]}({', '.join(universals)})"
            if universals
            else f"C{counter[0]}"
        )
        return skolemize(rename(n[2], n[1], term), universals, counter)
    if k == "not":
        return ("not", skolemize(n[1], universals, counter))
    if k in ("and", "or"):
        return (
            k,
            skolemize(n[1], universals, counter),
            skolemize(n[2], universals, counter),
        )
    return n


def drop_universals(n):
    k = n[0]
    if k == "all":
        return drop_universals(n[2])
    if k == "not":
        return ("not", drop_universals(n[1]))
    if k in ("and", "or"):
        return (k, drop_universals(n[1]), drop_universals(n[2]))
    return n


def distribute(n):
    k = n[0]
    if k == "and":
        return ("and", distribute(n[1]), distribute(n[2]))
    if k == "or":
        a, b = distribute(n[1]), distribute(n[2])
        if a[0] == "and":
            return ("and", distribute(("or", a[1], b)), distribute(("or", a[2], b)))
        if b[0] == "and":
            return ("and", distribute(("or", a, b[1])), distribute(("or", a, b[2])))
        return ("or", a, b)
    return n


def clauses(n):
    if n[0] == "and":
        return clauses(n[1]) + clauses(n[2])
    return [n]


def to_cnf(text):
    expr = Parser(tokenize(text)).parse()
    print("Input FOL expression        :", show(expr))
    steps = [
        ("Step 1  remove implications", remove_implications),
        ("Step 2  move NOT inwards   ", move_not_inwards),
        ("Step 3  standardize vars   ", standardize),
        ("Step 4  Skolemization      ", skolemize),
        ("Step 5  drop universals    ", drop_universals),
        ("Step 6  distribute OR/AND  ", distribute),
    ]
    for label, fn in steps:
        expr = fn(expr)
        print(f"{label} : {show(expr)}")
    cl = clauses(expr)
    print(
        "Step 7  final CNF           :",
        " & ".join(f"({show(c)})" if c[0] == "or" else show(c) for c in cl),
    )
    print("        clauses             :", [show(c) for c in cl])
    return expr


if __name__ == "__main__":
    while True:
        text = input("\nEnter an FOL expression (blank line to stop): ")
        if not text.strip():
            break
        to_cnf(text)
