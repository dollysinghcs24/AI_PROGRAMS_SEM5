# Program 6: Simulated Annealing for the 8-Queens problem
# Dolly Singh - 1BF24CS106
#
# Algorithm (from the lab record):
# 1. Generate a random initial arrangement of 8 queens (one per column).
# 2. Initialise the temperature T = 1000.
# 3. Generate a random neighbouring state by moving one queen.
# 4. Change in cost: dE = cost(current) - cost(next).
# 5. If dE > 0, accept the new state.
# 6. Otherwise accept it with probability e^(dE / T).
# 7. Cool down: T = T * 0.99.
# 8. Repeat until T reaches its minimum or the cost becomes 0.
# 9. Display the final arrangement and its cost.

import math
import random

N = 8


def cost(state):
    """Number of pairs of queens attacking each other."""
    return sum(
        1
        for i in range(N)
        for j in range(i + 1, N)
        if state[i] == state[j] or abs(state[i] - state[j]) == j - i
    )


def random_neighbour(state):
    nxt = state[:]
    col = random.randrange(N)
    nxt[col] = random.choice(
        [r for r in range(N) if r != state[col]]
    )  # move one queen in its column
    return nxt


def simulated_annealing(T=1000.0, cooling=0.99, T_min=0.001):
    current = [random.randrange(N) for _ in range(N)]
    print(f"Initial state: {current}   cost = {cost(current)}")
    it = 0
    while T > T_min and cost(current) != 0:
        nxt = random_neighbour(current)
        dE = cost(current) - cost(nxt)
        if dE > 0 or random.random() < math.exp(dE / T):
            current = nxt
        T *= cooling
        it += 1
        if it % 200 == 0:
            print(f"  iteration {it:4d}   T = {T:9.4f}   cost = {cost(current)}")
    return current, cost(current), it


def board(state):
    for r in range(N):
        print("   " + " ".join("Q" if state[c] == r else "." for c in range(N)))


if __name__ == "__main__":
    attempts = int(input("Maximum number of annealing runs: "))
    for run in range(1, attempts + 1):
        print(f"\nRun {run}")
        state, c, iters = simulated_annealing()
        print(f"Final state: {state}   cost = {c}   (after {iters} iterations)")
        if c == 0:
            break
    print("\nFinal board:")
    board(state)
    print(
        "Solution found!"
        if c == 0
        else "Best arrangement found (not a full solution)."
    )
