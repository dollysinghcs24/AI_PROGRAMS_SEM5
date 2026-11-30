# Program 3(ii): 8-puzzle using Iterative Deepening Search (IDS)
# Dolly Singh - 1BF24CS106
#
# Algorithm IDS(start, goal):
# 1. Set depth = 0.
# 2. Repeat:
#    a. perform Depth-Limited Search(start, goal, depth)
#    b. if the goal is found, return the solution path
#    c. increase depth by 1
#
# DLS(state, goal, limit, path):
# 1. If state == goal, return path.
# 2. If limit == 0, return failure.
# 3. For each successor not already in the current path:
#    run DLS(successor, goal, limit - 1, path + move); if found, return it.
# 4. Return failure.

from puzzle_common import GOAL, successors, read_state, show_path


def dls(state, goal, limit, path, on_path):
    if state == goal:
        return path
    if limit == 0:
        return None
    for move, nxt in successors(state):
        if nxt in on_path:  # avoid going round in a loop
            continue
        on_path.add(nxt)
        found = dls(nxt, goal, limit - 1, path + [move], on_path)
        on_path.discard(nxt)
        if found is not None:
            return found
    return None


def ids(start, goal=GOAL, max_depth=25):
    for depth in range(max_depth + 1):
        print(f"Searching with depth limit {depth} ...")
        result = dls(start, goal, depth, [], {start})
        if result is not None:
            return result, depth
    return None, max_depth


if __name__ == "__main__":
    start = read_state("Enter the initial state (9 numbers, 0 = blank): ")
    path, depth = ids(start)
    if path is None:
        print("No solution within the maximum depth.")
    else:
        print(f"\nGoal found at depth {depth}.")
        print("Moves:", " -> ".join(path) if path else "none")
        show_path(start, path)
