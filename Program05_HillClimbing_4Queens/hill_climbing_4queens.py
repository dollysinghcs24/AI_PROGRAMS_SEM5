# Program 5: Hill Climbing search for the 4-Queens problem
# Dolly Singh - 1BF24CS106
#
# Algorithm (from the lab record):
# 1. Place 4 queens, one in each column.
# 2. state[i] = row of the queen in column i.
# 3. Cost h = number of pairs of queens attacking each other.
# 4. If h = 0, display the solution and stop.
# 5. Neighbours: swap the row positions of any two queens.
# 6. Compute the cost of every neighbour and pick the lowest
#    (ties: the swap with the smallest column-index pair).
# 7. If that neighbour is better, move to it;
#    otherwise stop at a local minimum / plateau.
# 8. Repeat until the algorithm terminates.

N = 4


def cost(state):
    """Number of attacking pairs (same row or same diagonal)."""
    pairs = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                pairs += 1
    return pairs


def hill_climb(state):
    current, current_cost, step = list(state), cost(state), 1
    print(f"Initial state: {current}   cost = {current_cost}")
    while current_cost > 0:
        print(f"\nStep {step}")
        best, best_cost = None, current_cost
        for i in range(N - 1):
            for j in range(i + 1, N):
                nb = current[:]
                nb[i], nb[j] = nb[j], nb[i]
                c = cost(nb)
                print(f"  swap ({i},{j}) : {nb}   cost = {c}")
                if c < best_cost:  # strict '<' keeps the smallest index pair on ties
                    best, best_cost = nb, c
        if best is None:
            print("\nNo neighbour is better: stuck at a local minimum / plateau.")
            return current, current_cost
        current, current_cost = best, best_cost
        print(f"  -> move to {current}   cost = {current_cost}")
        step += 1
    return current, current_cost


def board(state):
    for r in range(N):
        print("   " + " ".join("Q" if state[c] == r else "." for c in range(N)))


if __name__ == "__main__":
    start = [
        int(x)
        for x in input(
            "Enter the row of the queen in each column (4 numbers, 0-3): "
        ).split()
    ]
    final, c = hill_climb(start)
    print(f"\nFinal state: {final}   cost = {c}")
    print(
        "Solution found!" if c == 0 else "Hill climbing stopped without a solution."
    )
    print("\nFinal board:")
    board(final)
