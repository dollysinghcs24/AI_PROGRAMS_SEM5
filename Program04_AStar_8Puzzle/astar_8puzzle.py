# Program 4: A* search for the 8-puzzle (Manhattan distance heuristic)
# Dolly Singh - 1BF24CS106
#
# Algorithm:
# 1. Initialise the initial state and the goal state.
# 2. Evaluation function f(n) = g(n) + h(n)
#      g(n) = cost from the initial state to n (number of moves)
#      h(n) = Manhattan distance of every tile from its goal position
# 3. Insert the initial state into a priority queue (OPEN list).
# 4. Select the state with the minimum f(n).
# 5. If it is the goal, display the solution.
# 6. Otherwise generate all neighbours by moving the blank up, down, left or right,
#    compute g, h and f for each, and add them to the queue (keeping the best cost).
# 7. Repeat until the goal is reached.

import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
STEP = {"UP": -3, "DOWN": 3, "LEFT": -1, "RIGHT": 1}


def manhattan(state):
    total = 0
    for idx, tile in enumerate(state):
        if tile:
            goal_idx = GOAL.index(tile)
            total += abs(idx // 3 - goal_idx // 3) + abs(idx % 3 - goal_idx % 3)
    return total


def neighbours(state):
    b = state.index(0)
    r, c = divmod(b, 3)
    allowed = {"UP": r > 0, "DOWN": r < 2, "LEFT": c > 0, "RIGHT": c < 2}
    for move, ok in allowed.items():
        if ok:
            t = b + STEP[move]
            s = list(state)
            s[b], s[t] = s[t], s[b]
            yield move, tuple(s)


def a_star(start):
    open_list = [(manhattan(start), 0, start)]  # (f, g, state)
    best_g = {start: 0}
    came_from = {start: (None, None)}
    expanded = 0
    while open_list:
        f, g, state = heapq.heappop(open_list)
        if g > best_g[state]:
            continue  # stale queue entry
        expanded += 1
        if state == GOAL:
            moves, s = [], state
            while came_from[s][0] is not None:
                parent, move = came_from[s]
                moves.append((move, s))
                s = parent
            return list(reversed(moves)), expanded
        for move, nxt in neighbours(state):
            ng = g + 1
            if ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                came_from[nxt] = (state, move)
                heapq.heappush(open_list, (ng + manhattan(nxt), ng, nxt))
    return None, expanded


def show(state):
    for i in range(0, 9, 3):
        print("   " + " ".join(str(x) if x else "0" for x in state[i : i + 3]))


if __name__ == "__main__":
    start = tuple(
        int(x)
        for x in input("Enter the initial state (9 numbers, 0 = blank): ").split()
    )
    print("\nInitial state   (h = %d)" % manhattan(start))
    show(start)
    steps, expanded = a_star(start)
    if steps is None:
        print("No solution exists for this start state.")
    else:
        for g, (move, s) in enumerate(steps, 1):
            h = manhattan(s)
            print(f"\nMove {g}: {move:<5}   g = {g}, h = {h}, f = {g + h}")
            show(s)
        print(f"\nGoal reached. Moves: {len(steps)}   States expanded: {expanded}")
