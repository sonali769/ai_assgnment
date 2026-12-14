import heapq

# Goal state
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Function to print puzzle
def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()

# Calculate Manhattan Distance
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            x = (state[i] - 1) // 3
            y = (state[i] - 1) % 3

            r = i // 3
            c = i % 3

            distance += abs(x-r) + abs(y-c)

    return distance

# A* Search Algorithm
def solve(start):

    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start, []))

    visited = set()

    while pq:

        f, g, state, path = heapq.heappop(pq)

        if state in visited:
            continue

        visited.add(state)

        if state == GOAL:
            print("Solution found!")
            for step in path + [state]:
                print_puzzle(step)
            return

        zero = state.index(0)

        moves = [-3, 3, -1, 1]

        for move in moves:
            new = zero + move

            if 0 <= new < 9:
                if move == -1 and zero % 3 == 0:
                    continue
                if move == 1 and zero % 3 == 2:
                    continue

                new_state = list(state)
                new_state[zero], new_state[new] = new_state[new], new_state[zero]

                new_state = tuple(new_state)

                if new_state not in visited:
                    new_g = g + 1
                    new_f = new_g + heuristic(new_state)

                    heapq.heappush(
                        pq,
                        (new_f, new_g, new_state, path + [state])
                    )

    print("No solution found!")


# Main program
print("Enter initial puzzle (use 0 for blank):")

start = tuple(map(int, input().split()))

solve(start)