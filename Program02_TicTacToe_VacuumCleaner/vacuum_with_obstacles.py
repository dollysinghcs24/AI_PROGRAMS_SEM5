# Program 2c: Vacuum cleaner in a room grid with obstacles
# Dolly Singh - 1BF24CS106
#
# Grid marks:  0 = clean cell,  1 = dirty cell,  X = obstacle
# While dirty cells still exist:
#   - if the current cell is dirty, clean it
#   - check UP, DOWN, LEFT, RIGHT; drop moves that leave the room or hit an obstacle
#   - if there is an unvisited valid cell, move there and mark it visited
#   - otherwise backtrack to the previous cell
# Stop when every reachable dirty cell is clean.

MOVES = {"UP": (-1, 0), "DOWN": (1, 0), "LEFT": (0, -1), "RIGHT": (0, 1)}


def show(room, pos):
    for r, row in enumerate(room):
        print(
            "  "
            + " ".join("V" if (r, c) == pos else cell for c, cell in enumerate(row))
        )
    print()


def clean_room(room, start):
    rows, cols = len(room), len(room[0])
    path, visited = [start], {start}
    pos, cleaned = start, 0
    while path:
        r, c = pos
        if room[r][c] == "1":
            room[r][c] = "0"
            cleaned += 1
            print(f"At {pos}: dirty -> CLEAN")
        if not any(cell == "1" for row in room for cell in row):
            break
        for name, (dr, dc) in MOVES.items():
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue  # outside the room
            if room[nr][nc] == "X":
                print(f"At {pos}: obstacle {name} at {(nr, nc)}, skipping")
                continue
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                path.append((nr, nc))
                pos = (nr, nc)
                print(f"Move {name} to {pos}")
                break
        else:
            path.pop()  # dead end: backtrack
            if path:
                pos = path[-1]
                print(f"Backtrack to {pos}")
    return cleaned, pos


if __name__ == "__main__":
    n = int(input("Number of rows: "))
    print(
        "Enter each row as symbols separated by spaces"
        " (0 clean, 1 dirty, X obstacle):"
    )
    room = [input(f"Row {i + 1}: ").split() for i in range(n)]
    r, c = map(int, input("Starting cell (row col, from 0): ").split())
    print("\nInitial room (V = vacuum):")
    show(room, (r, c))
    count, end = clean_room(room, (r, c))
    print(f"\nFinal room (vacuum stopped at {end}):")
    show(room, end)
    left = sum(cell == "1" for row in room for cell in row)
    print(
        f"Cells cleaned: {count}.",
        (
            "All reachable dirty cells are clean."
            if left == 0
            else f"{left} dirty cell(s) unreachable."
        ),
    )
