# Program 2a: Tic-Tac-Toe (human 'X' vs computer 'O')
# Dolly Singh - 1BF24CS106
#
# Algorithm (from the lab record):
# 1. Start with a 3x3 board with all cells empty.
# 2. Assign 'X' to the human and 'O' to the computer.
# 3. The human places 'X' in any empty cell.
# 4. The computer places 'O' in any empty cell.
# 5. Check whether 'X' or 'O' has won.
# 6. If nobody has won, repeat steps 3 and 4, checking for a winner each time.
# 7. Display the winner (or a draw) when the game is over.

import random

EMPTY = "."


def show(grid):
    print("\n    1   2   3")
    for r in range(3):
        print(f" {r + 1}  " + " | ".join(grid[r]))
        if r < 2:
            print("   ---+---+---")
    print()


def lines(grid):
    """All 8 lines of the board: 3 rows, 3 columns, 2 diagonals."""
    rows = [grid[r] for r in range(3)]
    cols = [[grid[r][c] for r in range(3)] for c in range(3)]
    diags = [[grid[i][i] for i in range(3)], [grid[i][2 - i] for i in range(3)]]
    return rows + cols + diags


def winner(grid):
    for line in lines(grid):
        if line[0] != EMPTY and line.count(line[0]) == 3:
            return line[0]
    return None


def empty_cells(grid):
    return [(r, c) for r in range(3) for c in range(3) if grid[r][c] == EMPTY]


def human_move(grid):
    while True:
        try:
            r, c = map(
                int, input("Your move - enter row and column (1-3 1-3): ").split()
            )
            if (r - 1, c - 1) in empty_cells(grid):
                grid[r - 1][c - 1] = "X"
                return
            print("That cell is taken or outside the board, try again.")
        except ValueError:
            print("Please type two numbers, for example: 2 3")


def computer_move(grid):
    r, c = random.choice(empty_cells(grid))
    grid[r][c] = "O"
    print(f"Computer places O at row {r + 1}, column {c + 1}")


def play():
    grid = [[EMPTY] * 3 for _ in range(3)]
    print("TIC-TAC-TOE  |  You: X   Computer: O")
    show(grid)
    turn = "X"
    while True:
        human_move(grid) if turn == "X" else computer_move(grid)
        show(grid)
        win = winner(grid)
        if win:
            print("Result:", "You win!" if win == "X" else "Computer wins!")
            return
        if not empty_cells(grid):
            print("Result: It's a draw!")
            return
        turn = "O" if turn == "X" else "X"


if __name__ == "__main__":
    play()
