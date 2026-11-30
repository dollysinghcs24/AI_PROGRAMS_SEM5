# Program 2b: Vacuum cleaner agent (two rooms, A and B)
# Dolly Singh - 1BF24CS106
#
# Simple reflex agent from the lab record:
#   if status == Dirty      -> Suck
#   elif location == A      -> Move Right
#   elif location == B      -> Move Left
# The agent keeps acting until both rooms are clean.


def vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    if location == "A":
        return "Move Right"
    return "Move Left"


def run(start, rooms):
    location, step = start, 1
    while "Dirty" in rooms.values():
        action = vacuum_agent(location, rooms[location])
        print(
            f"Step {step}: Location = {location}, Status = {rooms[location]:5}"
            f" -> Action = {action}"
        )
        if action == "Suck":
            rooms[location] = "Clean"
        else:
            location = "B" if location == "A" else "A"
        step += 1
    print(
        f"Step {step}: Location = {location}, Status = Clean"
        " -> both rooms are clean, agent stops."
    )


if __name__ == "__main__":
    start = input("Enter the starting location (A/B): ").strip().upper()
    a = input("Enter status of room A (Clean/Dirty): ").strip().capitalize()
    b = input("Enter status of room B (Clean/Dirty): ").strip().capitalize()
    print()
    run(start, {"A": a, "B": b})
