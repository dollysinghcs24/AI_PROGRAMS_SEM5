# Program 3(i): 8-puzzle using Depth First Search (DFS)
# Dolly Singh - 1BF24CS106
#
# Algorithm DFS(start, goal):
# 1. Create an empty stack and push (start, path).
# 2. Create an empty visited set.
# 3. While the stack is not empty:
#    a. pop the top state and its path
#    b. if the state is already visited, continue
#    c. if state == goal, return the path
#    d. mark the state as visited
#    e. generate successors by moving the blank UP, DOWN, LEFT or RIGHT
#    f. push every successor that is not visited
# 4. If the stack becomes empty, return failure.

from puzzle_common import GOAL, successors, read_state, show_path


def dfs(start, goal=GOAL, max_depth=10):
    stack = [(start, [])]
    visited = set()
    expanded = 0
    while stack:
        state, path = stack.pop()
        if state in visited:
            continue
        if state == goal:
            return path, expanded
        visited.add(state)
        expanded += 1
        if (
            len(path) >= max_depth
        ):  # depth cap so DFS does not run down one endless branch
            continue
        # push in reverse so that UP is tried first
        for move, nxt in reversed(successors(state)):
            if nxt not in visited:
                stack.append((nxt, path + [move]))
    return None, expanded


if __name__ == "__main__":
    start = read_state("Enter the initial state (9 numbers, 0 = blank): ")
    path, expanded = dfs(start)
    if path is None:
        print("Goal not reachable within the depth limit.")
    else:
        print(f"\nGoal found by DFS after expanding {expanded} states.")
        print(f"Moves ({len(path)}):", " -> ".join(path) if path else "none")
        if len(path) <= 12:
            show_path(start, path)
