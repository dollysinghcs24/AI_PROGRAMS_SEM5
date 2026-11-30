# Program 12: Knowledge base using propositional logic - show whether the
#             given query is entailed by the knowledge base
# Dolly Singh - 1BF24CS106
#
# Aim: to determine whether a given query is true using the facts and rules
#      stored in a knowledge base (KB).
#
# Pseudocode (from the lab record):
#   Start
#     Initialize Knowledge Base (KB)
#     TELL(KB, P = True)
#     TELL(KB, P -> Q)
#     TELL(KB, Q -> R)
#     Repeat
#       for each rule (A -> B) in KB
#         IF A is true AND B is not known
#           TELL(KB, B = True)
#         END IF
#       END FOR
#     UNTIL no new facts are added
#     Input Query
#     IF Query is True in KB
#       print "Query is entailed by KB"
#     ELSE
#       print "Query cannot be inferred"
#     END IF
#   End
#
# A rule may have several conditions joined by &, e.g.  A & B -> C


class KnowledgeBase:
    def __init__(self):
        self.facts = []  # symbols known to be True, in the order they were learnt
        self.rules = []  # (list of premise symbols, conclusion symbol)

    def tell(self, sentence):
        """Add a fact 'P' / 'P = True' or a rule 'A -> B' / 'A & B -> C'."""
        sentence = sentence.strip()
        if "->" in sentence:
            left, right = sentence.split("->", 1)
            premises = [p.strip() for p in left.split("&") if p.strip()]
            conclusion = right.strip()
            if not premises or not conclusion:
                raise ValueError(f"Bad rule: {sentence!r}")
            self.rules.append((premises, conclusion))
        else:
            symbol = sentence.split("=")[0].strip()
            if symbol and symbol not in self.facts:
                self.facts.append(symbol)

    def infer(self):
        """Forward chaining: fire every rule whose conditions are all true,
        until no new facts are added. Returns the newly inferred facts."""
        inferred, rounds = [], 0
        while True:
            rounds += 1
            new_fact_added = False
            for premises, conclusion in self.rules:
                known = all(p in self.facts for p in premises)
                if known and conclusion not in self.facts:
                    self.facts.append(conclusion)  # TELL(KB, B = True)
                    inferred.append((conclusion, premises, rounds))
                    new_fact_added = True
            if not new_fact_added:
                return inferred

    def ask(self, query):
        return query.strip() in self.facts


def show_kb(kb):
    for f in kb.facts:
        print(f"  {f} = True")
    for premises, conclusion in kb.rules:
        print(f"  {' & '.join(premises)} -> {conclusion}")


if __name__ == "__main__":
    kb = KnowledgeBase()
    print("Enter facts (e.g. P) and rules (e.g. P -> Q or A & B -> C).")
    print("Press Enter on a blank line to finish.")
    while True:
        line = input("TELL: ").strip()
        if not line:
            break
        kb.tell(line)

    print("\nInitial KB:")
    show_kb(kb)

    inferred = kb.infer()
    print("\nInferred facts:")
    if not inferred:
        print("  none")
    for fact, premises, rnd in inferred:
        rule = " & ".join(premises) + " -> " + fact
        print(f"  {fact} = True   (from {rule}, pass {rnd})")

    query = input("\nQuery: ").strip()
    result = kb.ask(query)
    print(f"Result: {result}")
    if result:
        print("Query is entailed by KB")
    else:
        print("Query cannot be inferred")
