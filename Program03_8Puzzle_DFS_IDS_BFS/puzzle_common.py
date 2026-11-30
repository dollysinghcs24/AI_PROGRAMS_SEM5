# Shared helpers for the 8-puzzle programs (DFS, IDS, BFS)
# Dolly Singh - 1BF24CS106
# A state is a tuple of 9 numbers read row by row; 0 is the blank tile.

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
# the blank moves in this order, as in the lab record: UP, DOWN, LEFT, RIGHT
DIRECTIONS = [("UP", -3), ("DOWN", 3), ("LEFT", -1), ("RIGHT", 1)]


def successors(state):
    """Every state reachable by sliding the blank one step, with the move name."""
    b = state.index(0)
    row, col = divmod(b, 3)
    result = []
    for name, shift in DIRECTIONS:
        if (
            (name == "UP" and row == 0)
            or (name == "DOWN" and row == 2)
            or (name == "LEFT" and col == 0)
            or (name == "RIGHT" and col == 2)
        ):
            continue
        t = b + shift
        new = list(state)
        new[b], new[t] = new[t], new[b]
        result.append((name, tuple(new)))
    return result


def read_state(prompt):
    nums = tuple(int(x) for x in input(prompt).split())
    if sorted(nums) != list(range(9)):
        raise SystemExit("Please enter the numbers 0-8 exactly once each.")
    return nums


def show(state):
    for i in range(0, 9, 3):
        print("   " + " ".join(str(x) if x else "_" for x in state[i : i + 3]))


def show_path(start, moves):
    state = start
    print("\nInitial state:")
    show(state)
    for m in moves:
        state = dict(successors(state))[m]
        print(f"  | {m}")
        show(state)
