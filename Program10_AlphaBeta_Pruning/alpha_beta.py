# Program 10: Alpha-Beta pruning to optimise the Minimax algorithm
# Dolly Singh - 1BF24CS106
#
# Pseudocode (from the lab record):
# alphabeta(node, depth, alpha, beta, maximizing):
#     if depth == 0 or node is terminal: return node value
#     if maximizing:
#         best = -INF
#         for each child: value = alphabeta(child, depth-1, alpha, beta, False)
#                         best = max(best, value); alpha = max(alpha, best)
#                         if alpha >= beta: break        (prune)
#     else:
#         best = +INF
#         for each child: value = alphabeta(child, depth-1, alpha, beta, True)
#                         best = min(best, value); beta = min(beta, best)
#                         if alpha >= beta: break        (prune)
#     return best
#
# The game tree is a complete tree: the user gives the leaf values, the branching
# factor and whether the root is MAX or MIN.

import math

pruned = []


def alphabeta(leaves, lo, hi, depth, alpha, beta, maximizing, branching, indent=""):
    """Search the subtree whose leaves are leaves[lo:hi]."""
    if depth == 0:
        print(f"{indent}leaf = {leaves[lo]}")
        return leaves[lo]
    kind = "MAX" if maximizing else "MIN"
    print(f"{indent}{kind} node  (alpha = {alpha}, beta = {beta})")
    size = (hi - lo) // branching
    best = -math.inf if maximizing else math.inf
    for k in range(branching):
        a, b = lo + k * size, lo + (k + 1) * size
        value = alphabeta(
            leaves,
            a,
            b,
            depth - 1,
            alpha,
            beta,
            not maximizing,
            branching,
            indent + "    ",
        )
        if maximizing:
            best = max(best, value)
            if best > alpha:
                alpha = best
                print(f"{indent}  alpha updated to {alpha}")
        else:
            best = min(best, value)
            if best < beta:
                beta = best
                print(f"{indent}  beta updated to {beta}")
        if alpha >= beta:
            cut = leaves[b:hi]
            pruned.extend(cut)
            print(
                f"{indent}  alpha ({alpha}) >= beta ({beta}):"
                f" pruning remaining branch {cut}"
            )
            break
    print(f"{indent}{kind} returns {best}")
    return best


if __name__ == "__main__":
    leaves = [int(x) for x in input("Enter the leaf values: ").split()]
    branching = int(input("Enter the branching factor: "))
    root_max = input("Is the root a MAX node? (y/n): ").strip().lower() == "y"
    depth = round(math.log(len(leaves), branching))
    if branching**depth != len(leaves):
        raise SystemExit(
            "The number of leaves must be a power of the branching factor."
        )
    print(f"\nDepth of the tree: {depth}\n")
    value = alphabeta(
        leaves, 0, len(leaves), depth, -math.inf, math.inf, root_max, branching
    )
    print(f"\nOptimal value at the root : {value}")
    print(
        f"Pruned leaves             : {pruned if pruned else 'none'}"
        f"  (count = {len(pruned)})"
    )
