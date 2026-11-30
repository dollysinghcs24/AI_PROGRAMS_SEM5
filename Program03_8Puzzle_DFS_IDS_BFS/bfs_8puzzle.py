# Program 3(iii): 8-puzzle using Breadth First Search (BFS)
# Dolly Singh - 1BF24CS106
#
# Algorithm BFS(start, goal):
# 1. Create an empty queue and enqueue (start, path).
# 2. Create an empty visited set.
# 3. While the queue is not empty:
#    a. dequeue the front state and its path
#    b. if the state is already visited, continue
#    c. if state == goal, return the path
#    d. mark the state as visited
#    e. generate successors by moving the blank UP, DOWN, LEFT or RIGHT
#    f. enqueue every successor that is not visited
# 4. If the queue becomes empty, return failure.

from collections import deque
from puzzle_common import GOAL, successors, read_state, show_path


def bfs(start, goal=GOAL):
    queue = deque([(start, [])])
    visited = set()
    while queue:
        state, path = queue.popleft()
        if state in visited:
            continue
        if state == goal:
            return path, len(visited)
        visited.add(state)
        for move, nxt in successors(state):
            if nxt not in visited:
                queue.append((nxt, path + [move]))
    return None, len(visited)


if __name__ == "__main__":
    start = read_state("Enter the initial state (9 numbers, 0 = blank): ")
    path, explored = bfs(start)
    if path is None:
        print("This start state cannot reach the goal.")
    else:
        print(f"\nGoal found! States explored: {explored}")
        print("Path:", " -> ".join(path) if path else "already at goal")
        show_path(start, path)
        print("\nGoal found!")
